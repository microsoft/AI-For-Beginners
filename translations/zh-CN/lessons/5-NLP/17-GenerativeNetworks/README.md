# 生成网络

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/33)

循环神经网络 (RNN) 及其门控单元变体，例如长短期记忆单元 (LSTM) 和门控循环单元 (GRU) 提供了一种语言建模机制，因为它们能够学习词序，并预测序列中的下一个词。这使我们能够将 RNN 用于 <strong>生成任务</strong>, 例如普通文本生成、机器翻译，甚至图像描述。

> ✅ 想想你曾多少次受益于生成任务，例如打字时的文本补全。研究一下你最喜欢的应用，看看它们是否利用了 RNN。

在上一单元讨论的 RNN 架构中，每个 RNN 单元都会生成下一个隐藏状态作为输出。不过，我们也可以为每个循环单元添加另一个输出，从而输出一个 <strong>序列</strong> (其长度与原始序列相同)。此外，我们可以使用在每个步骤都不接收输入的 RNN 单元，只给它们一个初始状态向量，然后生成一系列输出。

这就形成了下图所示的不同神经网络架构：

![展示常见循环神经网络模式的图片。](../../../../../translated_images/zh-CN/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> 图片摘自博客文章 [循环神经网络惊人的效能](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) 作者： [Andrej Karpaty](http://karpathy.github.io/)

* <strong>一对一</strong> 是一种传统神经网络，具有一个输入和一个输出
* <strong>一对多</strong> 是一种生成式架构，接收一个输入值并生成一系列输出值。例如，如果我们想训练一个 <strong>图像描述</strong> 网络来生成图片的文字描述，我们可以将图片作为输入，通过 CNN 传递图片以获得其隐藏状态，然后让循环链逐词生成描述
* <strong>多对一</strong> 对应于我们在上一单元中介绍的 RNN 架构，例如文本分类
* <strong>多对多</strong>, 或 <strong>序列到序列</strong> 对应于诸如 <strong>机器翻译</strong>, 这样的任务：首先由一个 RNN 将输入序列的所有信息收集到隐藏状态中，再由另一个 RNN 链展开此状态，生成输出序列。

在本单元中，我们将重点介绍有助于生成文本的简单生成模型。为简单起见，我们将使用字符级分词。

我们将训练这个 RNN 逐步生成文本。每一步中，我们都会取一个长度为 `nchars`的字符序列，并要求网络为每个输入字符生成下一个输出字符：

![展示 RNN 生成单词“HELLO”示例的图片。](../../../../../translated_images/zh-CN/rnn-generate.56c54afb52f9781d.webp)

生成文本 (推理期间)时，我们会从某个 <strong>提示</strong>, 开始，将其传递给 RNN 单元以生成中间状态，然后从该状态开始生成。我们一次生成一个字符，并将状态和生成的字符传递给另一个 RNN 单元，以生成下一个字符，直到生成足够多的字符。

<img src="../../../../../translated_images/zh-CN/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> 图片由作者提供

## ✍️ 练习：生成网络

在以下笔记本中继续学习：

* [使用 PyTorch 的生成网络](GenerativePyTorch.ipynb)
* [使用 TensorFlow 的生成网络](GenerativeTF.ipynb)

## 软文本生成与温度

每个 RNN 单元的输出都是字符概率分布。如果我们总是选择概率最高的字符作为生成文本中的下一个字符，文本往往会在相同的字符序列之间反复“循环”，如下例所示：

```
today of the second the company and a second the company ...
```

不过，如果我们查看下一个字符的概率分布，就会发现几个最高概率之间的差异可能并不大，例如，一个字符的概率可能是 0.2，另一个是 0.19，等等。例如，在序列中寻找下一个字符时 '*play*', 下一个字符既可以是空格，也可以是 **e** (如单词 *player*).

由此可见，选择概率较高的字符并不总是“合理”的，因为选择概率第二高的字符仍可能产生有意义的文本。因此，更明智的做法是 <strong>对字符进行采样</strong> ，从网络输出给出的概率分布中选取字符。我们还可以使用一个参数 <strong>温度</strong>, 来平缓概率分布（如果我们想增加随机性），或使分布更加陡峭（如果我们想更多地倾向于概率最高的字符）。

在上面链接的笔记本中，了解这种软文本生成的实现方式。

## 结论

虽然文本生成本身可能就很有用，但它的主要优势在于能够使用 RNN，根据某个初始特征向量生成文本。例如，文本生成可用于机器翻译 (序列到序列任务中，此时来自 <em>编码器</em> 的状态向量用于生成或 <em>解码</em> 翻译后的消息)；或者用于生成图像的文字描述 (此时特征向量来自 CNN 提取器).

## 🚀 挑战

在 Microsoft Learn 上学习一些关于此主题的课程

* 使用以下工具进行文本生成： [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## 复习与自学

以下是一些可帮助你拓展知识的文章

* 使用马尔可夫链、LSTM 和 GPT-2 进行文本生成的不同方法： [博客文章](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* 文本生成示例，参见 [Keras 文档](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [作业](lab/README.md)

我们已经了解了如何逐字符生成文本。在实验课中，你将探索词级文本生成。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->