"""Label course-support questions with a small local model, using Foundry Local.

This is the helper code for the optional lesson X2-FoundryLocal. Everything the lesson
needs for scoring and for the lookup tool is plain Python that runs without any model.
Only the `FoundryLocalModel` class talks to the Foundry Local SDK, and it imports the
SDK when you start it, so the unit tests in `tests/test_scorer.py` run without it.

Run it from this folder (use `--list` first to see the models on your machine):

    python foundry_local_labeller.py --list
    python foundry_local_labeller.py --alias <alias> [--cache-dir <folder>]

The script never downloads a model unless you add `--consent-download`.

Exit codes: 0 finished, 1 failed, 2 skipped (for example: alias missing or model not
downloaded and no consent given).
"""

from __future__ import annotations

import argparse
import json
import platform
import re
import statistics
import sys
import time
from dataclasses import asdict, dataclass
from importlib import metadata
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_QUESTIONS = HERE / "support_questions.json"

# The five labels every question must get, and the extra column used for answers that are not a label.
LABELS = ("setup", "notebook", "concept", "ethics", "other")
INVALID = "invalid"

APP_NAME = "ai-for-beginners-x2"
ALLOWED_LICENCES = ("apache-2.0", "mit")
CHAT_TASKS = ("chat-completion", "coding")  # text-in, text-out models; speech and embedding models cannot chat
MAX_TOPIC_LENGTH = 60
SUPPORTED_PYTHON = ((3, 11), (3, 15))  # 3.11 up to, but not including, 3.15

EXIT_OK, EXIT_FAILED, EXIT_SKIPPED = 0, 1, 2

SYSTEM_PROMPT = """You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else."""

CHAT_PROMPT = "Explain what a perceptron is in one sentence."
TOOL_QUESTION = "Which lesson in the course covers the perceptron? Use the tool to find it."


class ModelUnavailable(Exception):
    """The lesson cannot run on this machine (no SDK, alias missing, not downloaded). A skip, not a bug."""


class ToolArgumentError(ValueError):
    """The model produced tool arguments that do not match the tool's schema."""


# --------------------------------------------------------------------------------------
# Part 1: the labelled questions and the scorer (no model needed)
# --------------------------------------------------------------------------------------


def check_dataset(dataset):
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


def load_dataset(path=DEFAULT_QUESTIONS):
    """Read the labelled questions from a JSON file and check their shape."""
    with open(path, encoding="utf-8") as handle:
        dataset = json.load(handle)
    check_dataset(dataset)
    return dataset


def normalise_answer(raw):
    """Turn a raw model answer into a comparable label.

    Strip, lower-case, then take the first run of letters, so "Setup." and "**Setup**" both
    become "setup". Anything with no letters, or that is not a string, becomes "".
    """
    if not isinstance(raw, str):
        return ""
    match = re.search(r"[a-z]+", raw.strip().lower())
    return match.group(0) if match else ""


def _judge(predictions, dataset):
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


def score_labels(predictions, dataset):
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
        if predicted == item["label"]:
            correct += 1
        if predicted == INVALID:
            invalid += 1
    return {"correct": correct, "total": len(dataset), "invalid": invalid, "confusion": confusion}


def review_errors(predictions, dataset):
    """List the questions that were not answered correctly, with the raw answer, for manual review."""
    return [
        {"id": item["id"], "text": item["text"], "expected": item["label"], "raw": raw, "predicted": predicted}
        for item, raw, predicted in _judge(predictions, dataset)
        if predicted != item["label"]
    ]


def format_score(score):
    """One line that always shows the denominator. It deliberately prints no percentage."""
    return (
        f"{score['correct']} of {score['total']} correct; "
        f"{score['invalid']} of {score['total']} answers were empty or not one of the five labels"
    )


def format_confusion(score):
    """A plain-text table: one row per expected label, one column per predicted label."""
    columns = (*LABELS, INVALID)
    lines = ["expected \\ predicted".ljust(21) + "".join(column.rjust(9) for column in columns)]
    for expected in LABELS:
        row = score["confusion"][expected]
        lines.append(expected.ljust(21) + "".join(str(row[column]).rjust(9) for column in columns))
    return "\n".join(lines)


