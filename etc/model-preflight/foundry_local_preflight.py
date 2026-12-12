#!/usr/bin/env python3
"""Foundry Local preflight for the local model samples of AI for Beginners.

It answers one question before a local sample ships: does the model alias that the
sample names pass the course rules on this setup?

  * the Python and the foundry-local-sdk release are inside the pin,
  * the alias exists in the catalog (no other model is ever substituted),
  * the alias and its CPU variant come from the Public source and carry an allowed licence,
  * the CPU variant lists its download size,
  * an agent lesson sees a tool calling flag of true, and
  * a probe, not the flag, shows that the model answers (chat lesson) or completes a
    tool call round trip (agent lesson).

The decision logic is a set of pure functions: data in, a decision with reasons out.
The only code that touches the SDK is open_live_runtime and what it returns, and it
runs only when --live is given. This module never calls the SDK's download, execution
provider or web service methods and opens no socket of its own. A variant that is not
already in the model cache is reported as NOT EXECUTED, never fetched. Whether the SDK
itself reaches the network while it initialises or lists its catalog is not verified,
so --live is the one path that might. See README.md.

Exit codes: 0 accepted, 1 rejected, 2 NOT EXECUTED (nothing was proven).
"""

from __future__ import annotations

import argparse
import contextlib
import datetime as dt
import importlib
import importlib.metadata
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import (
    Any,
    Callable,
    ContextManager,
    Dict,
    Iterator,
    List,
    Mapping,
    Optional,
    Sequence,
    TextIO,
    Tuple,
)

PREFLIGHT = "foundry_local"

SDK_PACKAGE = "foundry-local-sdk"
SDK_PIN = "2.4.1"
PIN_REQUIREMENT = 'foundry-local-sdk==2.4.1; python_version < "3.15"'
PYTHON_FLOOR = (3, 11)
PYTHON_CEILING = (3, 15)  # exclusive
ALLOWED_LICENSES = ("apache-2.0", "mit")
PUBLIC_SOURCE = "Public"
APP_NAME = "ai4beg-preflight"
ERROR_LIMIT = 500

ACCEPTED = "accepted"
REJECTED = "rejected"
NOT_EXECUTED = "not_executed"
EXIT_CODES = {ACCEPTED: 0, REJECTED: 1, NOT_EXECUTED: 2}

LESSON_KINDS = ("chat", "agent")
PROBE_KINDS = {"chat": "chat", "agent": "tool_round_trip"}

CHAT_PROMPT = "Reply with exactly five words about neural networks."
CHAT_MAX_OUTPUT_TOKENS = 40
TOOL_NAME = "lookup_course_topic"
TOOL_SCHEMA = json.dumps(
    {
        "type": "object",
        "properties": {"topic": {"type": "string"}},
        "required": ["topic"],
        "additionalProperties": False,
    }
)
COURSE_TOPICS = {
    "perceptron": "lessons/3-NeuralNetworks/03-Perceptron",
    "convolutional networks": "lessons/4-ComputerVision/07-ConvNets",
}
TOOL_QUESTION = "Which lesson in the course covers the perceptron? Use the tool to find it."
EXPECTED_ANSWER_TEXT = "03-Perceptron"
REQUIRED_TOOL_CHECKS = (
    "tool_called",
    "tool_name_ok",
    "arguments_valid",
    "lookup_found",
    "answer_uses_result",
)
NOT_CACHED_REASON = "variant is not cached; this preflight never downloads"
PROBE_FIELDS = (
    "kind",
    "variant",
    "status",
    "reason",
    "error",
    "tool_call",
    "final_answer",
    "checks",
    "response",
    "word_count",
    "prompt_tokens",
    "completion_tokens",
)

# code -> what the rule rejects. Every rule rejects: the decision is "rejected".
RULES: Dict[str, str] = {
    "python_version_unsupported": "Python is outside 3.11 to 3.14, the range of the pinned SDK.",
    "sdk_outside_pin": "The installed foundry-local-sdk is not exactly the pinned release.",
    "alias_missing": "The alias is not in the catalog. No other model is substituted.",
    "source_not_public": "The alias record or its CPU variant is not from the Public source.",
    "license_not_allowed": "The licence is missing or not apache-2.0 or MIT.",
    "no_cpu_variant": "The alias has no CPU variant.",
    "download_size_unknown": "The CPU variant does not list a download size.",
    "tool_flag_false": "An agent lesson needs tool calling and the catalog flag is false.",
    "tool_flag_not_reported": "An agent lesson needs tool calling and the catalog has no flag.",
    "probe_failed": "The probe ran and the model did not pass it, whatever the flag says.",
}

