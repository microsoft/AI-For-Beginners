"""Offline contract tests. They talk to a local fake server, never to Foundry."""

import io
import json
import os
import sys
import unittest
from http.client import HTTPConnection

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)

from PIL import Image  # noqa: E402

import mai_image_client as mai  # noqa: E402
from fake_mai_server import FakeMAIServer, make_png  # noqa: E402


def make_client(server, **kwargs):
    env = {"MAI_ENDPOINT": server.url, "MAI_IMAGE_DEPLOYMENT": "my-deployment",
           "MAI_API_KEY": "not-a-real-key"}
    return mai.client_from_environment(env, **kwargs)


class GenerateTests(unittest.TestCase):
    def test_json_request_and_png_result(self):
        with FakeMAIServer() as server:
            png = make_client(server).generate("a red mug", 1024, 768)
            request = server.requests[0]
        self.assertEqual(request["path"], "/mai/v1/images/generations")
        self.assertIn("application/json", request["headers"]["Content-Type"])
        self.assertEqual(request["json"], {"model": "my-deployment", "prompt": "a red mug",
                                           "width": 1024, "height": 768})
        self.assertEqual(request["headers"]["api-key"], "not-a-real-key")
        self.assertEqual(Image.open(io.BytesIO(png)).format, "PNG")

    def test_size_rules_are_checked_before_any_request(self):
        with FakeMAIServer() as server:
            client = make_client(server)
            for width, height in [(767, 1024), (1024, 700), (1100, 1000), (2048, 2048)]:
                with self.assertRaises(mai.MAIConfigError):
                    client.generate("x", width, height)
            self.assertEqual(server.requests, [])
            self.assertEqual(client.budget.used, 0)

    def test_documented_boundaries_are_accepted(self):
        with FakeMAIServer() as server:
            client = make_client(server)
            client.generate("x", 768, 768)
            client.generate("x", 1024, 1024)  # exactly 1,048,576 pixels
            self.assertEqual(len(server.requests), 2)

    def test_larger_limit_can_be_chosen_on_purpose(self):
        big = mai.Limits(max_pixels=2_359_296)
        with FakeMAIServer(max_pixels=2_359_296) as server:
            make_client(server, limits=big).generate("x", 1536, 1536)
            with self.assertRaises(mai.MAIConfigError):
                make_client(server, limits=big).generate("x", 1600, 1600)

    def test_empty_prompt_is_rejected(self):
        with FakeMAIServer() as server:
            with self.assertRaises(mai.MAIConfigError):
                make_client(server).generate("   ")
            self.assertEqual(server.requests, [])


class EditTests(unittest.TestCase):
    def test_multipart_request_with_repeated_image_field(self):
        with FakeMAIServer() as server:
            png = make_client(server).edit([make_png(), make_png()], "make it blue")
            request = server.requests[0]
        self.assertEqual(request["path"], "/mai/v1/images/edits")
        self.assertIn("multipart/form-data", request["headers"]["Content-Type"])
        self.assertEqual(request["fields"]["model"], "my-deployment")
        self.assertEqual(request["fields"]["prompt"], "make it blue")
        self.assertEqual(len(request["images"]), 2)
        self.assertEqual(request["images"][0][0], "image/png")
        self.assertEqual(Image.open(io.BytesIO(png)).format, "PNG")

    def test_edit_accepts_a_path(self):
        path = os.path.join(HERE, "_tmp_edit_input.png")
        with open(path, "wb") as handle:
            handle.write(make_png())
        try:
            with FakeMAIServer() as server:
                make_client(server).edit(path, "make it blue")
                self.assertEqual(len(server.requests[0]["images"]), 1)
        finally:
            os.remove(path)

    def test_image_count_and_type_rules(self):
        with FakeMAIServer() as server:
            client = make_client(server)
            with self.assertRaises(mai.MAIConfigError):
                client.edit([], "x")
            with self.assertRaises(mai.MAIConfigError):
                client.edit([make_png()] * 6, "x")
            with self.assertRaises(mai.MAIConfigError):
                client.edit([b"GIF89a-not-allowed"], "x")
            self.assertEqual(server.requests, [])


