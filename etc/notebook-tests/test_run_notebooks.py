"""Regression tests use small real kernels, not curriculum training workloads."""

import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import nbformat

import run_notebooks


class NotebookEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="notebook-evidence-test-")
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name)
        self.root = self.base / "source"
        self.root.mkdir()
        self.output = self.base / "evidence"
        self.git("init", "--quiet")

    def git(self, *args):
        return subprocess.run(
            ["git", "-C", str(self.root), *args],
            check=True, capture_output=True, text=True,
        ).stdout.strip()

    def notebook(self, name, sources, tags=None):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        cells = [nbformat.v4.new_code_cell(source) for source in sources]
        if tags:
            cells[0].metadata["tags"] = tags
        cells[0].outputs = [nbformat.v4.new_output("stream", name="stdout", text="STALE")]
        cells[0].execution_count = 99
        notebook = nbformat.v4.new_notebook(
            cells=cells,
            metadata={"kernelspec": {
                "name": "unavailable-kernel",
                "display_name": "Unavailable kernel",
                "language": "python",
            }},
        )
        nbformat.write(notebook, path)
        self.git("add", "--", name)
        self.git(
            "-c", "user.name=Notebook test", "-c", "user.email=test@example.invalid",
            "-c", "commit.gpgsign=false", "commit", "--quiet", "-m", "Test fixture",
        )
        return path

    def execute(self, names, **kwargs):
        with contextlib.redirect_stdout(io.StringIO()), \
                contextlib.redirect_stderr(io.StringIO()):
            code = run_notebooks.run(
                self.root, names, self.output, timeout=kwargs.pop("timeout", 30),
                **kwargs,
            )
        return code, json.loads((self.output / "report.json").read_text("utf-8"))

    def test_full_execution_uses_selected_interpreter_and_lesson_directory(self):
        source = self.notebook("lessons/example.ipynb", [
            "import sys\nfrom pathlib import Path\nprint(sys.executable)\nprint(Path.cwd())",
            "answer = 6 * 7\nassert answer == 42\nprint(answer)",
        ])
        original = source.read_bytes()
        code, report = self.execute(["lessons/example.ipynb"])
        self.assertEqual(code, 0)
        self.assertEqual(report["status"], "passed")
        result = report["notebooks"][0]
        self.assertEqual(result["completed_code_cells"], 2)
        self.assertEqual(result["total_code_cells"], 2)
        self.assertEqual(source.read_bytes(), original)
        self.assertEqual(report["source"]["revision"], self.git("rev-parse", "HEAD"))
        self.assertFalse(report["source"]["dirty"])
        executed = nbformat.read(self.output / result["executed_notebook"], as_version=4)
        text = "".join(
            item.get("text", "") for cell in executed.cells
            for item in cell.get("outputs", [])
        )
        self.assertIn(sys.executable, text)
        self.assertIn(str(source.parent.resolve()), text)
        self.assertIn("42", text)
        self.assertNotIn("STALE", text)

    def test_cell_error_cannot_be_hidden_by_notebook_tags(self):
        source = self.notebook(
            "fails.ipynb", ["raise ValueError('intentional failure')"],
            tags=["skip-execution", "raises-exception"],
        )
        original = source.read_bytes()
        code, report = self.execute(["fails.ipynb"])
        self.assertEqual(code, 1)
        self.assertEqual(report["status"], "failed")
        result = report["notebooks"][0]
        self.assertEqual(result["completed_code_cells"], 0)
        self.assertIn("intentional failure", result["errors"][0])
        self.assertTrue((self.output / result["executed_notebook"]).is_file())
        self.assertEqual(source.read_bytes(), original)

    def test_smoke_run_is_explicitly_partial(self):
        self.notebook("partial.ipynb", ["print('first')", "raise RuntimeError('not reached')"])
        code, report = self.execute(["partial.ipynb"], mode="smoke", max_cells=1)
        self.assertEqual(code, 0)
        self.assertEqual(report["status"], "smoke_passed")
        result = report["notebooks"][0]
        self.assertEqual(result["status"], "smoke_passed")
        self.assertEqual(result["completed_code_cells"], 1)
        self.assertEqual(result["total_code_cells"], 2)
        self.assertEqual(report["options"]["max_cells"], 1)

    def test_each_notebook_gets_a_fresh_kernel(self):
        self.notebook("first.ipynb", ["lesson_state = 'must not leak'"])
        self.notebook("second.ipynb", ["assert 'lesson_state' not in globals()"])
        code, report = self.execute(["first.ipynb", "second.ipynb"])
        self.assertEqual(code, 0)
        self.assertEqual(len(report["notebooks"]), 2)

    def test_timeout_preserves_failure_evidence(self):
        self.notebook("timeout.ipynb", ["import time\ntime.sleep(10)"])
        code, report = self.execute(["timeout.ipynb"], timeout=1)
        self.assertEqual(code, 1)
        self.assertEqual(report["status"], "failed")
        self.assertIn("CellTimeoutError", report["notebooks"][0]["errors"][0])
        self.assertTrue(
            (self.output / report["notebooks"][0]["executed_notebook"]).is_file()
        )

    def test_missing_notebook_is_a_failure_not_a_skip(self):
        self.notebook("present.ipynb", ["print('present')"])
        code, report = self.execute(["missing.ipynb"])
        self.assertEqual(code, 1)
        self.assertEqual(report["status"], "failed")
        self.assertIn("FileNotFoundError", report["notebooks"][0]["errors"][0])

    def test_notebook_cannot_change_its_source_and_claim_success(self):
        self.notebook("changes.ipynb", [
            "from pathlib import Path\nPath('changes.ipynb').write_text('changed')",
        ])
        code, report = self.execute(["changes.ipynb"])
        self.assertEqual(code, 1)
        self.assertEqual(report["status"], "failed")
        self.assertIn("Source notebook changed", report["notebooks"][0]["errors"][0])

    def test_dependency_conflict_prevents_execution(self):
        self.notebook("unused.ipynb", ["raise RuntimeError('must not execute')"])
        result = subprocess.CompletedProcess([], 1, "dependency mismatch\n", "")
        with patch.object(run_notebooks, "git_state", return_value={"revision": "test"}), \
                patch.object(run_notebooks.subprocess, "run", return_value=result):
            code, report = self.execute(["unused.ipynb"])
        self.assertEqual(code, 1)
        self.assertEqual(report["status"], "failed")
        self.assertEqual(report["notebooks"], [])
        self.assertEqual(report["pip_check"]["exit_code"], 1)

    def test_translation_and_escaping_paths_are_rejected(self):
        for name in [
            "translations/en/example.ipynb", "translated_images/example.ipynb",
            "lessons/translations/example.ipynb", "../example.ipynb",
            str(self.base / "outside.ipynb"),
        ]:
            with self.subTest(name=name), self.assertRaises(ValueError):
                run_notebooks.select_notebooks(self.root, [name])

    def test_evidence_directory_is_never_reused_or_inside_source(self):
        self.notebook("example.ipynb", ["print('example')"])
        self.output.mkdir()
        with self.assertRaises(FileExistsError):
            self.execute(["example.ipynb"])
        with self.assertRaisesRegex(ValueError, "outside"):
            run_notebooks.run(self.root, ["example.ipynb"], self.root / "evidence")

    def test_nonpositive_limits_are_rejected(self):
        self.notebook("example.ipynb", ["print('example')"])
        for options in [{"timeout": 0}, {"max_cells": 0}, {"seed": -1}]:
            with self.subTest(options=options), self.assertRaises(ValueError):
                self.execute(["example.ipynb"], **options)

    def test_empty_notebook_is_not_execution_evidence(self):
        self.notebook("empty.ipynb", [""])
        code, report = self.execute(["empty.ipynb"])
        self.assertEqual(code, 1)
        self.assertEqual(report["status"], "failed")
        self.assertIn("no executable code", report["notebooks"][0]["errors"][0])

    def test_cli_rejects_partial_limit_in_full_mode(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
            run_notebooks.main([
                "--root", str(self.root), "--notebook", "example.ipynb",
                "--output", str(self.output), "--max-cells", "1",
            ])
        self.assertEqual(error.exception.code, 2)


if __name__ == "__main__":
    unittest.main()
