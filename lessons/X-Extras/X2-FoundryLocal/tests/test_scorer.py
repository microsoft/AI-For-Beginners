"""Offline tests for the X2-FoundryLocal helper. They need no model, no SDK and no network.

Run them from the lesson folder:

    python -m unittest discover -s tests -v
"""

import contextlib
import io
import sys
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

LESSON = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(LESSON))

import foundry_local_labeller as fl  # noqa: E402

SDK_WAS_IMPORTED_BY_HELPER = "foundry_local_sdk" in sys.modules
REPO_ROOT = LESSON.parents[2]  # lessons/X-Extras/X2-FoundryLocal -> repository root


def perfect_answers(dataset):
    return {item["id"]: item["label"] for item in dataset}


class DatasetTests(unittest.TestCase):
    def setUp(self):
        self.dataset = fl.load_dataset()

    def test_twenty_questions_four_per_label(self):
        self.assertEqual(len(self.dataset), 20)
        for label in fl.LABELS:
            with self.subTest(label=label):
                self.assertEqual(sum(item["label"] == label for item in self.dataset), 4)

    def test_ids_are_q01_to_q20(self):
        self.assertEqual([item["id"] for item in self.dataset], [f"q{n:02d}" for n in range(1, 21)])

    def test_questions_carry_no_links_or_addresses(self):
        for item in self.dataset:
            with self.subTest(id=item["id"]):
                self.assertNotIn("@", item["text"])
                self.assertNotIn("http", item["text"].lower())

    def test_check_dataset_rejects_bad_shapes(self):
        good = {"id": "a", "text": "A question?", "label": "setup"}
        bad_datasets = {
            "not a list": {"id": "a"},
            "empty": [],
            "missing key": [{"id": "a", "text": "x"}],
            "duplicate id": [good, dict(good)],
            "unknown label": [{**good, "label": "billing"}],
            "blank text": [{**good, "text": "  "}],
        }
        for name, dataset in bad_datasets.items():
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    fl.check_dataset(dataset)


class NormaliseTests(unittest.TestCase):
    def test_table(self):
        cases = {
            "setup": "setup",
            "  Setup. ": "setup",
            "**Notebook**": "notebook",
            "- ethics": "ethics",
            "OTHER\n": "other",
            "concept, because it asks how things work": "concept",
            "Label: setup": "label",
            "": "",
            "   ": "",
            "123": "",
            None: "",
            5: "",
        }
        for raw, expected in cases.items():
            with self.subTest(raw=raw):
                self.assertEqual(fl.normalise_answer(raw), expected)


