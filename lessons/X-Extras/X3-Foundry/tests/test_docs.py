"""Offline tests for the documents, the requirements and the source files of this folder.

OFFLINE TESTS: nothing here contacts a Microsoft Foundry project. Most tests only read files. Two groups run
code in this process against the fake service: the listing script in 02_model_connections.md, and the scripts that
the cost table in the README describes.

The tests keep the words and the code from drifting apart. The messages that the README quotes must exist in the
code, the numbers in the cost table must match what the scripts send, the listing script must print what the guide
shows, and no file may hold a model name, a key, an endpoint or an identifier.

Run them from the lesson folder:

    python -m unittest discover -s tests -v
"""

import ast
import contextlib
import importlib.metadata
import io
import re
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))

import _support as support  # noqa: E402
import foundry_common as fc  # noqa: E402

EXTRA = support.EXTRA_DIR
README = EXTRA / "README.md"
GUIDE = EXTRA / "02_model_connections.md"
REQUIREMENTS = EXTRA / "requirements.txt"
DATASET = EXTRA / "support_questions.json"
SCRIPTS = [EXTRA / name for name in ("01_first_response.py", "03_prompt_agent.py", "04_agent_framework.py")]
CODE = [EXTRA / "foundry_common.py", *SCRIPTS]
DOCS = [README, GUIDE]
THIS_FILE = Path(__file__).resolve()
TESTS = sorted(path for path in THIS_FILE.parent.glob("*.py") if path != THIS_FILE)
SIBLING = EXTRA.parent / "X2-FoundryLocal"  # the Foundry Local extra: a sibling lesson that may not be checked out

ALLOWED_HOSTS = {"learn.microsoft.com", "ai.azure.com"}
THIRD_PARTY = {"azure", "agent_framework", "pydantic", "foundry_common"}  # what requirements.txt installs

MODEL_NAMES = re.compile(
    r"\b(gpt[-\s]?\d|o[1-9]-(?:mini|pro|preview)|phi[-\s]?\d|mistral|mixtral|llama|claude|gemini|gemma|grok|deepseek"
    r"|qwen|cohere|command-r|granite|whisper|dall-?e|sora|mai-|text-embedding|ada-002|davinci)",
    re.IGNORECASE,
)
GUID = re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.IGNORECASE)
SECRET_LIKE = re.compile(
    r"\bsk-[A-Za-z0-9]{20,}|Bearer\s+[A-Za-z0-9._\-]{30,}|AccountKey=|SharedAccessSignature|eyJ[A-Za-z0-9_\-]{20,}"
    r"|-----BEGIN|\b[0-9a-f]{32}\b"
)
UNFINISHED = re.compile(r"\bTODO\b|\bTBD\b|\bFIXME\b|XXX|OFFLINE_TEST_RESULT")
PRICE = re.compile(r"[$€£]\s?\d")
PERCENT = re.compile(r"\d\s?%")
DEPLOYMENT_ASSIGNMENT = re.compile(r"FOUNDRY_MODEL_DEPLOYMENT\s*=\s*[\"']?([^\s\"']+)")
ENDPOINT_ASSIGNMENT = re.compile(r"FOUNDRY_PROJECT_ENDPOINT\s*=\s*[\"']?([^\s\"']+)")

FENCE = re.compile(r"^```(\w*)[^\n]*\n(.*?)^```[ \t]*$", re.DOTALL | re.MULTILINE)
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")

# Messages that the README's troubleshooting table quotes. Each one must also be in a string literal of the code.
README_QUOTES = (
    "is not set. Set it first (README.md, step 3); this extra has no default for it.",
    "is not installed. Run: pip install -r requirements.txt",
    "This extra is written for Python 3.11 to 3.14; you are running",
    "Sign-in or permission problem. Run az login, then check that your account has the Foundry User role",
    "Not found (HTTP 404). Check the project endpoint and that the",
    "exists in this project.",
    "The service rejected the request (HTTP 400).",
    "Rate or quota limit (HTTP 429).",
    "is not an HTTP answer from the service (",
    "so the model identity is UNVERIFIED",
    "Stopped during",
    "could not delete the disposable agent",
    "The model did NOT call lookup_lesson, so its answer did not use the tool.",
    "The agent did NOT call lookup_lesson, so this answer did not use the tool.",
    "answers did not end normally",
    "No other model, connection or endpoint was tried.",
)
# Messages that 02_model_connections.md quotes.
GUIDE_QUOTES = (
    "No other model, connection or endpoint was tried.",
    "The service answered with HTTP",
    "Sign-in or permission problem",
    "The agent answered",
    "which counts as:",
    "The answer contains the lesson path the tool returned:",
    "Tool call:",
)

