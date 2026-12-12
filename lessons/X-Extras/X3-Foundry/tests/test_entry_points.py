"""Run each script as a real program, with no settings, to prove it stops early and says why.

OFFLINE TESTS: these tests never contact a Microsoft Foundry project. Each script is started in its own
process with the FOUNDRY_* settings removed, so it must stop before it signs in or sends anything. A dead local
proxy is also set, so that a request that slipped through would fail on this machine instead of leaving it.

Importing the Azure and OpenAI packages is slow the first time (a few seconds on a warm machine, up to a minute
on a cold one), so the processes are started together.
"""

import os
import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import _support as support  # noqa: E402
import foundry_common as fc  # noqa: E402

SCRIPTS = ("01_first_response.py", "03_prompt_agent.py", "04_agent_framework.py", "05_agent_skill.py")
DEAD_PROXY = "http://127.0.0.1:9"  # nothing listens on port 9
TIMEOUT_SECONDS = 300


def clean_environment(**extra):
    env = {key: value for key, value in os.environ.items() if not key.upper().startswith(("FOUNDRY_", "AZURE_"))}
    env.update(
        PYTHONUTF8="1",
        PYTHONIOENCODING="utf-8",
        PYTHONDONTWRITEBYTECODE="1",
        HTTP_PROXY=DEAD_PROXY,
        HTTPS_PROXY=DEAD_PROXY,
        ALL_PROXY=DEAD_PROXY,
    )
    env.update(extra)
    return env


def start(script, env):
    # The working directory is NOT the lesson folder: a script must not depend on where it is started from.
    return subprocess.Popen(
        [sys.executable, str(support.EXTRA_DIR / script)],
        cwd=support.EXTRA_DIR.parent,
        env=env,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
    )


class EntryPointTests(unittest.TestCase):
    results: dict = {}

    @classmethod
    def setUpClass(cls):
        scenarios = {
            "nothing set": clean_environment(),
            "only the endpoint set": clean_environment(FOUNDRY_PROJECT_ENDPOINT=support.ENDPOINT),
        }
        started = {(script, name): start(script, env) for script in SCRIPTS for name, env in scenarios.items()}
        for key, process in started.items():
            try:
                out, err = process.communicate(timeout=TIMEOUT_SECONDS)
            except subprocess.TimeoutExpired:
                process.kill()
                out, err = process.communicate()
                err = f"TIMED OUT after {TIMEOUT_SECONDS} s\n{err}"
            cls.results[key] = (process.returncode, out, err)

    def test_without_any_setting_each_script_exits_2_and_names_the_endpoint_variable(self):
        for script in SCRIPTS:
            with self.subTest(script=script):
                code, out, err = self.results[(script, "nothing set")]
                self.assertEqual(code, 2, err)
                self.assertIn("FOUNDRY_PROJECT_ENDPOINT is not set", err)
                self.assertNotIn("Traceback", err)
                self.assertEqual(out.strip(), fc.BANNER, "only the live-validation banner is printed")

    def test_with_only_the_endpoint_each_script_asks_for_the_deployment_name_and_offers_no_default(self):
        for script in SCRIPTS:
            with self.subTest(script=script):
                code, out, err = self.results[(script, "only the endpoint set")]
                self.assertEqual(code, 2, err)
                self.assertIn("FOUNDRY_MODEL_DEPLOYMENT is not set", err)
                self.assertIn("this extra has no default for it", err)
                self.assertNotIn("Traceback", err)
                self.assertNotIn(support.ENDPOINT, out + err, "the endpoint is never echoed")
                self.assertEqual(out.strip(), fc.BANNER)


if __name__ == "__main__":
    unittest.main()
