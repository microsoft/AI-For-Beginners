import tempfile
import unittest
from pathlib import Path

from notebook_security_sarif import (
    filter_notebook_security_results,
    notebook_path,
)


class NotebookSecuritySarifTests(unittest.TestCase):
    def setUp(self):
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.repository_root = Path(self.temporary_directory.name)
        (self.repository_root / "lessons").mkdir()

    def tearDown(self):
        self.temporary_directory.cleanup()

    def test_normalizes_notebook_file_urls(self):
        notebook = self.repository_root / "lessons" / "example notebook.ipynb"
        notebook.touch()

        self.assertEqual(
            notebook_path(notebook.as_uri(), self.repository_root),
            "lessons/example notebook.ipynb",
        )

    def test_rejects_paths_outside_repository_and_non_notebooks(self):
        outside = self.repository_root.parent / "outside.ipynb"
        python_file = self.repository_root / "lessons" / "source.py"

        self.assertIsNone(notebook_path(outside.as_uri(), self.repository_root))
        self.assertIsNone(notebook_path(python_file.as_uri(), self.repository_root))
        self.assertIsNone(
            notebook_path("https://example.com/data.ipynb", self.repository_root)
        )

    def test_keeps_security_findings_and_normalizes_locations(self):
        notebook = self.repository_root / "lessons" / "example.ipynb"
        notebook.touch()
        report = {
            "version": "2.1.0",
            "runs": [
                {
                    "originalUriBaseIds": {"ROOT": {"uri": self.repository_root.as_uri()}},
                    "artifacts": [
                        {"location": {"uri": notebook.as_uri()}},
                    ],
                    "results": [
                        {
                            "ruleId": "S301",
                            "locations": [
                                {
                                    "physicalLocation": {
                                        "artifactLocation": {
                                            "uri": notebook.as_uri(),
                                            "uriBaseId": "ROOT",
                                        },
                                        "region": {"startLine": 3},
                                    }
                                }
                            ],
                        },
                        {
                            "ruleId": "invalid-syntax",
                            "locations": [
                                {
                                    "physicalLocation": {
                                        "artifactLocation": {
                                            "uri": notebook.as_uri()
                                        }
                                    }
                                }
                            ],
                        },
                    ],
                }
            ],
        }

        filter_notebook_security_results(report, self.repository_root)

        run = report["runs"][0]
        self.assertEqual(len(run["results"]), 1)
        location = run["results"][0]["locations"][0]["physicalLocation"]
        self.assertEqual(location["artifactLocation"]["uri"], "lessons/example.ipynb")
        self.assertNotIn("uriBaseId", location["artifactLocation"])
        self.assertNotIn("originalUriBaseIds", run)
        self.assertEqual(
            run["artifacts"][0]["location"]["uri"],
            "lessons/example.ipynb",
        )

    def test_discards_findings_outside_notebooks(self):
        source = self.repository_root / "lessons" / "source.py"
        source.touch()
        report = {
            "version": "2.1.0",
            "runs": [
                {
                    "results": [
                        {
                            "ruleId": "S301",
                            "locations": [
                                {
                                    "physicalLocation": {
                                        "artifactLocation": {"uri": source.as_uri()}
                                    }
                                }
                            ],
                        }
                    ]
                }
            ],
        }

        filter_notebook_security_results(report, self.repository_root)
        self.assertEqual(report["runs"][0]["results"], [])


if __name__ == "__main__":
    unittest.main()
