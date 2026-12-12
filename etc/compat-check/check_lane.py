#!/usr/bin/env python3
"""Check which requirement sets resolve on each Python lane of the course.

The checker asks pip's own resolver, without installing anything, whether a
requirement set has wheels for a target interpreter and platform. It uses
``pip install --dry-run --ignore-installed --only-binary=:all:`` together with
``--python-version``, ``--implementation cp`` and ``--platform``, so it can judge
interpreters (for example Python 3.15.3) and operating systems that are not the
ones running the checker. Nothing is built from source and no sdist code runs.

Statuses printed for each requirement set:

    RESOLVES                  pip found a complete, consistent set of wheels
    NO WHEEL FOR <platform>   at least one package has no usable wheel
    CONFLICT                  wheels exist but the pins contradict each other
    EXPECTED-FAIL             a failure that lanes.json lists, with its reason
    UNEXPECTED-PASS           lanes.json expects a failure but the set resolves
    ERROR                     tool or index problem; this is not evidence

The package index comes from the machine's own pip configuration. This tool
never prints or writes it (see ``Sanitizer``).

Usage (run from the repository root)::

    python etc/compat-check/check_lane.py --lane A
    python etc/compat-check/check_lane.py --lane all --jobs 3 --json out.json
    python etc/compat-check/check_lane.py --matrix --jobs 3 --record DIR
    python etc/compat-check/check_lane.py --set root-requirements --python 3.14 --platform win_amd64
    python etc/compat-check/check_lane.py --from-fixtures etc/compat-check/fixtures --lane B

Exit codes: 0 all sets RESOLVES or EXPECTED-FAIL, 1 a lane check failed,
2 configuration, tool or index error.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import dataclasses
import datetime
import hashlib
import itertools
import json
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path
from typing import Any, Callable, Dict, Iterable, List, Optional, Sequence, Tuple
from urllib.parse import unquote, urlparse

HERE = Path(__file__).resolve().parent
REPO_ROOT = HERE.parent.parent
DEFAULT_CONFIG = HERE / "lanes.json"
FIXTURE_FORMAT = 1

RESOLVES = "RESOLVES"
NO_WHEEL = "NO WHEEL"
CONFLICT = "CONFLICT"
EXPECTED_FAIL = "EXPECTED-FAIL"
UNEXPECTED_PASS = "UNEXPECTED-PASS"
ERROR = "ERROR"
PASSING = (RESOLVES, EXPECTED_FAIL)

# platform markers can be configured per platform or lane (allow-listed in lanes.json);
# python markers are always derived from the lane's interpreter version
PLATFORM_MARKER_KEYS = ("os_name", "sys_platform", "platform_system", "platform_machine")
PYTHON_MARKER_KEYS = ("python_version", "python_full_version", "implementation_name", "platform_python_implementation", "implementation_version")
MARKER_KEYS = PLATFORM_MARKER_KEYS + PYTHON_MARKER_KEYS

# requirement-file options that do not change what is resolved
IGNORED_OPTIONS = ("--default-timeout", "--timeout", "--retries", "--disable-pip-version-check")
WHEEL_BLOCKER_KINDS = ("no-wheel", "requires-python", "pre-release-only")
MAX_PEEL_ROUNDS = 6
NOT_PROBED = "not probed: an earlier probe lost the connection to the index"


class CheckerError(Exception):
    """Configuration, tool or sanitizer problem (exit code 2)."""


class ConfigError(CheckerError):
    pass


class SanitizerError(CheckerError):
    pass


class ReplayMiss(CheckerError):
    pass


# --------------------------------------------------------------------------
# Names and versions
# --------------------------------------------------------------------------


def canonical_name(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


REQ_RE = re.compile(
    r"^\s*(?P<name>[A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?)\s*"
    r"(?P<extras>\[[^\]]*\])?\s*(?P<spec>[^;]*?)\s*(?:;\s*(?P<marker>.*))?$"
)


def split_requirement(line: str) -> Tuple[str, str, Optional[str]]:
    """Return (canonical name, version specifier text, marker text or None)."""
    match = REQ_RE.match(line)
    if not match:
        raise ConfigError(f"not a requirement line: {line[:60]!r}")
    spec = (match.group("spec") or "").replace(" ", "")
    return canonical_name(match.group("name")), spec, match.group("marker")


_VERSION_RE = re.compile(
    r"""^\s*v?(?:(?P<epoch>\d+)!)?(?P<release>\d+(?:\.\d+)*)
    (?P<pre>[-_.]?(?P<pre_l>alpha|beta|preview|pre|rc|a|b|c)[-_.]?(?P<pre_n>\d+)?)?
    (?P<post>-(?P<post_n1>\d+)|[-_.]?(?P<post_l>post|rev|r)[-_.]?(?P<post_n2>\d+)?)?
    (?P<dev>[-_.]?dev[-_.]?(?P<dev_n>\d+)?)?
    (?:\+(?P<local>[a-z0-9]+(?:[-_.][a-z0-9]+)*))?\s*$""",
    re.IGNORECASE | re.VERBOSE,
)
_PRE_ORDER = {"a": 0, "alpha": 0, "b": 1, "beta": 1, "c": 2, "rc": 2, "pre": 2, "preview": 2}


def parse_version(text: str) -> Dict[str, Any]:
    match = _VERSION_RE.match(text)
    if not match:
        raise ValueError(f"not a PEP 440 version: {text!r}")
    release = tuple(int(part) for part in match.group("release").split("."))
    pre = None
    if match.group("pre_l"):
        pre = (_PRE_ORDER[match.group("pre_l").lower()], int(match.group("pre_n") or 0))
    post = None
    if match.group("post"):
        post = int(match.group("post_n1") or match.group("post_n2") or 0)
    dev = None
    if match.group("dev") is not None:
        dev = int(match.group("dev_n") or 0)
    local = match.group("local")
    return {
        "epoch": int(match.group("epoch") or 0),
        "release": release,
        "pre": pre,
        "post": post,
        "dev": dev,
        "local": tuple(re.split(r"[-_.]", local.lower())) if local else None,
    }


def version_key(text: str) -> Tuple:
    """Sort key for PEP 440 versions (own implementation, stdlib only)."""
    parts = parse_version(text)
    release = list(parts["release"])
    while len(release) > 1 and release[-1] == 0:
        release.pop()
    if parts["pre"] is None and parts["post"] is None and parts["dev"] is not None:
        pre_key = (-1, 0)
    elif parts["pre"] is None:
        pre_key = (3, 0)
    else:
        pre_key = parts["pre"]
    post_key = (0, 0) if parts["post"] is None else (1, parts["post"])
    dev_key = (1, 0) if parts["dev"] is None else (0, parts["dev"])
    local = parts["local"]
    local_key = (0,) if local is None else (1,) + tuple((1, int(p)) if p.isdigit() else (0, p) for p in local)
    return (parts["epoch"], tuple(release), pre_key, post_key, dev_key, local_key)


def is_prerelease(text: str) -> bool:
    parts = parse_version(text)
    return parts["pre"] is not None or parts["dev"] is not None


_CLAUSE_RE = re.compile(r"^(~=|===|==|!=|<=|>=|<|>)\s*(\S+)$")


def version_matches(version: str, spec: str) -> bool:
    """Approximate PEP 440 matching, used only to explain a failure."""
    spec = spec.strip()
    if not spec:
        return True
    for clause in (c for c in spec.split(",") if c.strip()):
        match = _CLAUSE_RE.match(clause.strip())
        if not match:
            raise ValueError(f"unsupported specifier: {clause!r}")
        op, target = match.groups()
        if op == "===":
            ok = version == target
        elif op in ("==", "!=") and target.endswith(".*"):
            prefix = parse_version(target[:-2])["release"]
            have = parse_version(version)["release"]
            ok = have[: len(prefix)] == prefix
            ok = ok if op == "==" else not ok
        elif op == "~=":
            floor = parse_version(target)["release"]
            have = parse_version(version)["release"]
            ok = version_key(version) >= version_key(target) and have[: len(floor) - 1] == floor[:-1]
        else:
            have_key, want_key = version_key(version), version_key(target)
            if op in ("==", "!=") and parse_version(target)["local"] is None:
                have_key = have_key[:-1] + ((0,),)
            ok = {
                "==": have_key == want_key,
                "!=": have_key != want_key,
                "<=": have_key <= want_key,
                ">=": have_key >= want_key,
                "<": have_key < want_key,
                ">": have_key > want_key,
            }[op]
        if not ok:
            return False
    return True


def parse_python(text: str) -> Tuple[int, int, Optional[int]]:
    match = re.fullmatch(r"(\d+)\.(\d+)(?:\.(\d+))?", text.strip())
    if not match:
        raise ConfigError(f"Python version must look like 3.14 or 3.15.3, got {text!r}")
    patch = int(match.group(3)) if match.group(3) is not None else None
    return int(match.group(1)), int(match.group(2)), patch


# --------------------------------------------------------------------------
# Configuration (lanes.json)
# --------------------------------------------------------------------------


def load_config(path: Path) -> Dict[str, Any]:
    try:
        cfg = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ConfigError(f"cannot read {path}: {exc}") from exc
    return cfg


def validate_config(cfg: Dict[str, Any], repo_root: Optional[Path] = None) -> List[str]:
    """Return a list of problems; an empty list means the configuration is usable."""
    problems: List[str] = []

    def need(condition: bool, message: str) -> None:
        if not condition:
            problems.append(message)

    need(cfg.get("schema_version") == 1, "schema_version must be 1")
    allowed = cfg.get("allowed_marker_overrides")
    need(isinstance(allowed, list) and bool(allowed), "allowed_marker_overrides must be a non-empty list")
    allowed = allowed if isinstance(allowed, list) else []
    for key in allowed:
        need(key in PLATFORM_MARKER_KEYS, f"allowed_marker_overrides: {key!r} cannot be overridden (python markers come from the lane's python)")

    platforms = cfg.get("platforms")
    need(isinstance(platforms, dict) and bool(platforms), "platforms must be a non-empty object")
    platforms = platforms if isinstance(platforms, dict) else {}
    for name, entry in platforms.items():
        pips = entry.get("pip_platforms") if isinstance(entry, dict) else None
        need(isinstance(pips, list) and bool(pips) and all(isinstance(p, str) for p in pips), f"platform {name}: pip_platforms must be a list of strings")
        markers = entry.get("markers") if isinstance(entry, dict) else None
        need(isinstance(markers, dict), f"platform {name}: markers must be an object")
        for key in markers or {}:
            need(key in allowed, f"platform {name}: marker {key!r} is not in allowed_marker_overrides")

    sets = cfg.get("requirement_sets")
    need(isinstance(sets, dict) and bool(sets), "requirement_sets must be a non-empty object")
    sets = sets if isinstance(sets, dict) else {}
    for name, entry in sets.items():
        if not isinstance(entry, dict):
            problems.append(f"requirement set {name}: must be an object")
            continue
        has_file, has_inline = "file" in entry, "inline" in entry
        need(has_file != has_inline, f"requirement set {name}: give exactly one of file or inline")
        if has_inline:
            need(isinstance(entry["inline"], list) and bool(entry["inline"]), f"requirement set {name}: inline must be a non-empty list")
        if has_file:
            path = Path(str(entry["file"]))
            need(not path.is_absolute() and ".." not in path.parts, f"requirement set {name}: file must be a relative path inside the repository")
            if repo_root is not None:
                need((repo_root / path).is_file(), f"requirement set {name}: {entry['file']} does not exist")
        if "section" in entry:
            need(entry["section"] == "pip", f"requirement set {name}: only section 'pip' is supported")

    matrix = cfg.get("matrix", {})
    need(isinstance(matrix, dict), "matrix must be an object")
    for python in matrix.get("pythons", []):
        try:
            parse_python(python)
        except ConfigError as exc:
            problems.append(f"matrix: {exc}")
    for platform in matrix.get("platforms", []):
        need(platform in platforms, f"matrix: unknown platform {platform}")
    for set_name in matrix.get("sets", []):
        need(set_name in sets, f"matrix: unknown requirement set {set_name}")

    lanes = cfg.get("lanes")
    need(isinstance(lanes, dict) and bool(lanes), "lanes must be a non-empty object")
    lanes = lanes if isinstance(lanes, dict) else {}
    for lane_id, lane in lanes.items():
        where = f"lane {lane_id}"
        try:
            parse_python(lane.get("python", ""))
        except ConfigError as exc:
            problems.append(f"{where}: {exc}")
        need(bool(lane.get("platforms")), f"{where}: platforms must be a non-empty list")
        for platform in lane.get("platforms", []):
            need(platform in platforms, f"{where}: unknown platform {platform}")
        for key in lane.get("marker_overrides", {}):
            need(key in allowed, f"{where}: marker override {key!r} is not in allowed_marker_overrides")
        for set_name in lane.get("sets", []):
            need(set_name in sets, f"{where}: unknown requirement set {set_name}")
        need(bool(lane.get("sets")) or bool(lane.get("expected_fail")), f"{where}: needs sets or expected_fail entries")
        for entry in lane.get("expected_fail", []):
            need(entry.get("set") in sets, f"{where}: expected_fail refers to unknown set {entry.get('set')!r}")
            need(entry.get("set") not in lane.get("sets", []), f"{where}: {entry.get('set')!r} is both in sets and in expected_fail")
            names = entry.get("packages")
            need(isinstance(names, list) and bool(names), f"{where}: expected_fail {entry.get('set')!r} needs a packages list")
            need(isinstance(entry.get("reason"), str) and len(entry["reason"].strip()) >= 20, f"{where}: expected_fail {entry.get('set')!r} needs a reason of at least 20 characters")
            for platform in entry.get("platforms", []):
                need(platform in lane.get("platforms", []), f"{where}: expected_fail platform {platform} is not a lane platform")
    return problems


# --------------------------------------------------------------------------
# Requirement sets
# --------------------------------------------------------------------------


@dataclasses.dataclass(frozen=True)
class SetDef:
    name: str
    lines: Tuple[str, ...]
    pre: bool = False
    note: str = ""
    source: str = ""

    @property
    def key(self) -> Tuple[Tuple[str, ...], bool]:
        return (self.lines, self.pre)

    @property
    def digest(self) -> str:
        return hashlib.sha256((json.dumps(list(self.lines)) + str(self.pre)).encode("utf-8")).hexdigest()[:16]


def _join_continuations(raw_lines: Iterable[str]) -> Iterable[str]:
    pending = ""
    for raw in raw_lines:
        text = raw.rstrip("\r\n")
        if text.rstrip().endswith("\\"):
            pending += text.rstrip()[:-1]  # pip joins the pieces with nothing in between
            continue
        yield pending + text
        pending = ""
    if pending:
        yield pending


def _strip_comment(text: str) -> str:
    return re.sub(r"(^|\s)#.*$", "", text).strip()


def parse_requirement_lines(raw_lines: Iterable[str], base_dir: Path, _seen: Optional[set] = None) -> Tuple[List[str], bool]:
    """Flatten requirement lines (and -r includes) into plain PEP 508 lines.

    Index options, URLs, editable installs and local paths are refused so that a
    requirement file can never steer the checker to another index.
    """
    seen = _seen if _seen is not None else set()
    lines: List[str] = []
    pre = False
    for raw in _join_continuations(raw_lines):
        text = _strip_comment(raw)
        if not text:
            continue
        if text.startswith("-"):
            include = re.match(r"^(?:-r|--requirement)(?:\s*=\s*|\s+|(?=\S))(\S.*)$", text)
            option = re.split(r"[\s=]", text, maxsplit=1)[0]
            if include:
                target = (base_dir / include.group(1).strip()).resolve()
                if target in seen:
                    raise ConfigError(f"requirement include loop at {target.name}")
                seen.add(target)
                try:
                    inner = target.read_text(encoding="utf-8").splitlines()
                except OSError as exc:
                    raise ConfigError(f"cannot read included requirement file {target.name}: {exc}") from exc
                inner_lines, inner_pre = parse_requirement_lines(inner, target.parent, seen)
                lines.extend(inner_lines)
                pre = pre or inner_pre
            elif option in IGNORED_OPTIONS:
                continue
            elif option == "--pre":
                pre = True
            else:
                raise ConfigError(f"requirement option {option} is not supported by the checker")
            continue
        if "://" in text or " @ " in text or text.startswith(("git+", "file:", ".", "/", "\\")):
            raise ConfigError(f"direct URL or path requirements are not supported: {text[:40]!r}")
        if not REQ_RE.match(text):
            raise ConfigError(f"not a requirement line: {text[:60]!r}")
        lines.append(text)
    return lines, pre


def extract_yml_pip_lines(text: str) -> List[str]:
    """Return the entries of the ``- pip:`` list in a conda environment.yml."""
    pip_indent: Optional[int] = None
    items: List[str] = []
    for line in text.splitlines():
        if pip_indent is None:
            match = re.match(r"^(\s*)-\s*pip:\s*(#.*)?$", line)
            if match:
                pip_indent = len(match.group(1))
            continue
        if not line.strip() or line.strip().startswith("#"):
            continue
        if len(line) - len(line.lstrip()) <= pip_indent:
            break
        match = re.match(r"^\s*-\s+(.*)$", line)
        if match:
            item = match.group(1).strip()
            if len(item) >= 2 and item[0] == item[-1] and item[0] in "\"'":
                item = item[1:-1]
            items.append(item)
    if pip_indent is None:
        raise ConfigError("no '- pip:' section found")
    return items


def load_set(name: str, entry: Dict[str, Any], repo_root: Path) -> SetDef:
    note = str(entry.get("note", ""))
    pre = bool(entry.get("pre", False))
    if "inline" in entry:
        lines, more_pre = parse_requirement_lines(entry["inline"], repo_root)
        return SetDef(name, tuple(lines), pre or more_pre, note, "inline")
    path = (repo_root / entry["file"]).resolve()
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ConfigError(f"cannot read {entry['file']}: {exc}") from exc
    raw = extract_yml_pip_lines(text) if entry.get("section") == "pip" else text.splitlines()
    lines, more_pre = parse_requirement_lines(raw, path.parent, {path})
    return SetDef(name, tuple(lines), pre or more_pre, note, str(entry["file"]).replace("\\", "/"))


def load_sets(cfg: Dict[str, Any], repo_root: Path, wanted: Optional[Iterable[str]] = None) -> Dict[str, SetDef]:
    names = list(wanted) if wanted is not None else list(cfg["requirement_sets"])
    return {name: load_set(name, cfg["requirement_sets"][name], repo_root) for name in names}


def canonical_groups(sets: Dict[str, SetDef], order: Sequence[str]) -> Dict[str, List[str]]:
    """Map the first set of each distinct (lines, pre) to the later sets that equal it."""
    owners: Dict[Tuple[Tuple[str, ...], bool], str] = {}
    groups: Dict[str, List[str]] = {}
    for name in order:
        key = sets[name].key
        if key in owners:
            groups[owners[key]].append(name)
        else:
            owners[key] = name
            groups[name] = []
    return groups


# --------------------------------------------------------------------------
# Marker environment for the target (see run_pip_shim)
# --------------------------------------------------------------------------


def python_markers(python: str) -> Dict[str, str]:
    major, minor, patch = parse_python(python)
    full = f"{major}.{minor}.{patch if patch is not None else 0}"
    return {
        "python_version": f"{major}.{minor}",
        "python_full_version": full,
        "implementation_name": "cpython",
        "platform_python_implementation": "CPython",
        "implementation_version": full,
    }


def marker_overrides(cfg: Dict[str, Any], platform: str, python: str, lane_overrides: Optional[Dict[str, str]] = None) -> Dict[str, str]:
    """Marker environment for one target: platform defaults, lane overrides, then python markers."""
    merged: Dict[str, str] = dict(cfg["platforms"][platform]["markers"])
    merged.update(lane_overrides or {})
    rejected = sorted(key for key in merged if key not in cfg["allowed_marker_overrides"])
    if rejected:
        raise ConfigError(f"marker override(s) not allowed by lanes.json: {', '.join(rejected)}")
    merged.update(python_markers(python))
    return merged


def run_pip_shim(pip_args: Sequence[str]) -> int:
    """Run pip with its marker environment replaced by the target's.

    pip evaluates environment markers (``sys_platform``, ``python_version`` ...)
    against the interpreter that runs it, even with ``--platform`` and
    ``--python-version``. Without this shim a Linux dry run on Windows would pull
    Windows-only dependencies and a Python 3.11 dry run would evaluate markers as
    3.13. The overrides come from COMPAT_CHECK_MARKERS (JSON, allow-listed keys).
    """
    import pip._vendor.packaging.markers as markers  # patched before pip imports it

    overrides = json.loads(os.environ.get("COMPAT_CHECK_MARKERS", "{}"))
    bad = sorted(key for key in overrides if key not in MARKER_KEYS)
    if bad:
        print(f"ERROR: shim refuses marker override(s): {', '.join(bad)}", file=sys.stderr)
        return 3
    original = markers.default_environment

    def patched() -> Dict[str, str]:
        environment = dict(original())
        environment.update(overrides)
        return environment

    markers.default_environment = patched
    for key, value in overrides.items():
        if patched().get(key) != value or not markers.Marker(f'{key} == "{value}"').evaluate():
            print(f"ERROR: shim could not apply marker override {key}", file=sys.stderr)
            return 3
    from pip._internal.cli.main import main as pip_main

    return int(pip_main(list(pip_args)) or 0)


# --------------------------------------------------------------------------
# Wheels and pip reports
# --------------------------------------------------------------------------

_WHEEL_RE = re.compile(r"^(?P<name>[^-]+)-(?P<version>[^-]+)(?:-(?P<build>\d[^-]*))?-(?P<py>[^-]+)-(?P<abi>[^-]+)-(?P<plat>[^-]+)\.whl$")


def wheel_tag(filename: str) -> str:
    """Compressed tag of a wheel file name, for example cp312-cp312-win_amd64."""
    match = _WHEEL_RE.match(filename or "")
    if not match:
        return ""
    return f"{match.group('py')}-{match.group('abi')}-{match.group('plat')}"


def short_tag(tag: str) -> str:
    """Shorten multi-platform tags: manylinux_2_17_x86_64.manylinux2014_x86_64 -> manylinux_2_17_x86_64+1."""
    parts = tag.split("-")
    if len(parts) == 3 and "." in parts[2]:
        plats = parts[2].split(".")
        parts[2] = f"{plats[0]}+{len(plats) - 1}"
    return "-".join(parts)


def _filename_from_url(url: str) -> str:
    path = urlparse(url).path
    return unquote(path.rsplit("/", 1)[-1])


@dataclasses.dataclass
class Row:
    name: str
    version: str
    tag: str
    requested: bool = False
    requires_python: str = ""

    def to_json(self) -> Dict[str, Any]:
        return {"name": self.name, "version": self.version, "tag": self.tag, "requested": self.requested}


def slim_report(raw: Dict[str, Any]) -> Dict[str, Any]:
    """Keep only what the checker needs from a pip report. No URL survives."""
    install = []
    for item in raw.get("install", []):
        info = item.get("download_info") or {}
        meta = item.get("metadata") or {}
        install.append(
            {
                "name": str(meta.get("name", "")),
                "version": str(meta.get("version", "")),
                "wheel": _filename_from_url(str(info.get("url", ""))),
                "requested": bool(item.get("requested", False)),
                "yanked": bool(item.get("is_yanked", False)),
                "requires_python": str(meta.get("requires_python", "")),
            }
        )
    environment = {key: value for key, value in (raw.get("environment") or {}).items() if key in MARKER_KEYS}
    return {"pip_version": str(raw.get("pip_version", "")), "install": install, "environment": environment}


def rows_from_report(report: Dict[str, Any]) -> List[Row]:
    rows = [
        Row(item.get("name") or "?", item.get("version") or "?", wheel_tag(item.get("wheel", "")), bool(item.get("requested")), item.get("requires_python", ""))
        for item in report.get("install", [])
    ]
    rows.sort(key=lambda row: row.name.lower())
    return rows


def check_environment(report: Dict[str, Any], expected: Dict[str, str]) -> List[str]:
    """Compare the marker environment pip recorded with the one we asked for."""
    recorded = report.get("environment") or {}
    return [f"{key}: expected {value!r}, pip used {recorded.get(key)!r}" for key, value in expected.items() if recorded.get(key) != value]


# --------------------------------------------------------------------------
# Reading pip's failure text
# --------------------------------------------------------------------------

_NETWORK_SIGNS = re.compile(
    r"HTTP error|Client Error|Server Error|Could not fetch URL|Connection (?:aborted|reset|refused|error|broken)|"
    r"Read timed out|timed out|Max retries exceeded|Temporary failure|RemoteDisconnected|SSLError|ProxyError|"
    r"Network is unreachable|IncompleteRead|UNEXPECTED_EOF|NewConnectionError|Failed to establish a new connection|"
    r"getaddrinfo failed|Name or service not known|ReadTimeoutError|ConnectTimeout|Remote end closed",
    re.IGNORECASE,
)
_LOG_PREFIX = re.compile(r"^(?:WARNING|ERROR|INFO):\s*", re.IGNORECASE)
_RETRY_NOISE = re.compile(r"Retrying \(Retry\([^)]*\)\) after ")
_TOOL_SIGNS = re.compile(r"Traceback \(most recent call last\)|OSError|ResolutionTooDeep|exceeded maximum depth|shim could not|shim refuses", re.IGNORECASE)
_NO_CANDIDATE = re.compile(
    r"Could not find a version that satisfies the requirement (?P<req>.+?)(?: \(from (?P<parent>[^)]+)\))? \(from versions: (?P<versions>[^)]*)\)"
)
_IGNORED_PYTHON = re.compile(r"Ignored the following versions that require a different python version: (?P<items>.+)")
_IGNORED_YANKED = re.compile(r"Ignored the following yanked versions: (?P<items>.+)")
_WRONG_PYTHON = re.compile(r"Package '(?P<pkg>[^']+)' requires a different Python: (?P<py>\S+) not in '(?P<spec>[^']*)'")


@dataclasses.dataclass
class Failure:
    kind: str  # no-wheel | conflict | requires-python | error
    message: str = ""
    requirement: str = ""
    package: str = ""
    parent: str = ""
    versions: List[str] = dataclasses.field(default_factory=list)
    ignored_python: List[Tuple[str, str]] = dataclasses.field(default_factory=list)
    yanked: List[str] = dataclasses.field(default_factory=list)
    conflict: List[str] = dataclasses.field(default_factory=list)
    conflict_packages: List[str] = dataclasses.field(default_factory=list)


def is_transient(stderr: Sequence[str]) -> bool:
    return bool(_NETWORK_SIGNS.search("\n".join(stderr)))


def _block_after(lines: Sequence[str], header: str) -> List[str]:
    out: List[str] = []
    for index, line in enumerate(lines):
        if line.strip().startswith(header):
            for follower in lines[index + 1 :]:
                if not follower.strip():
                    break
                out.append(follower.strip())
            break
    return out


def conflict_lines(stdout: Sequence[str]) -> List[str]:
    """Pick the conflict explanation out of pip's log, which pip writes to stdout.

    pip also adds "Additionally, some packages in these conflicts have no matching
    distributions". pip 26.1 lists every package named in a conflict there, even
    ones with many wheels, so that block is left out.
    """
    out: List[str] = []
    keep = False
    skip = False
    for line in stdout:
        text = line.strip()
        if text.startswith("The conflict is caused by"):
            keep, skip = True, False
        elif text.startswith("Additionally, some packages in these conflicts"):
            skip = True
        elif text.startswith("To fix this you could try to"):
            keep = False
        elif skip and not text:
            skip = False
        if keep and not skip:
            out.append(line.rstrip())
    while out and not out[-1].strip():
        out.pop()
    return out


def parse_failure(stderr: Sequence[str]) -> Failure:
    """Classify pip's stderr from a failed dry run. Index problems are 'error'."""
    text = "\n".join(stderr)
    if _NETWORK_SIGNS.search(text) or _TOOL_SIGNS.search(text):
        pattern = _NETWORK_SIGNS if _NETWORK_SIGNS.search(text) else _TOOL_SIGNS
        line = next((l for l in stderr if pattern.search(l)), stderr[-1] if stderr else "")
        line = _RETRY_NOISE.sub("Retrying after ", _LOG_PREFIX.sub("", line.strip()))
        return Failure("error", message=line[:200])
    ignored: List[Tuple[str, str]] = []
    yanked: List[str] = []
    for line in stderr:
        match = _IGNORED_PYTHON.search(line)
        if match:
            for item in match.group("items").split("; "):
                bits = re.match(r"^(\S+) Requires-Python (.+)$", item.strip())
                if bits:
                    ignored.append((bits.group(1), bits.group(2)))
        match = _IGNORED_YANKED.search(line)
        if match:
            yanked = [v.strip() for v in match.group("items").split(",") if v.strip()]
    for line in stderr:
        match = _NO_CANDIDATE.search(line)
        if match:
            requirement = match.group("req").strip()
            versions = [v.strip() for v in match.group("versions").split(",") if v.strip() and v.strip() != "none"]
            try:
                package = split_requirement(requirement)[0]
            except ConfigError:
                package = canonical_name(requirement.split()[0])
            return Failure(
                "no-wheel",
                message=line.strip()[:240],
                requirement=requirement,
                package=package,
                parent=canonical_name(match.group("parent")) if match.group("parent") else "",
                versions=versions,
                ignored_python=ignored,
                yanked=yanked,
            )
    for line in stderr:
        match = _WRONG_PYTHON.search(line)
        if match:
            return Failure("requires-python", message=line.strip()[:240], package=canonical_name(match.group("pkg")), requirement=match.group("pkg"), ignored_python=[("", match.group("spec"))])
    if "conflicting dependencies" in text or "The conflict is caused by" in text:
        block = _block_after(stderr, "The conflict is caused by")
        names: List[str] = []
        for entry in block:
            requested = re.match(r"^The user requested\s+(\S+)", entry)
            depends = re.match(r"^(\S+)\s+\S+\s+depends on\s+(\S+)", entry)
            for raw in ([requested.group(1)] if requested else []) + (list(depends.groups()) if depends else []):
                try:
                    name = split_requirement(raw)[0]
                except ConfigError:
                    continue
                if name not in names:
                    names.append(name)
        head = next((l.strip() for l in stderr if "Cannot install" in l), "dependency conflict")
        message = "; ".join(block) if block else head
        return Failure("conflict", message=message[:240], conflict=block, conflict_packages=names)
    last = next((l.strip() for l in reversed(stderr) if l.strip()), "pip failed without a message")
    return Failure("error", message=last[:200])


