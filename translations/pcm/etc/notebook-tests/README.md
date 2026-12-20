# Notebook execution wey person fit reproduce

Dis runner dey help contributors show which notebook cells really run, using
which source revision and Python environment. E dey save copies of notebooks wey don run
and one JSON report, without replacing the source notebooks.

Successful execution no be proof say model quality good. Review the learning
objectives, evaluation method and measured results, as well as the execution
report. Dem dey always exclude translation folders.

## Prepare one environment wey dey separate

Use the Python version wey the lesson wey you dey review support. Virtual
environment dey keep its packages separate from other lessons and your system
Python. First install dependencies wey work with the lesson, then install the harness
tools from dis folder.

For example, from the repository root for PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Use package source or routing wrapper wey your organization don approve for installs.
No put internal package-feed URLs or credentials inside requirements files.
The runner no dey install packages or download PR code for you.

The harness tools no get PyTorch, TensorFlow, datasets or model weights inside.
Use separate environment for each dependency stack wey no fit work together. No mix
the TensorFlow and PyTorch lesson environments just to run all suites with one
command.

## Run one full notebook

First review the notebook code: if you run am, e fit download data, create files inside
the lesson directory and access your environment. The runner no be sandbox.
Each notebook dey get fresh kernel wey dey use the same Python executable wey start
the runner, no matter wetin the notebook saved kernel name be.

The source root fit be dis checkout or another checkout of the exact PR
Choose one new evidence directory **wey dey outside** that checkout:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Use `--notebook` more than one time to run plenty notebooks. Or, choose
one suite wey don already get definition:

| Suite | Source coverage | Related PR |
|---|---|---|
| `nlp` | Seven NLP PyTorch notebooks, GPT join inside | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Lightning introduction | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim embeddings | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

These suites dey show paths, no be implementations wey dem don approve or merge. If one notebook
no dey inside the checkout wey you choose, e go fail clearly instead of skipping am.
Point `--root` to the reviewed PR checkout wey fit am when you dey test new addition.
Keep the harness script for dis branch and run am against that separate source:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` na limit in seconds **for each cell**, including training/download
cells. Error or timeout go make the command exit with nonzero status and keep the
partly executed notebook. Dem no dey ever overwrite evidence directories wey already exist.
Notebook tags like `skip-execution` or `raises-exception` no dey hide failures.

## Use smoke results honestly

Smoke run dey execute only the first few code cells wey no empty. E fit quickly show
import or setup error, but e no prove say training,
evaluation or later exercises dey work.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

The report dey talk say `smoke_passed`, never `passed`, even if the notebook short pass
the smoke limit. Full run no dey ever accept `--max-cells`. Neither mode
dey quietly rewrite models, reduce epochs or replace assets wey no dey available.

## Understand the evidence

Read `report.json` together with the executed notebooks under `notebooks/`.
Reports dey include Git revision and dirty flag, source SHA-256 hashes, Python
executable/version, installed package versions, requested seed/device, cell
counts, time wey e take, dependency consistency and execution errors.

The runner dey clear saved outputs before execution, dey require `pip check` to pass,
dey use CPU-visible CUDA settings by default, and dey seed Python and any installed
NumPy/PyTorch packages before each notebook. Use `--device auto` to keep your
environment GPU visibility and `--seed` to change the starting seed. Notebook
code fit override those settings; write down wetin e do. Random seeds by themselves no
guarantee identical results across hardware, package versions or datasets.

For reproducibility, use clean checkout and keep the compatible environment
specification as well as the version inventory. Dirty flag na warning say
the commit alone no fit reproduce the source: keep the reviewed patch too.
Package inventories dey get names/and versions, no be private registry URLs.
Executed outputs and error messages fit still contain sensitive information;
review artifacts before you share dem.

Use these extra checks for the contributions wey dem review:

| Area | Evidence to check apart from successful execution |
|---|---|
| NLP dependencies | Supported Python version, clean dependency resolution, the actual models wey dem use, and any pretrained-vector downloads wey dem leave out. Modified or partial run no be the same as unchanged full run. |
| DQN | Training/evaluation rewards, number of episodes, seed and measured CPU runtime. No assume say e converge just because no exception happen. |
| NER | Consistent handling of invalid/orphan BIO tags between the entity decoder and evaluation; one small clear example plus held-out scores at entity level. |
| Lightning | Actual training, validation and test-loop calls; logger/plotting output. `trainer.fit(...)` no dey test the test loop. |
| Gensim | Articles wey get unknown tokens only, empty batching and separate initial embeddings for each comparison. |

The runner dey record wetin happen; e no dey automatically certify these
scientific checks or declare package combinations wey no get support safe.

## Test the harness

The runner tests dey execute tiny notebooks wey dem generate inside temporary Git repositories.
Extra lesson-logic tests dey load actual definitions from the PyTorch
introduction and genetic-algorithms notebooks, using lightweight tensor doubles
where e need am. Dem need the harness dependencies, but no ML packages,
datasets or model downloads.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

The tests dey cover source preservation, interpreter/working-directory selection,
fresh kernels, visible cell failures and timeouts, notebooks wey no dey, clear
smoke reporting, dependency conflicts and excluded paths.
The lesson checks dey cover parameter/gradient updates, N-queens backtracking and
the output from the PyTorch segmentation models. For the last one, dem dey read the
notebook source and check say the models return raw scores, as the loss and
the mask threshold expect. Dem no prove say real PyTorch execution dey work or
training don converge.

The NLP helper and NER regressions also need NumPy from the lesson
dependencies, but dem no need PyTorch, TensorFlow, datasets or model downloads:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

These dey load the actual helper functions and notebook preparation/evaluation
cells. Lightweight framework doubles dey check sample-weighted losses, unknown
tokens, held-out sentence splits and padding masks; full framework execution
still be separate validation step.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->