COST_KEYS = {
    "01": "01_first_response.py",
    "listing": "the listing in part 2",
    "03": "03_prompt_agent.py",
    "04 limited": "04_agent_framework.py --limit 5",
    "04 full": "04_agent_framework.py (all 20 questions)",
    "05 limited": "05_agent_skill.py --limit 5",
    "05 full": "05_agent_skill.py (all 20 questions)",
}


# --------------------------------------------------------------------------------------
# Reading the documents
# --------------------------------------------------------------------------------------


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def without_ticks(text: str) -> str:
    return text.replace("`", "")


def code_blocks(text: str) -> list[tuple[str, str]]:
    """(language, code) for every fenced block."""
    return [(match.group(1), match.group(2)) for match in FENCE.finditer(text)]


def prose(text: str) -> str:
    return FENCE.sub("", text)


def sections(text: str) -> list[tuple[int, str, str]]:
    """(level, title, body) for every heading that is not inside a fenced block. A body ends at the next heading."""
    found: list[tuple[int, str, list[str]]] = []
    in_fence = False
    for line in text.split("\n"):
        if line.startswith("```"):
            in_fence = not in_fence
        heading = None if in_fence else re.match(r"(#{1,6}) (.+?)\s*$", line)
        if heading:
            found.append((len(heading.group(1)), heading.group(2), []))
        elif found:
            found[-1][2].append(line)
    return [(level, title, "\n".join(body)) for level, title, body in found]


def body_of(text: str, title: str) -> str:
    (body,) = [body for _, found, body in sections(text) if found == title]
    return body


def slug(title: str) -> str:
    """The anchor that GitHub makes for a heading."""
    return re.sub(r"[^\w\- ]", "", title.lower().replace("`", "")).strip().replace(" ", "-")


def anchors(text: str) -> set[str]:
    return {slug(title) for _, title, _ in sections(text)}


def links(text: str) -> list[str]:
    return LINK.findall(prose(text))


def hosts_in(text: str) -> set[str]:
    return {host.lower() for host in re.findall(r"https?://([^/\s:?#)\]>\"'`]+)", text)}


def table_rows(text: str) -> list[list[str]]:
    """The cells of every row of every table in `text`, without the header separators."""
    rows = []
    for line in text.split("\n"):
        if line.startswith("|"):
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if not all(set(cell) <= set("-: ") for cell in cells):
                rows.append(cells)
    return rows


# --------------------------------------------------------------------------------------
# Reading the code
# --------------------------------------------------------------------------------------


def literal_text(path: Path) -> str:
    """The text that a Python file can print: its string literals (the fixed parts of f-strings too), no docstrings."""
    tree = ast.parse(read(path))
    docstrings = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant):
                docstrings.add(id(first.value))
    pieces = [
        node.value
        for node in ast.walk(tree)
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docstrings
    ]
    return without_ticks("\n".join(pieces))


def listing_script() -> str:
    """The script that part B of the guide tells a learner to save as list_models.py."""
    (code,) = [
        code for language, code in code_blocks(read(GUIDE)) if language == "python" and "deployments.list" in code
    ]
    return code


def example_output() -> str:
    (text,) = [code for language, code in code_blocks(read(GUIDE)) if language == "text" and code.startswith("Deployments (")]
    return text


def run_listing(fake: support.FakeFoundry, **env: str | None):
    """Run the guide's listing script in this process against `fake`. Returns (exit code, stdout, stderr, guard)."""
    project_cls = support.sync_project_class(fake)  # made before the patch below: it imports the real class
    out, err = io.StringIO(), io.StringIO()
    code = 0
    with (
        support.environment(**env),
        support.NetworkGuard().active() as guard,
        mock.patch("azure.ai.projects.AIProjectClient", project_cls),
        mock.patch("azure.identity.DefaultAzureCredential", support.FakeCredential),
        contextlib.redirect_stdout(out),
        contextlib.redirect_stderr(err),
    ):
        try:
            exec(compile(listing_script(), "list_models.py", "exec"), {"__name__": "__main__"})
        except SystemExit as stop:
            code = stop.code
    return code, out.getvalue(), err.getvalue(), guard


