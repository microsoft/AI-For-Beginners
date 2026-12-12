"""Tests for lifecycle_preflight.

Run from the repository root:
    python -m unittest discover -s etc/model-preflight/tests -v

No test reads the clock. Each one names its reference date; the fixtures use 2026-12-11,
which gives the cutoff 2027-06-11. Every test that checks a rejection rule is named
test_ plus the rule code, and the README table points at it.
"""

import contextlib
import copy
import datetime as dt
import io
import json
import runpy
import sys
import unittest
from pathlib import Path
from unittest import mock

from _support import TOOL_DIR, fixture_path, load_fixture, network_forbidden, scratch_directory

import lifecycle_preflight as lp

REFERENCE = dt.date(2026, 12, 11)
CUTOFF = dt.date(2027, 6, 11)
REVIEWER = "Example Reviewer"
MISSING = object()

SAMPLES = load_fixture("lifecycle", "inventory_eligible.json")["samples"]
RECORDS = load_fixture("lifecycle", "records.json")["records"]
BASE_SAMPLE = SAMPLES[0]
BASE_RECORD = next(item for item in RECORDS if item["model"] == "example-chat-model")


def changed(original, **changes):
    """A deep copy of original with the fields set, or deleted when the value is MISSING."""
    clone = copy.deepcopy(original)
    for name, value in changes.items():
        if value is MISSING:
            clone.pop(name, None)
        else:
            clone[name] = value
    return clone


def sample(**changes):
    return changed(BASE_SAMPLE, **changes)


def record(**changes):
    return changed(BASE_RECORD, **changes)


def records_with(model, **changes):
    """All fixture records, with the changes applied to the records of one model."""
    return [
        changed(item, **changes) if item["model"] == model else copy.deepcopy(item)
        for item in RECORDS
    ]


def review(target=None, records=None, reference=REFERENCE):
    return lp.evaluate_sample(
        sample() if target is None else target,
        [record()] if records is None else records,
        reference,
        REVIEWER,
    )


def codes(result):
    return [reason["code"] for reason in result["reasons"]]


def evaluate_fixture(inventory_name, records_name="records.json"):
    samples = lp.samples_from_document(load_fixture("lifecycle", inventory_name))
    records, authenticated = lp.lifecycle_from_document(load_fixture("lifecycle", records_name))
    return lp.evaluate_inventory(
        samples, records, REFERENCE, REVIEWER, authenticated=authenticated
    )


def by_stem(result):
    """The review records of a fixture run, keyed by the file name of the sample."""
    return {Path(item["sample_path"]).stem: item for item in result["review_records"]}


