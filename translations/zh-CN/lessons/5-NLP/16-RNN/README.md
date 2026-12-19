# 循环神经网络

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/31)

在前面的章节中，我们一直在使用文本的丰富语义表示，并在嵌入之上使用简单的线性分类器。这种架构能够捕捉句子中词语的整体含义，但没有考虑到 <strong>顺序</strong> 词语的顺序，因为嵌入之上的聚合操作删除了原始文本中的这类信息。由于这些模型无法建模词序，因此无法解决文本生成或问答等更复杂或有歧义的任务。

为了捕捉文本序列的含义，我们需要使用另一种神经网络架构，称为 <strong>循环神经网络</strong>, 或 RNN。在 RNN 中，我们一次将句子中的一个符号传入网络，网络会生成某种 <strong>状态</strong>, 然后我们将该状态与下一个符号一起再次传入网络。

![RNN](../../../../../translated_images/zh-CN/rnn.27f5c29c53d727b5.webp)

> 图片由作者提供

给定输入词元序列 X<sub>0</sub>,...,X<sub>n</sub>，RNN 会创建一系列神经网络模块，并使用反向传播对整个序列进行端到端训练。每个网络模块接收一对 (X<sub>i</sub>,S<sub>i</sub>) 作为输入，并生成 S<sub>i+1</sub> 作为结果。最终状态 S<sub>n</sub> 或 (输出 Y<sub>n</sub>) 会输入线性分类器以生成结果。所有网络模块共享相同的权重，并通过一次反向传播进行端到端训练。

由于状态向量 S<sub>0</sub>,...,S<sub>n</sub> 会在网络中传递，因此网络能够学习词语之间的序列依赖关系。例如，当词语 <em>不</em> 出现在序列中的某处时，网络可以学会对状态向量中的某些元素取反，从而实现否定。

> ✅ 由于上图中所有 RNN 模块共享权重，同一结构也可以表示为一个模块 (如右图所示) 并带有一个循环反馈环路，将网络的输出状态传回输入端。

## RNN 单元的结构

我们来看看一个简单的 RNN 单元是如何组织的。它接收前一状态 S<sub>i-1</sub> 和当前符号 X<sub>i</sub> 作为输入，并需要生成输出状态 S<sub>i</sub> (有时，我们还会关注另一个输出 Y<sub>i</sub>，例如生成式网络的情况).

一个简单的 RNN 单元内部有两个权重矩阵：一个用于变换输入符号 (我们称它为 W)，另一个用于变换输入状态 (H)。在这种情况下，网络的输出计算如下 &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b)，其中 &sigma; 是激活函数，b 是额外的偏置项。

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/zh-CN/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> 图片由作者提供

在许多情况下，输入词元会先经过嵌入层，再进入 RNN，以降低维度。在这种情况下，如果输入向量的维度是 *emb_size*, ，状态向量的维度是 *hid_size* ，则 W 的大小为 *emb_size*&times;*hid_size*, ，H 的大小为 *hid_size*&times;*hid_size*.

## 长短期记忆网络 (LSTM)

经典 RNN 的主要问题之一是所谓的 <strong>梯度消失</strong> 问题。由于 RNN 通过一次反向传播进行端到端训练，因此很难将误差传播到网络的前几层，导致网络无法学习相距较远的词元之间的关系。避免这一问题的一种方法是引入 <strong>显式状态管理</strong> ，使用所谓的 <strong>门</strong>. 这种类型有两种广为人知的架构： <strong>长短期记忆网络</strong> (LSTM) 和 <strong>门控循环单元</strong> (GRU).

![展示长短期记忆单元示例的图片](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> 图片来源待定

LSTM 网络的组织方式与 RNN 类似，但它会在层与层之间传递两种状态：实际状态 C 和隐藏向量 H。在每个单元中，隐藏向量 H<sub>i</sub> 会与输入 X<sub>i</sub>拼接在一起，并通过 <strong>门</strong>. 控制状态 C 的变化。每个门都是一个使用 sigmoid 激活函数的神经网络 (其输出范围为 [0,1])，与状态向量相乘时可以将其看作按位掩码。上图从左到右依次显示以下门 (：):

* 遗忘门 <strong>遗忘门</strong> 接收一个隐藏向量，并确定向量 C 中哪些分量需要遗忘，哪些需要保留。
* 输入门 <strong>输入门</strong> 从输入向量和隐藏向量中提取一些信息，并将其写入状态。
* 输出门 <strong>输出门</strong> 通过一个线性层变换状态，并使用 *tanh* 激活函数，然后利用隐藏向量 H 选择其中的一些分量<sub>i</sub> 以生成新的状态 C<sub>i+1</sub>.

状态 C 的分量可以看作一些能够开启或关闭的标记。例如，当序列中出现人名 *Alice* 时，我们可能会假设这个名字指的是一位女性角色，并在状态中设置标记，表示句子中有一个阴性名词。当接下来遇到短语 *和 Tom*, 时，我们会设置一个标记，表示存在复数名词。因此，通过操控状态，我们理论上可以追踪句子各部分的语法属性。

> ✅ 要了解 LSTM 的内部机制，这篇精彩文章是极好的资源： [理解 LSTM 网络](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) 作者是 Christopher Olah。

## 双向和多层 RNN

我们已经讨论了从序列开头到结尾、沿单一方向运行的循环网络。这很自然，因为它类似于我们阅读和听语音的方式。然而，由于许多实际情况下我们可以随机访问输入序列，因此双向运行循环计算可能更合理。这类网络称为 <strong>双向</strong> RNN。使用双向网络时，我们需要两个隐藏状态向量，分别对应两个方向。

无论是单向还是双向，循环网络都能捕捉序列中的某些模式，并将其存储在状态向量中或传递到输出中。与卷积网络类似，我们可以在第一个循环层之上再叠加一个循环层，以捕捉更高层次的模式，并基于第一层提取的低层次模式继续构建。这就引出了 **多层 RNN** 的概念，它由两个或更多循环网络组成，前一层的输出会作为输入传递到下一层。

![展示多层长短期记忆 RNN 的图片](../../../../../translated_images/zh-CN/multi-layer-lstm.dd975e29bb2a59fe.webp)

*图片来自 [这篇精彩的文章](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) 作者是 Fernando López*

## ✍️ 练习：嵌入

请继续学习以下笔记本：

* [使用 PyTorch 的 RNN](RNNPyTorch.ipynb)
* [使用 TensorFlow 的 RNN](RNNTF.ipynb)

## 总结

在本单元中，我们了解到 RNN 可用于序列分类，但实际上它还能处理更多任务，例如文本生成、机器翻译等。我们将在下一单元中探讨这些任务。

## 🚀 挑战

阅读一些关于 LSTM 的资料，并思考它们的应用：

- [网格长短期记忆网络](https://arxiv.org/pdf/1507.01526v1.pdf)
- [展示、关注与讲述：神经图像描述
结合视觉注意力的生成](https://arxiv.org/pdf/1502.03044v2.pdf)

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## 复习与自主学习

- [理解 LSTM 网络](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) 作者是 Christopher Olah。

## [作业：笔记本](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->