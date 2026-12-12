"""04 - The same task through Microsoft Agent Framework, with two different owners for the agent.

Live-validated against a Foundry project with a GlobalStandard gpt-5.4-mini deployment, 2026-12-11
(a native deployment only; see README.md, "What We Tested, and What We Did Not"). The offline tests in
tests/ check the requests it builds against a fake, in-process transport.

Microsoft Agent Framework (the `agent-framework-foundry` package) is a Python library for building agents.
It can use Foundry in two ways, and this script runs the same questions through both:

  Route 1 - application-owned:  Agent + FoundryChatClient
      Your code owns the instructions, the tool and the model name and sends them with every request.
      Nothing is stored in your Foundry project.
  Route 2 - service-managed:    FoundryAgent, pinned to one version of a prompt agent
      The Foundry project owns the model (or connection), the instructions and the tool declaration.
      This script creates a disposable prompt agent for it and deletes that agent at the end.

Both routes get the same rubric, the same 20 synthetic questions and the same read-only tool, lookup_lesson.
In both routes the tool runs here, in your code, and its arguments are checked first: a malformed call never
runs it. No route falls back to another model, connection or endpoint: the first failure stops the run.

Requests: at least 48 small ones (at least 44 of them model calls; our live run made 49 and 45), roughly
10,000 to 15,000 tokens in all (about 12,400 in our live run), billed to your Azure subscription. The model may call
the tool on a labelling question, which adds a request. `--limit 5` uses only the first 5 questions.
Run it:  python 04_agent_framework.py     or     python 04_agent_framework.py --limit 5
If the script is killed before it can clean up, delete agents named "ai4beg-disposable-*" in the portal.
"""

import argparse
import asyncio
import contextlib
import json
import logging
import sys
import time

from foundry_common import (
    BANNER,
    CONNECTION_NOTE,
    DEPLOYMENT_VARIABLE,
    ENDPOINT_VARIABLE,
    EXIT_FAILED,
    EXIT_OK,
    INSTRUCTIONS,
    LOOKUP_QUESTION,
    TOOL_DESCRIPTION,
    TOOL_NAME,
    LookupLessonArguments,
    agent_may_exist,
    answer_uses_result,
    build_agent_definition,
    describe_deployment,
    describe_model,
    exit_for_missing_package,
    explain_failure,
    format_confusion,
    format_score,
    format_summary,
    is_connection_reference,
    load_dataset,
    lookup_lesson,
    new_agent_name,
    printable,
    report_cleanup,
    require_env,
    require_supported_python,
    review_errors,
    score_labels,
    summarise_calls,
    tokens_from_usage,
)

try:
    from agent_framework import Agent, tool
    from agent_framework.foundry import FoundryAgent, FoundryChatClient
    from azure.ai.projects.aio import AIProjectClient
    from azure.identity.aio import DefaultAzureCredential
except ImportError as error:
    exit_for_missing_package(error)

REQUEST_TIMEOUT_SECONDS = 60.0  # a stuck request ends with an error instead of waiting for the library default
FUNCTION_LIMITS = {"max_iterations": 4, "max_function_calls": 3}  # per question: at most 4 model calls, 3 tool runs


@contextlib.contextmanager
def show_each_notice_once():
    """Agent Framework logs the same notice with every Route 2 request; this shows it one time."""
    seen: set[str] = set()

    def first_time(record: logging.LogRecord) -> bool:
        message = record.getMessage()
        if message in seen:
            return False
        seen.add(message)
        return True

    logger = logging.getLogger("agent_framework.foundry")
    logger.addFilter(first_time)
    try:
        yield
    finally:
        logger.removeFilter(first_time)


# --------------------------------------------------------------------------------------
# The tool and the two routes
# --------------------------------------------------------------------------------------


def build_lookup_tool(lookup=lookup_lesson):
    """The local, read-only tool, and a list that records every topic the function actually ran with.

    Agent Framework checks the model's arguments against LookupLessonArguments before it calls the function, so a
    malformed call never gets here and `seen` holds only validated arguments.
    """
    seen: list[str] = []

    def lookup_lesson_tool(topic: str):
        seen.append(topic)
        return lookup(topic)

    tool_object = tool(lookup_lesson_tool, name=TOOL_NAME, description=TOOL_DESCRIPTION, schema=LookupLessonArguments)
    return tool_object, seen


