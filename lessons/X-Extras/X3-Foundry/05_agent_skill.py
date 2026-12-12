"""05 - An optional agent skill: the same questions with and without a text-only skill.

Live-validated against a Foundry project with a GlobalStandard gpt-5.4-mini deployment, 2026-12-11 for scripts 01 to 04.
This script (05) was run live once, with `--limit 5`, on Python 3.13, 2026-12-12; see README.md, "What We Tested, and What We Did Not". The offline
tests in tests/ check the requests it builds against a fake, in-process transport.

An *agent skill* is a folder with a file named SKILL.md: a short description at the top, and instructions below it.
The Agent Skills format is an open specification (see the Agent Framework skills page on Microsoft Learn). Microsoft Agent Framework (the
`agent-framework-core` package that you already installed) can read skill folders from your own disk. It does this
in the Python process of your application: nothing is uploaded to your Foundry project, so there is nothing to
delete afterwards. (Foundry also has a service-side skills feature, but it is in preview, so this extra does not use it.)

How a skill reaches the model (this script prints each step):
  1. Discover  - your code reads the folder. Only the name and the description are advertised to the model.
  2. Load      - when a question fits, the model asks for the skill by name (the `load_skill` tool) and your code
                 returns the text of SKILL.md. Your code runs the tool; the service never touches your disk.
  3. Read more - the model may ask for one extra file of the folder (the `read_skill_resource` tool).

Run A uses the course rubric alone. Run B uses the same rubric, the same questions and the same scorer, plus the skill.
No run falls back to another model, connection or endpoint: the first failure stops the script.

Requests: run A sends one model call per question. Run B sends one per question plus one more for every skill the model
loads or file it reads (up to 3 per question). `--limit 5` uses the first 5 questions: about 10 to 20 model calls in all.
Run it:  python 05_agent_skill.py --limit 5     or     python 05_agent_skill.py
"""

import argparse
import asyncio
import json
import sys
import time

import skill_review
from foundry_common import (
    BANNER,
    CONNECTION_NOTE,
    DEPLOYMENT_VARIABLE,
    ENDPOINT_VARIABLE,
    EXIT_FAILED,
    EXIT_NOT_SET_UP,
    EXIT_OK,
    HERE,
    RUBRIC,
    describe_deployment,
    exit_for_missing_package,
    explain_failure,
    format_confusion,
    format_score,
    format_summary,
    is_connection_reference,
    load_dataset,
    printable,
    require_env,
    require_supported_python,
    review_errors,
    score_labels,
    summarise_calls,
    tokens_from_usage,
)

try:
    from agent_framework import Agent, FileSkillsSource, SkillsProvider, SkillsSourceContext
    from agent_framework.foundry import FoundryChatClient
    from azure.ai.projects.aio import AIProjectClient
    from azure.identity.aio import DefaultAzureCredential
except ImportError as error:
    exit_for_missing_package(error)

SKILLS_FOLDER = HERE / "skills"
SKILL_NAME = "support-triage"
SKILL_TOOLS = ("load_skill", "read_skill_resource")
REQUEST_TIMEOUT_SECONDS = 60.0
FUNCTION_LIMITS = {"max_iterations": 4, "max_function_calls": 3}  # per question: at most 4 model calls, 3 tool runs


SKILLS_PROMPT = """\
You have access to skills containing domain-specific knowledge and capabilities.
Each skill provides specialized instructions and reference documents for specific tasks.

<available_skills>
{skills}
</available_skills>

When a task aligns with a skill's domain, follow these steps in exact order:
- Use `load_skill` to retrieve the skill's instructions.
- Follow the provided guidance.
{resource_instructions}
Only load what is needed, when it is needed."""  # the library default minus the script-runner lines: this skill has no scripts


def build_skills_provider(folder=SKILLS_FOLDER):
    """Discover the skills in `folder` and expose them to an agent.

    Only Markdown and plain-text resources are offered, and no script is: `script_extensions=()` turns script discovery
    off, and the prompt above does not mention the script tool. The two read-only skill tools run without a
    confirmation prompt, which is acceptable only because this folder ships with the course and was reviewed
    (README.md, "Review a Skill Before You Use It"). The library still registers a `run_skill_script` tool, which keeps
    its confirmation prompt, and there is no script for it to run.
    """
    return SkillsProvider.from_paths(
        folder,
        resource_extensions=skill_review.TEXT_SUFFIXES,
        script_extensions=(),
        instruction_template=SKILLS_PROMPT,
        disable_load_skill_approval=True,
        disable_read_skill_resource_approval=True,
    )