class LifecycleRuleTests(unittest.TestCase):
    """Each test makes one change to an accepted sample or record and expects one reason."""

    def assert_only(self, result, code, kind):
        self.assertEqual(codes(result), [code])
        self.assertEqual(result["reasons"][0]["kind"], kind)
        self.assertEqual(result["decision"], "rejected")
        self.assertEqual(result["rejection_kind"], kind)
        self.assertIsNone(result["next_review"])

    def assert_accepted(self, result):
        self.assertEqual(codes(result), [])
        self.assertEqual(result["decision"], "accepted")
        self.assertIsNone(result["rejection_kind"])

    def test_the_unchanged_base_is_accepted(self):
        self.assert_accepted(review())

    def test_inventory_incomplete(self):
        for name in ("sample_path", "model", "location", "deployment_type"):
            with self.subTest(missing=name):
                result = review(sample(**{name: MISSING}))
                self.assert_only(result, "inventory_incomplete", "unverified")
        result = review(sample(model="  "))
        self.assert_only(result, "inventory_incomplete", "unverified")
        result = review(sample(dependencies="grader"))
        self.assert_only(result, "inventory_incomplete", "unverified")
        result = review(sample(dependencies=["example-grader-model"]))
        self.assert_only(result, "inventory_incomplete", "unverified")

    def test_version_not_exact(self):
        for version in ("latest", "default", "auto", "*", "", " LATEST ", MISSING):
            with self.subTest(version=version):
                result = review(sample(version=version))
                self.assert_only(result, "version_not_exact", "unverified")

    def test_upgrade_policy_missing(self):
        for policy in ("", "  ", MISSING):
            with self.subTest(policy=policy):
                result = review(sample(upgrade_policy=policy))
                self.assert_only(result, "upgrade_policy_missing", "unverified")

    def test_upgrade_policy_not_pinned(self):
        for policy in ("auto-upgrade", "follow-default", "latest"):
            with self.subTest(policy=policy):
                result = review(sample(upgrade_policy=policy))
                self.assert_only(result, "upgrade_policy_not_pinned", "excluded")
        for policy in ("none", "None", "NONE", "NoAutoUpgrade"):
            with self.subTest(pinned=policy):
                self.assert_accepted(review(sample(upgrade_policy=policy)))

    def test_no_lifecycle_record(self):
        result = review(sample(model="example-unknown-model"))
        self.assert_only(result, "no_lifecycle_record", "unverified")
        result = review(sample(version="2026-09-02"))
        self.assert_only(result, "no_lifecycle_record", "unverified")
        self.assert_only(review(records=[]), "no_lifecycle_record", "unverified")

    def test_wrong_region(self):
        result = review(sample(location="westeurope"))
        self.assert_only(result, "wrong_region", "unverified")
        self.assert_accepted(review(sample(location="SwedenCentral")))

    def test_wrong_deployment_type(self):
        result = review(sample(deployment_type="Standard"))
        self.assert_only(result, "wrong_deployment_type", "unverified")
        both = review(sample(location="westeurope", deployment_type="Standard"))
        self.assertEqual(codes(both), ["wrong_region", "wrong_deployment_type"])

    def test_contradictory_records(self):
        for changes in ({"retirement_date": "2028-05-01"}, {"stage": "Preview"}):
            with self.subTest(changes=changes):
                result = review(records=[record(), record(**changes)])
                self.assert_only(result, "contradictory_records", "unverified")
        older = record(checked_utc="2026-12-01", sources=["https://example.invalid/older-export"])
        for records in ([older, record()], [record(), older]):
            result = review(records=records)
            self.assert_accepted(result)
            self.assertEqual(result["sources"], BASE_RECORD["sources"])

    def test_stage_unrecognised(self):
        for stage in ("Stable", "", "Beta", "Production", MISSING):
            with self.subTest(stage=stage):
                result = review(records=[record(stage=stage)])
                self.assert_only(result, "stage_unrecognised", "unverified")
        for stage in ("GenerallyAvailable", "generally available", "GA"):
            with self.subTest(accepted=stage):
                self.assert_accepted(review(records=[record(stage=stage)]))

    def test_stage_preview(self):
        for stage in ("Preview", "Public preview", "preview"):
            with self.subTest(stage=stage):
                result = review(records=[record(stage=stage)])
                self.assert_only(result, "stage_preview", "excluded")

    def test_stage_legacy(self):
        for stage in ("Legacy", "legacy"):
            with self.subTest(stage=stage):
                result = review(records=[record(stage=stage)])
                self.assert_only(result, "stage_legacy", "excluded")

    def test_stage_not_ga(self):
        for stage in ("Deprecating", "Deprecated", "Retired"):
            with self.subTest(stage=stage):
                result = review(records=[record(stage=stage)])
                self.assert_only(result, "stage_not_ga", "excluded")

    def test_unknown_deprecation_date(self):
        for value in (MISSING, None, "", "soon", 20271001, "2027-02-30", True):
            with self.subTest(value=value):
                result = review(records=[record(deprecation_date=value)])
                self.assert_only(result, "unknown_deprecation_date", "unverified")

    def test_unknown_retirement_date(self):
        for value in (MISSING, None, "", "soon", 20280401, "2028-02-30", True):
            with self.subTest(value=value):
                result = review(records=[record(retirement_date=value)])
                self.assert_only(result, "unknown_retirement_date", "unverified")

    def test_deprecation_not_after_cutoff(self):
        for value in ("2027-06-11", "2027-06-10", "2026-12-15"):
            with self.subTest(value=value):
                result = review(records=[record(deprecation_date=value)])
                self.assert_only(result, "deprecation_not_after_cutoff", "excluded")
        bound = record(deprecation_date="2027-06-11", deprecation_lower_bound=True)
        result = review(records=[bound])
        self.assert_only(result, "deprecation_not_after_cutoff", "unverified")

    def test_retirement_not_after_cutoff(self):
        for value in ("2027-06-11", "2027-06-10", "2027-06-08T00:00:00Z"):
            with self.subTest(value=value):
                result = review(records=[record(retirement_date=value)])
                self.assert_only(result, "retirement_not_after_cutoff", "excluded")
        bound = record(retirement_date="2027-06-11", retirement_lower_bound=True)
        result = review(records=[bound])
        self.assert_only(result, "retirement_not_after_cutoff", "unverified")

    def test_lower_bound_not_applicable(self):
        flagged = {"deprecation_lower_bound": True}
        for changes in (
            {"cloud": "sovereign"},
            {"cloud": MISSING},
            {"fine_tuned": True},
            {"fine_tuned": MISSING},
        ):
            with self.subTest(changes=changes):
                result = review(records=[record(**flagged, **changes)])
                self.assert_only(result, "lower_bound_not_applicable", "unverified")
        self.assert_accepted(review(records=[record(**flagged)]))
        self.assert_accepted(review(records=[record(retirement_lower_bound=True)]))

    def test_milestone_evidence_missing(self):
        result = review(records=[record(deprecation_evidence=" ")])
        self.assert_only(result, "milestone_evidence_missing", "unverified")
        message = result["reasons"][0]["message"]
        self.assertIn("deprecation", message)
        self.assertNotIn("retirement", message)
        result = review(records=[record(retirement_evidence=MISSING)])
        self.assert_only(result, "milestone_evidence_missing", "unverified")
        self.assertNotIn("deprecation", result["reasons"][0]["message"])
        both = review(records=[record(deprecation_evidence="", retirement_evidence="")])
        self.assert_only(both, "milestone_evidence_missing", "unverified")
        self.assertIn("deprecation", both["reasons"][0]["message"])
        self.assertIn("retirement", both["reasons"][0]["message"])

    def test_sources_missing(self):
        for sources in ([], None, [" "], "", MISSING):
            with self.subTest(sources=sources):
                result = review(records=[record(sources=sources)])
                self.assert_only(result, "sources_missing", "unverified")
        self.assert_accepted(review(records=[record(sources=BASE_RECORD["sources"][0])]))

    def test_check_date_invalid(self):
        for checked in (MISSING, None, "yesterday", "2026-12-12"):
            with self.subTest(checked=checked):
                result = review(records=[record(checked_utc=checked)])
                self.assert_only(result, "check_date_invalid", "unverified")

    def test_check_date_stale(self):
        result = review(records=[record(checked_utc="2026-11-10")])
        self.assert_only(result, "check_date_stale", "unverified")
        for checked in ("2026-11-11", "2026-12-11"):
            with self.subTest(accepted=checked):
                self.assert_accepted(review(records=[record(checked_utc=checked)]))
        # One calendar month before 2027-03-31 is the clamped 2027-02-28.
        reference = dt.date(2027, 3, 31)
        on_time = review(records=[record(checked_utc="2027-02-28")], reference=reference)
        self.assert_accepted(on_time)
        late = review(records=[record(checked_utc="2027-02-27")], reference=reference)
        self.assert_only(late, "check_date_stale", "unverified")

    def test_alias_moved_version(self):
        result = review(sample(resolved_version="2026-12-01"))
        self.assert_only(result, "alias_moved_version", "excluded")
        for resolved in ("2026-09-01", "", MISSING):
            with self.subTest(resolved=resolved):
                self.assert_accepted(review(sample(resolved_version=resolved)))

    def test_ineligible_dependency(self):
        grader_sample = SAMPLES[1]
        self.assert_accepted(review(grader_sample, RECORDS))
        cases = (
            ({"stage": "Preview"}, "stage_preview", "excluded"),
            ({"sources": []}, "sources_missing", "unverified"),
        )
        for changes, dependency_code, kind in cases:
            with self.subTest(dependency_code=dependency_code):
                result = review(grader_sample, records_with("example-grader-model", **changes))
                self.assert_only(result, "ineligible_dependency", kind)
                dependency = result["dependencies"][0]
                self.assertEqual(dependency["role"], "grader")
                self.assertEqual(dependency["decision"], "rejected")
                self.assertEqual([r["code"] for r in dependency["reasons"]], [dependency_code])
                self.assertIn(dependency_code, result["reasons"][0]["message"])


