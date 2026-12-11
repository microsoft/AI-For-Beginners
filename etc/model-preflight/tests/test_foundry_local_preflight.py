"""Tests for foundry_local_preflight.

Run from the repository root:
    python -m unittest discover -s etc/model-preflight/tests -v

Nothing here starts Foundry Local, downloads a model or reads the clock. The live path is
exercised only through test doubles: a stub runtime for the decision logic, and a hand-written
stand-in for the SDK (_fake_sdk) for the probe itself. Every test that checks a rule is named
test_ plus the rule code, and the README table points at it.
"""

import contextlib
import copy
import datetime as dt
import importlib.metadata
import io
import json
import runpy
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from _support import TOOL_DIR, fixture_path, load_fixture, network_forbidden, scratch_directory

import _fake_sdk
import foundry_local_preflight as fl

ENVIRONMENTS = load_fixture("foundry_local", "environments.json")["environments"]
ALIASES = load_fixture("foundry_local", "aliases.json")["aliases"]
VARIANTS = load_fixture("foundry_local", "variants.json")["variants"]
PROBES = load_fixture("foundry_local", "probe_results.json")["probes"]

CHECKED = dt.date(2026, 12, 11)
MISSING = object()
QWEN = "qwen2.5-0.5b"
QWEN_VARIANT = "qwen2.5-0.5b-instruct-generic-cpu:4"
PINNED = fl.Environment((3, 13, 14), "2.4.1")
PERCEPTRON_LESSON = "lessons/3-NeuralNetworks/03-Perceptron"


def decide(alias, lesson="chat", *, env="pinned_python_3_13", **options):
    """fl.evaluate on a fixture environment and the fixture catalog; options override."""
    chosen = ENVIRONMENTS[env]
    arguments = {
        "python_version": tuple(chosen["python_version"]),
        "sdk_version": chosen["sdk_version"],
        "checked_utc": CHECKED,
        "aliases": ALIASES,
        "variants": VARIANTS,
    }
    arguments.update(options)
    return fl.evaluate(alias, lesson, **arguments)


def apply_changes(record, changes):
    for name, value in (changes or {}).items():
        if value is MISSING:
            record.pop(name, None)
        else:
            record[name] = value


def decide_with(alias, lesson="chat", alias_changes=None, variant_changes=None, **options):
    """decide() on a copy of the catalog in which one alias and its CPU variant are changed."""
    aliases, variants = copy.deepcopy(ALIASES), copy.deepcopy(VARIANTS)
    for record in aliases:
        if record["alias"] == alias:
            apply_changes(record, alias_changes)
    for record in variants:
        if record["alias"] == alias and record["device"] == "Cpu":
            apply_changes(record, variant_changes)
    return decide(alias, lesson, aliases=aliases, variants=variants, **options)


def probe_result(name, **changes):
    result = copy.deepcopy(PROBES[name])
    result.update(changes)
    return result


def codes(result, field="reasons"):
    return [item["code"] for item in result[field]]


class ProbeDouble:
    """Stands for a live probe: records its calls and returns a canned result."""

    def __init__(self, result):
        self.result = result
        self.calls = []

    def __call__(self, variant_id, lesson_kind):
        self.calls.append((variant_id, lesson_kind))
        return copy.deepcopy(self.result)


class StubRuntime:
    """Stands for the live runtime that open_live returns."""

    def __init__(self, probe, *, aliases=None, variants=None, exit_error=None):
        self.probe = probe
        self._catalog = (aliases, variants)
        self._exit_error = exit_error

    def __enter__(self):
        return self

    def __exit__(self, *exc_info):
        if self._exit_error is not None:
            raise self._exit_error
        return False

    def catalog(self):
        return self._catalog


class Opener:
    """Stands for open_live: records the cache folder and hands out a runtime or fails."""

    def __init__(self, runtime=None, error=None):
        self.runtime = runtime
        self.error = error
        self.cache_dirs = []

    def __call__(self, cache_dir):
        self.cache_dirs.append(cache_dir)
        if self.error is not None:
            raise self.error
        return self.runtime


def environment_with(opener):
    return fl.Environment((3, 13, 14), "2.4.1", open_live=opener)


def catalog_arguments():
    return [
        "--catalog-aliases",
        str(fixture_path("foundry_local", "aliases.json")),
        "--catalog-variants",
        str(fixture_path("foundry_local", "variants.json")),
    ]