class ScoreTests(unittest.TestCase):
    def setUp(self):
        self.dataset = fl.load_dataset()

    def test_perfect_score_and_diagonal_confusion(self):
        score = fl.score_labels(perfect_answers(self.dataset), self.dataset)
        self.assertEqual((score["correct"], score["total"], score["invalid"]), (20, 20, 0))
        for label in fl.LABELS:
            self.assertEqual(score["confusion"][label][label], 4)

    def test_result_has_exactly_the_contract_keys_and_no_percentage(self):
        score = fl.score_labels(perfect_answers(self.dataset), self.dataset)
        self.assertEqual(set(score), {"correct", "total", "invalid", "confusion"})
        self.assertNotIn("%", fl.format_score(score))
        self.assertIn("20 of 20", fl.format_score(score))

    def test_always_answering_one_label(self):
        score = fl.score_labels({item["id"]: "setup" for item in self.dataset}, self.dataset)
        self.assertEqual((score["correct"], score["total"], score["invalid"]), (4, 20, 0))
        self.assertEqual(score["confusion"]["ethics"]["setup"], 4)

    def test_empty_and_unusable_answers_are_invalid_but_stay_in_the_total(self):
        answers = perfect_answers(self.dataset)
        answers["q01"] = ""
        answers["q02"] = "I am not sure"  # first word "i" is not a label
        answers["q03"] = None
        score = fl.score_labels(answers, self.dataset)
        self.assertEqual((score["correct"], score["total"], score["invalid"]), (17, 20, 3))
        self.assertEqual(score["confusion"]["setup"]["invalid"], 1)
        self.assertEqual(score["confusion"]["notebook"]["invalid"], 1)
        self.assertEqual(score["confusion"]["concept"]["invalid"], 1)

    def test_missing_ids_are_invalid(self):
        answers = perfect_answers(self.dataset)
        del answers["q20"]
        score = fl.score_labels(answers, self.dataset)
        self.assertEqual((score["correct"], score["total"], score["invalid"]), (19, 20, 1))

    def test_list_form_in_dataset_order(self):
        score = fl.score_labels([item["label"] for item in self.dataset], self.dataset)
        self.assertEqual(score["correct"], 20)

    def test_normalising_happens_inside_the_scorer(self):
        answers = perfect_answers(self.dataset)
        answers["q01"] = " Setup. "
        answers["q02"] = "Label: notebook"  # a chatty answer does not count
        score = fl.score_labels(answers, self.dataset)
        self.assertEqual((score["correct"], score["invalid"]), (19, 1))

    def test_every_confusion_row_sums_to_four_and_all_cells_exist(self):
        score = fl.score_labels({item["id"]: "other" for item in self.dataset}, self.dataset)
        for label in fl.LABELS:
            row = score["confusion"][label]
            self.assertEqual(set(row), {*fl.LABELS, fl.INVALID})
            self.assertEqual(sum(row.values()), 4)

    def test_deterministic(self):
        answers = {item["id"]: "concept" for item in self.dataset}
        self.assertEqual(fl.score_labels(answers, self.dataset), fl.score_labels(answers, self.dataset))

    def test_bad_inputs_raise(self):
        with self.assertRaises(ValueError):
            fl.score_labels({"q99": "setup"}, self.dataset)  # id that is not in the dataset
        with self.assertRaises(ValueError):
            fl.score_labels(["setup"], self.dataset)  # wrong number of answers
        with self.assertRaises(TypeError):
            fl.score_labels("setup", self.dataset)
        with self.assertRaises(ValueError):
            fl.score_labels({}, [])

    def test_review_errors_lists_only_the_wrong_answers(self):
        answers = perfect_answers(self.dataset)
        answers["q04"] = "concept"
        answers["q05"] = "no idea"
        errors = fl.review_errors(answers, self.dataset)
        self.assertEqual([error["id"] for error in errors], ["q04", "q05"])
        self.assertEqual(errors[0]["expected"], "ethics")
        self.assertEqual(errors[0]["predicted"], "concept")
        self.assertEqual(errors[1]["predicted"], fl.INVALID)
        self.assertEqual(errors[1]["raw"], "no idea")

    def test_confusion_table_has_a_row_per_label(self):
        score = fl.score_labels(perfect_answers(self.dataset), self.dataset)
        lines = fl.format_confusion(score).splitlines()
        self.assertEqual(len(lines), 1 + len(fl.LABELS))
        self.assertTrue(lines[1].startswith("setup"))


