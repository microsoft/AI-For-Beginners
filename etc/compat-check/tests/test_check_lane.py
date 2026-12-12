"""Offline unit tests for check_lane.py.

They never start pip's resolver and never touch the network. Run them from the
repository root:

    python -m unittest discover -s etc/compat-check/tests -v
"""

import contextlib
import copy
import importlib.util
import io
import json
import os
import re
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

HERE = Path(__file__).resolve().parent
TOOL_DIR = HERE.parent
REPO_ROOT = TOOL_DIR.parent.parent
FIXTURES = TOOL_DIR / "fixtures"
CI_DRAFT = TOOL_DIR / "ci-draft" / "lane-checks.yml"
LANES = TOOL_DIR / "lanes.json"


def load_tool():
    spec = importlib.util.spec_from_file_location("check_lane", TOOL_DIR / "check_lane.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules["check_lane"] = module  # dataclasses look the module up by name
    spec.loader.exec_module(module)
    return module


cl = load_tool()


# --------------------------------------------------------------------------
# Test helpers
# --------------------------------------------------------------------------


def report(*items):
    """A slim pip report. Each item is (name, version, tag, requested)."""
    install = [
        {
            "name": name,
            "version": version,
            "wheel": f"{name.replace('-', '_')}-{version}-{tag}.whl",
            "requested": requested,
            "yanked": False,
            "requires_python": "",
        }
        for name, version, tag, requested in items
    ]
    return {"pip_version": "26.1.2", "install": install, "environment": {}}


def ok_run(kind, lines, *items, pre=False):
    return cl.RunResult(kind, tuple(lines), pre, 0, [], report(*items))


def failed_run(kind, lines, text, pre=False):
    return cl.RunResult(kind, tuple(lines), pre, 1, text.strip("\n").splitlines(), None)


def pure(name, version, requested=True):
    return (name, version, "py3-none-any", requested)


class FakeProvider:
    """Serves prepared pip runs; any run that was not prepared is a test failure."""

    def __init__(self, *runs):
        self.runs = {run.key: run for run in runs}
        self.calls = []

    def run(self, kind, lines, pre):
        key = (kind, tuple(lines), bool(pre))
        self.calls.append(key)
        if key not in self.runs:
            raise AssertionError(f"unexpected pip run: {key}")
        return self.runs[key]


def protect_globals(testcase):
    """main() sets module-level state; put it back when the test ends."""
    saved = (cl.SANITIZER, cl.PIP_SLOTS)

    def restore():
        cl.SANITIZER, cl.PIP_SLOTS = saved

    testcase.addCleanup(restore)


NO_GYM = """
ERROR: Could not find a version that satisfies the requirement gym==0.26.2 (from versions: none)
ERROR: No matching distribution found for gym==0.26.2
"""

NEEDS_PROMISE = """
ERROR: Could not find a version that satisfies the requirement promise (from tensorflow-datasets) (from versions: none)
ERROR: No matching distribution found for promise
"""

# In a real run of root requirements.txt on Python 3.11, the skipped 2026.11.26 was tifffile (a dependency of
# scikit-image), not promise: pip does not name the project in this line.
NEEDS_PROMISE_OLD_PYTHON = """
INFO: Ignored the following versions that require a different python version: 2026.11.26 Requires-Python >=3.12
ERROR: Could not find a version that satisfies the requirement promise (from tensorflow-datasets) (from versions: none)
ERROR: No matching distribution found for promise
"""

# The same skipped version, now for a requirement that is written in the file. In a run of the whole set it still
# belongs to another project.
TOP_LEVEL_OLD_PYTHON = """
INFO: Ignored the following versions that require a different python version: 2026.11.26 Requires-Python >=3.12
ERROR: Could not find a version that satisfies the requirement promise (from versions: none)
ERROR: No matching distribution found for promise
"""

OLD_PYTHON = """
INFO: Ignored the following versions that require a different python version: 2.5.0 Requires-Python >=3.11,<3.15; 2.4.0 Requires-Python >=3.11,<3.15
ERROR: Could not find a version that satisfies the requirement foundry-local-sdk>=2.5.0 (from versions: 1.0.0, 1.2.4)
ERROR: No matching distribution found for foundry-local-sdk>=2.5.0
"""

CONFLICT = """
ERROR: Cannot install -r requirements.txt (line 1) and werkzeug==2.0.0 because these package versions have conflicting dependencies.
ERROR: ResolutionImpossible: for help visit <url>

The conflict is caused by:
    The user requested werkzeug==2.0.0
    flask 3.0.0 depends on Werkzeug>=3.0.0
"""

NETWORK_FAILURE = """
WARNING: Retrying (Retry(total=4)) after connection broken
ERROR: HTTP error 404 while getting <url>
ERROR: Could not install requirement idna because of HTTP error 404
"""

# pip writes this explanation to stdout. Its "Additionally ..." block names every
# package of the conflict, including ones that have many wheels.
PIP_LOG = """\
INFO: pip is looking at multiple versions of flask to determine which version is compatible with other requirements. This could take a while.

The conflict is caused by:
    The user requested werkzeug==2.0.0
    flask 3.0.0 depends on Werkzeug>=3.0.0

Additionally, some packages in these conflicts have no matching distributions available for your environment:
    flask
    werkzeug

To fix this you could try to:
1. loosen the range of package versions you've specified
2. remove package versions to allow pip to attempt to solve the dependency conflict
"""


# --------------------------------------------------------------------------
# Versions, requirement lines and files
# --------------------------------------------------------------------------


class VersionTests(unittest.TestCase):
    def test_versions_sort_the_way_pep_440_says(self):
        order = ["1.0.dev1", "1.0a1", "1.0rc1", "1.0", "1.0.post1", "1.1"]
        self.assertEqual(sorted(reversed(order), key=cl.version_key), order)
        self.assertEqual(cl.version_key("2.0"), cl.version_key("2.0.0"))

    def test_prerelease_detection(self):
        self.assertTrue(cl.is_prerelease("0.26.0rc1"))
        self.assertTrue(cl.is_prerelease("1.0.dev3"))
        self.assertFalse(cl.is_prerelease("0.26.0"))
        self.assertFalse(cl.is_prerelease("1.0.post1"))

    def test_specifier_matching(self):
        self.assertTrue(cl.version_matches("4.3.3", "==4.3.3"))
        self.assertTrue(cl.version_matches("2.5.0", ">=2.5.0,<3"))
        self.assertFalse(cl.version_matches("4.3.3", ">=4.4.0"))
        self.assertTrue(cl.version_matches("2.9.1", "==2.*"))
        self.assertTrue(cl.version_matches("1.4.2", "~=1.4"))
        self.assertFalse(cl.version_matches("2.0", "~=1.4"))
        self.assertTrue(cl.version_matches("9.9", ""))

    def test_python_versions(self):
        self.assertEqual(cl.parse_python("3.15.3"), (3, 15, 3))
        self.assertEqual(cl.parse_python("3.14"), (3, 14, None))
        for bad in ("3", "three.fourteen", "3.14.x", ""):
            with self.assertRaises(cl.ConfigError):
                cl.parse_python(bad)

    def test_requirement_lines_split_into_name_spec_marker(self):
        name, spec, marker = cl.split_requirement("Foo_Bar[extra] >= 1.0, < 2 ; python_version < '3.9'")
        self.assertEqual((name, spec, marker), ("foo-bar", ">=1.0,<2", "python_version < '3.9'"))
        self.assertEqual(cl.split_requirement("numpy")[1:], ("", None))
        with self.assertRaises(cl.ConfigError):
            cl.split_requirement("== nonsense")


class RequirementFileTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)

    def parse(self, text):
        return cl.parse_requirement_lines(text.splitlines(), self.dir)

    def test_comments_blank_lines_and_continuations(self):
        lines, pre = self.parse("# heading\n\nnumpy==1.26  # pinned\npandas>=2 \\\n  ,<3\n--default-timeout=60\n")
        self.assertEqual(lines, ["numpy==1.26", "pandas>=2   ,<3"])
        self.assertFalse(pre)
        # pip joins the pieces of a continued line with nothing in between
        self.assertEqual(self.parse("scipy>=1.\\\n13\n")[0], ["scipy>=1.13"])

    def test_pre_flag_and_nested_includes(self):
        (self.dir / "inner.txt").write_text("idna\n--pre\n", encoding="utf-8")
        lines, pre = self.parse("-r inner.txt\nrequests\n")
        self.assertEqual(lines, ["idna", "requests"])
        self.assertTrue(pre)

    def test_include_loops_are_reported(self):
        (self.dir / "a.txt").write_text("-r b.txt\n", encoding="utf-8")
        (self.dir / "b.txt").write_text("-r a.txt\n", encoding="utf-8")
        with self.assertRaises(cl.ConfigError):
            cl.parse_requirement_lines(["-r a.txt"], self.dir)

    def test_anything_that_could_change_the_index_is_refused(self):
        refused = [
            "--index-url https://example.invalid/simple",
            "--extra-index-url=https://example.invalid/simple",
            "-i https://example.invalid/simple",
            "--find-links ./wheels",
            "--trusted-host example.invalid",
            "https://example.invalid/pkg-1.0-py3-none-any.whl",
            "pkg @ https://example.invalid/pkg-1.0-py3-none-any.whl",
            "git+https://example.invalid/repo.git",
            "-e .",
            "./local-folder",
        ]
        for text in refused:
            with self.subTest(text=text), self.assertRaises(cl.ConfigError):
                self.parse(text)

    def test_conda_yml_pip_section(self):
        text = "\n".join(
            [
                "name: demo",
                "dependencies:",
                "  - python=3.11",
                "  - pip",
                "  - pip:",
                "    - -r requirements.txt",
                "    - 'numpy==1.26'",
                "  - conda-forge::opencv",
            ]
        )
        self.assertEqual(cl.extract_yml_pip_lines(text), ["-r requirements.txt", "numpy==1.26"])
        with self.assertRaises(cl.ConfigError):
            cl.extract_yml_pip_lines("name: demo\ndependencies:\n  - pip\n")

    def test_set_from_yml_follows_the_include(self):
        (self.dir / "requirements.txt").write_text("idna==3.10\n", encoding="utf-8")
        (self.dir / "environment.yml").write_text("dependencies:\n  - pip:\n    - -r requirements.txt\n", encoding="utf-8")
        sdef = cl.load_set("env", {"file": "environment.yml", "section": "pip"}, self.dir)
        self.assertEqual(sdef.lines, ("idna==3.10",))
        same = cl.load_set("plain", {"file": "requirements.txt"}, self.dir)
        self.assertEqual(sdef.key, same.key)
        self.assertEqual(cl.canonical_groups({"env": sdef, "plain": same}, ["plain", "env"]), {"plain": ["env"]})