# --------------------------------------------------------------------------------------
# Part 2: the read-only lookup tool (no model needed, no file or network access)
# --------------------------------------------------------------------------------------

# (title as written in the course README, path from the repository root, extra keywords).
# A topic matches a lesson when it contains one of the keywords as whole words; a trailing "s" is ignored.
LESSONS = (
    ("Course Setup", "lessons/0-course-setup/setup.md",
     ("course setup", "setup", "install", "installation", "conda", "miniconda")),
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
     ("computer vision", "opencv", "intro to computer vision")),
    ("Convolutional Neural Networks", "lessons/4-ComputerVision/07-ConvNets/README.md",
     ("convolutional", "convolution", "cnn", "convnet", "cnn architecture")),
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

TOOL_NAME = "lookup_lesson"
TOOL_DESCRIPTION = "Find the lesson of the AI for Beginners course that covers a topic. Read-only."
TOOL_SCHEMA = {
    "type": "object",
    "properties": {"topic": {"type": "string", "description": "A short topic, for example: perceptron"}},
    "required": ["topic"],
    "additionalProperties": False,
}


def _contains_phrase(text, phrase):
    """True when `phrase` appears in `text` as whole words (an optional plural "s" is allowed)."""
    return re.search(rf"(?<![a-z0-9]){re.escape(phrase)}s?(?![a-z0-9])", text) is not None


def lookup_lesson(topic):
    """Return {"title", "path"} for the lesson that best matches `topic`, or {"error": ...}.

    Reads only the in-file table above. It never raises: a topic that is not a string of 1 to 60
    characters gets an error result instead.
    """
    if not isinstance(topic, str) or not 1 <= len(topic) <= MAX_TOPIC_LENGTH or not topic.strip():
        return {"error": f"topic must be a string of 1 to {MAX_TOPIC_LENGTH} characters"}
    wanted = " ".join(topic.lower().split())
    best, best_score = None, 0
    for title, path, keywords in LESSONS:
        score = 1000 if wanted == title.lower() else 0  # an exact title always wins
        score += sum(len(keyword) for keyword in keywords if _contains_phrase(wanted, keyword))
        if score > best_score:  # only a strictly better score replaces it, so ties keep the earlier lesson
            best, best_score = (title, path), score
    if best is None:
        return {"error": "no lesson found for that topic"}
    return {"title": best[0], "path": best[1]}


def parse_tool_arguments(raw):
    """Check the arguments the model produced. Return {"topic": ...} or raise ToolArgumentError."""
    if isinstance(raw, dict):
        arguments = raw
    else:
        try:
            arguments = json.loads(raw)
        except (TypeError, ValueError):
            raise ToolArgumentError("arguments are not valid JSON") from None
    if not isinstance(arguments, dict) or set(arguments) != {"topic"}:
        raise ToolArgumentError('arguments must be an object with exactly one key, "topic"')
    topic = arguments["topic"]
    if not isinstance(topic, str) or not 1 <= len(topic) <= MAX_TOPIC_LENGTH or not topic.strip():
        raise ToolArgumentError(f"topic must be a string of 1 to {MAX_TOPIC_LENGTH} characters")
    return {"topic": topic}


def run_tool_call(name, arguments_json):
    """Run one tool call the model asked for. The lookup only runs when the name and arguments are valid."""
    if name != TOOL_NAME:
        return {"error": f"unknown tool: {str(name)[:40]!r}"}
    try:
        arguments = parse_tool_arguments(arguments_json)
    except ToolArgumentError as problem:
        return {"error": f"bad arguments: {problem}"}
    return lookup_lesson(arguments["topic"])


def answer_uses_result(text, result):
    """True when the answer mentions the lesson folder or path that the tool returned (case-insensitive)."""
    if not isinstance(text, str) or not isinstance(result, dict) or "path" not in result:
        return False
    parts = result["path"].lower().split("/")
    markers = {result["path"].lower(), parts[-2] if len(parts) > 1 else parts[-1]}
    return any(marker in text.lower() for marker in markers)


