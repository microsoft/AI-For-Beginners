# Compare Embeddings with a Local Model

Welcome! This optional extra goes with [lesson 14, Embeddings](../../5-NLP/14-Embeddings/README.md). It lets you try an **embedding model** (a model that turns a sentence into a list of numbers) on your own computer, using Foundry Local. The required path needs no account, no key and no payment, and no model is downloaded until you say yes.

You will compare two ways to measure how alike two sentences are. The first is a plain **bag of words** that only counts shared words. The second is a real embedding model. Both are scored on the same 20 made-up course-support questions, so that you can see for yourself where each one fails.

None of the other lessons depends on this one, so you can skip it now and come back whenever you like.

## What You Will Learn

* How to turn text into vectors with a local embedding model, and what a vector of 1024 numbers looks like
* How to measure the similarity of two texts with **cosine similarity**
* How to build a bag-of-words baseline in a few lines of Python, so that the embedding model has something to be compared with
* How to score a method with **nearest neighbour, leave one out**, and why a score needs its *denominator* ("15 of 20", not a bare percentage)
* How to read one wrong answer by hand and decide who made the mistake: the method, the label or the data

## A Few Words

| Word | What it means here |
|---|---|
| embedding | a list of numbers that stands for the meaning of a text, made by a model |
| vector | any list of numbers; here, 1024 numbers for the embedding and 232 word counts for the bag of words |
| cosine similarity | a number from -1 to 1 for how much two vectors point the same way; higher means more alike |
| bag of words | counting how often each word appears, and ignoring the order |
| nearest neighbour | the most similar *other* item |
| leave one out | each question is compared with the other 19, never with itself |
| gold label | the answer we decided was right before any method saw the question |
| denominator | the total that a score is out of: in "15 of 20" the denominator is 20 |
| alias | the short name of a model in the Foundry Local catalogue |

## Before You Start

| What you need | Details |
|---|---|
| Python | 3.11 to 3.14, the range that the pinned SDK declares |
| Disk space | about 300 MB for the Python packages, plus 495 MB to download the model (it used 511 MB on disk in our run) |
| Memory | the script used about 1.6 GB at its peak in our run (1556 MB) |
| Time | allow a few minutes. In our runs, embedding the 36 sentences on the CPU took 32 to 53 seconds, and the whole script took 37 to 58 seconds with the model already downloaded |
| Account, key or payment | none |
| Tested on | A Windows 11 x64 laptop, with the model running on the CPU (see Platform Differences) |

If you have not set up Python for the course yet, start with [How to run the code](../../0-course-setup/how-to-run.md).

## Install

Open a terminal in this folder (`lessons/X-Extras/X4-Embeddings`) and create a **virtual environment**, a private folder of packages.

On Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