# --------------------------------------------------------------------------
# lanes.json
# --------------------------------------------------------------------------


class ConfigTests(unittest.TestCase):
    def setUp(self):
        self.cfg = cl.load_config(LANES)

    def problems(self, mutate):
        cfg = copy.deepcopy(self.cfg)
        mutate(cfg)
        return " | ".join(cl.validate_config(cfg, REPO_ROOT))

    def test_shipped_config_is_valid(self):
        self.assertEqual(cl.validate_config(self.cfg, REPO_ROOT), [])

    def test_every_shipped_set_loads(self):
        sets = cl.load_sets(self.cfg, REPO_ROOT)
        self.assertEqual(set(sets), set(self.cfg["requirement_sets"]))
        for name, sdef in sets.items():
            self.assertTrue(sdef.lines, name)

    def test_the_three_lanes_exist(self):
        python_by_lane = {lane_id: lane["python"] for lane_id, lane in self.cfg["lanes"].items()}
        self.assertEqual(python_by_lane, {"A": "3.15.3", "B": "3.14", "C": "3.12"})

    def test_problems_are_reported(self):
        self.assertIn("unknown platform", self.problems(lambda c: c["lanes"]["A"]["platforms"].append("plan9")))
        self.assertIn("unknown requirement set", self.problems(lambda c: c["lanes"]["A"]["sets"].append("nope")))
        self.assertIn("not in allowed_marker_overrides", self.problems(lambda c: c["lanes"]["A"].update(marker_overrides={"python_version": "3.9"})))
        self.assertIn("Python version must look like", self.problems(lambda c: c["lanes"]["A"].update(python="three")))
        self.assertIn("give exactly one of file or inline", self.problems(lambda c: c["requirement_sets"]["torchtext-legacy"].update(file="requirements.txt")))
        self.assertIn("relative path", self.problems(lambda c: c["requirement_sets"].update(bad={"file": "../outside.txt"})))

    def test_expected_fail_rules(self):
        def too_short(cfg):
            cfg["lanes"]["A"]["expected_fail"] = [{"set": "torchtext-legacy", "packages": ["torchtext"], "reason": "no wheel"}]

        def also_required(cfg):
            cfg["lanes"]["A"]["expected_fail"] = [{"set": "notebook-harness", "packages": ["x"], "reason": "this reason is long enough to count"}]

        def no_packages(cfg):
            cfg["lanes"]["A"]["expected_fail"] = [{"set": "torchtext-legacy", "packages": [], "reason": "this reason is long enough to count"}]

        self.assertIn("reason of at least 20 characters", self.problems(too_short))
        self.assertIn("both in sets and in expected_fail", self.problems(also_required))
        self.assertIn("needs a packages list", self.problems(no_packages))

    def test_marker_environment_order(self):
        markers = cl.marker_overrides(self.cfg, "manylinux_2_28_x86_64", "3.14")
        self.assertEqual(markers["sys_platform"], "linux")
        self.assertEqual(markers["python_version"], "3.14")
        self.assertEqual(markers["python_full_version"], "3.14.0")
        merged = cl.marker_overrides(self.cfg, "win_amd64", "3.15.3", {"platform_machine": "ARM64"})
        self.assertEqual(merged["platform_machine"], "ARM64")
        with self.assertRaises(cl.ConfigError):
            cl.marker_overrides(self.cfg, "win_amd64", "3.15.3", {"python_version": "3.9"})

    def test_specs_for_lanes_and_matrix(self):
        specs = cl.lane_specs(self.cfg, ["B"], ["win_amd64"])
        self.assertTrue(specs)
        self.assertEqual({(s.lane, s.python, s.platform) for s in specs}, {("B", "3.14", "win_amd64")})
        ordered = cl.matrix_specs(["3.11", "3.15.3", "3.14"], ["win_amd64"], ["a"])
        self.assertEqual([s.python for s in ordered], ["3.15.3", "3.14", "3.11"])


