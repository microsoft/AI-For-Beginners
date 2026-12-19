# 注意力机制与 Transformer

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/35)

NLP 领域最重要的问题之一是 <strong>机器翻译</strong>, 这是一项基础任务，Google 翻译等工具都依赖于它。本节将重点介绍机器翻译，或者更广泛地说，介绍任何 <em>序列到序列</em> 任务 (也称为 <strong>句子转换</strong>).

使用 RNN 时，序列到序列任务由两个循环网络实现，其中一个网络，即 <strong>编码器</strong>, 将输入序列压缩为一个隐藏状态，而另一个网络，即 <strong>解码器</strong>, 则将此隐藏状态展开为翻译结果。这种方法存在几个问题：

* 编码器网络的最终状态难以记住句子的开头，因此模型在处理长句子时质量较差
* 序列中的所有词对结果的影响都相同。然而，实际上，输入序列中的某些特定词往往比其他词对序列输出的影响更大。

<strong>注意力机制</strong> 提供了一种方法，可以为每个输入向量对 RNN 每个输出预测的上下文影响赋予不同权重。其实现方式是在输入 RNN 和输出 RNN 的中间状态之间建立捷径。这样，在生成输出符号 y<sub>t</sub>时，我们会考虑所有输入隐藏状态 h<sub>i</sub>，并为其赋予不同的权重系数 &alpha;<sub>t,i</sub>.

![展示编码器/解码器模型及加性注意力层的图片](../../../../../translated_images/zh-CN/encoder-decoder-attention.7a726296894fb567.webp)

