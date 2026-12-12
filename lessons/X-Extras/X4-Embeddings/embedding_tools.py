"""Plain-Python helpers for the embeddings lab (X4).

Nothing in this file needs the Foundry Local SDK, the network or a model, so the unit tests can run anywhere.
It holds the maths (cosine similarity), the bag-of-words baseline, the leave-one-out nearest-neighbour scorer
and the text of the report.
"""

from __future__ import annotations

import json
import math
import re
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_QUESTIONS = HERE / "support_questions.json"
DEFAULT_PAIRS = HERE / "pairs.json"

LABELS = ("setup", "notebook", "concept", "ethics", "other")
PAIR_KINDS = ("same_meaning", "shared_words")
MAX_PAIR_TEXT = 200

TOKEN_PATTERN = re.compile(r"[a-z0-9]+")


# --------------------------------------------------------------------------------------
# Part 1: reading the data files
# --------------------------------------------------------------------------------------


def check_dataset(dataset):
    """Return the list of questions after checking its shape. Raises ValueError with a plain message."""
    if not isinstance(dataset, list) or not dataset:
        raise ValueError("the questions file must hold a non-empty list")
    seen = set()
    for item in dataset:
        if not isinstance(item, dict) or not {"id", "text", "label"} <= set(item):
            raise ValueError("every question needs an id, a text and a label")
        if item["id"] in seen:
            raise ValueError(f"duplicate question id {item['id']!r}")
        seen.add(item["id"])
        if item["label"] not in LABELS:
            raise ValueError(f"question {item['id']!r} has an unknown label {item['label']!r}")
        if not isinstance(item["text"], str) or not item["text"].strip():
            raise ValueError(f"question {item['id']!r} has no text")
    return dataset


def load_dataset(path=DEFAULT_QUESTIONS):
    with open(path, encoding="utf-8") as handle:
        return check_dataset(json.load(handle))


def check_pairs(pairs):
    """Return the list of sentence pairs after checking its shape. Raises ValueError with a plain message."""
    if not isinstance(pairs, list) or not pairs:
        raise ValueError("the pairs file must hold a non-empty list")
    seen = set()
    for pair in pairs:
        if not isinstance(pair, dict) or not {"id", "kind", "a", "b"} <= set(pair):
            raise ValueError("every pair needs an id, a kind, an a and a b")
        if pair["id"] in seen:
            raise ValueError(f"duplicate pair id {pair['id']!r}")
        seen.add(pair["id"])
        if pair["kind"] not in PAIR_KINDS:
            raise ValueError(f"pair {pair['id']!r} has an unknown kind {pair['kind']!r}")
        for side in ("a", "b"):
            text = pair[side]
            if not isinstance(text, str) or not text.strip() or len(text) > MAX_PAIR_TEXT:
                raise ValueError(f"pair {pair['id']!r}: {side} must be text of 1 to {MAX_PAIR_TEXT} characters")
    return pairs


def load_pairs(path=DEFAULT_PAIRS):
    with open(path, encoding="utf-8") as handle:
        return check_pairs(json.load(handle))


# --------------------------------------------------------------------------------------
# Part 2: cosine similarity
# --------------------------------------------------------------------------------------


def cosine(a, b):
    """Cosine similarity of two vectors: 1.0 points the same way, 0.0 is unrelated, -1.0 is opposite.

    A zero vector has no direction, so its similarity with anything is defined here as 0.0.
    Vectors of different lengths cannot be compared and raise ValueError.
    """
    if len(a) != len(b):
        raise ValueError(f"vectors must have the same length, got {len(a)} and {len(b)}")
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return max(-1.0, min(1.0, dot / (norm_a * norm_b)))  # rounding can push the result a hair outside [-1, 1]


# --------------------------------------------------------------------------------------
# Part 3: the bag-of-words baseline (the idea from lesson 13)
# --------------------------------------------------------------------------------------


def tokenize(text):
    """Lower-case words made of letters and digits. No stop-word list, no stemming: this is the plain baseline."""
    return TOKEN_PATTERN.findall(text.lower())


def build_vocabulary(texts):
    """Every distinct word in `texts`, in alphabetical order."""
    return sorted({word for text in texts for word in tokenize(text)})


def bag_of_words(text, vocabulary):
    """Count how often each vocabulary word occurs in `text`. Words outside the vocabulary are ignored."""
    index = {word: position for position, word in enumerate(vocabulary)}
    counts = [0] * len(vocabulary)
    for word in tokenize(text):
        if word in index:
            counts[index[word]] += 1
    return counts


def bag_of_words_vectors(texts):
    """One count vector per text, all over the same vocabulary (built from these texts)."""
    vocabulary = build_vocabulary(texts)
    return [bag_of_words(text, vocabulary) for text in texts]