class LookupTests(unittest.TestCase):
    def test_hit_has_exactly_title_and_path(self):
        result = fl.lookup_lesson("perceptron")
        self.assertEqual(result, {"title": "Perceptron", "path": "lessons/3-NeuralNetworks/03-Perceptron/README.md"})

    def test_matches_whole_words_and_plurals(self):
        self.assertEqual(fl.lookup_lesson("CNNs")["path"], "lessons/4-ComputerVision/07-ConvNets/README.md")
        self.assertEqual(fl.lookup_lesson("how do GANs work?")["path"], "lessons/4-ComputerVision/10-GANs/README.md")

    def test_longer_match_beats_shorter_match(self):
        self.assertEqual(fl.lookup_lesson("multi-layered perceptron")["path"],
                         "lessons/3-NeuralNetworks/04-OwnFramework/README.md")

    def test_every_title_finds_its_own_lesson(self):
        for title, path, _keywords in fl.LESSONS:
            with self.subTest(title=title):
                self.assertLessEqual(len(title), fl.MAX_TOPIC_LENGTH)
                self.assertEqual(fl.lookup_lesson(title), {"title": title, "path": path})

    def test_no_match_is_an_error_result(self):
        self.assertEqual(fl.lookup_lesson("quantum cooking"), {"error": "no lesson found for that topic"})

    def test_bad_topics_are_error_results_not_exceptions(self):
        for topic in (None, 5, ["perceptron"], b"perceptron", "", "   ", "x" * 61):
            with self.subTest(topic=topic):
                self.assertEqual(list(fl.lookup_lesson(topic)), ["error"])

    def test_length_limits(self):
        self.assertIn("title", fl.lookup_lesson("perceptron".ljust(60)))  # 60 characters is allowed
        self.assertIn("error", fl.lookup_lesson("perceptron".ljust(61)))
        self.assertIn("error", fl.lookup_lesson(""))

    def test_no_file_or_network_access(self):
        with mock.patch("builtins.open", side_effect=AssertionError("file access")), \
                mock.patch("socket.socket", side_effect=AssertionError("network access")):
            self.assertIn("title", fl.lookup_lesson("perceptron"))


class LessonTableTests(unittest.TestCase):
    def test_table_is_consistent(self):
        titles = [title for title, _path, _keywords in fl.LESSONS]
        paths = [path for _title, path, _keywords in fl.LESSONS]
        self.assertEqual(len(set(titles)), len(titles))
        self.assertEqual(len(set(paths)), len(paths))
        for _title, _path, keywords in fl.LESSONS:
            for keyword in keywords:
                self.assertEqual(keyword, keyword.lower())

    @unittest.skipUnless((REPO_ROOT / "README.md").is_file(), "needs the course repository around this folder")
    def test_table_matches_the_course_readme_and_the_files_exist(self):
        readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        for title, path, _keywords in fl.LESSONS:
            with self.subTest(title=title):
                self.assertIn(f"[{title}]", readme)
                self.assertTrue((REPO_ROOT / path).is_file(), path)


class ToolArgumentTests(unittest.TestCase):
    def test_valid_arguments(self):
        self.assertEqual(fl.parse_tool_arguments('{"topic": "perceptron"}'), {"topic": "perceptron"})
        self.assertEqual(fl.parse_tool_arguments({"topic": "perceptron"}), {"topic": "perceptron"})
        self.assertEqual(fl.parse_tool_arguments('{"topic": "' + "a" * 60 + '"}'), {"topic": "a" * 60})

    def test_malformed_arguments_are_rejected(self):
        bad = [
            None, "", "not json", "null", "[]", "{}", '"perceptron"',
            '{"topic": 5}', '{"topic": null}', '{"topic": ""}', '{"topic": "   "}',
            '{"topic": "x", "extra": 1}', '{"Topic": "x"}', '{"topic": "' + "a" * 61 + '"}',
        ]
        for raw in bad:
            with self.subTest(raw=raw):
                with self.assertRaises(fl.ToolArgumentError):
                    fl.parse_tool_arguments(raw)

    def test_the_lookup_runs_only_for_valid_calls(self):
        sentinel = {"title": "T", "path": "lessons/p/README.md"}
        with mock.patch.object(fl, "lookup_lesson", return_value=sentinel) as lookup:
            self.assertEqual(fl.run_tool_call("lookup_lesson", '{"topic": "perceptron"}'), sentinel)
            lookup.assert_called_once_with("perceptron")
        bad_calls = [
            ("lookup_lesson", "not json"),
            ("lookup_lesson", "{}"),
            ("lookup_lesson", '{"topic": 5}'),
            ("lookup_lesson", '{"topic": "x", "extra": true}'),
            ("lookup_lesson", '{"topic": "' + "a" * 61 + '"}'),
            ("delete_everything", '{"topic": "perceptron"}'),
            (None, '{"topic": "perceptron"}'),
        ]
        for name, raw in bad_calls:
            with self.subTest(name=name, raw=raw):
                with mock.patch.object(fl, "lookup_lesson") as lookup:
                    result = fl.run_tool_call(name, raw)
                    lookup.assert_not_called()
                self.assertEqual(list(result), ["error"])

    def test_answer_uses_result(self):
        result = fl.lookup_lesson("perceptron")
        self.assertTrue(fl.answer_uses_result("Look in lessons/3-NeuralNetworks/03-Perceptron.", result))
        self.assertTrue(fl.answer_uses_result("Open 03-PERCEPTRON first.", result))
        self.assertFalse(fl.answer_uses_result("I'm sorry, but I can't assist with that request.", result))
        self.assertFalse(fl.answer_uses_result("03-Perceptron", {"error": "no lesson found for that topic"}))
        self.assertFalse(fl.answer_uses_result(None, result))


