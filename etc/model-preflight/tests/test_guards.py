"""Guards that keep the two preflights offline, standard-library only and documented.

These tests read the source files, the fixtures and the README. They run no preflight; they
only check that each documented command line parses. They are tripwires for accidents, not a
proof that a determined change would stay offline.
"""

import ast
import contextlib
import io
import json
import re
import shlex
import sys
import unittest

from _support import FIXTURES, README, TESTS_DIR, TOOL_DIR, readme_rows

import foundry_local_preflight as fl
import lifecycle_preflight as lp

REPOSITORY = TOOL_DIR.parents[1]
SOURCES = {
    "lifecycle_preflight": TOOL_DIR / "lifecycle_preflight.py",
    "foundry_local_preflight": TOOL_DIR / "foundry_local_preflight.py",
}
TEST_MODULES = ("test_lifecycle_preflight.py", "test_foundry_local_preflight.py")

# A lifecycle run makes no network call and a Foundry Local run never starts the service or
# runs the Foundry CLI, so neither preflight has a use for these modules.
NETWORK_MODULES = {
    "asyncio", "ftplib", "http", "imaplib", "nntplib", "poplib", "select", "selectors",
    "smtplib", "socket", "socketserver", "ssl", "telnetlib", "urllib", "webbrowser", "xmlrpc",
}
PROCESS_MODULES = {"ctypes", "multiprocessing", "os", "pty", "subprocess"}
SDK_CALLS_THAT_ACT = {
    "download",
    "download_and_register_eps",
    "start_web_service",
    "register_model",
}

# Shapes of values that must never be committed. The fixtures use invented names instead.
GUID = r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b"
SECRET_SHAPES = {
    "a GUID": re.compile(GUID, re.I),
    "an Azure resource path": re.compile(r"/subscriptions/", re.I),
    "an Azure endpoint": re.compile(r"\.(openai|cognitiveservices|services\.ai)\.azure\.com", re.I),
    "a bearer token": re.compile(r"\bBearer\s+[A-Za-z0-9._~+/=-]{8,}"),
    "an API key": re.compile(r"\bsk-[A-Za-z0-9_-]{16,}"),
    "a JSON web token": re.compile(r"\beyJ[A-Za-z0-9_-]{10,}"),
    "a user profile path": re.compile(r"[A-Za-z]:\\Users\\|/Users/|/home/"),
}


