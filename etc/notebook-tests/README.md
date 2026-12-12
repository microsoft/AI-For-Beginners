# Reproducible notebook execution

This runner helps contributors show which notebook cells actually ran, using
which source revision and Python environment. It saves executed notebook copies
and a JSON report without replacing the source notebooks.

A successful execution is not proof of model quality. Review the learning
objectives, evaluation method and measured results as well as the execution
report. Translation folders are always excluded.

## Prepare an isolated environment

Use the Python version supported by the lesson you are reviewing. A virtual
environment keeps its packages separate from other lessons and from your system
Python. Install the lesson's compatible dependencies first, then the harness
tools from this folder.

For example, from the repository root in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Use your organization's approved package source or routing wrapper for installs.
Do not put internal package-feed URLs or credentials in requirements files.
The runner does not install packages or download PR code for you.

The harness tools do not include PyTorch, TensorFlow, datasets or model weights.
Use a separate environment for each incompatible dependency stack. Do not mix
the TensorFlow and PyTorch lesson environments simply to run all suites in one
command.

## Run a full notebook

First review the notebook code: executing it can download data, create files in
the lesson directory and access your environment. The runner is not a sandbox.
Each notebook gets a fresh kernel using the same Python executable that launches
the runner, regardless of the notebook's saved kernel name.

The source root can be this checkout or a separate checkout of the exact PR
revision. Choose a new evidence directory **outside** that checkout:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Use `--notebook` more than once to run several notebooks. Alternatively, select
one predefined suite:

| Suite | Source coverage | Related PR |
|---|---|---|
| `nlp` | Seven NLP PyTorch notebooks, including GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Lightning introduction | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim embeddings | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

These suites identify paths, not approved or merged implementations. A notebook
absent from the selected checkout fails explicitly instead of being skipped.
Point `--root` at the appropriate reviewed PR checkout when testing an addition.
Keep the harness script on this branch and run it against that separate source:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` is a limit in seconds **per cell**, including training/download
cells. An error or timeout makes the command exit nonzero and preserves the
partial executed notebook. Existing evidence directories are never overwritten.
Notebook tags such as `skip-execution` or `raises-exception` do not hide failures.

## Use smoke results honestly

A smoke run executes only the first few nonempty code cells. It can expose an
import or setup error quickly, but it does not establish that training,
evaluation or later exercises work.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

The report says `smoke_passed`, never `passed`, even if the notebook is shorter
than the smoke limit. A full run never accepts `--max-cells`. Neither mode
silently rewrites models, reduces epochs or replaces unavailable assets.

## Interpret the evidence

Read `report.json` alongside the executed notebooks under `notebooks/`.
Reports include the Git revision and dirty flag, source SHA-256 hashes, Python
executable/version, installed package versions, requested seed/device, cell
counts, elapsed time, dependency consistency and execution errors.

The runner clears saved outputs before execution, requires `pip check` to pass,
uses CPU-visible CUDA settings by default, and seeds Python and any installed
NumPy/PyTorch packages before each notebook. Use `--device auto` to retain your
environment's GPU visibility and `--seed` to change the initial seed. Notebook
code can override those settings; document its behavior. Random seeds alone do
not guarantee identical results across hardware, package versions or datasets.

For reproducibility, use a clean checkout and retain the compatible environment
specification as well as the version inventory. A dirty flag is a warning that
the commit alone cannot reproduce the source: preserve the reviewed patch too.
Package inventories contain names/versions rather than private registry URLs.
Executed outputs and error messages may still contain sensitive information;
review artifacts before sharing them.

Use these additional checks for the reviewed contributions:

| Area | Evidence to inspect beyond successful execution |
|---|---|
| NLP dependencies | Supported Python version, clean dependency resolution, actual models used, and any omitted pretrained-vector downloads. A modified or partial run is not an unchanged full run. |
| DQN | Training/evaluation rewards, episode count, seed and measured CPU runtime. Do not infer convergence from the absence of exceptions. |
| NER | Consistent handling of invalid/orphan BIO tags between the entity decoder and evaluation; a small explicit example plus held-out entity-level scores. |
| Lightning | Actual training, validation and test-loop calls; logger/plotting output. `trainer.fit(...)` does not exercise the test loop. |
| Gensim | Unknown-only articles, empty batching and independent initial embeddings for each comparison. |

The runner records what happened; it does not automatically certify these
scientific checks or declare unsupported package combinations safe.

## Test the harness

The runner tests execute tiny generated notebooks in temporary Git repositories.
Additional lesson-logic tests load actual definitions from the PyTorch
introduction and genetic-algorithms notebooks, using lightweight tensor doubles
where necessary. They need the harness dependencies, but no ML packages,
datasets or model downloads.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

The tests cover source preservation, interpreter/working-directory selection,
fresh kernels, visible cell failures and timeouts, missing notebooks, explicit
smoke reporting, dependency conflicts and excluded paths.
The lesson checks cover parameter/gradient updates, N-queens backtracking and
the output of the PyTorch segmentation models. For the last one they read the
notebook source and check that the models return raw scores, as the loss and
the mask threshold expect. They do not establish real PyTorch execution or
training convergence.

The NLP helper and NER regressions additionally require NumPy from the lesson
dependencies, but not PyTorch, TensorFlow, datasets or model downloads:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

These load the actual helper functions and notebook preparation/evaluation
cells. Lightweight framework doubles check sample-weighted losses, unknown
tokens, held-out sentence splits and padding masks; full framework execution
remains a separate validation step.
