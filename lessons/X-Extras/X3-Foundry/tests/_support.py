"""Shared fakes for the offline contract tests of the hosted Foundry extra (X3).

NOT LIVE-VALIDATED: these tests prove what the code SENDS, not what a real Foundry service ANSWERS.

Nothing here opens a network connection. The code under test runs for real: the real azure-ai-projects
client, the real OpenAI client and the real Agent Framework. Only the transport underneath them is swapped
for FakeFoundry, which records every request and answers from a small script. The credentials are fake and the
endpoint is on the reserved ".invalid" top-level domain, which can never resolve.
"""

from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import re
import socket
import sys
import time
import unittest
from pathlib import Path
from typing import Any
from unittest import mock
from urllib.parse import parse_qsl, urlsplit

EXTRA_DIR = Path(__file__).resolve().parent.parent
if str(EXTRA_DIR) not in sys.path:
    sys.path.insert(0, str(EXTRA_DIR))

import foundry_common  # noqa: E402

ENDPOINT = "https://test-resource.services.invalid/api/projects/test-project"
PROJECT_PATH = "/api/projects/test-project"
DEPLOYMENT = "test-deployment"
CONNECTION_REFERENCE = "test-connection/test-model"
FAKE_TOKEN = "test-token-not-a-secret"
# Values that a connection list returns and that no script or snippet may print.
SECRET_TARGET = "https://secret-target.invalid/openai/v1"
SECRET_KEY = "secret-key-sentinel-0123456789"
SECRET_METADATA = "secret-metadata-sentinel"
LOOPBACK = {"127.0.0.1", "::1", "localhost", "0.0.0.0", ""}
# What a run of 04 on all 20 questions sends. test_agent_framework.py measures it and test_docs.py checks that
# the README's Cost table quotes the same numbers, so a full run is only needed once.
FULL_RUN_REQUESTS = 48
FULL_RUN_MODEL_CALLS = 44

# What a model could send as tool arguments. None of these may ever reach the lookup. Only the text cases
# (MALFORMED_TEXT) can arrive over the wire, because the Responses API carries the arguments as a string.
MALFORMED_ARGUMENTS = {
    "wrong type": '{"topic": 123}',
    "missing topic": "{}",
    "empty string": '{"topic": ""}',
    "whitespace only": '{"topic": "   "}',
    "too long": json.dumps({"topic": "x" * 61}),
    "extra key": '{"topic": "perceptron", "path": "../../secret"}',
    "null": "null",
    "empty text": "",
    "not json": "not json",
    "a list": '["perceptron"]',
    "bytes with the wrong type": b'{"topic": 5}',
    "dict with the wrong type": {"topic": ["perceptron"]},
    "None": None,
}
MALFORMED_TEXT = {name: raw for name, raw in MALFORMED_ARGUMENTS.items() if isinstance(raw, str)}


# --------------------------------------------------------------------------------------
# Loading the scripts and running them
# --------------------------------------------------------------------------------------

_MODULES: dict[str, Any] = {}


