# Compare Embeddings wit Local Model

You don land! Dis optional extra dey go wit [lesson 14, Embeddings](../../5-NLP/14-Embeddings/README.md). E let you try an **embedding model** (a model wey dey turn one sentence into list of numbers) for your own computer, using Foundry Local. The required way no need account, key or payment, and no model go download until you say yes.

You go compare two ways to measure how alike two sentences be. The first na plain **bag of words** wey only dey count words wey dem share. The second na real embedding model. Dem both get score on the same 20 made-up course-support questions, so you fit see for yourself where each one fail.

None of the other lessons depend on dis one, so you fit skip am now and come back anytime you like.

## Wetin You Go Learn

* How to turn text to vectors with local embedding model, and wetin vector of 1024 numbers look like
* How to measure how similar two texts be with **cosine similarity**
* How to build bag-of-words baseline with small number of Python lines, so the embedding model get something to compare am with
* How to score method with **nearest neighbour, leave one out**, and why score need im *denominator* ("15 out of 20", no percentage by itself)
* How to read one wrong answer by hand and decide who make mistake: the method, label or data

## Small Glossary

| Word | Wetin e mean for here |
|---|---|
| embedding | list of numbers wey stand for the meaning of text, made by model |
| vector | any list of numbers; for here, 1024 numbers for the embedding and 232 word counts for bag of words |
| cosine similarity | number from -1 to 1 wey show how much two vectors point the same way; higher one mean say dem resemble each other more |
| bag of words | counting how many times each word show, and no minding the order |
| nearest neighbour | the one wey resemble am pass *other* item |
| leave one out | each question dey compare with the other 19, never with itself |
| gold label | the answer we decide say na correct before any method see the question |
| denominator | the total wey score dey out of: for "15 out of 20", the denominator na 20 |
| alias | short name of model for Foundry Local catalogue |

## Before You Start

| Wetin you need | Details |
|---|---|
| Python | 3.11 to 3.14, the range wey the pinned SDK declare |
| Disk space | about 300 MB for the Python packages, plus 495 MB to download the model (e use 511 MB for disk for our run) |
| Memory | the script use about 1.6 GB at im highest point for our run (1556 MB) |
| Time | give am some minutes. For our runs, embedding the 36 sentences on the CPU take 32 to 53 seconds, and the whole script take 37 to 58 seconds when the model don already download |
| Account, key or payment | none |
| Test am on | Windows 11 x64 laptop, with the model running on CPU (see Platform Differences) |

If you never set up Python for the course, start with [How to run the code](../../0-course-setup/how-to-run.md).

## Install

Open terminal for dis folder (`lessons/X-Extras/X4-Embeddings`) and create **virtual environment**, private folder for packages.

For Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