# --------------------------------------------------------------------------------------
# Part 3: choosing a model variant (metadata only; nothing is downloaded here)
# --------------------------------------------------------------------------------------


def device_name(variant):
    """The device a model variant runs on, upper-case ("CPU", "GPU", "NPU"), or "" when unknown."""
    runtime = getattr(variant.info, "runtime", None)
    device = getattr(runtime, "device_type", None)
    return str(getattr(device, "value", device) or "").upper()


def licence_of(variant):
    return str(getattr(variant.info, "license", "") or "").strip().lower()


def size_mb(variant):
    return getattr(variant.info, "file_size_mb", None)


def task_of(variant):
    return getattr(variant.info, "task", None)


def choose_variant(model):
    """Pick the CPU variant of a catalogue entry: one that is already downloaded, then the smallest."""
    cpu_variants = [variant for variant in model.variants if device_name(variant) == "CPU"]
    if not cpu_variants:
        return None
    return min(cpu_variants, key=lambda variant: (not variant.is_cached, size_mb(variant) or 0, variant.id))


def admission_problems(variant):
    """Reasons this variant is not allowed in the lesson. An empty list means it is allowed."""
    problems = []
    if licence_of(variant) not in ALLOWED_LICENCES:
        problems.append(f"its licence is {licence_of(variant) or 'unknown'}, not one of {', '.join(ALLOWED_LICENCES)}")
    if task_of(variant) not in CHAT_TASKS:
        problems.append(f"its task is {task_of(variant) or 'unknown'}, not one of {', '.join(CHAT_TASKS)}")
    return problems


def python_problem(version_info=None):
    """None when this Python version is supported by the pinned SDK, otherwise a message."""
    version_info = version_info or sys.version_info
    if not SUPPORTED_PYTHON[0] <= tuple(version_info[:2]) < SUPPORTED_PYTHON[1]:
        return (
            f"Python {version_info[0]}.{version_info[1]} is not supported by the pinned SDK "
            "(it needs Python 3.11 to 3.14)."
        )
    return None


# --------------------------------------------------------------------------------------
# Part 4: the Foundry Local adapter (the only code that needs the SDK)
# --------------------------------------------------------------------------------------


@dataclass
class Completion:
    """One answer from the model, plus what the SDK reported about it (None when not reported)."""

    text: str
    seconds: float
    prompt_tokens: int | None = None
    completion_tokens: int | None = None
    finish_reason: str | None = None