# code -> why nothing was proven. These are never a failure.
NOT_EXECUTED_REASONS: Dict[str, str] = {
    "sdk_not_installed": "foundry-local-sdk is not installed, so there is no Foundry Local here.",
    "no_catalog_data": "No catalog data was given. Pass both catalog files or use --live.",
    "catalog_unreadable": "A catalog file is missing, is not UTF-8 JSON or has the wrong shape.",
    "probe_not_run": "No live probe was requested. Pass --live with the variant cached.",
    "probe_skipped": "The variant is not in the local model cache; this preflight never downloads.",
    "live_unavailable": "The live runtime could not be opened.",
}

# code -> note. A warning never changes the decision.
WARNINGS: Dict[str, str] = {
    "older_family": "The phi-3 family is older; new samples should prefer a newer family.",
    "live_cleanup_failed": "The probe finished but closing the SDK failed.",
}

Reason = Dict[str, str]


class DataError(ValueError):
    """A catalog file is missing, unreadable or shaped wrongly."""


@dataclass(frozen=True)
class Environment:
    """What this machine offers. Tests pass a fake one; the command line detects it."""

    python_version: Tuple[int, ...]
    sdk_version: Optional[str]
    open_live: Optional[Callable[[Optional[str]], ContextManager[Any]]] = None


@dataclass
class CatalogResult:
    reasons: List[Reason]
    warnings: List[Reason]
    facts: Dict[str, Any]


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------


def _text(value: Any) -> str:
    return value.strip() if isinstance(value, str) else ""


def _key(value: Any) -> str:
    return _text(value).casefold()


def _reason(code: str, message: str) -> Reason:
    return {"code": code, "message": message}


def _join(values: Sequence[str]) -> str:
    return ", ".join(values)


def _positive_number(value: Any) -> Optional[float]:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
        return None
    return value


_RELEASE_ONLY = re.compile(r"^[0-9]+(?:\.[0-9]+)*$")


def release_tuple(version: Any) -> Optional[Tuple[int, ...]]:
    """The numbers of a plain release such as 2.4.1, or None for anything else.

    A release candidate, dev, post or local build such as 2.4.1rc1 or 2.4.1+cpu is not
    a plain release, so it can never equal the pin. Trailing zeros do not count (2.4.1.0).
    """
    text = _text(version)
    if not _RELEASE_ONLY.match(text):
        return None
    numbers = [int(part) for part in text.split(".")]
    while len(numbers) > 1 and numbers[-1] == 0:
        numbers.pop()
    return tuple(numbers)


def is_pinned(version: Any) -> bool:
    return release_tuple(version) == release_tuple(SDK_PIN)


def python_label(python_version: Sequence[int]) -> str:
    return ".".join(str(part) for part in python_version)


# ---------------------------------------------------------------------------
# Environment: the Python and the SDK pin
# ---------------------------------------------------------------------------


def environment_findings(
    python_version: Sequence[int], sdk_version: Optional[str]
) -> Tuple[List[Reason], List[Reason]]:
    """Return (rejections, not executed reasons) for the interpreter and the SDK."""
    rejected: List[Reason] = []
    not_executed: List[Reason] = []
    label = python_label(python_version)
    major_minor = tuple(python_version[:2])
    if major_minor >= PYTHON_CEILING:
        rejected.append(
            _reason(
                "python_version_unsupported",
                f"Python {label} is above 3.14. The pinned SDK needs Python below 3.15, and an "
                "unpinned install on 3.15 resolves to the older 1.2.x line instead of failing.",
            )
        )
    elif major_minor < PYTHON_FLOOR:
        rejected.append(
            _reason(
                "python_version_unsupported",
                f"Python {label} is below 3.11, the lowest version the pinned SDK supports.",
            )
        )
    if not sdk_version:
        not_executed.append(_reason("sdk_not_installed", NOT_EXECUTED_REASONS["sdk_not_installed"]))
    elif not is_pinned(sdk_version):
        rejected.append(
            _reason(
                "sdk_outside_pin",
                f"{SDK_PACKAGE} {sdk_version} is installed but the pin is {PIN_REQUIREMENT}.",
            )
        )
    return rejected, not_executed