class LifecycleTableTests(unittest.TestCase):
    def test_every_rule_has_a_kind_and_a_summary(self):
        for code, (kind, summary) in lp.RULES.items():
            with self.subTest(code=code):
                self.assertIn(kind, (lp.EXCLUDED, lp.UNVERIFIED))
                self.assertTrue(summary.strip())

    def test_every_not_executed_reason_has_a_summary(self):
        for code, summary in lp.NOT_EXECUTED_REASONS.items():
            with self.subTest(code=code):
                self.assertTrue(summary.strip())

    def test_exit_codes(self):
        self.assertEqual(lp.EXIT_CODES, {"accepted": 0, "rejected": 1, "not_executed": 2})


class LifecycleNotExecutedTests(unittest.TestCase):
    """No data, no sign-in or an unreadable file proves nothing. It is not a rejection."""

    def run_inventory(self, samples=None, records=None, **options):
        with network_forbidden():
            return lp.evaluate_inventory(
                SAMPLES if samples is None else samples,
                RECORDS if records is None else records,
                REFERENCE,
                REVIEWER,
                **options,
            )

    def assert_not_executed(self, result, reason_codes):
        self.assertEqual(result["decision"], "not_executed")
        self.assertEqual([r["code"] for r in result["not_executed_reasons"]], reason_codes)
        self.assertEqual(result["review_records"], [])
        self.assertEqual(result["summary"], {"samples": 0, "accepted": 0, "rejected": 0})
        self.assertEqual(result["network_calls"], 0)
        self.assertEqual(lp.EXIT_CODES[result["decision"]], 2)

    def test_no_inventory(self):
        self.assert_not_executed(self.run_inventory(samples=[]), ["no_inventory"])

    def test_no_lifecycle_data(self):
        self.assert_not_executed(self.run_inventory(records=[]), ["no_lifecycle_data"])

    def test_not_authenticated(self):
        result = self.run_inventory(authenticated=False)
        self.assert_not_executed(result, ["not_authenticated"])
        for authenticated in (True, None):
            with self.subTest(authenticated=authenticated):
                evaluated = self.run_inventory(authenticated=authenticated)
                self.assertEqual(evaluated["decision"], "accepted")

    def test_data_unreadable(self):
        result = self.run_inventory(samples=[], load_errors={"inventory": "inventory.json is bad"})
        self.assert_not_executed(result, ["data_unreadable"])
        self.assertTrue(result["not_executed_reasons"][0]["message"].startswith("inventory:"))
        both = self.run_inventory(
            samples=[], records=[], load_errors={"inventory": "a", "lifecycle": "b"}
        )
        self.assert_not_executed(both, ["data_unreadable", "data_unreadable"])

    def test_an_unauthenticated_export_has_no_records_and_is_not_executed(self):
        result = evaluate_fixture("inventory_eligible.json", "records_unauthenticated.json")
        self.assert_not_executed(result, ["no_lifecycle_data", "not_authenticated"])

    def test_an_empty_inventory_fixture_is_not_executed(self):
        result = evaluate_fixture("inventory_empty.json")
        self.assert_not_executed(result, ["no_inventory"])