> 带有加性注意力机制的编码器-解码器模型，见 [Bahdanau 等人，2015 年](https://arxiv.org/pdf/1409.0473.pdf)，引自 [这篇博客文章](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

注意力矩阵 {&alpha;<sub>i,j</sub>} 表示某些输入词在生成输出序列中某个给定词时所起作用的程度。下面是这样一个矩阵的示例：

![展示 RNNsearch-50 找到的一个对齐示例的图片，取自 Bahdanau - arviz.org](../../../../../translated_images/zh-CN/bahdanau-fig3.09ba2d37f202a6af.webp)

> 图片来自 [Bahdanau 等人，2015 年](https://arxiv.org/pdf/1409.0473.pdf) (图 3)

注意力机制是当前 NLP 最先进技术（或接近最先进水平）的重要基础。然而，加入注意力机制会大幅增加模型参数数量，导致 RNN 面临扩展性问题。扩展 RNN 的一个关键限制在于，模型的循环特性使训练难以进行批处理和并行化。在 RNN 中，序列的每个元素都必须按顺序处理，因此难以轻松实现并行化。

![编码器读取中文字符，解码器则生成英文短语“Knowledge is power”。](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> 图片来自 [Google 博客](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

注意力机制的应用与这一限制共同促成了 Transformer 模型的诞生，也就是我们今天熟知并使用的模型，从 BERT (2018) 到 GPT 系列大型语言模型。

## Transformer 模型

Transformer 背后的主要思想之一是避免 RNN 的序列处理特性，并创建能够在训练期间并行化的模型。这通过实现以下两种思想来达成：

* 位置编码
* 使用自注意力机制而非 RNN 来捕捉模式 (或 CNN) (因此，介绍 Transformer 的论文名为 *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### 位置编码/嵌入

位置编码的思路如下。 
1. 使用 RNN 时，词元的相对位置由步数表示，因此不需要显式表示。 
2. 然而，改用注意力机制后，我们需要知道词元在序列中的相对位置。 
3. 要获得位置编码，我们会在词元序列中加入一个表示词元在序列中位置的序列 (即由 0、1、2……组成的数字序列；下图从 1 开始计数，效果相同).
4. 然后，我们将词元位置与词元嵌入向量结合。要将位置 (整数) 转换为向量，我们可以采用不同的方法：

* 可训练嵌入，与词元嵌入类似。这是我们在此采用的方法。我们对词元及其位置分别应用嵌入层，得到维度相同的嵌入向量，然后将它们相加。
* 固定的位置编码函数，如原论文所提出。

<img src="../../../../../translated_images/zh-CN/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> 图片由作者提供

通过位置嵌入得到的结果同时表示了原始词元及其在序列中的位置。

### 多头自注意力

接下来，我们需要捕捉序列中的一些模式。为此，Transformer 使用 <strong>自注意力</strong> 机制，本质上就是对同一个序列同时应用于输入和输出的注意力机制。应用自注意力可以让我们考虑 <strong>上下文</strong> 并了解句子中哪些词彼此相关。例如，它可以帮助我们判断哪些词通过共指关系相互指代，例如 <em>它</em>, 同时也能考虑上下文：

![在“The animal didn't cross the street because it was too tired”中，“it”的注意力最集中于“animal”。当“tired”变为“wide”时，注意力最集中于“street”。](../../../../../translated_images/zh-CN/CoreferenceResolution.861924d6d384a7d6.webp)

> 图片来自 [Google 博客](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

在 Transformer 中，我们使用 <strong>多头注意力</strong> 来赋予网络捕捉多种不同依赖关系的能力，例如长期与短期词语关系、共指关系与其他关系等。

[TensorFlow Notebook](TransformersTF.ipynb) 中包含有关 Transformer 层实现的更多详细信息。

### 编码器-解码器注意力

在 Transformer 中，注意力机制用于两个位置：

* 使用自注意力捕捉输入文本中的模式
* 执行序列翻译——即编码器与解码器之间的注意力层。

编码器-解码器注意力与本节开头所述的 RNN 注意力机制非常相似。此动画图解说明了编码器-解码器注意力的作用。

![展示 Transformer 模型中如何进行评估的动画 GIF。](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

由于每个输入位置都会独立映射到每个输出位置，因此 Transformer 比 RNN 更容易并行处理，从而支持规模更大、表达能力更强的语言模型。每个注意力头都可以学习不同的词语关系，从而改善下游自然语言处理任务。

## BERT

**BERT** (来自 Transformer 的双向编码器表示) 是一个非常大型的多层 Transformer 网络，其中 *BERT-base*, 有 12 层，而 *BERT-large*. 有 24 层。模型首先在大型文本语料库上进行预训练 (维基百科 + 图书) 采用无监督训练 (预测句子中的掩码词)。在预训练期间，模型会吸收大量语言理解能力，之后可以通过微调将这些能力应用于其他数据集。这个过程称为 <strong>迁移学习</strong>.

![BERT 接收一个包含掩码词的句子，并根据掩码位置的输出预测该词。](../../../../../translated_images/zh-CN/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> 图片 [来源](http://jalammar.github.io/illustrated-bert/)

## ✍️ 练习：Transformer

请通过以下 Notebook 继续学习：

* [PyTorch 中的 Transformer](TransformersPyTorch.ipynb)
* [TensorFlow 中的 Transformer](TransformersTF.ipynb)

## 总结

本课介绍了 Transformer 和注意力机制，它们都是 NLP 工具箱中的重要工具。Transformer 架构有许多变体，包括 BERT、DistilBERT、BigBird、GPT 等，都可以进行微调。 [HuggingFace 软件包](https://github.com/huggingface/) 提供了用于使用 PyTorch 训练许多此类架构的代码库。Transformers v5 不再支持 TensorFlow，因此 [TensorFlow Notebook](TransformersTF.ipynb) 使用 Keras 实现了一个 Transformer 模块，并未使用 Hugging Face 模型。

## 🚀 挑战

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## 复习与自主学习

* [博客文章](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/)，介绍经典的 [Attention is all you need](https://arxiv.org/abs/1706.03762) 这篇关于 Transformer 的论文。
* [一系列博客文章](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) 详细介绍 Transformer 架构。

## [作业](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->