# ---------------------------------------------------------------------------
# Catalog: alias, source, licence, CPU variant, size and tool flag
# ---------------------------------------------------------------------------


def _blank_facts() -> Dict[str, Any]:
    return {
        "variant_id": None,
        "device": None,
        "download_size_mb": None,
        "cached": None,
        "license": None,
        "source": None,
        "tool_flag": None,
    }


def _find_alias(
    aliases: Sequence[Mapping[str, Any]], alias: str
) -> Optional[Mapping[str, Any]]:
    wanted = _key(alias)
    for record in aliases:
        if isinstance(record, Mapping) and _key(record.get("alias")) == wanted:
            return record
    return None


def _find_cpu_variant(
    variants: Sequence[Mapping[str, Any]], alias: str
) -> Optional[Mapping[str, Any]]:
    """The first CPU variant of the alias that names a variant id to probe."""
    wanted = _key(alias)
    for record in variants:
        if (
            isinstance(record, Mapping)
            and _key(record.get("alias")) == wanted
            and _key(record.get("device")) == "cpu"
            and _text(record.get("variantId"))
        ):
            return record
    return None


def check_catalog(
    alias: str,
    lesson_kind: str,
    aliases: Sequence[Mapping[str, Any]],
    variants: Sequence[Mapping[str, Any]],
) -> CatalogResult:
    """Apply the catalog rules to one alias. The first CPU variant listed is the one used."""
    reasons: List[Reason] = []
    warnings: List[Reason] = []
    facts = _blank_facts()

    record = _find_alias(aliases, alias)
    if record is None:
        reasons.append(
            _reason(
                "alias_missing",
                f"alias '{alias}' is not in the catalog; no other model is substituted",
            )
        )
        return CatalogResult(reasons, warnings, facts)

    if _key(alias).startswith("phi-3"):
        warnings.append(_reason("older_family", WARNINGS["older_family"]))

    cpu = _find_cpu_variant(variants, alias)
    owners: List[Tuple[str, Mapping[str, Any]]] = [("the alias record", record)]
    if cpu is not None:
        owners.append(("the CPU variant", cpu))

    flag = record.get("supportsToolCalling")
    facts["license"] = _text(record.get("license")) or None
    facts["source"] = _text(record.get("source")) or None
    facts["tool_flag"] = flag if isinstance(flag, bool) else "not_reported"
    if cpu is not None:
        facts["device"] = _text(cpu.get("device")) or None
        facts["variant_id"] = _text(cpu.get("variantId")) or None
        facts["download_size_mb"] = _positive_number(cpu.get("fileSizeMb"))
        if isinstance(cpu.get("cached"), bool):
            facts["cached"] = cpu["cached"]

    not_public = [
        f"{owner} has source '{_text(item.get('source')) or 'not reported'}'"
        for owner, item in owners
        if _key(item.get("source")) != _key(PUBLIC_SOURCE)
    ]
    if not_public:
        reasons.append(
            _reason("source_not_public", f"{_join(not_public)}; only {PUBLIC_SOURCE} is allowed")
        )

    bad_licenses = [
        f"{owner} has licence '{_text(item.get('license')) or 'not reported'}'"
        for owner, item in owners
        if _key(item.get("license")) not in ALLOWED_LICENSES
    ]
    if bad_licenses:
        reasons.append(
            _reason(
                "license_not_allowed",
                f"{_join(bad_licenses)}; allowed are {_join(ALLOWED_LICENSES)}",
            )
        )

    if cpu is None:
        reasons.append(
            _reason(
                "no_cpu_variant",
                f"alias '{alias}' has no CPU variant with a variant id in the catalog",
            )
        )
    elif facts["download_size_mb"] is None:
        reasons.append(
            _reason(
                "download_size_unknown",
                f"the CPU variant {facts['variant_id'] or '?'} lists no download size, so a "
                "contributor cannot be told what a download would cost",
            )
        )

    if lesson_kind == "agent":
        if flag is False:
            reasons.append(
                _reason(
                    "tool_flag_false",
                    "the catalog says this alias does not support tool calling",
                )
            )
        elif flag is not True:
            reasons.append(
                _reason(
                    "tool_flag_not_reported",
                    "the catalog does not report tool calling for this alias, so it is not "
                    "eligible for an agent lesson",
                )
            )
    return CatalogResult(reasons, warnings, facts)


