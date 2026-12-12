"""Offline tests for the lab script, using a fake Foundry Local SDK. No model, no SDK and no network are needed.

Run them from the lab folder:

    python -m unittest discover -s tests -v
"""

import contextlib
import importlib.util
import io
import json
import struct
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

spec = importlib.util.spec_from_file_location("compare_embeddings", LAB / "01_compare_embeddings.py")
lab = importlib.util.module_from_spec(spec)
spec.loader.exec_module(lab)

DIMENSIONS = 16


def fake_vector(text):
    """A made-up embedding: hashed word counts, so texts that share words point the same way."""
    vector = [0.0] * DIMENSIONS
    for word in text.lower().split():
        vector[sum(map(ord, word)) % DIMENSIONS] += 1.0
    return vector


class FakeTextItem:
    def __init__(self, text):
        self.text = text


class FakeTensorItem:
    def __init__(self, vector):
        self.shape = [len(vector)]
        self.data = struct.pack(f"<{len(vector)}f", *vector)


class FakeRequest:
    def __init__(self):
        self.items = []

    def add_item(self, item):
        self.items.append(item)
        return self

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False


class FakeResponse:
    def __init__(self, items):
        self._items = items

    def __iter__(self):
        return iter(self._items)

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False


class FakeSession:
    drop_last = False  # set True to make the fake model return one vector too few

    def __init__(self, variant):
        if variant.info.task != "embeddings":
            raise ValueError("EmbeddingsSession requires a model with task 'embeddings'")

    def __enter__(self):
        return self

    def __exit__(self, *_):
        return False

    def process_request(self, request):
        tensors = [FakeTensorItem(fake_vector(item.text)) for item in request.items]
        return FakeResponse(tensors[:-1] if FakeSession.drop_last else tensors)


def make_variant(variant_id="embed-generic-cpu:1", device="CPU", licence="apache-2.0", task="embeddings",
                 cached=True, size=495):
    variant = SimpleNamespace(
        id=variant_id,
        is_cached=cached,
        is_loaded=False,
        info=SimpleNamespace(
            runtime=SimpleNamespace(device_type=SimpleNamespace(value=device), execution_provider=f"{device}Provider"),
            license=licence, file_size_mb=size, task=task, publisher="Example Publisher",
        ),
        calls=[],
    )

    def download(progress=None):
        variant.calls.append("download")
        for percent in (0, 50, 100):
            if progress:
                progress(percent)
        variant.is_cached = True

    def load():
        variant.calls.append("load")
        variant.is_loaded = True

    def unload():
        variant.calls.append("unload")
        variant.is_loaded = False

    variant.download, variant.load, variant.unload = download, load, unload
    return variant


class FakeManager:
    instance = None
    closed = 0

    def __init__(self, models):
        self.catalog = SimpleNamespace(
            get_model=lambda alias: next((m for m in models if m.alias == alias), None),
            list_models=lambda: list(models),
        )

    @classmethod
    def initialize(cls, configuration):
        cls.configuration = configuration
        cls.instance = cls(cls.models)

    def close(self):
        FakeManager.closed += 1
        FakeManager.instance = None


def make_sdk(models):
    FakeManager.instance = None
    FakeManager.closed = 0
    FakeManager.models = models
    FakeSession.drop_last = False
    return SimpleNamespace(
        Configuration=lambda **kwargs: SimpleNamespace(**kwargs),
        FoundryLocalManager=FakeManager,
        EmbeddingsSession=FakeSession,
        Request=FakeRequest,
        TextItem=FakeTextItem,
        TensorItem=FakeTensorItem,
    )


def run_main(argv, models):
    """Run main() against a fake SDK. Returns (exit code, printed text)."""
    sdk = make_sdk(models)
    out = io.StringIO()
    with mock.patch.dict(sys.modules, {"foundry_local_sdk": sdk}), \
            mock.patch.object(lab, "python_problem", return_value=None), \
            contextlib.redirect_stdout(out):
        code = lab.main(argv)
    return code, out.getvalue()


def good_model(**kwargs):
    return SimpleNamespace(alias="embed-small", variants=[make_variant(**kwargs)])


