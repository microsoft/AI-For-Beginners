"""Helpers shared by the model-preflight tests. This file holds no tests."""

import collections
import contextlib
import json
import re
import socket
import sys
import tempfile
import urllib.request
from pathlib import Path
from unittest import mock

TESTS_DIR = Path(__file__).resolve().parent
TOOL_DIR = TESTS_DIR.parent
FIXTURES = TOOL_DIR / "fixtures"
README = TOOL_DIR / "README.md"

# Importing this module first puts the two preflights on sys.path.
if str(TOOL_DIR) not in sys.path:
    sys.path.insert(0, str(TOOL_DIR))


def fixture_path(folder, name):
    return FIXTURES / folder / name


def load_fixture(folder, name):
    return json.loads(fixture_path(folder, name).read_text(encoding="utf-8"))


def scratch_directory():
    """A scratch folder next to the tests, removed on exit. Never the system temp folder."""
    return tempfile.TemporaryDirectory(prefix="scratch-", dir=TESTS_DIR)


@contextlib.contextmanager
def network_forbidden():
    """Make any attempt to open a connection or resolve a name fail the test."""

    def refuse(*args, **kwargs):
        raise AssertionError("the preflight tried to use the network")

    with contextlib.ExitStack() as stack:
        for owner, name in (
            (socket.socket, "connect"),
            (socket.socket, "connect_ex"),
            (socket, "create_connection"),
            (socket, "getaddrinfo"),
            (urllib.request, "urlopen"),
        ):
            stack.enter_context(mock.patch.object(owner, name, side_effect=refuse))
        yield


ReadmeRow = collections.namedtuple("ReadmeRow", "code kind test_class test_method")


def readme_rows():
    """The rule rows of the README tables.

    A rule row has the rule code first, the kind second and the test last, with the code
    and the test in backticks. Every other line of the README is skipped.
    """
    rows = []
    for line in README.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        code = re.fullmatch(r"`([a-z0-9_]+)`", cells[0])
        test = re.fullmatch(r"`([A-Za-z0-9_]+)\.([A-Za-z0-9_]+)`", cells[-1])
        if code and test and len(cells) >= 3:
            rows.append(
                ReadmeRow(code.group(1), cells[1].strip("`"), test.group(1), test.group(2))
            )
    return rows