def variant(variant_id, device="CPU", size=500, licence="apache-2.0", cached=False, task="chat-completion"):
    runtime = SimpleNamespace(device_type=SimpleNamespace(value=device), execution_provider="TestProvider")
    info = SimpleNamespace(runtime=runtime, file_size_mb=size, license=licence, publisher="Test", task=task)
    return SimpleNamespace(id=variant_id, info=info, is_cached=cached, is_loaded=False, supports_tool_calling=True,
                           load=mock.Mock(), unload=mock.Mock())


class VariantChoiceTests(unittest.TestCase):
    def test_only_cpu_variants_are_chosen(self):
        entry = SimpleNamespace(variants=[variant("gpu:1", device="GPU", size=100)])
        self.assertIsNone(fl.choose_variant(entry))

    def test_a_downloaded_variant_beats_a_smaller_one(self):
        entry = SimpleNamespace(variants=[variant("small:1", size=100), variant("cached:1", size=900, cached=True)])
        self.assertEqual(fl.choose_variant(entry).id, "cached:1")

    def test_smallest_then_id_when_nothing_is_downloaded(self):
        entry = SimpleNamespace(variants=[variant("b:1", size=300), variant("a:1", size=300), variant("c:1", size=200)])
        self.assertEqual(fl.choose_variant(entry).id, "c:1")
        entry = SimpleNamespace(variants=[variant("b:1", size=300), variant("a:1", size=300)])
        self.assertEqual(fl.choose_variant(entry).id, "a:1")

    def test_licence_check(self):
        for licence in ("apache-2.0", "MIT", " Apache-2.0 "):
            with self.subTest(licence=licence):
                self.assertEqual(fl.admission_problems(variant("v:1", licence=licence)), [])
        for licence in ("proprietary", "", None):
            with self.subTest(licence=licence):
                self.assertEqual(len(fl.admission_problems(variant("v:1", licence=licence))), 1)

    def test_only_text_chat_tasks_are_allowed(self):
        for task in ("chat-completion", "coding"):
            with self.subTest(task=task):
                self.assertEqual(fl.admission_problems(variant("v:1", task=task)), [])
        for task in ("automatic-speech-recognition", "embeddings", "vision-language-chat", None):
            with self.subTest(task=task):
                self.assertEqual(len(fl.admission_problems(variant("v:1", task=task))), 1)

    def test_python_version_guard(self):
        for version in ((3, 11, 0), (3, 13, 14), (3, 14, 2)):
            with self.subTest(version=version):
                self.assertIsNone(fl.python_problem(version))
        for version in ((3, 10, 9), (3, 15, 0), (4, 0, 0)):
            with self.subTest(version=version):
                self.assertIn("not supported", fl.python_problem(version))


