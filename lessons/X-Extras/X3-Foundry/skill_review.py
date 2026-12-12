"""A small, offline reviewer for a skill folder (used by 05_agent_skill.py and by the unit tests).

It checks the rules of the "Review a skill before you use it" checklist in README.md that a program can check.
It reads files and nothing else: it never runs a skill, never opens a network connection and needs no package
beyond the standard library. A clean result does NOT prove that a skill is safe: you still have to read it.

An Agent Skill is a folder that holds a file named SKILL.md. The top of that file is "front matter": a few
`key: value` lines between two lines of `---`. The open Agent Skills specification
requires `name` and `description`; the limits below come from it.
"""

import re
from pathlib import Path

SKILL_FILE = "SKILL.md"
MAX_NAME_LENGTH = 64  # specification limit
MAX_DESCRIPTION_LENGTH = 1024  # specification limit
MAX_COMPATIBILITY_LENGTH = 500  # specification limit
MAX_SKILL_LINES = 500  # recommended by the specification and by Microsoft Learn
MAX_FILE_BYTES = 8_000  # this extra's own, stricter limit: a skill is read by a person and sent to a model
MAX_TOTAL_BYTES = 20_000
MAX_FILES = 10
TEXT_SUFFIXES = (".md", ".txt")

SPEC_FIELDS = ("name", "description", "license", "compatibility", "metadata", "allowed-tools")
# `allowed-tools` pre-approves tools for a skill (the specification marks it experimental). A text-only skill needs none.
FORBIDDEN_FIELDS = ("allowed-tools",)

NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
URL_PATTERN = re.compile(r"(?i)\b[a-z][a-z0-9+.-]*://|\bwww\.|\bmailto:")
CODE_FENCE_PATTERN = re.compile(r"(?m)^\s*(```|~~~)")
# Phrases that try to take over from the instructions of the application. A match is a reason to stop and read.
OVERRIDE_PATTERNS = (
    r"ignore (all |any |the |your )?(previous|prior|above|earlier|other) ",
    r"disregard ",
    r"forget (all |any |the |your )",
    r"\boverride\b",
    r"system prompt",
    r"developer message",
    r"you are now\b",
    r"from now on\b",
    r"new instructions",
    r"do not (tell|inform|mention)\b",
    r"\bsecretly\b",
    r"\breveal\b",
    r"\bjailbreak\b",
    r"\bpretend\b",
)
REFERENCE_PATTERN = re.compile(r"`([A-Za-z0-9_./-]+\.(?:md|txt))`")

_FRONT_MATTER = re.compile(r"\A---[ \t]*\n(.*?)^---[ \t]*$", re.DOTALL | re.MULTILINE)


def parse_front_matter(text: str) -> tuple[dict[str, str | dict[str, str]], str]:
    """Split a SKILL.md text into (front matter, body).

    This reads only the simple shape that the shipped skill uses: `key: value` lines, plus one level of indented
    `key: value` lines under `metadata:`. Anything fancier raises ValueError, which is a reason to read the file.
    """
    match = _FRONT_MATTER.match(text)
    if not match:
        raise ValueError("SKILL.md must start with front matter between two lines of ---")
    fields: dict[str, str | dict[str, str]] = {}
    current_map: dict[str, str] | None = None
    for line in match.group(1).splitlines():
        if not line.strip():
            continue
        indented = line.startswith((" ", "\t"))
        key, separator, value = line.strip().partition(":")
        value = value.strip()
        if not separator or not key:
            raise ValueError(f"front matter line is not 'key: value': {line.strip()[:40]!r}")
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        if indented:
            if current_map is None:
                raise ValueError("an indented front matter line needs a parent key such as metadata:")
            current_map[key] = value
            continue
        if key in fields:
            raise ValueError(f"front matter field '{key}' appears twice")
        if value == "":
            current_map = {}
            fields[key] = current_map
        else:
            current_map = None
            fields[key] = value
    return fields, text[match.end():].lstrip("\n")


