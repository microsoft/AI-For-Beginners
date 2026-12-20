# 将文本表示为张量

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## 文本分类

在本节的第一部分中，我们将重点关注 <strong>文本分类</strong> 任务。我们将使用 [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) 数据集，其中包含如下新闻文章：

* 类别：科学/技术
* 标题：肯塔基州公司赢得肽类研究资助 (美联社)
* 正文：美联社——一家由路易斯维尔大学化学研究人员创办的公司赢得了一笔资助，用于开发……

我们的目标是根据文本将这条新闻归类到某个类别中。

## 文本表示

如果我们想用神经网络解决自然语言处理 (NLP) 任务，就需要找到将文本表示为张量的方法。计算机已经能够使用 ASCII 或 UTF-8 等编码，将文本字符表示为映射到屏幕字体的数字。

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/zh-CN/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [图片来源](https://www.seobility.net/en/wiki/ASCII)

作为人类，我们理解每个字母 <strong>代表什么</strong>, 以及所有字符如何组合成句子中的单词。然而，计算机本身并不具备这种理解能力，神经网络必须在训练过程中学习其含义。

因此，在表示文本时，我们可以采用不同的方法：

* <strong>字符级表示</strong>, 即将每个字符视为一个数字来表示文本。假设文本语料中有 *C* 种不同的字符，那么单词 *Hello* 将表示为一个 5×*C* 的张量。每个字母对应独热编码中的一列。
* <strong>词级表示</strong>, 在这种表示中，我们会创建一个包含文本中所有单词的 <strong>词汇表</strong> 然后使用独热编码表示单词。这种方法在某种程度上更好，因为每个字母本身的含义并不大，因此使用更高层次的语义概念——单词——可以简化神经网络的任务。不过，由于词典规模很大，我们需要处理高维稀疏张量。

无论采用哪种表示方式，我们首先都需要将文本转换为一系列 <strong>词元</strong>, 每个词元可以是一个字符、一个单词，有时也可以是单词的一部分。然后，我们将词元转换为数字，通常使用 <strong>词汇表</strong>, 再通过独热编码将这个数字输入神经网络。

## N 元语法

在自然语言中，只有结合上下文才能确定词语的确切含义。例如， <em>神经网络</em> 和 <em>捕鱼网</em> 的含义完全不同。考虑到这一点的一种方法是基于词语对构建模型，并将词对视为单独的词汇表词元。这样，句子 <em>我喜欢去钓鱼</em> 将表示为以下词元序列： <em>我喜欢</em>, <em>喜欢去</em>, <em>去钓</em>, <em>钓鱼</em>. 这种方法的问题在于词典规模会显著增大，而且像 <em>去钓鱼</em> 和 <em>去购物</em> 这样的组合会被表示为不同的词元；尽管动词相同，它们却没有任何语义相似性。  

在某些情况下，我们也可以考虑使用三元组——由三个单词组成的组合。因此，这种方法通常称为 **N 元语法**. 此外，将 N 元语法用于字符级表示也很有意义；在这种情况下，N 元语法大致对应不同的音节。

## 词袋模型和 TF/IDF

在解决文本分类等任务时，我们需要能够用一个固定大小的向量来表示文本，并将其用作最终稠密分类器的输入。最简单的方法之一是合并所有单词的独立表示，例如将它们相加。如果将每个单词的独热编码相加，最终会得到一个频率向量，显示每个单词在文本中出现的次数。这种文本表示称为 <strong>词袋</strong> (BoW).

<img src="../../../../../translated_images/zh-CN/bow.3811869cff59368d.webp" width="90%"/>

> 图片由作者提供

BoW 本质上表示文本中出现了哪些单词以及它们出现的次数，这确实可以很好地反映文本的主题。例如，政治新闻文章可能包含 <em>总统</em> 和 <em>国家</em>, 而科学出版物则可能包含 <em>对撞机</em>, <em>发现</em>, 等词语。因此，词频在很多情况下都能很好地反映文本内容。

BoW 的问题在于，某些常见词，例如 <em>和</em>, <em>是</em>, 等等，几乎出现在所有文本中，而且它们的频率最高，从而掩盖了真正重要的词语。我们可以考虑这些词在整个文档集合中的出现频率，来降低它们的重要性。这就是 TF/IDF 方法的核心思想，本课附带的笔记本中对此有更详细的介绍。

然而，这些方法都无法充分考虑文本的 <strong>语义</strong> 。为此，我们需要更强大的神经网络模型，本节后面将对此进行讨论。

## ✍️ 练习：文本表示

请在以下笔记本中继续学习：

* [使用 PyTorch 进行文本表示](TextRepresentationPyTorch.ipynb)
* [使用 TensorFlow 进行文本表示](TextRepresentationTF.ipynb)

## 总结

到目前为止，我们学习了可以为不同单词添加频率权重的技术。然而，这些技术无法表示含义或顺序。正如著名语言学家 J. R. Firth 在 1935 年所说：“单词的完整含义始终取决于上下文；任何脱离上下文的意义研究都不值得认真对待。”在本课程后续内容中，我们将学习如何通过语言建模从文本中捕捉上下文信息。

## 🚀 挑战

尝试使用词袋和不同的数据模型完成其他练习。你可以从这个 [Kaggle 竞赛](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## 复习与自学

在 [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [作业：笔记本](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->