class LifecycleDateTests(unittest.TestCase):
    def test_parse_date_reads_dates_and_converts_datetimes_to_utc(self):
        minus_five = dt.timezone(dt.timedelta(hours=-5))
        cases = [
            ("2027-04-14", dt.date(2027, 4, 14)),
            (" 2027-04-14 ", dt.date(2027, 4, 14)),
            ("2027-04-14T00:00:00Z", dt.date(2027, 4, 14)),
            ("2027-04-14 00:00:00", dt.date(2027, 4, 14)),
            ("2027-04-14T23:30", dt.date(2027, 4, 14)),
            ("2027-04-14T23:30:00.123456Z", dt.date(2027, 4, 14)),
            ("2027-04-14T23:30:00-05:00", dt.date(2027, 4, 15)),
            ("2027-04-14T01:30:00+0200", dt.date(2027, 4, 13)),
            (dt.date(2027, 4, 14), dt.date(2027, 4, 14)),
            (dt.datetime(2027, 4, 14, 23, 0), dt.date(2027, 4, 14)),
            (dt.datetime(2027, 4, 14, 23, 0, tzinfo=minus_five), dt.date(2027, 4, 15)),
        ]
        for value, expected in cases:
            with self.subTest(value=value):
                self.assertEqual(lp.parse_date(value), expected)

    def test_parse_date_rejects_everything_else(self):
        for value in (
            "2027-4-1",
            "14/04/2027",
            "2027-02-30",
            "2027-13-01",
            "2027-04-14T25:00:00Z",
            "April 14 2027",
            "",
            "   ",
            None,
            True,
            False,
            20270414,
            1.5,
            [],
            {},
        ):
            with self.subTest(value=value):
                self.assertIsNone(lp.parse_date(value))

    def test_add_months_clamps_to_the_month_end(self):
        cases = [
            ((2026, 12, 11), 6, (2027, 6, 11)),
            ((2026, 12, 31), 6, (2027, 6, 30)),
            ((2026, 8, 31), 6, (2027, 2, 28)),
            ((2027, 8, 31), 6, (2028, 2, 29)),
            ((2026, 3, 31), -1, (2026, 2, 28)),
            ((2026, 1, 15), -13, (2024, 12, 15)),
        ]
        for start, months, expected in cases:
            with self.subTest(start=start, months=months):
                self.assertEqual(lp.add_months(dt.date(*start), months), dt.date(*expected))

    def test_the_cutoff_is_the_reference_date_plus_six_calendar_months(self):
        self.assertEqual(lp.WINDOW_MONTHS, 6)
        self.assertEqual(lp.compute_cutoff(REFERENCE), CUTOFF)

    def test_latest_valid_reference_is_the_last_day_a_milestone_is_still_later(self):
        day = dt.date(2027, 1, 1)
        while day <= dt.date(2028, 3, 31):
            latest = lp.latest_valid_reference(day)
            self.assertLess(lp.compute_cutoff(latest), day, day)
            self.assertGreaterEqual(lp.compute_cutoff(latest + dt.timedelta(days=1)), day, day)
            day += dt.timedelta(days=1)

    def test_the_next_review_is_monthly_or_earlier_when_a_milestone_nears_the_window(self):
        milestones = [dt.date(2027, 10, 1), dt.date(2028, 4, 1)]
        self.assertEqual(lp.next_review_date(REFERENCE, milestones), dt.date(2027, 1, 11))
        self.assertEqual(
            lp.next_review_date(dt.date(2027, 2, 20), [dt.date(2027, 9, 1)]),
            dt.date(2027, 2, 28),
        )
        # A day later the cutoff is 2027-09-01 itself, so that milestone would be rejected.
        self.assertEqual(lp.compute_cutoff(dt.date(2027, 3, 1)), dt.date(2027, 9, 1))

    def test_an_accepted_review_names_its_next_review_and_a_rejected_one_does_not(self):
        accepted = review(
            records=[record(deprecation_date="2027-09-01", checked_utc="2027-02-20")],
            reference=dt.date(2027, 2, 20),
        )
        self.assertEqual(accepted["decision"], "accepted")
        self.assertEqual(accepted["next_review"], "2027-02-28")
        rejected = review(records=[record(stage="Preview")])
        self.assertIsNone(rejected["next_review"])


