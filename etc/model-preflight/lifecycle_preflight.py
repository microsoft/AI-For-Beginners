#!/usr/bin/env python3
"""Lifecycle preflight for the cloud model samples of AI for Beginners.

It answers one question before a cloud sample ships: will the exact model, version,
location and deployment type that the sample uses still be available six calendar
months after the review date?

The decision logic is a set of pure functions that take a reference date and data
and return a decision with reasons. This module never touches the network, never
signs in and never reads a credential. A contributor exports the lifecycle data
with a read-only query, saves it as JSON and gives it to this script. See README.md.

Exit codes: 0 accepted, 1 rejected, 2 NOT EXECUTED (nothing was evaluated).
"""

from __future__ import annotations

import argparse
import calendar
import datetime as dt
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, TextIO, Tuple

PREFLIGHT = "lifecycle"
WINDOW_MONTHS = 6
STALE_MONTHS = 1
REVIEW_INTERVAL_MONTHS = 1

ACCEPTED = "accepted"
REJECTED = "rejected"
NOT_EXECUTED = "not_executed"
EXCLUDED = "excluded"
UNVERIFIED = "unverified"
EXIT_CODES = {ACCEPTED: 0, REJECTED: 1, NOT_EXECUTED: 2}

INEXACT_VERSIONS = frozenset({"", "latest", "default", "auto", "*"})
PINNED_POLICIES = frozenset({"none", "noautoupgrade"})
GA_STAGES = frozenset({"generallyavailable", "ga"})
NOT_GA_STAGES = frozenset({"deprecating", "deprecated", "retired"})

# code -> (default kind, what the rule rejects). "excluded" means the tuple must not
# ship; "unverified" means the evidence is not good enough, so only the local
# exercise may be offered until a reviewer supplies better evidence.
RULES: Dict[str, Tuple[str, str]] = {
    "inventory_incomplete": (
        UNVERIFIED,
        "The sample path, model, location or deployment type is missing.",
    ),
    "version_not_exact": (
        UNVERIFIED,
        "The version is empty, latest, default or auto, not the exact reviewed version.",
    ),
    "alias_moved_version": (
        EXCLUDED,
        "The deployment resolves to a different version from the one reviewed.",
    ),
    "upgrade_policy_not_pinned": (
        EXCLUDED,
        "The upgrade policy can move the deployment to another version.",
    ),
    "upgrade_policy_missing": (UNVERIFIED, "No upgrade policy is recorded."),
    "no_lifecycle_record": (
        UNVERIFIED,
        "There is no lifecycle record for the model and version.",
    ),
    "wrong_region": (
        UNVERIFIED,
        "The records cover another location, so nothing is evidenced for this one.",
    ),
    "wrong_deployment_type": (
        UNVERIFIED,
        "The records cover another deployment type, so nothing is evidenced for this one.",
    ),
    "contradictory_records": (
        UNVERIFIED,
        "Two records for the same tuple disagree on stage or dates.",
    ),
    "stage_preview": (EXCLUDED, "The stage is a preview."),
    "stage_legacy": (EXCLUDED, "The stage is legacy."),
    "stage_not_ga": (EXCLUDED, "The stage is deprecating, deprecated or retired."),
    "stage_unrecognised": (
        UNVERIFIED,
        "The stage is not generally available and not one the preflight knows "
        "(for example Stable).",
    ),
    "unknown_deprecation_date": (UNVERIFIED, "The deprecation date is missing or not a date."),
    "unknown_retirement_date": (UNVERIFIED, "The retirement date is missing or not a date."),
    "deprecation_not_after_cutoff": (
        EXCLUDED,
        "The deprecation is on or before the cutoff "
        "(unverified when the date is a lower bound).",
    ),
    "retirement_not_after_cutoff": (
        EXCLUDED,
        "The retirement is on or before the cutoff "
        "(unverified when the date is a lower bound).",
    ),
    "lower_bound_not_applicable": (
        UNVERIFIED,
        "A lower bound is only valid for the public cloud and a model that is not fine-tuned.",
    ),
    "milestone_evidence_missing": (
        UNVERIFIED,
        "A milestone has no evidence text saying where its date came from.",
    ),
    "sources_missing": (UNVERIFIED, "The record lists no source."),
    "check_date_invalid": (
        UNVERIFIED,
        "The UTC check date is missing, not a date or later than the reference date.",
    ),
    "check_date_stale": (
        UNVERIFIED,
        "The check is more than one calendar month older than the reference date.",
    ),
    "ineligible_dependency": (
        EXCLUDED,
        "A hidden dependency (grader, tool model, agent definition, router) failed the "
        "same rules.",
    ),
}

