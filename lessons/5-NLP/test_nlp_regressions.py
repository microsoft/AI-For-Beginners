"""Lightweight regression tests for the NLP lessons.

They need only Python and NumPy (no PyTorch, TensorFlow or datasets). To run them, change to
the lessons/5-NLP folder and use: python -m unittest test_nlp_regressions -v
"""

import ast
import contextlib
import json
import pathlib
import unittest
from types import SimpleNamespace

import numpy as np


ROOT = pathlib.Path(__file__).parent
HELPERS = [
    ROOT / lesson / "torchnlp.py"
    for lesson in ("14-Embeddings", "16-RNN", "17-GenerativeNetworks", "18-Transformers")
]


class Scalar:
    def __init__(self, value):
        self.value = value

    def item(self):
        return self.value

    def backward(self):
        pass

    def __radd__(self, other):
        return Scalar(other + self.value)

    def __add__(self, other):
        return Scalar(self.value + other.value)


class Vector:
    def __init__(self, values):
        self.values = values

    def __len__(self):
        return len(self.values)

    def to(self, device):
        return self

    def __eq__(self, other):
        return Vector([a == b for a, b in zip(self.values, other.values)])

    def sum(self):
        return Scalar(sum(self.values))


class Loss:
    def __init__(self, reduction="mean"):
        self.reduction = reduction

    def to(self, device):
        return self

    def __call__(self, output, labels):
        total = sum(output.losses)
        return Scalar(total / len(labels) if self.reduction == "mean" else total)


class Model:
    def train(self):
        pass

    def __call__(self, features, *args):
        return features


class Optimizer:
    def zero_grad(self):
        pass

    def step(self):
        pass


def helper_namespace(path):
    tree = ast.parse(path.read_text(encoding="utf-8"))
    names = {"encode", "_batch_loss_total", "train_epoch", "train_epoch_emb"}
    definitions = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in names]
    torch = SimpleNamespace(
        nn=SimpleNamespace(CrossEntropyLoss=Loss),
        max=lambda output, dim: (None, Vector(output.predictions)),
    )
    ns = {"torch": torch, "device": "cpu", "tokenizer": str.split, "vocab": None, "stoi_hash": {}}
    exec(compile(ast.Module(body=definitions, type_ignores=[]), str(path), "exec"), ns)
    return ns


class Vocabulary:
    def __init__(self, mapping):
        self.mapping = mapping

    def get_stoi(self):
        return self.mapping


class HelperTests(unittest.TestCase):
    def test_unknown_tokens_are_not_confused_with_real_words(self):
        for path in HELPERS:
            with self.subTest(path=path):
                ns = helper_namespace(path)
                vocab = Vocabulary({"<pad>": 0, "<unk>": 1, "known": 2})
                self.assertEqual(ns["encode"]("known missing", voc=vocab), [2, 1])
                external = SimpleNamespace(stoi={"first": 0, "other": 1})
                # The actual GloVe object is hashable, unlike SimpleNamespace.
                external = type("External", (), {"stoi": external.stoi})()
                self.assertEqual(ns["encode"]("first missing", voc=external, unk=2), [0, 2])
                with self.assertRaisesRegex(ValueError, "no <unk>"):
                    ns["encode"]("missing", voc=external)

    def test_batch_means_and_sums_produce_sample_weighted_loss(self):
        for path in HELPERS:
            for name in ("train_epoch", "train_epoch_emb"):
                for reduction in ("mean", "sum"):
                    with self.subTest(path=path, function=name, reduction=reduction):
                        ns = helper_namespace(path)
                        first = SimpleNamespace(losses=[1, 3], predictions=[0, 1])
                        second = SimpleNamespace(losses=[9], predictions=[1])
                        pairs = [(Vector([0, 1]), first), (Vector([0]), second)]
                        if name == "train_epoch_emb":
                            pairs = [(labels, features, Vector([0])) for labels, features in pairs]
                        # Features mimic tensors with a device transfer.
                        for _, features, *_ in pairs:
                            features.to = lambda device, features=features: features
                        loss, accuracy = ns[name](
                            Model(), pairs, optimizer=Optimizer(), loss_fn=Loss(reduction)
                        )
                        self.assertAlmostEqual(loss, 13 / 3)
                        self.assertAlmostEqual(accuracy, 2 / 3)

    def test_dataset_vocabulary_reserves_distinct_special_ids(self):
        for path in HELPERS:
            with self.subTest(path=path):
                tree = ast.parse(path.read_text(encoding="utf-8"))
                load = next(node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name == "load_dataset")
                def build_vocab(counter, min_freq, specials):
                    return Vocabulary({word: i for i, word in enumerate(specials + list(counter))})
                torchtext = SimpleNamespace(
                    datasets=SimpleNamespace(AG_NEWS=lambda root: ([(1, "known word")], [(1, "unknown")])),
                    data=SimpleNamespace(utils=SimpleNamespace(ngrams_iterator=lambda tokens, ngrams: tokens)),
                    vocab=SimpleNamespace(vocab=build_vocab),
                )
                import collections
                ns = {"torchtext": torchtext, "collections": collections, "tokenizer": str.split}
                exec(compile(ast.Module(body=[load], type_ignores=[]), str(path), "exec"), ns)
                vocab = ns["load_dataset"]()[3]
                self.assertEqual(vocab.get_stoi()["<pad>"], 0)
                self.assertEqual(vocab.get_stoi()["<unk>"], 1)