class FoundryLocalRuleTests(unittest.TestCase):
    """One test per rejection rule. Each starts from a fixture or a one-field change."""

    def assert_only(self, result, code):
        self.assertEqual(codes(result), [code])
        self.assertEqual(result["decision"], "rejected")
        self.assertEqual(fl.EXIT_CODES[result["decision"]], 1)

    def assert_passes_static_checks(self, result):
        self.assertEqual(codes(result), [])
        self.assertEqual(codes(result, "not_executed_reasons"), ["probe_not_run"])

    def test_python_version_unsupported(self):
        self.assert_only(decide(QWEN, env="python_3_10"), "python_version_unsupported")
        without_sdk = decide(QWEN, env="python_3_15_without_sdk")
        self.assert_only(without_sdk, "python_version_unsupported")
        self.assertEqual(codes(without_sdk, "not_executed_reasons"), ["sdk_not_installed"])
        unpinned = decide(QWEN, env="python_3_15_unpinned_install")
        self.assertEqual(codes(unpinned), ["python_version_unsupported", "sdk_outside_pin"])
        for version in ((3, 15, 0), (3, 15, 2), (3, 16, 1), (4, 0, 0), (3, 9, 18), (2, 7, 18)):
            with self.subTest(python=version):
                result = decide(QWEN, python_version=version)
                self.assert_only(result, "python_version_unsupported")
        for name in ("pinned_python_3_11_lower_edge", "pinned_python_3_14_upper_edge"):
            with self.subTest(environment=name):
                self.assert_passes_static_checks(decide(QWEN, env=name))

    def test_sdk_outside_pin(self):
        for name in ("sdk_2_5_0", "sdk_1_2_4_on_python_3_13"):
            with self.subTest(environment=name):
                self.assert_only(decide(QWEN, env=name), "sdk_outside_pin")
        outside = (
            "2.4.0", "2.4.10", "2.4", "2", "2.4.1.1", "2.4.1rc1", "2.4.1.post1", "2.4.1+cpu",
            "2.5.0", "1.2.4", "latest",
        )
        for version in outside:
            with self.subTest(sdk=version):
                self.assert_only(decide(QWEN, sdk_version=version), "sdk_outside_pin")
        for version in ("2.4.1", "2.4.1.0", " 2.4.1 "):
            with self.subTest(accepted=version):
                self.assert_passes_static_checks(decide(QWEN, sdk_version=version))
        result = decide(QWEN, env="sdk_2_5_0")
        self.assertEqual(result["sdk_version"], "2.5.0")
        self.assertEqual(result["sdk_pin"], 'foundry-local-sdk==2.4.1; python_version < "3.15"')

    def test_alias_missing(self):
        result = decide("no-such-alias")
        self.assert_only(result, "alias_missing")
        self.assertIn("no other model is substituted", result["reasons"][0]["message"])
        self.assertIsNone(result["variant_id"])
        self.assert_only(decide("qwen2.5"), "alias_missing")
        self.assert_passes_static_checks(decide("QWEN2.5-0.5B"))
        without_deepseek = [item for item in ALIASES if item["alias"] != "deepseek-r1-1.5b"]
        result = decide("deepseek-r1-1.5b", aliases=without_deepseek)
        self.assert_only(result, "alias_missing")

    def test_source_not_public(self):
        result = decide("example-nonpublic-model")
        self.assert_only(result, "source_not_public")
        self.assertIn("Private", result["reasons"][0]["message"])
        result = decide_with(QWEN, variant_changes={"source": "Local"})
        self.assert_only(result, "source_not_public")
        message = result["reasons"][0]["message"]
        self.assertIn("the CPU variant", message)
        self.assertNotIn("the alias record", message)
        result = decide_with(QWEN, alias_changes={"source": MISSING})
        self.assert_only(result, "source_not_public")
        self.assertIn("not reported", result["reasons"][0]["message"])
        both = decide_with(
            QWEN, alias_changes={"source": "public"}, variant_changes={"source": "PUBLIC"}
        )
        self.assert_passes_static_checks(both)

    def test_license_not_allowed(self):
        result = decide("example-restricted-licence-model")
        self.assert_only(result, "license_not_allowed")
        self.assertIn("LicenseRef-example-restricted", result["reasons"][0]["message"])
        result = decide_with(QWEN, alias_changes={"license": MISSING})
        self.assert_only(result, "license_not_allowed")
        self.assertIn("not reported", result["reasons"][0]["message"])
        self.assertIsNone(result["license"])
        result = decide_with(QWEN, variant_changes={"license": "GPL-3.0"})
        self.assert_only(result, "license_not_allowed")
        self.assertIn("the CPU variant", result["reasons"][0]["message"])
        for licence in ("MIT", "mit", "Apache-2.0", "apache-2.0"):
            with self.subTest(accepted=licence):
                both = decide_with(
                    QWEN, alias_changes={"license": licence}, variant_changes={"license": licence}
                )
                self.assert_passes_static_checks(both)

    def test_no_cpu_variant(self):
        result = decide("deepseek-r1-1.5b")
        self.assert_only(result, "no_cpu_variant")
        self.assertIsNone(result["variant_id"])
        self.assertIsNone(result["download_size_mb"])
        for changes in ({"variantId": MISSING}, {"variantId": "  "}, {"device": "Gpu"}):
            with self.subTest(changes=changes):
                self.assert_only(decide_with(QWEN, variant_changes=changes), "no_cpu_variant")

    def test_download_size_unknown(self):
        result = decide("example-missing-size-model")
        self.assert_only(result, "download_size_unknown")
        self.assertIsNone(result["download_size_mb"])
        for size in (MISSING, None, 0, -5, True, "822"):
            with self.subTest(size=size):
                result = decide_with(QWEN, variant_changes={"fileSizeMb": size})
                self.assert_only(result, "download_size_unknown")
        self.assert_passes_static_checks(decide_with(QWEN, variant_changes={"fileSizeMb": 822.5}))

    def test_tool_flag_false(self):
        result = decide("qwen3-embedding-0.6b", "agent")
        self.assert_only(result, "tool_flag_false")
        self.assertIs(result["tool_flag"], False)
        chat = decide("qwen3-embedding-0.6b", "chat")
        self.assert_passes_static_checks(chat)
        self.assertIs(chat["tool_flag"], False)
        both = decide("deepseek-r1-1.5b", "agent")
        self.assertEqual(codes(both), ["no_cpu_variant", "tool_flag_false"])

    def test_tool_flag_not_reported(self):
        result = decide("phi-4", "agent")
        self.assert_only(result, "tool_flag_not_reported")
        self.assertEqual(result["tool_flag"], "not_reported")
        self.assertEqual(result["download_size_mb"], 10403)
        self.assert_passes_static_checks(decide("phi-4", "chat"))
        for flag in (None, "true", 1):
            with self.subTest(flag=flag):
                result = decide_with(QWEN, "agent", alias_changes={"supportsToolCalling": flag})
                self.assert_only(result, "tool_flag_not_reported")
        flag_removed = decide_with(QWEN, "agent", alias_changes={"supportsToolCalling": MISSING})
        self.assert_only(flag_removed, "tool_flag_not_reported")

    def test_probe_failed(self):
        refusal = decide(QWEN, "agent", probe=ProbeDouble(PROBES["tool_round_trip_refusal"]))
        self.assert_only(refusal, "probe_failed")
        self.assertIn("answer_uses_result", refusal["reasons"][0]["message"])
        markers = decide("qwen3.5-0.8b", "agent", probe=ProbeDouble(PROBES["tool_markers_missing"]))
        self.assert_only(markers, "probe_failed")
        self.assertIn("FoundryLocalException", markers["reasons"][0]["message"])
        self.assertIs(markers["tool_flag"], True)
        empty = decide(QWEN, "chat", probe=ProbeDouble(PROBES["chat_empty_response"]))
        self.assert_only(empty, "probe_failed")
        self.assertIn("empty", empty["reasons"][0]["message"])
        for returned in (None, "ok", 7):
            with self.subTest(returned=returned):
                result = decide(QWEN, "chat", probe=ProbeDouble(returned))
                self.assert_only(result, "probe_failed")
                self.assertIsNone(result["probe"])


class FoundryLocalNotExecutedTests(unittest.TestCase):
    """No Foundry Local, no data or no probe proves nothing. It is never a rejection."""

    def assert_not_executed(self, result, reason_codes):
        self.assertEqual(result["decision"], "not_executed")
        self.assertEqual(result["reasons"], [])
        self.assertEqual(codes(result, "not_executed_reasons"), reason_codes)
        self.assertEqual(fl.EXIT_CODES[result["decision"]], 2)

    def test_sdk_not_installed(self):
        with network_forbidden():
            self.assert_not_executed(decide(QWEN, env="no_sdk_installed"), ["sdk_not_installed"])
            for version in (None, ""):
                with self.subTest(sdk=version):
                    result = decide(QWEN, "agent", sdk_version=version)
                    self.assert_not_executed(result, ["sdk_not_installed"])
            bare = decide(QWEN, sdk_version=None, aliases=None, variants=None)
        self.assert_not_executed(bare, ["sdk_not_installed", "no_catalog_data"])

    def test_no_catalog_data(self):
        for options in ({"aliases": None}, {"aliases": []}, {"variants": None}, {"variants": []}):
            with self.subTest(options=options):
                result = decide(QWEN, **options)
                self.assert_not_executed(result, ["no_catalog_data"])
                self.assertIsNone(result["variant_id"])

    def test_catalog_unreadable(self):
        message = "aliases.json is not readable UTF-8 JSON (JSONDecodeError)"
        result = decide(QWEN, catalog_error=message)
        self.assert_not_executed(result, ["catalog_unreadable"])
        self.assertEqual(result["not_executed_reasons"][0]["message"], message)
        self.assertIsNone(result["variant_id"])

    def test_probe_not_run(self):
        for lesson in ("chat", "agent"):
            with self.subTest(lesson=lesson):
                result = decide(QWEN, lesson)
                self.assert_not_executed(result, ["probe_not_run"])
                self.assertIsNone(result["probe"])
                self.assertEqual(result["variant_id"], QWEN_VARIANT)

    def test_probe_skipped(self):
        double = ProbeDouble(PROBES["variant_not_cached"])
        result = decide("qwen3-0.6b", "agent", probe=double)
        self.assert_not_executed(result, ["probe_skipped"])
        self.assertEqual(double.calls, [("qwen3-0.6b-generic-cpu:4", "agent")])
        self.assertEqual(result["probe"]["status"], "skipped")
        self.assertIn(fl.NOT_CACHED_REASON, result["not_executed_reasons"][0]["message"])

    def test_live_unavailable(self):
        double = ProbeDouble(PROBES["chat_passed"])
        result = decide(QWEN, live_error="RuntimeError: no native library", probe=double)
        self.assert_not_executed(result, ["live_unavailable"])
        self.assertEqual(double.calls, [])
        without_data = decide(QWEN, aliases=None, variants=None, live_error="OSError: gone")
        self.assert_not_executed(without_data, ["live_unavailable"])