NOT_EXECUTED_REASONS: Dict[str, str] = {
    "no_inventory": "The inventory lists no shipped sample, so nothing was checked.",
    "no_lifecycle_data": "There are no lifecycle records, so nothing can be evidenced.",
    "not_authenticated": "The lifecycle data was exported without signing in; it is not evidence.",
    "data_unreadable": "A data file is missing, is not UTF-8 JSON or has the wrong shape.",
}


class DataError(ValueError):
    """A data file is missing, unreadable or shaped wrongly."""


@dataclass
class TargetResult:
    reasons: List[Dict[str, str]] = field(default_factory=list)
    details: Dict[str, Any] = field(default_factory=dict)
    milestones: List[dt.date] = field(default_factory=list)


# ---------------------------------------------------------------------------
# Dates
# ---------------------------------------------------------------------------

_DATE_ONLY = re.compile(r"^([0-9]{4})-([0-9]{2})-([0-9]{2})$")
_DATE_TIME = re.compile(
    r"^([0-9]{4})-([0-9]{2})-([0-9]{2})[Tt ]([0-9]{2}):([0-9]{2})"
    r"(?::([0-9]{2})(?:\.[0-9]{1,9})?)?\s*(Z|z|[+-][0-9]{2}:?[0-9]{2})?$"
)


def _offset(text: Optional[str]) -> dt.timedelta:
    if not text or text in ("Z", "z"):
        return dt.timedelta(0)
    digits = text[1:].replace(":", "")
    delta = dt.timedelta(hours=int(digits[:2]), minutes=int(digits[2:]))
    return -delta if text[0] == "-" else delta


def parse_date(value: Any) -> Optional[dt.date]:
    """Return the UTC calendar date of a date or ISO 8601 datetime, or None.

    Accepted text is YYYY-MM-DD or YYYY-MM-DDTHH:MM[:SS[.fff]] with an optional Z
    or +HH:MM offset. A datetime with no offset counts as UTC. Anything else, a
    bool or a number is not a date.
    """
    if isinstance(value, dt.datetime):
        if value.tzinfo is not None:
            value = value.astimezone(dt.timezone.utc)
        return value.date()
    if isinstance(value, dt.date):
        return value
    if not isinstance(value, str):
        return None
    text = value.strip()
    try:
        match = _DATE_ONLY.match(text)
        if match:
            return dt.date(int(match.group(1)), int(match.group(2)), int(match.group(3)))
        match = _DATE_TIME.match(text)
        if not match:
            return None
        moment = dt.datetime(
            int(match.group(1)),
            int(match.group(2)),
            int(match.group(3)),
            int(match.group(4)),
            int(match.group(5)),
            int(match.group(6) or 0),
        )
        return (moment - _offset(match.group(7))).date()
    except (ValueError, OverflowError):
        return None


def add_months(day: dt.date, months: int) -> dt.date:
    """Add calendar months (negative to subtract), clamping to the month end."""
    index = day.year * 12 + (day.month - 1) + months
    year, month_index = divmod(index, 12)
    month = month_index + 1
    last_day = calendar.monthrange(year, month)[1]
    return dt.date(year, month, min(day.day, last_day))


def compute_cutoff(reference: dt.date) -> dt.date:
    """The reference date plus six calendar months. A milestone on it is rejected."""
    return add_months(reference, WINDOW_MONTHS)


def latest_valid_reference(milestone: dt.date) -> dt.date:
    """The latest reference date whose cutoff is still strictly before the milestone."""
    candidate = add_months(milestone, -WINDOW_MONTHS)
    while compute_cutoff(candidate) >= milestone:
        candidate -= dt.timedelta(days=1)
    return candidate