# ---------------------------------------------------------------------------
# Probe results: judged here, produced by run_probe (or by a test double)
# ---------------------------------------------------------------------------


def probe_problems(result: Mapping[str, Any], variant_id: str, lesson_kind: str) -> List[str]:
    """Why a probe result does not prove the model works. Empty when it does."""
    expected = PROBE_KINDS[lesson_kind]
    problems: List[str] = []
    if result.get("kind") != expected:
        problems.append(f"the probe kind is {result.get('kind')!r}, expected {expected!r}")
    if _key(result.get("variant")) != _key(variant_id):
        problems.append(f"the probe ran {result.get('variant')!r}, not {variant_id!r}")
    error = _text(result.get("error"))
    if error:
        problems.append("the probe raised " + error[:ERROR_LIMIT])
        return problems
    if result.get("status") != "passed":
        problems.append(f"the probe status is {result.get('status')!r}")
    if expected == "tool_round_trip":
        checks = result.get("checks") if isinstance(result.get("checks"), Mapping) else {}
        failed = [name for name in REQUIRED_TOOL_CHECKS if checks.get(name) is not True]
        if failed:
            problems.append("tool round trip checks that did not pass: " + _join(failed))
    else:
        response = result.get("response")
        words = result.get("word_count")
        if not (isinstance(response, str) and response.strip()):
            problems.append("the chat response is empty")
        if (
            isinstance(words, bool)
            or not isinstance(words, int)
            or not 0 < words <= CHAT_MAX_OUTPUT_TOKENS
        ):
            problems.append(
                f"the chat word count {words!r} is not between 1 and {CHAT_MAX_OUTPUT_TOKENS}"
            )
    return problems


def judge_probe(
    result: Any, variant_id: str, lesson_kind: str
) -> Tuple[List[Reason], List[Reason]]:
    """Return (rejections, not executed reasons) for one probe result."""
    if not isinstance(result, Mapping):
        return [_reason("probe_failed", "the probe returned no result")], []
    if result.get("status") == "skipped":
        detail = _text(result.get("reason")) or "the probe was skipped"
        return [], [
            _reason(
                "probe_skipped",
                f"{detail}. Cache the variant yourself, with consent and after checking its "
                "download size, then run the preflight again.",
            )
        ]
    problems = probe_problems(result, variant_id, lesson_kind)
    if problems:
        return [_reason("probe_failed", "; ".join(problems))], []
    return [], []


def sanitise_probe(result: Any) -> Optional[Dict[str, Any]]:
    """Keep only the documented probe fields, and cap the error text."""
    if not isinstance(result, Mapping):
        return None
    clean = {name: result[name] for name in PROBE_FIELDS if name in result}
    if isinstance(clean.get("error"), str):
        clean["error"] = clean["error"][:ERROR_LIMIT]
    return clean


# ---------------------------------------------------------------------------
# The decision
# ---------------------------------------------------------------------------


