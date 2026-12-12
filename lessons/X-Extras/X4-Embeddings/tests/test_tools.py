"""Offline tests for the maths, the baseline, the scorer and the data files of the X4 lab.

They need no model, no SDK and no network. Run them from the lab folder:

    python -m unittest discover -s tests -v
"""

import math
import struct
import sys
import unittest
from pathlib import Path

LAB = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LAB))

import embedding_tools as tools  # noqa: E402

SDK_WAS_IMPORTED_BY_HELPER = "foundry_local_sdk" in sys.modules
SIBLING = LAB.parent / "X2-FoundryLocal"  # a sibling lab that may not be checked out


class ImportTests(unittest.TestCase):
    def test_helper_does_not_import_the_sdk(self):
        self.assertFalse(SDK_WAS_IMPORTED_BY_HELPER)


class CosineTests(unittest.TestCase):
    def test_known_values(self):
        self.assertAlmostEqual(tools.cosine([1, 0], [1, 0]), 1.0)
        self.assertAlmostEqual(tools.cosine([1, 0], [0, 1]), 0.0)
        self.assertAlmostEqual(tools.cosine([1, 0], [-1, 0]), -1.0)
        self.assertAlmostEqual(tools.cosine([1, 1], [2, 2]), 1.0)  # length does not matter, only direction
        self.assertAlmostEqual(tools.cosine([1, 2, 3], [4, 5, 6]), 32 / (math.sqrt(14) * math.sqrt(77)))

    def test_zero_vector_is_zero_not_an_error(self):
        self.assertEqual(tools.cosine([0, 0, 0], [1, 2, 3]), 0.0)
        self.assertEqual(tools.cosine([1, 2, 3], [0, 0, 0]), 0.0)
        self.assertEqual(tools.cosine([0, 0], [0, 0]), 0.0)

    def test_different_lengths_raise(self):
        with self.assertRaisesRegex(ValueError, "same length, got 2 and 3"):
            tools.cosine([1, 2], [1, 2, 3])

    def test_result_stays_inside_minus_one_and_one(self):
        vector = [0.1] * 7
        self.assertLessEqual(tools.cosine(vector, vector), 1.0)
        self.assertGreaterEqual(tools.cosine(vector, [-x for x in vector]), -1.0)


class BagOfWordsTests(unittest.TestCase):
    def test_tokenize_lowercases_and_drops_punctuation(self):
        self.assertEqual(tools.tokenize("Hello, World! It's 2026."), ["hello", "world", "it", "s", "2026"])

    def test_vocabulary_is_sorted_and_distinct(self):
        self.assertEqual(tools.build_vocabulary(["b a a", "c B"]), ["a", "b", "c"])

    def test_counts_and_unknown_words(self):
        vocabulary = ["a", "b", "c"]
        self.assertEqual(tools.bag_of_words("a a b z", vocabulary), [2, 1, 0])
        self.assertEqual(tools.bag_of_words("", vocabulary), [0, 0, 0])

    def test_vectors_share_one_vocabulary(self):
        vectors = tools.bag_of_words_vectors(["red fox", "red red dog"])
        self.assertEqual(vectors, [[0, 1, 1], [1, 0, 2]])  # vocabulary: dog, fox, red

    def test_same_words_in_another_order_look_identical(self):
        vectors = tools.bag_of_words_vectors(["dog bites man", "man bites dog"])
        self.assertAlmostEqual(tools.cosine(*vectors), 1.0)

    def test_no_shared_words_means_zero(self):
        vectors = tools.bag_of_words_vectors(["install python", "ethics matter"])
        self.assertEqual(tools.cosine(*vectors), 0.0)


class NearestNeighbourTests(unittest.TestCase):
    def test_never_returns_itself(self):
        vectors = [[1, 0], [1, 0], [0, 1]]
        self.assertEqual(tools.nearest_neighbour(vectors, 0)[0], 1)
        self.assertEqual(tools.nearest_neighbour(vectors, 1)[0], 0)

    def test_tie_goes_to_the_first_neighbour(self):
        vectors = [[1, 0], [1, 0], [1, 0]]
        self.assertEqual(tools.nearest_neighbour(vectors, 2)[0], 0)
        self.assertEqual(tools.nearest_neighbour(vectors, 0)[0], 1)

    def test_needs_two_vectors(self):
        with self.assertRaises(ValueError):
            tools.nearest_neighbour([[1, 0]], 0)

    def test_negative_similarities_still_pick_the_best(self):
        vectors = [[1, 0], [-1, 0], [-1, 0.1]]
        self.assertEqual(tools.nearest_neighbour(vectors, 0)[0], 2)  # about -0.995 is higher than -1.0