def next_review_date(reference: dt.date, milestones: Sequence[dt.date]) -> dt.date:
    """Review monthly, and on or before the day a milestone would enter the window."""
    review = add_months(reference, REVIEW_INTERVAL_MONTHS)
    for milestone in milestones:
        review = min(review, latest_valid_reference(milestone))
    return review


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------


def _text(value: Any) -> str:
    if isinstance(value, bool) or value is None:
        return ""
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, str):
        return value.strip()
    return ""


def _key(value: Any) -> str:
    return _text(value).casefold()


def _stage_key(value: Any) -> str:
    return re.sub(r"[^a-z]", "", _text(value).casefold())


def _sources(record: Mapping[str, Any]) -> List[str]:
    raw = record.get("sources")
    if isinstance(raw, str):
        raw = [raw]
    if not isinstance(raw, list):
        return []
    return [text for text in (_text(item) for item in raw) if text]


def _reason(code: str, message: str, kind: Optional[str] = None) -> Dict[str, str]:
    return {"code": code, "kind": kind or RULES[code][0], "message": message}


def _join(values: Sequence[str]) -> str:
    return ", ".join(values)


# ---------------------------------------------------------------------------
# Evaluation of one tuple (a sample, or one of its hidden dependencies)
# ---------------------------------------------------------------------------


def _find_records(
    records: Sequence[Mapping[str, Any]], target: Mapping[str, Any]
) -> Tuple[List[Mapping[str, Any]], List[Mapping[str, Any]]]:
    exact: List[Mapping[str, Any]] = []
    same_model: List[Mapping[str, Any]] = []
    for record in records:
        if not isinstance(record, Mapping):
            continue
        if _key(record.get("model")) != _key(target.get("model")):
            continue
        if _key(record.get("version")) != _key(target.get("version")):
            continue
        same_model.append(record)
        if _key(record.get("location")) == _key(target.get("location")) and _key(
            record.get("deployment_type")
        ) == _key(target.get("deployment_type")):
            exact.append(record)
    return exact, same_model


def _other_values(records: Sequence[Mapping[str, Any]], name: str, wanted: str) -> List[str]:
    """The distinct values of a field that differ from the wanted one."""
    return sorted(
        {
            _text(record.get(name)) or "(blank)"
            for record in records
            if _key(record.get(name)) != _key(wanted)
        }
    )


def _signature(record: Mapping[str, Any]) -> Tuple[Any, ...]:
    return (
        _stage_key(record.get("stage")),
        parse_date(record.get("deprecation_date")),
        record.get("deprecation_lower_bound") is True,
        parse_date(record.get("retirement_date")),
        record.get("retirement_lower_bound") is True,
    )


def _milestone_details(record: Mapping[str, Any], name: str) -> Dict[str, Any]:
    parsed = parse_date(record.get(name + "_date"))
    if parsed is None:
        basis = None
    else:
        basis = "lower_bound" if record.get(name + "_lower_bound") is True else "exact"
    return {
        "date": parsed.isoformat() if parsed else None,
        "basis": basis,
        "evidence": _text(record.get(name + "_evidence")) or None,
    }


def _empty_details(target: Mapping[str, Any]) -> Dict[str, Any]:
    return {
        "publisher": _text(target.get("publisher")) or None,
        "model": _text(target.get("model")) or None,
        "version": _text(target.get("version")) or None,
        "resolved_version": _text(target.get("resolved_version")) or None,
        "location": _text(target.get("location")) or None,
        "deployment_type": _text(target.get("deployment_type")) or None,
        "upgrade_policy": _text(target.get("upgrade_policy")) or None,
        "stage": None,
        "deprecation": {"date": None, "basis": None, "evidence": None},
        "retirement": {"date": None, "basis": None, "evidence": None},
        "sources": [],
        "checked_utc": None,
    }


def _check_stage(record: Mapping[str, Any], reasons: List[Dict[str, str]]) -> None:
    stage = _text(record.get("stage"))
    key = _stage_key(stage)
    if "preview" in key:
        reasons.append(_reason("stage_preview", f"stage '{stage}' is a preview"))
    elif "legacy" in key:
        reasons.append(_reason("stage_legacy", f"stage '{stage}' is legacy"))
    elif key in NOT_GA_STAGES:
        reasons.append(
            _reason("stage_not_ga", f"stage '{stage}' is no longer generally available")
        )
    elif key not in GA_STAGES:
        reasons.append(
            _reason(
                "stage_unrecognised",
                f"stage '{stage}' is not a recognised generally available stage",
            )
        )