def lines_of(text: str) -> list[str]:
    return [line.rstrip() for line in text.strip().split("\n")]


# --------------------------------------------------------------------------------------
# requirements.txt
# --------------------------------------------------------------------------------------


class RequirementsTests(unittest.TestCase):
    @staticmethod
    def pins() -> list[str]:
        lines = (line.strip() for line in read(REQUIREMENTS).split("\n"))
        return [line for line in lines if line and not line.startswith("#")]

    def test_every_line_is_an_exact_pin(self):
        self.assertTrue(self.pins())
        for line in self.pins():
            with self.subTest(line=line):
                self.assertRegex(line, r"^[A-Za-z0-9][A-Za-z0-9_.\-]*==\d+(\.\d+)+$")

    def test_the_header_names_the_live_run_and_the_python_range(self):
        header = "\n".join(line for line in read(REQUIREMENTS).split("\n") if line.startswith("#"))
        self.assertIn("Live-validated " + fc.LIVE_SCOPE, header)
        self.assertNotIn("NOT LIVE-VALIDATED", header)
        self.assertIn("3.11 to 3.14", header)
        self.assertIn("The offline tests passed on all four", header)
        self.assertIn("The live run used 3.13", header)

    def test_the_packages_that_the_scripts_use_are_pinned(self):
        pinned = {line.split("==")[0].lower() for line in self.pins()}
        self.assertLessEqual(
            {"azure-ai-projects", "azure-identity", "openai", "agent-framework-foundry", "pydantic"}, pinned
        )

    def test_the_pins_are_the_versions_that_these_tests_ran_against(self):
        differences = []
        for line in self.pins():
            name, wanted = line.split("==")
            try:
                found = importlib.metadata.version(name)
            except importlib.metadata.PackageNotFoundError:
                found = "not installed"
            if found != wanted:
                differences.append(f"{name}: requirements.txt says {wanted}, installed is {found}")
        if differences:
            # Upgrading is allowed (the README says to run the tests first), so this is a notice, not a failure.
            self.skipTest("the installed packages are not the pinned ones: " + "; ".join(differences))


# --------------------------------------------------------------------------------------
# What no file may contain, and what the code may call
# --------------------------------------------------------------------------------------