def load_script(filename: str):
    """Import a script whose name starts with a digit (so a plain `import` cannot be used)."""
    if filename not in _MODULES:
        path = EXTRA_DIR / filename
        spec = importlib.util.spec_from_file_location("x3_" + path.stem, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        _MODULES[filename] = module
    return _MODULES[filename]


@contextlib.contextmanager
def environment(**values: str | None):
    """Set (or, with None, remove) environment variables for the duration of a test."""
    base = {"FOUNDRY_PROJECT_ENDPOINT": ENDPOINT, "FOUNDRY_MODEL_DEPLOYMENT": DEPLOYMENT}
    base.update(values)
    patch = {key: value for key, value in base.items() if value is not None}
    removed = [key for key, value in base.items() if value is None]
    with mock.patch.dict(os.environ, patch):
        for key in removed:
            os.environ.pop(key, None)
        yield


def run_main(module, argv: list[str] | None = None) -> tuple[int, str, str]:
    """Call module.main() and return (exit code, stdout, stderr). SystemExit is turned into its code."""
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            code = module.main() if argv is None else module.main(argv)
        except SystemExit as stop:
            code = stop.code
    return code, out.getvalue(), err.getvalue()


# --------------------------------------------------------------------------------------
# The network guard
# --------------------------------------------------------------------------------------


class NetworkGuard:
    """Records, and refuses, any attempt to reach a non-loopback address. Loopback is allowed because the
    Windows asyncio event loop talks to itself over a local socket pair."""

    def __init__(self) -> None:
        self.attempts: list[str] = []

    def _check(self, host: Any) -> None:
        if str(host) not in LOOPBACK:
            self.attempts.append(str(host))
            raise OSError("the offline tests do not allow network access")

    @contextlib.contextmanager
    def active(self):
        real_getaddrinfo = socket.getaddrinfo
        real_create_connection = socket.create_connection
        real_connect = socket.socket.connect
        real_connect_ex = socket.socket.connect_ex

        def host_of(address: Any) -> Any:
            return address[0] if isinstance(address, tuple) and address else address

        def getaddrinfo(host, *args, **kwargs):
            self._check(host)
            return real_getaddrinfo(host, *args, **kwargs)

        def create_connection(address, *args, **kwargs):
            self._check(host_of(address))
            return real_create_connection(address, *args, **kwargs)

        def connect(sock, address):
            self._check(host_of(address))
            return real_connect(sock, address)

        def connect_ex(sock, address):
            self._check(host_of(address))
            return real_connect_ex(sock, address)

        with (
            mock.patch.object(socket, "getaddrinfo", getaddrinfo),
            mock.patch.object(socket, "create_connection", create_connection),
            mock.patch.object(socket.socket, "connect", connect),
            mock.patch.object(socket.socket, "connect_ex", connect_ex),
        ):
            yield self


# --------------------------------------------------------------------------------------
# Fake credentials
# --------------------------------------------------------------------------------------


def _token():
    from azure.core.credentials import AccessToken

    return AccessToken(FAKE_TOKEN, int(time.time()) + 3600)


class FakeCredential:
    """Stands in for DefaultAzureCredential (sync). It never contacts Microsoft Entra ID."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        self.scopes: list[tuple] = []

    def get_token(self, *scopes: str, **kwargs: Any):
        self.scopes.append(scopes)
        return _token()

    def close(self) -> None:
        pass

    def __enter__(self):
        return self

    def __exit__(self, *exc: Any) -> None:
        self.close()


class FakeAsyncCredential:
    """Stands in for azure.identity.aio.DefaultAzureCredential."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        self.scopes: list[tuple] = []

    async def get_token(self, *scopes: str, **kwargs: Any):
        self.scopes.append(scopes)
        return _token()

    async def close(self) -> None:
        pass

    async def __aenter__(self):
        return self

    async def __aexit__(self, *exc: Any) -> None:
        await self.close()


# --------------------------------------------------------------------------------------
# The fake service
# --------------------------------------------------------------------------------------


class Recorded:
    """One request the code under test sent."""

    def __init__(self, method: str, url: str, headers: Any, content: bytes) -> None:
        parts = urlsplit(url)
        self.method = method.upper()
        self.url = url
        self.host = parts.hostname
        self.path = parts.path
        self.query = dict(parse_qsl(parts.query))
        self.headers = {str(key).lower(): str(value) for key, value in dict(headers).items()}
        try:
            self.body = json.loads(content) if content else None
        except ValueError:
            self.body = None

    def __repr__(self) -> str:
        return f"<{self.method} {self.path} {self.query or ''}>"


def _text_parts(content: Any) -> list[str]:
    if isinstance(content, str):
        return [content]
    found: list[str] = []
    if isinstance(content, list):
        for part in content:
            if isinstance(part, str):
                found.append(part)
            elif isinstance(part, dict):
                if isinstance(part.get("text"), str):
                    found.append(part["text"])
                if "content" in part:
                    found += _text_parts(part["content"])
    return found


def question_in(body: dict) -> str:
    """The last user text in a Responses request body (the input may be text or a list of items)."""
    items = body.get("input")
    if isinstance(items, str):
        return items
    texts: list[str] = []
    for item in items or []:
        if isinstance(item, dict) and item.get("role") == "user":
            texts += _text_parts(item.get("content"))
    return texts[-1] if texts else ""


def tool_outputs_in(body: dict) -> list[dict]:
    items = body.get("input")
    if not isinstance(items, list):
        return []
    return [item for item in items if isinstance(item, dict) and item.get("type") == "function_call_output"]


class FakeFoundry:
    """An in-process fake of the parts of a Foundry project that the scripts call.

    Responses: a question from the dataset gets its expected label, except `wrong_ids`, which get a wrong one; a
    question that asks "Which lesson ..." makes the fake ask for the lookup_lesson tool; the request that carries
    the tool's output gets a final sentence that contains the tool's path.
    Agents: create_version, get_version and delete keep the definition that was sent.
    """

    def __init__(self, *, wrong_ids: tuple[str, ...] = ("q05",), first_version: int = 1) -> None:
        dataset = foundry_common.load_dataset()
        self.labels = {item["text"]: item["label"] for item in dataset}
        self.wrong_text = {item["text"] for item in dataset if item["id"] in wrong_ids}
        self.requests: list[Recorded] = []
        self.unexpected: list[Recorded] = []
        self.agents: dict[str, list[dict]] = {}
        self.created: list[tuple[str, str]] = []  # (agent name, version) of every create_version call, kept after delete
        self.deleted: list[str] = []
        self.first_version = first_version  # lets a test prove that the version pin is read, not hard-coded
        self.always_call_tool = False  # True: every response asks for the tool again (to test the loop limit)
        self.response_hook = None  # a function that may change the next response dict (for example its status)
        self.tool_name = foundry_common.TOOL_NAME
        self.tool_arguments = '{"topic": "perceptron"}'  # the raw JSON text the fake "model" sends
        self.deployment = {
            "type": "ModelDeployment",
            "name": DEPLOYMENT,
            "modelName": "test-model",
            "modelVersion": "test-version",
            "modelPublisher": "test-publisher",
            "capabilities": {"chat_completion": "true"},
            "sku": {"name": "Standard", "capacity": 10, "family": "test", "size": "0", "tier": "test"},
            "connectionName": None,
        }
        # What the two list calls return. The connection carries values that no script may ever print.
        self.listed_deployments: list[dict] = [
            self.deployment,
            dict(self.deployment, name="test-connected-deployment", connectionName="test-connection"),
        ]
        self.listed_connections: list[dict] = [
            {
                "name": "test-connection",
                "id": "test-connection-id",
                "type": "ApiKey",
                "target": SECRET_TARGET,
                "isDefault": False,
                "credentials": {"type": "ApiKey", "key": SECRET_KEY},
                "metadata": {"note": SECRET_METADATA},
            }
        ]
        self._failures: list[tuple[str, str, int, str, Any, str]] = []
        self._raises: list[tuple[str, str, BaseException, Any]] = []
        self._counter = 0

    # ---- scripting ----

    def fail(
        self,
        method: str,
        path_pattern: str,
        status: int,
        code: str = "test_error",
        when: Any = None,
        message: str = "test error",
    ) -> None:
        """Answer matching requests with an error. Use 4xx only: the SDKs retry 5xx answers, with delays.

        `when` is an optional function that gets the Recorded request and returns True for the requests to fail.
        `message` is the error text in the answer body: tests use it to prove the scripts never print it.
        """
        self._failures.append((method.upper(), path_pattern, status, code, when, message))

    def raise_on(self, method: str, path_pattern: str, error: BaseException, when: Any = None) -> None:
        """Raise `error` from the transport for matching requests."""
        self._raises.append((method.upper(), path_pattern, error, when))

    # ---- what was sent ----

    def sent(self, method: str, path_pattern: str) -> list[Recorded]:
        return [r for r in self.requests if r.method == method.upper() and re.search(path_pattern, r.path)]

    @property
    def responses(self) -> list[Recorded]:
        return self.sent("POST", r"/openai/v1/responses$")

    # ---- the transport entry point ----

    def handle(self, method: str, url: str, headers: Any, content: bytes) -> tuple[int, bytes]:
        request = Recorded(method, url, headers, content)
        self.requests.append(request)
        for wanted_method, pattern, error, when in self._raises:
            if request.method == wanted_method and re.search(pattern, request.path) and (when is None or when(request)):
                raise error
        for wanted_method, pattern, status, code, when, message in self._failures:
            if request.method == wanted_method and re.search(pattern, request.path) and (when is None or when(request)):
                return status, json.dumps({"error": {"code": code, "message": message}}).encode()
        status, body = self._route(request)
        if status == 599:
            self.unexpected.append(request)
        return status, json.dumps(body).encode()

    # ---- routes ----

    def _route(self, request: Recorded) -> tuple[int, dict]:
        path = request.path
        if request.method == "POST" and path == f"{PROJECT_PATH}/openai/v1/responses":
            return 200, self._respond(request.body or {})
        match = re.fullmatch(rf"{PROJECT_PATH}/agents/([^/]+)/versions", path)
        if match and request.method == "POST":
            return 200, self._create_version(match.group(1), request.body or {})
        match = re.fullmatch(rf"{PROJECT_PATH}/agents/([^/]+)/versions/([^/]+)", path)
        if match and request.method == "GET":
            versions = self.agents.get(match.group(1), [])
            found = [v for v in versions if v["version"] == match.group(2)]
            return (200, found[0]) if found else (404, {"error": {"code": "not_found", "message": "test"}})
        match = re.fullmatch(rf"{PROJECT_PATH}/agents/([^/]+)", path)
        if match and request.method == "DELETE":
            name = match.group(1)
            if name not in self.agents:
                return 404, {"error": {"code": "not_found", "message": "test"}}
            del self.agents[name]
            self.deleted.append(name)
            return 200, {"object": "agent.deleted", "name": name, "deleted": True}
        match = re.fullmatch(rf"{PROJECT_PATH}/deployments/([^/]+)", path)
        if match and request.method == "GET":
            return 200, dict(self.deployment, name=match.group(1))
        if request.method == "GET" and path == f"{PROJECT_PATH}/deployments":
            return 200, {"value": self.listed_deployments}
        if request.method == "GET" and path == f"{PROJECT_PATH}/connections":
            return 200, {"value": self.listed_connections}
        return 599, {"error": {"code": "unexpected", "message": "the fake has no route for this request"}}

    def _create_version(self, name: str, body: dict) -> dict:
        versions = self.agents.setdefault(name, [])
        number = str(self.first_version + len(versions))
        details = {
            "metadata": {},
            "object": "agent.version",
            "id": f"{name}:{number}",
            "name": name,
            "version": number,
            "description": body.get("description"),
            "created_at": 1700000000,
            "definition": body.get("definition", {}),
        }
        versions.append(details)
        self.created.append((name, number))
        return details

    def _respond(self, body: dict) -> dict:
        self._counter += 1
        number = self._counter
        response = self._answer(number, body)
        if self.response_hook is not None:
            self.response_hook(response)
        return response

    def _answer(self, number: int, body: dict) -> dict:
        outputs = tool_outputs_in(body)
        question = question_in(body)
        if self.always_call_tool:
            return self._response(number, call=(self.tool_name, self.tool_arguments))
        if outputs:
            try:
                result = json.loads(outputs[-1].get("output", ""))
            except (TypeError, ValueError):
                result = None
            path = result.get("path") if isinstance(result, dict) else None
            text = f"The lesson is at {path}." if path else "I could not look that up."
            return self._response(number, text=text)
        if "Which lesson" in question:
            return self._response(number, call=(self.tool_name, self.tool_arguments))
        if question in self.wrong_text:
            return self._response(number, text="setup")
        if question in self.labels:
            return self._response(number, text=self.labels[question])
        return self._response(number, text="A perceptron is a very small model that makes one yes or no decision.")

    @staticmethod
    def _response(number: int, text: str | None = None, call: tuple[str, str] | None = None) -> dict:
        output: list[dict] = []
        if call is not None:
            output.append(
                {
                    "type": "function_call",
                    "id": f"fc_{number}",
                    "call_id": f"call_{number}",
                    "name": call[0],
                    "arguments": call[1],
                    "status": "completed",
                }
            )
        if text is not None:
            output.append(
                {
                    "type": "message",
                    "id": f"msg_{number}",
                    "status": "completed",
                    "role": "assistant",
                    "content": [{"type": "output_text", "text": text, "annotations": []}],
                }
            )
        return {
            "id": f"resp_{number}",
            "object": "response",
            "created_at": 1700000000,
            "status": "completed",
            "model": DEPLOYMENT,
            "output": output,
            "parallel_tool_calls": True,
            "tool_choice": "auto",
            "tools": [],
            "usage": {
                "input_tokens": 20,
                "input_tokens_details": {"cached_tokens": 0},
                "output_tokens": 2,
                "output_tokens_details": {"reasoning_tokens": 0},
                "total_tokens": 22,
            },
        }


# --------------------------------------------------------------------------------------
# Transports: azure-core (management calls) and httpx2 (the OpenAI client)
# --------------------------------------------------------------------------------------


class _SyncInternal:
    def close(self) -> None:
        pass


class _AsyncInternal:
    async def close(self) -> None:
        pass


def _request_bytes(request: Any) -> bytes:
    content = getattr(request, "content", None)
    if content is None:
        content = getattr(request, "data", None)
    if content is None:
        return b""
    if isinstance(content, str):
        return content.encode("utf-8")
    if isinstance(content, (bytes, bytearray)):
        return bytes(content)
    return b"".join(content)


def _azure_response(response_cls, internal, request: Any, status: int, body: bytes):
    from azure.core.utils import CaseInsensitiveDict

    response = response_cls(
        request=request,
        internal_response=internal,
        block_size=4096,
        status_code=status,
        reason="OK" if status < 400 else "Error",
        content_type="application/json",
        headers=CaseInsensitiveDict({"Content-Type": "application/json"}),
        stream_download_generator=None,
    )
    response._content = body  # the body is already in memory, so nothing is streamed
    response._is_stream_consumed = True
    response._is_closed = True
    return response


def sync_transport_class():
    from azure.core.pipeline.transport import HttpTransport
    from azure.core.rest._http_response_impl import HttpResponseImpl

    class FakeAzureTransport(HttpTransport):
        def __init__(self, fake: FakeFoundry) -> None:
            self.fake = fake

        def open(self) -> None:
            pass

        def close(self) -> None:
            pass

        def __enter__(self):
            return self

        def __exit__(self, *exc: Any) -> None:
            pass

        def send(self, request, **kwargs: Any):
            status, body = self.fake.handle(request.method, request.url, request.headers, _request_bytes(request))
            return _azure_response(HttpResponseImpl, _SyncInternal(), request, status, body)

    return FakeAzureTransport


def async_transport_class():
    from azure.core.pipeline.transport import AsyncHttpTransport
    from azure.core.rest._http_response_impl_async import AsyncHttpResponseImpl

    class FakeAsyncAzureTransport(AsyncHttpTransport):
        def __init__(self, fake: FakeFoundry) -> None:
            self.fake = fake

        async def open(self) -> None:
            pass

        async def close(self) -> None:
            pass

        async def __aenter__(self):
            return self

        async def __aexit__(self, *exc: Any) -> None:
            pass

        async def send(self, request, **kwargs: Any):
            status, body = self.fake.handle(request.method, request.url, request.headers, _request_bytes(request))
            return _azure_response(AsyncHttpResponseImpl, _AsyncInternal(), request, status, body)

    return FakeAsyncAzureTransport


def _openai_handler(fake: FakeFoundry):
    import httpx2

    def handler(request):
        status, body = fake.handle(request.method, str(request.url), request.headers, request.content)
        return httpx2.Response(status, headers={"content-type": "application/json"}, content=body, request=request)

    return handler


def sync_project_class(fake: FakeFoundry):
    """The real azure.ai.projects.AIProjectClient, with every HTTP request redirected to `fake`."""
    import httpx2
    import openai
    from azure.ai.projects import AIProjectClient

    transport_cls = sync_transport_class()

    class FakeProject(AIProjectClient):
        def __init__(self, *, endpoint: str, credential: Any, **kwargs: Any) -> None:
            super().__init__(endpoint=endpoint, credential=credential, transport=transport_cls(fake), **kwargs)

        def get_openai_client(self, **kwargs: Any):
            kwargs.setdefault("http_client", openai.DefaultHttpxClient(transport=httpx2.MockTransport(_openai_handler(fake))))
            return super().get_openai_client(**kwargs)

    return FakeProject


def async_project_class(fake: FakeFoundry):
    """The real azure.ai.projects.aio.AIProjectClient, with every HTTP request redirected to `fake`."""
    import httpx2
    import openai
    from azure.ai.projects.aio import AIProjectClient

    transport_cls = async_transport_class()

    class FakeAsyncProject(AIProjectClient):
        def __init__(self, *, endpoint: str, credential: Any, **kwargs: Any) -> None:
            super().__init__(endpoint=endpoint, credential=credential, transport=transport_cls(fake), **kwargs)

        def get_openai_client(self, **kwargs: Any):
            kwargs.setdefault(
                "http_client", openai.DefaultAsyncHttpxClient(transport=httpx2.MockTransport(_openai_handler(fake)))
            )
            return super().get_openai_client(**kwargs)

    return FakeAsyncProject


@contextlib.contextmanager
def offline(module, fake: FakeFoundry, *, aio: bool = False):
    """Run a script's code against `fake`: fake credential, real client on a fake transport, no network.

    Yields the NetworkGuard. `guard.credentials` lists the fake credentials the script created.
    """
    guard = NetworkGuard()
    guard.credentials = []
    project_cls = async_project_class(fake) if aio else sync_project_class(fake)
    base_credential_cls = FakeAsyncCredential if aio else FakeCredential

    class RegisteredCredential(base_credential_cls):
        def __init__(self, *args: Any, **kwargs: Any) -> None:
            super().__init__(*args, **kwargs)
            guard.credentials.append(self)

    with (
        guard.active(),
        mock.patch.object(module, "DefaultAzureCredential", RegisteredCredential),
        mock.patch.object(module, "AIProjectClient", project_cls),
    ):
        yield guard


class Run:
    """The outcome of one script run against a FakeFoundry."""

    def __init__(self, code: Any, out: str, err: str, fake: FakeFoundry, guard: NetworkGuard) -> None:
        self.code, self.out, self.err, self.fake, self.guard = code, out, err, fake, guard


class ScriptCase(unittest.TestCase):
    """Base class: run one script offline, and check every time that it never left the process."""

    script = ""  # the file name, for example "01_first_response.py"
    aio = False  # True for a script that uses the async client
    default_argv: list[str] | None = None  # the async script needs [] so that argparse ignores sys.argv

    def run_script(self, fake: FakeFoundry | None = None, argv: list[str] | None = None, **env: str | None) -> Run:
        fake = fake if fake is not None else FakeFoundry()
        argv = self.default_argv if argv is None else argv
        module = load_script(self.script)
        with environment(**env), offline(module, fake, aio=self.aio) as guard:
            code, out, err = run_main(module, argv)
        self.assertEqual(guard.attempts, [], "the script tried to reach the network")
        self.assertEqual(fake.unexpected, [], "the script sent a request that the fake has no route for")
        return Run(code, out, err, fake, guard)
