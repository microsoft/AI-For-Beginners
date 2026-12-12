# Run a Small Language Model on Your Own Computer with Foundry Local

Welcome! This optional extra shows you how to run a **language model** (a program that reads text and writes text) entirely **on your own computer**. The required path needs no account, no key and no payment, and no model is downloaded until you say yes.

You will give the model two small jobs. First, it sorts 20 made-up course-support questions into five labels, and you **score** its answers with plain Python rules. Second, it answers a question by asking a tiny, read-only lookup function (a **tool**) which lesson covers a topic. A very small model makes plenty of mistakes, and that is the point of this lesson: you will measure the mistakes, read some of them by hand, and decide how far you can trust the model.

None of the other lessons depends on this one, so you can skip it now and come back whenever you like.

## What You Will Learn

* What Foundry Local is, and how to run a model with its Python SDK
* How to see the facts about a model (size, licence, device) *before* you agree to download it
* How to send one chat message and read the answer, the token counts and the timing
* How to score a model on 20 labelled questions, and why a score needs its *denominator* ("6 of 20", not just a percentage)
* How to review one wrong answer by hand and decide whether it is a model error, an arguable label or a scorer problem
* How a model can call a tool safely: check the arguments, run a read-only function, send the result back

## What Is Foundry Local?

**Foundry Local** is a Microsoft runtime for running AI models on your own device. It gives you a Python **SDK** (software development kit: a package that lets your code use it), a catalogue of models that are prepared for everyday computers, and automatic use of your hardware, with the CPU as a fall back. Each model can come in several *variants*. A variant is one build of a model for one kind of hardware: the processor (CPU), a graphics card (GPU) or a neural processing unit (NPU). This lesson always asks for the CPU variant, so that every learner gets the same kind of run.

With the SDK, the model runs **inside your own Python program**, so you do not have to start a separate server. Foundry Local also has a command-line tool (still in preview) and an optional local web server. This lesson uses neither.

Is it private? Microsoft's documentation says that prompts and answers are processed on the device, and that Foundry Local can still use the network to download models and components and for optional diagnostics. It does not need an Azure subscription. Running locally keeps your text on your computer, but it does not make a model correct or harmless, so read the Responsible Use section before you use a model on anything real.

A few words that this lesson uses:

| Word | What it means here |
|---|---|
| model | the large file of numbers that turns your text into an answer |
| alias | the short name of a model in the catalogue, such as `qwen2.5-0.5b` (the `0.5b` means about half a billion adjustable numbers, which is tiny next to the models behind hosted chat services) |
| token | a small piece of text, roughly a short word or a part of a word |
| gold label | the answer we decided was right *before* any model saw the question |
| denominator | the total that a score is out of: in "6 of 20" the denominator is 20 |
| tool | an ordinary function that the model may *ask* your code to run |

## Before You Start

