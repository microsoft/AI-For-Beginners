"""Exercise corrected notebook functions without importing heavy ML packages."""

import ast
import contextlib
import io
import json
import unittest
from pathlib import Path
from types import SimpleNamespace


ROOT = Path(__file__).resolve().parents[2]


def load_definitions(relative, names, namespace):
    notebook = json.loads((ROOT / relative).read_text(encoding="utf-8-sig"))
    found = set()
    for cell in notebook["cells"]:
        source = "".join(cell.get("source", []))
        if cell["cell_type"] != "code" or not any(
            f"def {name}(" in source or f"class {name}(" in source for name in names
        ):
            continue
        for node in ast.parse(source).body:
            if isinstance(node, (ast.ClassDef, ast.FunctionDef)) and node.name in names:
                module = ast.Module(body=[node], type_ignores=[])
                exec(compile(module, str(relative), "exec"), namespace)
                found.add(node.name)
    if found != set(names):
        raise AssertionError(f"Missing notebook definitions: {set(names) - found}")
    return namespace


class Scalar:
    def __init__(self, value):
        self.value = value
        self.grad = None
        self.data = self

    def zero_(self):
        self.value = 0

    def sub_(self, value):
        self.value -= value

    def __rmul__(self, other):
        return other * self.value


class LessonLogicTests(unittest.TestCase):
    def network(self):
        namespace = load_definitions(
            Path("lessons") / "3-NeuralNetworks" / "05-Frameworks" / "IntroPyTorch.ipynb",
            ["Network"], {"torch": SimpleNamespace(no_grad=contextlib.nullcontext)},
        )
        network = namespace["Network"].__new__(namespace["Network"])
        network.W, network.b = Scalar(2), Scalar(1)
        network.W.grad, network.b.grad = Scalar(3), Scalar(4)
        return network

    def test_zero_grad_preserves_parameters(self):
        network = self.network()
        network.zero_grad()
        self.assertEqual((network.W.value, network.b.value), (2, 1))
        self.assertEqual((network.W.grad.value, network.b.grad.value), (0, 0))
        network.W.grad = network.b.grad = None
        network.zero_grad()
        self.assertEqual((network.W.value, network.b.value), (2, 1))

    def test_parameter_update_uses_both_gradients(self):
        network = self.network()
        network.update(lr=0.1)
        self.assertAlmostEqual(network.W.value, 1.7)
        self.assertAlmostEqual(network.b.value, 0.6)

    def queens(self):
        namespace = load_definitions(
            Path("lessons") / "6-Other" / "21-GeneticAlgorithms" / "Genetic.ipynb",
            ["checkbeats", "nqueens"], {},
        )
        return namespace["nqueens"]

    def test_queens_respects_board_size_and_silent_mode(self):
        board = []
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            solved = self.queens()(board, 4, False)
        self.assertTrue(solved)
        self.assertEqual(len(board), 4)
        self.assertEqual(len(set(board)), 4)
        for row, column in enumerate(board):
            for other_row in range(row):
                self.assertNotEqual(abs(column - board[other_row]), row - other_row)
        self.assertEqual(output.getvalue(), "")

    def test_impossible_queens_board_backtracks_cleanly(self):
        board = []
        self.assertFalse(self.queens()(board, 2, False))
        self.assertEqual(board, [])


if __name__ == "__main__":
    unittest.main()
