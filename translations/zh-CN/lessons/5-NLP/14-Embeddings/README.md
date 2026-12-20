# 嵌入

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/27)

训练基于 BoW 或 TF/IDF 的分类器时，我们处理的是高维词袋向量，其长度为 `vocab_size`，并且我们明确地将低维位置表示向量转换为稀疏的独热表示。然而，这种独热表示并不节省内存。此外，每个词都被视为彼此独立，也就是说，独热编码向量无法表达词语之间的语义相似性。

嵌入的 <strong>嵌入</strong> 思想是用低维稠密向量表示词语，这些向量在某种程度上反映词语的语义。我们稍后会讨论如何构建有意义的词嵌入；现在只需将嵌入理解为一种降低词向量维度的方法。

因此，嵌入层会将一个词作为输入，并生成一个指定 `embedding_size`维度的输出向量。从某种意义上说，它与 `Linear` 层非常相似，但它接收的不是独热编码向量，而是可以将词编号作为输入，从而避免创建大型独热编码向量。

在分类网络中将嵌入层用作第一层，我们就可以从词袋模型切换到 <strong>嵌入袋</strong> 模型：先将文本中的每个词转换为对应的嵌入，然后对所有这些嵌入计算某种聚合函数，例如 `sum`, `average` 或 `max`.  

![展示将五个序列词输入嵌入分类器的图像。](../../../../../translated_images/zh-CN/embedding-classifier-example.b77f021a7ee67eee.webp)

> 图片由作者提供

## ✍️ 练习：嵌入

通过以下笔记本继续学习：
* [使用 PyTorch 的嵌入](EmbeddingsPyTorch.ipynb)
* [TensorFlow 嵌入](EmbeddingsTF.ipynb)

## 语义嵌入：Word2Vec

虽然嵌入层学会了将词映射为向量表示，但这种表示不一定具有丰富的语义含义。我们希望学到这样一种向量表示：相似词或同义词对应的向量在某种向量距离上彼此接近 (例如，欧几里得距离).

为此，我们需要以特定方式在大量文本上预训练嵌入模型。训练语义嵌入的一种方法称为 [Word2Vec](https://en.wikipedia.org/wiki/Word2vec)。它基于两种用于生成词语分布式表示的主要架构：

 - <strong>连续词袋</strong> (CBoW) ——在这种架构中，我们训练模型根据周围上下文预测一个词。给定 n 元语法 $(W_{-2},W_{-1},W_0,W_1,W_2)$，模型的目标是预测 $W_0$ 由 $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** 则将 CBoW 任务反过来：它使用当前词来预测其周围上下文中的词。

CBoW 速度更快，而 Skip-gram 速度较慢，但表示低频词的效果更好。

![展示 CBoW 和 Skip-Gram 算法如何将词语转换为向量的图像。](../../../../../translated_images/zh-CN/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> 图片来自 [这篇论文](https://arxiv.org/pdf/1301.3781.pdf)

Word2Vec 预训练嵌入 (以及其他类似模型，例如 GloVe) 也可以替代神经网络中的嵌入层。不过，我们需要处理词汇表，因为用于预训练 Word2Vec/GloVe 的词汇表可能与文本语料库中的词汇表不同。请查看上面的笔记本，了解如何解决这个问题。

## 上下文嵌入

Word2Vec 等传统预训练嵌入表示的一个主要局限，是无法消除词义歧义。虽然预训练嵌入可以捕捉词语在上下文中的部分含义，但一个词可能具有的所有含义都会编码在同一个嵌入中。这可能会给下游模型带来问题，因为许多词语（例如“play”）会根据使用语境而有不同的含义。

例如，下面两个不同句子中的“play”含义就大不相同：

- 我去看了一场 <strong>戏</strong> ，在剧院里演出。
- John 想要 <strong>玩</strong> ，和他的朋友们一起。

上面的预训练嵌入会将“play”一词的这两种含义都表示在同一个嵌入中。要克服这一局限，我们需要基于 <strong>语言模型</strong>, 构建嵌入。这种模型是在大型文本语料库上训练的，并且 <em>能够了解</em> 词语如何在不同语境中组合。本教程不涉及上下文嵌入，但在本课程后面讲解语言模型时，我们会再次讨论它们。

## 总结

本课中，你了解了如何在 TensorFlow 和 Pytorch 中构建和使用嵌入层，以更好地体现词语的语义含义。

## 🚀 挑战

Word2Vec 已用于一些有趣的应用，包括生成歌词和诗歌。请阅读 [这篇文章](https://www.politetype.com/blog/word2vec-color-poems) ，了解作者如何使用 Word2Vec 生成诗歌。还可以观看 [Dan Shiffmann 的这段视频](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) ，了解对这项技术的另一种讲解。然后尝试将这些技术应用到你自己的文本语料库中，例如从 Kaggle 获取的语料库。

## 可选拓展：在自己的电脑上比较嵌入

如果你想将现代嵌入模型与普通词袋模型进行比较，可以尝试这个可选的 [使用本地模型比较嵌入](../../X-Extras/X4-Embeddings/README.md) 实验。它会在你的电脑上通过 Foundry Local 运行一个小型模型，无需账户或密钥，并且只有在你同意后才会下载约 495 MB 的数据。本课程的其他内容均不依赖它。

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## 复习与自主学习

阅读这篇关于 Word2Vec 的论文： [向量空间中词语表示的高效估计](https://arxiv.org/pdf/1301.3781.pdf)

## [作业：笔记本](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->