class LifecycleBoundaryTests(unittest.TestCase):
    def decision(self, reference=REFERENCE, **changes):
        changes.setdefault("checked_utc", reference.isoformat())
        return review(records=[record(**changes)], reference=reference)["decision"]

    def test_a_milestone_must_be_strictly_after_the_cutoff(self):
        cases = (("2027-06-10", "rejected"), ("2027-06-11", "rejected"), ("2027-06-12", "accepted"))
        for name in ("deprecation", "retirement"):
            for text, expected in cases:
                with self.subTest(milestone=name, date=text):
                    self.assertEqual(self.decision(**{name + "_date": text}), expected)

    def test_a_lower_bound_one_day_after_the_cutoff_is_accepted(self):
        changes = {"deprecation_date": "2027-06-12", "deprecation_lower_bound": True}
        self.assertEqual(self.decision(**changes), "accepted")

    def test_either_milestone_inside_the_window_rejects_the_sample(self):
        self.assertEqual(self.decision(retirement_date="2027-06-08T00:00:00Z"), "rejected")
        self.assertEqual(self.decision(deprecation_date="2027-06-08"), "rejected")
        self.assertEqual(self.decision(), "accepted")

    def test_offsets_are_converted_to_utc_before_the_comparison(self):
        # 01:00 at +02:00 on the 12th is 23:00 UTC on the 11th: still on the cutoff.
        self.assertEqual(self.decision(retirement_date="2027-06-12T01:00:00+02:00"), "rejected")
        # 23:00 at -05:00 on the 11th is 04:00 UTC on the 12th: the day after.
        self.assertEqual(self.decision(retirement_date="2027-06-11T23:00:00-05:00"), "accepted")

    def test_the_cutoff_clamps_to_the_month_end(self):
        reference = dt.date(2026, 8, 31)
        self.assertEqual(lp.compute_cutoff(reference), dt.date(2027, 2, 28))
        self.assertEqual(self.decision(reference, deprecation_date="2027-02-28"), "rejected")
        self.assertEqual(self.decision(reference, deprecation_date="2027-03-01"), "accepted")
        self.assertEqual(lp.compute_cutoff(dt.date(2027, 8, 31)), dt.date(2028, 2, 29))