For macOS or Linux (na the Windows commands only we test):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` get one line: `foundry-local-sdk==2.4.1; python_version < "3.15"`. The `==` pin one version on purpose: na the version we test, and [lesson X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) explain why newer one no automatically better. We no try dis lab on SDK 2.5.0. The marker `python_version < "3.15"` make pip stop if na Python wey SDK no support, and the script go stop with clear message. The package na `foundry-local-sdk`; package wey dem call `foundry-local` na different thing.

## Look Before You Download

Model na big file, so dis lab no go download am behind your back. First, check wetin your catalogue get (dis no download anything):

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

Use the smaller one. The 8b model big pass am more than ten times, and we no run am. We leave default alias out on purpose: na you go choose the model.

Then run the script with the alias. If the model no dey there and you no agree, e go print the facts, talk say nothing download and stop with exit code 2:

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

To agree, add the flag. E go download am once:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Small note about the course model check

The course get [model preflight](../../../etc/model-preflight/README.md) wey dey check model before lesson use am. For `qwen3-embedding-0.6b` e accept the catalogue facts (CPU variant, 495 MB, `apache-2.0`, public source), but im live probes only sabi how to test chat model or tool-calling model. E no fit probe embedding model, and e no ever download anything. So the live check for dis lab na the lab itself: dis script go refuse model wey im task no be `embeddings` or wey im licence no be `apache-2.0` or `mit`, and we run am once with the real model (see Wetin We Test).

## Step 1: Make Your Guess First

Open `support_questions.json`. E get 20 made-up questions, and each one get gold label: `setup`, `notebook`, `concept`, `ethics` or `other`. For example, "Wetin be the difference between overfitting and underfitting?" na `concept`.

Before you run anything, write your guess: out of 20, how many questions go get nearest neighbour with the *same* label, for bag of words and embedding model? Then run the lab and compare.

## Step 2: Run Am

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

The script dey do five things, for dis order:

1. e print the model facts and check dem;
2. e embed the 20 questions and 16 sentences from `pairs.json` for one request, and print the shape and time;
3. e build bag-of-words vector for the same texts (vocabulary of 232 words);
4. for each question, e find im most similar *other* question with each method, and check the gold labels;
5. e print the score for each method, the pairs table and the questions to review.

Useful options: `--limit 10` e use only the first 10 questions (the score go then be out of 10), and `--results-json out.json` e save the scores and timings, without the vectors.

*Example run (part), Windows 11 x64 laptop, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

For four runs on the same computer, both scores stay the same (7 out of 20 and 15 out of 20); na only the times change. Dis na **one** small experiment: see Honest Limits.

## Step 3: Same Meaning or Same Words?

`pairs.json` get 8 made-up pairs of sentences. Four get the same meaning and few words (`same_meaning`), and four get words wey dem share but no get the same meaning (`shared_words`). The script dey print cosine similarity for each pair for both methods:

| Pair | Type | Bag of words | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

For the four `same_meaning` pairs, embedding give higher value pass bag of words every time. For p05 and p06, bag of words give higher value, even though the meanings no be the same. Look p07 and p08 well: embedding give p07 score of 0.964, wey high for pair wey we label as *no* sharing the same meaning. Na result wey worth reading, no hiding: open `pairs.json` and decide whether na the pair, our label or the model get fault. Also remember say cosine values from different models get different scales, so 0.6 from one model no mean the same thing as 0.6 from another.

## Step 4: Read One Mistake by Hand

For our run, the embedding method get 5 mistakes: q03↔q04, q06, q08 and q10. For example, q03 ("Wetin be the difference between overfitting and underfitting?", gold `concept`) get q04 ("How fit training set wey no represent some groups well lead to unfair results?", gold `ethics`) as im nearest neighbour, with cosine of 0.581, and q04 point back to q03. Both na questions about how model dey learn from data, so person wey dey read fit argue about the labels.

Choose one mistake wey you get and ask three questions: na the *model* wey wrong, na the *label* wey person fit argue about, or na the *data* wey too small for the method to find better neighbour? Write one sentence for each. Na only the first one be model error.

## How to Understand the Output

* **Score na count wey get denominator.** "15 out of 20" mean say 15 of the 20 questions get nearest neighbour with the same label.
* **Each `ERR` row** show the question, im nearest neighbour and the cosine. Check the gold label for the neighbour.
* **The script end with warning on purpose:** na one run on small set, and e no show which method better.

## Exercises

1. **Change the vocabulary.** Inside `embedding_tools.py`, find `tokenize` and make am remove the words `the`, `a`, `is`, `how` and `i`. Run the offline tests and then the lab. The bag-of-words score change? Report am with the denominator.
2. **Write new pair.** Add ninth pair to `pairs.json` wey you expect say bag of words go get wrong and embedding go get right. Run the lab. Your prediction correct?
3. **Change the label.** Copy `support_questions.json` go another file, change one gold label wey you think person fit argue about, and run with `--questions your-file.json`. How the score change, and wetin e tell you about score for 20 items?
4. **Use `--limit`.** Run with `--limit 10`. Why score out of 10 no fit compare with score out of 20?
5. **Try the other model.** If you get 5773 MB disk space, run `--list` and then the 8b alias with `--consent-download`. Compare the *types* of mistakes. No ever compare vector from one model with vector from another.

## True Limits

* **20 questions too small well-well for benchmark.** One more or one less correct answer go move the score by 5 percentage points. The same authors write the questions and labels.
* **One run no prove anything about which method better.** The result na for dis model, dis data and dis computer.
* **The bag of words for here na the simplest baseline possible.** Better baseline (for example, one wey give rare words more weight) fit do better, and we no test one.
* **You no fit compare vectors from different models** with each other, because the numbers mean different things.
* **Na data wey dem make up nikan.** No paste real messages from learners or any confidential thing inside model unless you get permission. The prompts dey your computer, because the script no dey use network call to turn text to embeddings. To download the model, e go use network, and the SDK fit still contact network for im own components. We no check network traffic.
* **Check licence.** The lab only dey accept models wey metadata talk say dem get `apache-2.0` or `mit`. Metadata na wetin the publisher claim.

## Cost and Safety

| Item | Wetin you fit expect |
|---|---|
| Money | nothing. No account, no key, no hosted service |
| Download | once, around 495 MB for `qwen3-embedding-0.6b` (around 511 MB for disk for our run) |
| Memory | around 1.6 GB for the highest point for our run |
| CPU time | 32 to 53 seconds to turn 36 sentences to embeddings across our four runs |
| Where dem store the model | inside cache folder wey dem name after the lab: `.ai-for-beginners-x4` inside your user folder, when you no pass `--cache-dir` |
| How to delete am | close any program wey dey use am, then delete that folder. For Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. For macOS or Linux: `rm -rf ~/.ai-for-beginners-x4`. Check the path first, because you no fit undo the delete |

## How to fix problems

| Wetin you see | Why e happen | Wetin to do |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Or pip go print `Ignoring foundry-local-sdk: markers ...` | Your Python version newer pass wetin the SDK support | Create virtual environment with Python 3.11 to 3.14, then install again |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | The environment wey dey run the script no get the SDK | Install the requirements inside that environment |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | The alias get spelling mistake, or your catalogue no list am | Run `--list` then copy alias from am. Nothing don download |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Na the consent step be this, e no be error | Agree with `--consent-download` |
| `cached: False` even though you don already download the model | The SDK check another folder | Add `--cache-dir <folder with your downloaded models>` |
| The run dey take one minute or more | Embedding with CPU dey slow, and computer wey dey busy dey slower | Wait, and close programs wey you no need |
| Your scores no match the examples | Another SDK version, model files or hardware | Compare the numbers *with their denominators* and the kinds of mistakes |

## Differences Between Platforms

According to Microsoft's documentation, Foundry Local support Windows, macOS (Apple silicon) and Linux. **We run this lab for Windows 11 x64 laptop, with the model on CPU.** We no run am for macOS or Linux, and we no use GPU or NPU versions. The lab ask for CPU version on purpose, so every learner go get the same kind of run.

The Microsoft Learn page "Generate text embeddings with Foundry Local" show newer-looking way to read embedding (an `embedding.dimensions` property). That property no dey for the SDK 2.4.1 we pin, so this lab decode the raw numbers by itself, inside `01_compare_embeddings.py`. If you move to newer SDK, run the offline tests and the lab again.

## Wetin We Test, and Wetin We No Test

| Wetin | How | Status |
|---|---|---|
| Maths, bag of words, nearest neighbour, scoring, formatting, the SDK adapter with fake SDK, the consent flow, the documents | The offline tests, without SDK and model: `python -W error -m unittest discover -s tests`, for Windows 11 x64 | Run: 70 tests pass for Python 3.11.18, 3.12.16, 3.13.14 and 3.14.10 |
| The real model | The script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: four runs, the first one with the download | Run |
| `--list`, the alias wey no dey known, and the consent branch (empty cache folder, nothing download) | Python 3.13.14 | Run |
| The 8b model | | **No run** |
| macOS, Linux, GPU and NPU | | **No run** |
| SDK 2.5.0 | | **No run** |
| The bash commands for this README | | **No run** |
| The course preflight probes for this model | The catalogue checks pass; the live probes no apply to embedding model (see the note above) | Partly run |

## Run the Offline Tests

```powershell
python -W error -m unittest discover -s tests
```

Dem no need SDK or model, and dem take less than one second.

## Wetin to Do Next

If you wan try hosted model instead, see the [Microsoft Foundry extra](../X3-Foundry/README.md). That way need Azure subscription and e fit cost money, and this lab no depend on am. To run small chat model for your computer, see the [Foundry Local extra](../X2-FoundryLocal/README.md).

## Files Wey Dey Inside This Folder

| File | Wetin e be |
|---|---|
| `README.md` | This lab |
| `01_compare_embeddings.py` | The command-line script and the Foundry Local adapter |
| `embedding_tools.py` | The helper code: cosine, bag of words, nearest neighbour, scoring, formatting |
| `support_questions.json` | The 20 made-up questions with their gold labels (the same file as the one for X2) |
| `pairs.json` | The 8 made-up sentence pairs |
| `requirements.txt` | The SDK we pin |
| `tests/test_tools.py` | Offline tests for the helper code and the data |
| `tests/test_lab.py` | Offline tests for the script, with fake SDK |
| `tests/test_docs.py` | Offline tests wey make this README and the code stay in sync |

## References

* [Generate text embeddings with Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Wetin be Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local SDK reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lesson 14: Embeddings](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->