class FoundryLocalModel:
    """Start Foundry Local in this process, pick a CPU variant of an alias, chat and call a tool."""

    def __init__(self, alias, cache_dir=None, app_name=APP_NAME):
        self.alias = alias
        self.cache_dir = cache_dir
        self.app_name = app_name
        self._sdk = None
        self._manager = None
        self._variant = None

    # -- starting ------------------------------------------------------------------

    def _start_sdk(self):
        """Import the SDK and start (or reuse) its manager. Nothing is downloaded or loaded."""
        problem = python_problem()
        if problem:
            raise ModelUnavailable(problem)
        try:
            import foundry_local_sdk as sdk
        except ImportError as error:
            raise ModelUnavailable("foundry-local-sdk is not installed. Run: pip install -r requirements.txt") from error
        self._sdk = sdk
        if sdk.FoundryLocalManager.instance is None:
            configuration = sdk.Configuration(
                app_name=self.app_name,
                model_cache_dir=self.cache_dir,  # None means the SDK's own default cache
                disable_nonessential_telemetry=True,
            )
            sdk.FoundryLocalManager.initialize(configuration)
        self._manager = sdk.FoundryLocalManager.instance

    def start(self):
        """Resolve the alias against the live catalogue and return a description of the chosen variant."""
        self._start_sdk()
        model = self._manager.catalog.get_model(self.alias)
        if model is None:
            raise ModelUnavailable(f"alias {self.alias!r} is not in the live catalogue (try --list)")
        variant = choose_variant(model)
        if variant is None:
            raise ModelUnavailable(f"alias {self.alias!r} has no CPU variant")
        problems = admission_problems(variant)
        if problems:
            raise ModelUnavailable(f"alias {self.alias!r} is not allowed here: {'; '.join(problems)}")
        self._variant = variant
        return self.describe()

    def list_cpu_models(self):
        """Describe every catalogue entry that has an allowed CPU chat variant, smallest first (read-only)."""
        self._start_sdk()
        rows = []
        for model in self._manager.catalog.list_models():
            variant = choose_variant(model)
            if variant is not None and not admission_problems(variant):
                rows.append(self._describe(variant, model.alias))
        return sorted(rows, key=lambda row: (row["size_mb"] or 0, row["alias"]))

    def _describe(self, variant, alias):
        runtime = getattr(variant.info, "runtime", None)
        return {
            "alias": alias,
            "variant": variant.id,
            "task": task_of(variant),
            "device": device_name(variant),
            "execution_provider": getattr(runtime, "execution_provider", None),
            "size_mb": size_mb(variant),
            "licence": licence_of(variant),
            "publisher": getattr(variant.info, "publisher", None),
            "cached": variant.is_cached,
            "supports_tool_calling": variant.supports_tool_calling,
        }

    def describe(self):
        return self._describe(self._variant, self.alias)

    # -- downloading and loading (always explicit) -----------------------------------

    @property
    def is_cached(self):
        return self._variant.is_cached

    def download(self, progress=None):
        """Download the chosen variant. Only call this after the learner has agreed to the download."""
        self._variant.download(progress)  # progress(percent) is called with a number from 0 to 100

    def load(self):
        """Load the model into memory. Refuses to run when the model is not downloaded."""
        if not self.is_cached:
            raise ModelUnavailable("the model is not downloaded yet, and this lesson only downloads with your consent")
        self._variant.load()

    def close(self):
        """Unload the model and shut the SDK down. Safe to call more than once."""
        variant, manager = self._variant, self._manager
        self._variant = self._manager = None
        if variant is not None and variant.is_loaded:
            variant.unload()
        if manager is not None:
            manager.close()

    def __enter__(self):
        return self

    def __exit__(self, *_):
        self.close()

    # -- chatting --------------------------------------------------------------------

    def _nested_items(self, items):
        """Yield every item of a response, including the parts inside each message."""
        for item in items:
            yield item
            if isinstance(item, self._sdk.MessageItem):
                yield from self._nested_items(item.parts)

    def _text_of(self, items):
        """Join the plain answer text of a response (reasoning parts are left out)."""
        sdk = self._sdk
        return "".join(
            item.text
            for item in self._nested_items(items)
            if isinstance(item, sdk.TextItem) and getattr(item, "type", None) == sdk.TextItemType.DEFAULT
        ).strip()

    def _options(self, max_output_tokens, tool_choice=None):
        sdk = self._sdk
        search = sdk.SearchOptions(temperature=0.0, max_output_tokens=max_output_tokens)  # temperature 0: repeatable
        if tool_choice is None:
            return sdk.RequestOptions(search=search)
        return sdk.RequestOptions(search=search, tool_choice=tool_choice)

    def complete(self, system, user, max_output_tokens=16):
        """Ask one question and return a Completion. Each call uses a fresh chat session, so no history leaks."""
        sdk = self._sdk
        started = time.perf_counter()
        with sdk.ChatSession(self._variant) as session:
            session.set_options(self._options(max_output_tokens))
            request = sdk.Request()
            if system:
                request.add_item(sdk.MessageItem.system(system))
            request.add_item(sdk.MessageItem.user(user))
            with request, session.process_request(request) as response:
                # Read everything inside this block: the response only lives until the block ends.
                text = self._text_of(response)
                usage = response.get_usage()
                finish = response.finish_reason
        return Completion(
            text=text,
            seconds=time.perf_counter() - started,
            prompt_tokens=getattr(usage, "prompt_tokens", None),
            completion_tokens=getattr(usage, "completion_tokens", None),
            finish_reason=finish.name.lower() if hasattr(finish, "name") else None,
        )

    def ask_with_tool(self, question, max_output_tokens=200):
        """Run the tool round trip once and return what happened at each step.

        Step 1: the model must call the tool (we force that, so the demo always shows the call).
        Step 2: we check the arguments, run the lookup ourselves, and send the result back.
        Step 3: the model writes the final answer. Only the first tool call is answered.
        """
        sdk = self._sdk
        if self._variant.supports_tool_calling is False:
            raise ModelUnavailable("the model's metadata says it does not support tool calling")
        outcome = {"question": question, "tool_call": None, "tool_result": None, "final_text": "", "steps": []}
        with sdk.ChatSession(self._variant) as session:
            session.add_tool_definition(
                name=TOOL_NAME, description=TOOL_DESCRIPTION, json_schema=json.dumps(TOOL_SCHEMA)
            )
            started = time.perf_counter()
            first = sdk.Request().add_item(sdk.MessageItem.user(question))
            first.set_options(self._options(max_output_tokens, sdk.ToolChoice.REQUIRED))
            call = None
            with first, session.process_request(first) as response:
                for item in self._nested_items(response):
                    if isinstance(item, sdk.ToolCallItem):
                        arguments = item.arguments if isinstance(item.arguments, str) else json.dumps(item.arguments)
                        call = {"call_id": item.call_id, "name": item.name, "arguments": arguments}
                        break
                outcome["steps"].append(self._step("tool_call", started, response))
            if call is None:
                return outcome
            outcome["tool_call"] = {"name": call["name"], "arguments": call["arguments"]}
            outcome["tool_result"] = run_tool_call(call["name"], call["arguments"])

            started = time.perf_counter()
            follow_up = sdk.Request().add_item(
                sdk.ToolResultItem(call_id=call["call_id"], result=json.dumps(outcome["tool_result"]))
            )
            follow_up.set_options(self._options(max_output_tokens, sdk.ToolChoice.NONE))
            with follow_up, session.process_request(follow_up) as final_response:
                outcome["final_text"] = self._text_of(final_response)
                outcome["steps"].append(self._step("final_answer", started, final_response))
        return outcome

    @staticmethod
    def _step(name, started, response):
        usage = response.get_usage()
        return {
            "step": name,
            "seconds": time.perf_counter() - started,
            "prompt_tokens": getattr(usage, "prompt_tokens", None),
            "completion_tokens": getattr(usage, "completion_tokens", None),
        }


