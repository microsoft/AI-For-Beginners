# Run Small Language Model for Your Own Computer wit Foundry Local

Welcome! Dis extra wey no compulsory go show you how to run one **language model** (program wey dey read text and write text) completely **for your own computer**. Di path wey you need no need account, key or payment, and e no go download any model until you agree.

You go give di model two small jobs. First, e go sort 20 made-up course-support questions into five labels, and you go **score** im answers wit ordinary Python rules. Second, e go answer one question by asking one small, read-only lookup function (one **tool**) wey lesson cover one topic. Small model dey make plenty mistakes, and na dat be di point of dis lesson: you go measure di mistakes, check some by hand, and decide how much you fit trust di model.

Di oda lessons no depend on dis one, so you fit skip am now and come back any time you like.

## Wetin You Go Learn

* Wetin Foundry Local be, and how to run model wit im Python SDK
* How to see di facts about model (size, licence, device) *before* you agree to download am
* How to send one chat message and read di answer, token counts and timing
* How to score model on 20 questions wey get labels, and why score need im *denominator* ("6 out of 20", no be percentage alone)
* How to check one wrong answer by hand and decide whether na model mistake, label wey person fit argue about, or scorer problem
* How model fit call tool safely: check di arguments, run read-only function, send di result back

## Wetin Be Foundry Local?

**Foundry Local** na Microsoft runtime wey dey run AI models for your own device. E give you Python **SDK** (software development kit: package wey let your code use am), catalogue of models wey dem prepare for ordinary computers, and automatic use of your hardware, wit CPU as backup. Each model fit come in different *variants*. Variant na one build of model for one kind hardware: di processor (CPU)graphics card (GPU) or neural processing unit (NPU). Dis lesson always request di CPU variant, so every learner go get di same kind run.

Wit di SDK, di model dey run **inside your own Python program**, so you no need start separate server. Foundry Local get command-line tool too (wey still dey preview) and optional local web server. Dis lesson no use any of dem.

E private? Microsoft documentation talk say dem dey process prompts and answers for di device, and say Foundry Local fit still use network to download models and components, and for optional diagnostics. E no need Azure subscription. Running locally keep your text for your computer, but e no make model correct or harmless, so read di Responsible Use section before you use model on anything real.

Small number of words wey dis lesson dey use:

| Word | Wetin e mean for here |
|---|---|
| model | di big file of numbers wey dey turn your text into answer |
| alias | di short name of model for catalogue, like `qwen2.5-0.5b` (di `0.5b` mean say e get about half a billion numbers wey fit change, wey small die compared wit models behind hosted chat services) |
| token | small piece of text, roughly one short word or part of word |
| gold label | di answer wey we decide say correct *before* any model see di question |
| denominator | di total wey score dey out of: for "6 out of 20", di denominator na 20 |
| tool | ordinary function wey di model fit *ask* your code to run |

## Before You Start

