# 神经网络框架

正如我们已经了解到的，要高效地训练神经网络，我们需要做好两件事：

* 对张量进行操作，例如相乘、相加，以及计算 sigmoid 或 softmax 等函数
* 计算所有表达式的梯度，以便执行梯度下降优化

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/9)

虽然 `numpy` 库可以完成第一部分，但我们需要某种机制来计算梯度。在 [我们开发的框架](../04-OwnFramework/OwnFramework.ipynb) 在上一节中，我们必须在 `backward` 方法中手动编写所有导数函数，该方法负责执行反向传播。理想情况下，框架应该让我们能够计算 <em>任意表达式</em> 的梯度，只要该表达式是我们可以定义的。

另一件重要的事是能够在 GPU 或其他专用计算单元（例如 [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit)）上执行计算。深度神经网络训练需要 <em>大量</em> 计算，因此能够在 GPU 上并行执行这些计算非常重要。

> ✅ 将计算 <strong>并行化</strong> 是指同时执行彼此独立的部分，例如在 GPU 内的多个处理单元上，或在多个设备之间执行。

两种广泛使用的神经网络框架是 [TensorFlow](https://www.tensorflow.org/) 和 [PyTorch](https://pytorch.org/)。二者都提供张量运算和自动微分功能。 [Keras](https://keras.io/keras_3/) 提供更高级别的模型构建和训练 API；Keras 3 可以使用 TensorFlow、PyTorch 或 JAX 作为后端。 [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) 为 PyTorch 提供更高级别的训练工具。

低级 API | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
高级 API| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 也可以在 PyTorch 或 JAX 上运行，因此此表展示的是通常的搭配方式，而不是唯一的搭配方式。

**这两个框架中的低级 API** 都允许你构建所谓的 <strong>计算图</strong>. 该计算图定义了如何计算输出 (通常是损失函数) 在给定输入参数的情况下进行计算，并且在有 GPU 可用时，可以将计算推送到 GPU 上执行。框架还提供用于对计算图求导并计算梯度的函数，随后可以利用这些梯度优化模型参数。

**高级 API** 让神经网络的构建和训练变得更加容易。简单的模型可以由一系列层组成，而更复杂的模型则可以包含分支或共享层。Keras 提供了一个 `fit` 方法；其他库可能会以不同的方式组织其训练接口。

高级 API 可以让你非常快速地构建常见的神经网络，而无需操心许多细节。同时，低级 API 能让你更好地控制训练过程，因此在研究新型神经网络架构时经常会用到它。

还要注意，两个 API 可以结合使用。例如，你可以使用低级 API 开发自己的网络层架构，然后在通过高级 API 构建和训练的大型网络中使用它。或者，你可以使用高级 API 将网络定义为一系列层，然后使用自己的低级训练循环来执行优化。两个 API 使用相同的基础概念，并且经过设计，可以很好地协同工作。

## 学习

本课程的大部分内容都提供 PyTorch 和 TensorFlow 两种版本。你可以选择自己偏好的框架，只学习相应的笔记本。如果不确定该选择哪个框架，可以阅读网上关于 **PyTorch 与 TensorFlow 对比**. 的讨论。你也可以了解这两个框架，以便更好地理解它们。

在条件允许的情况下，为了简单起见，我们会使用高级 API。不过，我们认为从基础开始理解神经网络的工作原理很重要，因此一开始会使用低级 API 和张量。如果你想快速上手，不想花太多时间学习这些细节，也可以跳过相关内容，直接学习高级 API 笔记本。

## ✍️ 练习：框架

请继续学习以下笔记本：

低级 API | [TensorFlow+Keras 笔记本](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
高级 API| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

掌握这些框架后，我们来回顾一下过拟合的概念。

# 过拟合

过拟合是机器学习中极其重要的一个概念，务必要正确理解!

考虑下面这个问题：对以下图表中 (用 `x` 表示的 5 个点进行近似):

![线性](../../../../../translated_images/zh-CN/overfit1.f24b71c6f652e59e.webp) | ![过拟合](../../../../../translated_images/zh-CN/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**线性模型，2 个参数** | **非线性模型，7 个参数**
训练误差 = 5.3 | 训练误差 = 0
验证误差 = 5.1 | 验证误差 = 20

* 左图中，我们看到一条很好的直线近似。由于参数数量合适，模型正确把握了这些点的分布规律。
* 右图中的模型能力过强。由于我们只有 5 个点，而模型有 7 个参数，它可以调整到穿过所有点，使训练误差为 0。然而，这会妨碍模型理解数据背后的正确模式，因此验证误差非常高。

在模型的复杂程度 (参数数量) 与训练样本数量之间取得适当的平衡非常重要。

## 过拟合为何发生

  * 训练数据不足
  * 模型能力过强
  * 输入数据中的噪声过多

## 如何检测过拟合

从上图可以看出，训练误差很低而验证误差很高时，就可能出现过拟合。通常在训练过程中，训练误差和验证误差都会开始下降；之后，验证误差可能会在某个时刻停止下降并开始上升。这就是过拟合的迹象，也表明我们或许应该在此时停止训练 (或者至少保存模型快照).

![过拟合](../../../../../translated_images/zh-CN/Overfitting.408ad91cd90b4371.webp)

## 如何防止过拟合

如果发现出现了过拟合，可以采取以下措施之一：

 * 增加训练数据量
 * 降低模型的复杂度
 * 使用某种 [正则化技术](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md)，例如 [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout)，我们稍后会介绍它。

## 过拟合与偏差-方差权衡

过拟合实际上是统计学中一个更普遍问题的例子，这个问题称为 [偏差-方差权衡](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff)。如果考虑模型中可能的误差来源，我们可以看到两种误差：

* <strong>偏差误差</strong> 是由算法无法正确捕捉训练数据之间的关系所导致的。这可能是因为模型能力不足 (<strong>欠拟合</strong>).
* <strong>方差误差</strong>, 是由模型拟合输入数据中的噪声，而非有意义的关系所导致的 (<strong>过拟合</strong>).

从偏差-方差的角度看，高方差模型会拟合训练数据中的噪声，因此训练误差可能持续下降，而验证误差却开始上升。 <strong>提前停止</strong> 是指在验证误差不再改善时结束训练。正则化是另一种减少过拟合的方法。这两种方法都不能保证模型具有良好的泛化能力。

## 总结

在本课中，你了解了两个最流行的 AI 框架 TensorFlow 和 PyTorch 的各种 API 之间的区别。此外，你还学习了一个非常重要的主题：过拟合。

## 🚀 挑战

在配套笔记本的底部，你会找到“任务”；请完成笔记本中的任务。

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## 复习与自学

请研究以下主题：

- TensorFlow
- PyTorch
- 过拟合

请思考以下问题：

- TensorFlow 和 PyTorch 有什么区别？
- 过拟合和欠拟合有什么区别？

## [作业](lab/README.md)

在本实验中，你需要使用 PyTorch 或 TensorFlow，通过单层和多层全连接网络解决两个分类问题。

* [说明](lab/README.md)
* [笔记本](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->