def imported_modules(tree):
    """Every module an import statement in the tree names. A relative import has a dot."""
    names = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names.extend(alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            names.append("." * node.level + (node.module or ""))
    return names


def top_level(module):
    return module.split(".")[0]


def call_name(call):
    """The name a call uses, for both name(...) and owner.name(...)."""
    if isinstance(call.func, ast.Name):
        return call.func.id
    if isinstance(call.func, ast.Attribute):
        return call.func.attr
    return ""


def test_methods(path):
    """Every method of every class in a test module, keyed by (class, method)."""
    found = {}
    for node in ast.parse(path.read_text(encoding="utf-8")).body:
        if isinstance(node, ast.ClassDef):
            for item in node.body:
                if isinstance(item, ast.FunctionDef):
                    found[(node.name, item.name)] = item
    return found


def documented_rules():
    """The (test class, rule code) pairs the README must list, with the kind each has."""
    expected = {}
    for code, (kind, _summary) in lp.RULES.items():
        expected[("LifecycleRuleTests", code)] = kind
    for code in lp.NOT_EXECUTED_REASONS:
        expected[("LifecycleNotExecutedTests", code)] = "not executed"
    for code in fl.RULES:
        expected[("FoundryLocalRuleTests", code)] = "rejected"
    for code in fl.NOT_EXECUTED_REASONS:
        expected[("FoundryLocalNotExecutedTests", code)] = "not executed"
    for code in fl.WARNINGS:
        expected[("FoundryLocalWarningTests", code)] = "warning"
    return expected


def committed_text_files():
    """The text files of the tool that must stay free of secrets, except this guard."""
    for path in sorted(TOOL_DIR.rglob("*")):
        parts = path.relative_to(TOOL_DIR).parts
        skipped = "__pycache__" in parts or any(part.startswith("scratch-") for part in parts)
        if path.is_file() and path.suffix in {".py", ".json", ".md"} and not skipped:
            if path.name != "test_guards.py":
                yield path


class StaticGuardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.trees = {
            name: ast.parse(path.read_text(encoding="utf-8")) for name, path in SOURCES.items()
        }

    def test_only_the_standard_library_is_imported(self):
        for name, tree in self.trees.items():
            with self.subTest(module=name):
                for module in imported_modules(tree):
                    self.assertIn(top_level(module), sys.stdlib_module_names, module)

    def test_no_network_or_process_module_is_imported(self):
        for name, tree in self.trees.items():
            with self.subTest(module=name):
                for module in imported_modules(tree):
                    self.assertNotIn(top_level(module), NETWORK_MODULES | PROCESS_MODULES, module)

    def test_the_sdk_is_loaded_in_one_place_only(self):
        tree = self.trees["foundry_local_preflight"]
        loaders = [
            node
            for node in ast.walk(tree)
            if isinstance(node, ast.Call) and call_name(node) == "import_module"
        ]
        self.assertEqual(len(loaders), 1)
        self.assertEqual(
            [arg.value for arg in loaders[0].args if isinstance(arg, ast.Constant)],
            ["foundry_local_sdk"],
        )
        owners = [
            function.name
            for function in tree.body
            if isinstance(function, ast.FunctionDef)
            and any(node is loaders[0] for node in ast.walk(function))
        ]
        self.assertEqual(owners, ["open_live_runtime"])

    def test_no_code_is_built_at_run_time(self):
        for name, tree in self.trees.items():
            with self.subTest(module=name):
                calls = [node for node in ast.walk(tree) if isinstance(node, ast.Call)]
                bare = {node.func.id for node in calls if isinstance(node.func, ast.Name)}
                self.assertFalse(bare & {"eval", "exec", "compile", "__import__"})

    def test_the_lifecycle_preflight_never_loads_a_module_by_name(self):
        modules = imported_modules(self.trees["lifecycle_preflight"])
        self.assertNotIn("importlib", {top_level(module) for module in modules})

    def test_the_sdk_calls_that_download_or_start_a_service_are_never_named(self):
        for name, tree in self.trees.items():
            with self.subTest(module=name):
                for node in ast.walk(tree):
                    if isinstance(node, ast.Attribute):
                        self.assertNotIn(node.attr, SDK_CALLS_THAT_ACT)
                    if isinstance(node, ast.Constant) and isinstance(node.value, str):
                        self.assertNotIn(node.value, SDK_CALLS_THAT_ACT)


class FixtureTests(unittest.TestCase):
    def test_every_fixture_is_utf8_json_with_a_description(self):
        paths = sorted(FIXTURES.rglob("*.json"))
        self.assertTrue(paths)
        for path in paths:
            with self.subTest(fixture=path.name):
                document = json.loads(path.read_text(encoding="utf-8"))
                self.assertTrue(str(document["description"]).strip())

    def test_invented_names_are_labelled_in_the_fixture_description(self):
        for path in sorted(FIXTURES.rglob("*.json")):
            text = path.read_text(encoding="utf-8")
            if "example-" in text:
                with self.subTest(fixture=path.name):
                    self.assertRegex(json.loads(text)["description"], r"SYNTHETIC|placeholders")

    def test_only_invented_lifecycle_records_say_they_are_synthetic(self):
        path = FIXTURES / "lifecycle" / "records.json"
        for record in json.loads(path.read_text(encoding="utf-8"))["records"]:
            for field in ("deprecation_evidence", "retirement_evidence"):
                with self.subTest(model=record["model"], field=field):
                    invented = record["model"].startswith("example-")
                    self.assertEqual(str(record[field]).startswith("SYNTHETIC"), invented)

    def test_no_tenant_subscription_endpoint_key_or_profile_path_appears(self):
        for path in committed_text_files():
            text = path.read_text(encoding="utf-8")
            for label, shape in SECRET_SHAPES.items():
                with self.subTest(file=path.name, shape=label):
                    self.assertIsNone(shape.search(text))


class ReadmeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = README.read_text(encoding="utf-8")
        cls.rows = readme_rows()
        cls.tests = {}
        for name in TEST_MODULES:
            cls.tests.update(test_methods(TESTS_DIR / name))

    def test_the_tables_list_every_rule_exactly_once(self):
        listed = sorted((row.test_class, row.code) for row in self.rows)
        self.assertEqual(listed, sorted(documented_rules()))

    def test_the_kind_column_matches_the_module(self):
        expected = documented_rules()
        for row in self.rows:
            with self.subTest(code=row.code):
                kind = expected.get((row.test_class, row.code), "<not a rule of that table>")
                self.assertTrue(row.kind.startswith(kind), row.kind)

    def test_every_row_names_a_test_that_exists_and_mentions_the_rule(self):
        for row in self.rows:
            with self.subTest(code=row.code):
                method = self.tests.get((row.test_class, row.test_method))
                self.assertIsNotNone(method, "the README names a test that does not exist")
                self.assertEqual(row.test_method, "test_" + row.code)
                literals = {n.value for n in ast.walk(method) if isinstance(n, ast.Constant)}
                self.assertIn(row.code, literals)

    def test_every_test_the_readme_names_exists(self):
        named = set(re.findall(r"`([A-Z][A-Za-z0-9]+)\.(test_[a-z0-9_]+)`", self.text))
        self.assertTrue(named)
        for test_class, method in sorted(named):
            with self.subTest(test=test_class + "." + method):
                self.assertIn((test_class, method), self.tests)

    def test_the_readme_names_the_pin_the_command_and_every_fixture(self):
        self.assertIn(fl.PIN_REQUIREMENT, self.text)
        self.assertIn("python -m unittest discover -s etc/model-preflight/tests -v", self.text)
        for path in sorted(FIXTURES.rglob("*.json")):
            with self.subTest(fixture=path.name):
                self.assertIn(path.relative_to(FIXTURES).as_posix(), self.text)

    def test_the_commands_in_the_readme_parse_and_name_real_files(self):
        parsers = {
            "lifecycle_preflight.py": lp.build_parser,
            "foundry_local_preflight.py": fl.build_parser,
        }
        checked = set()
        for line in self.text.splitlines():
            if not line.strip().startswith("python etc/model-preflight/"):
                continue
            words = shlex.split(line.strip())
            script, arguments = words[1], words[2:]
            with self.subTest(command=line.strip()):
                self.assertTrue((REPOSITORY / script).is_file(), script)
                for argument in arguments:
                    if argument.startswith("etc/model-preflight/"):
                        self.assertTrue((REPOSITORY / argument).exists(), argument)
                with contextlib.redirect_stderr(io.StringIO()) as problems:
                    try:
                        parsers[script.rsplit("/", 1)[-1]]().parse_args(arguments)
                    except SystemExit:
                        self.fail("does not parse: " + problems.getvalue().strip())
                checked.add(script.rsplit("/", 1)[-1])
        self.assertEqual(checked, set(parsers))


if __name__ == "__main__":
    unittest.main()