| Wetin you need | Details |
|---|---|
| Python | 3.11 to 3.14, di range wey di pinned SDK declare. We run di lesson wit di real model for Python 3.13.14, and di unit tests for every version wey dey inside di range (see [Wetin We Test, and Wetin We No Test](#what-we-tested-and-what-we-did-not)) |
| Disk space | about 300 MB for di Python packages, plus 822 MB for di model wey we test, after you agree to download am |
| Memory | di script use about 1.6 GB at im highest point for our runs |
| Time | give am some minutes. For our runs, di SDK take 20 to 36 seconds to start, and di whole lesson take 97 seconds (our fastest script run) to 213 seconds (di notebook run) for busy computer |
| Account, key or payment | none |
| Tested on | Windows 11 x64 laptop, wit di model running on CPU (see Platform Differences) |

If you never set up Python for di course, start wit [How to run di code](../../0-course-setup/how-to-run.md).

## Install

Open terminal for dis folder (`lessons/X-Extras/X2-FoundryLocal`) and create **virtual environment**. Na private folder for packages, so dis lesson no go change your oda Python environments.

For Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

For macOS or Linux (we test only di Windows commands):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` must print version from 3.11 to 3.14. If you use di course conda environment instead, run `python --version` for dere first, because dis SDK no dey install on older or newer versions. `pip install -r requirements.txt` den install di SDK and wetin e need, na di only installation step. You no need install Foundry Local command-line tool.

Di script no need anything else. To run di **notebook** from new virtual environment, dat environment need notebook kernel too: run `pip install ipykernel` dere (we run di notebook wit `ipykernel` 7.4.0), or use di course conda environment, wey already get am.

### Why Dis Exact SDK Version?

`requirements.txt` get one line: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** intentionally pin one version. We choose di newest version wey pass our checks, no be di newest version wey dey available: on 2026-12-11, 2.5.0 na di newest for di package index we use. For one small tool test wey no dey inside dis folder (one weather tool, then another request wey send di tool result back), 2.4.1 use di result for im answer, but 2.5.0 make di same tool call and den answer "I'm sorry, but I can't assist with that request." We run dat test on 2.4.1 and 2.5.0 on 2026-12-11. Earlier checks of 2.2.1, 2.3.0, 2.3.1 and 2.4.0 also give correct answer, and we no repeat dem. Ordinary chat work on 2.5.0. Di test use one very small model, so we no fit talk whether bigger models get di same problem, and we no run dis lesson own script on 2.5.0. We pin 2.4.1. If you want newer SDK later, run di unit tests and tool step again before you trust am.
* **`; python_version < "3.15"`** na *marker*. E tell pip make e use dis line only for Python wey older than 3.15, because di SDK own metadata talk say e support Python 3.11 to 3.14. For Python 3.15, pip print `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` and no install anything, and di script den stop wit clear message (see Troubleshooting).
* Di package name na **`foundry-local-sdk`**. Package wey dem call `foundry-local` (without `-sdk`) no be dis SDK, so no install am.

### Check di Install (No Model Go Download)

```powershell
python foundry_local_labeller.py --list
```

Dis go start Foundry Local, print di models wey dis lesson fit use, and e no go download any model. Di first start take 20 to 36 seconds for our runs. Di list get limit on purpose: di licence for model must say `apache-2.0` or `mit`, e must get CPU variant, and e must be text model for chat or coding.

*Example run on 2026-12-11, Windows 11 x64 laptop, Python 3.13.14, SDK 2.4.1 (part: three lines from di real output of di `--list` command, with di oda rows left out):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Each row show di alias, download size, whether di SDK find di model for di folder wey e check (`downloaded`), and whether di catalogue say di model support tool calling. Dat last answer na wetin di publisher claim, no be proof, so di lesson test am wit real round trip for di section "Make di Model Call Tool". We only test `qwen2.5-0.5b`. Di oda rows dey there so you fit see wetin your own catalogue get.

Here `downloaded=no` show even though di model don dey dat computer already, because we never tell di script where di models dey. "Look Before You Download" and Troubleshooting explain why.

## Look Before You Download

Model na big file, so lesson no suppose ever download am without your knowledge. Dis lesson no dey do dat. Whenever di model no dey there, di script print di facts first and stop, and e only download am if you add `--consent-download` (for di notebook, if you change `I_CONSENT_TO_DOWNLOAD` to `True`).

| Situation | Wetin go happen |
|---|---|
| Di model don dey your computer already | No need download anything, and di lesson go continue |
| Di model no dey and you no agree | Di script print di facts, talk say e no download anything, and stop wit exit code 2 |
| Di model no dey and you add `--consent-download` | Di script download am, print one line every 10 percent, and continue |

Di facts na di alias, exact variant, device, download size, licence, and folder wey dem go store di files. Na dis we see for computer wey di SDK default model folder empty:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Example run on 2026-12-11, Windows 11 x64 laptop, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (real output, exit code 2, nothing download):*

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

Read dis facts before you agree. Check say you get enough disk space and connection wey you dey okay to use, and read di model licence. Di listed licence na wetin di publisher claim, so read di real licence before you build anything wit di model. To agree:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

We no run di download itself, because di model don dey di computer we use, so no real download output dey to show. Di unit tests cover di decision logic, and dem use fake model.

If you don already download models wit Foundry Local command-line tool, di SDK fit dey check different folder from di one wey di tool use. E do dat on our computer: di SDK talk `cached: False` until we add `--cache-dir <folder with your downloaded models>`. Di command-line tool `foundry cache location` show im folder.

## ✍️ Example: [Labelling Questions and Calling Tool wit Foundry Local](X2-FoundryLocal.ipynb)

Open di [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) notebook and run am cell by cell. Choose di kernel (di Python environment) wey you run `pip install -r requirements.txt`inside. Di notebook explain each step as e go, and e save output from one real run, so you fit compare your results. No model go download unless you change `I_CONSENT_TO_DOWNLOAD`.

You prefer terminal? Run di same lesson as script from dis folder:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Option | Wetin e do |
|---|---|
| `--alias` | Di model alias to use. You must provide am, and e no get default. `qwen2.5-0.5b` na di alias wey we *test*, no be recommendation |
| `--list` | List di models wey dis lesson fit use, den stop |
| `--cache-dir` | Di folder wey hold your downloaded models. Leave am out to use di SDK default folder |
| `--consent-download` | Agree to download di model if e no dey there |
| `--system-prompt-file` | Use your own system prompt from text file, instead of di one wey come with am |
| `--limit N` | Use only di first N questions. Di score go use N as im denominator |
| `--skip-tool` | Skip di tool round trip |
| `--results-json` | E dey write raw answers, times and score inside JSON file |
| `--questions` | E dey use another questions file wey get labels |

The script dey exit with 0 when e don finish, 1 when something fail and 2 when e skip am (for example, alias wey no dey inside catalogue, or model wey dem never download and nobody give consent).

`qwen2.5-0.5b` na small model from older family. Newer small model fit do better, but we no test any other model, and each new model go need im own download decision and checks.

The outputs wey dey below come from our runs of the script and notebook. All of dem na real, and we no edit any one except where block talk say "excerpt".

> **Example run for 2026-12-11, Windows 11 x64 laptop (Intel Core Ultra 9 285H, 63 GB memory; the model run for CPU; e share am with other programs and the computer dey busy that time), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** The model don dey this computer before, and we point `--cache-dir` to am. Your times go different.

## One Chat Completion

One **chat completion** na one question and one answer. The script load the model enter memory (9.2 seconds for notebook run) and ask am to explain perceptron with one sentence, and e limit the answer to 80 tokens so slow computer no go wait for long essay.

*Example run for 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (script run, excerpt):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Wetin to notice:

* The answer stop for middle of sentence. `finish: length` show say na our 80-token limit end am, no be the model. `finish: stop` go mean say the model finish by itself.
* We ask for *one* sentence but we get several. Small models dey often ignore instructions about length.
* Fluent no mean say e correct. "Binary classification" mean two classes, but the answer talk say "two or more groups". Smooth text fit hide mistake, na why the rest of this lesson dey score answers instead of trusting how dem sound.
* The temperature na 0, wey mean say the model dey always choose the next token wey most likely go follow, so the same question suppose give the same answer. That one make results *repeatable*. E no make dem correct.

## Label the Questions and Score the Answers

`support_questions.json` get 20 **made-up** questions wey learner fit send to this course, with no real learner data. Each one get gold label. Five labels dey (`setup`, `notebook`, `concept`, `ethics` and `other`) and four questions for each label. Program wey dey always guess the *same* label go get 4 out of 20 correct, and random guessing go get the same number on average (one out of five). Na the number wey the model must pass to show say e dey do anything useful.

The **system prompt** na the instruction wey the model dey read before every question. Na this one dey inside by default:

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

Each question go go to the model as `Question: <the question>` followed by `Label:`, for fresh chat session, so one question no go see another one. Each answer get limit of 16 tokens.

Models no dey always answer with one clean word, so the scorer dey strict and simple. `normalise_answer` dey remove spaces for both ends, turn the answer to lowercase and keep the **first run of letters**. So `Setup.` and `**Setup**` go turn to `setup`, and `I think this is about ethics` go turn to `i`, wey no be label. Empty answer or answer wey no be one of the five labels count as **invalid**. E wrong, and e still count inside the total of 20. You fit disagree with this rule. Na rule *wey* we write, and different rule go give different score.

`score_labels` dey compare the normalised answers with the gold labels. E return the number wey correct, the total (the denominator), the number of invalid answers and one **confusion table**: one row for each gold label, one column for each answer, so the correct answers dey for the diagonal. E no print percentage, because percentage from 20 questions dey look more precise pass wetin e be.

*Example run for 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (script run with the built-in prompt, excerpt):*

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

* The model get **6 out of 20** correct, compared with 4 out of 20 if e always guess one label. Two questions better na **no be** evidence of good classifier, and with only 20 questions, one or two answers fit change the result.
* The model **never** answer `concept` or `other`. E answer `notebook` 8 times and `ethics` 7 times, so na just those two words e use for 15 out of the 20 answers.
* 3 out of the 20 answers be **invalid**: `activation`, `convolutions` and `language` na words wey e copy from the question, no be labels.
* The answers short (37 completion tokens for all 20 answers), but dem dey send the instructions and question again for every call. Na there the 2636 prompt tokens come from.
* The timings na for computer wey dey busy and shared. The same 20 questions take 70.21 seconds for this script run and 84.74 seconds for notebook run, and both give the same 20 raw answers.

### One Honest Account of Changing One Prompt

After the first run, we try **one** change to the prompt: the last line, `Reply with the label only: one lowercase word and nothing else.`, turn to `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Na all the runs we do be these:

| Run (script or notebook) | Prompt | Correct | Invalid | Time for 20 calls |
|---|---|---|---|---|
| Script | Built-in | 6 out of 20 | 3 out of 20 | 70.21 s |
| Notebook | Built-in | 6 out of 20 | 3 out of 20 | 84.74 s |
| Script | Last line changed | 7 out of 20 | 4 out of 20 | 47.83 s |

* The changed line alter **15 out of the 20 answers** (na only 5 remain the same after normalising), yet the score move by one question (from 6 to 7 out of 20) and the number of invalid answers rise from 3 to 4. Change wey move the score by one question out of 20 na noise, no be progress.
* The model blind spot move. With the built-in prompt, e never answer `concept` or `other`. With the changed line, e never answer `setup` or `notebook`.
* We edit the prompt *after* we read the model mistakes on these same 20 questions, so 7 out of 20 no be **fair estimate** of how the changed prompt go do with new questions. The same people write the questions and the prompt too. Treat all these numbers as classroom exercise, no be benchmark.

## Review One Mistake by Hand

Score dey hide *why* the answer wrong, so the script end the labelling with list of every question wey e no count as correct (14 out of 20 for the run above), together with the raw answer. Na your work to read some of dem yourself. Na one wey we review step by step be this.

*Example run for 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (script run, excerpt: 2 of the 14 entries):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Worked review of q17**

1. **Read the question.** E mention one particular lesson notebook and one cell inside am. The prompt talk say `notebook` mean "problem or question about running one particular lesson notebook", so the gold label follow the prompt.
2. **Read the other definitions inside the prompt.** `setup` na "installing or setting up software, environments, kernels, hardware or cloud workspaces". E list *kernels*, and kernel wey dey restart as e dey load images fit be memory problem, wey concern hardware. The prompt point to both sides.
3. **Give your verdict.** This na **gold label wey person fit argue about** together with label definitions wey overlap. E no be clear model mistake: another reader fit reasonably choose `setup`.
4. **Decide wetin to do.** Keep the gold label as e dey written. If you change label after you see the model answer, e go raise the score for wrong reason. If you wan change label or definition, do am *before* you run am, then score all 20 questions again.

**No be every mistake be like this one.** Read q03, "What is the difference between overfitting and underfitting?", wey get `ethics`. No way to read that question go make `ethics` correct, so that one na plain model mistake. If you arrange the mistakes by type, you go learn more than from the score alone. And if the gold label for q17 na `setup`, the first run go score 7 out of 20 instead of 6: one label wey person fit argue about fit move the score by one whole question, and that show how little 20 questions fit tell you.

## Make the Model Call One Tool

A **tool** (wey dem also dey call *function call*) na ordinary Python function wey the model fit ask your code to run. The model no dey run anything by itself: e dey write tool name and some arguments, and **na your code dey decide** whether to run am. The tool for this lesson na `lookup_lesson(topic)`. E small and safe on purpose: e only read table wey dem write inside `foundry_local_labeller.py`, e no open any files, use network or return anything apart from lesson title and path, or an `error`.

The back-and-forth get four steps:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**No ever trust arguments wey come from model.** Dem arrive as text, and text fit empty, too long, wrong type or no even be JSON. `run_tool_call` dey check the tool name and arguments *before* the lookup run: exactly one key, `topic`, wey hold string from 1 to 60 characters. Na we make up these calls (dem no come from model output):

*Example run for 2026-12-11, SDK 2.4.1 (notebook run; no model dey involved for this block):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Now make we do the real back-and-forth with the model. We *force* the first step with `ToolChoice.REQUIRED`, so the demo go always show tool call.

*Example run for 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (script run):*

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

Wetin to notice:

* **The back-and-forth work.** The model write `{"topic":"perceptron"}`, our code check am, run the lookup and send the result back. Since we force the first step, this run no tell us whether the model for choose to use the tool by itself. We no test that.
* **Compare the final text with the tool result.** The first sentence match the title `Perceptron` and the folder `lessons/3-NeuralNetworks/03-Perceptron/` (the model no include the file name `README.md`). The second sentence **no** come from the tool, wey only return title and path. Na the model add am, and e no talk much. Tool result fit support part of an answer without supporting everything.
* **`True` for the last line na weak check.** E only talk say the answer mention lesson folder or path. E no talk say every claim for the answer get support.

## Exercises

Each exercise only use the notebook, the script and this folder, and e no need any more downloads.

1. **Review one mistake by hand.** Choose one question from your mistake list wey *no be* q17. Write down the question, gold label, raw answer and your verdict: *model mistake*, *gold label wey person fit argue about*, *scorer too strict* or *prompt no clear*. If you choose "gold label wey person fit argue about", talk which label you go give and why. One template:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Beat the baseline?** Compare the model score with the "always guess one label" score of 4 out of 20. With only 20 questions, the difference big enough to mean anything? Wetin you need find out?
3. **Change the prompt, then check am fairly.** Copy the system prompt enter your own text file, change the wording, then run the script with `--system-prompt-file`. Keep note of every wording wey you try. If you tune the wording as you dey look these 20 questions, the new score no go be fair estimate again. Write 5 to 10 **new** questions wey get gold labels *before* you run dem, and report both scores together with their denominators.
4. **Teach the tool one new word.** The tool no sabi the word "neuron" yet, so e `lookup_lesson("neuron")` go return error. Inside `foundry_local_labeller.py`, add `"neuron"` to the keywords for the Perceptron entry inside the `LESSONS` table, call `lookup_lesson("neuron")` and check say e don return the Perceptron lesson now. Then run the unit tests from this folder: `python -m unittest discover -s tests`. Dem no need SDK or model. Last, change your keyword make e get `"Neuron"` capital letter, then run the tests again. Which test fail, and why the lookup sef no work? (Hint: the lookup turn the topic to small letters before e compare am.)

## Use Am Responsibly

* **Model wey get half a billion parameters no be good classifier.** The score above show say so. E also be score on 20 made-up questions, wey the same people wey write the prompt write, so treat am as classroom exercise, no be benchmark. No use model like this to decide anything about real people, including real learners' messages.
* **Check wetin the model talk, even after e call tool.** The final text for "Let the Model Call a Tool" get claim wey the tool no ever return. Compare answer with the tool result before you repeat am.
* **Use made-up data or data wey people agree to share.** No paste real learners' messages, personal data or anything confidential enter model unless you get right to do am and you know where the text go. To run am locally keep the *model* for your computer. The lesson tell the SDK make e no send non-essential telemetry, but we no inspect network traffic, so we no fit promise say nothing go leave your computer. To download model, e go use network.
* **Put guard rails for tools.** Validate wetin the model send, show am only wetin e need, make tools read-only unless person approve, and keep log of wetin run. `lookup_lesson` dey read fixed table and nothing else.
* **Check the licence.** The lesson only accept models wey their metadata talk say dem get `apache-2.0` or `mit`. Metadata na wetin the publisher claim, so read any model licence before you build on top am.
* **Talk wetin you measure.** Always report score with its denominator, the model, SDK version and prompt, and talk whether you change the prompt after you see the errors.

## How to Fix Problems

Everything wey dey below na normal when you dey try something new, and none of dem mean say na your fault.

| Wetin you see | Why e happen | Wetin to do |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Or pip go print `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Your Python newer pass the range wey the SDK support | Create new virtual environment with Python 3.11 to 3.14, then install again |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | The environment wey dey run the code no get the SDK. For notebook, na the kernel environment be that, no be your terminal own | Install the requirements inside that environment, then restart the kernel |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | You misspell the alias, or e no dey your catalogue | Run `--list` then copy one alias from am. E no download any model |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Na the consent step be this, no be error | Agree with `--consent-download`, or read the next row |
| `cached: False` or `downloaded=no`, but you don already download the model | The SDK search another folder, no be the one wey the model dey inside | Add `--cache-dir <folder with your downloaded models>` (for the notebook, set `CACHE_DIR`) |
| You change `CACHE_DIR` for the notebook but nothing change | The SDK don already dey run for this kernel and e dey keep the first setting | Restart the kernel and run the cells again from the top |
| The first start slow, or the whole run take minutes | For our runs, starting the SDK take 20 to 36 seconds, and busy computer dey slower | Wait, and close programs wey you no need. For our runs, the script use about 1.6 GB memory at the highest point |
| Answer stop halfway for sentence and show `finish: length` | The token limit cut am short | Raise `max_output_tokens`, or accept am, as the labelling step dey do on purpose |
| Your scores no match the examples wey dey here | Another SDK version, model files, hardware or prompt fit give different answers | Compare the numbers *together with their denominators*, and compare the kinds of mistakes, no be the exact score |
| After you upgrade the SDK yourself, the tool step answer "I'm sorry, but I can't assist with that request." | Na wetin we see for SDK 2.5.0 inside small tool test (see "Why This Exact Version of the SDK?") | Go back to the pinned version, or run the tool step and unit tests again before you trust the new one |
| The tool step stop with error wey mention `multi-call assistant turn` (the script print `FAILED: FoundryLocalException: ...`) | The model ask for two tool calls inside one answer, but `ask_with_tool` send result back for only the first call, and the SDK want result for every call. We no see this for the three times we run this lesson (two times we run the script and one time we run the notebook) | Skip the step with `--skip-tool`, or change `ask_with_tool` make e answer every call: one `ToolResultItem` for each call id, all inside the same follow-up request |

## Differences Between Platforms

According to Microsoft's documentation, Foundry Local support Windows, macOS (Apple silicon) and Linux. **We run this lesson on Windows 11 x64 laptop, with the model running on the CPU.** The laptop get graphics processors too (GPUs) and neural processing unit (NPU), but we no use dem. We no run am on macOS or Linux, so we no fit talk whether the pinned SDK go install there, or whether the same alias and CPU variant dey your catalogue. Run `--list` to see wetin your computer get. If alias no dey, the script go stop with clear message and e no go download anything.

The lesson ask for the model **CPU variant** on purpose, so every learner go get the same kind of run. Catalogue fit also get GPU and NPU variants. We no test dem, and dem fit run faster or behave different. The commands to create and activate virtual environment dey different for Windows and macOS or Linux (see Install), and the default folder for downloaded models depend on your system, so add `--cache-dir` if the script no fit find model wey you don already download.

## Wetin We Test, and Wetin We No Test

| Wetin | How | Status |
|---|---|---|
| Scorer, lookup tool, argument checks, answer normalisation, consent decisions | 62 unit tests with fake model, no SDK and no model: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Run am |
| The same 62 unit tests for the other versions inside the range | The same command on Windows 11 x64 with Python 3.11.18, 3.12.16, 3.14.10 and 3.15.2, inside environments wey no get SDK (the tests no need am) | Run am |
| Installing the SDK on Python 3.14 | Inside new virtual environment on Python 3.14.10, `pip install -r requirements.txt` install `foundry-local-sdk` 2.4.1 and `onnxruntime` 1.31.0, and both import successfully. The 62 tests pass there too. We no load any model | Run am (basic check) |
| Chat completion, labelling 20 questions and tool round trip with the real model | The script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (two runs, one with changed prompt) | Run am |
| The notebook | Run am from top to bottom once, inside fresh kernel, with the model already on the computer | Run am |
| The consent branch | The script on computer wey the SDK default folder no get model | Run am |
| Skip messages | Alias wey no dey (Python 3.13.14) and Python 3.15.2 (a pip dry run and the script, without SDK) | Run am |
| The download itself | | **No run** (the model don already dey on the computer) |
| The script with real model on Python 3.11, 3.12 and 3.14, and installing the SDK on 3.11 and 3.12 | | **No run** |
| macOS, Linux, GPU and NPU variants | | **No run** |
| Any model apart from `qwen2.5-0.5b`; letting the model choose the tool by itself | | **No run** |
| Small tool test on SDK 2.4.1 and 2.5.0, wey no be part of this folder | One weather tool, then second request wey send the result back: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Run am |
| SDK 2.5.0 with this lesson own script | | **No run** (see "Why This Exact Version of the SDK?") |

## Wetin to Try Next

If you wan try hosted model instead, see the [Microsoft Foundry extra](../X3-Foundry/README.md). That way need Azure subscription and fit cost money, and this lesson no depend on am. To see how local model turn sentences to vectors, try the [embeddings extra](../X4-Embeddings/README.md).

## Files Wey Dey Inside This Folder

| File | Wetin e be |
|---|---|
| `README.md` | This lesson |
| `X2-FoundryLocal.ipynb` | The notebook, with output from one real run saved inside am |
| `foundry_local_labeller.py` | The helper code and command-line script: the scorer, lookup tool and Foundry Local adapter |
| `support_questions.json` | The 20 made-up questions with their gold labels |
| `requirements.txt` | The SDK wey dem pin to one version |
| `tests/test_scorer.py` | The offline unit tests |

## References

* [Wetin be Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Start with Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Foundry Local SDK reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Foundry Local CLI reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (the command-line tool still dey preview)
* [Foundry Local on GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->