def evaluate(
    alias: str,
    lesson_kind: str,
    *,
    python_version: Sequence[int],
    sdk_version: Optional[str],
    checked_utc: dt.date,
    aliases: Optional[Sequence[Mapping[str, Any]]] = None,
    variants: Optional[Sequence[Mapping[str, Any]]] = None,
    probe: Optional[Callable[[str, str], Mapping[str, Any]]] = None,
    catalog_error: Optional[str] = None,
    live_error: Optional[str] = None,
) -> Dict[str, Any]:
    """Decide one alias for one kind of lesson. Pure apart from the probe callable.

    Any rejection wins. With none, any NOT EXECUTED reason means nothing was proven.
    Only when every static check passes is the probe called, and acceptance needs a
    passing probe for every lesson kind.
    """
    if lesson_kind not in LESSON_KINDS:
        raise ValueError(f"lesson_kind must be one of {_join(LESSON_KINDS)}")
    reasons, not_executed = environment_findings(python_version, sdk_version)
    warnings: List[Reason] = []
    facts = _blank_facts()

    if catalog_error:
        not_executed.append(_reason("catalog_unreadable", catalog_error))
    elif not aliases or not variants:
        if not live_error:
            not_executed.append(_reason("no_catalog_data", NOT_EXECUTED_REASONS["no_catalog_data"]))
    else:
        outcome = check_catalog(alias, lesson_kind, aliases, variants)
        reasons.extend(outcome.reasons)
        warnings.extend(outcome.warnings)
        facts = outcome.facts
    if live_error:
        not_executed.append(_reason("live_unavailable", live_error))

    probe_result: Optional[Dict[str, Any]] = None
    if not reasons and not not_executed:
        if probe is None:
            not_executed.append(_reason("probe_not_run", NOT_EXECUTED_REASONS["probe_not_run"]))
        else:
            probe_result = sanitise_probe(probe(facts["variant_id"], lesson_kind))
            probe_rejections, probe_not_executed = judge_probe(
                probe_result, facts["variant_id"], lesson_kind
            )
            reasons.extend(probe_rejections)
            not_executed.extend(probe_not_executed)

    if reasons:
        decision = REJECTED
    elif not_executed:
        decision = NOT_EXECUTED
    else:
        decision = ACCEPTED
    return {
        "preflight": PREFLIGHT,
        "checked_utc": checked_utc.isoformat(),
        "decision": decision,
        "lesson_kind": lesson_kind,
        "alias": alias,
        **facts,
        "python": python_label(python_version),
        "sdk_version": sdk_version,
        "sdk_pin": PIN_REQUIREMENT,
        "probe": probe_result,
        "reasons": reasons,
        "not_executed_reasons": not_executed,
        "warnings": warnings,
    }


# ---------------------------------------------------------------------------
# The live path. Only this part touches the SDK, and only with --live.
# ---------------------------------------------------------------------------


def parse_arguments(raw: Any) -> Optional[Dict[str, Any]]:
    """Return the tool arguments only if they match the tool schema exactly; else None."""
    try:
        arguments = json.loads(raw)
    except (TypeError, ValueError):
        return None
    if (
        isinstance(arguments, dict)
        and set(arguments) == {"topic"}
        and isinstance(arguments["topic"], str)
        and arguments["topic"].strip()
    ):
        return arguments
    return None


def lookup_course_topic(topic: str) -> Dict[str, str]:
    """The read-only tool the probe offers to the model."""
    key = topic.strip().lower()
    for name, path in COURSE_TOPICS.items():
        if name in key or key in name:
            return {"topic": name, "lesson": path}
    return {"error": "topic not found"}


def _nested_items(sdk: Any, items: Any) -> Iterator[Any]:
    for item in items:
        yield item
        if isinstance(item, sdk.MessageItem):
            yield from _nested_items(sdk, item.parts)


def _search(sdk: Any, max_output_tokens: int) -> Any:
    return sdk.SearchOptions(temperature=0.0, max_output_tokens=max_output_tokens)


def _chat_probe(sdk: Any, model: Any, result: Dict[str, Any]) -> None:
    parts: List[str] = []
    options = sdk.RequestOptions(search=_search(sdk, CHAT_MAX_OUTPUT_TOKENS))
    with sdk.ChatSession(model) as session:
        session.set_options(options)
        with sdk.Request().add_item(sdk.MessageItem.user(CHAT_PROMPT)) as request:
            with session.process_request(request) as response:
                for item in response:
                    # A non-streaming reply is one assistant message whose parts hold the text.
                    if isinstance(item, sdk.MessageItem):
                        parts.extend(
                            part.text for part in item.parts if isinstance(part, sdk.TextItem)
                        )
                    elif isinstance(item, sdk.TextItem):
                        parts.append(item.text)
                usage = response.get_usage()
    text = "".join(parts).strip()
    result["response"] = text
    result["word_count"] = len(text.split())
    result["prompt_tokens"] = usage.prompt_tokens
    result["completion_tokens"] = usage.completion_tokens
    # Small models do not follow "exactly five words": check for a non-empty, bounded answer.
    passed = bool(text) and result["word_count"] <= CHAT_MAX_OUTPUT_TOKENS
    result["status"] = "passed" if passed else "failed"


