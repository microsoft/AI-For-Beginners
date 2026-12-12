"""Offline integration checks for the course's Gensim and smart-open pins."""

import tempfile
import unittest
from pathlib import Path

import numpy as np
import smart_open
from gensim.models import KeyedVectors, Word2Vec


class GensimIOTests(unittest.TestCase):
    def test_smart_open_compressed_text_and_binary(self):
        with tempfile.TemporaryDirectory() as directory:
            for suffix in ("", ".gz", ".bz2"):
                with self.subTest(suffix=suffix):
                    path = str(Path(directory) / ("text" + suffix))
                    with smart_open.open(path, "w", encoding="utf-8") as stream:
                        stream.write("neural networks\n")
                    with smart_open.open(path, "r", encoding="utf-8") as stream:
                        self.assertEqual(stream.read(), "neural networks\n")
                    with smart_open.open(path, "rb") as stream:
                        self.assertEqual(stream.read(), b"neural networks\n")

    def test_word2vec_format_round_trip_and_lesson_lookups(self):
        vectors = KeyedVectors(vector_size=3)
        vectors.add_vectors(
            ["king", "woman", "man", "neural", "play"],
            np.array(
                [[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [1, 0, 1]],
                dtype=np.float32,
            ),
        )
        with tempfile.TemporaryDirectory() as directory:
            for binary in (False, True):
                for suffix in ("", ".gz", ".bz2"):
                    with self.subTest(binary=binary, suffix=suffix):
                        path = str(Path(directory) / ("vectors" + suffix))
                        vectors.save_word2vec_format(path, binary=binary)
                        loaded = KeyedVectors.load_word2vec_format(path, binary=binary)
                        self.assertEqual(loaded.index_to_key, vectors.index_to_key)
                        self.assertEqual(loaded.key_to_index, vectors.key_to_index)
                        np.testing.assert_allclose(loaded.vectors, vectors.vectors)
                        np.testing.assert_allclose(loaded.get_vector("play"), vectors["play"])
                        with self.assertWarns(DeprecationWarning):
                            np.testing.assert_allclose(loaded.word_vec("play"), vectors["play"])
                        self.assertEqual(len(loaded.most_similar("neural", topn=2)), 2)
                        self.assertEqual(
                            len(loaded.most_similar(positive=["king", "woman"], negative=["man"])),
                            2,
                        )
                        with self.assertRaises(KeyError):
                            loaded.get_vector("unknown")

    def test_training_and_native_model_round_trip(self):
        sentences = [["neural", "networks"], ["learn", "word", "vectors"]] * 20
        model = Word2Vec(
            sentences, vector_size=8, min_count=1, workers=1, seed=42, epochs=5
        )
        with tempfile.TemporaryDirectory() as directory:
            path = str(Path(directory) / "model.gz")
            model.save(path)
            loaded = Word2Vec.load(path)
            self.assertEqual(loaded.wv.index_to_key, model.wv.index_to_key)
            np.testing.assert_array_equal(loaded.wv.vectors, model.wv.vectors)
            self.assertTrue(np.isfinite(loaded.wv.get_vector("neural")).all())


if __name__ == "__main__":
    unittest.main()