# --------------------------------------------------------------------------
# Keeping the index out of everything the checker prints or writes
# --------------------------------------------------------------------------

_URL_RE = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*://[^\s'\"<>)\]]+")
# pip names the request that it retries by its path and query only, without the host. Through a redirect to
# storage, that path holds a signed download link.
_RETRY_PATH_RE = re.compile(r"(after connection broken by .*?': )/\S*")
_SIGNED_LINK_RE = re.compile(r"[?&](?:sig|skoid|sktid)=|\.blob\?", re.IGNORECASE)
_GENERIC_PATH_WORDS = {"simple", "pypi", "pip", "index", "packages", "api", "v1", "v2", "v3", "files", "https", "http", "www", "org", "com", "net"}


class Sanitizer:
    """Removes the configured index (URL, host, feed path, credentials) from text.

    The index strings are read from pip's own configuration and PIP_* variables
    at run time and are never stored on disk. Any URL is replaced by <url>.
    """

    def __init__(self, secrets: Iterable[str] = ()) -> None:
        self._tokens = sorted({s.strip() for s in secrets if s and len(s.strip()) >= 4}, key=len, reverse=True)
        self._home = str(Path.home())

    @classmethod
    def from_environment(cls, python: str = sys.executable) -> "Sanitizer":
        secrets: List[str] = []
        env = {k: v for k, v in os.environ.items()}
        values: List[str] = []
        for key in ("PIP_INDEX_URL", "PIP_EXTRA_INDEX_URL", "PIP_FIND_LINKS", "PIP_TRUSTED_HOST", "PIP_PROXY", "HTTPS_PROXY", "HTTP_PROXY"):
            if env.get(key):
                values.append(env[key])
        try:
            listing = subprocess.run(
                [python, "-m", "pip", "config", "list"], capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120, env={**env, "PIP_NO_INPUT": "1"}
            ).stdout
        except (OSError, subprocess.SubprocessError):
            listing = ""
        for line in listing.splitlines():
            key, _, value = line.partition("=")
            if re.search(r"index|find-links|trusted-host|proxy|cert|keyring", key, re.IGNORECASE) or "://" in value:
                values.append(value.strip().strip("'\""))
        for value in values:
            for item in re.split(r"\s+", value.strip()):
                if not item:
                    continue
                secrets.append(item)
                parsed = urlparse(item)
                for part in (parsed.netloc, parsed.hostname, parsed.username, parsed.password):
                    if part:
                        secrets.append(part)
                for segment in parsed.path.split("/"):
                    if len(segment) >= 4 and segment.lower() not in _GENERIC_PATH_WORDS:
                        secrets.append(segment)
        return cls(secrets)

    def clean(self, text: str) -> str:
        # URLs go first, so that no "scheme://" is left behind when a token inside one is replaced
        out = _URL_RE.sub("<url>", text)
        out = _RETRY_PATH_RE.sub(r"\1<path>", out)
        for token in self._tokens:
            out = re.sub(re.escape(token), "<index>", out, flags=re.IGNORECASE)
        if self._home:
            out = re.sub(re.escape(self._home), "~", out, flags=re.IGNORECASE)
        return out

    def clean_lines(self, text: str) -> List[str]:
        lines = []
        for line in text.splitlines():
            if re.match(r"^\s*Looking in (indexes|links):", line):
                continue
            lines.append(self.clean(line).rstrip())
        while lines and not lines[-1]:
            lines.pop()
        return lines

    def assert_clean(self, text: str, label: str = "output") -> None:
        """Raise if text still holds an index token, a URL, a hashed download link or a signed link."""
        lowered = text.lower()
        if any(token.lower() in lowered for token in self._tokens):
            raise SanitizerError(f"{label} still contains a configured index string; refusing to write it")
        if "://" in text or re.search(r"\.whl#|\bsha256=", text):
            raise SanitizerError(f"{label} still contains a URL or download hash; refusing to write it")
        if _SIGNED_LINK_RE.search(text):
            raise SanitizerError(f"{label} still contains a signed download link; refusing to write it")