class ShimTests(unittest.TestCase):
    def test_shim_replaces_the_marker_environment_and_starts_pip(self):
        try:
            import pip._internal.cli.main  # noqa: F401
            import pip._vendor.packaging.markers as markers
        except ImportError:
            self.skipTest("pip is not installed")
        original = markers.default_environment
        env = {"COMPAT_CHECK_MARKERS": json.dumps({"sys_platform": "linux", "python_version": "3.15"})}
        try:
            with mock.patch.dict(os.environ, env), mock.patch("pip._internal.cli.main.main", return_value=0) as pip_main:
                code = cl.run_pip_shim(["install", "--dry-run"])
            self.assertEqual(code, 0)
            pip_main.assert_called_once_with(["install", "--dry-run"])
            self.assertEqual(markers.default_environment()["sys_platform"], "linux")
            self.assertTrue(markers.Marker('python_version >= "3.15" and sys_platform == "linux"').evaluate())
        finally:
            markers.default_environment = original

    def test_shim_refuses_unknown_keys(self):
        try:
            import pip._vendor.packaging.markers  # noqa: F401
        except ImportError:
            self.skipTest("pip is not installed")
        with mock.patch.dict(os.environ, {"COMPAT_CHECK_MARKERS": json.dumps({"extra": "x"})}), contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(cl.run_pip_shim(["install"]), 3)


# --------------------------------------------------------------------------
# Reading wheels, reports and pip failures
# --------------------------------------------------------------------------


class ReportTests(unittest.TestCase):
    RAW = {
        "version": "1",
        "pip_version": "26.1.2",
        "install": [
            {
                "download_info": {
                    "url": "https://example.invalid/feed/files/numpy-2.3.0-cp313-cp313-win_amd64.whl#sha256=abc123",
                    "archive_info": {"hash": "sha256=abc123"},
                },
                "is_direct": False,
                "is_yanked": False,
                "requested": True,
                "metadata": {"name": "numpy", "version": "2.3.0", "requires_python": ">=3.11"},
            }
        ],
        "environment": {"sys_platform": "win32", "python_version": "3.13", "extra_key": "dropped"},
    }

    def test_wheel_tags(self):
        self.assertEqual(cl.wheel_tag("numpy-2.3.0-cp313-cp313-win_amd64.whl"), "cp313-cp313-win_amd64")
        self.assertEqual(cl.wheel_tag("pkg-1.0-1-py3-none-any.whl"), "py3-none-any")
        self.assertEqual(cl.wheel_tag("pkg-1.0.tar.gz"), "")
        self.assertEqual(cl.short_tag("cp313-cp313-manylinux_2_17_x86_64.manylinux2014_x86_64"), "cp313-cp313-manylinux_2_17_x86_64+1")

    def test_slim_report_keeps_no_url_and_no_hash(self):
        slim = cl.slim_report(self.RAW)
        text = json.dumps(slim)
        self.assertNotIn("://", text)
        self.assertNotIn("sha256", text)
        self.assertEqual(slim["install"][0]["wheel"], "numpy-2.3.0-cp313-cp313-win_amd64.whl")
        self.assertEqual(slim["environment"], {"sys_platform": "win32", "python_version": "3.13"})
        rows = cl.rows_from_report(slim)
        self.assertEqual((rows[0].name, rows[0].version, rows[0].tag, rows[0].requested), ("numpy", "2.3.0", "cp313-cp313-win_amd64", True))

    def test_environment_check(self):
        slim = cl.slim_report(self.RAW)
        self.assertEqual(cl.check_environment(slim, {"sys_platform": "win32"}), [])
        self.assertTrue(cl.check_environment(slim, {"sys_platform": "linux"}))


class FailureTests(unittest.TestCase):
    def test_source_only_package(self):
        failure = cl.parse_failure(NO_GYM.strip().splitlines())
        self.assertEqual((failure.kind, failure.package, failure.versions), ("no-wheel", "gym", []))
        kind, detail, newest = cl.classify_missing(failure.requirement, failure)
        self.assertEqual((kind, newest), ("no-wheel", ""))
        self.assertIn("no version has a wheel", detail)

    def test_dependency_without_a_wheel_names_its_parent(self):
        failure = cl.parse_failure(NEEDS_PROMISE.strip().splitlines())
        self.assertEqual((failure.package, failure.parent), ("promise", "tensorflow-datasets"))

    def test_requires_python_is_told_apart_from_a_missing_wheel(self):
        failure = cl.parse_failure(OLD_PYTHON.strip().splitlines())
        kind, detail, newest = cl.classify_missing(failure.requirement, failure)
        self.assertEqual(kind, "requires-python")
        self.assertEqual(newest, "1.2.4")
        self.assertEqual(detail, "2.5.0 requires Python >=3.11,<3.15")

    def test_versions_skipped_for_another_project_are_not_blamed_on_a_dependency(self):
        failure = cl.parse_failure(NEEDS_PROMISE_OLD_PYTHON.strip().splitlines())
        kind, detail, newest = cl.classify_missing(failure.requirement, failure)
        self.assertEqual((kind, newest), ("no-wheel", ""))
        self.assertEqual(detail, "no wheel matches any version; no version has a wheel for this target")

    def test_a_run_of_several_requirements_does_not_use_the_skipped_versions(self):
        failure = cl.parse_failure(OLD_PYTHON.strip().splitlines())
        kind, detail, newest = cl.classify_missing(failure.requirement, failure, shared_log=True)
        self.assertEqual((kind, newest), ("no-wheel", "1.2.4"))
        self.assertEqual(detail, "no wheel matches >=2.5.0; newest usable version is 1.2.4")

    def test_missing_wheel_with_older_versions_reports_the_newest_usable(self):
        text = "ERROR: Could not find a version that satisfies the requirement tensorflow>=2.22.0 (from versions: 2.16.2, 2.17.1)"
        failure = cl.parse_failure([text])
        kind, detail, newest = cl.classify_missing(failure.requirement, failure)
        self.assertEqual((kind, newest), ("no-wheel", "2.17.1"))
        self.assertIn("newest usable version is 2.17.1", detail)

    def test_conflict(self):
        failure = cl.parse_failure(CONFLICT.strip().splitlines())
        self.assertEqual(failure.kind, "conflict")
        self.assertEqual(failure.conflict_packages, ["werkzeug", "flask"])
        self.assertIn("flask 3.0.0 depends on Werkzeug>=3.0.0", failure.message)

    def test_index_problems_are_errors_and_can_be_retried(self):
        lines = NETWORK_FAILURE.strip().splitlines()
        self.assertEqual(cl.parse_failure(lines).kind, "error")
        self.assertTrue(cl.is_transient(lines))
        self.assertFalse(cl.is_transient(NO_GYM.strip().splitlines()))

    def test_dropped_connections_are_errors_with_a_short_message(self):
        eof = [
            "WARNING: Retrying (Retry(total=4, connect=None, read=None)) after connection broken by 'SSLError(SSLEOFError(8, 'EOF occurred in violation of protocol'))': /simple/x/",
            "ERROR: Could not find a version that satisfies the requirement x (from versions: none)",
        ]
        failure = cl.parse_failure(eof)
        self.assertEqual(failure.kind, "error")  # never a missing wheel: the list of versions may be empty because of the outage
        self.assertTrue(failure.message.startswith("Retrying after connection broken by"))
        self.assertTrue(cl.is_transient(["WARNING: ... [SSL: UNEXPECTED_EOF_WHILE_READING] ..."]))
        self.assertTrue(cl.is_transient(["WARNING: Retrying after NewConnectionError('Failed to establish a new connection')"]))

    def test_unrecognised_failures_are_errors(self):
        failure = cl.parse_failure(["ERROR: something new happened"])
        self.assertEqual((failure.kind, failure.message), ("error", "ERROR: something new happened"))

    def test_additionally_block_is_not_evidence_of_a_missing_wheel(self):
        # pip 26.1 lists every member of a conflict under "Additionally"; the checker drops that block.
        kept = cl.conflict_lines(PIP_LOG.splitlines())
        self.assertEqual(
            kept,
            ["The conflict is caused by:", "    The user requested werkzeug==2.0.0", "    flask 3.0.0 depends on Werkzeug>=3.0.0"],
        )
        self.assertEqual(cl.conflict_lines(["Collecting idna", "Downloading idna"]), [])