# --------------------------------------------------------------------------------------
# Part 4: leave-one-out 1-nearest-neighbour scoring
# --------------------------------------------------------------------------------------


def nearest_neighbour(vectors, index):
    """Position and similarity of the vector most similar to vectors[index], never counting itself.

    A tie goes to the neighbour that comes first in the list. Needs at least two vectors.
    """
    if len(vectors) < 2:
        raise ValueError("a nearest neighbour needs at least two vectors")
    best, best_similarity = None, None
    for position, vector in enumerate(vectors):
        if position == index:
            continue
        similarity = cosine(vectors[index], vector)
        if best is None or similarity > best_similarity:
            best, best_similarity = position, similarity
    return best, best_similarity


def leave_one_out(vectors, dataset):
    """For each question, find its nearest neighbour among the *other* questions and compare the gold labels.

    Returns {"correct": int, "total": int, "rows": [...]}. `total` is always the number of questions.
    """
    if len(vectors) != len(dataset):
        raise ValueError(f"{len(vectors)} vectors for {len(dataset)} questions")
    rows = []
    for index, item in enumerate(dataset):
        position, similarity = nearest_neighbour(vectors, index)
        neighbour = dataset[position]
        rows.append(
            {
                "id": item["id"],
                "label": item["label"],
                "neighbour_id": neighbour["id"],
                "neighbour_label": neighbour["label"],
                "similarity": similarity,
                "correct": neighbour["label"] == item["label"],
            }
        )
    return {"correct": sum(row["correct"] for row in rows), "total": len(rows), "rows": rows}


def format_score(score):
    return f"{score['correct']} of {score['total']}"


def review_errors(score, dataset):
    """The questions whose nearest neighbour has a different label, with both texts, for review by hand."""
    texts = {item["id"]: item["text"] for item in dataset}
    return [
        {**row, "text": texts[row["id"]], "neighbour_text": texts[row["neighbour_id"]]}
        for row in score["rows"]
        if not row["correct"]
    ]


# --------------------------------------------------------------------------------------
# Part 5: the pairs table and the report text
# --------------------------------------------------------------------------------------


def score_pairs(pairs, embed_vectors, bow_vectors):
    """Cosine similarity of each pair under both methods.

    The two lists hold two vectors per pair, in file order: [a0, b0, a1, b1, ...].
    """
    if len(embed_vectors) != 2 * len(pairs) or len(bow_vectors) != 2 * len(pairs):
        raise ValueError("expected two vectors per pair for each method")
    rows = []
    for number, pair in enumerate(pairs):
        left, right = 2 * number, 2 * number + 1
        rows.append(
            {
                "id": pair["id"],
                "kind": pair["kind"],
                "bag_of_words": cosine(bow_vectors[left], bow_vectors[right]),
                "embedding": cosine(embed_vectors[left], embed_vectors[right]),
            }
        )
    return rows


def format_pairs_table(rows):
    lines = [f"  {'pair':<6} {'kind':<13} {'bag of words':>12} {'embedding':>10}"]
    for row in rows:
        lines.append(f"  {row['id']:<6} {row['kind']:<13} {row['bag_of_words']:>12.3f} {row['embedding']:>10.3f}")
    return "\n".join(lines)


def format_neighbours(score):
    lines = []
    for row in score["rows"]:
        mark = "ok " if row["correct"] else "ERR"
        lines.append(
            f"  {row['id']} {row['label']:<8} -> {row['neighbour_id']} {row['neighbour_label']:<8} "
            f"cosine {row['similarity']:.3f}  {mark}"
        )
    return "\n".join(lines)


def format_errors(errors, method):
    if not errors:
        return f"  {method}: no questions to review (every nearest neighbour had the same label)"
    lines = []
    for error in errors:
        lines.append(f"  {method}: {error['id']} (gold {error['label']}) had {error['neighbour_id']} "
                     f"(gold {error['neighbour_label']}) as its nearest neighbour")
        lines.append(f"      {error['id']}: {error['text']}")
        lines.append(f"      {error['neighbour_id']}: {error['neighbour_text']}")
    return "\n".join(lines)


# --------------------------------------------------------------------------------------
# Part 6: reading a vector out of the SDK's tensor
# --------------------------------------------------------------------------------------


def decode_float32(shape, data):
    """Turn the SDK's tensor (a shape and raw little-endian float32 bytes) into a list of floats.

    Only a one-dimensional tensor is accepted: one vector per input text.
    """
    if len(shape) != 1 or shape[0] < 1:
        raise ValueError(f"expected a one-dimensional embedding, got shape {list(shape)}")
    expected = 4 * shape[0]
    if len(data) != expected:
        raise ValueError(f"expected {expected} bytes for shape {list(shape)}, got {len(data)}")
    return list(struct.unpack(f"<{shape[0]}f", data))
