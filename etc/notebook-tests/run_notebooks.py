"""Execute English curriculum notebooks and save reproducible run evidence."""

import argparse
import hashlib
import importlib.metadata
import json
import os
import platform
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

import nbformat
from jupyter_client import AsyncKernelManager
from jupyter_client.kernelspec import KernelSpecManager
from nbclient import NotebookClient
from nbclient.exceptions import CellExecutionError, CellTimeoutError, DeadKernelError


SUITES = {
    "nlp": [
        "lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb",
        "lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb",
        "lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb",
        "lessons/5-NLP/16-RNN/RNNPyTorch.ipynb",
        "lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb",
        "lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb",
        "lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb",
    ],
    "dqn": ["lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb"],
    "ner": ["lessons/5-NLP/19-NER/NER-PyTorch.ipynb"],
    "lightning": ["lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorchLightning.ipynb"],
    "gensim": ["lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb"],
}
EXCLUDED = {"translations", "translated_images"}


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def package_versions():
    return dict(sorted(
        (dist.metadata["Name"], dist.version)
        for dist in importlib.metadata.distributions()
        if dist.metadata["Name"]
    ))


def git_state(root):
    def git(*args):
        return subprocess.run(
            ["git", "-C", str(root), *args],
            check=True, capture_output=True, text=True,
        ).stdout.strip()

    return {
        "revision": git("rev-parse", "HEAD"),
        "dirty": bool(git("status", "--porcelain", "--untracked-files=normal")),
    }


def select_notebooks(root, names):
    paths = []
    for name in names:
        relative = Path(name)
        if relative.is_absolute() or ".." in relative.parts:
            raise ValueError(f"Notebook must be relative to the source root: {name}")
        if EXCLUDED.intersection(part.lower() for part in relative.parts):
            raise ValueError(f"Translation paths are excluded: {name}")
        path = (root / relative).resolve()
        if not path.is_relative_to(root) or path.suffix.lower() != ".ipynb":
            raise ValueError(f"Not an in-root notebook: {name}")
        if EXCLUDED.intersection(part.lower() for part in path.relative_to(root).parts):
            raise ValueError(f"Translation paths are excluded: {name}")
        if path not in paths:
            paths.append(path)
    return paths


def bootstrap(seed):
    return nbformat.v4.new_code_cell(
        f"""import random as _evidence_random
from importlib.util import find_spec as _evidence_find_spec
_evidence_random.seed({seed})
if _evidence_find_spec("numpy") is not None:
    import numpy as _evidence_numpy
    _evidence_numpy.random.seed({seed})
if _evidence_find_spec("torch") is not None:
    import torch as _evidence_torch
    _evidence_torch.manual_seed({seed})
""",
        metadata={"tags": ["evidence-setup"]},
    )


def execute_notebook(path, root, output, mode, max_cells, timeout, seed, device):
    relative = path.relative_to(root)
    result = {
        "path": relative.as_posix(),
        "status": "failed",
        "total_code_cells": 0,
        "completed_code_cells": 0,
        "errors": [],
    }
    notebook = None
    original = None
    started = time.monotonic()
    try:
        original = path.read_bytes()
        result["source_sha256"] = hashlib.sha256(original).hexdigest()
        notebook = nbformat.reads(original.decode("utf-8-sig"), as_version=4)
        nbformat.validate(notebook)
        language = notebook.metadata.get("language_info", {}).get("name", "python")
        if language.lower() != "python":
            raise ValueError(f"Only Python notebooks are supported, not {language}")
        code = [
            index for index, cell in enumerate(notebook.cells)
            if cell.cell_type == "code" and cell.source.strip()
        ]
        result["total_code_cells"] = len(code)
        if not code:
            raise ValueError("Notebook contains no executable code cells")
        for cell in notebook.cells:
            if cell.cell_type == "code":
                cell.outputs = []
                cell.execution_count = None
                cell.metadata.pop("execution", None)
        if mode == "smoke":
            notebook.cells = notebook.cells[:code[min(max_cells, len(code)) - 1] + 1]
        notebook.cells.insert(0, bootstrap(seed))

        env = os.environ.copy()
        env["PYTHONHASHSEED"] = str(seed)
        if device == "cpu":
            env["CUDA_VISIBLE_DEVICES"] = ""
        with tempfile.TemporaryDirectory(prefix="ai-notebook-kernel-") as directory:
            spec = Path(directory) / "evidence"
            spec.mkdir()
            (spec / "kernel.json").write_text(json.dumps({
                "argv": [sys.executable, "-m", "ipykernel_launcher", "-f",
                         "{connection_file}"],
                "display_name": "Curriculum evidence",
                "language": "python",
            }), encoding="utf-8")
            manager = AsyncKernelManager(
                kernel_name="evidence",
                kernel_spec_manager=KernelSpecManager(kernel_dirs=[directory]),
            )
            client = NotebookClient(
                notebook, km=manager, timeout=timeout, allow_errors=False,
                force_raise_errors=True, skip_cells_with_tag="", record_timing=True,
            )
            client.execute(cleanup_kc=True, cwd=str(path.parent), env=env)
        result["status"] = "passed" if mode == "full" else "smoke_passed"
    except (CellExecutionError, CellTimeoutError, DeadKernelError,
            nbformat.ValidationError, OSError, ValueError, RuntimeError) as error:
        result["errors"].append(f"{type(error).__name__}: {error}")
    finally:
        result["elapsed_seconds"] = round(time.monotonic() - started, 3)
        if notebook is not None:
            executed = [
                cell for cell in notebook.cells[1:]
                if cell.cell_type == "code"
                and cell.source.strip()
            ]
            result["completed_code_cells"] = sum(
                cell.execution_count is not None
                and not any(item.output_type == "error" for item in cell.outputs)
                for cell in executed
            )
            if (result["status"] == "passed"
                    and result["completed_code_cells"] != result["total_code_cells"]):
                result["errors"].append("Full run did not complete every code cell")
                result["status"] = "failed"
            target = output / "notebooks" / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            nbformat.write(notebook, target)
            result["executed_notebook"] = target.relative_to(output).as_posix()
        if original is not None and path.read_bytes() != original:
            result["errors"].append("Source notebook changed during execution")
            result["status"] = "failed"
    return result


