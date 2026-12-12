"""A tiny in-process fake of the MAI image endpoints, for offline tests.

It follows the request shapes in the Learn article. It is NOT the real service:
passing tests prove our client builds the documented requests, nothing more.
"""

import base64
import io
import json
import threading
from email.parser import BytesParser
from email.policy import default
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import quote

from PIL import Image


def make_png(width=8, height=8, color=(200, 80, 40)):
    buffer = io.BytesIO()
    Image.new("RGB", (width, height), color).save(buffer, format="PNG")
    return buffer.getvalue()


class FakeMAIServer:
    """Use as a context manager. `mode` is "ok", "filter", "ratelimit", "badjson" or "redirect"."""

    def __init__(self, mode="ok", max_pixels=1_048_576, redirect_to=None):
        self.mode = mode
        self.max_pixels = max_pixels
        self.redirect_to = redirect_to
        self.requests = []
        outer = self

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *args):
                pass

            def _send(self, status, payload, headers=None):
                body = json.dumps(payload).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                for name, value in (headers or {}).items():
                    value = value.replace("\r", "%0D").replace("\n", "%0A")
                    self.send_header(name, quote(value, safe=":/?#[]@!$&'()*+,;=%"))
                self.end_headers()
                self.wfile.write(body)

            def do_POST(self):
                length = int(self.headers.get("Content-Length", 0))
                raw = self.rfile.read(length)
                record = {"path": self.path, "headers": dict(self.headers), "raw": raw}
                outer.requests.append(record)
                if not (self.headers.get("api-key") or
                        str(self.headers.get("Authorization", "")).startswith("Bearer ")):
                    return self._send(401, {"error": {"code": "401", "message": "no credentials"}})
                if outer.mode == "redirect":
                    return self._send(307, {}, {"Location": outer.redirect_to + self.path})
                if outer.mode == "ratelimit":
                    return self._send(429, {"error": {"code": "429", "message": "rate limit"}},
                                      {"retry-after-ms": "6600"})  # the live service sends milliseconds
                if outer.mode == "filter":
                    return self._send(400, {"error": {"code": "content_filter",
                                                      "message": "The request was blocked."}})
                if outer.mode == "badjson":
                    return self._send(200, {"unexpected": True})
                content_type = self.headers.get("Content-Type", "")
                if self.path == "/mai/v1/images/generations":
                    if "application/json" not in content_type:
                        return self._send(400, {"error": {"message": "JSON body required"}})
                    body = json.loads(raw)
                    record["json"] = body
                    width, height = body.get("width", 1024), body.get("height", 1024)
                    if (not body.get("model") or not body.get("prompt") or
                            width < 768 or height < 768 or width * height > outer.max_pixels):
                        return self._send(400, {"error": {"message": "invalid parameters"}})
                    return self._send(200, {"data": [{"b64_json": base64.b64encode(
                        make_png(8, 8)).decode()}]})
                if self.path == "/mai/v1/images/edits":
                    if "multipart/form-data" not in content_type:
                        return self._send(400, {"error": {"message": "multipart body required"}})
                    message = BytesParser(policy=default).parsebytes(
                        b"Content-Type: " + content_type.encode() + b"\r\n\r\n" + raw)
                    fields, images = {}, []
                    for part in message.iter_parts():
                        name = part.get_param("name", header="content-disposition")
                        if name == "image":
                            images.append((part.get_content_type(), part.get_payload(decode=True)))
                        else:
                            fields[name] = part.get_content()
                    record["fields"], record["images"] = fields, images
                    if not fields.get("model") or not fields.get("prompt") or not images:
                        return self._send(400, {"error": {"message": "missing field"}})
                    return self._send(200, {"data": [{"b64_json": base64.b64encode(
                        make_png(8, 8, (10, 120, 200))).decode()}]})
                self._send(404, {"error": {"message": "not found"}})

        self._server = HTTPServer(("127.0.0.1", 0), Handler)
        self.url = f"http://127.0.0.1:{self._server.server_port}"
        self._thread = threading.Thread(target=self._server.serve_forever, daemon=True)

    def __enter__(self):
        self._thread.start()
        return self

    def __exit__(self, *exc):
        self._server.shutdown()
        self._server.server_close()