class FoundryLocalWarningTests(unittest.TestCase):
    """A warning is shown and never changes the decision."""

    def test_older_family(self):
        variant = "Phi-3-mini-4k-instruct-generic-cpu:3"
        passing = probe_result("chat_passed", variant=variant)
        result = decide("phi-3-mini-4k", probe=ProbeDouble(passing))
        self.assertEqual(result["decision"], "accepted")
        self.assertEqual(codes(result, "warnings"), ["older_family"])
        unprobed = decide("phi-3-mini-4k")
        self.assertEqual(unprobed["decision"], "not_executed")
        self.assertEqual(codes(unprobed, "warnings"), ["older_family"])
        self.assertEqual(decide("phi-4")["warnings"], [])
        self.assertEqual(decide(QWEN)["warnings"], [])

    def test_live_cleanup_failed(self):
        runtime = StubRuntime(
            ProbeDouble(PROBES["chat_passed"]), exit_error=RuntimeError("closing failed")
        )
        result = fl.run(
            QWEN,
            "chat",
            environment_with(Opener(runtime)),
            aliases=ALIASES,
            variants=VARIANTS,
            catalog_error=None,
            live=True,
            cache_dir=None,
            checked_utc=CHECKED,
        )
        self.assertEqual(result["decision"], "accepted")
        self.assertEqual(codes(result, "warnings"), ["live_cleanup_failed"])
        self.assertIn("RuntimeError: closing failed", result["warnings"][0]["message"])


class FoundryLocalDecisionTests(unittest.TestCase):
    def test_a_chat_lesson_is_accepted_only_after_a_passing_probe(self):
        double = ProbeDouble(PROBES["chat_passed"])
        result = decide(QWEN, "chat", probe=double)
        self.assertEqual(result["decision"], "accepted")
        self.assertEqual(result["reasons"], [])
        self.assertEqual(result["not_executed_reasons"], [])
        self.assertEqual(result["probe"]["status"], "passed")
        self.assertEqual(double.calls, [(QWEN_VARIANT, "chat")])

    def test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip(self):
        double = ProbeDouble(PROBES["tool_round_trip_passed"])
        result = decide(QWEN, "agent", probe=double)
        self.assertEqual(result["decision"], "accepted")
        self.assertEqual(double.calls, [(QWEN_VARIANT, "agent")])
        self.assertIn(PERCEPTRON_LESSON, result["probe"]["final_answer"])

    def test_the_facts_come_from_the_cpu_variant_and_the_alias_record(self):
        result = decide(QWEN, "agent")
        self.assertEqual(result["preflight"], "foundry_local")
        self.assertEqual(result["checked_utc"], "2026-12-11")
        self.assertEqual(result["alias"], QWEN)
        self.assertEqual(result["lesson_kind"], "agent")
        self.assertEqual(result["variant_id"], QWEN_VARIANT)
        self.assertEqual(result["device"], "Cpu")
        self.assertEqual(result["download_size_mb"], 822)
        self.assertIs(result["cached"], True)
        self.assertEqual(result["license"], "apache-2.0")
        self.assertEqual(result["source"], "Public")
        self.assertIs(result["tool_flag"], True)
        self.assertEqual(result["python"], "3.13.14")
        self.assertEqual(result["sdk_version"], "2.4.1")
        self.assertEqual(result["sdk_pin"], fl.PIN_REQUIREMENT)

    def test_a_rejection_wins_over_not_executed_and_both_are_listed(self):
        result = decide(QWEN, env="python_3_15_without_sdk")
        self.assertEqual(result["decision"], "rejected")
        self.assertEqual(codes(result), ["python_version_unsupported"])
        self.assertEqual(codes(result, "not_executed_reasons"), ["sdk_not_installed"])
        missing = decide("no-such-alias", env="no_sdk_installed")
        self.assertEqual(missing["decision"], "rejected")
        self.assertEqual(codes(missing, "not_executed_reasons"), ["sdk_not_installed"])

    def test_the_probe_runs_only_after_every_other_check_passes(self):
        double = ProbeDouble(PROBES["chat_passed"])
        blocked = (
            {"alias": "no-such-alias"},
            {"alias": "example-nonpublic-model"},
            {"alias": "deepseek-r1-1.5b"},
            {"alias": QWEN, "env": "python_3_10"},
            {"alias": QWEN, "env": "sdk_2_5_0"},
            {"alias": QWEN, "env": "no_sdk_installed"},
            {"alias": QWEN, "aliases": []},
            {"alias": QWEN, "catalog_error": "unreadable"},
            {"alias": QWEN, "live_error": "RuntimeError: unavailable"},
        )
        for options in blocked:
            with self.subTest(options=options):
                decide(probe=double, **options)
        self.assertEqual(double.calls, [])
        decide(QWEN, probe=double)
        self.assertEqual(len(double.calls), 1)

    def test_a_lesson_kind_other_than_chat_or_agent_is_an_error(self):
        with self.assertRaises(ValueError):
            decide(QWEN, "tutorial")

    def test_the_published_probe_holds_only_documented_fields(self):
        raw = probe_result("chat_passed", api_key="SECRET", cleanup_error="C:\\private\\path")
        result = decide(QWEN, probe=ProbeDouble(raw))
        self.assertEqual(result["decision"], "accepted")
        self.assertTrue(set(result["probe"]) <= set(fl.PROBE_FIELDS))
        self.assertNotIn("SECRET", json.dumps(result))
        self.assertNotIn("private", json.dumps(result))