class VariantChoiceTests(unittest.TestCase):
    def test_prefers_a_cached_cpu_variant_then_the_smallest(self):
        model = SimpleNamespace(alias="m", variants=[
            make_variant("gpu:1", device="GPU", cached=True, size=10),
            make_variant("cpu-big:1", cached=False, size=900),
            make_variant("cpu-small:1", cached=False, size=400),
        ])
        self.assertEqual(lab.choose_variant(model).id, "cpu-small:1")
        model.variants[1].is_cached = True
        self.assertEqual(lab.choose_variant(model).id, "cpu-big:1")

    def test_no_cpu_variant(self):
        model = SimpleNamespace(alias="m", variants=[make_variant(device="GPU")])
        self.assertIsNone(lab.choose_variant(model))

    def test_admission_checks_licence_and_task(self):
        self.assertEqual(lab.admission_problems(make_variant()), [])
        self.assertTrue(any("licence" in p for p in lab.admission_problems(make_variant(licence="proprietary"))))
        self.assertTrue(any("task is chat-completion" in p for p in lab.admission_problems(make_variant(task="chat-completion"))))

    def test_python_problem_message(self):
        self.assertIsNone(lab.python_problem((3, 11, 0)))
        self.assertIsNone(lab.python_problem((3, 14, 9)))
        self.assertEqual(
            lab.python_problem((3, 15, 0)),
            "Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).",
        )
        self.assertIn("3.10", lab.python_problem((3, 10, 4)))


class AdapterTests(unittest.TestCase):
    def start(self, models):
        sdk = make_sdk(models)
        patcher = mock.patch.dict(sys.modules, {"foundry_local_sdk": sdk})
        patcher.start()
        self.addCleanup(patcher.stop)
        patcher = mock.patch.object(lab, "python_problem", return_value=None)
        patcher.start()
        self.addCleanup(patcher.stop)
        embedder = lab.LocalEmbedder("embed-small")
        self.addCleanup(embedder.close)
        return embedder

    def test_embed_returns_one_vector_per_text_in_order(self):
        embedder = self.start([good_model()])
        embedder.start()
        embedder.load()
        vectors = embedder.embed(["alpha beta", "gamma"])
        self.assertEqual(len(vectors), 2)
        for vector, text in zip(vectors, ["alpha beta", "gamma"]):
            self.assertEqual(vector, fake_vector(text))

    def test_embed_refuses_an_empty_list(self):
        embedder = self.start([good_model()])
        embedder.start()
        with self.assertRaises(ValueError):
            embedder.embed([])

    def test_embed_notices_a_missing_vector(self):
        embedder = self.start([good_model()])
        embedder.start()
        FakeSession.drop_last = True
        with self.assertRaisesRegex(RuntimeError, "returned 1 vectors for 2 texts"):
            embedder.embed(["a", "b"])

    def test_unknown_alias(self):
        embedder = self.start([good_model()])
        embedder.alias = "no-such-model"
        with self.assertRaisesRegex(lab.ModelUnavailable, r"alias 'no-such-model' is not in the live catalogue \(try --list\)"):
            embedder.start()

    def test_chat_model_is_refused(self):
        embedder = self.start([good_model(task="chat-completion")])
        with self.assertRaisesRegex(lab.ModelUnavailable, "task is chat-completion, not embeddings"):
            embedder.start()

    def test_gpu_only_model_is_refused(self):
        embedder = self.start([good_model(device="GPU")])
        with self.assertRaisesRegex(lab.ModelUnavailable, "has no CPU variant"):
            embedder.start()

    def test_load_refuses_when_not_downloaded(self):
        embedder = self.start([good_model(cached=False)])
        embedder.start()
        with self.assertRaisesRegex(lab.ModelUnavailable, "only downloads with your consent"):
            embedder.load()

    def test_sdk_not_installed_message(self):
        with mock.patch.dict(sys.modules, {"foundry_local_sdk": None}), \
                mock.patch.object(lab, "python_problem", return_value=None):
            with self.assertRaisesRegex(lab.ModelUnavailable, "foundry-local-sdk is not installed. Run: pip install -r requirements.txt"):
                lab.LocalEmbedder("x").start()

    def test_unsupported_python_stops_before_importing_the_sdk(self):
        with mock.patch.object(lab, "python_problem", return_value="Python 3.15 is not supported by the pinned SDK"):
            with self.assertRaisesRegex(lab.ModelUnavailable, "3.15"):
                lab.LocalEmbedder("x").start()

    def test_list_shows_only_allowed_cpu_embedding_models_smallest_first(self):
        models = [
            SimpleNamespace(alias="big", variants=[make_variant(size=5000)]),
            SimpleNamespace(alias="chat", variants=[make_variant(task="chat-completion")]),
            SimpleNamespace(alias="small", variants=[make_variant(size=300)]),
        ]
        embedder = self.start(models)
        self.assertEqual([row["alias"] for row in embedder.list_cpu_models()], ["small", "big"])