# --------------------------------------------------------------------------
# Judging a requirement set
# --------------------------------------------------------------------------


class EvaluationTests(unittest.TestCase):
    def evaluate(self, sdef, *runs, **kwargs):
        provider = FakeProvider(*runs)
        return cl.evaluate_cell(sdef, "3.15.3", "win_amd64", provider, **kwargs), provider

    def test_resolves(self):
        sdef = cl.SetDef("demo", ("idna", "requests"))
        cell, _ = self.evaluate(sdef, ok_run("full", sdef.lines, pure("idna", "3.10"), pure("requests", "2.32.3"), pure("urllib3", "2.2.0", False)))
        self.assertEqual(cell.status, cl.RESOLVES)
        self.assertEqual([row.name for row in cell.rows], ["idna", "requests", "urllib3"])
        self.assertEqual([info.state for info in cell.lines], ["ok", "ok"])
        self.assertEqual(cell.pip_version, "26.1.2")

    def test_source_only_package_blocks_and_the_rest_is_still_listed(self):
        sdef = cl.SetDef("demo", ("gym==0.26.2", "idna"))
        cell, _ = self.evaluate(
            sdef,
            failed_run("full", sdef.lines, NO_GYM),
            failed_run("probe", ["gym==0.26.2"], NO_GYM),
            ok_run("probe", ["idna"], pure("idna", "3.10")),
            ok_run("full", ["idna"], pure("idna", "3.10")),
        )
        self.assertEqual(cell.status, cl.NO_WHEEL)
        self.assertEqual([(b.package, b.kind) for b in cell.blockers], [("gym", "no-wheel")])
        self.assertEqual({info.line: info.state for info in cell.lines}, {"gym==0.26.2": "no-wheel", "idna": "ok"})
        self.assertEqual([row.name for row in cell.rows], ["idna"])
        self.assertTrue(any("resolves without" in note for note in cell.notes))

    def test_requires_python_names_the_newest_usable_release(self):
        sdef = cl.SetDef("fl", ("foundry-local-sdk>=2.5.0", "idna"), pre=True)
        cell, _ = self.evaluate(
            sdef,
            failed_run("full", sdef.lines, OLD_PYTHON, pre=True),
            failed_run("probe", ["foundry-local-sdk>=2.5.0"], OLD_PYTHON, pre=True),
            ok_run("probe", ["idna"], pure("idna", "3.10"), pre=True),
            ok_run("full", ["idna"], pure("idna", "3.10"), pre=True),
        )
        self.assertEqual(cell.status, cl.NO_WHEEL)
        blocker = cell.blockers[0]
        self.assertEqual((blocker.package, blocker.kind, blocker.newest_usable), ("foundry-local-sdk", "requires-python", "1.2.4"))
        self.assertEqual(blocker.detail, "2.5.0 requires Python >=3.11,<3.15")

    def test_dependency_without_a_wheel_is_traced_to_the_package_that_needs_it(self):
        sdef = cl.SetDef("demo", ("tensorflow-datasets==4.9.6", "idna"))
        cell, _ = self.evaluate(
            sdef,
            failed_run("full", sdef.lines, NEEDS_PROMISE),
            ok_run("probe", ["tensorflow-datasets==4.9.6"], pure("tensorflow-datasets", "4.9.6")),
            ok_run("probe", ["idna"], pure("idna", "3.10")),
            ok_run("full", ["idna"], pure("idna", "3.10")),
        )
        self.assertEqual(cell.status, cl.NO_WHEEL)
        blocker = cell.blockers[0]
        self.assertEqual((blocker.package, blocker.via), ("promise", "tensorflow-datasets"))
        self.assertEqual(cell.lines[0].state, "dependency")

    def test_conflict_names_both_sides_and_is_not_a_missing_wheel(self):
        sdef = cl.SetDef("demo", ("flask==3.0.0", "werkzeug==2.0.0"))
        cell, _ = self.evaluate(
            sdef,
            failed_run("full", sdef.lines, CONFLICT),
            ok_run("probe", ["flask==3.0.0"], pure("flask", "3.0.0")),
            ok_run("probe", ["werkzeug==2.0.0"], pure("werkzeug", "2.0.0")),
        )
        self.assertEqual(cell.status, cl.CONFLICT)
        self.assertEqual(cell.blockers[0].package, "werkzeug + flask")
        self.assertEqual(cell.blockers[0].members, ["werkzeug", "flask"])
        self.assertEqual([info.detail for info in cell.lines], ["conflict", "conflict"])

    def test_no_wheel_wins_over_a_conflict_but_both_are_listed(self):
        sdef = cl.SetDef("demo", ("gym==0.26.2", "flask==3.0.0", "werkzeug==2.0.0"))
        rest = ["flask==3.0.0", "werkzeug==2.0.0"]
        cell, _ = self.evaluate(
            sdef,
            failed_run("full", sdef.lines, NO_GYM),
            failed_run("probe", ["gym==0.26.2"], NO_GYM),
            ok_run("probe", ["flask==3.0.0"], pure("flask", "3.0.0")),
            ok_run("probe", ["werkzeug==2.0.0"], pure("werkzeug", "2.0.0")),
            failed_run("full", rest, CONFLICT),
        )
        self.assertEqual(cell.status, cl.NO_WHEEL)
        self.assertEqual([b.kind for b in cell.blockers], ["no-wheel", "conflict"])

    def test_index_trouble_is_an_error_not_evidence(self):
        sdef = cl.SetDef("demo", ("idna",))
        cell, provider = self.evaluate(sdef, failed_run("full", sdef.lines, NETWORK_FAILURE))
        self.assertEqual(cell.status, cl.ERROR)
        self.assertEqual(len(provider.calls), 1)
        failed_probe = cl.RunResult("probe", ("idna",), False, 0, [], None, "checker timeout after 900 s")
        sdef = cl.SetDef("demo", ("gym==0.26.2", "idna"))
        cell, _ = self.evaluate(sdef, failed_run("full", sdef.lines, NO_GYM), failed_probe, failed_run("probe", ["gym==0.26.2"], NO_GYM))
        self.assertEqual(cell.status, cl.ERROR)
        self.assertIn("idna", cell.message)

    def test_release_candidate_only_counts_as_no_wheel(self):
        sdef = cl.SetDef("demo", ("scikit-image>=0.26.0",))
        run = ok_run("full", sdef.lines, ("scikit-image", "0.26.0rc1", "cp315-cp315-win_amd64", True))
        cell, _ = self.evaluate(sdef, run)
        self.assertEqual(cell.status, cl.NO_WHEEL)
        self.assertEqual((cell.blockers[0].kind, cell.blockers[0].newest_usable), ("pre-release-only", "0.26.0rc1"))
        allowed = cl.SetDef("demo", ("scikit-image>=0.26.0",), pre=True)
        cell, _ = self.evaluate(allowed, ok_run("full", allowed.lines, ("scikit-image", "0.26.0rc1", "cp315-cp315-win_amd64", True), pre=True))
        self.assertEqual(cell.status, cl.RESOLVES)

    def test_marker_that_is_false_for_the_target_is_skipped_not_failed(self):
        sdef = cl.SetDef("demo", ("pywin32; sys_platform == 'win32'", "idna"))
        cell, _ = self.evaluate(sdef, ok_run("full", sdef.lines, pure("idna", "3.10")))
        self.assertEqual(cell.status, cl.RESOLVES)
        self.assertEqual(cell.lines[0].state, "skipped")
        self.assertTrue(any("skipped" in note for note in cell.notes))

    def test_without_diagnosis_only_whole_set_runs_are_used(self):
        sdef = cl.SetDef("demo", ("gym==0.26.2", "idna"))
        cell, provider = self.evaluate(
            sdef,
            failed_run("full", sdef.lines, NO_GYM),
            ok_run("full", ["idna"], pure("idna", "3.10")),
            diagnose=False,
        )
        self.assertEqual(cell.status, cl.NO_WHEEL)
        self.assertEqual({kind for kind, _, _ in provider.calls}, {"full"})

    def test_without_diagnosis_a_version_skipped_for_another_project_is_not_blamed(self):
        sdef = cl.SetDef("demo", ("promise", "idna"))
        cell, provider = self.evaluate(
            sdef,
            failed_run("full", sdef.lines, TOP_LEVEL_OLD_PYTHON),
            ok_run("full", ["idna"], pure("idna", "3.10")),
            diagnose=False,
        )
        self.assertEqual({kind for kind, _, _ in provider.calls}, {"full"})
        self.assertEqual(cell.status, cl.NO_WHEEL)
        blocker = cell.blockers[0]
        self.assertEqual((blocker.package, blocker.kind), ("promise", "no-wheel"))
        self.assertEqual(blocker.detail, "no wheel matches any version; no version has a wheel for this target")

    def test_probes_run_side_by_side_but_keep_the_order_of_the_lines(self):
        names = [f"pkg{number}" for number in range(6)]
        provider = FakeProvider(*[ok_run("probe", [name], pure(name, "1.0")) for name in names])
        results = cl._run_probes(provider, names, False, workers=3)
        self.assertEqual([run.lines[0] for run in results], names)

    def test_probes_stop_once_the_connection_to_the_index_is_lost(self):
        sdef = cl.SetDef("demo", ("gym==0.26.2", "idna", "requests"))
        provider = FakeProvider(
            failed_run("full", sdef.lines, NO_GYM),
            failed_run("probe", ["gym==0.26.2"], NETWORK_FAILURE),
        )
        cell = cl.evaluate_cell(sdef, "3.15.3", "win_amd64", provider)
        self.assertEqual(cell.status, cl.ERROR)
        self.assertIn("gym", cell.message)  # names the probe that failed, not one that was never started
        self.assertEqual([kind for kind, _, _ in provider.calls], ["full", "probe"])