class LeaveOneOutTests(unittest.TestCase):
    DATASET = [
        {"id": "a", "text": "ta", "label": "setup"},
        {"id": "b", "text": "tb", "label": "setup"},
        {"id": "c", "text": "tc", "label": "ethics"},
        {"id": "d", "text": "td", "label": "setup"},
    ]

    def test_counts_and_denominator(self):
        vectors = [[1, 0], [0.9, 0.1], [0, 1], [0.2, 1]]
        score = tools.leave_one_out(vectors, self.DATASET)
        self.assertEqual([row["neighbour_id"] for row in score["rows"]], ["b", "a", "d", "c"])
        self.assertEqual((score["correct"], score["total"]), (2, 4))
        self.assertEqual(tools.format_score(score), "2 of 4")

    def test_denominator_is_the_number_of_questions_even_when_nothing_matches(self):
        vectors = [[1, 0], [1, 0], [0, 1], [0, 1]]
        dataset = [{"id": str(n), "text": "t", "label": label} for n, label in enumerate(["setup", "ethics"] * 2)]
        score = tools.leave_one_out(vectors, dataset)
        self.assertEqual(tools.format_score(score), "0 of 4")

    def test_length_mismatch_raises(self):
        with self.assertRaises(ValueError):
            tools.leave_one_out([[1, 0]], self.DATASET)

    def test_review_errors_lists_only_wrong_rows_with_both_texts(self):
        vectors = [[1, 0], [0.9, 0.1], [0, 1], [0.2, 1]]
        score = tools.leave_one_out(vectors, self.DATASET)
        errors = tools.review_errors(score, self.DATASET)
        self.assertEqual([error["id"] for error in errors], ["c", "d"])
        self.assertEqual((errors[0]["text"], errors[0]["neighbour_text"]), ("tc", "td"))


class ReportTextTests(unittest.TestCase):
    def test_score_pairs_needs_two_vectors_per_pair(self):
        pairs = [{"id": "p01", "kind": "same_meaning", "a": "x", "b": "y"}]
        with self.assertRaises(ValueError):
            tools.score_pairs(pairs, [[1, 0]], [[1, 0], [1, 0]])

    def test_pairs_table(self):
        pairs = [{"id": "p01", "kind": "same_meaning", "a": "x", "b": "y"}]
        rows = tools.score_pairs(pairs, [[1, 0], [0, 1]], [[1, 1], [1, 1]])
        table = tools.format_pairs_table(rows).splitlines()
        self.assertEqual(table[0].split(), ["pair", "kind", "bag", "of", "words", "embedding"])
        self.assertEqual(table[1].split(), ["p01", "same_meaning", "1.000", "0.000"])

    def test_format_errors_when_there_are_none(self):
        self.assertIn("no questions to review", tools.format_errors([], "bag of words"))

    def test_neighbours_mark_errors(self):
        score = {"rows": [
            {"id": "q01", "label": "setup", "neighbour_id": "q02", "neighbour_label": "setup", "similarity": 0.5, "correct": True},
            {"id": "q02", "label": "setup", "neighbour_id": "q03", "neighbour_label": "ethics", "similarity": 0.25, "correct": False},
        ]}
        lines = tools.format_neighbours(score).splitlines()
        self.assertTrue(lines[0].endswith("ok "))
        self.assertTrue(lines[1].endswith("ERR"))


class DecodeTests(unittest.TestCase):
    def test_decodes_little_endian_float32(self):
        data = struct.pack("<3f", 0.5, -1.0, 2.0)
        self.assertEqual(tools.decode_float32([3], data), [0.5, -1.0, 2.0])

    def test_rejects_wrong_rank_and_wrong_size(self):
        with self.assertRaisesRegex(ValueError, "one-dimensional"):
            tools.decode_float32([2, 2], bytes(16))
        with self.assertRaisesRegex(ValueError, "expected 12 bytes"):
            tools.decode_float32([3], bytes(8))
        with self.assertRaises(ValueError):
            tools.decode_float32([], b"")


class DataFileTests(unittest.TestCase):
    def test_questions_are_twenty_with_four_per_label(self):
        dataset = tools.load_dataset()
        self.assertEqual(len(dataset), 20)
        for label in tools.LABELS:
            self.assertEqual(sum(item["label"] == label for item in dataset), 4)

    def test_questions_match_the_x2_copy_byte_for_byte(self):
        original = SIBLING / "support_questions.json"
        if not original.exists():
            self.skipTest("the X2-FoundryLocal folder is not checked out")
        mine = (LAB / "support_questions.json").read_bytes().replace(b"\r\n", b"\n")
        self.assertEqual(mine, original.read_bytes().replace(b"\r\n", b"\n"))  # same text, whatever the line endings

    def test_pairs_cover_both_kinds_equally(self):
        pairs = tools.load_pairs()
        self.assertEqual(len(pairs), 8)
        for kind in tools.PAIR_KINDS:
            self.assertEqual(sum(pair["kind"] == kind for pair in pairs), 4)

    def test_pairs_carry_no_links_or_addresses(self):
        for pair in tools.load_pairs():
            for side in ("a", "b"):
                self.assertNotIn("@", pair[side])
                self.assertNotIn("http", pair[side].lower())

    def test_check_pairs_rejects_bad_shapes(self):
        good = {"id": "p", "kind": "same_meaning", "a": "x", "b": "y"}
        bad = {
            "not a list": {"id": "p"},
            "empty": [],
            "missing key": [{"id": "p", "kind": "same_meaning", "a": "x"}],
            "duplicate id": [good, dict(good)],
            "unknown kind": [{**good, "kind": "other"}],
            "blank text": [{**good, "b": " "}],
            "too long": [{**good, "a": "x" * (tools.MAX_PAIR_TEXT + 1)}],
        }
        for name, pairs in bad.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    tools.check_pairs(pairs)


if __name__ == "__main__":
    unittest.main()
