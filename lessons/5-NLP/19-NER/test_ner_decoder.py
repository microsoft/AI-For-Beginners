"""Check the lesson and notebook decoders against seqeval's entity boundaries."""

import ast
import json
from pathlib import Path
import re
import unittest

from seqeval.metrics import f1_score
from seqeval.metrics.sequence_labeling import get_entities


ROOT = Path(__file__).resolve().parent


def load_decoders():
    notebook = json.loads((ROOT / "NER-PyTorch.ipynb").read_text(encoding="utf-8"))
    sources = [
        "".join(cell["source"])
        for cell in notebook["cells"]
        if cell["cell_type"] == "code"
        and "def tags_to_entities(" in "".join(cell["source"])
    ]
    sources.extend(
        source for source in re.findall(
            r"```python\n(.*?)```",
            (ROOT / "README.md").read_text(encoding="utf-8"),
            re.DOTALL,
        ) if "def tags_to_entities(" in source
    )
    decoders = []
    for source in sources:
        function = next(
            node for node in ast.parse(source).body
            if isinstance(node, ast.FunctionDef) and node.name == "tags_to_entities"
        )
        namespace = {}
        exec(compile(ast.Module(body=[function], type_ignores=[]), "<decoder>", "exec"), namespace)
        decoders.append(namespace["tags_to_entities"])
    if len(decoders) != 2:
        raise AssertionError("Expected one decoder each in the notebook and README")
    return decoders


class DecoderTests(unittest.TestCase):
    def assert_decodes(self, words, tags, expected):
        scored = [
            (label, " ".join(words[start:end + 1]))
            for label, start, end in get_entities(tags)
        ]
        self.assertEqual(scored, expected)
        for decoder in load_decoders():
            with self.subTest(decoder=decoder, tags=tags):
                self.assertEqual(decoder(words, tags), expected)

    def test_orphan_inside_tag_after_outside(self):
        self.assert_decodes(
            ["met", "Angela", "Merkel", "."],
            ["O", "I-PER", "I-PER", "O"],
            [("PER", "Angela Merkel")],
        )
        self.assertEqual(
            f1_score([["O", "B-PER", "I-PER", "O"]], [["O", "I-PER", "I-PER", "O"]]),
            1.0,
        )

    def test_orphan_at_start_and_type_change(self):
        self.assert_decodes(
            ["Angela", "Merkel", "United", "Nations"],
            ["I-PER", "I-PER", "I-ORG", "I-ORG"],
            [("PER", "Angela Merkel"), ("ORG", "United Nations")],
        )

    def test_adjacent_begin_tags_and_final_entity(self):
        self.assert_decodes(
            ["Angela", "Satya", "Nadella"],
            ["B-PER", "B-PER", "I-PER"],
            [("PER", "Angela"), ("PER", "Satya Nadella")],
        )

    def test_outside_and_empty_sequences(self):
        self.assert_decodes(["no", "names"], ["O", "O"], [])
        self.assert_decodes([], [], [])


if __name__ == "__main__":
    unittest.main()