class SourceTests(unittest.TestCase):
    def test_no_file_names_a_model(self):
        # The one place that may name the model is the sentence that says what the live run used.
        for path in [*DOCS, REQUIREMENTS, DATASET, *CODE, *TESTS]:
            with self.subTest(file=path.name):
                match = MODEL_NAMES.search(read(path).replace(fc.LIVE_SCOPE, ""))
                self.assertIsNone(match, match and f"{match.group(0)!r} is a model name: the learner chooses one")

    def test_no_file_holds_an_identifier_or_anything_that_looks_like_a_key(self):
        for path in [*DOCS, REQUIREMENTS, *CODE, *TESTS]:
            text = read(path)
            with self.subTest(file=path.name):
                self.assertIsNone(GUID.search(text), "a GUID: a tenant, subscription or role ID")
                self.assertIsNone(SECRET_LIKE.search(text), "something that looks like a key or a token")

    def test_documents_code_and_requirements_name_only_the_two_microsoft_hosts(self):
        for path in [*DOCS, REQUIREMENTS, *CODE]:
            found = {host for host in hosts_in(read(path)) if not host.startswith("<")}
            with self.subTest(file=path.name):
                self.assertLessEqual(found, ALLOWED_HOSTS)

    def test_tests_use_only_reserved_test_hosts_and_loopback_besides_those_two(self):
        for path in TESTS:
            found = {host for host in hosts_in(read(path)) if not host.endswith(".invalid")}
            with self.subTest(file=path.name):
                self.assertLessEqual(found, ALLOWED_HOSTS | {"127.0.0.1"})

    def test_nothing_is_unfinished(self):
        for path in [*DOCS, REQUIREMENTS, *CODE]:
            with self.subTest(file=path.name):
                self.assertIsNone(UNFINISHED.search(read(path)))
        for path in DOCS:
            with self.subTest(file=path.name):
                self.assertNotIn("{{", read(path))
                self.assertNotIn("}}", read(path))

    def test_the_environment_is_read_in_one_place_only(self):
        for path in CODE:
            tree = ast.parse(read(path))
            inside = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.FunctionDef) and node.name == "require_env":
                    inside.update(id(child) for child in ast.walk(node))
            for node in ast.walk(tree):
                name = node.attr if isinstance(node, ast.Attribute) else getattr(node, "id", "")
                if name in {"environ", "getenv", "putenv"}:
                    with self.subTest(file=path.name, line=node.lineno):
                        self.assertIn(id(node), inside, "only require_env may read the environment")

    def test_the_code_stays_on_the_stable_surface_and_never_asks_for_credentials(self):
        trees = {path.name: ast.parse(read(path)) for path in CODE}
        trees["list_models.py (from the guide)"] = ast.parse(listing_script())
        for name, tree in trees.items():
            for node in ast.walk(tree):
                where = f"{name}, line {getattr(node, 'lineno', '?')}"
                if isinstance(node, ast.keyword):
                    self.assertNotIn(node.arg, {"allow_preview", "draft", "include_credentials"}, where)
                if isinstance(node, ast.Attribute):
                    self.assertNotIn(node.attr, {"beta", "to_prompt_agent"}, where)
                if isinstance(node, ast.Call) and getattr(node.func, "attr", "") == "get_openai_client":
                    self.assertNotIn("agent_name", {keyword.arg for keyword in node.keywords}, where)

    def test_the_code_imports_only_what_requirements_txt_installs(self):
        trees = {path.name: ast.parse(read(path)) for path in CODE}
        trees["list_models.py (from the guide)"] = ast.parse(listing_script())
        for name, tree in trees.items():
            roots = set()
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    roots.update(alias.name.split(".")[0] for alias in node.names)
                elif isinstance(node, ast.ImportFrom) and node.level == 0:
                    roots.add((node.module or "").split(".")[0])
            with self.subTest(file=name):
                self.assertLessEqual({root for root in roots if root not in sys.stdlib_module_names}, THIRD_PARTY)

    def test_script_04_imports_the_three_names_that_the_lesson_teaches(self):
        imported = {
            alias.name
            for node in ast.walk(ast.parse(read(EXTRA / "04_agent_framework.py")))
            if isinstance(node, ast.ImportFrom)
            for alias in node.names
        }
        self.assertLessEqual({"Agent", "FoundryChatClient", "FoundryAgent"}, imported)

    def test_every_python_file_says_what_was_and_was_not_run_live(self):
        for path in CODE:
            with self.subTest(file=path.name):
                docstring = ast.get_docstring(ast.parse(read(path))) or ""
                self.assertIn("Live-validated " + fc.LIVE_SCOPE, docstring.replace("\n", " "))
                self.assertNotIn("not live-validated", docstring.lower())
        for path in [*TESTS, THIS_FILE]:
            with self.subTest(file=path.name):
                docstring = ast.get_docstring(ast.parse(read(path))) or ""
                self.assertIn("offline tests", docstring.lower())


# --------------------------------------------------------------------------------------
# The shape of the two documents
# --------------------------------------------------------------------------------------


