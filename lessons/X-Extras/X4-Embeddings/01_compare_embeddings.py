"""Compare a bag-of-words baseline with a local embedding model on 20 made-up support questions.

Everything runs on your computer through Foundry Local. There is no account, no key and no network call
after the model is downloaded (the download needs your consent).

Run it from this folder:
    python 01_compare_embeddings.py --list
    python 01_compare_embeddings.py --alias <alias> [--consent-download] [--cache-dir <folder>]
"""

from __future__ import annotations

import argparse
import json
import platform
import sys
import time
from importlib import metadata

import embedding_tools as tools

APP_NAME = "ai-for-beginners-x4"
ALLOWED_LICENCES = ("apache-2.0", "mit")
EMBEDDING_TASK = "embeddings"
SUPPORTED_PYTHON = ((3, 11), (3, 15))  # 3.11 up to, but not including, 3.15

EXIT_OK, EXIT_FAILED, EXIT_SKIPPED = 0, 1, 2


class ModelUnavailable(Exception):
    """The model or the SDK cannot be used here. The message is safe to show to the learner."""


# --------------------------------------------------------------------------------------
# Part 1: choosing a model variant (metadata only; nothing is downloaded here)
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
    """Reasons this variant is not allowed in the lab. An empty list means it is allowed."""
    problems = []
    if licence_of(variant) not in ALLOWED_LICENCES:
        problems.append(f"its licence is {licence_of(variant) or 'unknown'}, not one of {', '.join(ALLOWED_LICENCES)}")
    if task_of(variant) != EMBEDDING_TASK:
        problems.append(f"its task is {task_of(variant) or 'unknown'}, not {EMBEDDING_TASK}")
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
# Part 2: the Foundry Local adapter (the only code that needs the SDK)
# --------------------------------------------------------------------------------------


class LocalEmbedder:
    """Start Foundry Local in this process, pick a CPU variant of an alias and turn texts into vectors."""

    def __init__(self, alias, cache_dir=None, app_name=APP_NAME):
        self.alias = alias
        self.cache_dir = cache_dir
        self.app_name = app_name
        self._sdk = None
        self._manager = None
        self._variant = None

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
        return self._describe(variant, self.alias)

    def list_cpu_models(self):
        """Describe every catalogue entry that has an allowed CPU embedding variant, smallest first (read-only)."""
        self._start_sdk()
        rows = []
        for model in self._manager.catalog.list_models():
            variant = choose_variant(model)
            if variant is not None and not admission_problems(variant):
                rows.append(self._describe(variant, model.alias))
        return sorted(rows, key=lambda row: (row["size_mb"] or 0, row["alias"]))

    @staticmethod
    def _describe(variant, alias):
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
        }

    @property
    def is_cached(self):
        return self._variant.is_cached

    def download(self, progress=None):
        """Download the chosen variant. Only call this after the learner has agreed to the download."""
        self._variant.download(progress)  # progress(percent) is called with a number from 0 to 100

    def load(self):
        """Load the model into memory. Refuses to run when the model is not downloaded."""
        if not self.is_cached:
            raise ModelUnavailable("the model is not downloaded yet, and this lab only downloads with your consent")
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

    def embed(self, texts):
        """Return one vector (a list of floats) per text, in the same order. Each call uses a fresh session."""
        sdk = self._sdk
        if not texts:
            raise ValueError("there is nothing to embed")
        with sdk.EmbeddingsSession(self._variant) as session:
            request = sdk.Request()
            for text in texts:
                request.add_item(sdk.TextItem(text))
            with request, session.process_request(request) as response:
                # Copy the numbers out inside this block: the response only lives until the block ends.
                vectors = [
                    tools.decode_float32(item.shape, item.data) for item in response if isinstance(item, sdk.TensorItem)
                ]
        if len(vectors) != len(texts):
            raise RuntimeError(f"the model returned {len(vectors)} vectors for {len(texts)} texts")
        return vectors


