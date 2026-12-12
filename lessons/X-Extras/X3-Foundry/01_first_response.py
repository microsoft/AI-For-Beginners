"""01 - Your first hosted response.

Live-validated against a Foundry project with a GlobalStandard gpt-5.4-mini deployment, 2026-12-11
(a native deployment only; see README.md, "What We Tested, and What We Did Not"). The offline tests in
tests/ check the request it builds against a fake, in-process transport.

What it does:
  1. reads FOUNDRY_PROJECT_ENDPOINT and FOUNDRY_MODEL_DEPLOYMENT (there is no default for either),
  2. signs in with DefaultAzureCredential (your `az login` session; no API key),
  3. asks your project what the deployment name stands for (a read-only lookup) and prints it,
  4. sends ONE short, synthetic prompt to the Responses API of your Foundry project,
  5. prints the answer, the latency and the token counts, when the service reports them.

Cost: one small request (a few dozen tokens), billed to your Azure subscription, plus one free,
read-only lookup. Run it:  python 01_first_response.py
"""

import sys
import time

from foundry_common import (
    BANNER,
    CONNECTION_NOTE,
    DEPLOYMENT_VARIABLE,
    ENDPOINT_VARIABLE,
    EXIT_FAILED,
    EXIT_OK,
    FIRST_PROMPT,
    describe_deployment,
    exit_for_missing_package,
    explain_failure,
    is_connection_reference,
    printable,
    require_env,
    require_supported_python,
    response_problem,
    tokens_from_usage,
)

try:
    from azure.ai.projects import AIProjectClient
    from azure.identity import DefaultAzureCredential
except ImportError as error:
    exit_for_missing_package(error)


def look_up_deployment(project, deployment: str) -> str:
    """Ask the project what the deployment name stands for. A failed lookup is reported, not fatal."""
    if is_connection_reference(deployment):
        return CONNECTION_NOTE
    try:
        return describe_deployment(deployment, project.deployments.get(name=deployment))
    except Exception as error:
        return describe_deployment(deployment, error=error)


def main() -> int:
    print(BANNER)
    require_supported_python()
    endpoint = require_env(ENDPOINT_VARIABLE)
    deployment = require_env(DEPLOYMENT_VARIABLE)

    try:
        with (
            DefaultAzureCredential() as credential,
            AIProjectClient(endpoint=endpoint, credential=credential) as project,
            # An OpenAI client that already points at your project's /openai/v1 route and signs in for you.
            project.get_openai_client() as client,
        ):
            print(look_up_deployment(project, deployment))
            started = time.perf_counter()
            response = client.responses.create(model=deployment, input=FIRST_PROMPT)
            seconds = time.perf_counter() - started
    except Exception as error:
        print(explain_failure(error, deployment), file=sys.stderr)
        return EXIT_FAILED

    problem = response_problem(response)
    if problem:
        print(f"No usable answer: {problem}.", file=sys.stderr)
        return EXIT_FAILED

    input_tokens, output_tokens = tokens_from_usage(getattr(response, "usage", None))
    tokens = "not reported by the service"
    if input_tokens is not None and output_tokens is not None:
        tokens = f"{input_tokens} in, {output_tokens} out"
    print(f"Prompt:  {FIRST_PROMPT}")
    print(f"Answer:  {printable(response.output_text.strip())}")
    print(f"Model:   {printable(response.model, 80)}")
    print(f"Latency: {seconds:.2f} s (one request; the first sign-in is included)")
    print(f"Tokens:  {tokens}")
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