class FoundryLocalEnvironmentTests(unittest.TestCase):
    def test_each_fixture_environment_has_the_documented_findings(self):
        expected = {
            "pinned_python_3_13": ([], []),
            "pinned_python_3_11_lower_edge": ([], []),
            "pinned_python_3_14_upper_edge": ([], []),
            "python_3_15_without_sdk": (["python_version_unsupported"], ["sdk_not_installed"]),
            "python_3_15_unpinned_install": (
                ["python_version_unsupported", "sdk_outside_pin"],
                [],
            ),
            "python_3_10": (["python_version_unsupported"], []),
            "sdk_2_5_0": (["sdk_outside_pin"], []),
            "sdk_1_2_4_on_python_3_13": (["sdk_outside_pin"], []),
            "no_sdk_installed": ([], ["sdk_not_installed"]),
        }
        self.assertEqual(set(ENVIRONMENTS), set(expected))
        for name, (rejected, not_executed) in expected.items():
            with self.subTest(environment=name):
                chosen = ENVIRONMENTS[name]
                found = fl.environment_findings(
                    tuple(chosen["python_version"]), chosen["sdk_version"]
                )
                self.assertEqual([item["code"] for item in found[0]], rejected)
                self.assertEqual([item["code"] for item in found[1]], not_executed)

    def test_only_a_plain_release_equal_to_the_pin_is_pinned(self):
        for version in ("2.4.1", "2.4.1.0", "2.4.1.0.0", " 2.4.1 "):
            with self.subTest(pinned=version):
                self.assertTrue(fl.is_pinned(version))
        for version in ("2.4.0", "2.4.2", "2.4", "2.4.1rc1", "2.4.1+cpu", "", None, 2.41, "x.y"):
            with self.subTest(not_pinned=version):
                self.assertFalse(fl.is_pinned(version))

    def test_the_python_label_joins_the_numbers(self):
        self.assertEqual(fl.python_label((3, 13, 14)), "3.13.14")
        self.assertEqual(fl.python_label((3, 15)), "3.15")


class FoundryLocalProbeJudgingTests(unittest.TestCase):
    """The probe result is judged on what it proves, never on the catalog flag."""

    def problems(self, result, lesson="agent", variant=QWEN_VARIANT):
        return fl.probe_problems(result, variant, lesson)

    def test_a_passing_probe_has_no_problems(self):
        self.assertEqual(self.problems(PROBES["tool_round_trip_passed"]), [])
        self.assertEqual(self.problems(PROBES["chat_passed"], "chat"), [])
        self.assertEqual(fl.judge_probe(PROBES["chat_passed"], QWEN_VARIANT, "chat"), ([], []))

    def test_the_probe_must_be_the_kind_the_lesson_needs(self):
        found = self.problems(PROBES["chat_passed"], "agent")
        self.assertTrue(any("probe kind" in problem for problem in found))
        found = self.problems(PROBES["tool_round_trip_passed"], "chat")
        self.assertTrue(any("probe kind" in problem for problem in found))

    def test_the_probe_must_have_run_the_variant_the_catalog_chose(self):
        found = self.problems(probe_result("chat_passed", variant="other-model:1"), "chat")
        self.assertEqual(len(found), 1)
        self.assertIn("other-model:1", found[0])
        shouting = probe_result("chat_passed", variant=QWEN_VARIANT.upper())
        self.assertEqual(self.problems(shouting, "chat"), [])

    def test_an_error_is_the_only_extra_problem(self):
        found = self.problems(probe_result("chat_passed", error="RuntimeError: boom"), "chat")
        self.assertEqual(found, ["the probe raised RuntimeError: boom"])

    def test_a_failed_status_is_not_rescued_by_good_checks(self):
        found = self.problems(probe_result("tool_round_trip_passed", status="failed"))
        self.assertEqual(len(found), 1)
        self.assertIn("status", found[0])

    def test_only_the_status_passed_is_accepted(self):
        for lesson, name in (("agent", "tool_round_trip_passed"), ("chat", "chat_passed")):
            for status in ("error", "timeout", "", None, True, 1):
                with self.subTest(lesson=lesson, status=status):
                    found = self.problems(probe_result(name, status=status), lesson)
                    self.assertEqual(len(found), 1)
                    self.assertIn("status", found[0])
            with self.subTest(lesson=lesson, status="missing"):
                result = probe_result(name)
                del result["status"]
                found = self.problems(result, lesson)
                self.assertEqual(len(found), 1)
                self.assertIn("status", found[0])

    def test_every_tool_check_must_be_true(self):
        for name in fl.REQUIRED_TOOL_CHECKS:
            with self.subTest(check=name):
                checks = dict(PROBES["tool_round_trip_passed"]["checks"], **{name: False})
                found = self.problems(probe_result("tool_round_trip_passed", checks=checks))
                self.assertEqual(len(found), 1)
                self.assertIn(name, found[0])
        for checks in (None, {}, "all", {"tool_called": True}):
            with self.subTest(checks=checks):
                found = self.problems(probe_result("tool_round_trip_passed", checks=checks))
                self.assertEqual(len(found), 1)

    def test_a_chat_reply_has_between_1_and_40_words(self):
        for words in (1, 5, 40):
            with self.subTest(accepted=words):
                result = probe_result("chat_passed", word_count=words)
                self.assertEqual(self.problems(result, "chat"), [])
        for words in (0, 41, -1, True, "5", None, 5.0):
            with self.subTest(rejected=words):
                result = probe_result("chat_passed", word_count=words)
                self.assertEqual(len(self.problems(result, "chat")), 1)

    def test_an_empty_chat_reply_is_a_problem(self):
        for response in ("", "   ", None):
            with self.subTest(response=response):
                found = self.problems(probe_result("chat_passed", response=response), "chat")
                self.assertEqual(len(found), 1)
                self.assertIn("empty", found[0])

    def test_a_probe_that_returned_nothing_is_a_failed_probe(self):
        for returned in (None, "ok", 7, []):
            with self.subTest(returned=returned):
                rejected, not_executed = fl.judge_probe(returned, QWEN_VARIANT, "chat")
                self.assertEqual([item["code"] for item in rejected], ["probe_failed"])
                self.assertEqual(not_executed, [])

    def test_a_skipped_probe_is_not_a_rejection(self):
        rejected, not_executed = fl.judge_probe(
            PROBES["variant_not_cached"], "qwen3-0.6b-generic-cpu:4", "agent"
        )
        self.assertEqual(rejected, [])
        self.assertEqual([item["code"] for item in not_executed], ["probe_skipped"])

    def test_the_probe_text_is_cut_to_the_documented_fields_and_length(self):
        raw = probe_result(
            "chat_passed", api_key="SECRET", cleanup_error="C:\\private", error="e" * 800
        )
        clean = fl.sanitise_probe(raw)
        self.assertTrue(set(clean) <= set(fl.PROBE_FIELDS))
        self.assertEqual(len(clean["error"]), fl.ERROR_LIMIT)
        self.assertNotIn("api_key", clean)
        self.assertNotIn("cleanup_error", clean)
        for value in (None, "text", 5, []):
            self.assertIsNone(fl.sanitise_probe(value))


