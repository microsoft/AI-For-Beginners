"""Shared helpers for the hosted Foundry extra (X3).

Live-validated against a Foundry project with a GlobalStandard gpt-5.4-mini deployment, 2026-12-11
(a native deployment only; see README.md, "What We Tested, and What We Did Not"). The tests in
tests/ run the code against a fake, in-process transport only.

This module makes no network calls and imports the Foundry packages only inside the two
functions that need them, so the scorer, the lookup tool and their tests run without any
Azure account.

Exit codes used by the scripts: 0 finished, 1 failed, 2 not set up (for example a missing
environment variable). No script falls back to another model, connection or endpoint.
"""

from __future__ import annotations

import json
import os
import re
import sys
import uuid
from pathlib import Path
from typing import Any

from pydantic import BaseModel, ConfigDict, Field, field_validator

HERE = Path(__file__).resolve().parent
DEFAULT_QUESTIONS = HERE / "support_questions.json"

ENDPOINT_VARIABLE = "FOUNDRY_PROJECT_ENDPOINT"
DEPLOYMENT_VARIABLE = "FOUNDRY_MODEL_DEPLOYMENT"  # no default value, on purpose

EXIT_OK, EXIT_FAILED, EXIT_NOT_SET_UP = 0, 1, 2

# The five labels every question must get, and the extra column for answers that are not a label.
LABELS = ("setup", "notebook", "concept", "ethics", "other")
INVALID = "invalid"

MAX_TOPIC_LENGTH = 60
AGENT_NAME_PREFIX = "ai4beg-disposable-"  # lets you find and delete a leftover agent by hand

FIRST_PROMPT = "Explain what a perceptron is in one sentence."
LOOKUP_QUESTION = "Which lesson in the course covers the perceptron? Use the tool to find it."

LIVE_SCOPE = "against a Foundry project with a GlobalStandard gpt-5.4-mini deployment, 2026-12-11"
BANNER = (
    f"Live-validated {LIVE_SCOPE}, with a native deployment only. "
    "Not validated live: project connections, other models, Foundry User as the only role. "
    "See README.md, 'What We Tested, and What We Did Not'."
)

# The rubric: the same wording is used for every route in this extra.
RUBRIC = """You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else."""

TOOL_RULE = (
    "One exception: when a message asks which lesson of the course covers a topic, call the "
    "lookup_lesson tool with a short topic and reply with the title and path that it returns."
)

INSTRUCTIONS = f"{RUBRIC}\n{TOOL_RULE}"


# --------------------------------------------------------------------------------------
# Settings and error messages
# --------------------------------------------------------------------------------------


def require_env(name: str) -> str:
    """Return a required environment variable. There is deliberately no default value."""
    value = os.environ.get(name, "").strip()
    if not value:
        print(
            f"{name} is not set. Set it first (README.md, step 3); this extra has no default for it.",
            file=sys.stderr,
        )
        raise SystemExit(EXIT_NOT_SET_UP)
    return value


def is_connection_reference(model: str | None) -> bool:
    """A model stored as "<connection-name>/<model-name>" comes through a project connection."""
    return bool(model) and "/" in model


def new_agent_name() -> str:
    """A unique, disposable agent name (letters, digits and hyphens; well under 63 characters)."""
    return f"{AGENT_NAME_PREFIX}{uuid.uuid4().hex[:12]}"


def require_supported_python() -> None:
    """The hosted extras are written for Python 3.11 to 3.14."""
    if not (3, 11) <= sys.version_info[:2] <= (3, 14):
        print(
            f"This extra is written for Python 3.11 to 3.14; you are running "
            f"{sys.version_info.major}.{sys.version_info.minor}.",
            file=sys.stderr,
        )
        raise SystemExit(EXIT_NOT_SET_UP)


def exit_for_missing_package(error: ImportError) -> None:
    """Replace a long traceback with one instruction a beginner can follow."""
    require_supported_python()  # on an unsupported Python the version is the real problem
    print(f"The package '{error.name}' is not installed. Run: pip install -r requirements.txt", file=sys.stderr)
    raise SystemExit(EXIT_NOT_SET_UP)