# The tests below select notebook code cells by index (NER-TF.ipynb and EmbeddingsPyTorch.ipynb).
# If you insert or delete cells in those notebooks, update the indexes used here.
def notebook_cell(path, index):
    notebook = json.loads(path.read_text(encoding="utf-8"))
    return "".join(notebook["cells"][index]["source"])


def pad_sequences(sequences, maxlen, padding, truncating):
    assert padding == truncating == "post"
    return np.array([list(seq[:maxlen]) + [0] * max(0, maxlen - len(seq)) for seq in sequences])


class NerTests(unittest.TestCase):
    def test_sentence_split_train_only_vocab_and_padding_weights(self):
        path = ROOT / "19-NER" / "NER-TF.ipynb"
        # Each sentence has a unique word, so all held-out words must map to UNK.
        words = [[f"word{i}"] * (1 + i % 3) for i in range(10)]
        tags = [["O"] * len(sentence) for sentence in words]
        keras = SimpleNamespace(preprocessing=SimpleNamespace(sequence=SimpleNamespace(pad_sequences=pad_sequences)))
        ns = {"np": np, "keras": keras, "X": words, "Y": tags, "tag2id": {"O": 0}}
        for index in (8, 12, 14):
            exec(notebook_cell(path, index), ns)
        self.assertEqual(len(ns["test_indices"]), 2)
        self.assertFalse(set(ns["train_indices"]) & set(ns["test_indices"]))
        for i in ns["test_indices"]:
            self.assertEqual(ns["Xv"][i], [ns["UNK_ID"]] * len(words[i]))
        for data, weights in ((ns["X_train"], ns["train_weights"]), (ns["X_test"], ns["test_weights"])):
            np.testing.assert_array_equal(weights, data != ns["PAD_ID"])
        self.assertTrue(np.all(ns["train_weights"].sum(axis=1) > 0))
        # Rows must come from the matching split; swapping train and test would still satisfy the weight checks above.
        for name, indices in (("train", ns["train_indices"]), ("test", ns["test_indices"])):
            np.testing.assert_array_equal(ns[f"X_{name}"], ns["X_data"][indices])
            np.testing.assert_array_equal(ns[f"Y_{name}"], ns["Y_data"][indices])
        first_split = ns["test_indices"].copy()
        exec(notebook_cell(path, 12), ns)
        np.testing.assert_array_equal(first_split, ns["test_indices"])

    def test_training_and_evaluation_use_masks_as_weights(self):
        path = ROOT / "19-NER" / "NER-TF.ipynb"
        calls = {}

        class FakeModel:
            def __init__(self, layers):
                calls["layers"] = layers

            def compile(self, **kwargs):
                calls["compile"] = kwargs

            def summary(self):
                pass

            def fit(self, x, y, **kwargs):
                calls["train_data"] = (x, y)
                calls["train_weights"] = kwargs["sample_weight"]

            def evaluate(self, x, y, **kwargs):
                calls["test_data"] = (x, y)
                calls["test_weights"] = kwargs["sample_weight"]
                self.assert_return_dict = kwargs["return_dict"]
                return {"token_accuracy": 0.5}

        def layer(name):
            return lambda *args, **kwargs: (name, args, kwargs)

        keras = SimpleNamespace(
            models=SimpleNamespace(Sequential=FakeModel),
            layers=SimpleNamespace(**{name: layer(name) for name in ("Embedding", "Bidirectional", "LSTM", "TimeDistributed", "Dense")}),
            metrics=SimpleNamespace(SparseCategoricalAccuracy=layer("SparseCategoricalAccuracy")),
        )
        train_weights = np.array([[1, 1, 0]], dtype="float32")
        test_weights = np.array([[1, 0, 0]], dtype="float32")
        # Distinct arrays, so the test can tell which split reaches fit and evaluate.
        X_train, Y_train = np.array([[2, 3, 0]]), np.array([[0, 0, 0]])
        X_test, Y_test = np.array([[4, 0, 0]]), np.array([[0, 0, 0]])
        ns = {
            "keras": keras, "word2id": {"<PAD>": 0, "<UNK>": 1}, "tags": ["O"],
            "X_train": X_train, "Y_train": Y_train, "X_test": X_test, "Y_test": Y_test,
            "train_weights": train_weights, "test_weights": test_weights,
        }
        exec(notebook_cell(path, 16), ns)
        exec(notebook_cell(path, 18), ns)
        self.assertTrue(calls["layers"][0][2]["mask_zero"])
        self.assertIn("weighted_metrics", calls["compile"])
        self.assertIs(calls["train_weights"], train_weights)
        self.assertIs(calls["test_weights"], test_weights)
        self.assertIs(calls["train_data"][0], X_train)
        self.assertIs(calls["train_data"][1], Y_train)
        self.assertIs(calls["test_data"][0], X_test)
        self.assertIs(calls["test_data"][1], Y_test)
        self.assertTrue(ns["model"].assert_return_dict)