class Rig:
    """A fake SDK with one alias. The probed CPU variant is rig.variant."""

    def __init__(self, turns=None, **behaviour):
        self.calls = []
        self.sessions = []
        model = _fake_sdk.fake_alias(
            self.calls, "example-alias", VARIANT_ID, turns=turns, **behaviour
        )
        self.variant = model.variants[0]
        self.sdk = _fake_sdk.build_sdk(self.calls, [model])
        rig = self

        class RecordingSession(_fake_sdk.ChatSession):
            def __init__(self, target):
                super().__init__(target)
                rig.sessions.append(self)

        self.sdk.ChatSession = RecordingSession

    def probe(self, lesson, variant_id=None):
        return fl.run_probe(self.sdk, self.sdk.manager, variant_id or VARIANT_ID, lesson)

    def open_live(self, cache_dir):
        return fl.open_live_runtime(cache_dir, sdk=self.sdk)

    def forbidden(self):
        return _fake_sdk.forbidden_calls(self.calls)


VARIANT_ID = "example-alias-generic-cpu:1"
GOOD_CALL = '{"topic": "perceptron"}'
GOOD_ANSWER = "The perceptron lesson is " + PERCEPTRON_LESSON + "."


def tool_turns(raw=GOOD_CALL, answer=GOOD_ANSWER, name=fl.TOOL_NAME):
    return [_fake_sdk.call_tool(name, raw), _fake_sdk.say(answer)]


class FoundryLocalLiveProbeTests(unittest.TestCase):
    """The probe the live path runs, driven against a hand-written stand-in for the SDK."""

    def test_a_chat_probe_passes_on_a_short_reply(self):
        rig = Rig(turns=[_fake_sdk.say("Neural networks learn from data.")])
        result = rig.probe("chat")
        self.assertEqual(result["kind"], "chat")
        self.assertEqual(result["variant"], VARIANT_ID)
        self.assertEqual(result["status"], "passed")
        self.assertEqual(result["response"], "Neural networks learn from data.")
        self.assertEqual(result["word_count"], 5)
        self.assertEqual((result["prompt_tokens"], result["completion_tokens"]), (11, 7))
        self.assertEqual(rig.calls, [("load", VARIANT_ID), ("unload", VARIANT_ID)])
        search = rig.sessions[0].options.search
        self.assertEqual((search.temperature, search.max_output_tokens), (0.0, 40))
        asked = rig.variant.requests[0].items[0].parts[0].text
        self.assertEqual(asked, fl.CHAT_PROMPT)
        self.assertEqual(rig.forbidden(), [])

    def test_a_chat_reply_may_be_a_top_level_text_item(self):
        rig = Rig(turns=[[_fake_sdk.TextItem("Neural networks learn patterns")]])
        result = rig.probe("chat")
        self.assertEqual(result["status"], "passed")
        self.assertEqual(result["word_count"], 4)

    def test_a_chat_probe_fails_on_an_empty_or_overlong_reply(self):
        cases = ((_fake_sdk.say(""), "failed"), (_fake_sdk.say(" ".join(["word"] * 41)), "failed"),
                 (_fake_sdk.say(" ".join(["word"] * 40)), "passed"))
        for turn, status in cases:
            with self.subTest(status=status):
                result = Rig(turns=[turn]).probe("chat")
                self.assertEqual(result["status"], status)

    def test_a_tool_probe_completes_the_round_trip(self):
        rig = Rig(turns=tool_turns())
        result = rig.probe("agent")
        self.assertEqual(result["kind"], "tool_round_trip")
        self.assertEqual(result["status"], "passed")
        self.assertEqual(result["checks"], dict.fromkeys(fl.REQUIRED_TOOL_CHECKS, True))
        self.assertEqual(result["tool_call"], {"name": fl.TOOL_NAME, "arguments": GOOD_CALL})
        self.assertIn("03-Perceptron", result["final_answer"])
        first, second = rig.variant.requests
        self.assertIs(first.options.tool_choice, _fake_sdk.ToolChoice.REQUIRED)
        self.assertIs(second.options.tool_choice, _fake_sdk.ToolChoice.NONE)
        sent = second.items[0]
        self.assertIsInstance(sent, _fake_sdk.ToolResultItem)
        self.assertEqual(sent.call_id, "call-1")
        self.assertEqual(
            json.loads(sent.result), {"topic": "perceptron", "lesson": PERCEPTRON_LESSON}
        )
        self.assertEqual(rig.sessions[0].tool_names, [fl.TOOL_NAME])
        self.assertEqual(rig.calls, [("load", VARIANT_ID), ("unload", VARIANT_ID)])
        self.assertEqual(rig.forbidden(), [])

    def test_a_tool_probe_fails_when_the_model_does_not_call_the_tool(self):
        rig = Rig(turns=[_fake_sdk.say("I cannot do that.")])
        result = rig.probe("agent")
        self.assertEqual(result["status"], "failed")
        self.assertEqual(result["checks"], {"tool_called": False})
        self.assertNotIn("tool_call", result)
        self.assertEqual(len(rig.variant.requests), 1)

    def test_a_tool_probe_fails_on_a_wrong_tool_name(self):
        rig = Rig(turns=tool_turns(name="get_weather"))
        result = rig.probe("agent")
        self.assertEqual(result["status"], "failed")
        self.assertIs(result["checks"]["tool_name_ok"], False)
        self.assertNotIn("lookup_found", result["checks"])
        self.assertEqual(len(rig.variant.requests), 1)

    def test_a_tool_probe_fails_on_arguments_outside_the_schema(self):
        invalid = (
            '{"topic": 7}',
            '{"topic": "perceptron", "extra": 1}',
            '{"topic": "  "}',
            '["perceptron"]',
            "not json",
            "",
        )
        for raw in invalid:
            with self.subTest(arguments=raw):
                rig = Rig(turns=tool_turns(raw=raw))
                result = rig.probe("agent")
                self.assertEqual(result["status"], "failed")
                self.assertIs(result["checks"]["arguments_valid"], False)
                self.assertEqual(len(rig.variant.requests), 1)

    def test_a_tool_probe_still_asks_for_an_answer_when_the_topic_is_unknown(self):
        raw = '{"topic": "quantum gardening"}'
        rig = Rig(turns=tool_turns(raw=raw, answer="I could not find it."))
        result = rig.probe("agent")
        self.assertEqual(result["status"], "failed")
        self.assertIs(result["checks"]["lookup_found"], False)
        self.assertIs(result["checks"]["answer_uses_result"], False)
        self.assertEqual(len(rig.variant.requests), 2)
        sent = rig.variant.requests[1].items[0]
        self.assertEqual(json.loads(sent.result), {"error": "topic not found"})

    def test_a_tool_call_may_be_top_level_and_its_arguments_an_object(self):
        call = _fake_sdk.ToolCallItem("call-9", fl.TOOL_NAME, {"topic": "perceptron"})
        rig = Rig(turns=[[call], _fake_sdk.say(GOOD_ANSWER)])
        result = rig.probe("agent")
        self.assertEqual(result["status"], "passed")
        self.assertEqual(result["tool_call"]["arguments"], GOOD_CALL)
        self.assertEqual(rig.variant.requests[1].items[0].call_id, "call-9")

    def test_only_default_text_counts_as_the_answer(self):
        hidden = _fake_sdk.TextItem("notes: 03-Perceptron", _fake_sdk.TextItemType.OTHER)
        shown = _fake_sdk.TextItem("I do not know.")
        rig = Rig(turns=[_fake_sdk.call_tool(fl.TOOL_NAME, GOOD_CALL),
                         [_fake_sdk.MessageItem([hidden, shown])]])
        result = rig.probe("agent")
        self.assertEqual(result["final_answer"], "I do not know.")
        self.assertIs(result["checks"]["answer_uses_result"], False)
        self.assertEqual(result["status"], "failed")

    def test_an_sdk_error_becomes_a_failed_probe_and_the_model_is_unloaded(self):
        for lesson in ("chat", "agent"):
            with self.subTest(lesson=lesson):
                rig = Rig(process_error=RuntimeError("model crashed"))
                result = rig.probe(lesson)
                self.assertEqual(result["status"], "failed")
                self.assertTrue(result["error"].startswith("RuntimeError: model crashed"))
                self.assertEqual(rig.calls, [("load", VARIANT_ID), ("unload", VARIANT_ID)])
        long_error = Rig(process_error=RuntimeError("x" * 800)).probe("chat")["error"]
        self.assertEqual(len(long_error), fl.ERROR_LIMIT)

    def test_a_variant_that_is_not_cached_is_skipped_and_never_loaded(self):
        for lesson in ("chat", "agent"):
            with self.subTest(lesson=lesson):
                rig = Rig(cached=False)
                result = rig.probe(lesson)
                self.assertEqual(result["status"], "skipped")
                self.assertEqual(result["reason"], fl.NOT_CACHED_REASON)
                self.assertEqual(rig.calls, [])
                self.assertEqual(rig.variant.requests, [])

    def test_a_variant_the_sdk_does_not_know_fails_without_loading(self):
        rig = Rig()
        result = rig.probe("chat", variant_id="no-such-variant:1")
        self.assertEqual(result["status"], "failed")
        self.assertIn("the SDK catalog has no variant no-such-variant:1", result["error"])
        self.assertEqual(rig.calls, [])

    def test_a_failed_unload_is_recorded_and_never_published(self):
        rig = Rig(turns=[_fake_sdk.say("Neural networks learn from data.")],
                  unload_error=RuntimeError("unload failed"))
        result = rig.probe("chat")
        self.assertEqual(result["status"], "passed")
        self.assertTrue(result["cleanup_error"].startswith("RuntimeError: unload failed"))
        self.assertNotIn("cleanup_error", fl.sanitise_probe(result))

    def test_the_test_double_records_a_forbidden_call(self):
        rig = Rig()
        with self.assertRaises(AssertionError):
            rig.variant.download()
        with self.assertRaises(AssertionError):
            rig.sdk.manager.start_web_service()
        self.assertEqual(
            rig.forbidden(), [("download", VARIANT_ID), ("start_web_service",)]
        )