def build_agent(project, deployment: str, name: str, provider=None):
    """One Agent object. Run A passes no provider; Run B passes the skills provider. Everything else is identical."""
    client = FoundryChatClient(
        project_client=project,
        model=deployment,
        function_invocation_configuration=dict(FUNCTION_LIMITS),
        timeout=REQUEST_TIMEOUT_SECONDS,
    )
    providers = [provider] if provider is not None else None
    return Agent(client=client, name=name, instructions=RUBRIC, context_providers=providers)


async def discover(folder=SKILLS_FOLDER) -> list:
    """Step 1, with no request: what the library finds in the folder."""
    source = FileSkillsSource(folder, resource_extensions=skill_review.TEXT_SUFFIXES, script_extensions=())
    return await source.get_skills(SkillsSourceContext(agent=None))


def describe_discovery(skills: list, folder=SKILLS_FOLDER) -> str:
    lines = ["Step 1 - discover (local, no request is sent):"]
    for skill in skills:
        front = skill.frontmatter
        lines.append(f"  skill '{front.name}': {printable(front.description, 120)}")
    lines.append("  Files in the folder (the only files a model can ever be given):")
    for relative, size in skill_review.list_files(folder):
        lines.append(f"    {relative} ({size} bytes)")
    return "\n".join(lines)


def skill_activity(response) -> list[str]:
    """The skill tools that the model called inside one response, in order, as 'tool(argument)' texts."""
    found: list[str] = []
    for message in response.messages:
        for content in message.contents:
            if content.type == "function_call" and content.name in SKILL_TOOLS:
                arguments = content.arguments
                if isinstance(arguments, str):
                    try:
                        arguments = json.loads(arguments)
                    except ValueError:
                        arguments = {}
                shown = arguments.get("resource_name") or arguments.get("skill_name") if isinstance(arguments, dict) else None
                found.append(f"{content.name}({printable(shown, 40)})")
    return found


def model_calls_in(response) -> int:
    """Each model call produces one assistant message, so the count is read from the response, not estimated."""
    return sum(1 for message in response.messages if str(getattr(message, "role", "")) == "assistant")


async def timed_run(agent, text: str) -> dict:
    """One stateless question: no session is passed, so each question is a fresh conversation."""
    started = time.perf_counter()
    response = await agent.run(text)
    seconds = time.perf_counter() - started
    input_tokens, output_tokens = tokens_from_usage(response.usage_details)
    return {
        "response": response,
        "seconds": seconds,
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "skill_calls": skill_activity(response),
        "model_calls": model_calls_in(response),
    }


async def run_questions(agent, dataset: list[dict]) -> dict:
    """Run every question through one agent. A service error is not caught here: it stops the whole run."""
    predictions: dict[str, str] = {}
    turns: list[dict] = []
    endings: list[str] = []
    for item in dataset:
        turn = await timed_run(agent, item["text"])
        turns.append(turn)
        predictions[item["id"]] = turn["response"].text  # an empty answer is scored as "invalid"
        if turn["response"].finish_reason != "stop":
            endings.append(str(turn["response"].finish_reason))
    loaded = [turn for turn in turns if any(call.startswith("load_skill") for call in turn["skill_calls"])]
    return {
        "score": score_labels(predictions, dataset),
        "errors": review_errors(predictions, dataset),
        "summary": summarise_calls(turns),
        "endings": endings,
        "model_calls": sum(turn["model_calls"] for turn in turns),
        "skill_calls": [call for turn in turns for call in turn["skill_calls"]],
        "questions_with_load": len(loaded),
    }


def print_run(title: str, outcome: dict, with_skill: bool) -> None:
    score = outcome["score"]
    print(f"\n== {title} ==")
    print(f"Score: {format_score(score)}")
    print(format_confusion(score))
    if outcome["errors"]:
        first = outcome["errors"][0]
        print(
            f"Review one error by hand - question {first['id']} ({first['text']!r}): expected "
            f"{first['expected']}, the model said {printable(first['raw'], 80)!r}"
        )
    print(f"Usage: {format_summary(outcome['summary'], unit='questions')}")
    print(f"Model calls counted from the responses: {outcome['model_calls']}")
    if outcome["endings"]:
        print(f"{len(outcome['endings'])} answers did not end normally: {printable(sorted(set(outcome['endings'])), 120)}")
    if with_skill:
        total = score["total"]
        print(f"The model loaded the skill for {outcome['questions_with_load']} of {total} questions.")
        if outcome["skill_calls"]:
            shown = printable(sorted(set(outcome["skill_calls"])), 160)
            print(f"Skill tool calls: {len(outcome['skill_calls'])} in all ({shown})")
        else:
            print("The model never called a skill tool, so the skill had no effect on this run.")


