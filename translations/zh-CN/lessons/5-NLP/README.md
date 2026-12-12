# 自然语言处理

![涂鸦中的 NLP 任务概要](../../../../translated_images/zh-CN/ai-nlp.b22dcb8ca4707cea.webp)

本节将重点介绍如何使用神经网络处理与 **自然语言处理 (NLP)**. 我们希望计算机能够解决许多 NLP 问题：

* <strong>文本分类</strong> 是针对文本序列的典型分类问题。例如，将电子邮件分类为垃圾邮件或非垃圾邮件，或者将文章归类为体育、商业、政治等类别。此外，在开发聊天机器人时，我们通常需要理解用户想表达什么——这种情况下，我们处理的是 <strong>意图分类</strong>. 在意图分类中，我们通常需要处理许多类别。
<em> <strong>情感分析</strong> 是一个典型的回归问题，我们需要为某种情感赋予一个数值 (情感) 对应于句子含义的积极程度/或消极程度。情感分析的一种高级形式是 <strong>基于方面的情感分析</strong> (ABSA)，在这种分析中，我们不是为整个句子赋予情感，而是针对句子的不同部分 (方面)，例如： </em>这家餐厅的菜品我很喜欢，但气氛糟透了*.
<em> <strong>命名实体识别</strong> (NER) 指的是从文本中提取特定实体的问题。例如，我们可能需要理解，在短语 </em>我明天要飞往巴黎<em> 中，单词 </em>明天<em> 指的是 DATE，而 </em>巴黎* 指的是 LOCATION。  
* <strong>关键词提取</strong> 与 NER 类似，但我们需要自动提取对句子含义很重要的词语，而无需针对特定实体类型进行预训练。
* <strong>文本聚类</strong> 在我们想要将相似句子归为一组时很有用，例如，将技术支持对话中的相似请求归为一组。
* <strong>问答</strong> 指模型回答特定问题的能力。模型接收一段文本和一个问题作为输入，并需要指出文本中包含答案的位置 (有时也需要生成答案文本).
<em> <strong>文本生成</strong> 是模型生成新文本的能力。它可以被视为一种分类任务，用于预测下一个字母/单词，依据的是某种 </em>文本提示*. GPT-3 等高级文本生成模型能够使用一种称为 [提示编程](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) 或 [提示工程](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* <strong>文本摘要</strong> 是一种让计算机“阅读”长文本并用几句话概括其内容的技术。
* <strong>机器翻译</strong> 可以看作是对一种语言的文本进行理解，并用另一种语言生成文本的结合。

最初，大多数 NLP 任务都是使用语法等传统方法解决的。例如，在机器翻译中，解析器会将原始句子转换为语法树，然后提取更高层次的语义结构来表示句子的含义，最后根据这一含义和目标语言的语法生成译文。如今，许多 NLP 任务使用神经网络能够更有效地解决。

> 许多经典的 NLP 方法都由以下工具实现： [自然语言工具包 (NLTK)](https://www.nltk.org) Python 库。网上有一本很棒的 [NLTK 图书](https://www.nltk.org/book/) 介绍了如何使用 NLTK 解决不同的 NLP 任务。

在本课程中，我们主要关注如何将神经网络用于 NLP，并会在需要时使用 NLTK。

我们已经学习了如何使用神经网络处理表格数据和图像。这些数据类型与文本的主要区别在于，文本是长度可变的序列，而图像的输入大小是预先确定的。卷积网络能够从输入数据中提取模式，但文本中的模式更加复杂。例如，否定词与主题词之间可以任意相隔多个单词 (例如 <em>我不喜欢橙子</em>, 与 *我不喜欢那些大个的、色彩鲜艳的、美味的橙子*)，仍然应该被视为同一种模式。因此，为了处理语言，我们需要引入新的神经网络类型，例如 <em>循环网络</em> 和 *Transformer*.

## 安装库

如果你在本地安装的 Python 环境中运行本课程，可能需要使用以下命令安装 NLP 所需的所有库：

**适用于 PyTorch**
```bash
pip install -r requirements-pytorch.txt
```
**适用于 TensorFlow**
```bash
pip install -r requirements-tf.txt
```

> 你可以在以下平台尝试使用 TensorFlow 进行 NLP： [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## GPU 警告

本节中的一些示例将训练相当大的模型。
* **使用支持 GPU 的计算机**: 建议在支持 GPU 的计算机上运行笔记本，以缩短使用大型模型时的等待时间。
* **GPU 内存限制**: 在 GPU 上运行可能会导致 GPU 内存耗尽，尤其是在训练大型模型时。
* **GPU 内存消耗**: 训练期间消耗的 GPU 内存量取决于多种因素，包括小批量大小。
* <strong>尽量减小小批量大小</strong>: 如果遇到 GPU 内存问题，可以考虑在代码中减小小批量大小，以尝试解决问题。
* **TensorFlow GPU 内存释放**: 较旧版本的 TensorFlow 在同一个 Python 内核中训练多个模型时，可能无法正确释放 GPU 内存。为了有效管理 GPU 内存使用情况，可以将 TensorFlow 配置为仅在需要时分配 GPU 内存。
* <strong>添加代码</strong>: 若要将 TensorFlow 设置为仅在需要时逐步增加 GPU 内存分配，请在笔记本中添加以下代码：

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

如果你想从经典机器学习的角度学习 NLP，请访问 [这套课程](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## 本节内容
本节将学习以下内容：

* [将文本表示为张量](13-TextRep/README.md)
* [词嵌入](14-Embeddings/README.md)
* [语言建模](15-LanguageModeling/README.md)
* [循环神经网络](16-RNN/README.md)
* [生成网络](17-GenerativeNetworks/README.md)
* [Transformer](18-Transformers/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->