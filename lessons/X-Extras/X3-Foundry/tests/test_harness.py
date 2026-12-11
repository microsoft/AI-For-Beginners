"""Tests of the test harness itself: they prove that "offline" is real and not just an assumption.

NOT LIVE-VALIDATED: nothing here contacts a Microsoft Foundry project.
"""

import json
import os
import socket
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import _support as support  # noqa: E402
import foundry_common as fc  # noqa: E402

ROOT_URL = "https://test-resource.services.invalid" + support.PROJECT_PATH


class NetworkGuardTests(unittest.TestCase):
    def test_a_connection_to_any_non_loopback_host_is_refused_and_recorded(self):
        guard = support.NetworkGuard()
        with guard.active():
            with self.assertRaises(OSError):
                socket.getaddrinfo("example.invalid", 443)
            with self.assertRaises(OSError):
                socket.create_connection(("example.invalid", 443), timeout=1)
            with socket.socket() as sock:
                with self.assertRaises(OSError):
                    sock.connect(("203.0.113.1", 443))  # a documentation-only address
                with self.assertRaises(OSError):
                    sock.connect_ex(("203.0.113.1", 443))
        self.assertEqual(guard.attempts, ["example.invalid", "example.invalid", "203.0.113.1", "203.0.113.1"])

    def test_loopback_is_allowed_because_the_asyncio_event_loop_uses_it(self):
        guard = support.NetworkGuard()
        with guard.active():
            socket.getaddrinfo("127.0.0.1", 80)
        self.assertEqual(guard.attempts, [])

    def test_the_guard_is_removed_afterwards(self):
        real = socket.getaddrinfo
        with support.NetworkGuard().active():
            self.assertIsNot(socket.getaddrinfo, real)
        self.assertIs(socket.getaddrinfo, real)


class FakeServiceTests(unittest.TestCase):
    def test_a_request_with_no_route_is_answered_599_and_recorded_as_unexpected(self):
        fake = support.FakeFoundry()
        status, _body = fake.handle("GET", ROOT_URL + "/no-such-route", {}, b"")
        self.assertEqual(status, 599)
        self.assertEqual(len(fake.unexpected), 1)

    def test_scripted_failures_win_and_can_be_limited_to_some_requests(self):
        fake = support.FakeFoundry()
        fake.fail("POST", r"/openai/v1/responses$", 404, code="x", when=lambda r: r.body.get("flag"), message="m")
        body = json.dumps({"input": "hello"}).encode()
        status, _ = fake.handle("POST", ROOT_URL + "/openai/v1/responses", {}, body)
        self.assertEqual(status, 200)
        flagged = json.dumps({"input": "hello", "flag": True}).encode()
        status, payload = fake.handle("POST", ROOT_URL + "/openai/v1/responses", {}, flagged)
        self.assertEqual((status, json.loads(payload)["error"]["code"]), (404, "x"))

    def test_the_fake_answers_with_the_expected_label_except_for_the_deliberate_mistake(self):
        fake = support.FakeFoundry()
        answers = {}
        for item in fc.load_dataset():
            body = json.dumps({"input": item["text"]}).encode()
            _status, payload = fake.handle("POST", ROOT_URL + "/openai/v1/responses", {}, body)
            answers[item["id"]] = json.loads(payload)["output"][0]["content"][0]["text"]
        wrong = {item["id"] for item in fc.load_dataset() if answers[item["id"]] != item["label"]}
        self.assertEqual(wrong, {"q05"})

    def test_the_fake_token_cannot_be_mistaken_for_a_secret(self):
        self.assertIn("not-a-secret", support.FAKE_TOKEN)
        self.assertTrue(support.ENDPOINT.split("/")[2].endswith(".invalid"), "a reserved host that never resolves")


class OfflineTests(unittest.TestCase):
    def test_the_real_client_classes_are_used_and_the_module_names_are_restored(self):
        module = support.load_script("01_first_response.py")
        original = (module.DefaultAzureCredential, module.AIProjectClient)
        with support.offline(module, support.FakeFoundry()):
            self.assertTrue(issubclass(module.AIProjectClient, original[1]), "only the transport is replaced")
            self.assertIsNot(module.DefaultAzureCredential, original[0])
        self.assertEqual((module.DefaultAzureCredential, module.AIProjectClient), original)

    def test_the_async_variant_replaces_the_async_names(self):
        module = support.load_script("04_agent_framework.py")
        original = (module.DefaultAzureCredential, module.AIProjectClient)
        with support.offline(module, support.FakeFoundry(), aio=True) as guard:
            self.assertTrue(issubclass(module.AIProjectClient, original[1]))
            self.assertEqual(guard.attempts, [])
        self.assertEqual((module.DefaultAzureCredential, module.AIProjectClient), original)

    def test_environment_sets_both_settings_and_none_removes_one(self):
        with support.environment():
            self.assertEqual(os.environ["FOUNDRY_PROJECT_ENDPOINT"], support.ENDPOINT)
            self.assertEqual(os.environ["FOUNDRY_MODEL_DEPLOYMENT"], support.DEPLOYMENT)
            with support.environment(FOUNDRY_MODEL_DEPLOYMENT=None):
                self.assertNotIn("FOUNDRY_MODEL_DEPLOYMENT", os.environ)
            self.assertEqual(os.environ["FOUNDRY_MODEL_DEPLOYMENT"], support.DEPLOYMENT)


if __name__ == "__main__":
    unittest.main()