class DocumentTests(unittest.TestCase):
    def test_each_document_says_up_front_what_was_run_live(self):
        for path in DOCS:
            with self.subTest(file=path.name):
                self.assertIn(fc.LIVE_SCOPE, read(path)[:900])
                self.assertNotIn("NOT LIVE-VALIDATED", read(path))

    def test_each_document_has_one_title_unique_anchors_and_no_skipped_heading_level(self):
        for path in DOCS:
            found = sections(read(path))
            levels = [level for level, _, _ in found]
            slugs = [slug(title) for _, title, _ in found]
            with self.subTest(file=path.name):
                self.assertEqual(levels.count(1), 1)
                self.assertEqual(len(slugs), len(set(slugs)), "two headings make the same anchor")
                for before, after in zip(levels, levels[1:]):
                    self.assertLessEqual(after, before + 1, "a heading level is skipped")

    def test_every_code_block_names_its_language(self):
        for path in DOCS:
            for language, code in code_blocks(read(path)):
                with self.subTest(file=path.name, code=code[:40]):
                    self.assertTrue(language)

    def test_the_guide_has_its_two_parts_and_the_answer_key(self):
        titles = [title for _, title, _ in sections(read(GUIDE))]
        for wanted in ("Part A: Instructor Guide", "Part B: Learner Exercise (Read-Only)", "Answer Key for Instructors"):
            self.assertIn(wanted, titles)

    def test_the_readme_has_the_evaluation_exercise_heading_that_other_lessons_link_to(self):
        found = [(level, title) for level, title, _ in sections(read(README)) if slug(title) == "evaluation-exercise"]
        self.assertEqual(found, [(2, "Evaluation exercise")])

    def test_links_go_to_https_pages_on_the_two_microsoft_hosts(self):
        for path in DOCS:
            for target in links(read(path)):
                if "://" in target:
                    with self.subTest(file=path.name, link=target):
                        self.assertRegex(target, r"^https://(learn\.microsoft\.com|ai\.azure\.com)(/|$)")

    def test_in_page_links_land_on_a_heading(self):
        for path in DOCS:
            known = anchors(read(path))
            for target in links(read(path)):
                if target.startswith("#"):
                    with self.subTest(file=path.name, link=target):
                        self.assertIn(target[1:], known)

    def test_relative_links_reach_a_file_and_a_heading_in_it(self):
        for path in DOCS:
            for target in links(read(path)):
                if target.startswith("#") or "://" in target:
                    continue
                name, _, fragment = target.partition("#")
                resolved = (path.parent / name).resolve()
                with self.subTest(file=path.name, link=target):
                    if not resolved.exists() and name.startswith("../X2-FoundryLocal/") and not SIBLING.exists():
                        continue  # the Foundry Local extra is checked out in the course repository, not always here
                    self.assertTrue(resolved.exists(), "the link points at nothing")
                    if fragment and resolved.suffix == ".md":
                        self.assertIn(fragment, anchors(read(resolved)))

    def test_the_files_table_lists_every_file_in_the_folder_and_nothing_else(self):
        listed = set()
        for cells in table_rows(body_of(read(README), "Files in This Folder")):
            if len(cells) == 2 and cells[0] != "File":
                listed.add(re.search(r"`([^`]+)`", cells[0]).group(1))
        present = {
            path.name + ("/" if path.is_dir() else "")
            for path in EXTRA.iterdir()
            # list_models.py is what a learner saves from part 2. A virtual environment and the caches are not ours.
            if not path.name.startswith(".") and path.name not in {"__pycache__", "list_models.py"}
        }
        self.assertEqual(listed, present)


# --------------------------------------------------------------------------------------
# What the documents say about the code
# --------------------------------------------------------------------------------------