def _error_chain(error: BaseException):
    """The error and the errors wrapped inside it (Agent Framework wraps SDK errors), without repeats."""
    seen: set[int] = set()
    queue = [error]
    while queue and len(seen) < 8:
        current = queue.pop(0)
        if current is None or id(current) in seen:
            continue
        seen.add(id(current))
        yield current
        queue += [getattr(current, "inner_exception", None), current.__cause__, current.__context__]


def explain_failure(error: BaseException, model: str | None = None) -> str:
    """Turn an SDK error into a short, honest message.

    It never prints the endpoint, the error text or a response body, and it always says that
    nothing else was tried: this extra never falls back to another model, connection or endpoint.
    """
    from azure.core.exceptions import ClientAuthenticationError

    chain = list(_error_chain(error))
    status = next((e.status_code for e in chain if isinstance(getattr(e, "status_code", None), int)), None)
    signed_out = any(isinstance(e, ClientAuthenticationError) for e in chain)
    codes = [getattr(e, "code", None) or getattr(getattr(e, "error", None), "code", None) for e in chain]
    code = next((c for c in codes if isinstance(c, str) and re.fullmatch(r"[\w.\-]{1,60}", c)), None)
    code_text = f" (error code: {code})" if code else ""
    subject = "connection" if is_connection_reference(model) else "deployment"

    if signed_out or status in (401, 403):
        reason = (
            "Sign-in or permission problem. Run `az login`, then check that your account has the "
            "Foundry User role on your Foundry project or its Foundry resource (README.md, prerequisites)."
        )
    elif status == 404:
        reason = (
            f"Not found (HTTP 404). Check the project endpoint and that the {subject} named in "
            f"{DEPLOYMENT_VARIABLE} exists in this project."
        )
    elif status == 400:
        reason = (
            f"The service rejected the request (HTTP 400). The {subject} named in {DEPLOYMENT_VARIABLE} may be "
            "missing, unavailable or not usable for this call."
        )
    elif status == 429:
        reason = "Rate or quota limit (HTTP 429). Wait a minute and run the script again, or ask for more quota."
    elif status is not None:
        reason = f"The service answered with HTTP {status}."
    else:
        reason = (
            f"The run stopped with an error that is not an HTTP answer from the service ({type(error).__name__}). "
            "Check your network connection and the project endpoint first."
        )
    return f"{reason}{code_text} No other model, connection or endpoint was tried."


def agent_may_exist(failure: BaseException | None) -> bool:
    """False only when the service clearly refused the create call (HTTP 400, 401, 403, 404 or 422)."""
    return getattr(failure, "status_code", None) not in (400, 401, 403, 404, 422)


def is_not_found(error: BaseException) -> bool:
    return getattr(error, "status_code", None) == 404


def cleanup_warning(agent_name: str, error: BaseException | None = None) -> str:
    detail = "the service did not confirm the deletion"
    if error is not None:
        status = getattr(error, "status_code", None)
        detail = f"HTTP {status}" if isinstance(status, int) else type(error).__name__
    return (
        f"WARNING: could not delete the disposable agent '{agent_name}' ({detail}). It may still exist. "
        f"Delete it in the Foundry portal; agents made by this extra start with '{AGENT_NAME_PREFIX}'."
    )


def report_cleanup(agent_name: str, result: Any = None, error: BaseException | None = None) -> int:
    """Print what happened when the disposable agent was deleted. Returns an exit code (0 = nothing left behind).

    `result` is what the delete call returned; `error` is the exception it raised instead.
    """
    if error is not None and is_not_found(error):
        print(f"Cleanup: agent '{agent_name}' was not found, so nothing was left behind.")
        return EXIT_OK
    if error is not None or getattr(result, "deleted", None) is not True:
        print(cleanup_warning(agent_name, error), file=sys.stderr)
        return EXIT_FAILED
    print(f"Cleanup: deleted agent '{agent_name}' and all of its versions.")
    return EXIT_OK