class MainTests(unittest.TestCase):
    def test_missing_model_without_consent_downloads_nothing(self):
        model = good_model(cached=False)
        code, text = run_main(["--alias", "embed-small"], [model])
        variant = model.variants[0]
        self.assertEqual(code, lab.EXIT_SKIPPED)
        self.assertEqual(variant.calls, [])
        self.assertIn("Nothing has been downloaded", text)
        self.assertIn("495 MB", text)
        self.assertIn("--consent-download", text)

    def test_consent_downloads_then_runs_and_cleans_up(self):
        model = good_model(cached=False)
        code, text = run_main(["--alias", "embed-small", "--consent-download"], [model])
        self.assertEqual(code, lab.EXIT_OK)
        self.assertEqual(model.variants[0].calls, ["download", "load", "unload"])
        self.assertIn("downloaded 100%", text)
        self.assertEqual(FakeManager.closed, 1)

    def test_full_run_prints_scores_with_denominators_and_the_pairs_table(self):
        code, text = run_main(["--alias", "embed-small"], [good_model()])
        self.assertEqual(code, lab.EXIT_OK)
        self.assertRegex(text, r"Score, bag of words: \d+ of 20")
        self.assertRegex(text, r"Score, embedding:    \d+ of 20")
        self.assertIn(f"36 vectors of {DIMENSIONS} numbers each", text)
        self.assertEqual(sum(line.lstrip().startswith("p0") for line in text.splitlines()), 8)
        self.assertIn("It does not show which method is better.", text)

    def test_limit_changes_the_denominator(self):
        code, text = run_main(["--alias", "embed-small", "--limit", "5"], [good_model()])
        self.assertEqual(code, lab.EXIT_OK)
        self.assertRegex(text, r"Score, embedding:    \d+ of 5\n")

    def test_limit_of_one_is_a_clear_failure_not_a_crash(self):
        code, text = run_main(["--alias", "embed-small", "--limit", "1"], [good_model()])
        self.assertEqual(code, lab.EXIT_FAILED)
        self.assertIn("FAILED: ValueError: the nearest-neighbour step needs at least 2 questions", text)

    def test_results_json_has_scores_and_no_vectors(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "results.json"
            code, _ = run_main(["--alias", "embed-small", "--results-json", str(target)], [good_model()])
            self.assertEqual(code, lab.EXIT_OK)
            record = json.loads(target.read_text(encoding="utf-8"))
        self.assertEqual(record["scores"]["embedding"]["total"], 20)
        self.assertEqual(record["dimensions"], DIMENSIONS)
        self.assertNotIn("vectors", json.dumps(record))
        self.assertLess(len(json.dumps(record)), 40_000)

    def test_unknown_alias_skips_with_exit_code_2(self):
        code, text = run_main(["--alias", "no-such-model"], [good_model()])
        self.assertEqual(code, lab.EXIT_SKIPPED)
        self.assertIn("SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)", text)

    def test_other_failures_are_shown_plainly_and_the_sdk_is_closed(self):
        FakeSession.drop_last = False
        with mock.patch.object(lab.LocalEmbedder, "embed", side_effect=RuntimeError("boom")):
            code, text = run_main(["--alias", "embed-small"], [good_model()])
        self.assertEqual(code, lab.EXIT_FAILED)
        self.assertIn("FAILED: RuntimeError: boom", text)
        self.assertEqual(FakeManager.closed, 1)

    def test_list_option(self):
        code, text = run_main(["--list"], [good_model()])
        self.assertEqual(code, lab.EXIT_OK)
        self.assertIn("1 embedding models have a CPU variant", text)
        self.assertIn("embed-small", text)

    def test_alias_is_required_and_limit_must_be_positive(self):
        for argv in ([], ["--alias", "x", "--limit", "0"]):
            with self.subTest(argv=argv), contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as raised:
                    lab.main(argv)
                self.assertEqual(raised.exception.code, 2)

    def test_python_too_new_is_reported_without_the_sdk(self):
        out = io.StringIO()
        with mock.patch.object(lab, "python_problem", return_value="Python 3.15 is not supported by the pinned SDK"), \
                contextlib.redirect_stdout(out):
            code = lab.main(["--alias", "embed-small"])
        self.assertEqual(code, lab.EXIT_SKIPPED)
        self.assertIn("SKIPPED: Python 3.15", out.getvalue())


class ProgressTests(unittest.TestCase):
    def test_prints_one_line_per_ten_percent(self):
        show = lab.progress_printer()
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            for percent in (0, 3, 9.9, 10, 15, 100):
                show(percent)
        self.assertEqual(out.getvalue().splitlines(), ["  downloaded 0%", "  downloaded 10%", "  downloaded 100%"])


if __name__ == "__main__":
    unittest.main()