def build_application_route(project, deployment: str, lookup_tool):
    """Route 1: your code supplies the model, the instructions and the tool on every request."""
    client = FoundryChatClient(
        project_client=project,
        model=deployment,
        function_invocation_configuration=dict(FUNCTION_LIMITS),
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    return Agent(client=client, name="route-1-application-owned", instructions=INSTRUCTIONS, tools=[lookup_tool])


def build_service_route(project, agent_name: str, version: str, lookup_tool):
    """Route 2: the project stores the model, instructions and tool declaration. The call names one version.

    The local tool only supplies the code that runs: its declaration already lives in the stored version.
    """
    return FoundryAgent(
        project_client=project,
        agent_name=agent_name,
        agent_version=version,
        tools=[lookup_tool],
        function_invocation_configuration=dict(FUNCTION_LIMITS),
        timeout=REQUEST_TIMEOUT_SECONDS,
    )


async def look_up_deployment(project, deployment: str) -> str:
    """Ask the project what the deployment name stands for. A failed lookup is reported, not fatal."""
    if is_connection_reference(deployment):
        return CONNECTION_NOTE
    try:
        return describe_deployment(deployment, await project.deployments.get(name=deployment))
    except Exception as error:
        return describe_deployment(deployment, error=error)


async def delete_agent(project, agent_name: str) -> int:
    """Delete the disposable agent and all of its versions. Returns an exit code."""
    try:
        result = await project.agents.delete(agent_name=agent_name)
    except Exception as error:
        return report_cleanup(agent_name, error=error)
    return report_cleanup(agent_name, result)


# --------------------------------------------------------------------------------------
# Running the questions and reading what came back
# --------------------------------------------------------------------------------------


def tool_activity(response) -> list[dict]:
    """The tool calls inside a response, in order: [{"name", "arguments", "result"}] (result is None if missing)."""
    calls: dict[str, dict] = {}
    for message in response.messages:
        for content in message.contents:
            if content.type == "function_call":
                calls[content.call_id] = {"name": content.name, "arguments": content.arguments, "result": None}
            elif content.type == "function_result" and content.call_id in calls:
                calls[content.call_id]["result"] = content.result
    return list(calls.values())


def parsed_result(text):
    """The tool's result as a dict, or None when it is anything else (for example an error message)."""
    try:
        value = json.loads(text) if isinstance(text, str) else None
    except ValueError:
        return None
    return value if isinstance(value, dict) else None


async def timed_run(agent, text: str) -> dict:
    """One stateless question: no session is passed, so each question is a fresh conversation."""
    started = time.perf_counter()
    response = await agent.run(text)
    seconds = time.perf_counter() - started
    input_tokens, output_tokens = tokens_from_usage(response.usage_details)
    return {"response": response, "seconds": seconds, "input_tokens": input_tokens, "output_tokens": output_tokens}


async def run_route(agent, seen: list[str], dataset: list[dict]) -> dict:
    """Run every question, then the tool check, through one agent.

    An error from the service is not caught here: it stops the whole run, and nothing else is tried.
    """
    predictions: dict[str, str] = {}
    calls: list[dict] = []
    endings: list[str] = []  # how the model stopped, when that was not a normal "stop"
    for item in dataset:
        turn = await timed_run(agent, item["text"])
        calls.append(turn)
        predictions[item["id"]] = turn["response"].text  # an empty answer is scored as "invalid"
        if turn["response"].finish_reason != "stop":
            endings.append(str(turn["response"].finish_reason))

    seen.clear()
    turn = await timed_run(agent, LOOKUP_QUESTION)
    calls.append(turn)
    if turn["response"].finish_reason != "stop":
        endings.append(str(turn["response"].finish_reason))
    activity = tool_activity(turn["response"])
    answer = turn["response"].text
    uses_path = any(answer_uses_result(answer, parsed_result(call["result"])) for call in activity)
    return {
        "score": score_labels(predictions, dataset),
        "errors": review_errors(predictions, dataset),
        "summary": summarise_calls(calls),
        "endings": endings,
        "tool": {"activity": activity, "validated_topics": list(seen), "answer": answer, "uses_path": uses_path},
    }


def print_tool_check(tool_outcome: dict) -> None:
    print(f"Tool check - question: {LOOKUP_QUESTION}")
    activity = tool_outcome["activity"]
    if not activity:
        print("  The model did NOT call lookup_lesson, so its answer did not use the tool.")
    for number, call in enumerate(activity, start=1):
        arguments = call["arguments"]
        sent = arguments if isinstance(arguments, str) else json.dumps(arguments, default=str)
        print(f"  Call {number}: {printable(call['name'], 40)}, arguments sent by the model: {printable(sent, 80)}")
        print(f"          result: {printable(call['result'], 200)}")
    if activity:
        validated = tool_outcome["validated_topics"]
        print(f"  Arguments that passed validation and ran the function: {printable(validated, 120)}")
        if not validated:
            print("  The function did not run: the arguments were rejected first.")
    print(f"  Final answer: {printable(str(tool_outcome['answer']).strip())}")
    print(f"  The answer contains the lesson path the tool returned: {'yes' if tool_outcome['uses_path'] else 'no'}")


def print_route(outcome: dict) -> None:
    score = outcome["score"]
    print(f"Score: {format_score(score)}")
    print(format_confusion(score))
    if outcome["errors"]:
        first = outcome["errors"][0]
        print(
            f"Review one error by hand - question {first['id']} ({first['text']!r}): expected "
            f"{first['expected']}, the model said {printable(first['raw'], 80)!r}"
        )
    print(f"Usage: {format_summary(outcome['summary'], unit='questions')}")
    if outcome["endings"]:
        print(f"{len(outcome['endings'])} answers did not end normally: {printable(sorted(set(outcome['endings'])), 120)}")
    print_tool_check(outcome["tool"])


def print_comparison(first: dict, second: dict) -> None:
    def cells(outcome: dict) -> list[str]:
        score, summary = outcome["score"], outcome["summary"]
        latency = "n/a" if summary["mean_seconds"] is None else f"{summary['mean_seconds']:.2f} s"
        if summary["input_tokens"] is None or summary["output_tokens"] is None:
            tokens = "not reported"
        else:
            tokens = f"{summary['input_tokens']} in, {summary['output_tokens']} out"
        return [
            f"{score['correct']} of {score['total']}",
            f"{score['invalid']} of {score['total']}",
            latency,
            tokens,
            "yes" if outcome["tool"]["uses_path"] else "no",
        ]

    labels = ("correct", "empty or not a label", "mean latency", "tokens (all requests)", "tool path in answer")
    total = first["score"]["total"]
    print(f"\n{'Side by side':26}{'Route 1':>22}{'Route 2':>22}")
    for label, one, two in zip(labels, cells(first), cells(second)):
        print(f"{label:26}{one:>22}{two:>22}")
    print(
        f"This run asked {total} synthetic question{'' if total == 1 else 's'} per route. That is not a benchmark: "
        "a difference of one or two answers says nothing about which route is better. "
        "Tokens include the extra request after each tool call. The first call includes sign-in."
    )


# --------------------------------------------------------------------------------------
# The whole run
# --------------------------------------------------------------------------------------


async def run(limit: int | None) -> int:
    endpoint = require_env(ENDPOINT_VARIABLE)
    deployment = require_env(DEPLOYMENT_VARIABLE)
    dataset = load_dataset(limit=limit)
    agent_name = new_agent_name()
    stage, exit_code = "starting", EXIT_OK
    create_attempted = created = False
    failure: BaseException | None = None

    async with (
        DefaultAzureCredential() as credential,
        AIProjectClient(endpoint=endpoint, credential=credential) as project,
    ):
        try:
            stage = "the deployment lookup"
            print(await look_up_deployment(project, deployment))

            stage = "Route 1"
            print("\n== Route 1 (application-owned): Agent + FoundryChatClient. Nothing is stored in your project. ==")
            lookup_tool, seen = build_lookup_tool()
            async with build_application_route(project, deployment, lookup_tool) as agent:
                first = await run_route(agent, seen, dataset)
            print_route(first)

            stage = "Route 2 setup: creating the prompt agent"
            create_attempted = True
            version = await project.agents.create_version(
                agent_name=agent_name,
                definition=build_agent_definition(deployment),
                description="Disposable agent from the AI for Beginners hosted Foundry extra. Safe to delete.",
            )
            created = True
            stage = "Route 2 setup: reading the stored version"
            stored = await project.agents.get_version(agent_name=agent_name, agent_version=version.version)
            print(f"\n== Route 2 (service-managed): FoundryAgent pinned to '{agent_name}' version {version.version} ==")
            print(f"The stored version {describe_model(getattr(stored.definition, 'model', None))}.")

            stage = "Route 2"
            print(
                "Agent Framework may log a notice that tool declarations are not sent with an agent request. "
                "That is expected: the stored version already declares lookup_lesson, and your code only runs the call."
            )
            lookup_tool, seen = build_lookup_tool()
            with show_each_notice_once():
                async with build_service_route(project, agent_name, version.version, lookup_tool) as agent:
                    second = await run_route(agent, seen, dataset)
            print_route(second)

            print_comparison(first, second)
            print(
                "Cleanup: Route 1 stored nothing in your project, so there is nothing to delete for it. "
                f"Route 2 needed the stored agent '{agent_name}'; it is deleted next."
            )
        except Exception as error:
            failure = error
            print(f"Stopped during {stage}. {explain_failure(error, deployment)}", file=sys.stderr)
            exit_code = EXIT_FAILED
        finally:
            if created or (create_attempted and agent_may_exist(failure)):
                exit_code = max(exit_code, await delete_agent(project, agent_name))
    return exit_code


def positive_int(text: str) -> int:
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")
    return value


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run the same labelled questions through two Agent Framework routes.")
    parser.add_argument("--limit", type=positive_int, help="use only the first N of the 20 questions (fewer requests)")
    arguments = parser.parse_args(argv)
    print(BANNER)
    require_supported_python()
    return asyncio.run(run(arguments.limit))


if __name__ == "__main__":
    raise SystemExit(main())