def describe_model(model: str | None) -> str:
    """Say in plain words how a stored model reference is resolved."""
    if not model:
        return "has no model reference (unexpected)"
    if is_connection_reference(model):
        connection, _, model_name = model.partition("/")
        return f"uses the project connection '{printable(connection, 60)}' (model '{printable(model_name, 60)}')"
    return f"uses the model deployment '{printable(model, 60)}'"


CONNECTION_NOTE = (
    f"{DEPLOYMENT_VARIABLE} looks like a project connection ('<connection-name>/<model-name>'), not a deployment "
    "name, so this script does not look it up. A real connection reference is not verified here: in our live run "
    "an invented one was read as a connection name and refused (HTTP 400). If the service refuses yours, the "
    "script stops with that answer and tries nothing else (02_model_connections.md explains connections)."
)

PORTAL_CHECK = (
    "Not in this report: the cloud, the region and the upgrade policy. Check them in the Foundry portal, and "
    "check the model's retirement date at "
    "https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule"
)


def _field(value: Any, limit: int = 80) -> str:
    return "not reported" if value in (None, "") else printable(value, limit)


def describe_deployment(name: str, details: Any = None, error: BaseException | None = None) -> str:
    """Say what your project reports about a deployment (the result of a read-only lookup) or why it could not.

    A deployment name (or an environment variable that holds one) is not a model identity, so the scripts print
    this before they send a prompt. A failed lookup never stops a run: the prompt that follows is the real test.
    It only means the model identity is UNVERIFIED, and the output says so.
    """
    if error is not None:
        status = getattr(error, "status_code", None)
        detail = f"HTTP {status}" if isinstance(status, int) else type(error).__name__
        if status == 404:
            hint = (
                f"Your project has no deployment with that name. Check {DEPLOYMENT_VARIABLE}: it is the name you "
                "gave the deployment, not the name of the model."
            )
        elif status in (401, 403):
            hint = "Your account may not be allowed to read deployments."
        else:
            hint = "The lookup did not get an answer; the prompt that follows is the real test."
        return (
            f"Deployment lookup failed ({detail}), so the model identity is UNVERIFIED: only the name you set is known. "
            f"The run goes on with that same deployment; no other deployment is tried. {hint} {PORTAL_CHECK}"
        )
    sku = getattr(details, "sku", None)
    deployment_type = _field(getattr(sku, "name", None), 40)
    capacity = getattr(sku, "capacity", None)
    if isinstance(capacity, int) and not isinstance(capacity, bool):
        deployment_type += f" (capacity {capacity})"
    capabilities = getattr(details, "capabilities", None)
    abilities = (
        ", ".join(f"{key}={value}" for key, value in sorted(capabilities.items()))
        if isinstance(capabilities, dict) and capabilities
        else None
    )
    connection = getattr(details, "connection_name", None)
    source = (
        f"the project connection '{printable(connection, 60)}'"
        if connection
        else "none (a native deployment, not reached through a connection)"
    )
    return "\n".join(
        (
            f"Deployment '{printable(name, 60)}' as your project reports it (read-only lookup):",
            f"  publisher:       {_field(getattr(details, 'model_publisher', None))}",
            f"  model:           {_field(getattr(details, 'model_name', None))}",
            f"  version:         {_field(getattr(details, 'model_version', None))}",
            f"  deployment type: {deployment_type}",
            f"  capabilities:    {_field(abilities, 160)}",
            f"  connection:      {source}",
            PORTAL_CHECK,
        )
    )


def response_problem(response: Any) -> str | None:
    """Describe why a Responses API result is not a usable answer, or return None when it is one.

    Call this only on the final response of a turn: a response that asks for a tool has no text yet.
    """
    status = getattr(response, "status", None)
    if status not in (None, "completed"):
        error = getattr(response, "error", None)
        incomplete = getattr(response, "incomplete_details", None)
        detail = getattr(error, "code", None) or getattr(incomplete, "reason", None)
        shown = f" ({detail})" if isinstance(detail, str) and re.fullmatch(r"[\w.\-]{1,60}", detail) else ""
        return f"the response status is '{status}'{shown}, not 'completed'"
    text = getattr(response, "output_text", None)
    if not isinstance(text, str) or not text.strip():
        return "the response is completed but contains no text"
    return None