class ClaimTests(unittest.TestCase):
    def test_the_readme_names_the_least_privilege_role_the_prerequisites_and_the_cost_warning(self):
        text = read(README)
        for wanted in (
            "Foundry User",
            "Microsoft Entra",
            "az login",
            "Azure subscription",
            "quota",
            "region",
            "can cost money",
            "<your-deployment-name>",
            "02_model_connections.md",
            "python -m unittest discover -s tests",
        ):
            with self.subTest(wanted=wanted):
                self.assertIn(wanted, text)
        for other in ("Azure AI Developer", "Cognitive Services", "Foundry Owner", "Azure AI Owner"):
            with self.subTest(other=other):
                self.assertNotIn(other, text)

    def test_the_documents_name_no_price_no_percentage_and_no_topic_that_has_its_own_lab(self):
        for path in DOCS:
            text = prose(read(path))
            with self.subTest(file=path.name):
                self.assertIsNone(PRICE.search(text), "a price: they change, so the docs quote none")
                self.assertIsNone(PERCENT.search(text), "a percentage: report a score with its denominator")
                self.assertIsNone(re.search(r"\bMAI\b", text), "that topic has its own folder")

    def test_every_assignment_of_a_setting_uses_a_placeholder(self):
        for path in DOCS:
            text = without_ticks(read(path))
            with self.subTest(file=path.name):
                for value in DEPLOYMENT_ASSIGNMENT.findall(text):
                    self.assertIn(value, {"<your-deployment-name>", "<connection-name>/<model-name>"})
                for value in ENDPOINT_ASSIGNMENT.findall(text):
                    self.assertEqual(value, "<your-project-endpoint>")
        step = body_of(read(README), "Step 3: Set two environment variables")
        self.assertEqual(set(DEPLOYMENT_ASSIGNMENT.findall(step)), {"<your-deployment-name>"})
        self.assertEqual(set(ENDPOINT_ASSIGNMENT.findall(step)), {"<your-project-endpoint>"})

    def test_the_documents_use_the_names_that_the_code_reads(self):
        step = body_of(read(README), "Step 3: Set two environment variables")
        self.assertIn(fc.ENDPOINT_VARIABLE, step)
        self.assertIn(fc.DEPLOYMENT_VARIABLE, step)
        self.assertIn(fc.DEPLOYMENT_VARIABLE, read(GUIDE))

    def test_the_readme_describes_the_prompt_the_labels_the_tool_and_the_agent_name_as_the_code_has_them(self):
        text = read(README)
        self.assertIn(fc.FIRST_PROMPT, text)
        self.assertIn(fc.AGENT_NAME_PREFIX, text)
        self.assertEqual(len(fc.new_agent_name()) - len(fc.AGENT_NAME_PREFIX), 12)
        self.assertIn("12 random characters", text)
        self.assertIn(f"1 to {fc.MAX_TOPIC_LENGTH} characters", text)
        self.assertEqual(len(fc.load_dataset()), 20)
        self.assertIn("20 made-up", text)
        for label in fc.LABELS:
            self.assertIn(f"`{label}`", text)
        self.assertIn("--limit", text)
        self.assertIn("--limit", read(EXTRA / "04_agent_framework.py"))

    def test_the_evaluation_exercise_example_is_scored_as_the_readme_says(self):
        sentence = "I think this is a setup question"
        self.assertIn(sentence, read(README))
        first = fc.load_dataset(limit=1)
        score = fc.score_labels({first[0]["id"]: sentence}, first)
        self.assertEqual((score["correct"], score["invalid"]), (0, 1))

    def test_the_evaluation_exercise_asks_for_the_denominator_the_hand_review_and_no_model_grader(self):
        body = body_of(read(README), "Evaluation exercise")
        for wanted in ("denominator", "confusion table", "by hand", "gold label", "tracing", "Do not use a model as the grader"):
            with self.subTest(wanted=wanted):
                self.assertIn(wanted, body)

    def test_the_readme_quotes_messages_that_the_code_prints(self):
        readme, literals = without_ticks(read(README)), "\n".join(literal_text(path) for path in CODE)
        for quote in README_QUOTES:
            with self.subTest(quote=quote):
                self.assertIn(quote, readme)
                self.assertIn(quote, literals)

    def test_the_guide_quotes_messages_that_the_code_prints(self):
        guide, literals = without_ticks(read(GUIDE)), "\n".join(literal_text(path) for path in CODE)
        for quote in GUIDE_QUOTES:
            with self.subTest(quote=quote):
                self.assertIn(quote, guide)
                self.assertIn(quote, literals)

    def test_the_guide_quotes_the_connection_note_and_the_stored_definition_as_the_code_prints_them(self):
        guide = without_ticks(read(GUIDE))
        note = "FOUNDRY_MODEL_DEPLOYMENT looks like a project connection ('<connection-name>/<model-name>'), not a deployment name, so this script does not look it up"
        self.assertTrue(fc.CONNECTION_NOTE.startswith(note))
        self.assertIn(note, guide)
        self.assertIn(f"The stored definition {fc.describe_model('<connection-name>/<model-name>')}.", guide)
        self.assertIn(fc.describe_model("..."), guide)
        self.assertIn(fc.describe_model(".../..."), guide)


# --------------------------------------------------------------------------------------
# The listing script in part B of the guide
# --------------------------------------------------------------------------------------