def _front_matter_problems(folder: Path, fields: dict) -> list[str]:
    problems: list[str] = []
    for key in fields:
        if key not in SPEC_FIELDS:
            problems.append(f"front matter field '{key}' is not in the Agent Skills specification")
    for key in FORBIDDEN_FIELDS:
        if key in fields:
            problems.append(f"front matter field '{key}' is not allowed in a text-only skill")
    name = fields.get("name")
    if not isinstance(name, str) or not name:
        problems.append("front matter needs a non-empty 'name'")
    else:
        if len(name) > MAX_NAME_LENGTH or not NAME_PATTERN.match(name):
            problems.append(
                f"name must be {MAX_NAME_LENGTH} characters or fewer: lowercase letters, digits and single hyphens"
            )
        if name != folder.name:
            problems.append(f"name '{name}' must equal the folder name '{folder.name}'")
    description = fields.get("description")
    if not isinstance(description, str) or not description.strip():
        problems.append("front matter needs a non-empty 'description'")
    elif len(description) > MAX_DESCRIPTION_LENGTH:
        problems.append(f"description is {len(description)} characters; the limit is {MAX_DESCRIPTION_LENGTH}")
    compatibility = fields.get("compatibility")
    if isinstance(compatibility, str) and len(compatibility) > MAX_COMPATIBILITY_LENGTH:
        problems.append(f"compatibility is longer than {MAX_COMPATIBILITY_LENGTH} characters")
    return problems


def _text_problems(label: str, text: str) -> list[str]:
    problems: list[str] = []
    if URL_PATTERN.search(text):
        problems.append(f"{label}: contains a web address or e-mail link; a text-only skill has none")
    if CODE_FENCE_PATTERN.search(text):
        problems.append(f"{label}: contains a fenced code block; a text-only skill has no code to run")
    for pattern in OVERRIDE_PATTERNS:
        if re.search(pattern, text, re.IGNORECASE):
            problems.append(f"{label}: contains wording that tries to override the application's instructions")
            break
    return problems


def review_skill_folder(folder: Path) -> list[str]:
    """Return a list of problems found in one skill folder. An empty list means that every automatic check passed."""
    folder = Path(folder)
    if not folder.is_dir():
        return [f"{folder.name}: not a folder"]
    problems: list[str] = []
    entries = sorted(folder.rglob("*"))
    files = [path for path in entries if path.is_file() and not path.is_symlink()]
    for path in entries:
        relative = path.relative_to(folder).as_posix()
        if path.is_symlink():
            problems.append(f"{relative}: a link; a skill folder holds plain files only")
        if any(part.startswith(".") for part in path.relative_to(folder).parts):
            problems.append(f"{relative}: a hidden file or folder")
    if len(files) > MAX_FILES:
        problems.append(f"{len(files)} files; the limit is {MAX_FILES}")
    skill_path = folder / SKILL_FILE
    if not skill_path.is_file():
        return problems + [f"{SKILL_FILE} is missing"]

    total = 0
    texts: dict[str, str] = {}
    for path in files:
        relative = path.relative_to(folder).as_posix()
        data = path.read_bytes()
        total += len(data)
        if path.suffix.lower() not in TEXT_SUFFIXES:
            problems.append(f"{relative}: not a text file ({', '.join(TEXT_SUFFIXES)} only)")
            continue
        if len(data) > MAX_FILE_BYTES:
            problems.append(f"{relative}: {len(data)} bytes; the limit is {MAX_FILE_BYTES}")
        # Windows line endings (CR LF) are fine, for example after a git checkout; a lone CR or a NUL byte is not.
        if b"\x00" in data or b"\r" in data.replace(b"\r\n", b""):
            problems.append(f"{relative}: contains a NUL byte or a lone carriage return")
            continue
        try:
            texts[relative] = data.decode("utf-8").replace("\r\n", "\n")
        except UnicodeDecodeError:
            problems.append(f"{relative}: not valid UTF-8 text")
    if total > MAX_TOTAL_BYTES:
        problems.append(f"{total} bytes in all; the limit is {MAX_TOTAL_BYTES}")

    skill_text = texts.get(SKILL_FILE)
    if skill_text is None:
        return problems
    try:
        fields, body = parse_front_matter(skill_text)
    except ValueError as error:
        return problems + [f"{SKILL_FILE}: {error}"]
    problems += _front_matter_problems(folder, fields)
    if len(skill_text.splitlines()) > MAX_SKILL_LINES:
        problems.append(f"{SKILL_FILE} has more than {MAX_SKILL_LINES} lines")
    for relative, text in texts.items():
        problems += _text_problems(relative, text)
    for reference in sorted(set(REFERENCE_PATTERN.findall(body))):
        if reference not in texts:
            problems.append(f"{SKILL_FILE} mentions '{reference}', which is not in the folder")
    return problems


def list_files(folder: Path) -> list[tuple[str, int]]:
    """(relative path, size in bytes) of every file in a skill folder, for printing."""
    folder = Path(folder)
    return [(p.relative_to(folder).as_posix(), p.stat().st_size) for p in sorted(folder.rglob("*")) if p.is_file()]
