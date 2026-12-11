"""Offline contract tests for 01_first_response.py.

NOT LIVE-VALIDATED: these tests show what the script SENDS to a fake, in-process service. They do not show
what a real Microsoft Foundry project answers. They need no Azure account, no model and no network.

Run them from the lesson folder:

    python -m unittest discover -s tests -v
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import _support as support  # noqa: E402
import foundry_common as fc  # noqa: E402

SECRET = "SECRET-ERROR-TEXT"
FOUNDRY_SCOPE = ("https://ai.azure.com/.default",)


class RequestShapeTests(support.ScriptCase):
    script = "01_first_response.py"

    def test_one_inference_request_goes_to_the_project_v1_responses_route(self):
        run = self.run_script()
        self.assertEqual(run.code, 0, run.err)
        self.assertEqual(run.err, "")
        (request,) = run.fake.responses
        self.assertEqual(request.host, "test-resource.services.invalid")
        self.assertEqual(request.path, f"{support.PROJECT_PATH}/openai/v1/responses")
        self.assertEqual(request.query, {}, "the v1 route must not carry an api-version")

    def test_the_body_holds_the_deployment_and_one_short_prompt_and_nothing_else(self):
        run = self.run_script()
        (request,) = run.fake.responses
        self.assertEqual(request.body, {"model": support.DEPLOYMENT, "input": fc.FIRST_PROMPT})
        self.assertLessEqual(len(fc.FIRST_PROMPT), 80)

    def test_the_only_other_request_is_one_read_only_deployment_lookup_sent_first(self):
        run = self.run_script()
        sent = [(r.method, r.path.removeprefix(support.PROJECT_PATH)) for r in run.fake.requests]
        self.assertEqual(sent, [("GET", f"/deployments/{support.DEPLOYMENT}"), ("POST", "/openai/v1/responses")])
        self.assertTrue(run.fake.requests[0].query.get("api-version"), "management calls carry the SDK's api-version")

    def test_every_request_signs_in_with_a_bearer_token_and_never_a_key(self):
        run = self.run_script()
        for request in run.fake.requests:
            with self.subTest(request=repr(request)):
                self.assertEqual(request.headers.get("authorization"), f"Bearer {support.FAKE_TOKEN}")
                self.assertNotIn("api-key", request.headers)
                self.assertNotIn("foundry-features", request.headers)

    def test_the_token_is_asked_for_the_foundry_scope_only(self):
        run = self.run_script()
        self.assertEqual(len(run.guard.credentials), 1)
        scopes = {scope for credential in run.guard.credentials for scope in credential.scopes}
        self.assertEqual(scopes, {FOUNDRY_SCOPE})

    def test_no_agent_is_created(self):
        run = self.run_script()
        self.assertEqual(run.fake.sent("POST", "/agents"), [])
        self.assertEqual(run.fake.sent("DELETE", "/agents"), [])
        self.assertEqual(run.fake.created, [])


class OutputTests(support.ScriptCase):
    script = "01_first_response.py"

    def test_prints_the_banner_the_prompt_the_answer_the_model_the_latency_and_the_tokens(self):
        run = self.run_script()
        lines = run.out.splitlines()
        self.assertEqual(lines[0], fc.BANNER)
        self.assertIn(f"Prompt:  {fc.FIRST_PROMPT}", lines)
        self.assertTrue(any(line.startswith("Answer:  ") for line in lines))
        self.assertIn(f"Model:   {support.DEPLOYMENT}", lines)
        self.assertTrue(any(line.startswith("Latency: ") for line in lines))
        self.assertIn("Tokens:  20 in, 2 out", lines)

    def test_reports_what_the_project_says_the_deployment_is_before_the_prompt(self):
        run = self.run_script()
        for line in (
            "publisher:       test-publisher",
            "model:           test-model",
            "version:         test-version",
            "deployment type: Standard (capacity 10)",
            "connection:      none (a native deployment, not reached through a connection)",
        ):
            self.assertIn(line, run.out)
        self.assertLess(run.out.index("publisher:"), run.out.index("Prompt:"))
        self.assertNotIn("UNVERIFIED", run.out)

    def test_the_model_line_is_what_the_service_reports_not_the_variable(self):
        fake = support.FakeFoundry()
        fake.response_hook = lambda response: response.update(model="reported-by-the-service")
        run = self.run_script(fake)
        self.assertIn("Model:   reported-by-the-service", run.out)

    def test_nothing_secret_or_private_is_printed(self):
        run = self.run_script()
        shown = run.out + run.err
        for private in (support.FAKE_TOKEN, "Bearer", "test-resource", "services.invalid", "test-project"):
            self.assertNotIn(private, shown)

    def test_control_characters_in_the_answer_are_neutralised(self):
        fake = support.FakeFoundry()
        fake.response_hook = lambda response: response["output"][0]["content"][0].update(text="hello\x1b[31m red\x07")
        run = self.run_script(fake)
        self.assertEqual(run.code, 0, run.err)
        self.assertIn("Answer:  hello?[31m red?", run.out)
        self.assertNotIn("\x1b", run.out)
        self.assertNotIn("\x07", run.out)

    def test_a_response_without_usage_says_so_instead_of_inventing_numbers(self):
        fake = support.FakeFoundry()
        fake.response_hook = lambda response: response.pop("usage")
        run = self.run_script(fake)
        self.assertEqual(run.code, 0, run.err)
        self.assertIn("Tokens:  not reported by the service", run.out)


class ConnectionReferenceTests(support.ScriptCase):
    script = "01_first_response.py"

    def test_a_connection_reference_skips_the_lookup_and_says_what_is_not_verified(self):
        fake = support.FakeFoundry()
        run = self.run_script(fake, FOUNDRY_MODEL_DEPLOYMENT=support.CONNECTION_REFERENCE)
        self.assertEqual(run.code, 0, run.err)
        self.assertEqual(fake.sent("GET", "/deployments"), [])
        (request,) = fake.responses
        self.assertEqual(request.body["model"], support.CONNECTION_REFERENCE)
        self.assertIn(fc.CONNECTION_NOTE, run.out)

    def test_an_unavailable_connection_stops_with_one_clear_error_and_no_fallback(self):
        for status in (400, 404):
            with self.subTest(status=status):
                fake = support.FakeFoundry()
                fake.fail("POST", r"/openai/v1/responses$", status, message=SECRET)
                run = self.run_script(fake, FOUNDRY_MODEL_DEPLOYMENT=support.CONNECTION_REFERENCE)
                self.assertEqual(run.code, 1)
                self.assertEqual(len(fake.responses), 1, "the script must not retry with another model")
                self.assertIn(f"HTTP {status}", run.err)
                self.assertIn("connection named in FOUNDRY_MODEL_DEPLOYMENT", run.err)
                self.assertIn("No other model, connection or endpoint was tried.", run.err)
                self.assertNotIn("SECRET", run.err + run.out)


class StopsBeforeAnyRequestTests(support.ScriptCase):
    script = "01_first_response.py"

    def test_an_unset_or_blank_variable_stops_with_exit_code_2_and_sends_nothing(self):
        for name in ("FOUNDRY_PROJECT_ENDPOINT", "FOUNDRY_MODEL_DEPLOYMENT"):
            for value in (None, "", "   "):
                with self.subTest(name=name, value=value):
                    run = self.run_script(**{name: value})
                    self.assertEqual(run.code, 2)
                    self.assertIn(f"{name} is not set", run.err)
                    self.assertIn("no default", run.err)
                    self.assertEqual(run.fake.requests, [])
                    self.assertEqual(run.guard.credentials, [], "no sign-in before the settings are checked")


class FailureTests(support.ScriptCase):
    script = "01_first_response.py"

    def run_failing(self, status, code="test_code"):
        fake = support.FakeFoundry()
        fake.fail("POST", r"/openai/v1/responses$", status, code=code, message=SECRET)
        run = self.run_script(fake)
        self.assertEqual(run.code, 1)
        self.assertEqual(len(fake.responses), 1, "one attempt only: no retry with another model or endpoint")
        self.assertEqual(run.fake.sent("POST", "/agents"), [])
        self.assertIn("No other model, connection or endpoint was tried.", run.err)
        self.assertNotIn("SECRET", run.err + run.out, "the service's error text must never be printed")
        self.assertNotIn("test-resource", run.err + run.out)
        return run

    def test_a_missing_deployment_is_explained_and_its_error_code_is_shown(self):
        run = self.run_failing(404, code="DeploymentNotFound")
        self.assertIn("Not found (HTTP 404)", run.err)
        self.assertIn("deployment named in FOUNDRY_MODEL_DEPLOYMENT", run.err)
        self.assertIn("(error code: DeploymentNotFound)", run.err)
        self.assertNotIn("Answer:", run.out)

    def test_a_permission_problem_names_the_role_to_check(self):
        for status in (401, 403):
            with self.subTest(status=status):
                run = self.run_failing(status)
                self.assertIn("Foundry User", run.err)
                self.assertIn("az login", run.err)

    def test_a_rejected_request_is_explained(self):
        run = self.run_failing(400)
        self.assertIn("rejected the request (HTTP 400)", run.err)
        self.assertIn("deployment named in FOUNDRY_MODEL_DEPLOYMENT", run.err)

    def test_a_failed_deployment_lookup_is_unverified_and_the_prompt_still_goes_to_the_same_deployment(self):
        fake = support.FakeFoundry()
        fake.fail("GET", r"/deployments/", 403, message=SECRET)
        run = self.run_script(fake)
        self.assertEqual(run.code, 0, run.err)
        self.assertIn("UNVERIFIED", run.out)
        self.assertIn("HTTP 403", run.out)
        self.assertIn("no other deployment is tried", run.out)
        (request,) = fake.responses
        self.assertEqual(request.body["model"], support.DEPLOYMENT)
        self.assertNotIn("SECRET", run.err + run.out)


class UnusableResponseTests(support.ScriptCase):
    script = "01_first_response.py"

    def test_an_incomplete_response_is_not_reported_as_an_answer(self):
        def make_incomplete(response):
            response["status"] = "incomplete"
            response["incomplete_details"] = {"reason": "max_output_tokens"}

        fake = support.FakeFoundry()
        fake.response_hook = make_incomplete
        run = self.run_script(fake)
        self.assertEqual(run.code, 1)
        self.assertIn("No usable answer", run.err)
        self.assertIn("'incomplete'", run.err)
        self.assertIn("max_output_tokens", run.err)
        self.assertNotIn("Answer:", run.out)

    def test_a_failed_response_is_not_reported_as_an_answer(self):
        def make_failed(response):
            response["status"] = "failed"
            response["error"] = {"code": "server_error", "message": SECRET}
            response["output"] = []

        fake = support.FakeFoundry()
        fake.response_hook = make_failed
        run = self.run_script(fake)
        self.assertEqual(run.code, 1)
        self.assertIn("'failed'", run.err)
        self.assertIn("server_error", run.err)
        self.assertNotIn("SECRET", run.err + run.out)

    def test_a_completed_response_without_text_is_not_reported_as_an_answer(self):
        fake = support.FakeFoundry()
        fake.response_hook = lambda response: response.update(output=[])
        run = self.run_script(fake)
        self.assertEqual(run.code, 1)
        self.assertIn("contains no text", run.err)
        self.assertNotIn("Answer:", run.out)


if __name__ == "__main__":
    unittest.main()
