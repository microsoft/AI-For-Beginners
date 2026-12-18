# 语言建模

语义嵌入（例如 Word2Vec 和 GloVe）实际上是迈向 <strong>语言建模</strong> ——创建能够以某种方式 <em>理解</em> (或 <em>表征</em>) 语言本质的模型。

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/29)

语言建模背后的主要思想，是以无监督的方式在无标签数据集上训练模型。这一点很重要，因为我们有大量可用的无标签文本，而有标签文本的数量始终会受到我们能够投入标注工作的限制。通常，我们可以构建能够 <strong>预测缺失词语</strong> 的语言模型，因为只需在文本中随机遮蔽一个词语，并将其用作训练样本即可。

## 训练嵌入

在之前的示例中，我们使用了预训练的语义嵌入，不过了解这些嵌入如何训练也很有意思。可以采用几种不同的方法：

* **N 元语法** 语言建模：查看前 N 个 token 来预测一个 token (N 元语法)
* <strong>连续词袋</strong> (CBoW)，即预测中间的 token $W_0$ 在一个 token 序列中 $W_{-N}$, ..., $W_N$.
* **Skip-gram**, 即预测一组相邻的 token {$W_{-N},\省略号，W_{-1}, W_1,\省略号， W_N$} 以中间的 token $W_0$.

![将词语转换为向量的论文中的图片](../../../../../translated_images/zh-CN/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> 图片来自 [这篇论文](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ 示例笔记本：训练 CBoW 模型

通过以下笔记本继续学习：

* [使用 TensorFlow 训练 CBoW Word2Vec](CBoW-TF.ipynb)
* [使用 PyTorch 训练 CBoW Word2Vec](CBoW-PyTorch.ipynb)

## 使用 Gensim 训练 Word2Vec 和 FastText

在自己编写训练循环后，试试能够替你处理训练循环的库。 [使用 Gensim 训练 Word2Vec 和 FastText](Embeddings-Gensim.ipynb)，最初由 @pravin-python 贡献，在 AG News 上训练 CBoW、skip-gram 和 FastText 嵌入。它会探索相似词、可视化向量、保存并重新加载向量，还会在新闻分类器中比较冻结嵌入和微调后的嵌入。

使用 Python 3.11 或 3.12 与 Gensim 4.4.0。请在单独的环境中安装此笔记本的 [requirements](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) ；该文件将 NumPy 1.26.4 和 SciPy 1.17.1 固定在一起。在 Linux Docker 中使用 Python 3.11.18 完整运行 CPU 任务耗时 143 秒，使用 Python 3.12.16 则耗时 151 秒；两次运行都限制为四个 CPU，并使用默认的数据和训练设置。这些是实测时间，并非时限；在其他机器上可能耗时更久。笔记本还会说明如何处理不含任何已知词语的文章。

## 总结

在上一课中，我们看到词嵌入简直像魔法一样! 现在我们知道，训练词嵌入并非十分复杂；如有需要，我们应该能够针对特定领域的文本训练自己的词嵌入。 

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## 复习与自学

* [PyTorch 官方语言建模教程](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [TensorFlow 官方 Word2Vec 模型训练教程](https://www.TensorFlow.org/tutorials/text/word2vec).
* 请参阅 [Gensim Word2Vec 文档](https://radimrehurek.com/gensim/models/word2vec.html) 以了解该库的训练参数。

## 🚀 [作业：训练 Skip-Gram 模型](lab/README.md)

在实验中，我们将挑战你修改本课中的代码，用 skip-gram 模型代替 CBoW 进行训练。 [阅读详情](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->