class ExpectationTests(unittest.TestCase):
    def cell(self, status, *blockers):
        cell = cl.CellResult("tensorflow-stack", "3.15.3", "win_amd64", status=status, blockers=list(blockers))
        return cell

    @staticmethod
    def lane(**entry):
        base = {"set": "tensorflow-stack", "packages": ["tensorflow"], "reason": "TensorFlow publishes no Python 3.15 wheel yet."}
        base.update(entry)
        return {"expected_fail": [base]}

    def test_listed_blocker_is_an_expected_fail(self):
        cell = self.cell(cl.NO_WHEEL, cl.Blocker("tensorflow", "no-wheel"))
        cl.apply_expectations(cell, self.lane())
        self.assertEqual(cell.final, cl.EXPECTED_FAIL)
        self.assertIn("TensorFlow publishes", cell.reason)

    def test_a_listed_set_that_resolves_is_an_unexpected_pass(self):
        cell = self.cell(cl.RESOLVES)
        cl.apply_expectations(cell, self.lane())
        self.assertEqual(cell.final, cl.UNEXPECTED_PASS)
        self.assertIn("remove the expectation", cell.message)

    def test_blocker_that_is_not_listed_keeps_the_failure(self):
        cell = self.cell(cl.NO_WHEEL, cl.Blocker("tensorflow", "no-wheel"), cl.Blocker("promise", "no-wheel", via="tensorflow-datasets"))
        cl.apply_expectations(cell, self.lane())
        self.assertEqual(cell.final, cl.NO_WHEEL)
        self.assertIn("promise", cell.message)

    def test_listed_blocker_that_cleared_is_an_unexpected_pass(self):
        cell = self.cell(cl.NO_WHEEL, cl.Blocker("tensorflow", "no-wheel"))
        cl.apply_expectations(cell, self.lane(packages=["tensorflow", "tensorflow-hub"]))
        self.assertEqual(cell.final, cl.UNEXPECTED_PASS)
        self.assertIn("tensorflow-hub", cell.message)

    def test_conflict_members_are_matched(self):
        blocker = cl.Blocker("keras + tensorflow", "conflict", members=["keras", "tensorflow"])
        cell = self.cell(cl.CONFLICT, blocker)
        cl.apply_expectations(cell, self.lane(packages=["keras"]))
        self.assertEqual(cell.final, cl.EXPECTED_FAIL)

    def test_entries_can_be_limited_to_platforms(self):
        cell = self.cell(cl.NO_WHEEL, cl.Blocker("tensorflow", "no-wheel"))
        cl.apply_expectations(cell, self.lane(platforms=["manylinux_2_28_x86_64"]))
        self.assertEqual(cell.final, cl.NO_WHEEL)

    def test_exit_codes(self):
        def cells(*finals):
            return [cl.CellResult("s", "3.14", "win_amd64", final=final) for final in finals]

        self.assertEqual(cl.exit_code(cells(cl.RESOLVES, cl.EXPECTED_FAIL), strict=True), 0)
        self.assertEqual(cl.exit_code(cells(cl.RESOLVES, cl.NO_WHEEL), strict=True), 1)
        self.assertEqual(cl.exit_code(cells(cl.CONFLICT), strict=True), 1)
        self.assertEqual(cl.exit_code(cells(cl.UNEXPECTED_PASS), strict=True), 1)
        self.assertEqual(cl.exit_code(cells(cl.NO_WHEEL), strict=False), 0)
        self.assertEqual(cl.exit_code(cells(cl.RESOLVES, cl.ERROR), strict=True), 2)


