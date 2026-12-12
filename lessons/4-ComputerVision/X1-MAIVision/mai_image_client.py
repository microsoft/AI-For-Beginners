"""A small, readable client for the MAI image generations and edits APIs.

Written for the course from the public API description in
https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image
It only uses `requests`, so every step is visible to a beginner.

Live status: on 2026-12-11 `generate` and `edit` were run with Microsoft Entra
ID against one MAI image deployment. API-key sign-in, content-filter errors and
redirects were only tested against a local fake server.
"""

import base64
import io
import os
from dataclasses import dataclass
from urllib.parse import urlparse

import requests
from PIL import Image

TOKEN_SCOPE = "https://cognitiveservices.azure.com/.default"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
JPEG_SIGNATURE = b"\xff\xd8\xff"


class MAIError(Exception):
    """Base class for every error this module raises on purpose."""


class MAIConfigError(MAIError):
    """A setting is missing or invalid. Nothing was sent."""


class MAIRequestError(MAIError):
    """The service answered with an error status."""

    def __init__(self, status, message):
        super().__init__(f"HTTP {status}: {message}")
        self.status = status
        self.message = message


class MAIContentFilterError(MAIRequestError):
    """The service refused the prompt or image for safety reasons."""


class MAIRateLimitError(MAIRequestError):
    """HTTP 429: too many requests per minute. Wait before trying again."""


class MAIBudgetError(MAIError):
    """The lab image budget is used up. Nothing was sent."""


@dataclass(frozen=True)
class Limits:
    """Size rules. The defaults are the strictest rules in the documentation,
    so they are safe for every MAI image deployment."""

    min_side: int = 768
    max_pixels: int = 1_048_576  # 1024 x 1024
    max_edit_images: int = 5


@dataclass
class ImageBudget:
    """Counts requests so a lab cannot spend more than you planned."""

    max_images: int = 10
    used: int = 0

    def spend(self):
        if self.used >= self.max_images:
            raise MAIBudgetError(
                f"Budget of {self.max_images} images is used up. "
                "Raise it on purpose if you really want more."
            )
        self.used += 1

    def refund(self):
        """Give one image back after a request that produced no image."""
        self.used = max(0, self.used - 1)


def validate_size(width, height, limits=Limits()):
    """Raise MAIConfigError before any request if the size breaks a rule."""
    if width < limits.min_side or height < limits.min_side:
        raise MAIConfigError(
            f"width and height must each be at least {limits.min_side} pixels "
            f"(got {width}x{height})."
        )
    if width * height > limits.max_pixels:
        raise MAIConfigError(
            f"width x height must be at most {limits.max_pixels} pixels "
            f"(got {width * height})."
        )


class MAIImageClient:
    """Calls /mai/v1/images/generations (JSON) and /mai/v1/images/edits (multipart)."""

    def __init__(self, endpoint, deployment, headers_factory, limits=Limits(),
                 budget=None, timeout=120):
        self.endpoint = endpoint.rstrip("/")
        self.deployment = deployment
        self._headers_factory = headers_factory
        self.limits = limits
        self.budget = budget if budget is not None else ImageBudget()
        self.timeout = timeout
        self.auth_method = "custom"

    def generate(self, prompt, width=1024, height=1024):
        """Return PNG bytes for a text prompt."""
        if not prompt.strip():
            raise MAIConfigError("The prompt is empty.")
        validate_size(width, height, self.limits)
        self.budget.spend()
        response = requests.post(
            f"{self.endpoint}/mai/v1/images/generations",
            headers={"Content-Type": "application/json", **self._headers_factory()},
            json={"model": self.deployment, "prompt": prompt,
                  "width": width, "height": height},
            timeout=self.timeout,
            allow_redirects=False,  # a redirect could carry your API key to another address
        )
        return self._png_or_refund(response)

    def _png_or_refund(self, response):
        try:
            return _read_png(response)
        except MAIRateLimitError:
            self.budget.refund()  # a 429 made no image, so it should not use up the budget
            raise

    def edit(self, images, prompt):
        """Return PNG bytes. `images` is a path or bytes, or a list of them (PNG or JPEG)."""
        if not prompt.strip():
            raise MAIConfigError("The prompt is empty.")
        if isinstance(images, (str, bytes, os.PathLike)):
            images = [images]
        if not 1 <= len(images) <= self.limits.max_edit_images:
            raise MAIConfigError(
                f"Give between 1 and {self.limits.max_edit_images} images to edit."
            )
        files = []
        for number, item in enumerate(images, start=1):
            data = item if isinstance(item, bytes) else _read_file(item)
            kind = _image_kind(data)
            files.append(("image", (f"image{number}.{kind}", data, f"image/{kind}")))
        self.budget.spend()
        response = requests.post(
            f"{self.endpoint}/mai/v1/images/edits",
            headers=self._headers_factory(),
            data={"model": self.deployment, "prompt": prompt},
            files=files,
            timeout=self.timeout,
            allow_redirects=False,
        )
        return self._png_or_refund(response)