def build_agent_definition(deployment: str):
    """The service-side agent definition: stored model, rubric and one declared read-only function."""
    # Imported here so the helpers above work without the Foundry SDK installed.
    from azure.ai.projects.models import FunctionTool, PromptAgentDefinition

    return PromptAgentDefinition(
        model=deployment,
        instructions=INSTRUCTIONS,
        tools=[
            FunctionTool(
                name=TOOL_NAME,
                description=TOOL_DESCRIPTION,
                parameters=LOOKUP_LESSON_SCHEMA,
                strict=False,
            )
        ],
    )


# --------------------------------------------------------------------------------------
# The labelled questions and the scorer (no model needed)
# --------------------------------------------------------------------------------------


def check_dataset(dataset: Any) -> None:
    """Raise ValueError unless `dataset` is a list of {"id", "text", "label"} items with unique ids."""
    if not isinstance(dataset, list) or not dataset:
        raise ValueError("dataset must be a non-empty list")
    seen = set()
    for item in dataset:
        if not isinstance(item, dict) or not {"id", "text", "label"} <= set(item):
            raise ValueError('every dataset item needs "id", "text" and "label"')
        if not isinstance(item["id"], str) or not item["id"] or item["id"] in seen:
            raise ValueError(f"ids must be unique, non-empty strings (problem with {item['id']!r})")
        if not isinstance(item["text"], str) or not item["text"].strip():
            raise ValueError(f"question {item['id']} has no text")
        if item["label"] not in LABELS:
            raise ValueError(f"question {item['id']} has a label that is not one of {LABELS}")
        seen.add(item["id"])


def load_dataset(limit: int | None = None, path: Path = DEFAULT_QUESTIONS) -> list[dict[str, str]]:
    """Read the labelled questions, check their shape and keep the first `limit` of them."""
    with open(path, encoding="utf-8") as handle:
        dataset = json.load(handle)
    check_dataset(dataset)
    if limit is not None:
        if limit < 1:
            raise ValueError("limit must be at least 1")
        dataset = dataset[:limit]
    return dataset


def normalise_answer(raw: Any) -> str:
    """Strip, lower-case, then take the first run of letters, so "Setup." and "**Setup**" become "setup".

    Anything that is not a string, or has no letters, becomes "".
    """
    if not isinstance(raw, str):
        return ""
    match = re.search(r"[a-z]+", raw.strip().lower())
    return match.group(0) if match else ""


def _judge(predictions: Any, dataset: list[dict[str, str]]):
    """Yield (item, raw answer, normalised answer or "invalid") for every question, in dataset order."""
    check_dataset(dataset)
    if isinstance(predictions, dict):
        unknown = set(predictions) - {item["id"] for item in dataset}
        if unknown:
            raise ValueError(f"predictions for ids that are not in the dataset: {sorted(unknown)}")
        raw_answers = [predictions.get(item["id"]) for item in dataset]  # a missing id counts as invalid
    elif isinstance(predictions, (list, tuple)):
        if len(predictions) != len(dataset):
            raise ValueError(f"got {len(predictions)} predictions for {len(dataset)} questions")
        raw_answers = list(predictions)
    else:
        raise TypeError("predictions must be a dict {id: answer} or a list in dataset order")
    for item, raw in zip(dataset, raw_answers):
        predicted = normalise_answer(raw)
        yield item, raw, predicted if predicted in LABELS else INVALID


def score_labels(predictions: Any, dataset: list[dict[str, str]]) -> dict[str, Any]:
    """Score predicted labels against the labelled dataset. Deterministic: no randomness, no I/O.

    `predictions` is a dict {question id: raw answer} or a list of raw answers in dataset order.
    Returns {"correct", "total", "invalid", "confusion"}:
      correct   answers that equal the expected label after normalising,
      total     the number of questions (the denominator, always len(dataset)),
      invalid   answers that were empty or not one of the five labels (also counted in the total),
      confusion confusion[expected][predicted] = how many questions, with every cell present.
    """
    confusion = {expected: {predicted: 0 for predicted in (*LABELS, INVALID)} for expected in LABELS}
    correct = invalid = 0
    for item, _raw, predicted in _judge(predictions, dataset):
        confusion[item["label"]][predicted] += 1
        correct += predicted == item["label"]
        invalid += predicted == INVALID
    return {"correct": correct, "total": len(dataset), "invalid": invalid, "confusion": confusion}