# --------------------------------------------------------------------------
# Running pip (live), replaying recorded runs, and sharing results
# --------------------------------------------------------------------------

_RUN_COUNTER = itertools.count(1)
_REPORT_START = re.compile(r"^\{\s*$", re.MULTILINE)
# pip runs at the same time across all cells and probes (set from --max-pip)
PIP_SLOTS = threading.BoundedSemaphore(4)


@dataclasses.dataclass
class RunResult:
    """One pip dry run: a whole requirement set ("full") or one line with --no-deps ("probe")."""

    kind: str
    lines: Tuple[str, ...]
    pre: bool
    returncode: int
    stderr: List[str] = dataclasses.field(default_factory=list)
    report: Optional[Dict[str, Any]] = None
    error: str = ""
    seconds: float = 0.0

    @property
    def key(self) -> Tuple[str, Tuple[str, ...], bool]:
        return (self.kind, self.lines, self.pre)

    def to_json(self) -> Dict[str, Any]:
        return {
            "kind": self.kind,
            "lines": list(self.lines),
            "pre": self.pre,
            "returncode": self.returncode,
            "stderr": self.stderr,
            "report": self.report,
            "error": self.error,
            "seconds": round(self.seconds, 1),
        }

    @classmethod
    def from_json(cls, data: Dict[str, Any]) -> "RunResult":
        return cls(
            str(data["kind"]),
            tuple(data["lines"]),
            bool(data["pre"]),
            int(data["returncode"]),
            list(data.get("stderr", [])),
            data.get("report"),
            str(data.get("error", "")),
            float(data.get("seconds", 0.0)),
        )