# --------------------------------------------------------------------------------------
# Part 5: the labelling loop and the report (works with any object that has `complete`)
# --------------------------------------------------------------------------------------


def build_user_message(question):
    return f"Question: {question}\nLabel:"


def label_questions(model, dataset, system_prompt=SYSTEM_PROMPT, max_output_tokens=16, on_result=None):
    """Ask `model` for a label for every question. Returns {"answers": {id: raw}, "calls": [...]}."""
    answers, calls = {}, []
    for item in dataset:
        completion = model.complete(system_prompt, build_user_message(item["text"]), max_output_tokens)
        answers[item["id"]] = completion.text
        call = {
            "id": item["id"],
            "raw": completion.text,
            "seconds": completion.seconds,
            "prompt_tokens": completion.prompt_tokens,
            "completion_tokens": completion.completion_tokens,
            "finish_reason": completion.finish_reason,
        }
        calls.append(call)
        if on_result:
            on_result(item, call)
    return {"answers": answers, "calls": calls}


def summarise_calls(calls):
    """Latency in seconds, plus token totals only when every call reported them."""
    seconds = [call["seconds"] for call in calls]
    summary = {
        "calls": len(calls),
        "total_seconds": round(sum(seconds), 2),
        "median_seconds": round(statistics.median(seconds), 2) if seconds else None,
        "max_seconds": round(max(seconds), 2) if seconds else None,
    }
    for key in ("prompt_tokens", "completion_tokens"):
        values = [call[key] for call in calls]
        summary[key] = sum(values) if values and all(value is not None for value in values) else None
    return summary