class FoundryLocalLiveCatalogTests(unittest.TestCase):
    def read(self, **behaviour):
        rig = Rig(**behaviour)
        return fl.catalog_from_sdk(rig.sdk, rig.sdk.manager)

    def test_the_sdk_catalog_is_read_in_the_shape_of_the_cli_export(self):
        calls = []
        model = _fake_sdk.fake_alias(
            calls, "example-alias", VARIANT_ID, size_mb=500, gpu_variant_id="example-alias-gpu:1"
        )
        sdk = _fake_sdk.build_sdk(calls, [model])
        aliases, variants = fl.catalog_from_sdk(sdk, sdk.manager)
        common = {"alias": "example-alias", "source": "Public", "executionProvider": "TestProvider",
                  "license": "MIT"}
        self.assertEqual(
            aliases,
            [dict(common, id=VARIANT_ID, device="Cpu", fileSizeMb=500, cached=True,
                  supportsToolCalling=True)],
        )
        self.assertEqual(
            variants,
            [
                dict(common, variantId=VARIANT_ID, device="Cpu", fileSizeMb=500, cached=True),
                dict(common, variantId="example-alias-gpu:1", device="Gpu", fileSizeMb=250,
                     cached=False),
            ],
        )
        outcome = fl.check_catalog("example-alias", "agent", aliases, variants)
        self.assertEqual(outcome.reasons, [])
        self.assertEqual(outcome.facts["variant_id"], VARIANT_ID)
        self.assertEqual(sdk.calls, [])

    def test_a_flag_the_sdk_does_not_report_is_left_out(self):
        aliases, variants = self.read(tool_flag=None)
        self.assertNotIn("supportsToolCalling", aliases[0])
        outcome = fl.check_catalog("example-alias", "agent", aliases, variants)
        self.assertEqual([r["code"] for r in outcome.reasons], ["tool_flag_not_reported"])
        aliases, variants = self.read(tool_flag=False)
        outcome = fl.check_catalog("example-alias", "agent", aliases, variants)
        self.assertEqual([r["code"] for r in outcome.reasons], ["tool_flag_false"])

    def test_a_size_the_sdk_does_not_report_is_left_out(self):
        aliases, variants = self.read(size_mb=None)
        self.assertNotIn("fileSizeMb", variants[0])
        outcome = fl.check_catalog("example-alias", "chat", aliases, variants)
        self.assertEqual([r["code"] for r in outcome.reasons], ["download_size_unknown"])

    def test_a_catalog_that_is_not_the_public_one_is_not_public(self):
        calls = []
        model = _fake_sdk.fake_alias(calls, "example-alias", VARIANT_ID)
        sdk = _fake_sdk.build_sdk(calls, [model], catalog_type=_fake_sdk.CatalogType.LOCAL)
        aliases, variants = fl.catalog_from_sdk(sdk, sdk.manager)
        self.assertEqual({record["source"] for record in aliases + variants}, {"Local"})
        outcome = fl.check_catalog("example-alias", "chat", aliases, variants)
        self.assertEqual([r["code"] for r in outcome.reasons], ["source_not_public"])


class FoundryLocalLiveRuntimeTests(unittest.TestCase):
    def test_the_runtime_initialises_the_sdk_in_process_and_closes_it(self):
        rig = Rig()
        with fl.open_live_runtime(None, sdk=rig.sdk) as runtime:
            self.assertIsInstance(runtime, fl.LiveRuntime)
            self.assertEqual(rig.calls, [("initialize", "ai4beg-preflight", None)])
        self.assertEqual(rig.calls[-1], ("close",))
        rig = Rig()
        with fl.open_live_runtime("cache-folder", sdk=rig.sdk):
            pass
        self.assertEqual(rig.calls[0], ("initialize", "ai4beg-preflight", "cache-folder"))
        self.assertEqual(rig.forbidden(), [])

    def test_the_runtime_closes_the_sdk_when_the_body_fails(self):
        rig = Rig()
        with self.assertRaises(KeyError):
            with fl.open_live_runtime(None, sdk=rig.sdk):
                raise KeyError("boom")
        self.assertEqual(rig.calls[-1], ("close",))

    def test_a_failed_initialisation_is_raised_and_nothing_is_closed(self):
        calls = []
        sdk = _fake_sdk.build_sdk(calls, init_error=RuntimeError("native library missing"))
        with self.assertRaises(RuntimeError):
            with fl.open_live_runtime(None, sdk=sdk):
                self.fail("the runtime should not open")
        self.assertNotIn(("close",), calls)

    def test_the_sdk_is_imported_only_when_a_runtime_is_opened(self):
        rig = Rig()
        importer = mock.Mock(return_value=rig.sdk)
        with mock.patch.object(fl, "importlib", SimpleNamespace(import_module=importer)):
            with fl.open_live_runtime(None):
                pass
        importer.assert_called_once_with("foundry_local_sdk")
        missing = mock.Mock(side_effect=ModuleNotFoundError("No module named 'foundry_local_sdk'"))
        with mock.patch.object(fl, "importlib", SimpleNamespace(import_module=missing)):
            with self.assertRaises(ModuleNotFoundError):
                with fl.open_live_runtime(None):
                    self.fail("the runtime should not open")