def _check_milestone(
    name: str,
    record: Mapping[str, Any],
    cutoff: dt.date,
    result: TargetResult,
) -> None:
    parsed = parse_date(record.get(name + "_date"))
    if parsed is None:
        result.reasons.append(
            _reason(f"unknown_{name}_date", f"the {name} date is missing or is not a valid date")
        )
        return
    result.milestones.append(parsed)
    if parsed > cutoff:
        return
    if record.get(name + "_lower_bound") is True:
        result.reasons.append(
            _reason(
                f"{name}_not_after_cutoff",
                f"the {name} lower bound {parsed.isoformat()} is on or before the cutoff "
                f"{cutoff.isoformat()}, so the real date is not shown to be later",
                UNVERIFIED,
            )
        )
    else:
        result.reasons.append(
            _reason(
                f"{name}_not_after_cutoff",
                f"the {name} on {parsed.isoformat()} is on or before the cutoff "
                f"{cutoff.isoformat()}",
                EXCLUDED,
            )
        )


def _check_provenance(
    record: Mapping[str, Any], reference: dt.date, reasons: List[Dict[str, str]]
) -> None:
    if any(record.get(name + "_lower_bound") is True for name in ("deprecation", "retirement")):
        public = _key(record.get("cloud")) == "public"
        if not public or record.get("fine_tuned") is not False:
            reasons.append(
                _reason(
                    "lower_bound_not_applicable",
                    "a lower bound needs cloud 'public' and fine_tuned false in the record",
                )
            )
    missing = [
        name for name in ("deprecation", "retirement") if not _text(record.get(name + "_evidence"))
    ]
    if missing:
        reasons.append(
            _reason("milestone_evidence_missing", "no evidence text for: " + _join(missing))
        )
    if not _sources(record):
        reasons.append(_reason("sources_missing", "the record lists no source"))
    checked = parse_date(record.get("checked_utc"))
    if checked is None or checked > reference:
        reasons.append(
            _reason(
                "check_date_invalid",
                "checked_utc must be a UTC date that is not after the reference date "
                f"{reference.isoformat()}",
            )
        )
    elif checked < add_months(reference, -STALE_MONTHS):
        reasons.append(
            _reason(
                "check_date_stale",
                f"checked {checked.isoformat()}, more than one calendar month before "
                f"{reference.isoformat()}",
            )
        )