# --------------------------------------------------------------------------
# Running pip (mocked), caching and the package index
# --------------------------------------------------------------------------


class LivePipTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.work = Path(self.tmp.name)
        self.cfg = cl.load_config(LANES)
        self.sanitizer = cl.Sanitizer(["example.invalid", "feed-name"])
        self.command = None

    def pip(self, retries=0):
        return cl.LivePip(self.cfg, "3.15.3", "win_amd64", None, self.work, self.sanitizer, retries=retries)

    def fake_pip(self, make):
        def run(command, **kwargs):
            self.command = command
            code, out, err = make(command)
            return SimpleNamespace(returncode=code, stdout=out, stderr=err)

        return mock.patch.object(cl.subprocess, "run", side_effect=run)

    def raw_report(self, environment=None):
        return {
            "version": "1",
            "pip_version": "26.1.2",
            "install": [
                {
                    "download_info": {"url": "https://example.invalid/feed-name/files/idna-3.10-py3-none-any.whl#sha256=abc"},
                    "is_yanked": False,
                    "requested": True,
                    "metadata": {"name": "idna", "version": "3.10", "requires_python": ">=3.6"},
                }
            ],
            "environment": environment or cl.marker_overrides(self.cfg, "win_amd64", "3.15.3"),
        }

    def test_pip_arguments(self):
        args = cl.build_pip_args("3.15.3", ["manylinux_2_28_x86_64", "manylinux2014_x86_64"], Path("r.txt"), Path("t"), pre=True, no_deps=True, cache_dir=Path("c"))
        self.assertEqual(args[:2], ["install", "--dry-run"])
        for flag in ("--ignore-installed", "--only-binary=:all:", "--pre", "--no-deps"):
            self.assertIn(flag, args)
        self.assertEqual(args.count("--platform"), 2)
        self.assertEqual(args[args.index("--python-version") + 1], "3.15.3")
        self.assertEqual(args[args.index("--implementation") + 1], "cp")
        self.assertEqual(args[args.index("--report") + 1], "-")
        self.assertNotIn("-q", args)  # pip explains conflicts at info level, which -q hides
        self.assertFalse([arg for arg in args if "index" in arg or "find-links" in arg])

    def test_success_reads_the_report_after_pip_progress_lines(self):
        def make(command):
            stdout = (
                "Looking in indexes: https://example.invalid/feed-name/simple/\n"
                f"Collecting idna (from -r {command[-1]} (line 1))\n"
                "  Downloading https://example.invalid/feed-name/files/idna-3.10-py3-none-any.whl (70 kB)\n"
                + json.dumps(self.raw_report(), indent=2)
                + "\n"
            )
            return 0, stdout, ""

        with self.fake_pip(make):
            result = self.pip().run("full", ["idna"], False)
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.error, "")
        self.assertEqual(result.report["install"][0]["wheel"], "idna-3.10-py3-none-any.whl")
        self.assertNotIn("://", json.dumps(result.to_json()))
        self.assertIn("--pip-shim", self.command)
        self.assertTrue(self.command[1].endswith("check_lane.py"))

    def test_failure_keeps_the_conflict_text_and_hides_paths_and_urls(self):
        def make(command):
            stderr = (
                f"ERROR: Cannot install -r {command[-1]} (line 1) and werkzeug==2.0.0 because these package versions have conflicting dependencies.\n"
                "ERROR: ResolutionImpossible: for help visit https://example.invalid/feed-name/help\n"
            )
            return 1, PIP_LOG, stderr

        with self.fake_pip(make):
            result = self.pip().run("full", ["flask==3.0.0", "werkzeug==2.0.0"], False)
        text = "\n".join(result.stderr)
        self.assertIn("The conflict is caused by:", text)
        self.assertIn("flask 3.0.0 depends on Werkzeug>=3.0.0", text)
        self.assertNotIn("Additionally", text)
        self.assertIn("requirements.txt", text)
        for hidden in (str(self.work), "://", "example.invalid", "feed-name"):
            self.assertNotIn(hidden, text)
        self.assertEqual(cl.parse_failure(result.stderr).kind, "conflict")

    def test_a_timeout_is_a_tool_error(self):
        with mock.patch.object(cl.subprocess, "run", side_effect=cl.subprocess.TimeoutExpired(cmd="pip", timeout=1)):
            result = self.pip().run("full", ["idna"], False)
        self.assertIn("timeout", result.error)
        self.assertIsNone(result.report)

    def test_a_marker_environment_that_pip_did_not_use_is_a_tool_error(self):
        def make(command):
            return 0, json.dumps(self.raw_report({"sys_platform": "linux"}), indent=2) + "\n", ""

        with self.fake_pip(make):
            result = self.pip().run("full", ["idna"], False)
        self.assertIn("marker shim mismatch", result.error)

    def test_one_retry_after_a_network_error(self):
        calls = []

        def make(command):
            calls.append(command)
            if len(calls) == 1:
                return 1, "", "ERROR: HTTP error 404 while getting https://example.invalid/feed-name/x\n"
            return 0, json.dumps(self.raw_report(), indent=2) + "\n", ""

        with self.fake_pip(make), mock.patch.object(cl.time, "sleep"):
            result = self.pip(retries=1).run("full", ["idna"], False)
        self.assertEqual(len(calls), 2)
        self.assertEqual(result.returncode, 0)


class SanitizerTests(unittest.TestCase):
    def setUp(self):
        self.sanitizer = cl.Sanitizer(["https://example.invalid/feed-name/simple/", "example.invalid", "feed-name"])

    def test_configured_index_and_any_other_url_are_removed(self):
        cleaned = self.sanitizer.clean("GET https://example.invalid/feed-name/simple/idna/ and https://docs.example/help")
        self.assertNotIn("example.invalid", cleaned)
        self.assertNotIn("feed-name", cleaned)
        self.assertNotIn("://", cleaned)

    def test_looking_in_lines_are_dropped(self):
        lines = self.sanitizer.clean_lines("Looking in indexes: https://example.invalid/feed-name/simple/\nCollecting idna\n\n")
        self.assertEqual(lines, ["Collecting idna"])

    def test_home_folder_is_shortened(self):
        home = str(Path.home())
        self.assertEqual(self.sanitizer.clean(home + os.sep + "work"), "~" + os.sep + "work")

    def test_assert_clean_refuses_leftovers(self):
        self.sanitizer.assert_clean("Collecting idna 3.10 py3-none-any", "ok")
        for leftover in (
            "host example.invalid",
            "see https://docs.example/help",
            "idna.whl#sha256=abc",
            "hash sha256=abc",
            "/store/AAAA.blob?sv=2019-07-07",
            "/x?sv=1&sig=FAKE",
        ):
            with self.subTest(leftover=leftover), self.assertRaises(cl.SanitizerError):
                self.sanitizer.assert_clean(leftover, "test")

    def test_the_path_of_a_retried_request_is_removed(self):
        line = (
            "WARNING: Retrying (Retry(total=4, connect=None)) after connection broken by "
            "'ConnectionResetError(10054, 'An existing connection was closed', None, 10054, None)': "
            "/b-0000/AAAA.blob?sv=2019-07-07&sig=FAKE%3D&skoid=00000000-0000-0000-0000-000000000000"
        )
        cleaned = self.sanitizer.clean(line)
        self.assertTrue(cleaned.endswith("None, 10054, None)': <path>"), cleaned)
        self.assertNotIn("sig=", cleaned)
        self.sanitizer.assert_clean(cleaned, "test")

    def test_tokens_come_from_pip_configuration_at_run_time(self):
        listing = "global.index-url='https://example.invalid/feed-name/simple/'\nglobal.timeout='30'\n"
        extra = {"PIP_EXTRA_INDEX_URL": "https://extra.example.invalid/other-feed/simple/"}
        with mock.patch.object(cl.subprocess, "run", return_value=SimpleNamespace(stdout=listing)), mock.patch.dict(os.environ, extra):
            sanitizer = cl.Sanitizer.from_environment()
        for secret in ("feed-name", "other-feed", "extra.example.invalid"):
            self.assertNotIn(secret, sanitizer.clean(f"path /{secret}/ here"))
        self.assertEqual(sanitizer.clean("timeout 30"), "timeout 30")