def review_errors(predictions: Any, dataset: list[dict[str, str]]) -> list[dict[str, str]]:
    """List the questions that were not answered correctly, with the raw answer, for manual review."""
    return [
        {"id": item["id"], "text": item["text"], "expected": item["label"], "raw": raw, "predicted": predicted}
        for item, raw, predicted in _judge(predictions, dataset)
        if predicted != item["label"]
    ]


def format_score(score: dict[str, Any]) -> str:
    """One line that always shows the denominator. It deliberately prints no percentage."""
    return (
        f"{score['correct']} of {score['total']} correct; "
        f"{score['invalid']} of {score['total']} answers were empty or not one of the five labels"
    )


def format_confusion(score: dict[str, Any]) -> str:
    """A plain-text table: one row per expected label, one column per predicted label."""
    columns = (*LABELS, INVALID)
    lines = ["expected \\ predicted".ljust(21) + "".join(column.rjust(9) for column in columns)]
    for expected in LABELS:
        row = score["confusion"][expected]
        lines.append(expected.ljust(21) + "".join(str(row[column]).rjust(9) for column in columns))
    return "\n".join(lines)


# --------------------------------------------------------------------------------------
# Latency and token usage: recorded only when the service returns them
# --------------------------------------------------------------------------------------


def _count(source: Any, *names: str) -> int | None:
    for name in names:
        value = source.get(name) if isinstance(source, dict) else getattr(source, name, None)
        if isinstance(value, int) and not isinstance(value, bool):
            return value
    return None


def tokens_from_usage(usage: Any) -> tuple[int | None, int | None]:
    """(input tokens, output tokens) from an OpenAI-style usage object or an Agent Framework usage dict.

    Returns None for a number the service did not report. Nothing is estimated.
    """
    if usage is None:
        return None, None
    return _count(usage, "input_tokens", "input_token_count"), _count(usage, "output_tokens", "output_token_count")


def summarise_calls(calls: list[dict[str, Any]]) -> dict[str, Any]:
    """Summarise [{"seconds", "input_tokens", "output_tokens"}, ...]; a token total needs every call to report it."""

    def total(key: str) -> int | None:
        values = [call.get(key) for call in calls]
        return sum(values) if values and all(value is not None for value in values) else None

    seconds = [call["seconds"] for call in calls]
    return {
        "calls": len(calls),
        "mean_seconds": sum(seconds) / len(seconds) if seconds else None,
        "input_tokens": total("input_tokens"),
        "output_tokens": total("output_tokens"),
    }


def format_summary(summary: dict[str, Any], unit: str = "calls") -> str:
    latency = "n/a" if summary["mean_seconds"] is None else f"{summary['mean_seconds']:.2f} s"
    if summary["input_tokens"] is None or summary["output_tokens"] is None:
        tokens = "not reported by the service for every call"
    else:
        tokens = f"{summary['input_tokens']} in, {summary['output_tokens']} out"
    return f"{summary['calls']} {unit}; mean latency {latency}; tokens: {tokens}"


# --------------------------------------------------------------------------------------
# The read-only lookup tool (no file or network access)
# --------------------------------------------------------------------------------------

TOOL_NAME = "lookup_lesson"
TOOL_DESCRIPTION = "Find the lesson of the AI for Beginners course that covers a topic. Read-only."


class ToolArgumentError(ValueError):
    """The model produced tool arguments that do not match the tool's schema."""