class ListingScriptTests(unittest.TestCase):
    def test_it_prints_what_the_guide_shows_after_two_read_requests(self):
        fake = support.FakeFoundry()
        code, out, err, guard = run_listing(fake)
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(guard.attempts, [])
        self.assertEqual(fake.unexpected, [])
        self.assertEqual(lines_of(out), lines_of(example_output()))
        self.assertEqual(
            [(request.method, request.path) for request in fake.requests],
            [("GET", f"{support.PROJECT_PATH}/deployments"), ("GET", f"{support.PROJECT_PATH}/connections")],
        )

    def test_it_needs_no_deployment_name(self):
        code, out, err, _ = run_listing(support.FakeFoundry(), FOUNDRY_MODEL_DEPLOYMENT=None)
        self.assertEqual((code, err), (0, ""))
        self.assertIn("Deployments (", out)

    def test_it_only_reads_and_never_asks_for_or_prints_what_a_connection_holds(self):
        fake = support.FakeFoundry()
        _, out, err, _ = run_listing(fake)
        for request in fake.requests:
            self.assertEqual(request.method, "GET")
            self.assertNotIn("credentials", (request.path + str(request.query)).lower())
            self.assertNotIn("api-key", {name.lower() for name in request.headers})
        for secret in (support.SECRET_TARGET, "secret-target.invalid", support.SECRET_KEY, support.SECRET_METADATA):
            self.assertNotIn(secret, out + err)
        self.assertNotIn("test-resource", out + err, "the endpoint must not be printed")

    def test_a_refused_list_is_explained_and_the_other_list_still_prints(self):
        for refused, shown in (("connections", "Deployments ("), ("deployments", "Connections (")):
            with self.subTest(refused=refused):
                fake = support.FakeFoundry()
                fake.fail("GET", rf"/{refused}$", 403, message="SECRET-ERROR-TEXT")
                code, out, err, _ = run_listing(fake)
                self.assertEqual((code, err), (0, ""))
                self.assertIn("  could not list: Sign-in or permission problem", out)
                self.assertIn(shown, out)
                self.assertNotIn("SECRET-ERROR-TEXT", out)
                self.assertNotIn("test-resource", out)
        self.assertIn("could not list: Sign-in or permission problem", without_ticks(read(GUIDE)))

    def test_without_an_endpoint_it_stops_before_any_request(self):
        fake = support.FakeFoundry()
        code, out, err, _ = run_listing(fake, FOUNDRY_PROJECT_ENDPOINT=None)
        self.assertEqual(code, 2)
        self.assertIn("FOUNDRY_PROJECT_ENDPOINT is not set", err)
        self.assertEqual((out, fake.requests), ("", []))

    def test_a_long_list_is_cut_after_25_rows_and_says_so(self):
        fake = support.FakeFoundry()
        fake.listed_deployments = [dict(fake.deployment, name=f"test-deployment-{number:02d}") for number in range(30)]
        code, out, err, _ = run_listing(fake)
        self.assertEqual((code, err), (0, ""))
        self.assertEqual(len([line for line in out.split("\n") if line.startswith("  test-deployment-")]), 25)
        self.assertIn("  ... only the first 25 are shown", out)

    def test_a_deployment_that_reports_less_prints_not_reported_for_the_gaps(self):
        fake = support.FakeFoundry()
        fake.listed_deployments = [{"type": "ModelDeployment", "name": "bare-deployment"}]
        code, out, err, _ = run_listing(fake)
        self.assertEqual((code, err), (0, ""))
        self.assertIn("  bare-deployment | not reported | not reported | not reported | none (native)", out)

    def test_a_terminal_escape_in_a_name_is_not_printed(self):
        fake = support.FakeFoundry()
        fake.listed_deployments = [dict(fake.deployment, name="evil\x1b[31mname")]
        code, out, err, _ = run_listing(fake)
        self.assertEqual((code, err), (0, ""))
        self.assertNotIn("\x1b", out)
        self.assertIn("  evil?[31mname | ", out)


# --------------------------------------------------------------------------------------
# The cost table in the README
# --------------------------------------------------------------------------------------