class CacheTests(unittest.TestCase):
    def test_concurrent_callers_share_one_run(self):
        cache = cl.ProbeCache()
        calls = []
        gate = threading.Event()

        def work():
            calls.append(1)
            gate.wait(5)
            return "value"

        results = []
        threads = [threading.Thread(target=lambda: results.append(cache.get_or_run(("key",), work))) for _ in range(4)]
        for thread in threads:
            thread.start()
        gate.set()
        for thread in threads:
            thread.join(10)
        self.assertEqual(results, ["value"] * 4)
        self.assertEqual(len(calls), 1)

    def test_a_failure_reaches_every_caller(self):
        cache = cl.ProbeCache()
        for _ in range(2):
            with self.assertRaises(ValueError):
                cache.get_or_run(("key",), lambda: (_ for _ in ()).throw(ValueError("boom")))

    def test_cells_keep_their_own_record_of_shared_runs(self):
        cache = cl.ProbeCache()
        inner = FakeProvider(ok_run("probe", ["idna"], pure("idna", "3.10")))
        first = cl.CachedProvider(inner, cache, ("3.14", "win_amd64"))
        second = cl.CachedProvider(inner, cache, ("3.14", "win_amd64"))
        first.run("probe", ["idna"], False)
        second.run("probe", ["idna"], False)
        self.assertEqual(len(inner.calls), 1)
        self.assertEqual(len(first.runs), 1)
        self.assertEqual(len(second.runs), 1)


# --------------------------------------------------------------------------
# Recorded runs (fixtures) and the command line
# --------------------------------------------------------------------------


class FixtureTests(unittest.TestCase):
    MARKERS = {"sys_platform": "win32", "python_version": "3.15"}

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        self.sdef = cl.SetDef("demo", ("gym==0.26.2", "idna"))
        self.runs = [
            failed_run("full", self.sdef.lines, NO_GYM),
            ok_run("probe", ["idna"], pure("idna", "3.10")),
            failed_run("probe", ["gym==0.26.2"], NO_GYM),
        ]

    def write(self):
        return cl.write_fixture(self.dir, self.sdef, "3.15.3", "win_amd64", self.MARKERS, self.runs, cl.Sanitizer())

    def test_round_trip(self):
        path = self.write()
        loaded = cl.load_fixture(path, self.sdef, "3.15.3", "win_amd64", self.MARKERS)
        self.assertEqual([run.key for run in loaded], [run.key for run in self.runs[:1] + sorted(self.runs[1:], key=lambda r: r.lines)])
        self.assertEqual(loaded[1].stderr, ["ERROR: Could not find a version that satisfies the requirement gym==0.26.2 (from versions: none)", "ERROR: No matching distribution found for gym==0.26.2"])
        self.assertEqual(loaded[2].stderr, [])
        self.assertEqual(loaded[2].report["install"][0]["name"], "idna")
        self.assertNotIn("\r", path.read_text(encoding="utf-8"))

    def test_changes_make_a_fixture_stale(self):
        path = self.write()
        changed = cl.SetDef("demo", ("gym==0.26.2", "idna", "requests"))
        for sdef, python, platform, markers in (
            (changed, "3.15.3", "win_amd64", self.MARKERS),
            (self.sdef, "3.14", "win_amd64", self.MARKERS),
            (self.sdef, "3.15.3", "manylinux_2_28_x86_64", self.MARKERS),
            (self.sdef, "3.15.3", "win_amd64", {"sys_platform": "linux"}),
        ):
            with self.subTest(python=python, platform=platform), self.assertRaises(cl.ReplayMiss):
                cl.load_fixture(path, sdef, python, platform, markers)
        with self.assertRaises(cl.ReplayMiss):
            cl.load_fixture(self.dir / "missing.json", self.sdef, "3.15.3", "win_amd64", self.MARKERS)

    def test_replay_serves_only_what_was_recorded(self):
        provider = cl.ReplayProvider(self.runs, "demo")
        self.assertEqual(provider.run("probe", ("idna",), False).returncode, 0)
        with self.assertRaises(cl.ReplayMiss):
            provider.run("probe", ("requests",), False)

    def test_a_fixture_with_a_url_is_never_written(self):
        self.runs.append(cl.RunResult("probe", ("idna",), True, 1, ["see https://docs.example/help"]))
        with self.assertRaises(cl.SanitizerError):
            self.write()
        self.assertEqual(list(self.dir.iterdir()), [])


