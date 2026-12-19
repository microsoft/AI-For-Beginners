# 自然语言处理

![涂鸦中的 NLP 任务概览](../../../../translated_images/zh-CN/ai-nlp.b22dcb8ca4707cea.webp)

本节将重点介绍如何使用神经网络处理与 **自然语言处理 (NLP)**. 相关的任务。我们希望计算机能够解决许多 NLP 问题：

* <strong>文本分类</strong> 是一个典型的文本序列分类问题。例如，将电子邮件分类为垃圾邮件或非垃圾邮件，或将文章归类为体育、商业、政治等类别。此外，在开发聊天机器人时，我们通常需要理解用户想表达什么——这种情况下我们处理的是 <strong>意图分类</strong>. 意图分类通常需要处理许多类别。
<em> <strong>情感分析</strong> 用于识别文本的情感。它可以是一个分类任务 (例如，正面或负面) 也可以是回归任务 (预测连续分值)。在 <strong>基于方面的情感分析</strong> (ABSA)中，我们将情感归因于不同方面，例如： </em>在这家餐厅，我喜欢这里的菜品，但氛围糟透了*.
<em> <strong>命名实体识别</strong> (NER) 指从文本中提取特定实体的问题。例如，我们可能需要理解短语 </em>我明天要飞去巴黎<em> 单词 </em>明天<em> 表示 DATE（日期），而 </em>巴黎* 是 LOCATION（地点）。  
* <strong>关键词提取</strong> 与 NER 类似，但我们需要自动提取对句子含义重要的词语，而不需要针对特定实体类型进行预训练。
* <strong>文本聚类</strong> 当我们想要将相似的句子归为一组时，这种方法会很有用，例如，将技术支持对话中的相似请求归为一组。
* <strong>问答</strong> 指模型回答特定问题的能力。模型接收一段文本和一个问题作为输入，并需要提供文本中包含该问题答案的位置 (或者有时生成答案文本).
<em> <strong>文本生成</strong> 是模型生成新文本的能力。它可以被视为一种分类任务，用于预测下一个字母/根据某个 </em>文本提示*. 被称为大型语言模型的高级文本生成模型 (GPT 系列就是一个例子，参见 [第 20 课](./20-LangModels/README.md))，能够使用一种称为 [提示编程](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) 或 [提示工程](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* <strong>文本摘要</strong> 是一种让计算机“阅读”长篇文本并用几句话概括其内容的技术。
* <strong>机器翻译</strong> 可以看作是结合了对一种语言中文本的理解和用另一种语言生成文本。

最初，大多数 NLP 任务都是使用语法等传统方法解决的。例如，在机器翻译中，解析器会将原始句子转换为语法树，然后提取更高层次的语义结构来表示句子的含义，再根据这一含义和目标语言的语法生成译文。如今，许多 NLP 任务使用神经网络可以更有效地解决。

> 许多经典 NLP 方法都通过以下工具实现： [自然语言处理工具包 (NLTK)](https://www.nltk.org) Python 库。网上有一本很棒的 [NLTK Book](https://www.nltk.org/book/) ，其中介绍了如何使用 NLTK 解决不同的 NLP 任务。

在本课程中，我们主要关注如何使用神经网络处理 NLP，并会在需要时使用 NLTK。

我们已经学习了如何使用神经网络处理表格数据和图像。这些数据类型与文本之间的主要区别在于，文本是长度可变的序列，而图像的输入大小是预先已知的。卷积网络可以从输入数据中提取模式，但文本中的模式更为复杂。例如，否定词与主语之间可能隔着任意多个词 (例如， <em>我不喜欢橙子</em>, 与 *我不喜欢那些又大又鲜艳、味道可口的橙子*)，但它们仍应被理解为同一种模式。因此，为了处理语言，我们需要引入新型神经网络，例如 <em>循环网络</em> 和 *Transformer 模型*.

## 安装库

PyTorch 的依赖项 (`requirements-pytorch.txt`) 和 TensorFlow 的依赖项 (`requirements-tf.txt`) 已针对当前 notebooks 更新。具体来说：

* PyTorch notebooks 不再使用 `torchtext`，它的 [开发已经停止](https://docs.pytorch.org/text/stable/)。它们使用每个课程文件夹中的小型辅助工具加载数据并构建词汇表；嵌入 notebook 中的 GloVe 向量则来自 `nlpdata.py` 每个课程文件夹中的辅助工具，嵌入 notebook 中的 GloVe 向量则来自 `gensim.downloader`.
* TensorFlow notebooks 使用 Keras 3，版本固定在 [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21、Keras 3.15、Gensim 4)。该文件未列出 Hugging Face Transformers： [Transformers v5 移除了 TensorFlow 后端](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax)，因此 TensorFlow transformer notebook 会自行构建 transformer 模块，不会微调 Hugging Face BERT 模型；如需进行此操作，请使用 PyTorch notebook。
* `tensorflow_text` 没有适用于 Windows 的 wheel 包，因此仅在 Linux 和 macOS 上安装。TensorFlow notebooks 都不需要它。
* `tensorflow-datasets` 导入 `importlib_resources` ，但仅在 Python 低于 3.9 时才声明它，因此此文件和课程 requirements 都将其列出。它们还固定使用 PyArrow 25.0.0，以保持与课程的 NumPy 1.26 环境兼容。根目录的 requirements 现在也使用相同的 TensorFlow 2.21 系列；较早的 TensorFlow 2.17 环境可能会与 protobuf 发生冲突 (请参见 [troubleshoot.md](../../troubleshoot.md)).
* TensorFlow 命名实体识别 notebook 需要 `ner_dataset.csv` 来自 [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)的文件，你必须将其下载到 notebook 文件夹中。

请使用隔离环境，并检查所选 notebook 的依赖项。这两个框架的 requirements 是分开的。

**已执行 - 完整测试:** 当前 TensorFlow requirements 已在 Linux Docker 中与课程及 Binder requirements 一起安装，使用的 Python 版本为 3.11.18 和 3.12.16，NumPy 版本为 1.26.4，SciPy 版本为 1.13.1。在仓库根目录运行时， `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` 通过了全部八项离线检查，包括数据集准备、分词、训练和模型保存。

**已执行 - 冒烟测试:** 这些 requirements 的早期版本曾在 Python 3.13 上安装，六个 TensorFlow Datasets notebooks 和七个 PyTorch notebooks 均运行至前六个代码单元。

**未运行:** 尚未在更新后的软件栈上重新完整运行 NLP notebooks。有些 notebook 会下载数据集或预训练模型 (嵌入 notebook 会下载约 1.7 GB 数据)，这可能需要大量磁盘空间和网络连接。

> 你可以在以下平台尝试使用 TensorFlow 学习 NLP： [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## 关于 PyTorch 辅助代码的说明

PyTorch 辅助工具在其数据集词汇表中将索引 0 保留用于填充，将索引 1 保留用于未知词。使用外部词汇表时，如果没有 `<unk>`，请提供一个 `unk` 索引用于 `encode` ，并确保模型有对应的嵌入行。报告的每轮损失是各批次标量损失按样本数加权后的平均值；对于按总和归约的损失，则除以样本数量。

## GPU 警告

本节中的一些示例会训练相当大的模型。
* **使用支持 GPU 的计算机**: 建议在支持 GPU 的计算机上运行 notebooks，以减少使用大型模型时的等待时间。
* **GPU 内存限制**: 在 GPU 上运行时可能会遇到 GPU 内存不足的情况，尤其是在训练大型模型时。
* **GPU 内存占用**: 训练期间占用的 GPU 内存量取决于多种因素，包括小批量大小。
* <strong>减小小批量大小</strong>: 如果遇到 GPU 内存问题，可以考虑在代码中减小小批量大小。
* **释放 TensorFlow GPU 内存**: 较旧版本的 TensorFlow 在同一个 Python 内核中训练多个模型时，可能无法正确释放 GPU 内存。为了有效管理 GPU 内存使用量，可以将 TensorFlow 配置为仅在需要时分配 GPU 内存。
* <strong>添加代码</strong>: 若要设置 TensorFlow 仅在需要时增加 GPU 内存分配，请在 notebooks 中加入以下代码：

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

如果你想从经典机器学习的角度学习 NLP，请访问 [这套课程](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## 本节内容
本节将介绍：

* [将文本表示为张量](13-TextRep/README.md)
* [词嵌入](14-Embeddings/README.md)
* [语言建模](15-LanguageModeling/README.md)
* [循环神经网络](16-RNN/README.md)
* [生成网络](17-GenerativeNetworks/README.md)
* [Transformer](18-Transformers/README.md)
* [命名实体识别](19-NER/README.md)
* [预训练大型语言模型](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->