def build_pip_args(
    python: str,
    pip_platforms: Sequence[str],
    req_file: Path,
    target_dir: Path,
    pre: bool = False,
    no_deps: bool = False,
    cache_dir: Optional[Path] = None,
) -> List[str]:
    """Arguments for ``pip``: a dry run that resolves wheels for another interpreter and platform."""
    args = [
        "install",
        "--dry-run",
        "--ignore-installed",
        "--only-binary=:all:",
        "--python-version",
        python,
        "--implementation",
        "cp",
    ]
    for platform in pip_platforms:
        args += ["--platform", platform]
    args += ["--target", str(target_dir), "--report", "-", "--disable-pip-version-check", "--no-input", "--progress-bar", "off"]
    if cache_dir is not None:
        args += ["--cache-dir", str(cache_dir)]
    if pre:
        args.append("--pre")
    if no_deps:
        args.append("--no-deps")
    args += ["-r", str(req_file)]
    return args


class LivePip:
    """Runs pip's resolver (dry run, nothing installed) for one Python version and platform."""

    RETRY_PAUSE = 10  # seconds between a network error and the next try

    def __init__(
        self,
        cfg: Dict[str, Any],
        python: str,
        platform: str,
        lane_overrides: Optional[Dict[str, str]],
        work_dir: Path,
        sanitizer: Sanitizer,
        timeout: int = 900,
        retries: int = 1,
        cache_dir: Optional[Path] = None,
        verbose: bool = False,
    ) -> None:
        self.python = python
        self.platform = platform
        self.markers = marker_overrides(cfg, platform, python, lane_overrides)
        self.pip_platforms = list(cfg["platforms"][platform]["pip_platforms"])
        self.work_dir = Path(work_dir)
        self.sanitizer = sanitizer
        self.timeout = timeout
        self.retries = retries
        self.cache_dir = cache_dir
        self.verbose = verbose

    def run(self, kind: str, lines: Sequence[str], pre: bool) -> RunResult:
        lines = tuple(lines)
        attempt = 0
        while True:
            result = self._run_once(kind, lines, pre)
            if result.returncode != 0 and not result.error and attempt < self.retries and is_transient(result.stderr):
                attempt += 1
                time.sleep(self.RETRY_PAUSE)
                continue
            if self.verbose:
                what = lines[0] if kind == "probe" else f"{len(lines)} requirements"
                outcome = result.error or ("ok" if result.returncode == 0 else "pip failed")
                emit(f"    pip {kind:5} py{self.python} {self.platform} {what}: {outcome} ({result.seconds:.0f} s)", sys.stderr)
            return result

    def _scrub(self, text: str, req_file: Path) -> List[str]:
        text = text.replace(str(req_file), "requirements.txt").replace(str(self.work_dir), "<work>")
        return self.sanitizer.clean_lines(text)

    def _run_once(self, kind: str, lines: Tuple[str, ...], pre: bool) -> RunResult:
        number = next(_RUN_COUNTER)
        req_file = self.work_dir / f"req-{number}.txt"
        req_file.write_text("\n".join(lines) + "\n", encoding="utf-8")
        args = build_pip_args(self.python, self.pip_platforms, req_file, self.work_dir / "target", pre, kind == "probe", self.cache_dir)
        env = dict(os.environ)
        env.update(
            {
                "COMPAT_CHECK_MARKERS": json.dumps(self.markers),
                "PIP_DISABLE_PIP_VERSION_CHECK": "1",
                "PIP_NO_INPUT": "1",
                "PYTHONUTF8": "1",
                "PYTHONIOENCODING": "utf-8",
                "TMP": str(self.work_dir),
                "TEMP": str(self.work_dir),
                "TMPDIR": str(self.work_dir),
            }
        )
        started = time.time()
        try:
            with PIP_SLOTS:
                started = time.time()
                proc = subprocess.run(
                    [sys.executable, str(Path(__file__).resolve()), "--pip-shim", *args],
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    errors="replace",
                    env=env,
                    timeout=self.timeout,
                    cwd=str(self.work_dir),
                )
        except subprocess.TimeoutExpired:
            return RunResult(kind, lines, pre, -1, [], None, f"checker timeout after {self.timeout} s (a cold or slow index may need a larger --timeout)", time.time() - started)
        except OSError as exc:
            return RunResult(kind, lines, pre, -1, [], None, f"could not start pip: {exc.__class__.__name__}", time.time() - started)
        finally:
            try:
                req_file.unlink()
            except OSError:
                pass
        seconds = time.time() - started
        stderr = self._scrub(proc.stderr, req_file)
        if proc.returncode != 0:
            detail = conflict_lines(self._scrub(proc.stdout, req_file))
            if detail:
                stderr = stderr + [""] + detail
            return RunResult(kind, lines, pre, proc.returncode, stderr, None, "", seconds)
        raw = None
        start = _REPORT_START.search(proc.stdout)
        if start is not None:
            try:
                raw, _ = json.JSONDecoder().raw_decode(proc.stdout[start.start() :])
            except ValueError:
                raw = None
        if not isinstance(raw, dict):
            return RunResult(kind, lines, pre, proc.returncode, stderr, None, "pip did not print a JSON report", seconds)
        report = slim_report(raw)
        mismatch = check_environment(report, self.markers)
        if mismatch:
            return RunResult(kind, lines, pre, proc.returncode, stderr, None, "marker shim mismatch: " + "; ".join(mismatch), seconds)
        return RunResult(kind, lines, pre, proc.returncode, stderr, report, "", seconds)