class ErrorTests(unittest.TestCase):
    def test_missing_environment_variables_are_named(self):
        with self.assertRaises(mai.MAIConfigError) as caught:
            mai.client_from_environment({})
        self.assertIn("MAI_ENDPOINT", str(caught.exception))
        self.assertIn("MAI_IMAGE_DEPLOYMENT", str(caught.exception))

    def test_deployment_name_has_no_default(self):
        with self.assertRaises(mai.MAIConfigError) as caught:
            mai.client_from_environment({"MAI_ENDPOINT": "https://x.services.ai.azure.com",
                                         "MAI_API_KEY": "k"})
        self.assertIn("MAI_IMAGE_DEPLOYMENT", str(caught.exception))

    def test_endpoint_must_be_https_and_have_no_path(self):
        base = {"MAI_IMAGE_DEPLOYMENT": "d", "MAI_API_KEY": "k"}
        for bad in ("http://x.services.ai.azure.com",
                    "https://x.services.ai.azure.com/api/projects/p"):
            with self.assertRaises(mai.MAIConfigError):
                mai.client_from_environment({**base, "MAI_ENDPOINT": bad})

    def test_entra_id_is_used_when_no_key_is_set(self):
        # No token is requested here, so no sign-in or network call happens.
        client = mai.client_from_environment({"MAI_ENDPOINT": "https://x.services.ai.azure.com",
                                              "MAI_IMAGE_DEPLOYMENT": "d"})
        self.assertEqual(client.auth_method, "Microsoft Entra ID")

    def test_content_filter_rejection(self):
        with FakeMAIServer("filter") as server:
            with self.assertRaises(mai.MAIContentFilterError) as caught:
                make_client(server).generate("anything")
        self.assertEqual(caught.exception.status, 400)

    def test_rate_limit_is_reported_and_not_retried(self):
        with FakeMAIServer("ratelimit") as server:
            with self.assertRaises(mai.MAIRateLimitError) as caught:
                make_client(server).generate("anything")
            self.assertEqual(len(server.requests), 1)
        self.assertEqual(caught.exception.status, 429)
        self.assertIn("7 seconds", str(caught.exception))

    def test_rate_limited_request_does_not_use_up_the_budget(self):
        with FakeMAIServer("ratelimit") as server:
            client = make_client(server)
            with self.assertRaises(mai.MAIRateLimitError):
                client.generate("anything")
        self.assertEqual(client.budget.used, 0)

    def test_retry_after_header_is_understood_in_both_forms(self):
        self.assertEqual(mai._retry_seconds({"retry-after-ms": "50956"}), 51)
        self.assertEqual(mai._retry_seconds({"Retry-After": "12"}), 12)
        self.assertIsNone(mai._retry_seconds({}))

    def test_redirects_are_reported_and_never_followed(self):
        with FakeMAIServer() as elsewhere:
            with FakeMAIServer("redirect", redirect_to=elsewhere.url) as server:
                with self.assertRaises(mai.MAIRequestError) as caught:
                    make_client(server).generate("anything")
                self.assertEqual(len(server.requests), 1)
            self.assertEqual(elsewhere.requests, [])
        self.assertEqual(caught.exception.status, 307)
        self.assertIn("redirect", str(caught.exception))

    def test_redirect_header_encodes_line_breaks(self):
        destination = "http://127.0.0.1:9/\r\nX-Injected: yes"
        with FakeMAIServer("redirect", redirect_to=destination) as server:
            connection = HTTPConnection(server.url.removeprefix("http://"), timeout=2)
            try:
                connection.request("POST", "/mai/v1/images/generations", body=b"{}",
                                   headers={"api-key": "not-a-real-key"})
                response = connection.getresponse()
                self.assertEqual(response.status, 307)
                self.assertIsNone(response.getheader("X-Injected"))
                self.assertEqual(
                    response.getheader("Location"),
                    "http://127.0.0.1:9/%0D%0AX-Injected:%20yes/mai/v1/images/generations",
                )
                response.read()
            finally:
                connection.close()

    def test_unauthorised_is_a_clear_error(self):
        with FakeMAIServer() as server:
            client = mai.MAIImageClient(server.url, "d", lambda: {})
            with self.assertRaises(mai.MAIRequestError) as caught:
                client.generate("x")
        self.assertEqual(caught.exception.status, 401)

    def test_unexpected_response_is_an_error_not_a_blank_image(self):
        with FakeMAIServer("badjson") as server:
            with self.assertRaises(mai.MAIRequestError):
                make_client(server).generate("x")

    def test_connection_failure_is_not_hidden(self):
        client = mai.MAIImageClient("http://127.0.0.1:9", "d", lambda: {"api-key": "k"},
                                    timeout=2)
        with self.assertRaises(Exception) as caught:
            client.generate("x")
        self.assertNotIsInstance(caught.exception, mai.MAIConfigError)


class BudgetTests(unittest.TestCase):
    def test_budget_stops_the_eleventh_image(self):
        with FakeMAIServer() as server:
            client = make_client(server)
            for _ in range(10):
                client.generate("x")
            with self.assertRaises(mai.MAIBudgetError):
                client.generate("x")
            self.assertEqual(len(server.requests), 10)


class NotebookSmokeTest(unittest.TestCase):
    """EXECUTED-SMOKE (fake server): runs every code cell of the notebook."""

    def test_every_code_cell_runs_against_the_fake_server(self):
        notebook = os.path.join(os.path.dirname(HERE), "MAIImageFoundry.ipynb")
        with open(notebook, encoding="utf-8") as handle:
            cells = json.load(handle)["cells"]
        old_cwd, old_env = os.getcwd(), dict(os.environ)
        with FakeMAIServer() as server:
            os.environ.update({"MAI_ENDPOINT": server.url, "MAI_API_KEY": "not-a-real-key",
                               "MAI_IMAGE_DEPLOYMENT": "my-deployment"})
            os.chdir(os.path.dirname(HERE))
            namespace = {"__name__": "__main__"}
            try:
                for number, cell in enumerate(cells):
                    if cell["cell_type"] == "code":
                        exec(compile("".join(cell["source"]), f"cell-{number}", "exec"),
                             namespace)
            finally:
                os.chdir(old_cwd)
                os.environ.clear()
                os.environ.update(old_env)
            paths = [request["path"] for request in server.requests]
        self.assertIn("/mai/v1/images/generations", paths)
        self.assertIn("/mai/v1/images/edits", paths)
        self.assertLessEqual(len(paths), 10)


if __name__ == "__main__":
    unittest.main()