def format_summary(summary):
    tokens = "tokens not reported"
    if summary["prompt_tokens"] is not None and summary["completion_tokens"] is not None:
        tokens = f"{summary['prompt_tokens']} prompt + {summary['completion_tokens']} completion tokens"
    return (
        f"{summary['calls']} calls, {summary['total_seconds']} s in total "
        f"(median {summary['median_seconds']} s, slowest {summary['max_seconds']} s); {tokens}"
    )


def sdk_version():
    try:
        return metadata.version("foundry-local-sdk")
    except metadata.PackageNotFoundError:
        return "not installed"


def download_facts(card, cache_dir):
    """What a download would involve, in plain text. Reading it downloads nothing."""
    size = f"{card['size_mb']} MB" if card["size_mb"] else "an unknown size"
    where = "the cache folder you chose" if cache_dir else "the SDK's default model cache folder"
    return (
        f"  alias:    {card['alias']}\n"
        f"  variant:  {card['variant']}\n"
        f"  device:   {card['device']}\n"
        f"  download: {size}\n"
        f"  licence:  {card['licence']}\n"
        f"  stored in: {where}"
    )


def consent_message(card, cache_dir):
    return (
        "This model is not downloaded yet.\n"
        f"{download_facts(card, cache_dir)}\n"
        "Nothing has been downloaded. To agree to the download, run again with --consent-download."
    )