def _tool_probe(sdk: Any, model: Any, result: Dict[str, Any]) -> None:
    checks: Dict[str, bool] = {}
    with sdk.ChatSession(model) as session:
        session.add_tool_definition(
            name=TOOL_NAME,
            description="Find the lesson folder for a course topic. Read-only.",
            json_schema=TOOL_SCHEMA,
        )
        first_options = sdk.RequestOptions(
            search=_search(sdk, 200), tool_choice=sdk.ToolChoice.REQUIRED
        )
        question = sdk.MessageItem.user(TOOL_QUESTION)
        call_id = None
        tool_result = None
        with sdk.Request().add_item(question).set_options(first_options) as request:
            with session.process_request(request) as response:
                calls = [
                    item
                    for item in _nested_items(sdk, response)
                    if isinstance(item, sdk.ToolCallItem)
                ]
                checks["tool_called"] = bool(calls)
                if calls:
                    call = calls[0]
                    call_id = call.call_id
                    raw = call.arguments
                    if not isinstance(raw, str):
                        raw = json.dumps(raw)
                    result["tool_call"] = {"name": call.name, "arguments": raw}
                    checks["tool_name_ok"] = call.name == TOOL_NAME
                    arguments = parse_arguments(raw)
                    checks["arguments_valid"] = arguments is not None
                    if checks["tool_name_ok"] and arguments is not None:
                        tool_result = lookup_course_topic(arguments["topic"])

        if tool_result is not None:
            checks["lookup_found"] = "lesson" in tool_result
            # The follow-up must answer in text, so the model may not call the tool again.
            follow_up_options = sdk.RequestOptions(
                search=_search(sdk, 200), tool_choice=sdk.ToolChoice.NONE
            )
            tool_output = sdk.ToolResultItem(call_id=call_id, result=json.dumps(tool_result))
            with sdk.Request().add_item(tool_output).set_options(follow_up_options) as follow_up:
                with session.process_request(follow_up) as final_response:
                    final_text = "".join(
                        item.text
                        for item in _nested_items(sdk, final_response)
                        if isinstance(item, sdk.TextItem)
                        and getattr(item, "type", None) == sdk.TextItemType.DEFAULT
                    ).strip()
            result["final_answer"] = final_text
            checks["answer_uses_result"] = EXPECTED_ANSWER_TEXT in final_text
    result["checks"] = checks
    passed = all(checks.get(name) for name in REQUIRED_TOOL_CHECKS)
    result["status"] = "passed" if passed else "failed"


def run_probe(sdk: Any, manager: Any, variant_id: str, lesson_kind: str) -> Dict[str, Any]:
    """Run the chat or tool call probe on one variant that is already cached.

    Never downloads. A variant that is not cached gives status "skipped". Any exception
    becomes status "failed" with the error text. The model is always unloaded.
    """
    result: Dict[str, Any] = {"kind": PROBE_KINDS[lesson_kind], "variant": variant_id}
    model = None
    try:
        model = manager.catalog.get_model_variant(variant_id)
        if model is None:
            result.update(status="failed", error=f"the SDK catalog has no variant {variant_id}")
        elif not model.is_cached:
            result.update(status="skipped", reason=NOT_CACHED_REASON)
        else:
            model.load()
            if lesson_kind == "agent":
                _tool_probe(sdk, model, result)
            else:
                _chat_probe(sdk, model, result)
    except Exception as error:  # the probe reports every failure; none may escape
        result["status"] = "failed"
        result["error"] = f"{type(error).__name__}: {error}"[:ERROR_LIMIT]
    finally:
        if model is not None:
            try:
                if model.is_loaded:
                    model.unload()
            except Exception as error:
                result["cleanup_error"] = f"{type(error).__name__}: {error}"[:ERROR_LIMIT]
    return result


def _sdk_record(model: Any, source: str, alias_level: bool) -> Dict[str, Any]:
    """One catalog record in the shape of 'foundry model list -o json'."""
    info = model.info
    runtime = getattr(info, "runtime", None)
    device = getattr(getattr(runtime, "device_type", None), "value", None)
    record: Dict[str, Any] = {"alias": model.alias, "source": source}
    record["id" if alias_level else "variantId"] = model.id
    record["device"] = str(device).title() if device else None
    record["executionProvider"] = getattr(runtime, "execution_provider", None)
    if getattr(info, "file_size_mb", None) is not None:
        record["fileSizeMb"] = info.file_size_mb
    record["cached"] = bool(model.is_cached)
    record["license"] = getattr(info, "license", None)
    if alias_level and model.supports_tool_calling is not None:
        record["supportsToolCalling"] = model.supports_tool_calling
    return record