class ProbeCache:
    """Thread-safe memo so that two cells needing the same pip run share one run."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._values: Dict[Tuple, Any] = {}
        self._events: Dict[Tuple, threading.Event] = {}

    def get_or_run(self, key: Tuple, fn: Callable[[], Any]) -> Any:
        with self._lock:
            value = self._values.get(key)
            owner = False
            if value is None:
                event = self._events.get(key)
                owner = event is None
                if owner:
                    event = self._events[key] = threading.Event()
        if value is None:
            if owner:
                try:
                    value = ("ok", fn())
                except BaseException as exc:  # handed to the waiting threads too
                    value = ("raise", exc)
                with self._lock:
                    self._values[key] = value
                event.set()
            else:
                event.wait()
                value = self._values[key]
        if value[0] == "raise":
            raise value[1]
        return value[1]


class CachedProvider:
    """Gives one cell its own record of runs, while sharing finished runs between cells."""

    def __init__(self, inner: Any, cache: Optional[ProbeCache] = None, scope: Tuple = ()) -> None:
        self.inner = inner
        self.cache = cache
        self.scope = scope
        self.runs: Dict[Tuple, RunResult] = {}
        self._lock = threading.Lock()

    def run(self, kind: str, lines: Sequence[str], pre: bool) -> RunResult:
        key = (kind, tuple(lines), bool(pre))
        with self._lock:
            if key in self.runs:
                return self.runs[key]
        if self.cache is not None:
            result = self.cache.get_or_run(self.scope + key, lambda: self.inner.run(kind, lines, pre))
        else:
            result = self.inner.run(kind, lines, pre)
        with self._lock:
            self.runs[key] = result
        return result


class ReplayProvider:
    """Serves recorded runs; asking for a run that was not recorded is a ReplayMiss."""

    def __init__(self, runs: Iterable[RunResult], label: str) -> None:
        self.runs = {run.key: run for run in runs}
        self.label = label

    def run(self, kind: str, lines: Sequence[str], pre: bool) -> RunResult:
        key = (kind, tuple(lines), bool(pre))
        if key not in self.runs:
            raise ReplayMiss(f"{self.label} has no recorded {kind} run for: {' | '.join(lines)[:90]}")
        return self.runs[key]


def fixture_name(set_name: str, python: str, platform: str) -> str:
    return f"{set_name}--py{python}--{platform}.json"


def load_fixture(path: Path, sdef: SetDef, python: str, platform: str, markers: Dict[str, str]) -> List[RunResult]:
    if not path.is_file():
        raise ReplayMiss(f"no recorded runs: {path.name}")
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise ReplayMiss(f"cannot read {path.name}: {exc}") from exc
    stale = []
    if data.get("format") != FIXTURE_FORMAT:
        stale.append("format")
    if data.get("lines_digest") != sdef.digest:
        stale.append("requirement lines changed")
    if data.get("python") != python or data.get("platform") != platform:
        stale.append("target changed")
    if data.get("markers") != markers:
        stale.append("marker overrides changed")
    if stale:
        raise ReplayMiss(f"{path.name} is stale ({', '.join(stale)}); record it again")
    return [RunResult.from_json(item) for item in data.get("runs", [])]


def write_fixture(directory: Path, sdef: SetDef, python: str, platform: str, markers: Dict[str, str], runs: Sequence[RunResult], sanitizer: Sanitizer) -> Path:
    pip_version = next((run.report["pip_version"] for run in runs if run.report), "")
    header = {
        "format": FIXTURE_FORMAT,
        "set": sdef.name,
        "python": python,
        "platform": platform,
        "pre": sdef.pre,
        "markers": markers,
        "lines": list(sdef.lines),
        "lines_digest": sdef.digest,
        "pip_version": pip_version,
        "recorded": datetime.date.today().isoformat(),
    }
    head = "".join(f" {json.dumps(key)}: {json.dumps(value)},\n" for key, value in header.items())
    ordered = [run for run in runs if run.kind != "probe"] + sorted((run for run in runs if run.kind == "probe"), key=lambda run: run.lines)
    body = ",\n".join("  " + json.dumps(run.to_json(), separators=(",", ":")) for run in ordered)
    text = "{\n" + head + ' "runs": [\n' + body + "\n ]\n}\n"
    path = directory / fixture_name(sdef.name, python, platform)
    sanitizer.assert_clean(text, path.name)
    directory.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    return path


# --------------------------------------------------------------------------
# Judging a requirement set
# --------------------------------------------------------------------------


@dataclasses.dataclass
class LineInfo:
    line: str
    package: str
    state: str  # ok | no-wheel | requires-python | pre-release-only | dependency | skipped | error
    version: str = ""
    tag: str = ""
    detail: str = ""
    newest_usable: str = ""


@dataclasses.dataclass
class Blocker:
    package: str
    kind: str  # no-wheel | requires-python | pre-release-only | conflict
    requirement: str = ""
    detail: str = ""
    newest_usable: str = ""
    via: str = ""
    members: List[str] = dataclasses.field(default_factory=list)


@dataclasses.dataclass
class CellResult:
    set_name: str
    python: str
    platform: str
    lane: str = ""
    status: str = ERROR
    final: str = ""
    reason: str = ""
    message: str = ""
    rows: List[Row] = dataclasses.field(default_factory=list)
    lines: List[LineInfo] = dataclasses.field(default_factory=list)
    blockers: List[Blocker] = dataclasses.field(default_factory=list)
    notes: List[str] = dataclasses.field(default_factory=list)
    aliases: List[str] = dataclasses.field(default_factory=list)
    alias_of: str = ""
    seconds: float = 0.0
    source: str = "live"
    pip_version: str = ""


def status_text(status: str, platform: str) -> str:
    return f"NO WHEEL FOR {platform}" if status == NO_WHEEL else status


def explicit_prerelease(spec: str) -> bool:
    """True when the specifier itself names a pre-release, so pip choosing one is intended."""
    for clause in spec.split(","):
        match = _CLAUSE_RE.match(clause.strip())
        if match and not match.group(2).endswith(".*"):
            try:
                if is_prerelease(match.group(2)):
                    return True
            except ValueError:
                continue
    return False


def newest_version(versions: Iterable[str]) -> str:
    parsed = []
    for version in versions:
        try:
            parsed.append((version_key(version), version))
        except ValueError:
            continue
    if not parsed:
        return ""
    stable = [item for item in parsed if not is_prerelease(item[1])]
    return max(stable or parsed, key=lambda item: item[0])[1]


def classify_missing(requirement: str, failure: Failure, shared_log: bool = False) -> Tuple[str, str, str]:
    """Explain a 'no matching distribution' failure: (kind, detail, newest usable version).

    pip's "Ignored the following versions that require a different python version" line does
    not say which project each version belongs to. It is about this requirement only when pip
    was asked for this one requirement (a probe). A run of a whole set (shared_log=True), or a
    dependency that pip met through another package, can list versions of other projects.
    """
    try:
        spec = split_requirement(requirement)[1]
    except ConfigError:
        spec = ""
    newest = newest_version(failure.versions)
    ignored = [] if shared_log or failure.parent else failure.ignored_python
    blocked = []
    for version, python_spec in ignored:
        try:
            if version and version_matches(version, spec):
                blocked.append((version, python_spec))
        except ValueError:
            continue
    if blocked:
        version, python_spec = max(blocked, key=lambda item: version_key(item[0]))
        if not newest:
            return "requires-python", f"no release usable on this Python has a wheel; {version} also requires Python {python_spec}", newest
        return "requires-python", f"{version} requires Python {python_spec}", newest
    wanted = spec or "any version"
    if newest:
        return "no-wheel", f"no wheel matches {wanted}; newest usable version is {newest}", newest
    return "no-wheel", f"no wheel matches {wanted}; no version has a wheel for this target", ""


def classify_probe(line: str, pre: bool, probe: RunResult) -> LineInfo:
    name, spec, marker = split_requirement(line)
    if probe.error:
        return LineInfo(line, name, "error", detail=probe.error)
    if probe.returncode == 0 and probe.report is not None:
        rows = [row for row in rows_from_report(probe.report) if canonical_name(row.name) == name]
        if not rows:
            return LineInfo(line, name, "skipped", detail=f"marker {marker.strip()} is false for this target" if marker else "pip skipped it")
        row = rows[0]
        if is_prerelease(row.version) and not pre and not explicit_prerelease(spec):
            return LineInfo(line, name, "pre-release-only", row.version, row.tag, f"only the pre-release {row.version} has a wheel", row.version)
        return LineInfo(line, name, "ok", row.version, row.tag)
    failure = parse_failure(probe.stderr)
    if failure.kind == "no-wheel":
        kind, detail, newest = classify_missing(line, failure)
        return LineInfo(line, name, kind, detail=detail, newest_usable=newest)
    return LineInfo(line, name, "error", detail=failure.message)


def _blocker_from_info(info: LineInfo) -> Blocker:
    return Blocker(info.package, info.state, info.line, info.detail, info.newest_usable)


def _finish_success(cell: CellResult, sdef: SetDef, report: Dict[str, Any]) -> None:
    cell.rows = rows_from_report(report)
    by_name = {canonical_name(row.name): row for row in cell.rows}
    top_names = set()
    for line in sdef.lines:
        name, spec, marker = split_requirement(line)
        top_names.add(name)
        row = by_name.get(name)
        if row is None:
            detail = f"marker {marker.strip()} is false for this target" if marker else "pip skipped it"
            cell.lines.append(LineInfo(line, name, "skipped", detail=detail))
            cell.notes.append(f"{line} was skipped by pip: {detail}")
            continue
        if is_prerelease(row.version) and not sdef.pre and not explicit_prerelease(spec):
            detail = f"only the pre-release {row.version} has a wheel"
            cell.lines.append(LineInfo(line, name, "pre-release-only", row.version, row.tag, detail, row.version))
            cell.blockers.append(Blocker(name, "pre-release-only", line, detail, row.version))
        else:
            cell.lines.append(LineInfo(line, name, "ok", row.version, row.tag))
    for row in cell.rows:
        key = canonical_name(row.name)
        if key not in top_names and not sdef.pre and is_prerelease(row.version):
            detail = f"pip chose the pre-release {row.version} because no stable release has a usable wheel"
            cell.blockers.append(Blocker(key, "pre-release-only", "", detail, row.version, via="a dependency"))
    cell.status = NO_WHEEL if cell.blockers else RESOLVES


def _run_probes(provider: Any, lines: Sequence[str], pre: bool, workers: int) -> List[RunResult]:
    """One probe per requirement line, several at a time (the order of the lines is kept).

    When one probe loses the connection to the index, the later probes are not started:
    the cell is going to be an ERROR anyway, and waiting for each one wastes minutes.
    """
    lost = threading.Event()

    def probe(line: str) -> RunResult:
        if lost.is_set():
            return RunResult("probe", (line,), pre, -1, [], None, NOT_PROBED, 0.0)
        result = provider.run("probe", (line,), pre)
        if result.error or (result.returncode != 0 and is_transient(result.stderr)):
            lost.set()
        return result

    if workers <= 1 or len(lines) <= 1:
        return [probe(line) for line in lines]
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(workers, len(lines))) as pool:
        return list(pool.map(probe, lines))


def _evaluate(cell: CellResult, sdef: SetDef, provider: Any, diagnose: bool, residual: bool, probe_workers: int = 1) -> None:
    def note(result: RunResult) -> RunResult:
        cell.seconds += result.seconds
        if result.report and not cell.pip_version:
            cell.pip_version = str(result.report.get("pip_version", ""))
        return result

    def run(kind: str, lines: Sequence[str]) -> RunResult:
        return note(provider.run(kind, tuple(lines), sdef.pre))

    full = run("full", sdef.lines)
    if full.error:
        cell.status, cell.message = ERROR, full.error
        return
    if full.returncode == 0 and full.report is not None:
        _finish_success(cell, sdef, full.report)
        return
    failure = parse_failure(full.stderr)
    if failure.kind == "error":
        cell.status, cell.message = ERROR, failure.message
        return
    cell.message = failure.message

    infos: List[LineInfo] = []
    if diagnose:
        for line, probe in zip(sdef.lines, _run_probes(provider, sdef.lines, sdef.pre, probe_workers)):
            infos.append(classify_probe(line, sdef.pre, note(probe)))
        broken = next((info for info in infos if info.state == "error" and info.detail != NOT_PROBED), None)
        if broken is not None:
            cell.status, cell.message = ERROR, f"probe for {broken.package} failed: {broken.detail}"
            return
    cell.lines = infos
    by_line = {info.line: info for info in infos}
    cell.blockers = [_blocker_from_info(info) for info in infos if info.state in WHEEL_BLOCKER_KINDS]
    remaining = [line for line in sdef.lines if not (line in by_line and by_line[line].state in WHEEL_BLOCKER_KINDS)]
    seen = {(blocker.package, blocker.via) for blocker in cell.blockers}

    rounds = 0
    while remaining and rounds < MAX_PEEL_ROUNDS and (cell.blockers or rounds == 0):
        if cell.blockers and not residual:
            break
        rounds += 1
        attempt = run("full", remaining)
        if attempt.error:
            cell.notes.append(f"residual resolve could not finish: {attempt.error}")
            break
        if attempt.returncode == 0 and attempt.report is not None:
            cell.rows = rows_from_report(attempt.report)
            if cell.blockers:
                names = ", ".join(sorted({b.package for b in cell.blockers}))
                cell.notes.append(f"package table lists what resolves without: {names}")
            break
        more = parse_failure(attempt.stderr)
        if more.kind == "error":
            cell.notes.append(f"residual resolve could not finish: {more.message}")
            break
        if more.kind == "conflict":
            cell.blockers.append(
                Blocker(" + ".join(more.conflict_packages) or "unknown", "conflict", "", "; ".join(more.conflict)[:600] or more.message, members=more.conflict_packages)
            )
            break
        if more.kind == "requires-python":
            cell.blockers.append(Blocker(more.package, "requires-python", more.requirement, more.message))
            break
        kind, detail, newest = classify_missing(more.requirement, more, shared_log=True)
        marker = (more.package, more.parent)
        if marker in seen:
            break
        seen.add(marker)
        cell.blockers.append(Blocker(more.package, kind, more.requirement, detail, newest, via=more.parent))
        victim = more.parent or more.package
        victim_line = next((line for line in remaining if split_requirement(line)[0] == victim), None)
        if victim_line is None:
            cell.notes.append(f"{more.package} is needed by {victim}, which is itself a dependency; later blockers may be hidden")
            break
        remaining.remove(victim_line)
        if more.parent:
            for info in infos:
                if info.line == victim_line:
                    info.state, info.detail = "dependency", f"needs {more.package}: {detail}"

    conflicts = [blocker for blocker in cell.blockers if blocker.kind == "conflict"]
    members = {canonical_name(name) for blocker in conflicts for name in blocker.members}
    for info in cell.lines:
        if info.package in members and info.state == "ok":
            info.detail = "conflict"
    if any(blocker.kind in WHEEL_BLOCKER_KINDS for blocker in cell.blockers):
        cell.status = NO_WHEEL
    elif conflicts:
        cell.status = CONFLICT
    else:
        cell.status = ERROR
        cell.message = cell.message or "pip failed but the failure could not be classified"


def evaluate_cell(
    sdef: SetDef, python: str, platform: str, provider: Any, diagnose: bool = True, residual: bool = True, probe_workers: int = 1
) -> CellResult:
    cell = CellResult(sdef.name, python, platform)
    _evaluate(cell, sdef, provider, diagnose, residual, probe_workers)
    cell.final = cell.status
    return cell


def apply_expectations(cell: CellResult, lane: Optional[Dict[str, Any]]) -> None:
    """Compare a cell with the lane's expected_fail list in lanes.json."""
    cell.final = cell.status
    if lane is None:
        return
    entries = [
        entry
        for entry in lane.get("expected_fail", [])
        if entry["set"] == cell.set_name and (not entry.get("platforms") or cell.platform in entry["platforms"])
    ]
    if not entries:
        return
    expected = {canonical_name(name) for entry in entries for name in entry["packages"]}
    cell.reason = " ".join(dict.fromkeys(entry["reason"].strip() for entry in entries))
    if cell.status == RESOLVES:
        cell.final = UNEXPECTED_PASS
        cell.message = f"lanes.json expects {', '.join(sorted(expected))} to block this set, but it resolves; remove the expectation"
        return
    if cell.status not in (NO_WHEEL, CONFLICT):
        return
    covered: set = set()
    stray: List[str] = []
    for blocker in cell.blockers:
        names = {canonical_name(name) for name in (blocker.members or [blocker.package])}
        if blocker.kind == "conflict":
            hit = names & expected
            if hit:
                covered |= hit
            else:
                stray.extend(sorted(names))
        elif names <= expected:
            covered |= names
        else:
            stray.extend(sorted(names - expected))
    cleared = sorted(expected - covered)
    if stray:
        cell.message = f"blockers not listed in lanes.json: {', '.join(sorted(set(stray)))}"
    elif cleared:
        cell.final = UNEXPECTED_PASS
        cell.message = f"no longer blocking: {', '.join(cleared)}; remove them from the expected_fail list"
    else:
        cell.final = EXPECTED_FAIL