def progress_printer():
    """A progress callback for `FoundryLocalModel.download` that prints one line per 10 percent."""
    shown = {"step": -1}

    def show(percent):
        step = int(percent // 10)
        if step != shown["step"]:
            shown["step"] = step
            print(f"  downloaded {min(percent, 100):.0f}%", flush=True)

    return show


def build_parser():
    parser = argparse.ArgumentParser(description="Label support questions with a small local model.")
    parser.add_argument("--alias", help="Foundry Local model alias to use (see --list); there is no default")
    parser.add_argument("--list", action="store_true", help="list models that this lesson can use, then stop")
    parser.add_argument("--cache-dir", help="folder with your downloaded models (omit to use the SDK default)")
    parser.add_argument("--consent-download", action="store_true",
                        help="agree to download the model if it is not downloaded yet")
    parser.add_argument("--questions", default=str(DEFAULT_QUESTIONS), help="labelled questions JSON file")
    parser.add_argument("--system-prompt-file", help="text file with your own system prompt (omit to use the built-in one)")
    parser.add_argument("--limit", type=int, help="only use the first N questions (the score then uses N as the total)")
    parser.add_argument("--skip-tool", action="store_true", help="skip the tool round trip")
    parser.add_argument("--results-json", help="write the raw answers, timings and score to this JSON file")
    return parser


def _print_card(card):
    print("== Model ==")
    for key in ("alias", "variant", "task", "device", "execution_provider", "size_mb", "licence", "publisher", "cached",
                "supports_tool_calling"):
        print(f"  {key}: {card[key]}")


def run_list(model):
    rows = model.list_cpu_models()
    print(f"{len(rows)} chat models have a CPU variant with licence {' or '.join(ALLOWED_LICENCES)} (smallest first):")
    for row in rows:
        tools = {True: "yes", False: "no", None: "unknown"}.get(row["supports_tool_calling"], "unknown")
        print(f"  {row['alias']:<30} {str(row['size_mb']):>6} MB  downloaded={'yes' if row['cached'] else 'no':<3}  tool calling={tools}")
    return EXIT_OK


def load_system_prompt(path=None):
    """The built-in system prompt, or the text of the file you pass (it must not be empty)."""
    if not path:
        return SYSTEM_PROMPT
    prompt = Path(path).read_text(encoding="utf-8").strip()
    if not prompt:
        raise ValueError("the system prompt file is empty")
    return prompt


def run_lesson(model, args):
    dataset = load_dataset(args.questions)
    if args.limit:
        dataset = dataset[: args.limit]
    system_prompt = load_system_prompt(args.system_prompt_file)
    record = {
        "python": platform.python_version(),
        "platform": platform.platform(),
        "sdk": sdk_version(),
        "alias": args.alias,
        "system_prompt": system_prompt,
    }
    print(f"System prompt: {'built-in' if not args.system_prompt_file else 'from ' + Path(args.system_prompt_file).name}")
    card = model.start()
    record["model"] = card
    _print_card(card)

    if not model.is_cached:
        if not args.consent_download:
            print(consent_message(card, args.cache_dir))
            return EXIT_SKIPPED
        print("You agreed to the download with --consent-download. Downloading ...")
        model.download(progress_printer())
    model.load()

    print("\n== One chat completion ==")
    chat = model.complete(None, CHAT_PROMPT, max_output_tokens=80)
    print(f"  prompt: {CHAT_PROMPT}")
    print(f"  answer: {chat.text!r}")
    print(f"  {chat.seconds:.2f} s, tokens: {chat.prompt_tokens} prompt + {chat.completion_tokens} completion, "
          f"finish: {chat.finish_reason}")
    record["chat"] = asdict(chat)
    if not chat.text:
        print("FAILED: the chat answer was empty")
        return EXIT_FAILED

    print(f"\n== Labelling {len(dataset)} questions ==")

    def show(item, call):
        print(f"  {item['id']} expected={item['label']:<8} raw={call['raw']!r:<14} {call['seconds']:.2f} s")

    run = label_questions(model, dataset, system_prompt=system_prompt, on_result=show)
    score = score_labels(run["answers"], dataset)
    summary = summarise_calls(run["calls"])
    print(f"\nScore: {format_score(score)}")
    print(format_confusion(score))
    print(f"Timing: {format_summary(summary)}")
    errors = review_errors(run["answers"], dataset)
    print(f"\nQuestions to review by hand ({len(errors)} of {score['total']}):")
    for error in errors:
        print(f"  {error['id']} expected={error['expected']} got={error['predicted']} raw={error['raw']!r}")
        print(f"      {error['text']}")
    record.update(calls=run["calls"], score=score, timing=summary, errors=errors)

    status = EXIT_OK
    if not args.skip_tool:
        print("\n== Tool round trip ==")
        try:
            tool = model.ask_with_tool(TOOL_QUESTION)
        except ModelUnavailable as problem:
            print(f"  skipped: {problem}")
        else:
            record["tool"] = tool
            used = answer_uses_result(tool["final_text"], tool["tool_result"])
            print(f"  question:    {TOOL_QUESTION}")
            print(f"  tool call:   {tool['tool_call']}")
            print(f"  tool result: {tool['tool_result']}")
            print(f"  final text:  {tool['final_text']!r}")
            for step in tool["steps"]:
                print(f"  {step['step']}: {step['seconds']:.2f} s, tokens: "
                      f"{step['prompt_tokens']} prompt + {step['completion_tokens']} completion")
            print(f"  answer mentions the lesson folder or path from the tool result: {used}")
            record["tool"]["answer_uses_result"] = used
            if tool["tool_call"] is None or "error" in (tool["tool_result"] or {}) or not tool["final_text"]:
                print("FAILED: the tool round trip did not complete")
                status = EXIT_FAILED
    if args.results_json:
        with open(args.results_json, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(record, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
    return status


def main(argv=None):
    parser = build_parser()
    args = parser.parse_args(argv)
    if not args.list and not args.alias:
        parser.error("--alias is required (run with --list to see the aliases you can use)")
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be 1 or more")
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(errors="replace")
    print(f"Python {platform.python_version()}, foundry-local-sdk {sdk_version()}")
    model = FoundryLocalModel(args.alias or "", cache_dir=args.cache_dir)
    try:
        return run_list(model) if args.list else run_lesson(model, args)
    except ModelUnavailable as problem:
        print(f"SKIPPED: {problem}")
        return EXIT_SKIPPED
    except Exception as error:  # noqa: BLE001 - show any other failure plainly instead of a long traceback
        print(f"FAILED: {type(error).__name__}: {error}")
        return EXIT_FAILED
    finally:
        model.close()


if __name__ == "__main__":
    sys.exit(main())