# --------------------------------------------------------------------------------------
# Part 3: messages, the run and the command line
# --------------------------------------------------------------------------------------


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
    """A progress callback for `LocalEmbedder.download` that prints one line per 10 percent."""
    shown = {"step": -1}

    def show(percent):
        step = int(percent // 10)
        if step != shown["step"]:
            shown["step"] = step
            print(f"  downloaded {min(percent, 100):.0f}%", flush=True)

    return show


def build_parser():
    parser = argparse.ArgumentParser(description="Compare bag of words with a local embedding model.")
    parser.add_argument("--alias", help="Foundry Local embedding model alias to use (see --list); there is no default")
    parser.add_argument("--list", action="store_true", help="list embedding models this lab can use, then stop")
    parser.add_argument("--cache-dir", help="folder with your downloaded models (omit to use the SDK default)")
    parser.add_argument("--consent-download", action="store_true",
                        help="agree to download the model if it is not downloaded yet")
    parser.add_argument("--questions", default=str(tools.DEFAULT_QUESTIONS), help="labelled questions JSON file")
    parser.add_argument("--pairs", default=str(tools.DEFAULT_PAIRS), help="sentence pairs JSON file")
    parser.add_argument("--limit", type=int, help="only use the first N questions (the score then uses N as the total)")
    parser.add_argument("--results-json", help="write the scores and timings to this JSON file (no vectors)")
    return parser


def _print_card(card):
    print("== Model ==")
    for key in ("alias", "variant", "task", "device", "execution_provider", "size_mb", "licence", "publisher", "cached"):
        print(f"  {key}: {card[key]}")


def run_list(embedder):
    rows = embedder.list_cpu_models()
    print(f"{len(rows)} embedding models have a CPU variant with licence {' or '.join(ALLOWED_LICENCES)} (smallest first):")
    for row in rows:
        print(f"  {row['alias']:<30} {str(row['size_mb']):>6} MB  downloaded={'yes' if row['cached'] else 'no'}")
    return EXIT_OK


def run_lab(embedder, args):
    dataset = tools.load_dataset(args.questions)
    if args.limit:
        dataset = dataset[: args.limit]
    if len(dataset) < 2:
        raise ValueError("the nearest-neighbour step needs at least 2 questions")
    pairs = tools.load_pairs(args.pairs)
    record = {"python": platform.python_version(), "platform": platform.platform(), "sdk": sdk_version(),
              "alias": args.alias}

    card = embedder.start()
    record["model"] = card
    _print_card(card)

    if not embedder.is_cached:
        if not args.consent_download:
            print(consent_message(card, args.cache_dir))
            return EXIT_SKIPPED
        print("You agreed to the download with --consent-download. Downloading ...")
        embedder.download(progress_printer())
    started = time.perf_counter()
    embedder.load()
    record["load_seconds"] = round(time.perf_counter() - started, 2)

    question_texts = [item["text"] for item in dataset]
    pair_texts = [text for pair in pairs for text in (pair["a"], pair["b"])]

    print(f"\n== Embedding {len(question_texts)} questions and {len(pair_texts)} pair sentences ==")
    started = time.perf_counter()
    question_vectors = embedder.embed(question_texts)
    pair_vectors = embedder.embed(pair_texts)
    record["embed_seconds"] = round(time.perf_counter() - started, 2)
    dimensions = len(question_vectors[0])
    print(f"  {len(question_vectors) + len(pair_vectors)} vectors of {dimensions} numbers each, "
          f"{record['embed_seconds']} s in total")
    record["dimensions"] = dimensions

    # The baseline sees the same texts; its vocabulary is built from the questions and the pair sentences together.
    bow_vectors = tools.bag_of_words_vectors(question_texts + pair_texts)
    bow_questions, bow_pairs = bow_vectors[: len(question_texts)], bow_vectors[len(question_texts):]
    print(f"  bag of words: a vocabulary of {len(bow_questions[0])} words, so vectors of {len(bow_questions[0])} counts")

    scores = {
        "bag_of_words": tools.leave_one_out(bow_questions, dataset),
        "embedding": tools.leave_one_out(question_vectors, dataset),
    }
    print("\n== Nearest neighbour, leave one out ==")
    print("  (for each question: the most similar OTHER question, and whether its gold label matches)")
    print("Bag of words:")
    print(tools.format_neighbours(scores["bag_of_words"]))
    print("Embedding:")
    print(tools.format_neighbours(scores["embedding"]))
    print(f"\nScore, bag of words: {tools.format_score(scores['bag_of_words'])}")
    print(f"Score, embedding:    {tools.format_score(scores['embedding'])}")

    print("\n== Sentence pairs (cosine similarity, higher means more alike) ==")
    pair_rows = tools.score_pairs(pairs, pair_vectors, bow_pairs)
    print(tools.format_pairs_table(pair_rows))

    print("\n== Questions to review by hand ==")
    errors = {name: tools.review_errors(score, dataset) for name, score in scores.items()}
    print(tools.format_errors(errors["bag_of_words"], "bag of words"))
    print(tools.format_errors(errors["embedding"], "embedding"))
    print("\nThis is one run on a tiny set of questions. It does not show which method is better.")

    record.update(scores=scores, pairs=pair_rows, errors=errors)
    if args.results_json:
        with open(args.results_json, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(record, handle, indent=2, ensure_ascii=False)
            handle.write("\n")
    return EXIT_OK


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
    embedder = LocalEmbedder(args.alias or "", cache_dir=args.cache_dir)
    try:
        return run_list(embedder) if args.list else run_lab(embedder, args)
    except ModelUnavailable as problem:
        print(f"SKIPPED: {problem}")
        return EXIT_SKIPPED
    except Exception as error:  # noqa: BLE001 - show any other failure plainly instead of a long traceback
        print(f"FAILED: {type(error).__name__}: {error}")
        return EXIT_FAILED
    finally:
        embedder.close()


if __name__ == "__main__":
    sys.exit(main())