class LifecycleFixtureTests(unittest.TestCase):
    """The fixtures are offline. Every example-* record is synthetic and says so."""

    def test_the_eligible_inventory_is_accepted(self):
        result = evaluate_fixture("inventory_eligible.json")
        self.assertEqual(result["decision"], "accepted")
        self.assertEqual(result["summary"], {"samples": 2, "accepted": 2, "rejected": 0})
        for item in result["review_records"]:
            with self.subTest(sample=item["sample_path"]):
                self.assertEqual(item["decision"], "accepted")
                self.assertEqual(item["next_review"], "2027-01-11")
        grader = by_stem(result)["chat-with-grader"]["dependencies"][0]
        self.assertEqual((grader["role"], grader["decision"]), ("grader", "accepted"))

    def test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected(self):
        item = by_stem(evaluate_fixture("inventory_regression.json"))[
            "gpt-5.2-retires-inside-window"
        ]
        self.assertEqual((item["model"], item["version"]), ("gpt-5.2", "2025-12-11"))
        self.assertEqual(item["retirement"]["date"], "2027-06-08")
        self.assertEqual(item["retirement"]["basis"], "exact")
        self.assertEqual(item["deprecation"]["basis"], "lower_bound")
        self.assertEqual(item["cutoff"], "2027-06-11")
        self.assertEqual(item["decision"], "rejected")
        self.assertEqual(item["rejection_kind"], "excluded")
        self.assertEqual(
            [(r["code"], r["kind"]) for r in item["reasons"]],
            [
                ("deprecation_not_after_cutoff", "unverified"),
                ("retirement_not_after_cutoff", "excluded"),
            ],
        )

    def test_gpt_4o_mini_version_2024_07_18_is_rejected(self):
        item = by_stem(evaluate_fixture("inventory_regression.json"))[
            "gpt-4o-mini-already-deprecated"
        ]
        self.assertEqual((item["model"], item["version"]), ("gpt-4o-mini", "2024-07-18"))
        self.assertEqual(item["stage"], "Deprecating")
        self.assertIsNone(item["deprecation"]["date"])
        self.assertEqual(item["retirement"]["date"], "2027-04-14")
        self.assertEqual(item["decision"], "rejected")
        self.assertEqual(
            codes(item),
            ["stage_not_ga", "unknown_deprecation_date", "retirement_not_after_cutoff"],
        )

    def test_a_footnoted_deprecation_inside_the_window_is_rejected(self):
        item = by_stem(evaluate_fixture("inventory_regression.json"))[
            "mistral-document-ai-2512-footnote"
        ]
        self.assertEqual(
            codes(item), ["deprecation_not_after_cutoff", "retirement_not_after_cutoff"]
        )
        self.assertEqual(item["rejection_kind"], "excluded")

    def test_the_regression_inventory_is_rejected_as_a_whole(self):
        result = evaluate_fixture("inventory_regression.json")
        self.assertEqual(result["decision"], "rejected")
        self.assertEqual(result["summary"], {"samples": 3, "accepted": 0, "rejected": 3})

    def test_each_rejection_fixture_trips_its_rule(self):
        expected = {
            "deprecation-on-cutoff": ["deprecation_not_after_cutoff"],
            "unknown-dates": ["unknown_deprecation_date", "unknown_retirement_date"],
            "preview-stage": ["stage_preview"],
            "legacy-stage": ["stage_legacy"],
            "wrong-region": ["wrong_region"],
            "wrong-deployment-type": ["wrong_deployment_type"],
            "alias-moved-to-another-version": ["alias_moved_version"],
            "ineligible-grader": ["ineligible_dependency"],
        }
        records = by_stem(evaluate_fixture("inventory_rejections.json"))
        self.assertEqual(set(records), set(expected))
        for stem, expected_codes in expected.items():
            with self.subTest(sample=stem):
                self.assertEqual(codes(records[stem]), expected_codes)
                self.assertEqual(records[stem]["decision"], "rejected")

    def test_the_ineligible_grader_is_a_model_that_is_already_deprecated(self):
        item = by_stem(evaluate_fixture("inventory_rejections.json"))["ineligible-grader"]
        grader = item["dependencies"][0]
        self.assertEqual((grader["model"], grader["version"]), ("gpt-4o-mini", "2024-07-18"))
        self.assertEqual(item["rejection_kind"], "excluded")

    def test_every_example_record_is_marked_synthetic(self):
        for item in RECORDS:
            if item["model"].startswith("example-"):
                with self.subTest(model=item["model"]):
                    self.assertTrue(item["deprecation_evidence"].startswith("SYNTHETIC"))
                    self.assertTrue(item["retirement_evidence"].startswith("SYNTHETIC"))