On macOS or Linux (we tested the Windows commands only):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` contains one line: `foundry-local-sdk==2.4.1; python_version < "3.15"`. The `==` pins one version on purpose: it is the version we tested, and [lesson X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) explains why a newer one is not automatically better. We did not try this lab on SDK 2.5.0. The marker `python_version < "3.15"` stops pip on a Python that the SDK does not support, and the script then stops with a clear message. The package is `foundry-local-sdk`; a package called `foundry-local` is a different thing.

## Look Before You Download

A model is a large file, so this lab never downloads it behind your back. First, see what your catalogue offers (this downloads nothing):

```powershell
python 01_compare_embeddings.py --list
```

*Example run on 2026-12-12, Windows 11 x64 laptop, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Use the smaller one. The 8b model is more than ten times bigger, and we did not run it. There is no default alias on purpose: you choose the model.

Then run the script with the alias. If the model is missing and you did not agree, it prints the facts, says that nothing was downloaded and stops with exit code 2:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

To agree, add the flag. The download happens once:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### A note on the course's model check

The course has a [model preflight](../../../etc/model-preflight/README.md) that checks a model before a lesson uses it. For `qwen3-embedding-0.6b` it accepted the catalogue facts (a CPU variant, 495 MB, `apache-2.0`, a public source), but its live probes only know how to test a chat model or a tool-calling model. It could not probe an embedding model, and it never downloads. So the live check for this lab is the lab itself: this script refuses a model whose task is not `embeddings` or whose licence is not `apache-2.0` or `mit`, and we ran it once with the real model (see What We Tested).

## Step 1: Predict First

Open `support_questions.json`. It has 20 made-up questions, each with a gold label: `setup`, `notebook`, `concept`, `ethics` or `other`. For example, "What is the difference between overfitting and underfitting?" is `concept`.

Before you run anything, write down a guess: out of 20, how many questions will have a nearest neighbour with the *same* label, for the bag of words, and for the embedding model? Then run the lab and compare.

## Step 2: Run It

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

The script does five things, in this order:

1. prints the model facts and checks them;
2. embeds the 20 questions and 16 sentences from `pairs.json` in one request, and prints the shape and the time;
3. builds a bag-of-words vector for the same texts (a vocabulary of 232 words);
4. for each question, finds its most similar *other* question with each method, and checks the gold labels;
5. prints the score of each method, the pairs table and the questions to review.

Useful options: `--limit 10` uses only the first 10 questions (the score is then out of 10), and `--results-json out.json` saves the scores and timings, without the vectors.

*Example run (excerpt), Windows 11 x64 laptop, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

In three runs on the same computer, both scores were the same (7 of 20 and 15 of 20); only the times changed. This is **one** small experiment: see Honest Limits.

## Step 3: Same Meaning or Same Words?

`pairs.json` has 8 made-up pairs of sentences. Four share a meaning and few words (`same_meaning`), and four share words but not a meaning (`shared_words`). The script prints the cosine similarity of each pair for both methods:

| Pair | Kind | Bag of words | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

For the four `same_meaning` pairs the embedding gave a higher value than the bag of words each time. For p05 and p06 the bag of words gave the higher value, even though the meanings differ. Look at p07 and p08 with care: the embedding scored p07 at 0.964, which is high for a pair that we labelled as *not* sharing a meaning. That is a result worth reading, not hiding: open `pairs.json` and decide whether the pair, our label or the model is at fault. Also note that cosine values of different models are on different scales, so 0.6 from one model does not mean the same as 0.6 from another.

## Step 4: Read One Error by Hand

In our run the embedding method had 5 errors: q03↔q04, q06, q08 and q10. For example, q03 ("What is the difference between overfitting and underfitting?", gold `concept`) had q04 ("How can a training set that under-represents some groups lead to unfair results?", gold `ethics`) as its nearest neighbour, with a cosine of 0.581, and q04 pointed back at q03. Both are questions about how a model learns from data, so a reader could argue about the labels.

Pick one error of your own and ask three questions: is the *model* wrong, is the *label* arguable, or is the *data* too small for the method to find a better neighbour? Write one sentence for each. Only the first one is a model error.

## How to Read the Output

* **A score is a count out of a denominator.** "15 of 20" means 15 of the 20 questions had a nearest neighbour with the same label.
* **Each `ERR` row** shows the question, its nearest neighbour and the cosine. Check the neighbour's gold label.
* **The script ends with a warning on purpose:** it is one run on a tiny set, and it does not show which method is better.

## Exercises

1. **Change the vocabulary.** In `embedding_tools.py`, find `tokenize` and make it drop the words `the`, `a`, `is`, `how` and `i`. Run the offline tests and then the lab. Did the bag-of-words score change? Report it with its denominator.
2. **Write a new pair.** Add a ninth pair to `pairs.json` that you expect the bag of words to get wrong and the embedding to get right. Run the lab. Was your prediction right?
3. **Break the label.** Copy `support_questions.json` to a new file, change one gold label that you think is arguable, and run with `--questions your-file.json`. How did the score move, and what does that tell you about a score on 20 items?
4. **Use `--limit`.** Run with `--limit 10`. Why is a score out of 10 not comparable with a score out of 20?
5. **Try the other model.** If you have the disk space for 5773 MB, run `--list` and then the 8b alias with `--consent-download`. Compare the *kinds* of mistakes. Never compare a vector from one model with a vector from another.

## Honest Limits

* **20 questions are far too few for a benchmark.** One more or one fewer correct answer moves the score by 5 percentage points. The questions were written by the same authors as the labels.
* **One run proves nothing about which method is better.** The result is for this model, this data and this computer.
* **The bag of words here is the simplest possible baseline.** A better baseline (for example, one that weights rare words) could do better, and we did not test one.
* **Vectors from different models cannot be compared** with each other, because the numbers mean different things.
* **Made-up data only.** Do not paste real learners' messages or anything confidential into a model unless you have the right to. The prompts stay on your computer, because the script uses no network call to embed text. Downloading the model uses the network, and the SDK may still contact the network for its own components. We did not inspect network traffic.
* **Check the licence.** The lab only accepts models whose metadata says `apache-2.0` or `mit`. Metadata is the publisher's claim.

## Cost and Safety

| Item | What to expect |
|---|---|
| Money | none. No account, no key, no hosted service |
| Download | once, about 495 MB for `qwen3-embedding-0.6b` (about 511 MB on disk in our run) |
| Memory | about 1.6 GB at the peak in our run |
| CPU time | 32 to 53 seconds to embed 36 sentences in our four runs |
| Where the model is stored | in a cache folder named after the lab: `.ai-for-beginners-x4` in your user folder, when you do not pass `--cache-dir` |
| How to delete it | close any program that uses it, then delete that folder. On Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. On macOS or Linux: `rm -rf ~/.ai-for-beginners-x4`. Check the path first, because the delete cannot be undone |

## Troubleshooting

| What you see | Why it happens | What to do |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Or pip prints `Ignoring foundry-local-sdk: markers ...` | Your Python is newer than the SDK supports | Create a virtual environment with Python 3.11 to 3.14 and install again |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | The SDK is missing from the environment that runs the script | Install the requirements into that environment |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | The alias is misspelled, or your catalogue does not list it | Run `--list` and copy an alias from it. Nothing was downloaded |
| `This model is not downloaded yet ... Nothing has been downloaded.` | This is the consent step, not an error | Agree with `--consent-download` |
| `cached: False` although you already downloaded the model | The SDK looked in a different folder | Add `--cache-dir <folder with your downloaded models>` |
| The run takes a minute or more | Embedding on a CPU is slow, and a busy computer is slower | Wait, and close programs you do not need |
| Your scores differ from the examples | Another SDK version, model files or hardware | Compare the numbers *with their denominators* and the kinds of mistakes |

## Platform Differences

Foundry Local supports Windows, macOS (Apple silicon) and Linux, according to Microsoft's documentation. **We ran this lab on a Windows 11 x64 laptop, with the model on the CPU.** We did not run it on macOS or Linux, and we did not use GPU or NPU variants. The lab asks for the CPU variant on purpose, so that every learner gets the same kind of run.

The Microsoft Learn page "Generate text embeddings with Foundry Local" shows a newer-looking way to read an embedding (an `embedding.dimensions` property). That property does not exist in the pinned SDK 2.4.1, so this lab decodes the raw numbers itself, in `01_compare_embeddings.py`. If you move to a newer SDK, run the offline tests and the lab again.

## What We Tested, and What We Did Not

| What | How | Status |
|---|---|---|
| Maths, bag of words, nearest neighbour, scoring, formatting, the SDK adapter with a fake SDK, the consent flow, the documents | The offline tests, no SDK and no model: `python -W error -m unittest discover -s tests`, on Windows 11 x64 | Executed: 70 tests passed on Python 3.11.18, 3.12.16, 3.13.14 and 3.14.10 |
| The real model | The script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: four runs, the first with the download | Executed |
| `--list`, the unknown alias, and the consent branch (empty cache folder, nothing downloaded) | Python 3.13.14 | Executed |
| The 8b model | | **Not run** |
| macOS, Linux, GPU and NPU | | **Not run** |
| SDK 2.5.0 | | **Not run** |
| The bash commands in this README | | **Not run** |
| The course's preflight probes on this model | The catalogue checks passed; the live probes do not apply to an embedding model (see the note above) | Partly run |

## Run the Offline Tests

```powershell
python -W error -m unittest discover -s tests
```

They need no SDK and no model, and they take under a second.

## Where to Go Next

If you want to try a hosted model instead, see the [Microsoft Foundry extra](../X3-Foundry/README.md). That route needs an Azure subscription and may cost money, and this lab does not depend on it. To run a small chat model locally, see the [Foundry Local extra](../X2-FoundryLocal/README.md).

## Files in This Folder

| File | What it is |
|---|---|
| `README.md` | This lab |
| `01_compare_embeddings.py` | The command-line script and the Foundry Local adapter |
| `embedding_tools.py` | The helper code: cosine, bag of words, nearest neighbour, scoring, formatting |
| `support_questions.json` | The 20 made-up questions with their gold labels (the same file as in X2) |
| `pairs.json` | The 8 made-up sentence pairs |
| `requirements.txt` | The pinned SDK |
| `tests/test_tools.py` | Offline tests of the helper code and the data |
| `tests/test_lab.py` | Offline tests of the script, with a fake SDK |
| `tests/test_docs.py` | Offline tests that keep this README and the code in step |

## References

* [Generate text embeddings with Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [What is Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local SDK reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lesson 14: Embeddings](../../5-NLP/14-Embeddings/README.md)