def run(root, names, output, mode="full", max_cells=2, timeout=600, seed=42,
        device="cpu"):
    root = root.resolve()
    output = output.resolve()
    paths = select_notebooks(root, names)
    if not paths:
        raise ValueError("Select at least one notebook")
    if output.is_relative_to(root):
        raise ValueError("Evidence output must be outside the source checkout")
    if timeout < 1 or max_cells < 1 or not 0 <= seed <= 2**32 - 1:
        raise ValueError("Timeout/cell limit must be positive; seed must be uint32")
    if mode not in {"full", "smoke"} or device not in {"cpu", "auto"}:
        raise ValueError("Invalid execution mode or device")
    revision = git_state(root)
    output.mkdir(parents=True, exist_ok=False)
    report = {
        "schema_version": 1,
        "status": "running",
        "started_at": utc_now(),
        "source": revision,
        "runner_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "python": sys.version,
        "python_executable": sys.executable,
        "platform": platform.platform(),
        "packages_before": package_versions(),
        "options": {
            "mode": mode, "max_cells": max_cells if mode == "smoke" else None,
            "timeout_seconds_per_cell": timeout, "seed": seed, "device": device,
        },
        "notebooks": [],
    }

    def save():
        (output / "report.json").write_text(
            json.dumps(report, indent=2) + "\n", encoding="utf-8",
        )

    save()
    try:
        check = subprocess.run(
            [sys.executable, "-m", "pip", "check"],
            capture_output=True, text=True, timeout=120, check=False,
        )
        report["pip_check"] = {
            "exit_code": check.returncode,
            "stdout": check.stdout, "stderr": check.stderr,
        }
        if check.returncode:
            report["status"] = "failed"
            print(check.stdout + check.stderr, file=sys.stderr)
            return 1
        for path in paths:
            result = execute_notebook(
                path, root, output, mode, max_cells, timeout, seed, device,
            )
            report["notebooks"].append(result)
            save()
            print(f"{result['status']}: {result['path']}", flush=True)
            for error in result["errors"]:
                print(error, file=sys.stderr)
        failed = any(item["status"] == "failed" for item in report["notebooks"])
        report["status"] = "failed" if failed else (
            "passed" if mode == "full" else "smoke_passed"
        )
        return int(failed)
    finally:
        if report["status"] == "running":
            report["status"] = "interrupted"
        report["finished_at"] = utc_now()
        report["packages_after"] = package_versions()
        report["source_after"] = git_state(root)
        save()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="Source git checkout")
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--suite", choices=SUITES)
    selection.add_argument("--notebook", action="append", help="Root-relative path")
    parser.add_argument("--output", type=Path, required=True, help="New evidence directory")
    parser.add_argument("--mode", choices=["full", "smoke"], default="full")
    parser.add_argument("--max-cells", type=int, help="Smoke-mode code-cell limit (default 2)")
    parser.add_argument("--timeout", type=int, default=600, help="Seconds per cell")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--device", choices=["cpu", "auto"], default="cpu")
    args = parser.parse_args(argv)
    if args.max_cells is not None and args.mode != "smoke":
        parser.error("--max-cells requires --mode smoke")
    names = SUITES[args.suite] if args.suite else args.notebook
    try:
        return run(
            args.root, names, args.output, args.mode,
            args.max_cells if args.max_cells is not None else 2,
            args.timeout, args.seed, args.device,
        )
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        print(f"{type(error).__name__}: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