def evaluate_target(
    target: Mapping[str, Any],
    records: Sequence[Mapping[str, Any]],
    reference: dt.date,
    *,
    require_path: bool = False,
) -> TargetResult:
    """Evaluate one model, version, location and deployment type against the records."""
    cutoff = compute_cutoff(reference)
    result = TargetResult(details=_empty_details(target))
    reasons = result.reasons

    required = ["model", "location", "deployment_type"]
    if require_path:
        required.insert(0, "sample_path")
    missing = [name for name in required if not _text(target.get(name))]
    if missing:
        reasons.append(_reason("inventory_incomplete", "missing " + _join(missing)))

    version = _text(target.get("version"))
    version_is_exact = _key(version) not in INEXACT_VERSIONS
    if not version_is_exact:
        reasons.append(
            _reason(
                "version_not_exact",
                f"version '{version}' is not an exact version; no default, fallback or latest",
            )
        )
    else:
        resolved = _text(target.get("resolved_version"))
        if resolved and _key(resolved) != _key(version):
            reasons.append(
                _reason(
                    "alias_moved_version",
                    f"the deployment resolves to version {resolved} but the review "
                    f"covers {version}",
                )
            )

    policy = _key(target.get("upgrade_policy"))
    if not policy:
        reasons.append(
            _reason(
                "upgrade_policy_missing",
                "no upgrade policy recorded; pin the deployment with 'NoAutoUpgrade'",
            )
        )
    elif re.sub(r"[^a-z]", "", policy) not in PINNED_POLICIES:
        reasons.append(
            _reason(
                "upgrade_policy_not_pinned",
                f"upgrade policy '{_text(target.get('upgrade_policy'))}' is not 'NoAutoUpgrade', "
                "so the deployment can move to another version",
            )
        )

    if missing or not version_is_exact:
        return result

    model = _text(target.get("model"))
    location = _text(target.get("location"))
    deployment_type = _text(target.get("deployment_type"))
    exact, same_model = _find_records(records, target)
    if not exact:
        if not same_model:
            reasons.append(
                _reason("no_lifecycle_record", f"no lifecycle record for {model} {version}")
            )
            return result
        other_locations = _other_values(same_model, "location", location)
        other_types = _other_values(same_model, "deployment_type", deployment_type)
        if other_locations:
            reasons.append(
                _reason(
                    "wrong_region",
                    f"records for {model} {version} cover {_join(other_locations)}, "
                    f"not {location}",
                )
            )
        if other_types:
            reasons.append(
                _reason(
                    "wrong_deployment_type",
                    f"records for {model} {version} cover {_join(other_types)}, "
                    f"not {deployment_type}",
                )
            )
        return result

    if len({_signature(record) for record in exact}) > 1:
        reasons.append(
            _reason(
                "contradictory_records",
                f"{len(exact)} records for {model} {version} in {location} disagree on "
                "stage or dates",
            )
        )
        return result

    record = max(exact, key=lambda r: parse_date(r.get("checked_utc")) or dt.date.min)
    result.details.update(
        {
            "stage": _text(record.get("stage")) or None,
            "deprecation": _milestone_details(record, "deprecation"),
            "retirement": _milestone_details(record, "retirement"),
            "sources": _sources(record),
            "checked_utc": (
                parse_date(record.get("checked_utc")).isoformat()
                if parse_date(record.get("checked_utc"))
                else (_text(record.get("checked_utc")) or None)
            ),
        }
    )
    _check_stage(record, reasons)
    _check_milestone("deprecation", record, cutoff, result)
    _check_milestone("retirement", record, cutoff, result)
    _check_provenance(record, reference, reasons)
    return result


def decide(reasons: Sequence[Mapping[str, str]]) -> Tuple[str, Optional[str]]:
    """accepted with no reasons; otherwise rejected, as excluded if any reason is excluded."""
    if not reasons:
        return ACCEPTED, None
    if any(reason["kind"] == EXCLUDED for reason in reasons):
        return REJECTED, EXCLUDED
    return REJECTED, UNVERIFIED


def evaluate_sample(
    sample: Mapping[str, Any],
    records: Sequence[Mapping[str, Any]],
    reference: dt.date,
    reviewer: str,
) -> Dict[str, Any]:
    """Evaluate one shipped sample and its hidden dependencies; return its review record."""
    main = evaluate_target(sample, records, reference, require_path=True)
    reasons = list(main.reasons)
    milestones = list(main.milestones)
    dependency_records: List[Dict[str, Any]] = []

    raw_dependencies = sample.get("dependencies")
    if raw_dependencies is None:
        raw_dependencies = []
    if not isinstance(raw_dependencies, list):
        reasons.append(_reason("inventory_incomplete", "dependencies must be a list"))
        raw_dependencies = []
    for position, dependency in enumerate(raw_dependencies, start=1):
        if not isinstance(dependency, Mapping):
            reasons.append(
                _reason("inventory_incomplete", f"dependency {position} must be a JSON object")
            )
            continue
        role = _text(dependency.get("role")) or "dependency"
        outcome = evaluate_target(dependency, records, reference)
        decision, kind = decide(outcome.reasons)
        dependency_records.append(
            {
                "role": role,
                **outcome.details,
                "decision": decision,
                "rejection_kind": kind,
                "reasons": outcome.reasons,
            }
        )
        milestones.extend(outcome.milestones)
        if outcome.reasons:
            details = outcome.details
            reasons.append(
                _reason(
                    "ineligible_dependency",
                    f"{role} {details['model'] or '?'} {details['version'] or '?'} failed: "
                    + _join([r["code"] for r in outcome.reasons]),
                    kind,
                )
            )

    decision, rejection_kind = decide(reasons)
    next_review = None
    if decision == ACCEPTED:
        next_review = next_review_date(reference, milestones).isoformat()
    return {
        "sample_path": _text(sample.get("sample_path")) or None,
        **main.details,
        "reviewer": reviewer,
        "cutoff": compute_cutoff(reference).isoformat(),
        "decision": decision,
        "rejection_kind": rejection_kind,
        "next_review": next_review,
        "reasons": reasons,
        "dependencies": dependency_records,
    }