class LifecycleOutputTests(unittest.TestCase):
    def test_a_review_record_carries_every_required_field(self):
        required = (
            "sample_path",
            "model",
            "version",
            "location",
            "stage",
            "deprecation",
            "retirement",
            "sources",
            "checked_utc",
            "reviewer",
            "cutoff",
            "decision",
            "next_review",
        )
        for item in evaluate_fixture("inventory_eligible.json")["review_records"]:
            with self.subTest(sample=item["sample_path"]):
                for name in required:
                    self.assertIn(name, item)
                for milestone in ("deprecation", "retirement"):
                    self.assertEqual(set(item[milestone]), {"date", "basis", "evidence"})

    def test_the_values_of_an_accepted_review_record(self):
        item = by_stem(evaluate_fixture("inventory_eligible.json"))["chat-basic"]
        self.assertEqual(item["sample_path"], "example-samples/eligible/chat-basic.ipynb")
        self.assertEqual((item["model"], item["version"]), ("example-chat-model", "2026-09-01"))
        self.assertEqual(item["location"], "swedencentral")
        self.assertEqual(item["deployment_type"], "GlobalStandard")
        self.assertEqual(item["stage"], "GenerallyAvailable")
        self.assertEqual(item["deprecation"]["date"], "2027-10-01")
        self.assertEqual(item["deprecation"]["basis"], "exact")
        self.assertTrue(item["deprecation"]["evidence"].startswith("SYNTHETIC"))
        self.assertEqual(item["retirement"]["date"], "2028-04-01")
        self.assertEqual(item["sources"], BASE_RECORD["sources"])
        self.assertEqual(item["checked_utc"], "2026-12-11")
        self.assertEqual(item["reviewer"], REVIEWER)
        self.assertEqual(item["cutoff"], "2027-06-11")
        self.assertEqual(item["decision"], "accepted")
        self.assertEqual(item["next_review"], "2027-01-11")

    def test_the_output_is_built_from_an_allowlist(self):
        secret = "SECRET-VALUE"
        grader = dict(SAMPLES[1]["dependencies"][0], api_key=secret, endpoint=secret)
        dirty_sample = changed(
            SAMPLES[1],
            api_key=secret,
            endpoint=secret,
            deployment_name=secret,
            dependencies=[grader],
        )
        dirty_records = [dict(item, api_key=secret, subscription_id=secret) for item in RECORDS]
        result = lp.evaluate_inventory([dirty_sample], dirty_records, REFERENCE, REVIEWER)
        self.assertEqual(result["decision"], "accepted")
        self.assertNotIn(secret, json.dumps(result))

    def test_the_inputs_are_not_modified(self):
        samples, records = copy.deepcopy(SAMPLES), copy.deepcopy(RECORDS)
        lp.evaluate_inventory(samples, records, REFERENCE, REVIEWER)
        self.assertEqual(samples, SAMPLES)
        self.assertEqual(records, RECORDS)

    def test_every_outcome_reports_zero_network_calls(self):
        with network_forbidden():
            outcomes = [
                evaluate_fixture("inventory_eligible.json"),
                evaluate_fixture("inventory_regression.json"),
                evaluate_fixture("inventory_empty.json"),
            ]
        self.assertEqual([item["network_calls"] for item in outcomes], [0, 0, 0])
        self.assertEqual(
            [item["decision"] for item in outcomes], ["accepted", "rejected", "not_executed"]
        )