def print_comparison(without: dict, with_skill: dict) -> None:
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
            str(outcome["model_calls"]),
            latency,
            tokens,
        ]

    labels = ("correct", "empty or not a label", "model calls", "mean latency", "tokens (all requests)")
    total = without["score"]["total"]
    print(f"\n{'Side by side':26}{'A: no skill':>22}{'B: with skill':>22}")
    for label, one, two in zip(labels, cells(without), cells(with_skill)):
        print(f"{label:26}{one:>22}{two:>22}")
    print(
        f"This run asked {total} synthetic question{'' if total == 1 else 's'} per run, once. That is not a benchmark: "
        "model answers can change from one run to the next, so a difference of one or two answers says nothing about "
        "whether the skill helps. The skill also adds tokens and requests. The first call includes sign-in."
    )


async def look_up_deployment(project, deployment: str) -> str:
    """Ask the project what the deployment name stands for. A failed lookup is reported, not fatal."""
    if is_connection_reference(deployment):
        return CONNECTION_NOTE
    try:
        return describe_deployment(deployment, await project.deployments.get(name=deployment))
    except Exception as error:
        return describe_deployment(deployment, error=error)


def check_skill_before_use(folder=SKILLS_FOLDER) -> int:
    """Run the offline review first. A skill that fails it is never given to a model."""
    problems = skill_review.review_skill_folder(folder / SKILL_NAME)
    if problems:
        print(f"The skill folder failed the offline review, so no request was sent ({len(problems)} problems):", file=sys.stderr)
        for problem in problems:
            print(f"  - {printable(problem, 160)}", file=sys.stderr)
        return EXIT_NOT_SET_UP
    return EXIT_OK


async def run(limit: int | None) -> int:
    endpoint = require_env(ENDPOINT_VARIABLE)
    deployment = require_env(DEPLOYMENT_VARIABLE)
    dataset = load_dataset(limit=limit)
    refused = check_skill_before_use(SKILLS_FOLDER)
    if refused:
        return refused

    stage = "starting"
    try:
        skills = await discover(SKILLS_FOLDER)
        print(describe_discovery(skills, SKILLS_FOLDER))
        if [skill.frontmatter.name for skill in skills] != [SKILL_NAME]:
            print(f"Expected exactly one skill named '{SKILL_NAME}' in {SKILLS_FOLDER.name}/.", file=sys.stderr)
            return EXIT_NOT_SET_UP
        provider = build_skills_provider(SKILLS_FOLDER)
        async with (
            DefaultAzureCredential() as credential,
            AIProjectClient(endpoint=endpoint, credential=credential) as project,
        ):
            stage = "the deployment lookup"
            print("\n" + await look_up_deployment(project, deployment))

            stage = "Run A (no skill)"
            print("\nNothing is stored in your project by either run, so there is nothing to clean up.")
            async with build_agent(project, deployment, "run-a-no-skill") as agent:
                without = await run_questions(agent, dataset)
            print_run("Run A: the rubric alone", without, with_skill=False)

            stage = "Run B (with the skill)"
            print(
                "\nSteps 2 and 3 - load and read more: in run B the model sees only the skill's name and description. "
                "It must ask for the rest."
            )
            async with build_agent(project, deployment, "run-b-with-skill", provider) as agent:
                with_skill = await run_questions(agent, dataset)
            print_run("Run B: the same rubric plus the skill", with_skill, with_skill=True)
            print_comparison(without, with_skill)
    except Exception as error:
        print(f"Stopped during {stage}. {explain_failure(error, deployment)}", file=sys.stderr)
        return EXIT_FAILED
    return EXIT_OK


def positive_int(text: str) -> int:
    value = int(text)
    if value < 1:
        raise argparse.ArgumentTypeError("must be 1 or more")
    return value


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Run the same labelled questions with and without a text-only skill.")
    parser.add_argument("--limit", type=positive_int, help="use only the first N of the 20 questions (fewer requests)")
    arguments = parser.parse_args(argv)
    print(BANNER)
    require_supported_python()
    return asyncio.run(run(arguments.limit))


if __name__ == "__main__":
    raise SystemExit(main())