class LookupLessonArguments(BaseModel):
    """The only arguments lookup_lesson accepts: one string of 1 to 60 characters."""

    model_config = ConfigDict(extra="forbid", strict=True)

    topic: str = Field(
        min_length=1,
        max_length=MAX_TOPIC_LENGTH,
        description="A short topic, for example: perceptron",
    )

    @field_validator("topic")
    @classmethod
    def topic_has_text(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("topic must contain a character that is not whitespace")
        return value


# One definition for both jobs: the class above checks the arguments here, and its JSON schema tells the
# service (and the model) what the tool accepts. Both routes in this extra declare exactly this schema.
LOOKUP_LESSON_SCHEMA = LookupLessonArguments.model_json_schema()

# (title as written in the root README, path from the repository root, extra keywords).
# A topic matches a lesson when it contains the title or a keyword as whole words (an optional plural "s" is ignored).
LESSONS = (
    ("Course Setup", "lessons/0-course-setup/setup.md",
     ("setup", "install", "installation", "conda", "miniconda")),
    ("Setup Your Development Environment", "lessons/0-course-setup/how-to-run.md",
     ("development environment", "environment", "how to run", "codespaces", "binder")),
    ("Introduction and History of AI", "lessons/1-Intro/README.md",
     ("introduction", "history", "history of ai")),
    ("Knowledge Representation and Expert Systems", "lessons/2-Symbolic/README.md",
     ("knowledge representation", "expert system", "symbolic", "ontology", "concept graph")),
    ("Perceptron", "lessons/3-NeuralNetworks/03-Perceptron/README.md",
     ("perceptron",)),
    ("Multi-Layered Perceptron and Creating our own Framework", "lessons/3-NeuralNetworks/04-OwnFramework/README.md",
     ("multi-layered perceptron", "multilayer perceptron", "multi-layer perceptron", "own framework", "mlp")),
    ("Intro to Frameworks (PyTorch/TensorFlow) and Overfitting", "lessons/3-NeuralNetworks/05-Frameworks/README.md",
     ("framework", "pytorch", "tensorflow", "keras", "overfitting")),
    ("Intro to Computer Vision. OpenCV", "lessons/4-ComputerVision/06-IntroCV/README.md",
     ("computer vision", "opencv")),
    ("Convolutional Neural Networks", "lessons/4-ComputerVision/07-ConvNets/README.md",
     ("convolutional", "convolution", "cnn", "convnet")),
    ("Pre-trained Networks and Transfer Learning", "lessons/4-ComputerVision/08-TransferLearning/README.md",
     ("transfer learning", "pre-trained", "pretrained", "training tricks")),
    ("Autoencoders and VAEs", "lessons/4-ComputerVision/09-Autoencoders/README.md",
     ("autoencoder", "vae")),
    ("Generative Adversarial Networks & Artistic Style Transfer", "lessons/4-ComputerVision/10-GANs/README.md",
     ("generative adversarial", "adversarial", "gan", "style transfer")),
    ("Object Detection", "lessons/4-ComputerVision/11-ObjectDetection/README.md",
     ("object detection", "detection")),
    ("Semantic Segmentation. U-Net", "lessons/4-ComputerVision/12-Segmentation/README.md",
     ("semantic segmentation", "segmentation", "u-net", "unet")),
    ("Text Representation. Bow/TF-IDF", "lessons/5-NLP/13-TextRep/README.md",
     ("text representation", "bag of words", "bow", "tf-idf", "tfidf")),
    ("Semantic word embeddings. Word2Vec and GloVe", "lessons/5-NLP/14-Embeddings/README.md",
     ("embedding", "word2vec", "glove")),
    ("Language Modeling. Training your own embeddings", "lessons/5-NLP/15-LanguageModeling/README.md",
     ("language modeling", "language modelling", "language model", "own embedding")),
    ("Recurrent Neural Networks", "lessons/5-NLP/16-RNN/README.md",
     ("recurrent", "rnn")),
    ("Generative Recurrent Networks", "lessons/5-NLP/17-GenerativeNetworks/README.md",
     ("generative recurrent", "generative network")),
    ("Transformers. BERT.", "lessons/5-NLP/18-Transformers/README.md",
     ("transformer", "bert")),
    ("Named Entity Recognition", "lessons/5-NLP/19-NER/README.md",
     ("named entity", "entity recognition", "ner")),
    ("Large Language Models, Prompt Programming and Few-Shot Tasks", "lessons/5-NLP/20-LangModels/README.md",
     ("large language model", "llm", "prompt", "few-shot", "few shot")),
    ("Genetic Algorithms", "lessons/6-Other/21-GeneticAlgorithms/README.md",
     ("genetic algorithm", "genetic")),
    ("Deep Reinforcement Learning", "lessons/6-Other/22-DeepRL/README.md",
     ("reinforcement learning", "reinforcement", "deep rl")),
    ("Multi-Agent Systems", "lessons/6-Other/23-MultiagentSystems/README.md",
     ("multi-agent", "multiagent", "multi agent")),
    ("AI Ethics and Responsible AI", "lessons/7-Ethics/README.md",
     ("ethic", "responsible ai", "responsible")),
    ("Multi-Modal Networks, CLIP and VQGAN", "lessons/X-Extras/X1-MultiModal/README.md",
     ("multi-modal", "multimodal", "clip", "vqgan")),
)


def _contains_phrase(text: str, phrase: str) -> bool:
    return re.search(rf"(?<![a-z0-9]){re.escape(phrase)}s?(?![a-z0-9])", text) is not None


def lookup_lesson(topic: str) -> dict[str, str]:
    """Return {"title", "path"} for the lesson that best matches `topic`, or {"error": ...}.

    It reads only the table above, never raises, and never repeats the topic in its answer.
    """
    if not isinstance(topic, str) or not topic.strip() or len(topic) > MAX_TOPIC_LENGTH:
        return {"error": f"The topic must be a string of 1 to {MAX_TOPIC_LENGTH} characters."}
    wanted = " ".join(topic.lower().split())
    best, best_score = None, 0
    for title, path, keywords in LESSONS:
        score = sum(len(phrase) for phrase in (title.lower(), *keywords) if _contains_phrase(wanted, phrase))
        if score > best_score:  # a tie keeps the earlier lesson
            best, best_score = (title, path), score
    if best is None:
        return {"error": "No lesson found for that topic."}
    return {"title": best[0], "path": best[1]}


def parse_lookup_arguments(raw: Any) -> str:
    """Check the arguments a model produced for lookup_lesson. Return the topic or raise ToolArgumentError.

    `raw` is the JSON text the model sent (or an already parsed dict). Nothing here runs the lookup.
    """
    try:
        if isinstance(raw, (str, bytes, bytearray)):
            return LookupLessonArguments.model_validate_json(raw).topic
        return LookupLessonArguments.model_validate(raw).topic
    except (TypeError, ValueError):
        raise ToolArgumentError("the arguments do not match the tool's schema") from None


def run_tool_call(name: Any, raw_arguments: Any, lookup=lookup_lesson) -> dict[str, str]:
    """Run one tool call the model asked for. The lookup runs only when the name and arguments are valid.

    The answer never repeats the model's text, so a bad call cannot smuggle text back into the next request.
    """
    if name != TOOL_NAME:
        return {"error": "Unknown tool. Nothing was run."}
    try:
        topic = parse_lookup_arguments(raw_arguments)
    except ToolArgumentError:
        return {"error": "The tool arguments were not valid. Nothing was run."}
    return lookup(topic)


def answer_uses_result(text: Any, result: Any) -> bool:
    """True when an answer contains the lesson path that the tool returned (case-insensitive).

    The path is checked, not the title, because a one-word title such as "Perceptron" can appear in an answer
    that never used the tool.
    """
    if not isinstance(text, str) or not isinstance(result, dict) or not isinstance(result.get("path"), str):
        return False
    return result["path"].lower() in text.lower()


def printable(text: Any, limit: int = 400) -> str:
    """Model text made safe to print: control characters (such as terminal escapes) become '?' and long text is cut."""
    shown = "".join(ch if ch in "\n\t" or ch.isprintable() else "?" for ch in str(text))
    return shown if len(shown) <= limit else shown[:limit] + "..."