class GloveTests(unittest.TestCase):
    def test_unknown_row_is_added_without_replacing_pretrained_vectors(self):
        path = ROOT / "14-Embeddings" / "EmbeddingsPyTorch.ipynb"
        original = np.array([[1.0, 2.0], [3.0, 4.0]])

        class FakeWeight:
            def copy_(self, values):
                self.values = values

        class FakeClassifier:
            def __init__(self, size, dimension, classes):
                self.shape = (size, dimension)
                self.embedding = SimpleNamespace(weight=FakeWeight())

            def to(self, device):
                return self

        class FakeVocab:
            vectors = original

            def __len__(self):
                return len(self.vectors)

        torch = SimpleNamespace(
            cat=lambda rows: np.concatenate(rows),
            zeros=lambda *shape: np.zeros(shape),
            no_grad=contextlib.nullcontext,
        )
        ns = {"torch": torch, "vocab": FakeVocab(), "classes": [0, 1],
              "device": "cpu", "EmbedClassifier": FakeClassifier}
        exec(notebook_cell(path, 32), ns)
        exec(notebook_cell(path, 34), ns)
        self.assertEqual(ns["glove_unk"], 2)
        self.assertEqual(ns["net"].shape, (3, 2))
        np.testing.assert_array_equal(ns["net"].embedding.weight.values[:2], original)
        np.testing.assert_array_equal(ns["net"].embedding.weight.values[2], [0, 0])


if __name__ == "__main__":
    unittest.main()