def _read_file(path):
    with open(path, "rb") as handle:
        return handle.read()


def _image_kind(data):
    if data.startswith(PNG_SIGNATURE):
        return "png"
    if data.startswith(JPEG_SIGNATURE):
        return "jpeg"
    raise MAIConfigError("Reference images must be PNG or JPEG files.")


def _read_png(response):
    """Turn an HTTP response into PNG bytes or raise a clear error."""
    if response.status_code != 200:
        _raise_for_status(response)
    try:
        encoded = response.json()["data"][0]["b64_json"]
        png = base64.b64decode(encoded, validate=True)
    except (ValueError, KeyError, IndexError, TypeError) as error:
        raise MAIRequestError(
            response.status_code, f"Unexpected response format: {error!r}"
        ) from error
    if not png.startswith(PNG_SIGNATURE):
        raise MAIRequestError(response.status_code, "The image data is not a PNG.")
    Image.open(io.BytesIO(png)).verify()  # raises if the PNG is damaged
    return png


def _raise_for_status(response):
    status = response.status_code
    message = _error_message(response)
    if 300 <= status < 400:
        raise MAIRequestError(
            status,
            "The service answered with a redirect. This lab does not follow redirects, "
            "so your key is never sent to another address. Check MAI_ENDPOINT.",
        )
    if status == 429:
        wait = _retry_seconds(response.headers)
        hint = f" Retry after {wait} seconds." if wait else " Wait a minute and try again."
        raise MAIRateLimitError(status, f"Too many requests.{hint} {message}".strip())
    # The article does not describe the content-filter payload, so this is a
    # best guess: a 400 whose text mentions a content or safety filter.
    lowered = message.lower()
    if status == 400 and ("content_filter" in lowered or "content filter" in lowered
                          or "safety" in lowered or "responsible ai" in lowered):
        raise MAIContentFilterError(status, f"Blocked by content filtering. {message}")
    raise MAIRequestError(status, message)


def _retry_seconds(headers):
    """Seconds to wait. The live service sends `retry-after-ms`; also accept `Retry-After`."""
    try:
        if headers.get("retry-after-ms"):
            return max(1, round(float(headers["retry-after-ms"]) / 1000))
        if headers.get("Retry-After"):
            return max(1, round(float(headers["Retry-After"])))
    except ValueError:
        pass
    return None


def _error_message(response):
    try:
        body = response.json()
    except ValueError:
        return response.text[:300]
    error = body.get("error", body) if isinstance(body, dict) else body
    if isinstance(error, dict):
        return f"{error.get('code', '')} {error.get('message', '')}".strip()
    return str(error)[:300]


def client_from_environment(env=None, limits=Limits(), budget=None):
    """Build a client from environment variables, or raise MAIConfigError.

    MAI_ENDPOINT          resource address, https://<resource-name>.services.ai.azure.com
    MAI_IMAGE_DEPLOYMENT  the deployment name you chose (no default on purpose)
    MAI_API_KEY           optional. If it is not set, Microsoft Entra ID is used.
    """
    env = os.environ if env is None else env
    missing = [name for name in ("MAI_ENDPOINT", "MAI_IMAGE_DEPLOYMENT")
               if not env.get(name, "").strip()]
    if missing:
        raise MAIConfigError(
            "Set these environment variables first: " + ", ".join(missing) + ". "
            "See the 'Set up' section of the lesson README."
        )
    endpoint = env["MAI_ENDPOINT"].strip()
    parsed = urlparse(endpoint)
    local = parsed.hostname in ("127.0.0.1", "localhost")
    if parsed.scheme != "https" and not (parsed.scheme == "http" and local):
        raise MAIConfigError("MAI_ENDPOINT must start with https://")
    if not parsed.netloc or parsed.path.strip("/"):
        raise MAIConfigError(
            "MAI_ENDPOINT must be the resource address only, for example "
            "https://<resource-name>.services.ai.azure.com (no path)."
        )

    api_key = env.get("MAI_API_KEY", "").strip()
    if api_key:
        def headers():
            return {"api-key": api_key}
        auth = "API key"
    else:
        headers = _entra_headers_factory()
        auth = "Microsoft Entra ID"
    client = MAIImageClient(endpoint, env["MAI_IMAGE_DEPLOYMENT"].strip(), headers,
                            limits=limits, budget=budget)
    client.auth_method = auth
    return client


def _entra_headers_factory():
    try:
        from azure.identity import DefaultAzureCredential, get_bearer_token_provider
    except ImportError as error:
        raise MAIConfigError(
            "Install azure-identity (pip install -r requirements.txt) to sign in "
            "with Microsoft Entra ID, or set MAI_API_KEY."
        ) from error
    provider = get_bearer_token_provider(DefaultAzureCredential(), TOKEN_SCOPE)

    def headers():
        return {"Authorization": f"Bearer {provider()}"}
    return headers