def evaluate_inventory(
    samples: Sequence[Mapping[str, Any]],
    records: Sequence[Mapping[str, Any]],
    reference: dt.date,
    reviewer: str,
    *,
    authenticated: Optional[bool] = None,
    load_errors: Optional[Mapping[str, str]] = None,
) -> Dict[str, Any]:
    """Evaluate the whole inventory. Pure: the data in, the decision out.

    authenticated is False when the lifecycle data was exported without signing in
    and None when the data does not say. load_errors maps "inventory" or "lifecycle"
    to the message of a file that could not be read.
    """
    load_errors = dict(load_errors or {})
    not_executed: List[Dict[str, str]] = []

    def add(code: str, message: Optional[str] = None) -> None:
        not_executed.append({"code": code, "message": message or NOT_EXECUTED_REASONS[code]})

    for source in ("inventory", "lifecycle"):
        if source in load_errors:
            add("data_unreadable", f"{source}: {load_errors[source]}")
    if "inventory" not in load_errors and not samples:
        add("no_inventory")
    if "lifecycle" not in load_errors and not records:
        add("no_lifecycle_data")
    if authenticated is False:
        add("not_authenticated")

    result: Dict[str, Any] = {
        "preflight": PREFLIGHT,
        "reference_date": reference.isoformat(),
        "cutoff": compute_cutoff(reference).isoformat(),
        "reviewer": reviewer,
        "network_calls": 0,
        "decision": NOT_EXECUTED,
        "summary": {"samples": 0, "accepted": 0, "rejected": 0},
        "review_records": [],
        "not_executed_reasons": not_executed,
    }
    if not_executed:
        return result

    review_records = [evaluate_sample(sample, records, reference, reviewer) for sample in samples]
    accepted = sum(1 for record in review_records if record["decision"] == ACCEPTED)
    result["review_records"] = review_records
    result["summary"] = {
        "samples": len(review_records),
        "accepted": accepted,
        "rejected": len(review_records) - accepted,
    }
    result["decision"] = ACCEPTED if accepted == len(review_records) else REJECTED
    return result


# ---------------------------------------------------------------------------
# Loading and the command line
# ---------------------------------------------------------------------------


def load_json_file(path: Path) -> Any:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        raise DataError(f"{path} does not exist")
    except (OSError, ValueError) as error:
        raise DataError(f"{path} is not readable UTF-8 JSON ({type(error).__name__})")


def samples_from_document(document: Any) -> List[Mapping[str, Any]]:
    """The inventory is a list of samples or an object with a samples list."""
    samples = document.get("samples") if isinstance(document, dict) else document
    if not isinstance(samples, list) or not all(isinstance(item, dict) for item in samples):
        raise DataError(
            "the inventory must be a list of sample objects or an object with a 'samples' list"
        )
    return samples


def lifecycle_from_document(document: Any) -> Tuple[List[Mapping[str, Any]], Optional[bool]]:
    """Lifecycle data is a list of records or an object with records and authenticated."""
    authenticated = None
    records = document
    if isinstance(document, dict):
        records = document.get("records")
        if "authenticated" in document:
            authenticated = document["authenticated"]
            if not isinstance(authenticated, bool):
                raise DataError("'authenticated' must be true or false")
    if not isinstance(records, list) or not all(isinstance(item, dict) for item in records):
        raise DataError(
            "the lifecycle data must be a list of record objects or an object with a "
            "'records' list"
        )
    return records, authenticated


