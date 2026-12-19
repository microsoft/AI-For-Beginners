# Named Entity Recognition

Up till now, we don mostly focus on one NLP task - classification. But, neural networks fit also handle other NLP tasks. One of these tasks na **[Named Entity Recognition](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), wey dey identify specific things inside text, like places, people names, date-time periods, chemical formulas and so on.

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Example of how to use NER

Make we say you wan develop natural language chat bot, like voice assistant such as Amazon Alexa. The way intelligent chat bots dey work na to *understand* wetin the user want by doing text classification on the input sentence. The result of this classification na wetin dem call **intent**, wey dey decide wetin the chat bot suppose do.

<img alt="Bot NER" src="../../../../../translated_images/pcm/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Image by the author

But user fit provide some parameters as part of the phrase. For example, when e ask about weather, e fit mention a location or date. Bot suppose fit understand those entities, and fill the parameter slots as e suppose before e perform the action. Na exactly here NER dey come in.

> ✅ Another example na [analyzing scientific medical papers](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). One of the main things we need to look for na specific medical terms, like diseases and medical substances. We fit probably extract small number of diseases with substring search, but more complex entities, like chemical compounds and medication names, need a more complex approach.

## NER as Token Classification

NER models na basically **token classification models**, because for each input token, we need decide whether e belong to an entity or not, and if e do - which entity class e belong to.

Make we look this paper title:

**Tricuspid valve regurgitation** and **lithium carbonate** **toxicity** in a newborn infant.

The entities here na:

* Tricuspid valve regurgitation na disease (`DIS`)
* Lithium carbonate na chemical substance (`CHEM`)
* Toxicity na disease too (`DIS`)

