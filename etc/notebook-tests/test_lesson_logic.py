"""Exercise corrected notebook functions without importing heavy ML packages."""

import ast
import contextlib
import io
import json
import random
import re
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
    def test_dqn_evaluation_reuses_held_out_seeds_and_stops_at_either_end_flag(self):
        created = []

        class Environment:
            def __init__(self):
                self.seeds = []
                self.closed = False

            def reset(self, *, seed):
                self.seeds.append(seed)
                self.stepped = False
                return seed, {}

            def step(self, action):
                if self.stepped:
                    raise AssertionError("Evaluation continued after the episode ended")
                self.stepped = True
                # Alternate task termination and a time-limit truncation.
                terminal = len(self.seeds) % 2 == 1
                return 0, float(self.seeds[-1]), terminal, not terminal, {}

            def close(self):
                self.closed = True

        def make(name, *, render_mode):
            self.assertEqual(name, "CartPole-v1")
            self.assertIsNone(render_mode)
            environment = Environment()
            created.append(environment)
            return environment

        def select_action(state, epsilon):
            self.assertEqual(epsilon, 0.0)
            return 0

        namespace = load_definitions(
            Path("lessons") / "6-Other" / "22-DeepRL" / "CartPole-DQN-PyTorch.ipynb",
            ["evaluate"],
            {"gym": SimpleNamespace(make=make), "select_action": select_action, "EVAL_SEED": 10000},
        )
        evaluate = namespace["evaluate"]
        first = evaluate(n_episodes=3)
        self.assertEqual(first, [10000.0, 10001.0, 10002.0])
        self.assertEqual(evaluate(n_episodes=3), first)
        self.assertEqual(evaluate(n_episodes=2, seed=20000), [20000.0, 20001.0])
        self.assertTrue(all(environment.closed for environment in created))
        self.assertEqual(created[0].seeds, [10000, 10001, 10002])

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

    def test_treasure_split_uses_supplied_values_even_after_queens(self):
        try:
            import numpy as np
        except ImportError:
            self.skipTest("The treasure split exercise needs NumPy")

        # Load definitions in notebook order, as a learner running both exercises would.
        namespace = load_definitions(
            Path("lessons") / "6-Other" / "21-GeneticAlgorithms" / "Genetic.ipynb",
            ["generate", "fit", "mutate", "xover", "evolve"],
            {"np": np, "random": random.Random(42), "S": np.array([1, 2, 3])},
        )
        # The first split balances [1, 2, 3]. Only the second balances [3, 2, 1].
        population = [np.array([1, 1, 0]), np.array([1, 0, 0])]
        best, history = namespace["evolve"](population, S=np.array([3, 2, 1]), n=1)
        self.assertEqual(history, [0])
        self.assertEqual(best.tolist(), [1, 0, 0])

        # An odd total keeps the loop running, using the treasure helpers on a new size.
        values = np.array([1, 2, 4, 8])
        population = [namespace["generate"](values) for _ in range(4)]
        best, history = namespace["evolve"](population, S=values, n=12)
        self.assertEqual(len(history), 12)
        self.assertTrue(np.isin(best, [0, 1]).all())
        costs = [namespace["fit"](split, values) for split in population]
        self.assertEqual(namespace["fit"](best, values), min(costs))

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

    def test_pytorch_segmentation_models_return_logits_for_the_loss_and_threshold(self):
        path = Path("lessons") / "4-ComputerVision" / "12-Segmentation" / "SemanticSegmentationPytorch.ipynb"
        notebook = json.loads((ROOT / path).read_text(encoding="utf-8-sig"))
        code = ["".join(cell["source"]) for cell in notebook["cells"] if cell["cell_type"] == "code"]
        models = {}
        for source in code:
            if "class SegNet(" in source or "class UNet(" in source:
                for node in ast.parse(source).body:
                    if isinstance(node, ast.ClassDef):
                        models[node.name] = ast.unparse(node).lower()
        self.assertEqual(sorted(models), ["SegNet", "UNet"])
        for name, text in models.items():
            # A sigmoid squeezes the scores into (0, 1), so a threshold of 0 would mark every pixel as foreground.
            self.assertFalse("sigmoid" in text, f"{name} applies a sigmoid, but the loss and mask threshold expect raw scores")
        combined = "\n".join(code)
        self.assertIn("nn.BCEWithLogitsLoss()", combined)
        thresholds = re.findall(r"\[0\]\s*>\s*([0-9.]+)\)\.float\(\)", combined)
        self.assertEqual(len(thresholds), 2, "expected one mask threshold per model")
        self.assertTrue(all(float(value) == 0 for value in thresholds), thresholds)


if __name__ == "__main__":
    unittest.main()