class AdapterDecisionTests(unittest.TestCase):
    """What FoundryLocalModel decides, tested with fake catalogue objects (no SDK, no model)."""

    def make_adapter(self, entries, alias="wanted"):
        adapter = fl.FoundryLocalModel(alias)
        manager = SimpleNamespace(
            catalog=SimpleNamespace(
                list_models=lambda: entries,
                get_model=lambda name: next((entry for entry in entries if entry.alias == name), None),
            ),
            close=mock.Mock(),
        )
        adapter._start_sdk = lambda: setattr(adapter, "_manager", manager)
        return adapter, manager

    def test_a_missing_alias_is_a_clear_skip(self):
        adapter, _manager = self.make_adapter([SimpleNamespace(alias="other", variants=[variant("o:1")])])
        with self.assertRaisesRegex(fl.ModelUnavailable, "not in the live catalogue"):
            adapter.start()

    def test_an_alias_without_a_cpu_variant_is_a_skip(self):
        adapter, _manager = self.make_adapter([SimpleNamespace(alias="wanted", variants=[variant("w:1", device="GPU")])])
        with self.assertRaisesRegex(fl.ModelUnavailable, "no CPU variant"):
            adapter.start()

    def test_a_model_with_a_disallowed_licence_is_refused(self):
        adapter, _manager = self.make_adapter(
            [SimpleNamespace(alias="wanted", variants=[variant("w:1", licence="proprietary")])])
        with self.assertRaisesRegex(fl.ModelUnavailable, "not allowed"):
            adapter.start()

    def test_start_describes_the_chosen_variant(self):
        entry = SimpleNamespace(alias="wanted", variants=[variant("w-big:1", size=900), variant("w-small:1", size=300)])
        adapter, _manager = self.make_adapter([entry])
        card = adapter.start()
        self.assertEqual((card["alias"], card["variant"], card["size_mb"], card["cached"]), ("wanted", "w-small:1", 300, False))
        self.assertEqual((card["device"], card["licence"], card["task"]), ("CPU", "apache-2.0", "chat-completion"))

    def test_the_list_is_smallest_first_and_hides_models_that_cannot_chat(self):
        entries = [
            SimpleNamespace(alias="big", variants=[variant("big:1", size=900)]),
            SimpleNamespace(alias="speech", variants=[variant("speech:1", size=50, task="automatic-speech-recognition")]),
            SimpleNamespace(alias="gpu-only", variants=[variant("gpu:1", device="GPU", size=60)]),
            SimpleNamespace(alias="closed", variants=[variant("closed:1", size=70, licence="proprietary")]),
            SimpleNamespace(alias="small", variants=[variant("small:1", size=300)]),
        ]
        adapter, _manager = self.make_adapter(entries)
        self.assertEqual([row["alias"] for row in adapter.list_cpu_models()], ["small", "big"])

    def test_load_refuses_when_the_model_is_not_downloaded(self):
        chosen = variant("w:1", cached=False)
        adapter, _manager = self.make_adapter([])
        adapter._variant = chosen
        with self.assertRaisesRegex(fl.ModelUnavailable, "not downloaded"):
            adapter.load()
        chosen.load.assert_not_called()

    def test_load_runs_for_a_downloaded_model(self):
        chosen = variant("w:1", cached=True)
        adapter, _manager = self.make_adapter([])
        adapter._variant = chosen
        adapter.load()
        chosen.load.assert_called_once_with()

    def test_close_unloads_once_and_is_safe_to_repeat(self):
        chosen = variant("w:1", cached=True)
        chosen.is_loaded = True
        adapter, manager = self.make_adapter([])
        adapter._variant, adapter._manager = chosen, manager
        adapter.close()
        adapter.close()
        chosen.unload.assert_called_once_with()
        manager.close.assert_called_once_with()

    def test_a_model_that_cannot_call_tools_is_a_skip_for_the_tool_demo(self):
        chosen = variant("w:1", cached=True)
        chosen.supports_tool_calling = False
        adapter, _manager = self.make_adapter([])
        adapter._variant = chosen
        with self.assertRaisesRegex(fl.ModelUnavailable, "tool calling"):
            adapter.ask_with_tool("Which lesson covers the perceptron?")