| What you need | Details |
|---|---|
| Python | 3.11 to 3.14, the range that the pinned SDK declares. We ran the lesson with the real model on Python 3.13.14, and the unit tests on every version in the range (see [What We Tested, and What We Did Not](#what-we-tested-and-what-we-did-not)) |
| Disk space | about 300 MB for the Python packages, plus 822 MB for the model we tested, once you agree to download it |
| Memory | the script used about 1.6 GB at its peak in our runs |
| Time | allow a few minutes. In our runs the SDK took 20 to 36 seconds to start, and the whole lesson took 97 seconds (our quickest script run) to 213 seconds (the notebook run) on a busy computer |
| Account, key or payment | none |
| Tested on | A Windows 11 x64 laptop, with the model running on the CPU (see Platform Differences) |

If you have not set up Python for the course yet, start with [How to run the code](../../0-course-setup/how-to-run.md).

## Install

Open a terminal in this folder (`lessons/X-Extras/X2-FoundryLocal`) and create a **virtual environment**. That is a private folder of packages, so that this lesson does not change your other Python environments.

On Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

On macOS or Linux (we tested the Windows commands only):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` must print a version from 3.11 to 3.14. If you use the course's conda environment instead, run `python --version` there first, because this SDK does not install on older or newer versions. `pip install -r requirements.txt` then installs the SDK and what it needs, which is the only installation step. You do not have to install the Foundry Local command-line tool.

The script needs nothing more. To run the **notebook** from a new virtual environment, that environment also needs a notebook kernel: run `pip install ipykernel` there (we ran the notebook with `ipykernel` 7.4.0), or use the course's conda environment, which already includes it.

### Why This Exact Version of the SDK?

`requirements.txt` contains one line: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** pins one version on purpose. We chose the newest version that passed our checks, which is not the newest version that exists: on 2026-12-11, 2.5.0 was the newest on the package index we used. In a small tool test that is not part of this folder (one weather tool, then a second request that sends the tool result back), 2.4.1 used the result in its answer, but 2.5.0 made the same tool call and then answered "I'm sorry, but I can't assist with that request." We ran that test on 2.4.1 and on 2.5.0 on 2026-12-11. Earlier checks of 2.2.1, 2.3.0, 2.3.1 and 2.4.0 also gave a correct answer, and we did not repeat them. Plain chat worked on 2.5.0. The test used one very small model, so we cannot say whether larger models are affected, and we did not run this lesson's own script on 2.5.0. We pin 2.4.1. If you want a newer SDK later, run the unit tests and the tool step again before you trust it.
* **`; python_version < "3.15"`** is a *marker*. It tells pip to use this line only on Python older than 3.15, because the SDK's own metadata says it supports Python 3.11 to 3.14. On Python 3.15, pip prints `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` and installs nothing, and the script then stops with a clear message (see Troubleshooting).
* The package is called **`foundry-local-sdk`**. A package called `foundry-local` (without `-sdk`) is not this SDK, so do not install it.

### Check the Install (No Model Is Downloaded)

```powershell
python foundry_local_labeller.py --list
```

This starts Foundry Local, prints the models that this lesson can use, and downloads no model. The first start took 20 to 36 seconds in our runs. The list is limited on purpose: a model must say that its licence is `apache-2.0` or `mit`, must have a CPU variant, and must be a text model for chat or coding.

*Example run on 2026-12-11, Windows 11 x64 laptop, Python 3.13.14, SDK 2.4.1 (excerpt: three lines of the real output of the `--list` command, with the other rows left out):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Each row shows the alias, the download size, whether the SDK found the model in the folder it looked in (`downloaded`), and whether the catalogue says that the model supports tool calling. That last answer is the publisher's claim, not proof, so the lesson tests it with a real round trip in the section "Let the Model Call a Tool". We only tested `qwen2.5-0.5b`. The other rows are there so that you can see what your own catalogue offers.

Here `downloaded=no` was printed even though the model was already on that computer, because we had not told the script where the models were. "Look Before You Download" and Troubleshooting explain why.

## Look Before You Download

A model is a large file, so a lesson should never download it behind your back. This lesson never does. Whenever the model is missing, the script prints the facts first and stops, and it downloads only if you add `--consent-download` (in the notebook, if you change `I_CONSENT_TO_DOWNLOAD` to `True`).

| Situation | What happens |
|---|---|
| The model is already on your computer | There is nothing to download, and the lesson goes on |
| The model is missing and you did not agree | The script prints the facts, says that nothing was downloaded and stops with exit code 2 |
| The model is missing and you added `--consent-download` | The script downloads it, printing one line per 10 percent, and goes on |

The facts are the alias, the exact variant, the device, the download size, the licence and the folder where the files would be stored. Here is what we saw on a computer where the SDK's default model folder was empty:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Example run on 2026-12-11, Windows 11 x64 laptop, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (real output, exit code 2, nothing downloaded):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Read these facts before you agree. Check that you have the disk space and a connection you are happy to use, and read the model's licence. The listed licence is the publisher's claim, so read the real licence before you build anything on the model. To agree:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

We did not run the download itself, because the model was already on the computer we used, so there is no real download output to show. The decision logic is covered by the unit tests, which use a fake model.

If you already downloaded models with the Foundry Local command-line tool, the SDK may look in a different folder from the one the tool used. On our computer it did: the SDK said `cached: False` until we added `--cache-dir <folder with your downloaded models>`. The command-line tool's `foundry cache location` shows its folder.

## ✍️ Example: [Labelling Questions and Calling a Tool with Foundry Local](X2-FoundryLocal.ipynb)

Open the [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) notebook and run it cell by cell. Select the kernel (the Python environment) in which you ran `pip install -r requirements.txt`. The notebook explains each step as it goes, and it has the output of one real run saved in it, so that you can compare your results. No model is downloaded unless you change `I_CONSENT_TO_DOWNLOAD`.

Prefer a terminal? Run the same lesson as a script from this folder:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Option | What it does |
|---|---|
| `--alias` | The model alias to use. It is required and has no default. `qwen2.5-0.5b` is the alias we *tested*, not a recommendation |
| `--list` | Lists the models this lesson can use, then stops |
| `--cache-dir` | The folder that holds your downloaded models. Leave it out to use the SDK's default folder |
| `--consent-download` | Agrees to download the model if it is missing |
| `--system-prompt-file` | Uses your own system prompt, from a text file, instead of the built-in one |
| `--limit N` | Uses only the first N questions. The score then uses N as its denominator |
| `--skip-tool` | Skips the tool round trip |
| `--results-json` | Writes the raw answers, timings and score to a JSON file |
| `--questions` | Uses another labelled questions file |

The script exits with 0 when it finished, 1 when something failed and 2 when it skipped (for example, an alias that is not in the catalogue, or a model that is not downloaded and no consent given).

`qwen2.5-0.5b` is a very small model from an older family. A newer small model may do better, but we tested no other model, and each new model would need its own download decision and its own checks.

The outputs below come from our runs of the script and the notebook. All of them are real, and none was edited except where a block says "excerpt".

> **Example run on 2026-12-11, Windows 11 x64 laptop (Intel Core Ultra 9 285H, 63 GB of memory; the model ran on the CPU; shared with other programs and busy at the time), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** The model was already on this computer and we pointed `--cache-dir` at it. Your times will differ.

## One Chat Completion

A **chat completion** is one question and one answer. The script loads the model into memory (9.2 seconds in the notebook run) and asks it to explain a perceptron in one sentence, with the answer capped at 80 tokens so that a slow computer does not wait for a long essay.

*Example run on 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (script run, excerpt):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

What to notice:

* The answer stops in the middle of a sentence. `finish: length` says that our 80-token limit ended it, not the model. `finish: stop` would mean that the model finished by itself.
* We asked for *one* sentence and got several. Small models often ignore length instructions.
* Fluent is not the same as correct. "Binary classification" means two classes, yet the answer says "two or more groups". Smooth text can hide a mistake, which is why the rest of the lesson scores answers instead of trusting how they read.
* The temperature is 0, which means that the model always takes its most likely next token, so the same question should give the same answer. That makes results *repeatable*. It does not make them right.

## Label the Questions and Score the Answers

`support_questions.json` holds 20 **made-up** questions that a learner might send to this course, with no real learner data. Each has a gold label. There are five labels (`setup`, `notebook`, `concept`, `ethics` and `other`) and four questions for each label. A program that always guessed the *same* label would get 4 of 20 right, and so would random guessing on average (one in five). That is the number the model has to beat to show that it is doing anything useful.

The **system prompt** is the instruction that the model reads before every question. This is the built-in one:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Each question goes to the model as `Question: <the question>` followed by `Label:`, in a fresh chat session, so one question never sees another. Each answer is capped at 16 tokens.

Models do not always reply with one clean word, so the scorer is strict and simple. `normalise_answer` removes spaces at both ends, lower-cases the answer and keeps its **first run of letters**. So `Setup.` and `**Setup**` become `setup`, and `I think this is about ethics` becomes `i`, which is not a label. An answer that is empty or not one of the five labels counts as **invalid**. It is wrong, and it still counts in the total of 20. You may disagree with this rule. It is a rule *we* wrote, and a different rule would give a different score.

`score_labels` compares the normalised answers with the gold labels. It returns the number correct, the total (the denominator), the number of invalid answers and a **confusion table**: one row per gold label, one column per answer, so the correct answers sit on the diagonal. It prints no percentage, because a percentage of 20 questions looks more precise than it is.

*Example run on 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (script run with the built-in prompt, excerpt):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

How to read this:

* The model got **6 of 20** right, against 4 of 20 for always guessing one label. Two questions better is **not** evidence of a good classifier, and with only 20 questions one or two answers can change the result.
* The model **never** answered `concept` or `other`. It answered `notebook` 8 times and `ethics` 7 times, so 15 of the 20 answers used just those two words.
* 3 of the 20 answers were **invalid**: `activation`, `convolutions` and `language` are words copied from the question, not labels.
* The answers are short (37 completion tokens for all 20 answers), but the instructions and the question are sent again with every call. That is where the 2636 prompt tokens come from.
* The timings are for a busy, shared computer. The same 20 questions took 70.21 seconds in this script run and 84.74 seconds in the notebook run, which also gave the same 20 raw answers.

### An Honest Account of One Prompt Change

After the first run we tried **one** change to the prompt: the last line, `Reply with the label only: one lowercase word and nothing else.`, became `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Here are all the runs we made:

| Run (script or notebook) | Prompt | Correct | Invalid | Time for 20 calls |
|---|---|---|---|---|
| Script | Built-in | 6 of 20 | 3 of 20 | 70.21 s |
| Notebook | Built-in | 6 of 20 | 3 of 20 | 84.74 s |
| Script | Changed last line | 7 of 20 | 4 of 20 | 47.83 s |

* The changed line altered **15 of the 20 answers** (only 5 stayed the same after normalising), yet the score moved by one question (6 to 7 of 20) and the number of invalid answers went from 3 to 4. A change that moves the score by one question out of 20 is noise, not progress.
* The model's blind spot moved. With the built-in prompt it never answered `concept` or `other`. With the changed line it never answered `setup` or `notebook`.
* We edited the prompt *after* reading the model's mistakes on these same 20 questions, so the 7 of 20 is **not a fair estimate** of how the changed prompt would do on new questions. The questions and the prompt also have the same authors. Treat all of these numbers as a classroom exercise, not a benchmark.

## Review One Error by Hand

A score hides *why* an answer was wrong, so the script ends the labelling with a list of every question it did not count as correct (14 of 20 in the run above), with the raw answer. Your job is to read some of them yourself. Here is one reviewed step by step.

*Example run on 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (script run, excerpt: 2 of the 14 entries):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Worked review of q17**

1. **Read the question.** It names a specific lesson notebook and a cell inside it. The prompt says that `notebook` means "a problem or question about running a specific lesson notebook", so the gold label follows the prompt.
2. **Read the other definitions in the prompt.** `setup` is "installing or configuring software, environments, kernels, hardware or cloud workspaces". It lists *kernels*, and a kernel that keeps restarting while it loads images can be a memory problem, which is a hardware matter. The prompt points both ways.
3. **Give a verdict.** This is an **arguable gold label** together with overlapping label definitions. It is not a clear model error: a second reader could reasonably choose `setup`.
4. **Decide what to do.** Keep the gold label as written. Changing a label after seeing the model's answer would raise the score for the wrong reason. If you want to change a label or a definition, do it *before* a run and then score all 20 questions again.

**Not every error is like this one.** Read q03, "What is the difference between overfitting and underfitting?", which got `ethics`. No reading of that question makes `ethics` right, so that one is a plain model error. Sorting the errors by kind tells you more than the score alone. And if the gold label of q17 were `setup`, the first run would score 7 of 20 instead of 6: one arguable label can move the score by a whole question, which shows how little 20 questions can tell you.

## Let the Model Call a Tool

A **tool** (also called a *function call*) is an ordinary Python function that the model may ask your code to run. The model never runs anything itself: it writes the name of a tool and some arguments, and **your code decides** whether to run it. The tool in this lesson is `lookup_lesson(topic)`. It is deliberately small and safe: it reads only a table that is written inside `foundry_local_labeller.py`, opens no files, uses no network, and returns a lesson's title and path or an `error`.

The round trip has four steps:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Never trust arguments that come from a model.** They arrive as text, and text can be empty, too long, the wrong type or not even JSON. `run_tool_call` checks the tool name and the arguments *before* the lookup runs: exactly one key, `topic`, holding a string of 1 to 60 characters. These calls were made up by us (they are not model output):

*Example run on 2026-12-11, SDK 2.4.1 (notebook run; no model is involved in this block):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Now the real round trip with the model. We *force* the first step with `ToolChoice.REQUIRED`, so that the demo always shows a tool call.

*Example run on 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (script run):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

What to notice:

* **The round trip worked.** The model wrote `{"topic":"perceptron"}`, our code checked it, ran the lookup and sent the result back. Because we forced the first step, this run does not tell us whether the model would have chosen to use the tool on its own. We did not test that.
* **Read the final text against the tool result.** The first sentence matches the title `Perceptron` and the folder `lessons/3-NeuralNetworks/03-Perceptron/` (the model left off the file name `README.md`). The second sentence did **not** come from the tool, which returned only a title and a path. The model added it, and it says very little. A tool result can support part of an answer without supporting all of it.
* **`True` on the last line is a weak check.** It only says that the answer mentions the lesson folder or path. It does not say that every claim in the answer is supported.

## Exercises

Each exercise uses only the notebook, the script and this folder, and needs no further download.

1. **Review one error by hand.** Pick one question from your error list that is *not* q17. Write down the question, the gold label, the raw answer and your verdict: *model error*, *arguable gold label*, *scorer too strict* or *prompt unclear*. If you choose "arguable gold label", say which label you would give and why. A template:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Beat the baseline?** Compare the model's score with the "always guess one label" score of 4 of 20. With only 20 questions, is the difference big enough to mean something? What would you need to find out?
3. **Change the prompt, then check fairly.** Copy the system prompt into your own text file, change the wording and run the script with `--system-prompt-file`. Keep a note of every wording you try. If you tune the wording while looking at these 20 questions, the new score is no longer a fair estimate. Write 5 to 10 **new** questions with gold labels *before* you run them, and report both scores with their denominators.
4. **Teach the tool a new word.** The tool does not know the word "neuron" yet, so `lookup_lesson("neuron")` returns an error. In `foundry_local_labeller.py`, add `"neuron"` to the keywords of the Perceptron entry in the `LESSONS` table, call `lookup_lesson("neuron")` and check that it now returns the Perceptron lesson. Then run the unit tests from this folder: `python -m unittest discover -s tests`. They need no SDK and no model. Finally, change your keyword to `"Neuron"` with a capital letter and run the tests again. Which test fails, and why does the lookup fail too? (Hint: the lookup turns the topic into lower case before it compares.)

## Responsible Use

* **A model with half a billion parameters is not a good classifier.** The score above is evidence of that. It is also a score on 20 made-up questions, written by the same authors as the prompt, so treat it as a classroom exercise and not as a benchmark. Do not use a model like this one to decide anything about real people, including real learners' messages.
* **Check what the model says, even after a tool call.** The final text in "Let the Model Call a Tool" contains a claim that the tool never returned. Compare an answer with the tool result before you repeat it.
* **Use made-up or consented data.** Do not paste real learners' messages, personal data or anything confidential into a model unless you have the right to and you know where the text goes. Running locally keeps the *model* on your computer. The lesson tells the SDK not to send non-essential telemetry, but we did not inspect network traffic, so we cannot promise that nothing leaves your computer. Downloading a model does use the network.
* **Give tools guard rails.** Validate what the model sends, expose only what is needed, keep tools read-only unless a person approves, and log what ran. `lookup_lesson` reads a fixed table and nothing else.
* **Check the licence.** The lesson only accepts models whose metadata says `apache-2.0` or `mit`. Metadata is the publisher's claim, so read the licence of any model before you build on it.
* **Say what you measured.** Always report a score with its denominator, the model, the SDK version and the prompt, and say whether the prompt was changed after you saw the errors.

## Troubleshooting

Everything below is normal when you try something new, and none of it is a mistake on your side.

| What you see | Why it happens | What to do |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Or pip prints `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Your Python is newer than the range the SDK supports | Create a new virtual environment with Python 3.11 to 3.14 and install again |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | The SDK is missing in the environment that runs the code. In a notebook, that is the kernel's environment, not your terminal's | Install the requirements into that environment and restart the kernel |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | The alias is misspelled, or your catalogue does not list it | Run `--list` and copy an alias from it. No model was downloaded |
| `This model is not downloaded yet ... Nothing has been downloaded.` | This is the consent step, not an error | Agree with `--consent-download`, or read the next row |
| `cached: False` or `downloaded=no`, but you already downloaded the model | The SDK looked in a different folder from the one the model is in | Add `--cache-dir <folder with your downloaded models>` (in the notebook, set `CACHE_DIR`) |
| You changed `CACHE_DIR` in the notebook and nothing changed | The SDK is already running in this kernel and keeps its first setting | Restart the kernel and run the cells again from the top |
| The first start is slow, or the whole run takes minutes | Starting the SDK took 20 to 36 seconds in our runs, and a busy computer is slower | Wait, and close programs you do not need. The script used about 1.6 GB of memory at its peak in our runs |
| An answer stops in the middle of a sentence and shows `finish: length` | The token limit ended it | Raise `max_output_tokens`, or accept it, as the labelling step does on purpose |
| Your scores differ from the examples here | Another SDK version, model files, hardware or prompt gives other answers | Compare the numbers *with their denominators*, and compare the kinds of mistakes, not the exact score |
| After you upgrade the SDK yourself, the tool step answers "I'm sorry, but I can't assist with that request." | That is what we saw on SDK 2.5.0 in a small tool test (see "Why This Exact Version of the SDK?") | Go back to the pinned version, or re-run the tool step and the unit tests before you trust the new one |
| The tool step stops with an error that mentions `multi-call assistant turn` (the script prints `FAILED: FoundryLocalException: ...`) | The model asked for two tool calls in one answer, but `ask_with_tool` sends back a result for the first call only, and the SDK wants a result for every call. We did not see this in our three runs of this lesson (two script runs and one notebook run) | Skip the step with `--skip-tool`, or change `ask_with_tool` to answer every call: one `ToolResultItem` for each call id, all in the same follow-up request |

## Platform Differences

Foundry Local supports Windows, macOS (Apple silicon) and Linux, according to Microsoft's documentation. **We ran this lesson on a Windows 11 x64 laptop, with the model running on the CPU.** The laptop also has graphics processors (GPUs) and a neural processing unit (NPU), and we did not use them. We did not run it on macOS or Linux, so we cannot say that the pinned SDK installs there, or that the same alias and CPU variant are in your catalogue. Run `--list` to see what your computer offers. If an alias is missing, the script stops with a clear message and downloads nothing.

The lesson asks for the **CPU variant** of a model on purpose, so that every learner gets the same kind of run. A catalogue can also offer GPU and NPU variants. We did not test them, and they may be faster or behave differently. The commands to create and activate a virtual environment differ between Windows and macOS or Linux (see Install), and the default folder for downloaded models depends on your system, so add `--cache-dir` if the script cannot find a model that you already downloaded.

## What We Tested, and What We Did Not

| What | How | Status |
|---|---|---|
| Scorer, lookup tool, argument checks, answer normalisation, consent decisions | 62 unit tests with a fake model, no SDK and no model: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Executed |
| The same 62 unit tests on the other versions in the range | The same command on Windows 11 x64 with Python 3.11.18, 3.12.16, 3.14.10 and 3.15.2, in environments without the SDK (the tests do not need it) | Executed |
| Installing the SDK on Python 3.14 | In a new virtual environment on Python 3.14.10, `pip install -r requirements.txt` installed `foundry-local-sdk` 2.4.1 and `onnxruntime` 1.31.0, and both imported. The 62 tests passed there too. No model was loaded | Executed (smoke) |
| Chat completion, 20-question labelling and tool round trip with the real model | The script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (two runs, one with a changed prompt) | Executed |
| The notebook | Run from top to bottom once, in a fresh kernel, with the model already on the computer | Executed |
| The consent branch | The script on a computer where the SDK's default folder had no model | Executed |
| Skip messages | An alias that does not exist (Python 3.13.14) and Python 3.15.2 (a pip dry run and the script, without the SDK) | Executed |
| The download itself | | **Not run** (the model was already on the computer) |
| The script with a real model on Python 3.11, 3.12 and 3.14, and installing the SDK on 3.11 and 3.12 | | **Not run** |
| macOS, Linux, GPU and NPU variants | | **Not run** |
| Any model other than `qwen2.5-0.5b`; letting the model choose the tool by itself | | **Not run** |
| A small tool test on SDK 2.4.1 and 2.5.0, not part of this folder | One weather tool, then a second request that sends the result back: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Executed |
| SDK 2.5.0 with this lesson's own script | | **Not run** (see "Why This Exact Version of the SDK?") |

## Where to Go Next

If you want to try a hosted model instead, see the [Microsoft Foundry extra](../X3-Foundry/README.md). That route needs an Azure subscription and may cost money, and this lesson does not depend on it. To see how a local model turns sentences into vectors, try the [embeddings extra](../X4-Embeddings/README.md).

## Files in This Folder

| File | What it is |
|---|---|
| `README.md` | This lesson |
| `X2-FoundryLocal.ipynb` | The notebook, with the output of one real run saved in it |
| `foundry_local_labeller.py` | The helper code and the command-line script: the scorer, the lookup tool and the Foundry Local adapter |
| `support_questions.json` | The 20 made-up questions with their gold labels |
| `requirements.txt` | The pinned SDK |
| `tests/test_scorer.py` | The offline unit tests |

## References

* [What is Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Get started with Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Foundry Local SDK reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Foundry Local CLI reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (the command-line tool is in preview)
* [Foundry Local on GitHub](https://github.com/microsoft/foundry-local)
