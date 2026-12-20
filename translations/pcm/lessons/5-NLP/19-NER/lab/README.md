# NER

Lab Assignment wey come from [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Task

For dis lab, you need train model wey go recognize named entities for medical terms.

## Di Dataset

To train NER model, we need dataset wey dem label properly with medical entities. [BC5CDR dataset](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) get diseases and chemical entities wey dem label from more than 1500 papers. You fit download di dataset afta you register for their website.

BC5CDR Dataset dey look like dis:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

For dis dataset, di first two lines get paper title and abstract, then individual entities dey follow, with their beginning and ending positions inside di title+abstract block. Apart from di entity type, you also get di ontology ID of dis entity inside some medical ontology.

You go need write some Python code to change dis into BIO encoding.

## Di Network

You fit make your first try at NER with LSTM network, like di example wey you see during di lesson. But for NLP tasks, [transformer architecture](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), and especially [BERT language models](https://en.wikipedia.org/wiki/BERT_(language_model)) dey get much better results. BERT models wey dem train beforehand understand di general structure of language, and dem fit fine-tune am for specific tasks with fairly small datasets and computing costs.

Since we plan to use NER for medical work, e make sense to use BERT model wey dem train on medical texts. Microsoft Research don release one model wey dem train beforehand, and dem call am [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (dem bin call am before *PubMedBERT*; check di [publication](https://arxiv.org/abs/2007.15779)). Dem train am from scratch with abstracts from di [PubMed](https://pubmed.ncbi.nlm.nih.gov/) repository.

Di *de facto* standard wey dem dey use to train transformer models na di [Hugging Face Transformers](https://huggingface.co/) library. E also get repository of models wey community members dey maintain and train beforehand, including BiomedBERT. To load and use dis model, we only need a few lines of code:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Dis one give us di `model` self, wey dem build for token classification task wey use `classes` number of classes, plus di `tokenizer` object wey fit split input text into tokens. You go need change di dataset to BIO format, while you dey consider BiomedBERT tokenization. You fit use [dis small piece of Python code](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) as inspiration.

## Wetin to Take Away

Dis task dey very close to di real task wey you fit face if you wan understand large amounts of natural language texts better. For our case, we fit use our trained model on di [dataset of COVID-related papers](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) and see wetin we fit learn from am. [Dis blog post](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) and [dis paper](https://www.mdpi.com/2504-2289/6/1/4) explain di research wey person fit do on dis collection of papers with NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->