class FakeModel:
    """Stands in for FoundryLocalModel: it needs no SDK and no model."""

    def __init__(self, answer="setup", cached=True, tool_outcome=None):
        self.answer = answer
        self.cached = cached
        self.calls = []
        self.downloads = 0
        self.loads = 0
        self.tool_outcome = tool_outcome

    def start(self):
        return {"alias": "fake-model", "variant": "fake-model-cpu:1", "task": "chat-completion", "device": "CPU",
                "execution_provider": "Fake", "size_mb": 123, "licence": "apache-2.0", "publisher": "Test",
                "cached": self.cached, "supports_tool_calling": True}

    @property
    def is_cached(self):
        return self.cached or self.downloads > 0

    def download(self, progress=None):
        self.downloads += 1

    def load(self):
        self.loads += 1

    def complete(self, system, user, max_output_tokens=16):
        self.calls.append((system, user, max_output_tokens))
        return fl.Completion(text=self.answer, seconds=0.5, prompt_tokens=10, completion_tokens=2, finish_reason="stop")

    def ask_with_tool(self, question, max_output_tokens=200):
        return self.tool_outcome


def run_cli(model, *argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out), mock.patch.object(fl, "sdk_version", return_value="test"):
        code = fl.run_lesson(model, fl.build_parser().parse_args(["--alias", "fake-model", *argv]))
    return code, out.getvalue()


class LabellingLoopTests(unittest.TestCase):
    def test_one_fresh_call_per_question_with_the_system_prompt(self):
        dataset = fl.load_dataset()
        model = FakeModel("setup")
        run = fl.label_questions(model, dataset)
        self.assertEqual(len(model.calls), 20)
        self.assertEqual(model.calls[0][0], fl.SYSTEM_PROMPT)
        self.assertIn(dataset[0]["text"], model.calls[0][1])
        self.assertEqual(model.calls[0][2], 16)
        self.assertEqual(fl.score_labels(run["answers"], dataset)["correct"], 4)

    def test_summary_reports_tokens_only_when_every_call_has_them(self):
        calls = [{"seconds": 1.0, "prompt_tokens": 10, "completion_tokens": 2},
                 {"seconds": 3.0, "prompt_tokens": 12, "completion_tokens": 3}]
        summary = fl.summarise_calls(calls)
        self.assertEqual((summary["total_seconds"], summary["median_seconds"], summary["max_seconds"]), (4.0, 2.0, 3.0))
        self.assertEqual((summary["prompt_tokens"], summary["completion_tokens"]), (22, 5))
        calls[1]["prompt_tokens"] = None
        self.assertIsNone(fl.summarise_calls(calls)["prompt_tokens"])
        self.assertEqual(fl.summarise_calls([])["calls"], 0)