class LifecycleCommandLineTests(unittest.TestCase):
    def args(self, inventory="inventory_eligible.json", lifecycle="records.json", extra=()):
        return [
            "--inventory",
            str(fixture_path("lifecycle", inventory)),
            "--lifecycle",
            str(fixture_path("lifecycle", lifecycle)),
            "--reviewer",
            REVIEWER,
            "--reference-date",
            "2026-12-11",
            *extra,
        ]

    def run_cli(self, argv, today=None):
        out, err = io.StringIO(), io.StringIO()
        with network_forbidden():
            code = lp.main(argv, stdout=out, stderr=err, today=today)
        return code, out.getvalue(), err.getvalue()

    def parse_error(self, argv):
        err = io.StringIO()
        with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as raised:
            lp.main(argv, stdout=io.StringIO(), stderr=io.StringIO())
        self.assertEqual(raised.exception.code, 2)
        return err.getvalue()

    def run_files(self, folder, inventory_text, lifecycle_text, encoding="utf-8"):
        inventory = Path(folder) / "inventory.json"
        lifecycle = Path(folder) / "lifecycle.json"
        inventory.write_text(inventory_text, encoding=encoding)
        lifecycle.write_text(lifecycle_text, encoding=encoding)
        argv = [
            "--inventory",
            str(inventory),
            "--lifecycle",
            str(lifecycle),
            "--reviewer",
            REVIEWER,
            "--reference-date",
            "2026-12-11",
        ]
        return self.run_cli(argv)

    def test_exit_code_0_when_every_sample_is_accepted(self):
        code, out, err = self.run_cli(self.args())
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["decision"], "accepted")
        self.assertIn("Decision: ACCEPTED", err)

    def test_exit_code_1_when_a_sample_is_rejected(self):
        for inventory in ("inventory_regression.json", "inventory_rejections.json"):
            with self.subTest(inventory=inventory):
                code, out, err = self.run_cli(self.args(inventory))
                self.assertEqual(code, 1)
                self.assertEqual(json.loads(out)["decision"], "rejected")
                self.assertIn("REJECTED", err)

    def test_exit_code_2_and_a_plain_message_when_nothing_was_checked(self):
        for inventory, lifecycle in (
            ("inventory_empty.json", "records.json"),
            ("inventory_eligible.json", "records_unauthenticated.json"),
        ):
            with self.subTest(inventory=inventory, lifecycle=lifecycle):
                code, out, err = self.run_cli(self.args(inventory, lifecycle))
                self.assertEqual(code, 2)
                result = json.loads(out)
                self.assertEqual(result["decision"], "not_executed")
                self.assertEqual(result["network_calls"], 0)
                self.assertIn("NOT EXECUTED", err)

    def test_the_output_file_matches_stdout(self):
        with scratch_directory() as folder:
            target = Path(folder) / "result.json"
            code, out, _ = self.run_cli(self.args(extra=["--output", str(target)]))
            self.assertEqual(code, 0)
            self.assertEqual(target.read_text(encoding="utf-8"), out)

    def test_an_output_path_that_cannot_be_written_exits_2(self):
        with scratch_directory() as folder:
            code, _, err = self.run_cli(self.args(extra=["--output", str(folder)]))
        self.assertEqual(code, 2)
        self.assertIn("Could not write", err)

    def test_a_command_line_that_cannot_be_parsed_exits_2(self):
        good = self.args()
        without_reviewer = good[:4] + good[6:]
        cases = {
            "no reviewer": without_reviewer,
            "blank reviewer": good[:5] + ["  "] + good[6:],
            "no inventory": good[2:],
            "impossible date": good[:-1] + ["2026-13-01"],
            "wrong date format": good[:-1] + ["11/12/2026"],
            "datetime as date": good[:-1] + ["2026-12-11T00:00:00Z"],
        }
        for name, argv in cases.items():
            with self.subTest(case=name):
                self.parse_error(argv)

    def test_a_reference_date_the_calendar_cannot_add_six_months_to_exits_2(self):
        argv = self.args()[:-1] + ["9999-12-31"]
        code, out, err = self.run_cli(argv)
        self.assertEqual(code, 2)
        self.assertEqual(out, "")
        self.assertIn("could not evaluate the reference date", err)

    def test_the_default_reference_date_is_today_in_utc(self):
        argv = self.args()[:-2]
        code, out, _ = self.run_cli(argv, today=dt.date(2026, 12, 11))
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out)["reference_date"], "2026-12-11")

    def test_unreadable_files_are_not_executed(self):
        valid = json.dumps({"samples": SAMPLES})
        records = json.dumps({"records": RECORDS})
        cases = {
            "invalid JSON": ("{not json", records, "inventory:"),
            "wrong inventory shape": ('{"samples": "none"}', records, "inventory:"),
            "wrong records shape": (valid, "[1, 2]", "lifecycle:"),
            "authenticated is not a bool": (
                valid,
                '{"authenticated": "yes", "records": []}',
                "'authenticated' must be true or false",
            ),
        }
        for name, (inventory_text, lifecycle_text, expected) in cases.items():
            with self.subTest(case=name), scratch_directory() as folder:
                code, out, _ = self.run_files(folder, inventory_text, lifecycle_text)
                self.assertEqual(code, 2)
                result = json.loads(out)
                self.assertEqual(result["decision"], "not_executed")
                reasons = result["not_executed_reasons"]
                self.assertIn("data_unreadable", [r["code"] for r in reasons])
                self.assertIn(expected, " ".join(r["message"] for r in reasons))

    def test_a_missing_file_is_not_executed(self):
        with scratch_directory() as folder:
            missing = str(Path(folder) / "absent.json")
            argv = self.args()
            argv[1] = missing
            code, out, _ = self.run_cli(argv)
        self.assertEqual(code, 2)
        self.assertIn("does not exist", out)

    def test_a_file_that_is_not_utf8_is_not_executed(self):
        text = json.dumps({"samples": SAMPLES})
        with scratch_directory() as folder:
            code, out, _ = self.run_files(folder, text, json.dumps(RECORDS), encoding="utf-16")
        self.assertEqual(code, 2)
        self.assertIn("not readable UTF-8 JSON", out)

    def test_a_utf8_byte_order_mark_is_accepted(self):
        text = json.dumps({"samples": SAMPLES})
        with scratch_directory() as folder:
            code, _, _ = self.run_files(folder, text, json.dumps(RECORDS), encoding="utf-8-sig")
        self.assertEqual(code, 0)

    def test_non_ascii_text_keeps_stdout_and_stderr_ascii(self):
        accented = changed(SAMPLES[0], sample_path="example-samples/caf\u00e9-\u03bb.ipynb")
        with scratch_directory() as folder:
            code, out, err = self.run_files(
                folder, json.dumps({"samples": [accented]}), json.dumps({"records": RECORDS})
            )
        self.assertEqual(code, 0)
        self.assertTrue(out.isascii())
        self.assertTrue(err.isascii())
        self.assertEqual(json.loads(out)["review_records"][0]["sample_path"], accented["sample_path"])

    def test_running_the_file_exits_with_the_decision_code(self):
        script = str(TOOL_DIR / "lifecycle_preflight.py")
        out, err = io.StringIO(), io.StringIO()
        argv = ["lifecycle_preflight.py", *self.args("inventory_regression.json")]
        with mock.patch.object(sys, "argv", argv), contextlib.redirect_stdout(out):
            with contextlib.redirect_stderr(err), self.assertRaises(SystemExit) as raised:
                runpy.run_path(script, run_name="__main__")
        self.assertEqual(raised.exception.code, 1)
        self.assertEqual(json.loads(out.getvalue())["decision"], "rejected")


if __name__ == "__main__":
    unittest.main()
