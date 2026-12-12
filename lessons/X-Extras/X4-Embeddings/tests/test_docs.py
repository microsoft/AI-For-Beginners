"""Offline tests that keep the README, the requirements and the code of this folder in step.

Nothing here needs the SDK, a model or a network. Run them from the lesson folder:

    python -W error -m unittest discover -s tests -v
"""

import json
import re
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parent.parent
README = (LAB / "README.md").read_text(encoding="utf-8")
SCRIPT = (LAB / "01_compare_embeddings.py").read_text(encoding="utf-8")
HELPER = (LAB / "embedding_tools.py").read_text(encoding="utf-8")
LESSON_14 = LAB.parent.parent / "5-NLP" / "14-Embeddings" / "README.md"
SECRET_LIKE = re.compile(r"\bsk-[A-Za-z0-9]{20,}|AccountKey=|eyJ[A-Za-z0-9_\-]{20,}|-----BEGIN|@[a-z0-9-]+\.(com|net|org)")
GUID = re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.IGNORECASE)


SHIPPED_NAMES = {"README.md", "requirements.txt", "pairs.json", "support_questions.json"}


def table_rows(text):
    return [[cell.strip() for cell in line.strip("|").split("|")] for line in text.splitlines() if line.startswith("|")]


def shipped_files():
    """The files that belong to this lab. A learner's own files (a .venv folder, a saved results file) are left out."""
    found = [*LAB.glob("*.*"), *(LAB / "tests").glob("*.py")]
    return [path for path in found if path.is_file() and (path.name in SHIPPED_NAMES or path.suffix == ".py")]


class RequirementsTests(unittest.TestCase):
    def test_pin_is_exact_and_has_the_marker(self):
        lines = [line for line in (LAB / "requirements.txt").read_text(encoding="utf-8").splitlines() if line.strip()]
        self.assertEqual(lines, ['foundry-local-sdk==2.4.1; python_version < "3.15"'])

    def test_readme_names_the_same_pin(self):
        self.assertIn('foundry-local-sdk==2.4.1; python_version < "3.15"', README)


class MessageTests(unittest.TestCase):
    def test_quoted_messages_exist_in_the_code(self):
        for message in (
            "foundry-local-sdk is not installed. Run: pip install -r requirements.txt",
            "alias {self.alias!r} is not in the live catalogue (try --list)",
            "Nothing has been downloaded. To agree to the download, run again with --consent-download.",
            "This is one run on a tiny set of questions. It does not show which method is better.",
        ):
            self.assertIn(message, SCRIPT + HELPER, message)

    def test_quoted_messages_are_in_the_readme(self):
        for message in (
            "SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt",
            "is not in the live catalogue (try --list)",
            "Nothing has been downloaded. To agree to the download, run again with --consent-download.",
            "Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).",
        ):
            self.assertIn(message, README)

    def test_readme_options_exist_in_the_script(self):
        for option in re.findall(r"`(--[a-z-]+)", README):
            self.assertIn(f'"{option}"', SCRIPT, option)

    def test_app_name_matches_the_cache_folder_in_the_readme(self):
        self.assertIn('"ai-for-beginners-x4"', SCRIPT)
        self.assertIn(".ai-for-beginners-x4", README)

    def test_no_default_alias_in_the_code(self):
        self.assertNotIn('default="qwen', SCRIPT)


class NumbersTests(unittest.TestCase):
    def test_readme_pairs_table_matches_the_data(self):
        pairs = json.loads((LAB / "pairs.json").read_text(encoding="utf-8"))
        pairs = pairs["pairs"] if isinstance(pairs, dict) else pairs
        rows = {row[0]: row[1] for row in table_rows(README) if re.fullmatch(r"p\d\d", row[0])}
        self.assertEqual(len(rows), len(pairs))
        for pair in pairs:
            self.assertEqual(rows[pair["id"]], pair["kind"])

    def test_readme_counts_match_the_data(self):
        data = json.loads((LAB / "support_questions.json").read_text(encoding="utf-8"))
        items = data["questions"] if isinstance(data, dict) else data
        self.assertEqual(len(items), 20)
        self.assertIn("7 of 20", README)
        self.assertIn("15 of 20", README)
        self.assertIn("1024 numbers", README)
        self.assertIn("495 MB", README)


class LinkTests(unittest.TestCase):
    def test_relative_links_exist(self):
        for target in re.findall(r"\]\((\.\.?/[^)#]+)", README):
            self.assertTrue((LAB / target).exists(), target)

    def test_readme_lists_every_file(self):
        for path in shipped_files():
            name = f"tests/{path.name}" if path.parent.name == "tests" else path.name
            self.assertIn(f"`{name}`", README, name)

    def test_lesson_14_links_to_this_lab(self):
        if not LESSON_14.exists():
            self.skipTest("lesson 14 is not checked out")
        self.assertIn("X-Extras/X4-Embeddings/README.md", LESSON_14.read_text(encoding="utf-8"))


class HygieneTests(unittest.TestCase):
    def test_no_secrets_ids_or_unfinished_markers(self):
        for path in [LAB / "README.md", LAB / "01_compare_embeddings.py", LAB / "embedding_tools.py"]:
            text = path.read_text(encoding="utf-8")
            self.assertIsNone(SECRET_LIKE.search(text), path.name)
            self.assertIsNone(GUID.search(text), path.name)
            self.assertIsNone(re.search(r"\b(TODO|TBD|FIXME)\b", text), path.name)

    def test_files_have_no_stray_carriage_returns(self):
        # Git for Windows may check files out with CR LF line endings, which is fine. A lone CR is not.
        for path in shipped_files():
            self.assertNotIn(b"\r", path.read_bytes().replace(b"\r\n", b""), path.name)


if __name__ == "__main__":
    unittest.main()