def catalog_from_sdk(sdk: Any, manager: Any) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """Read the alias and variant lists from the SDK, in the shape of the catalog files.

    The SDK has no source field. Its public catalog is reported as 'Public' (an
    assumption the README states) and any other catalog by the name of its type.
    """
    catalog = manager.catalog
    if catalog.catalog_type is sdk.CatalogType.PUBLIC:
        source = PUBLIC_SOURCE
    else:
        source = str(catalog.catalog_type.name).title()
    aliases: List[Dict[str, Any]] = []
    variants: List[Dict[str, Any]] = []
    for model in catalog.list_models():
        aliases.append(_sdk_record(model, source, alias_level=True))
        for variant in model.variants:
            variants.append(_sdk_record(variant, source, alias_level=False))
    return aliases, variants


class LiveRuntime:
    """An initialised SDK. It offers the catalog and the probe, nothing else."""

    def __init__(self, sdk: Any, manager: Any) -> None:
        self._sdk = sdk
        self._manager = manager

    def catalog(self) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
        return catalog_from_sdk(self._sdk, self._manager)

    def probe(self, variant_id: str, lesson_kind: str) -> Dict[str, Any]:
        return run_probe(self._sdk, self._manager, variant_id, lesson_kind)


@contextlib.contextmanager
def open_live_runtime(cache_dir: Optional[str] = None, *, sdk: Any = None) -> Iterator[LiveRuntime]:
    """Initialise the in-process SDK. The SDK is imported here, never at module level.

    It calls no download, execution provider or web service method. sdk is only for
    tests, which pass a double; the real SDK is imported when it is None.
    """
    if sdk is None:
        sdk = importlib.import_module("foundry_local_sdk")
    settings: Dict[str, Any] = {"app_name": APP_NAME}
    if cache_dir:
        settings["model_cache_dir"] = cache_dir
    sdk.FoundryLocalManager.initialize(sdk.Configuration(**settings))
    manager = sdk.FoundryLocalManager.instance
    try:
        yield LiveRuntime(sdk, manager)
    finally:
        manager.close()


def installed_sdk_version() -> Optional[str]:
    try:
        return importlib.metadata.version(SDK_PACKAGE)
    except importlib.metadata.PackageNotFoundError:
        return None


def detect_environment() -> Environment:
    return Environment(tuple(sys.version_info[:3]), installed_sdk_version(), open_live_runtime)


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


def records_from_document(document: Any, key: str) -> List[Mapping[str, Any]]:
    """A catalog file is a list of records or an object holding that list under key."""
    records = document.get(key) if isinstance(document, dict) else document
    if not isinstance(records, list) or not all(isinstance(item, dict) for item in records):
        raise DataError(f"the catalog must be a list of records or an object with a '{key}' list")
    return records


def run(
    alias: str,
    lesson_kind: str,
    environment: Environment,
    *,
    aliases: Optional[Sequence[Mapping[str, Any]]],
    variants: Optional[Sequence[Mapping[str, Any]]],
    catalog_error: Optional[str],
    live: bool,
    cache_dir: Optional[str],
    checked_utc: dt.date,
) -> Dict[str, Any]:
    """Evaluate, opening the live runtime only when asked and only on a setup that can use it."""
    common: Dict[str, Any] = {
        "python_version": environment.python_version,
        "sdk_version": environment.sdk_version,
        "checked_utc": checked_utc,
    }
    rejected, missing = environment_findings(environment.python_version, environment.sdk_version)
    if not live or rejected or missing:
        return evaluate(
            alias,
            lesson_kind,
            aliases=aliases,
            variants=variants,
            catalog_error=catalog_error,
            **common,
        )

    result: Optional[Dict[str, Any]] = None
    try:
        if environment.open_live is None:
            raise RuntimeError("this environment offers no live runtime")
        with environment.open_live(cache_dir) as runtime:
            if aliases is None and variants is None and not catalog_error:
                aliases, variants = runtime.catalog()
            result = evaluate(
                alias,
                lesson_kind,
                aliases=aliases,
                variants=variants,
                catalog_error=catalog_error,
                probe=runtime.probe,
                **common,
            )
    except Exception as error:
        message = f"{type(error).__name__}: {error}"[:ERROR_LIMIT]
        if result is None:
            return evaluate(
                alias,
                lesson_kind,
                aliases=aliases,
                variants=variants,
                catalog_error=catalog_error,
                live_error=message,
                **common,
            )
        result["warnings"].append(_reason("live_cleanup_failed", message))
    return result


