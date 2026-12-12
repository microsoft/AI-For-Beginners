"""03 - A versioned prompt agent: create it, look at what it stores, use it, delete it.

Live-validated against a Foundry project with a GlobalStandard gpt-5.4-mini deployment, 2026-12-11
(a native deployment only; see README.md, "What We Tested, and What We Did Not"). The offline tests in
tests/ check the requests it builds against a fake, in-process transport.

A prompt agent is stored in your Foundry project as numbered versions. Each version keeps a model
(or a connection), instructions and tool declarations on the service. This script:
  1. creates an agent with a unique, disposable name (it starts with "ai4beg-disposable-"),
  2. reads the stored definition back and says whether it uses a deployment or a connection,
  3. asks it one labelled question and one question that makes it call the lookup_lesson tool
     (the tool runs here, in your code; the agent only asks for it),
  4. deletes the agent in a `finally` block, even when an earlier step failed.

Requests: about 6 (create, get, three responses when the agent calls the tool once, delete), a few
hundred tokens in total, billed to your Azure subscription. Run it:  python 03_prompt_agent.py
If the script is killed before it can clean up, delete agents named "ai4beg-disposable-*" in the portal.
"""

import json
import sys
import time

from foundry_common import (
    BANNER,
    DEPLOYMENT_VARIABLE,
    ENDPOINT_VARIABLE,
    EXIT_FAILED,
    EXIT_OK,
    LABELS,
    LOOKUP_QUESTION,
    agent_may_exist,
    answer_uses_result,
    build_agent_definition,
    describe_model,
    exit_for_missing_package,
    explain_failure,
    format_summary,
    load_dataset,
    new_agent_name,
    normalise_answer,
    printable,
    report_cleanup,
    require_env,
    require_supported_python,
    response_problem,
    run_tool_call,
    summarise_calls,
    tokens_from_usage,
)

try:
    from azure.ai.projects import AIProjectClient
    from azure.identity import DefaultAzureCredential
except ImportError as error:
    exit_for_missing_package(error)

MAX_TOOL_ROUNDS = 3  # an agent that keeps asking for tools is stopped, not trusted


class ToolLoopError(RuntimeError):
    """The agent kept asking for tools after MAX_TOOL_ROUNDS rounds."""


def agent_reference(agent_name: str, version: str) -> dict:
    """Tells the Responses API to answer as this agent version. No `model` is sent: the agent stores it."""
    return {"name": agent_name, "version": version, "type": "agent_reference"}


def function_calls(response) -> list:
    return [item for item in response.output if getattr(item, "type", None) == "function_call"]


def ask(client, reference: dict, question: str) -> dict:
    """Ask the agent one question and answer its function calls ourselves, at most MAX_TOOL_ROUNDS times.

    Returns {"response": the final response, "tool_results": [(name, arguments, result)], "calls": [...]}.
    """
    calls: list[dict] = []
    tool_results: list[tuple] = []

    def send(**kwargs):
        started = time.perf_counter()
        response = client.responses.create(extra_body={"agent_reference": reference}, **kwargs)
        input_tokens, output_tokens = tokens_from_usage(getattr(response, "usage", None))
        calls.append(
            {"seconds": time.perf_counter() - started, "input_tokens": input_tokens, "output_tokens": output_tokens}
        )
        return response

    response = send(input=question)
    for _ in range(MAX_TOOL_ROUNDS):
        requested = function_calls(response)
        if not requested:
            break
        outputs = []
        for call in requested:
            # run_tool_call checks the tool name and the arguments before the lookup runs.
            result = run_tool_call(call.name, call.arguments)
            tool_results.append((call.name, call.arguments, result))
            outputs.append({"type": "function_call_output", "call_id": call.call_id, "output": json.dumps(result)})
        response = send(input=outputs, previous_response_id=response.id)
    if function_calls(response):
        raise ToolLoopError(f"The agent was still asking for tools after {MAX_TOOL_ROUNDS} rounds, so it was stopped.")
    return {"response": response, "tool_results": tool_results, "calls": calls}


def delete_agent(project, agent_name: str) -> int:
    """Delete the disposable agent and all of its versions. Returns an exit code."""
    try:
        result = project.agents.delete(agent_name=agent_name)
    except Exception as error:
        return report_cleanup(agent_name, error=error)
    return report_cleanup(agent_name, result)


def run_questions(client, reference: dict) -> int:
    """Ask the labelled question and the tool question. Returns an exit code."""
    all_calls: list[dict] = []

    question = load_dataset(limit=1)[0]
    turn = ask(client, reference, question["text"])
    all_calls += turn["calls"]
    problem = response_problem(turn["response"])
    if problem:
        print(f"No usable answer to the labelled question: {problem}.", file=sys.stderr)
        return EXIT_FAILED
    raw = turn["response"].output_text
    label = normalise_answer(raw)
    print(f"\nQuestion {question['id']} (expected label: {question['label']}): {question['text']}")
    print(f"  The agent answered {printable(raw.strip())!r}, which counts as: {label if label in LABELS else 'invalid'}")

    turn = ask(client, reference, LOOKUP_QUESTION)
    all_calls += turn["calls"]
    problem = response_problem(turn["response"])
    if problem:
        print(f"No usable answer to the tool question: {problem}.", file=sys.stderr)
        return EXIT_FAILED
    print(f"\nQuestion: {LOOKUP_QUESTION}")
    if not turn["tool_results"]:
        print("  The agent did NOT call lookup_lesson, so this answer did not use the tool.")
    for name, arguments, result in turn["tool_results"]:
        print(f"  Tool call: {printable(name, 40)}({printable(arguments, 80)!r}) -> {result}")
    answer = turn["response"].output_text
    uses_path = any(answer_uses_result(answer, result) for _, _, result in turn["tool_results"])
    print(f"  The agent answered: {printable(answer.strip())}")
    print(f"  The answer contains the lesson path the tool returned: {'yes' if uses_path else 'no'}")

    print(f"\nUsage: {format_summary(summarise_calls(all_calls))}")
    return EXIT_OK


def main() -> int:
    print(BANNER)
    require_supported_python()
    endpoint = require_env(ENDPOINT_VARIABLE)
    deployment = require_env(DEPLOYMENT_VARIABLE)
    agent_name = new_agent_name()
    exit_code, created, failure = EXIT_OK, False, None

    with (
        DefaultAzureCredential() as credential,
        AIProjectClient(endpoint=endpoint, credential=credential) as project,
    ):
        try:
            version = project.agents.create_version(
                agent_name=agent_name,
                definition=build_agent_definition(deployment),
                description="Disposable agent from the AI for Beginners hosted Foundry extra. Safe to delete.",
            )
            created = True
            print(f"Created agent '{agent_name}', version {version.version}.")

            stored = project.agents.get_version(agent_name=agent_name, agent_version=version.version)
            print(f"The stored definition {describe_model(getattr(stored.definition, 'model', None))}.")

            with project.get_openai_client() as client:
                exit_code = run_questions(client, agent_reference(agent_name, version.version))
        except ToolLoopError as error:
            failure = error
            print(error, file=sys.stderr)
            exit_code = EXIT_FAILED
        except Exception as error:
            failure = error
            print(explain_failure(error, deployment), file=sys.stderr)
            exit_code = EXIT_FAILED
        finally:
            if created or agent_may_exist(failure):
                exit_code = max(exit_code, delete_agent(project, agent_name))
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