class EndToEndReplayTests(unittest.TestCase):
    """Whole command line, offline, with fixtures made on the fly."""

    def setUp(self):
        protect_globals(self)
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        self.cfg = {
            "schema_version": 1,
            "allowed_marker_overrides": ["os_name", "sys_platform", "platform_system", "platform_machine"],
            "platforms": {
                "win_amd64": {
                    "pip_platforms": ["win_amd64"],
                    "markers": {"os_name": "nt", "sys_platform": "win32", "platform_system": "Windows", "platform_machine": "AMD64"},
                }
            },
            "requirement_sets": {
                "good": {"inline": ["idna"]},
                "same-as-good": {"inline": ["idna"]},
                "bad": {"inline": ["gym==0.26.2", "idna"]},
            },
            "lanes": {
                "A": {
                    "python": "3.15.3",
                    "platforms": ["win_amd64"],
                    "sets": ["good", "same-as-good"],
                    "expected_fail": [{"set": "bad", "packages": ["gym"], "reason": "gym ships no wheel for any Python version"}],
                }
            },
        }
        self.config_path = self.dir / "lanes.json"
        self.fixtures = self.dir / "fixtures"
        markers = cl.marker_overrides(self.cfg, "win_amd64", "3.15.3")
        sets = cl.load_sets(self.cfg, self.dir)
        cl.write_fixture(self.fixtures, sets["good"], "3.15.3", "win_amd64", markers, [ok_run("full", ["idna"], pure("idna", "3.10"))], cl.Sanitizer())
        cl.write_fixture(
            self.fixtures,
            sets["bad"],
            "3.15.3",
            "win_amd64",
            markers,
            [
                failed_run("full", sets["bad"].lines, NO_GYM),
                failed_run("probe", ["gym==0.26.2"], NO_GYM),
                ok_run("probe", ["idna"], pure("idna", "3.10")),
                ok_run("full", ["idna"], pure("idna", "3.10")),
            ],
            cl.Sanitizer(),
        )

    def run_main(self, *argv):
        self.config_path.write_text(json.dumps(self.cfg), encoding="utf-8")
        out, err = io.StringIO(), io.StringIO()
        base = ["--config", str(self.config_path), "--repo-root", str(self.dir), "--from-fixtures", str(self.fixtures)]
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = cl.main(base + list(argv))
            except SystemExit as exc:
                code = exc.code
        return code, out.getvalue(), err.getvalue()

    def test_expected_failures_pass_the_lane(self):
        code, out, _ = self.run_main("--lane", "A")
        self.assertEqual(code, 0, out)
        self.assertIn("EXPECTED-FAIL", out)
        self.assertIn("identical requirements to good", out)
        self.assertIn("gym ships no wheel", out)

    def test_an_unlisted_failure_fails_the_lane(self):
        del self.cfg["lanes"]["A"]["expected_fail"]
        self.cfg["lanes"]["A"]["sets"].append("bad")
        code, out, _ = self.run_main("--lane", "A")
        self.assertEqual(code, 1, out)
        self.assertIn("NO WHEEL FOR win_amd64", out)

    def test_json_and_markdown_reports(self):
        json_path, md_path = self.dir / "out.json", self.dir / "out.md"
        code, out, _ = self.run_main("--lane", "A", "--json", str(json_path), "--markdown", str(md_path))
        self.assertEqual(code, 0, out)
        results = json.loads(json_path.read_text(encoding="utf-8"))
        self.assertEqual({r["set"]: r["status"] for r in results}, {"good": "RESOLVES", "same-as-good": "RESOLVES", "bad": "EXPECTED-FAIL"})
        self.assertEqual(next(r for r in results if r["set"] == "bad")["pip_status"], "NO WHEEL FOR win_amd64")
        markdown = md_path.read_text(encoding="utf-8")
        self.assertIn("| bad |", markdown)
        for text in (json_path.read_text(encoding="utf-8"), markdown):
            self.assertNotIn("://", text)

    def test_a_stale_fixture_is_reported_not_guessed(self):
        self.cfg["requirement_sets"]["bad"]["inline"] = ["gym==0.26.2", "idna", "requests"]
        code, _, err = self.run_main("--lane", "A")
        self.assertEqual(code, 2)
        self.assertIn("stale", err)


class CliTests(unittest.TestCase):
    def setUp(self):
        protect_globals(self)

    def run_main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            try:
                code = cl.main(list(argv))
            except SystemExit as exc:
                code = exc.code
        return code, out.getvalue(), err.getvalue()

    def test_list(self):
        code, out, _ = self.run_main("--list")
        self.assertEqual(code, 0)
        self.assertIn("Lane A: Python 3.15.3", out)
        self.assertIn("root-requirements", out)

    def test_bad_arguments_are_refused_with_exit_code_2(self):
        cases = [
            (),
            ("--lane", "Z"),
            ("--lane", "A", "--python", "3.14"),
            ("--set", "root-requirements"),
            ("--set", "no-such-set", "--python", "3.14"),
            ("--lane", "A", "--platform", "plan9"),
            ("--lane", "A", "--reuse"),
            ("--lane", "A", "--max-pip", "0"),
        ]
        for argv in cases:
            with self.subTest(argv=argv):
                code, _, _ = self.run_main(*argv)
                self.assertEqual(code, 2)


class ShippedFilesTests(unittest.TestCase):
    def setUp(self):
        protect_globals(self)

    def test_fixtures_are_well_formed_and_named_for_their_content(self):
        paths = sorted(FIXTURES.glob("*.json"))
        self.assertTrue(paths, "no fixtures are shipped")
        for path in paths:
            data = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(data["format"], cl.FIXTURE_FORMAT, path.name)
            self.assertEqual(path.name, cl.fixture_name(data["set"], data["python"], data["platform"]), path.name)
            self.assertTrue(data["runs"], path.name)
            self.assertNotIn(b"\r", path.read_bytes(), f"{path.name} must use LF line endings")

    def test_lane_fixtures_replay_offline(self):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = cl.main(["--lane", "all", "--from-fixtures", str(FIXTURES)])
        if code == 2 and "stale" in err.getvalue():
            self.skipTest("fixtures are older than lanes.json or a requirement file; record them again")
        self.assertEqual(code, 0, out.getvalue() + err.getvalue())
        self.assertIn("RESOLVES", out.getvalue())

    def test_no_index_or_download_strings_are_shipped(self):
        patterns = {
            "a URL": re.compile(r"://"),
            "a download link": re.compile(r"\.whl#"),
            "a file hash": re.compile(r"sha256[=:]", re.IGNORECASE),
            "an index banner": re.compile(r"Looking in (?:indexes|links)"),
            "an index option": re.compile(r"index-url|extra-index|find-links", re.IGNORECASE),
            "a local path": re.compile(r"[A-Za-z]:\\\\?Users|/home/|/Users/"),
            "a signed link": re.compile(r"[?&](?:sig|skoid|sktid)=|\.blob\?", re.IGNORECASE),
            "the path of a retried request": re.compile(r"after connection broken by [^\n]*': /"),
        }
        shipped = sorted(FIXTURES.glob("*.json")) + [LANES, CI_DRAFT]
        for path in shipped:
            text = path.read_text(encoding="utf-8")
            for label, pattern in patterns.items():
                with self.subTest(file=path.name, check=label):
                    self.assertIsNone(pattern.search(text))
        readme = TOOL_DIR / "README.md"
        if readme.is_file():
            self.assertNotIn("://", readme.read_text(encoding="utf-8"))


class CiDraftTests(unittest.TestCase):
    def setUp(self):
        self.text = CI_DRAFT.read_text(encoding="utf-8")

    def test_it_is_a_draft_kept_outside_github(self):
        self.assertIn("draft for maintainer review; not active", self.text.lower())
        self.assertNotIn(".github", CI_DRAFT.resolve().relative_to(REPO_ROOT).parts)

    def test_every_action_is_pinned_to_a_full_commit(self):
        uses = re.findall(r"^\s*(?:-\s*)?uses:\s*(\S+)", self.text, re.MULTILINE)
        self.assertTrue(uses)
        for reference in uses:
            self.assertRegex(reference, r"^[\w.-]+/[\w.-]+@[0-9a-f]{40}$")

    def test_it_says_public_runners_use_the_public_registry(self):
        self.assertIn("public registry", self.text.lower())

    def test_it_runs_the_unit_tests_and_each_lane(self):
        self.assertIn("unittest discover", self.text)
        for lane in ("A", "B", "C"):
            self.assertRegex(self.text, rf"\b{lane}\b")
        self.assertRegex(self.text, r"check_lane\.py\s+--lane")

    def test_it_has_read_only_permissions(self):
        self.assertRegex(self.text, r"(?m)^permissions:\s*\n\s+contents:\s*read\s*$")


if __name__ == "__main__":
    unittest.main()