Notice say one entity fit cover several tokens. And, like this example, we need distinguish between two entities wey follow one another. So, e dey common to use two classes for each entity - one wey show the first token of the entity (wey dem often call the `B-` prefix, for **b**eginning), and another one - the rest of the entity (`I-`, wey dem use for **i**nner token). We dey also use `O` as class to represent all the **o**ther tokens. Dem dey call this kind token tagging [BIO tagging](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (or IOB). When we tag am, our title go look like this:

Token | Tag
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### How to read and write BIO tags

The `B-` prefix na wetin make us fit separate two entities of the same type wey dey side by side, because each new `B-` tag dey start a new entity. Make we look general example wey use person (`PER`), organization (`ORG`) and location (`LOC`) entities:

Token | Tag | Comment
------|-----|--------
Angela | B-PER | new person entity start here
Merkel | I-PER | ...and e continue
visited | O | no be part of any entity
the | O |
United | B-ORG | new organization start here
Nations | I-ORG | ...and e continue
in | O |
New | B-LOC | new location start here
York | I-LOC | ...and e continue
. | O |

To turn tags back to entities na simple loop: start new entity for every `B-X`, extend am for every `I-X` of the same type, and close am for `O` (or when the next entity start). Model fit produce orphan `I-X`: inside tag wey no get entity of that type before am. Like the default evaluation of `seqeval`, we dey treat am as the beginning of a new entity, even when the entity type change:

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

If we call am on the table above, e go return `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

For `["met", "Angela", "Merkel", "."]` with tags `O I-PER I-PER O`, the decoder go return `[("PER", "Angela Merkel")]`. Against gold tags `O B-PER I-PER O`, `seqeval` gives F1 = 1.0: the returned entity and the entity we score match. If `I-ORG` follows `I-PER`, e go start an organization instead of extending the person.

Dem sometimes dey call the scheme we describe above IOB2. You fit also come across *IOB1* (where `B-` dem only use am to separate two entities of the same type wey dey side by side) and *BIOES* (wey add `E-` for the **e**nd of an entity and `S-` for **s**ingle-token entities). The ideas na the same; just make sure say you use one scheme consistently for training and evaluation.

Since we need build one-to-one match between tokens and classes, we fit train rightmost **many-to-many** neural network model from this picture:

![Image showing common recurrent neural network patterns.](../../../../../translated_images/pcm/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Image from [this blog post](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) by [Andrej Karpathy](http://karpathy.github.io/). NER token classification models match the network architecture for the right side of this picture.*

## How to train NER models

Since NER model na basically token classification model, we fit use RNNs we don already sabi for this task. For this case, each block of the recurrent network dey return a tag ID. The [TensorFlow notebook](NER-TF.ipynb) show how to train LSTM for token classification.

### Fine-tuning a pre-trained transformer

LSTMs na good place to start, but for real life most modern NER systems dey fine-tune pre-trained transformer like [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (see the [previous lessons](../18-Transformers/README.md)). The pre-trained model don already "know" plenty about the language, so small labeled dataset and small amount of training dey enough. The steps na:

1. Take pre-trained model and put small classification layer on top of **every** token's output vector (for the [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) library, this na `AutoModelForTokenClassification`). The number of output classes na `2 * (number of entity types) + 1`: one `B-` and one `I-` class for each entity type, plus `O`.
2. Turn your dataset into words with BIO tags and tokenize am with the tokenizer for the pre-trained model (we go talk more about this for the next section).
3. Train with the usual cross-entropy loss wey dem calculate for every token, using small learning rate (around `2e-5` to `5e-5`) for some epochs.
4. Evaluate the model with entity-level metrics (see below) on data wey you keep aside, and run am on your own sentences.

### Sub-word tokens and label alignment

One practical complication dey. Transformer models no dey work with whole words, but with **sub-word tokens**: rare word dey split into several pieces, and dem dey add special tokens like `[CLS]` and `[SEP]` to the sentence. Because of this, the number of tokens no longer match the number of word-level tags! For example, general-purpose BERT tokenizer dey split the word `Tricuspid` into `Tri`, `##cus` and `##pid` (the `##` prefix dey show say the word dey continue), so we need decide wetin to do with the single tag `B-DIS` wey belong to that word.

The tokenizer dey help us with this: e fit tell us which original word each token come from (`word_ids()` for Hugging Face tokenizers). The strategy wey people dey use pass na:

* give the word label to the **first** sub-word token;
* give the special value `-100` to all the other tokens (special tokens and continuation pieces). Na this value PyTorch's cross-entropy loss dey ignore by default, so these positions no dey add to the training loss and dem dey skip am during evaluation.

Token | Word | Label wey dem use for training
------|------|------------------------
[CLS] | *(special)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(special)* | -100

Another option na to label all the word pieces, and change `B-DIS` to `I-DIS` for the continuation pieces. Whichever one you choose, when you dey predict, read the tag of the first sub-word as the tag for the whole word. The [example notebook](NER-PyTorch.ipynb) show how to do this alignment for real.

## How to evaluate NER models

How we go know whether NER model good? The first idea na to measure **token accuracy**: the percentage of tokens wey get the correct tag. Unfortunately, this number dey mislead plenty, because for most texts, most of the tokens na `O` (for the popular CoNLL-2003 dataset, e pass 80%). A "model" wey always output `O` go get high accuracy without finding even one entity!

Wetin we really care about na whether we find whole **entities**. For **entity-level** evaluation, predicted entity go count as correct only if both the boundaries *and* the type match exactly with real (gold) entity. Then we fit count:

* **True positives (TP)**: predicted entities wey match gold entity exactly;
* **False positives (FP)**: predicted entities wey no match any gold entity;
* **False negatives (FN)**: gold entities wey the model miss.

From these, we dey calculate **precision** = TP / (TP + FP) (how many of the entities we find correct), **recall** = TP / (TP + FN) (how many of the real entities we find), and **F1**, wey be their harmonic mean: 2 * precision * recall / (precision + recall).

Make we see how e work for short sentence:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Gold | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Predicted | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

The model get 7 out of 9 tokens correct (78% token accuracy). The gold entities na `Barack Obama` (PER), `Honolulu` (LOC) and `Hawaii` (LOC). The model find `Obama` (PER), `Honolulu` and `Hawaii`. Na only the last two match exactly, so TP = 2, FP = 1 (`Obama`, wrong boundary), FN = 1 (`Barack Obama`), and precision = recall = F1 = 2/3 ≈ 0.67. If boundary miss small, e still count as complete miss, and na why entity-level scores dey usually lower than token accuracy - and dey tell the truth pass.

You no need implement this yourself: the [`seqeval`](https://github.com/chakki-works/seqeval) library dey calculate entity-level precision, recall and F1 from lists of BIO tags, for each entity type and overall:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ If you get several entity types, you fit average the scores for each type in different ways (*micro* average dey count all entities together; *macro* average dey give every type the same weight). Which one you go check if one rare entity type matter plenty for your application?

## ✍️ Example Notebooks: NER

Continue your learning with these notebooks:

* [NER with TensorFlow](NER-TF.ipynb)
* [NER wit PyTorch and Transformers](NER-PyTorch.ipynb) - fine-tune one small pre-trained transformer (DistilBERT) for one subset of CoNLL-2003

For the PyTorch notebook, use Python 3.11 or 3.12 for one separate environment from the TensorFlow lessons. From this folder, create environment wit `python -m venv .venv` (check `python --version` first). Install the lesson packages wit the command for your operating system:

| Operating system | Install command |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS or Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Open the notebook for VS Code or your Jupyter installation wey you already get, then select this `.venv` environment kernel. Make sure say the notebook dey work inside this lesson folder. The first notebook cell still run `%pip install -r requirements.txt`; no hidden installs wey no get pinned versions dey inside. You need internet to download the packages, dataset and model the first time. The default experiment use 2,000 training sentences for 3 epochs and 500 sentences each for validation and testing.

This lesson pin NumPy 2 and PyArrow together because the current PyArrow wheels need NumPy 2. No install this stack on top the course Gensim environment, wey need NumPy 1.

**EXECUTED-FULL, 2026-12-12:** All 17 code cells run wit the default settings for Linux Docker on CPU, using Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 and PyArrow 26.0.1. The notebook take 630.29 seconds (about 10.5 minutes), wit two computation threads and container limit of four CPUs. Validation entity precision/recall/F1 na 0.860/0.868/0.864; test entity F1 na 0.829. Validation token accuracy na 97.7%, compared wit 83.6% for always predicting `O`. These na results from one seeded run; dem no be guaranteed scores or hardware benchmark. The custom-sentence example still classify wrongly `Eiffel Tower` as organization.

From the repository root, run the decoder regression tests wit `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** all four tests pass for the same environment, checking both this lesson snippet and the notebook against `seqeval`. To run the full notebook again wit an executed copy and JSON report, use the [notebook harness](../../../etc/notebook-tests/README.md); the dependencies for running am dey separate from this lesson requirements. Dem never run training for native Windows, macOS or GPU **NOT RUN**: na Linux Docker CPU only dem use for this check. Dem no change or run the TensorFlow notebook and optional challenge versions again.

**Open-weight model check, 2026-12-12.** Both model and tokenizer load `distilbert/distilbert-base-cased` for revision `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, using safetensors weights. The [model card wey publisher pin](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) and the [current Transformers documentation](https://huggingface.co/docs/transformers/model_doc/distilbert) talk about token-classification support. The publisher no give any deprecation or retirement dates, so lifecycle dates and availability for six months dey **UNVERIFIED**. This na local exercise, e no be approval for hosted-model lifecycle. Dem still pin the dataset to revision `3a0c0677d3177b6122fceed3239dda7a5de6a514`; check the [dataset card and license](https://huggingface.co/datasets/tomaarsen/conll2003) before you use am for other things.

> **Dataset.** `NER-TF.ipynb` train with the Kaggle [Annotated Corpus for Named Entity Recognition](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). The file `ner_dataset.csv` no dey inside this repository: download am from Kaggle put am beside the notebook before you run am.

## Conclusion

One NER model na **token classification model**, wey mean say you fit use am to do token classification. This na very common task for NLP, wey help identify specific entities inside text, like places, names, dates and more.

## 🚀 Challenge

Complete the assignment wey dey linked below to train one named entity recognition model for medical terms, then try am with another dataset.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Review & Self Study

Read through the blog [The Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) and follow the Further Reading section inside the article to deepen wetin you sabi.

## [Assignment](lab/README.md)

For the assignment for this lesson, you go train one medical entity recognition model. You fit start by training an LSTM model as this lesson describe, then continue with the BERT transformer model. Read [the instructions](lab/README.md) to get all the details.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->