# --------------------------------------------------------------------------
# Output
# --------------------------------------------------------------------------

SANITIZER = Sanitizer()


def emit(text: str = "", stream: Any = None) -> None:
    cleaned = SANITIZER.clean(text)
    SANITIZER.assert_clean(cleaned, "console output")
    print(cleaned, file=stream if stream is not None else sys.stdout, flush=True)


def write_output(path: Path, text: str) -> None:
    cleaned = SANITIZER.clean(text)
    SANITIZER.assert_clean(cleaned, Path(path).name)
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(cleaned, encoding="utf-8", newline="\n")


def render_table(headers: Sequence[str], rows: Sequence[Sequence[str]]) -> List[str]:
    widths = [len(header) for header in headers]
    for row in rows:
        for index, value in enumerate(row):
            widths[index] = max(widths[index], len(str(value)))

    def fmt(values: Sequence[str]) -> str:
        return "  ".join(str(value).ljust(widths[index]) for index, value in enumerate(values)).rstrip()

    return [fmt(headers), fmt(["-" * width for width in widths])] + [fmt(row) for row in rows]


def python_sort_key(text: str) -> Tuple[int, int, int]:
    major, minor, patch = parse_python(text)
    return (major, minor, patch or 0)


def blocker_text(blocker: Blocker) -> str:
    who = blocker.requirement or blocker.package
    via = f" (needed by {blocker.via})" if blocker.via else ""
    return f"{who}  [{blocker.kind}]  {blocker.detail}{via}"