class FoundryLocalCommandLineTests(unittest.TestCase):
    def cli(self, alias, lesson, *extra, env=PINNED, catalog=True):
        argv = ["--alias", alias, "--lesson", lesson]
        if catalog:
            argv += catalog_arguments()
        out, err = io.StringIO(), io.StringIO()
        with network_forbidden():
            code = fl.main(argv + list(extra), environment=env, stdout=out, stderr=err,
                           today=CHECKED)
        return code, out.getvalue(), err.getvalue()

    def parse_error(self, argv):
        err = io.StringIO()
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as raised:
            fl.main(argv, environment=PINNED, stdout=io.StringIO(), stderr=io.StringIO())
        self.assertEqual(raised.exception.code, 2)

    def test_exit_code_2_with_json_and_a_plain_message_when_no_probe_was_run(self):
        code, out, err = self.cli(QWEN, "chat")
        self.assertEqual(code, 2)
        result = json.loads(out)
        self.assertEqual(result["decision"], "not_executed")
        self.assertEqual(codes(result, "not_executed_reasons"), ["probe_not_run"])
        self.assertIn("NOT EXECUTED", err)
        self.assertIn("nothing was downloaded", err)

    def test_exit_code_1_when_a_rule_rejects_the_alias(self):
        for alias, lesson, expected in (
            ("no-such-alias", "chat", ["alias_missing"]),
            ("example-nonpublic-model", "chat", ["source_not_public"]),
            ("phi-4", "agent", ["tool_flag_not_reported"]),
        ):
            with self.subTest(alias=alias):
                code, out, err = self.cli(alias, lesson)
                self.assertEqual(code, 1)
                self.assertEqual(codes(json.loads(out)), expected)
                self.assertIn("REJECTED", err)

    def test_exit_code_0_when_the_live_probe_double_passes(self):
        runtime = StubRuntime(ProbeDouble(PROBES["chat_passed"]))
        opener = Opener(runtime)
        code, out, err = self.cli(
            QWEN, "chat", "--live", "--cache-dir", "cache-folder", env=environment_with(opener)
        )
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["decision"], "accepted")
        self.assertIn("Decision: ACCEPTED", err)
        self.assertEqual(opener.cache_dirs, ["cache-folder"])
        self.assertEqual(runtime.probe.calls, [(QWEN_VARIANT, "chat")])

    def test_a_live_run_without_catalog_files_reads_the_catalog_from_the_runtime(self):
        runtime = StubRuntime(
            ProbeDouble(PROBES["chat_passed"]), aliases=ALIASES, variants=VARIANTS
        )
        code, out, _ = self.cli(QWEN, "chat", "--live", env=environment_with(Opener(runtime)),
                                catalog=False)
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["variant_id"], QWEN_VARIANT)

    def test_a_live_runtime_that_cannot_open_is_not_executed(self):
        def failing_probe(variant_id, lesson_kind):
            raise RuntimeError("probe crashed")

        cases = {
            "no live runtime": (fl.Environment((3, 13, 14), "2.4.1"),
                                "this environment offers no live runtime"),
            "open fails": (environment_with(Opener(error=OSError("native library missing"))),
                           "OSError: native library missing"),
            "probe raises": (environment_with(Opener(StubRuntime(failing_probe))),
                             "RuntimeError: probe crashed"),
        }
        for name, (env, expected) in cases.items():
            with self.subTest(case=name):
                code, out, _ = self.cli(QWEN, "chat", "--live", env=env)
                self.assertEqual(code, 2)
                result = json.loads(out)
                self.assertEqual(result["reasons"], [])
                self.assertEqual(codes(result, "not_executed_reasons"), ["live_unavailable"])
                self.assertIn(expected, result["not_executed_reasons"][0]["message"])

    def test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened(self):
        opener = Opener(error=AssertionError("the live runtime must not be opened"))
        bare = fl.Environment((3, 13, 14), None, open_live=opener)
        for extra in ((), ("--live",)):
            with self.subTest(extra=extra):
                code, out, err = self.cli(QWEN, "agent", *extra, env=bare)
                self.assertEqual(code, 2)
                result = json.loads(out)
                self.assertEqual(result["reasons"], [])
                self.assertEqual(codes(result, "not_executed_reasons"), ["sdk_not_installed"])
                self.assertIn("NOT EXECUTED", err)
        self.assertEqual(opener.cache_dirs, [])
        code, out, _ = self.cli(QWEN, "chat", env=bare, catalog=False)
        self.assertEqual(code, 2)
        self.assertEqual(codes(json.loads(out), "not_executed_reasons"),
                         ["sdk_not_installed", "no_catalog_data"])

    def test_a_runtime_that_fails_to_close_keeps_the_result_and_warns(self):
        runtime = StubRuntime(ProbeDouble(PROBES["chat_passed"]),
                              exit_error=RuntimeError("closing failed"))
        code, out, err = self.cli(QWEN, "chat", "--live", env=environment_with(Opener(runtime)))
        self.assertEqual(code, 0)
        self.assertEqual(codes(json.loads(out), "warnings"), ["live_cleanup_failed"])
        self.assertIn("warning, live_cleanup_failed", err)

    def test_a_command_line_that_cannot_be_parsed_exits_2(self):
        aliases = str(fixture_path("foundry_local", "aliases.json"))
        cases = {
            "no alias": ["--lesson", "chat"],
            "blank alias": ["--alias", "  ", "--lesson", "chat"],
            "no lesson": ["--alias", QWEN],
            "unknown lesson": ["--alias", QWEN, "--lesson", "tutorial"],
            "one catalog file only": ["--alias", QWEN, "--lesson", "chat",
                                      "--catalog-aliases", aliases],
            "cache folder without live": ["--alias", QWEN, "--lesson", "chat",
                                          "--cache-dir", "cache"],
        }
        for name, argv in cases.items():
            with self.subTest(case=name):
                self.parse_error(argv)

    def test_a_catalog_file_that_cannot_be_read_is_not_executed(self):
        good = fixture_path("foundry_local", "variants.json")
        with scratch_directory() as folder:
            broken = Path(folder) / "aliases.json"
            cases = {
                "invalid JSON": "{not json",
                "wrong shape": '{"aliases": "none"}',
                "not objects": "[1, 2, 3]",
            }
            for name, text in cases.items():
                with self.subTest(case=name):
                    broken.write_text(text, encoding="utf-8")
                    code, out, _ = self.cli(
                        QWEN, "chat", "--catalog-aliases", str(broken),
                        "--catalog-variants", str(good), catalog=False)
                    self.assertEqual(code, 2)
                    self.assertEqual(codes(json.loads(out), "not_executed_reasons"),
                                     ["catalog_unreadable"])
            with self.subTest(case="missing file"):
                code, out, _ = self.cli(
                    QWEN, "chat", "--catalog-aliases", str(Path(folder) / "absent.json"),
                    "--catalog-variants", str(good), catalog=False)
                self.assertEqual(code, 2)
                self.assertIn("does not exist", out)

    def test_a_catalog_file_may_be_a_bare_list(self):
        with scratch_directory() as folder:
            aliases = Path(folder) / "aliases.json"
            variants = Path(folder) / "variants.json"
            aliases.write_text(json.dumps(ALIASES), encoding="utf-8")
            variants.write_text(json.dumps(VARIANTS), encoding="utf-8")
            code, out, _ = self.cli(QWEN, "chat", "--catalog-aliases", str(aliases),
                                    "--catalog-variants", str(variants), catalog=False)
        self.assertEqual(code, 2)
        self.assertEqual(codes(json.loads(out), "not_executed_reasons"), ["probe_not_run"])

    def test_the_output_file_matches_stdout(self):
        with scratch_directory() as folder:
            target = Path(folder) / "result.json"
            code, out, _ = self.cli(QWEN, "chat", "--output", str(target))
            self.assertEqual(code, 2)
            self.assertEqual(target.read_text(encoding="utf-8"), out)

    def test_an_output_path_that_cannot_be_written_exits_2(self):
        with scratch_directory() as folder:
            code, _, err = self.cli("no-such-alias", "chat", "--output", str(folder))
        self.assertEqual(code, 2)
        self.assertIn("Could not write", err)

    def test_non_ascii_text_keeps_stdout_and_stderr_ascii(self):
        code, out, err = self.cli("caf\u00e9-\u03bb", "chat")
        self.assertEqual(code, 1)
        self.assertTrue(out.isascii())
        self.assertTrue(err.isascii())
        self.assertEqual(json.loads(out)["alias"], "caf\u00e9-\u03bb")

    def test_the_environment_is_detected_when_none_is_given(self):
        out, err = io.StringIO(), io.StringIO()
        argv = ["--alias", "no-such-alias", "--lesson", "chat"] + catalog_arguments()
        with mock.patch.object(fl, "detect_environment", return_value=PINNED) as detect:
            with network_forbidden():
                code = fl.main(argv, stdout=out, stderr=err, today=CHECKED)
        detect.assert_called_once_with()
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(out.getvalue())["python"], "3.13.14")

    def test_the_installed_sdk_is_looked_up_by_its_real_package_name(self):
        with mock.patch.object(importlib.metadata, "version", return_value="2.4.1") as version:
            environment = fl.detect_environment()
        version.assert_called_once_with("foundry-local-sdk")
        self.assertEqual(environment.sdk_version, "2.4.1")
        self.assertEqual(environment.python_version, tuple(sys.version_info[:3]))
        self.assertIs(environment.open_live, fl.open_live_runtime)
        missing = importlib.metadata.PackageNotFoundError("foundry-local-sdk")
        with mock.patch.object(importlib.metadata, "version", side_effect=missing):
            self.assertIsNone(fl.detect_environment().sdk_version)

    def test_a_live_run_with_the_fake_sdk_is_accepted_and_never_downloads(self):
        rig = Rig(turns=tool_turns())
        code, out, _ = self.cli("example-alias", "agent", "--live",
                                env=environment_with(rig.open_live), catalog=False)
        self.assertEqual(code, 0)
        result = json.loads(out)
        self.assertEqual(result["decision"], "accepted")
        self.assertEqual(result["variant_id"], VARIANT_ID)
        self.assertEqual(
            rig.calls,
            [("initialize", "ai4beg-preflight", None), ("load", VARIANT_ID),
             ("unload", VARIANT_ID), ("close",)],
        )
        self.assertEqual(rig.forbidden(), [])

    def test_a_live_run_leaves_an_uncached_variant_alone(self):
        rig = Rig(cached=False)
        code, out, _ = self.cli("example-alias", "chat", "--live",
                                env=environment_with(rig.open_live), catalog=False)
        self.assertEqual(code, 2)
        self.assertEqual(codes(json.loads(out), "not_executed_reasons"), ["probe_skipped"])
        self.assertEqual(rig.calls, [("initialize", "ai4beg-preflight", None), ("close",)])
        self.assertEqual(rig.forbidden(), [])

    def test_a_live_run_rejects_a_model_that_refuses_the_tool(self):
        rig = Rig(turns=[_fake_sdk.say("I cannot do that.")])
        code, out, _ = self.cli("example-alias", "agent", "--live",
                                env=environment_with(rig.open_live), catalog=False)
        self.assertEqual(code, 1)
        self.assertEqual(codes(json.loads(out)), ["probe_failed"])
        self.assertEqual(rig.calls[-2:], [("unload", VARIANT_ID), ("close",)])

    def test_a_live_run_loads_nothing_when_a_static_rule_already_rejects(self):
        rig = Rig(tool_flag=None)
        code, out, _ = self.cli("example-alias", "agent", "--live",
                                env=environment_with(rig.open_live), catalog=False)
        self.assertEqual(code, 1)
        self.assertEqual(codes(json.loads(out)), ["tool_flag_not_reported"])
        self.assertEqual(rig.calls, [("initialize", "ai4beg-preflight", None), ("close",)])

    def test_a_live_run_whose_sdk_fails_to_initialise_is_not_executed(self):
        calls = []
        sdk = _fake_sdk.build_sdk(calls, init_error=RuntimeError("native library missing"))
        opener = environment_with(lambda cache_dir: fl.open_live_runtime(cache_dir, sdk=sdk))
        code, out, _ = self.cli("example-alias", "chat", "--live", env=opener, catalog=False)
        self.assertEqual(code, 2)
        result = json.loads(out)
        self.assertEqual(codes(result, "not_executed_reasons"), ["live_unavailable"])
        self.assertIn("native library missing", result["not_executed_reasons"][0]["message"])
        self.assertNotIn(("close",), calls)

    def test_running_the_file_exits_with_the_decision_code(self):
        script = TOOL_DIR / "foundry_local_preflight.py"
        argv = [script.name, "--alias", "no-such-alias", "--lesson", "chat"] + catalog_arguments()
        out, err = io.StringIO(), io.StringIO()
        with mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(out):
            with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as raised:
                runpy.run_path(str(script), run_name="__main__")
        self.assertEqual(raised.exception.code, 1)
        # The interpreter and SDK are those of the machine running the tests, so only the
        # rule that does not depend on them is asserted.
        self.assertIn("alias_missing", codes(json.loads(out.getvalue())))


if __name__ == "__main__":
    unittest.main()