class CostTableTests(unittest.TestCase):
    @staticmethod
    def table() -> dict[str, tuple[int, int]]:
        rows = {}
        for cells in table_rows(body_of(read(README), "Cost")):
            if len(cells) == 3 and cells[1].isdigit() and cells[2].isdigit():
                rows[without_ticks(cells[0])] = (int(cells[1]), int(cells[2]))
        return rows

    @staticmethod
    def measured(script: str, argv: list[str] | None = None, aio: bool = False) -> tuple[int, int]:
        """(requests, model calls) that one offline run of the script sends."""
        fake = support.FakeFoundry()
        module = support.load_script(script)
        with support.environment(), support.offline(module, fake, aio=aio) as guard:
            code, out, err = support.run_main(module, argv)
        assert code == 0, err
        assert guard.attempts == [] and fake.unexpected == []
        return len(fake.requests), len(fake.responses)

    def test_the_table_has_the_seven_rows_that_these_tests_check(self):
        self.assertEqual(set(self.table()), set(COST_KEYS.values()))

    def test_script_01_sends_what_the_table_says(self):
        self.assertEqual(self.measured("01_first_response.py"), self.table()[COST_KEYS["01"]])

    def test_script_03_sends_what_the_table_says(self):
        self.assertEqual(self.measured("03_prompt_agent.py"), self.table()[COST_KEYS["03"]])

    def test_script_04_with_a_limit_of_5_sends_what_the_table_says(self):
        measured = self.measured("04_agent_framework.py", ["--limit", "5"], aio=True)
        self.assertEqual(measured, self.table()[COST_KEYS["04 limited"]])

    def test_the_listing_sends_what_the_table_says(self):
        fake = support.FakeFoundry()
        run_listing(fake)
        self.assertEqual((len(fake.requests), len(fake.responses)), self.table()[COST_KEYS["listing"]])

    def test_the_full_run_row_is_the_count_that_test_agent_framework_measures(self):
        self.assertEqual(
            self.table()[COST_KEYS["04 full"]], (support.FULL_RUN_REQUESTS, support.FULL_RUN_MODEL_CALLS)
        )

    def test_the_steps_quote_the_same_counts(self):
        readme, table = read(README), self.table()
        for key in ("01", "03"):
            requests, calls = table[COST_KEYS[key]]
            with self.subTest(script=COST_KEYS[key]):
                self.assertIn(f"Cost: {requests} requests, {calls} model call", readme)
        requests, calls = table[COST_KEYS["listing"]]
        self.assertEqual(calls, 0)
        self.assertIn(f"Cost: {requests} requests, no model calls", readme)


class LiveRunClaimTests(unittest.TestCase):
    """The live label must say what ran, and no more: the label, the banner and the status table stay together."""

    @staticmethod
    def status() -> dict[str, str]:
        rows = {}
        for cells in table_rows(body_of(read(README), "What We Tested, and What We Did Not")):
            if len(cells) == 3:
                rows[without_ticks(cells[0])] = cells[1].replace("*", "")
        return rows

    def test_the_status_table_claims_a_live_run_only_for_what_ran(self):
        status = self.status()
        for name in (
            "Script 01, the first response",
            "The listing in part 2 of 02_model_connections.md",
            "Script 03, the prompt agent",
            "Script 04, all 20 questions",
        ):
            with self.subTest(row=name):
                self.assertEqual(status[name], "Executed in full")
        self.assertEqual(status["Script 04 with --limit 5"], "Executed (smoke)")

    def test_the_status_table_keeps_what_was_not_run_visible(self):
        status = self.status()
        for name in (
            "A real project connection, and part A of 02_model_connections.md",
            "Malformed tool arguments, live",
            "HTTP 429 (quota)",
            "Any other model or deployment type",
            "The scripts against a real project on Python 3.11, 3.12 and 3.14",
            "macOS and Linux",
            "The portal steps and role names",
        ):
            with self.subTest(row=name):
                self.assertEqual(status[name], "Not run")
        self.assertEqual(status["Foundry User as the only role"], "Unverified")

    def test_the_status_table_names_the_run_that_the_label_describes(self):
        self.assertIn(fc.LIVE_SCOPE, body_of(read(README), "What We Tested, and What We Did Not"))

    def test_the_banner_and_the_readme_name_what_the_live_run_did_not_cover(self):
        self.assertTrue(fc.BANNER.startswith("Live-validated " + fc.LIVE_SCOPE))
        for what in ("project connections", "other models", "Foundry User as the only role"):
            with self.subTest(item=what):
                self.assertIn(what, fc.BANNER)
                self.assertIn(what, read(README)[:900])

    def test_the_foundry_user_claim_is_called_unverified(self):
        self.assertRegex(read(README), r"Foundry User is enough \(UNVERIFIED\)")
        self.assertIn("UNVERIFIED", read(GUIDE))

    def test_the_cost_table_gives_minimums_and_the_text_says_what_the_live_run_sent(self):
        cost = body_of(read(README), "Cost")
        self.assertIn("(at least)", cost)
        self.assertIn("minimums", cost)
        self.assertIn("49 requests, 45 of them model calls", cost)

    def test_the_model_line_is_explained_as_the_deployment_name(self):
        self.assertIn("in our live run it was the deployment name", read(README))


if __name__ == "__main__":
    unittest.main()