def summary_detail(cell: CellResult) -> str:
    if cell.final == RESOLVES:
        return f"{len(cell.rows)} packages"
    if cell.final in (NO_WHEEL, CONFLICT, EXPECTED_FAIL):
        names = []
        for blocker in cell.blockers:
            names.append(blocker.package + (" (conflict)" if blocker.kind == "conflict" else ""))
        return "blockers: " + ", ".join(dict.fromkeys(names))
    return cell.message[:110]


def format_cell(cell: CellResult, table_mode: str) -> str:
    where = f"lane {cell.lane} | " if cell.lane else ""
    out = [f"== {where}Python {cell.python} | {cell.platform} | {cell.set_name} =="]
    if cell.alias_of:
        out.append(f"   identical requirements to {cell.alias_of}")
    if table_mode != "none" and cell.rows:
        shown = [row for row in cell.rows if row.requested or table_mode == "all"]
        body = [[row.name + (" *" if row.requested else ""), row.version, short_tag(row.tag)] for row in shown]
        out += ["   " + line for line in render_table(["package", "version", "wheel tag"], body)]
        out.append("   (* = listed in the requirement set)")
    if cell.blockers:
        out.append("   blockers:")
        out += ["     " + blocker_text(blocker) for blocker in cell.blockers]
    out += ["   note: " + note for note in cell.notes]
    label = status_text(cell.final, cell.platform)
    if cell.final == RESOLVES:
        out.append(f"   {label} ({len(cell.rows)} packages, pip time {cell.seconds:.0f} s, {cell.source})")
    elif cell.final == EXPECTED_FAIL:
        out.append(f"   {label}: {cell.reason}")
    elif cell.final in (UNEXPECTED_PASS, ERROR):
        out.append(f"   {label}: {cell.message}")
    else:
        extra = f" -- {cell.message}" if cell.message and cell.final == CONFLICT else ""
        out.append(f"   {label}{extra}")
    return "\n".join(out)


def format_summary(cells: Sequence[CellResult]) -> str:
    rows = [
        [cell.lane or "-", cell.python, cell.platform, cell.set_name, status_text(cell.final, cell.platform), summary_detail(cell)]
        for cell in cells
    ]
    return "\n".join(render_table(["lane", "python", "platform", "requirement set", "status", "detail"], rows))


def cell_to_json(cell: CellResult) -> Dict[str, Any]:
    return {
        "lane": cell.lane,
        "set": cell.set_name,
        "alias_of": cell.alias_of,
        "aliases": cell.aliases,
        "python": cell.python,
        "platform": cell.platform,
        "status": status_text(cell.final, cell.platform),
        "pip_status": status_text(cell.status, cell.platform),
        "reason": cell.reason,
        "message": cell.message,
        "seconds": round(cell.seconds, 1),
        "source": cell.source,
        "pip_version": cell.pip_version,
        "packages": [row.to_json() for row in cell.rows],
        "lines": [dataclasses.asdict(info) for info in cell.lines],
        "blockers": [dataclasses.asdict(blocker) for blocker in cell.blockers],
        "notes": cell.notes,
    }


def line_text(info: Optional[LineInfo]) -> str:
    if info is None:
        return "-"
    if info.state == "ok":
        return info.version + (" (conflict)" if info.detail == "conflict" else "")
    newest = f" (newest {info.newest_usable})" if info.newest_usable else ""
    return {
        "no-wheel": "no wheel" + newest,
        "requires-python": "Requires-Python" + newest,
        "pre-release-only": f"pre-release only: {info.version}",
        "dependency": "dependency has no wheel",
        "skipped": "skipped (marker)",
    }.get(info.state, "error")


def _md(text: str) -> str:
    return str(text).replace("|", "\\|")


def cells_to_markdown(cells: Sequence[CellResult], title: str = "Python compatibility matrix", pip_version: str = "") -> str:
    pythons = sorted({cell.python for cell in cells}, key=python_sort_key, reverse=True)
    platforms = list(dict.fromkeys(cell.platform for cell in cells))
    names = list(dict.fromkeys(cell.set_name for cell in cells))
    index = {(cell.set_name, cell.python, cell.platform): cell for cell in cells}
    stamp = datetime.date.today().isoformat()
    out = [
        f"# {title}",
        "",
        f"Generated {stamp}" + (f" with pip {pip_version}" if pip_version else "") + ". Statuses and versions only; the package index is never recorded.",
        "",
        "## Status by requirement set",
        "",
    ]
    head = "| Requirement set | " + " | ".join(pythons) + " |"
    rule = "|---|" + "---|" * len(pythons)
    for platform in platforms:
        out += [f"### {platform}", "", head, rule]
        for name in names:
            found = [index.get((name, python, platform)) for python in pythons]
            if not any(found):
                continue
            out.append(f"| {name} | " + " | ".join(status_text(c.final, platform) if c else "-" for c in found) + " |")
        out.append("")
    out += ["## Wheel availability per requirement", ""]
    for platform in platforms:
        for name in names:
            found = [index.get((name, python, platform)) for python in pythons]
            if not any(c and not c.alias_of for c in found):
                continue
            requirements: List[str] = []
            for cell in found:
                for info in (cell.lines if cell else []):
                    if info.line not in requirements:
                        requirements.append(info.line)
            out += [f"### {name} on {platform}", "", head.replace("Requirement set", "Requirement"), rule]
            for line in requirements:
                texts = []
                for cell in found:
                    info = next((i for i in cell.lines if i.line == line), None) if cell else None
                    texts.append(line_text(info) if cell and cell.lines else ("?" if cell else "-"))
                    if cell and cell.lines is not None and info is not None:
                        texts[-1] = line_text(info)
                out.append(f"| `{_md(line)}` | " + " | ".join(_md(t) for t in texts) + " |")
            out.append("")
    out += ["## Blockers", "", "| Requirement set | Python | Platform | Package | Kind | Detail |", "|---|---|---|---|---|---|"]
    for cell in cells:
        if cell.alias_of:
            continue
        for blocker in cell.blockers:
            detail = blocker.detail + (f" (needed by {blocker.via})" if blocker.via else "")
            out.append(f"| {cell.set_name} | {cell.python} | {cell.platform} | {_md(blocker.requirement or blocker.package)} | {blocker.kind} | {_md(detail)} |")
    out.append("")
    return "\n".join(out)


# --------------------------------------------------------------------------
# Running a plan of cells
# --------------------------------------------------------------------------


@dataclasses.dataclass(frozen=True)
class CellSpec:
    lane: str
    set_name: str
    python: str
    platform: str
    lane_overrides: Tuple[Tuple[str, str], ...] = ()


@dataclasses.dataclass
class RunOptions:
    sanitizer: Sanitizer
    jobs: int = 2
    diagnose: bool = True
    residual: bool = True
    timeout: int = 900
    retries: int = 1
    work_dir: Path = Path(".compat-check-work")
    record: Optional[Path] = None
    reuse: bool = False
    from_fixtures: Optional[Path] = None
    probe_workers: int = 1
    verbose: bool = False


def lane_specs(cfg: Dict[str, Any], lane_ids: Sequence[str], platforms: Sequence[str] = ()) -> List[CellSpec]:
    specs: List[CellSpec] = []
    for lane_id in lane_ids:
        lane = cfg["lanes"][lane_id]
        names = list(lane.get("sets", []))
        for entry in lane.get("expected_fail", []):
            if entry["set"] not in names:
                names.append(entry["set"])
        overrides = tuple(sorted(lane.get("marker_overrides", {}).items()))
        for platform in lane["platforms"]:
            if platforms and platform not in platforms:
                continue
            specs += [CellSpec(lane_id, name, lane["python"], platform, overrides) for name in names]
    return specs


def matrix_specs(pythons: Sequence[str], platforms: Sequence[str], set_names: Sequence[str]) -> List[CellSpec]:
    ordered = sorted(pythons, key=python_sort_key, reverse=True)
    return [CellSpec("", name, python, platform) for python in ordered for platform in platforms for name in set_names]


def evaluate_spec(spec: CellSpec, sdef: SetDef, cfg: Dict[str, Any], opts: RunOptions, cache: ProbeCache) -> CellResult:
    markers = marker_overrides(cfg, spec.platform, spec.python, dict(spec.lane_overrides))
    directory = opts.from_fixtures or (opts.record if opts.reuse else None)
    cell: Optional[CellResult] = None
    source = "live"
    if directory is not None:
        path = Path(directory) / fixture_name(sdef.name, spec.python, spec.platform)
        try:
            replay = ReplayProvider(load_fixture(path, sdef, spec.python, spec.platform, markers), path.name)
            cell = evaluate_cell(sdef, spec.python, spec.platform, replay, opts.diagnose, opts.residual)
            source = "fixture"
        except ReplayMiss:
            if opts.from_fixtures is not None:
                raise
            cell = None
    if cell is None:
        opts.work_dir.mkdir(parents=True, exist_ok=True)
        live = LivePip(
            cfg,
            spec.python,
            spec.platform,
            dict(spec.lane_overrides),
            opts.work_dir,
            opts.sanitizer,
            opts.timeout,
            opts.retries,
            opts.work_dir / "pip-cache",
            opts.verbose,
        )
        provider = CachedProvider(live, cache, (spec.python, spec.platform, json.dumps(markers, sort_keys=True)))
        cell = evaluate_cell(sdef, spec.python, spec.platform, provider, opts.diagnose, opts.residual, opts.probe_workers)
        if opts.record is not None and cell.status != ERROR and not any(run.error for run in provider.runs.values()):
            write_fixture(Path(opts.record), sdef, spec.python, spec.platform, markers, list(provider.runs.values()), opts.sanitizer)
    cell.lane = spec.lane
    cell.source = source
    return cell