def render_summary(result: Mapping[str, Any]) -> str:
    lines = [
        f"Foundry Local preflight: alias {result['alias']}, {result['lesson_kind']} lesson, "
        f"checked {result['checked_utc']} (UTC)"
    ]
    if result["variant_id"]:
        size = result["download_size_mb"]
        lines.append(
            f"  CPU variant {result['variant_id']}, download {size if size else 'unknown'} MB, "
            f"licence {result['license']}, tool flag {result['tool_flag']}"
        )
    for reason in result["reasons"]:
        lines.append(f"  - {reason['code']}: {reason['message']}")
    for reason in result["not_executed_reasons"]:
        lines.append(f"  - NOT EXECUTED, {reason['code']}: {reason['message']}")
    for warning in result["warnings"]:
        lines.append(f"  - warning, {warning['code']}: {warning['message']}")
    if result["decision"] == NOT_EXECUTED:
        lines.append("Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.")
    else:
        lines.append(f"Decision: {result['decision'].upper()}")
    return "\n".join(lines) + "\n"


def _ascii(text: str) -> str:
    return text.encode("ascii", "backslashreplace").decode("ascii")


def _alias(text: str) -> str:
    if not text.strip():
        raise argparse.ArgumentTypeError("name the alias, for example qwen2.5-0.5b")
    return text.strip()


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="foundry_local_preflight.py",
        description=(
            "Decide whether a Foundry Local alias is fit for a lesson. It never downloads a "
            "model and never starts the web service. Exit codes: 0 accepted, 1 rejected, "
            "2 NOT EXECUTED "
            "(also used for a command line that could not be parsed)."
        ),
    )
    parser.add_argument(
        "--alias", required=True, type=_alias, help="the model alias the sample names"
    )
    parser.add_argument(
        "--lesson",
        required=True,
        choices=LESSON_KINDS,
        help="chat needs a reply; agent also needs a tool call round trip",
    )
    parser.add_argument(
        "--catalog-aliases", type=Path, help="JSON saved from 'foundry model list -o json'"
    )
    parser.add_argument(
        "--catalog-variants",
        type=Path,
        help="JSON saved from 'foundry model list --variants -o json'",
    )
    parser.add_argument(
        "--live",
        action="store_true",
        help="probe the model through the installed SDK (the variant must already be cached)",
    )
    parser.add_argument(
        "--cache-dir", help="model cache folder for --live (default: the SDK default)"
    )
    parser.add_argument("--output", type=Path, help="also write the JSON result to this UTF-8 file")
    return parser


def main(
    argv: Optional[Sequence[str]] = None,
    *,
    environment: Optional[Environment] = None,
    stdout: Optional[TextIO] = None,
    stderr: Optional[TextIO] = None,
    today: Optional[dt.date] = None,
) -> int:
    stdout = stdout or sys.stdout
    stderr = stderr or sys.stderr
    parser = build_parser()
    args = parser.parse_args(argv)
    if bool(args.catalog_aliases) != bool(args.catalog_variants):
        parser.error("give --catalog-aliases and --catalog-variants together")
    if args.cache_dir and not args.live:
        parser.error("--cache-dir only applies with --live")
    environment = environment or detect_environment()
    checked_utc = today or dt.datetime.now(dt.timezone.utc).date()

    aliases: Optional[List[Mapping[str, Any]]] = None
    variants: Optional[List[Mapping[str, Any]]] = None
    catalog_error: Optional[str] = None
    if args.catalog_aliases:
        try:
            aliases = records_from_document(load_json_file(args.catalog_aliases), "aliases")
            variants = records_from_document(load_json_file(args.catalog_variants), "variants")
        except DataError as error:
            aliases = variants = None
            catalog_error = str(error)

    result = run(
        args.alias,
        args.lesson,
        environment,
        aliases=aliases,
        variants=variants,
        catalog_error=catalog_error,
        live=args.live,
        cache_dir=args.cache_dir,
        checked_utc=checked_utc,
    )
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
