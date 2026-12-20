# NER

来自 [AI 初学者课程](https://github.com/microsoft/ai-for-beginners).

## 任务

在本实验中，你需要训练一个用于识别医学术语的命名实体识别模型。

## 数据集

要训练 NER 模型，我们需要一个经过适当标注、包含医学实体的数据集。 [BC5CDR 数据集](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) 包含从 1500 多篇论文中标注出的疾病和化学物质实体。你可以在其网站注册后下载该数据集。

BC5CDR 数据集如下所示：

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

该数据集的前两行是论文标题和摘要，之后是各个实体及其在标题和摘要文本块中的起始位置和结束位置。除了实体类型，你还可以获得该实体在某种医学本体中的本体 ID。

你需要编写一些 Python 代码，将其转换为 BIO 编码。

## 网络

NER 的首次尝试可以使用 LSTM 网络来完成，就像我们在课程中看到的示例一样。不过，在 NLP 任务中， [Transformer 架构](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))，尤其是 [BERT 语言模型](https://en.wikipedia.org/wiki/BERT_(language_model)) 表现要好得多。预训练的 BERT 模型能够理解语言的一般结构，并且可以用相对较小的数据集和较低的计算成本针对特定任务进行微调。

由于我们计划将 NER 应用于医学场景，因此使用在医学文本上训练的 BERT 模型很有意义。微软研究院发布了一个名为 [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (此前名为 *PubMedBERT*; ；参见 [相关论文](https://arxiv.org/abs/2007.15779))。它从头开始使用 [PubMed](https://pubmed.ncbi.nlm.nih.gov/) 知识库中的摘要进行预训练。

这套 <em>事实上的</em> Transformer 模型训练标准是 [Hugging Face Transformers](https://huggingface.co/) 库。它还包含由社区维护的预训练模型库，其中包括 BiomedBERT。要加载并使用这个模型，我们只需要几行代码：

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

这会为我们提供 `model` 模型本身，它是为使用 `classes` 指定的类别数而构建的，以及 `tokenizer` 可将输入文本拆分为词元的对象。你需要将数据集转换为 BIO 格式，同时考虑 BiomedBERT 的分词方式。你可以参考 [这段 Python 代码](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) 作为灵感。

## 要点

如果你想从大量自然语言文本中获得更多见解，这项任务与你可能会遇到的实际任务非常接近。在我们的案例中，我们可以将训练好的模型应用于 [与 COVID 相关的论文数据集](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) ，看看我们能从中获得哪些见解。 [这篇博文](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) 和 [这篇论文](https://www.mdpi.com/2504-2289/6/1/4) 介绍了如何使用 NER 对这批论文开展研究。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->