def render_summary(result: Mapping[str, Any]) -> str:
    lines = [
        f"Lifecycle preflight: reference date {result['reference_date']}, cutoff {result['cutoff']}"
    ]
    if result["decision"] == NOT_EXECUTED:
        lines.append("Decision: NOT EXECUTED. Nothing was checked and no network call was made.")
        for reason in result["not_executed_reasons"]:
            lines.append(f"  - {reason['code']}: {reason['message']}")
    else:
        for record in result["review_records"]:
            label = "ACCEPTED" if record["decision"] == ACCEPTED else "REJECTED"
            lines.append(
                f"  {label}  {record['sample_path'] or '(no path)'}  "
                f"{record['model'] or '?'} {record['version'] or '?'}"
            )
            for reason in record["reasons"]:
                lines.append(f"      - {reason['code']} ({reason['kind']}): {reason['message']}")
            if record["next_review"]:
                lines.append(f"      next review on or before {record['next_review']}")
        summary = result["summary"]
        lines.append(
            f"Decision: {result['decision'].upper()} "
            f"({summary['accepted']} accepted, {summary['rejected']} rejected)"
        )
    return "\n".join(lines) + "\n"


def _ascii(text: str) -> str:
    return text.encode("ascii", "backslashreplace").decode("ascii")


def _reference_date(text: str) -> dt.date:
    match = _DATE_ONLY.match(text.strip())
    parsed = parse_date(text) if match else None
    if parsed is None:
        raise argparse.ArgumentTypeError("use a UTC date such as 2026-12-11")
    return parsed


def _reviewer(text: str) -> str:
    if not text.strip():
        raise argparse.ArgumentTypeError("name the reviewer (for example your GitHub handle)")
    return text.strip()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lifecycle_preflight.py",
        description=(
            "Decide offline whether shipped cloud samples still have a supported model six "
            "calendar months after the reference date. Exit codes: 0 accepted, 1 rejected, "
            "2 NOT EXECUTED (also used for a command line that could not be parsed)."
        ),
    )
    parser.add_argument(
        "--inventory", required=True, type=Path, help="JSON inventory of shipped samples"
    )
    parser.add_argument("--lifecycle", required=True, type=Path, help="JSON lifecycle records")
    parser.add_argument(
        "--reviewer", required=True, type=_reviewer, help="who reviewed the evidence"
    )
    parser.add_argument(
        "--reference-date",
        type=_reference_date,
        help="UTC date of the review as YYYY-MM-DD (default: today in UTC)",
    )
    parser.add_argument("--output", type=Path, help="also write the JSON result to this UTF-8 file")
    return parser


def main(
    argv: Optional[Sequence[str]] = None,
    *,
    stdout: Optional[TextIO] = None,
    stderr: Optional[TextIO] = None,
    today: Optional[dt.date] = None,
) -> int:
    stdout = stdout or sys.stdout
    stderr = stderr or sys.stderr
    args = build_parser().parse_args(argv)
    reference = args.reference_date or today or dt.datetime.now(dt.timezone.utc).date()

    samples: List[Mapping[str, Any]] = []
    records: List[Mapping[str, Any]] = []
    authenticated: Optional[bool] = None
    load_errors: Dict[str, str] = {}
    try:
        samples = samples_from_document(load_json_file(args.inventory))
    except DataError as error:
        load_errors["inventory"] = str(error)
    try:
        records, authenticated = lifecycle_from_document(load_json_file(args.lifecycle))
    except DataError as error:
        load_errors["lifecycle"] = str(error)

    try:
        result = evaluate_inventory(
            samples,
            records,
            reference,
            args.reviewer,
            authenticated=authenticated,
            load_errors=load_errors,
        )
    except (ValueError, OverflowError) as error:
        stderr.write(f"Lifecycle preflight could not evaluate the reference date: {error}\n")
        return EXIT_CODES[NOT_EXECUTED]

    payload = json.dumps(result, indent=2, ensure_ascii=True) + "\n"
    stdout.write(payload)
    stderr.write(_ascii(render_summary(result)))
    if args.output:
        try:
            Path(args.output).write_text(payload, encoding="utf-8")
        except OSError as error:
            stderr.write(f"Could not write {args.output}: {error}\n")
            return EXIT_CODES[NOT_EXECUTED]
    return EXIT_CODES[result["decision"]]


if __name__ == "__main__":
    sys.exit(main())