def run_cells(cfg: Dict[str, Any], sets: Dict[str, SetDef], specs: Sequence[CellSpec], opts: RunOptions) -> List[CellResult]:
    """Evaluate each distinct (target, requirement lines) once; sets with equal lines share the result."""
    owner: Dict[CellSpec, CellSpec] = {}
    first: Dict[Tuple, CellSpec] = {}
    for spec in specs:
        key = (spec.lane, spec.python, spec.platform, spec.lane_overrides, sets[spec.set_name].key)
        owner[spec] = first.setdefault(key, spec)
    work = [spec for spec in specs if owner[spec] == spec]
    cache = ProbeCache()
    results: Dict[CellSpec, CellResult] = {}
    state = {"done": 0}
    lock = threading.Lock()

    def one(spec: CellSpec) -> CellResult:
        cell = evaluate_spec(spec, sets[spec.set_name], cfg, opts, cache)
        with lock:
            state["done"] += 1
            label = f"{spec.lane + ' ' if spec.lane else ''}{spec.set_name} py{spec.python} {spec.platform}"
            emit(f"[{state['done']}/{len(work)}] {label}: {status_text(cell.status, spec.platform)} ({cell.seconds:.0f} s, {cell.source})", sys.stderr)
        return cell

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, opts.jobs)) as pool:
        futures = {pool.submit(one, spec): spec for spec in work}
        for future in concurrent.futures.as_completed(futures):
            results[futures[future]] = future.result()

    cells: List[CellResult] = []
    for spec in specs:
        base = results[owner[spec]]
        if owner[spec] == spec:
            cell = dataclasses.replace(base, aliases=[s.set_name for s in specs if owner[s] == spec and s != spec])
        else:
            cell = dataclasses.replace(base, set_name=spec.set_name, alias_of=base.set_name, aliases=[])
        apply_expectations(cell, cfg["lanes"].get(spec.lane) if spec.lane else None)
        cells.append(cell)
    return cells


def exit_code(cells: Sequence[CellResult], strict: bool) -> int:
    if any(cell.final == ERROR for cell in cells):
        return 2
    if strict and any(cell.final not in PASSING for cell in cells):
        return 1
    return 0


# --------------------------------------------------------------------------
# Command line
# --------------------------------------------------------------------------


def print_listing(cfg: Dict[str, Any]) -> None:
    emit("Requirement sets:")
    for name, entry in cfg["requirement_sets"].items():
        emit(f"  {name:36} {entry.get('file', 'inline')}")
    emit("")
    emit("Platforms: " + ", ".join(cfg["platforms"]))
    matrix = cfg.get("matrix", {})
    emit("Matrix: Python " + ", ".join(matrix.get("pythons", [])) + " on " + ", ".join(matrix.get("platforms", [])))
    emit("")
    for lane_id, lane in cfg["lanes"].items():
        emit(f"Lane {lane_id}: Python {lane['python']} on {', '.join(lane['platforms'])} - {lane.get('title', '')}")
        emit(f"  must resolve: {', '.join(lane.get('sets', [])) or '-'}")
        for entry in lane.get("expected_fail", []):
            emit(f"  expected to fail: {entry['set']} ({', '.join(entry['packages'])})")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="check_lane.py",
        description="Check which requirement sets resolve to wheels on each Python lane, without installing anything.",
        epilog="Exit codes: 0 pass, 1 a lane check failed, 2 configuration, tool or index error.",
    )
    what = parser.add_argument_group("what to check (choose one)")
    what.add_argument("--lane", metavar="ID", help="lane id from lanes.json (A, B, C) or 'all'; fails on NO WHEEL, CONFLICT or UNEXPECTED-PASS")
    what.add_argument("--matrix", action="store_true", help="every set in the matrix section on every Python and platform (informational)")
    what.add_argument("--set", action="append", dest="sets", metavar="NAME", help="requirement set name (repeatable); alone it needs --python, with --matrix it filters")
    what.add_argument("--list", action="store_true", help="list requirement sets, platforms and lanes, then exit")
    target = parser.add_argument_group("target (matrix and --set only; a lane fixes its own Python)")
    target.add_argument("--python", action="append", metavar="X.Y[.Z]", help="Python version, for example 3.14 or 3.15.3 (repeatable)")
    target.add_argument("--platform", action="append", metavar="NAME", help="platform name from lanes.json (repeatable); also filters a lane")
    tune = parser.add_argument_group("behaviour")
    tune.add_argument("--jobs", type=int, default=2, help="cells to resolve in parallel (default 2)")
    tune.add_argument("--max-pip", type=int, default=4, help="most pip runs at the same time across all cells (default 4)")
    tune.add_argument("--no-diagnose", action="store_true", help="skip the per-requirement probes; blockers are peeled one resolve at a time")
    tune.add_argument("--no-residual", action="store_true", help="do not resolve the remaining requirements after a failure")
    tune.add_argument("--timeout", type=int, default=900, help="seconds allowed for one pip run (default 900)")
    tune.add_argument("--retries", type=int, default=1, help="retries after a network error (default 1)")
    tune.add_argument("--work-dir", default=".compat-check-work", help="scratch folder for pip (removed afterwards)")
    tune.add_argument("--keep-work", action="store_true", help="keep the scratch folder")
    tune.add_argument("--verbose", action="store_true", help="log every pip run to stderr")
    out = parser.add_argument_group("output and recorded runs")
    out.add_argument("--table", choices=["all", "requested", "none"], help="package table per cell (default requested; none for --matrix)")
    out.add_argument("--json", metavar="FILE", help="write the results as JSON")
    out.add_argument("--markdown", metavar="FILE", help="write the results as Markdown tables")
    out.add_argument("--record", metavar="DIR", help="save each live cell as a fixture file in DIR")
    out.add_argument("--reuse", action="store_true", help="with --record: replay a complete, current fixture instead of running pip")
    out.add_argument("--from-fixtures", metavar="DIR", help="replay recorded runs only; never starts pip, works offline")
    parser.add_argument("--config", default=str(DEFAULT_CONFIG), help="path to lanes.json")
    parser.add_argument("--repo-root", help="repository root that the requirement files are relative to")
    return parser


def run(args: argparse.Namespace, parser: argparse.ArgumentParser) -> int:
    global SANITIZER, PIP_SLOTS
    cfg = load_config(Path(args.config))
    repo_root = Path(args.repo_root).resolve() if args.repo_root else REPO_ROOT
    problems = validate_config(cfg, repo_root)
    if problems:
        raise ConfigError("lanes.json is not valid: " + "; ".join(problems))
    if args.list:
        print_listing(cfg)
        return 0

    modes = [bool(args.lane), bool(args.matrix), bool(args.sets) and not args.matrix]
    if sum(modes) != 1:
        parser.error("choose exactly one of --lane, --matrix, or --set (with --python)")
    if args.reuse and not args.record:
        parser.error("--reuse needs --record DIR")
    platforms = args.platform or []
    for name in platforms:
        if name not in cfg["platforms"]:
            parser.error(f"unknown platform {name}; choose from {', '.join(cfg['platforms'])}")
    strict = False
    if args.lane:
        if args.python:
            parser.error("--python cannot be used with --lane; the lane fixes its Python version")
        lane_ids = sorted(cfg["lanes"]) if args.lane.lower() == "all" else [args.lane.upper()]
        for lane_id in lane_ids:
            if lane_id not in cfg["lanes"]:
                parser.error(f"unknown lane {args.lane}; choose from {', '.join(sorted(cfg['lanes']))} or all")
        specs = lane_specs(cfg, lane_ids, platforms)
        strict = True
    else:
        for name in args.sets or []:
            if name not in cfg["requirement_sets"]:
                parser.error(f"unknown requirement set {name}; use --list")
        if args.matrix:
            matrix = cfg.get("matrix", {})
            pythons = args.python or matrix.get("pythons", [])
            specs = matrix_specs(pythons, platforms or matrix.get("platforms", []), args.sets or matrix.get("sets", []))
        else:
            if not args.python:
                parser.error("--set needs --python")
            specs = matrix_specs(args.python, platforms or ["win_amd64"], args.sets)
    for python in {spec.python for spec in specs}:
        parse_python(python)
    if not specs:
        raise ConfigError("nothing to check")

    if args.jobs < 1 or args.max_pip < 1:
        parser.error("--jobs and --max-pip must be at least 1")
    SANITIZER = Sanitizer() if args.from_fixtures else Sanitizer.from_environment()
    PIP_SLOTS = threading.BoundedSemaphore(args.max_pip)
    sets = load_sets(cfg, repo_root, sorted({spec.set_name for spec in specs}))
    work_dir = Path(args.work_dir).resolve()
    existed = work_dir.exists()
    opts = RunOptions(
        sanitizer=SANITIZER,
        jobs=args.jobs,
        diagnose=not args.no_diagnose,
        residual=not args.no_residual,
        timeout=args.timeout,
        retries=args.retries,
        work_dir=work_dir,
        record=Path(args.record) if args.record else None,
        reuse=args.reuse,
        from_fixtures=Path(args.from_fixtures) if args.from_fixtures else None,
        probe_workers=args.max_pip,
        verbose=args.verbose,
    )
    try:
        cells = run_cells(cfg, sets, specs, opts)
    finally:
        if not args.keep_work:
            shutil.rmtree(work_dir / "pip-cache", ignore_errors=True)
            if not existed:
                shutil.rmtree(work_dir, ignore_errors=True)

    table_mode = args.table or ("none" if args.matrix else "requested")
    for cell in cells:
        emit(format_cell(cell, table_mode))
        emit()
    emit(format_summary(cells))
    pip_version = next((cell.pip_version for cell in cells if cell.pip_version), "")
    if args.json:
        write_output(Path(args.json), json.dumps([cell_to_json(cell) for cell in cells], indent=1) + "\n")
    if args.markdown:
        write_output(Path(args.markdown), cells_to_markdown(cells, pip_version=pip_version))
    return exit_code(cells, strict)


def main(argv: Optional[Sequence[str]] = None) -> int:
    args_list = list(sys.argv[1:] if argv is None else argv)
    if args_list and args_list[0] == "--pip-shim":
        return run_pip_shim(args_list[1:])
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass
    parser = build_parser()
    args = parser.parse_args(args_list)
    try:
        return run(args, parser)
    except CheckerError as exc:
        try:
            emit(f"error: {exc}", sys.stderr)
        except CheckerError:
            print("error: details withheld because they could contain the package index", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