class ConsentTests(unittest.TestCase):
    def test_no_download_without_consent(self):
        model = FakeModel(cached=False)
        code, output = run_cli(model)
        self.assertEqual(code, fl.EXIT_SKIPPED)
        self.assertEqual((model.downloads, model.loads, model.calls), (0, 0, []))
        self.assertIn("Nothing has been downloaded", output)
        self.assertIn("123 MB", output)

    def test_download_happens_once_and_only_with_consent(self):
        model = FakeModel(cached=False, tool_outcome={"tool_call": None, "tool_result": None, "final_text": "", "steps": []})
        run_cli(model, "--consent-download", "--skip-tool")
        self.assertEqual((model.downloads, model.loads), (1, 1))

    def test_a_downloaded_model_needs_no_consent(self):
        model = FakeModel(cached=True)
        code, output = run_cli(model, "--skip-tool")
        self.assertEqual(code, fl.EXIT_OK)
        self.assertEqual((model.downloads, model.loads), (0, 1))
        self.assertIn("Score: 4 of 20 correct", output)

    def test_limit_changes_the_denominator(self):
        model = FakeModel("setup")
        _code, output = run_cli(model, "--skip-tool", "--limit", "5")
        self.assertIn("of 5 correct", output)

    def test_download_facts_show_size_and_licence_but_never_the_folder_path(self):
        card = FakeModel().start()
        facts = fl.download_facts(card, r"C:\Users\someone\models")
        self.assertIn("123 MB", facts)
        self.assertIn("apache-2.0", facts)
        self.assertIn("the cache folder you chose", facts)
        self.assertNotIn("someone", facts)
        self.assertIn("default model cache folder", fl.download_facts(card, None))

    def test_progress_is_printed_once_per_ten_percent(self):
        out = io.StringIO()
        show = fl.progress_printer()
        with contextlib.redirect_stdout(out):
            for percent in (0, 3, 9.9, 10, 12, 55, 100):
                show(percent)
        self.assertEqual(out.getvalue().splitlines(),
                         ["  downloaded 0%", "  downloaded 10%", "  downloaded 55%", "  downloaded 100%"])

    def test_a_prompt_file_replaces_the_built_in_prompt(self):
        model = FakeModel("setup")
        with mock.patch.object(fl.Path, "read_text", return_value="  My own prompt.\n"):
            run_cli(model, "--skip-tool", "--limit", "2", "--system-prompt-file", "my_prompt.txt")
        self.assertEqual({call[0] for call in model.calls[1:]}, {"My own prompt."})  # call 0 is the chat completion

    def test_an_empty_prompt_file_is_rejected_before_the_model_starts(self):
        model = FakeModel("setup")
        with mock.patch.object(fl.Path, "read_text", return_value="  \n"):
            with self.assertRaises(ValueError):
                run_cli(model, "--skip-tool", "--system-prompt-file", "empty.txt")
        self.assertEqual(model.calls, [])

    def test_a_tool_round_trip_without_a_call_is_a_failure(self):
        outcome = {"tool_call": None, "tool_result": None, "final_text": "", "steps": []}
        code, output = run_cli(FakeModel(tool_outcome=outcome))
        self.assertEqual(code, fl.EXIT_FAILED)
        self.assertIn("did not complete", output)

    def test_a_complete_tool_round_trip(self):
        result = fl.lookup_lesson("perceptron")
        outcome = {"tool_call": {"name": "lookup_lesson", "arguments": '{"topic": "perceptron"}'}, "tool_result": result,
                   "final_text": "See 03-Perceptron.", "steps": [{"step": "tool_call", "seconds": 1.0,
                                                                   "prompt_tokens": 5, "completion_tokens": 3}]}
        code, output = run_cli(FakeModel(tool_outcome=outcome))
        self.assertEqual(code, fl.EXIT_OK)
        self.assertIn("mentions the lesson folder or path from the tool result: True", output)


class CommandLineTests(unittest.TestCase):
    def test_alias_is_required_unless_listing(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as stop:
            fl.main([])
        self.assertEqual(stop.exception.code, 2)

    def test_limit_must_be_positive(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            fl.main(["--alias", "x", "--limit", "0"])


class PackagingTests(unittest.TestCase):
    def test_requirements_pin_exactly_the_sdk(self):
        lines = (LESSON / "requirements.txt").read_text(encoding="utf-8").splitlines()
        self.assertEqual(lines, ['foundry-local-sdk==2.4.1; python_version < "3.15"'])

    def test_importing_the_helper_does_not_import_the_sdk(self):
        self.assertFalse(SDK_WAS_IMPORTED_BY_HELPER)


if __name__ == "__main__":
    unittest.main()
