# 深度学习训练技巧

随着神经网络变得越来越深，训练过程也变得越来越有挑战性。一个主要问题就是所谓的 [梯度消失](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) 或 [梯度爆炸](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [这篇文章](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) 很好地介绍了这些问题。

为了更高效地训练深度网络，可以采用一些技巧。

## 将数值保持在合理范围内

为了使数值计算更加稳定，我们希望确保神经网络中的所有数值都处于合理的范围内，通常为 [-1..1] 或 [0..1]。这并不是一个非常严格的要求，但浮点运算的特性决定了，不同数量级的数值无法被准确地一起运算。例如，如果我们将 10<sup>-10</sup> 和 10<sup>10</sup>相加，很可能得到 10<sup>10</sup>，因为较小的数值会被“转换”为与较大数值相同的数量级，从而导致尾数丢失。

大多数激活函数在 [-1..1]附近具有非线性，因此将所有输入数据缩放到 [-1..1] 或 [0..1] 范围内是有意义的。

## 初始权重初始化

理想情况下，数据经过网络各层后仍应处于相同的范围内。因此，重要的是以能保持数值分布的方式初始化权重。

正态分布 **N(0,1)** 并不是个好主意，因为如果我们有 *n* 个输入，输出的标准差将为 *&radic;n*, ，数值很可能会超出 [0..1] 范围。

以下初始化方法常常会用到：

 * 均匀分布 -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** 可确保对于均值为 0、标准差为 1 的输入，均值保持不变，/标准差也会保持不变
 * **N(0,&radic;2/(n_in+n_out))** -- 即所谓的 **Xavier 初始化** (`glorot`)，它有助于在前向和反向传播过程中将信号保持在合理范围内

## 批归一化

即使正确初始化了权重，它们在训练过程中也可能变得任意大或小，从而使信号超出合理范围。我们可以通过使用一种 <strong>归一化</strong> 技术将信号恢复到合理范围。虽然这类技术有好几种 (权重归一化、层归一化)，但最常用的是批归一化。

批归一化的 <strong>思路</strong> 是考虑小批量中的所有数值，并进行归一化 (也就是减去均值并除以标准差) 这些数值基于上述数据计算。它作为一个网络层实现，会在应用权重之后、激活函数之前进行归一化。因此，我们通常能获得更高的最终准确率和更快的训练速度。

这里有 [原始论文](https://arxiv.org/pdf/1502.03167.pdf) 介绍批归一化， [维基百科上的解释](https://en.wikipedia.org/wiki/Batch_normalization)以及 [一篇很好的入门博客文章](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (，还有 [俄语版](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** 是一种有趣的技术，它会在训练过程中随机移除一定比例的神经元。它也以网络层的形式实现，并包含一个参数： (要移除的神经元比例，通常为 10%–50%)；训练过程中，它会将输入向量中的随机元素置零，然后再将其传递到下一层。

这听起来或许有些奇怪，但你可以在这个 notebook 中看到 dropout 对 MNIST 数字分类器训练的影响： [`Dropout.ipynb`](Dropout.ipynb) 它能加快训练速度，并让我们用更少的训练轮次达到更高的准确率。

这种效果可以从几个角度来解释：

 * 它可以被视为对模型的一种随机扰动，能让优化过程摆脱局部极小值
 <em> 它也可以被视为 </em>隐式模型集成*, 因为可以说，使用 dropout 时，我们训练的是略有不同的模型

> *有人说，醉酒的人尝试学习某些东西后，第二天早上会比清醒的人记得更牢，因为有些神经元功能失常的大脑会更努力地适应，以领会其中的含义。我们从未亲自验证过这是否属实*

## 防止过拟合

深度学习的一个非常重要的方面是能够防止 [过拟合](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)。虽然使用功能强大的神经网络模型可能很诱人，但我们始终应该让模型参数的数量与训练样本数量相匹配。

> 请确保你理解我们之前介绍过的 [过拟合](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) 这一概念!

防止过拟合有几种方法：

 * 提前停止 -- 持续监控验证集上的误差，并在验证误差开始上升时停止训练。
 * 显式权重衰减 / 正则化 -- 为权重绝对值较大的情况在损失函数中添加额外惩罚，从而防止模型产生非常不稳定的结果
 * 模型平均 -- 训练多个模型，然后对结果取平均。这有助于尽量减小方差。
 * Dropout (隐式模型集成)

## 优化器 / 训练算法

训练的另一个重要方面是选择合适的训练算法。虽然经典的 <strong>梯度下降</strong> 是一个合理的选择，但有时速度可能太慢，或者会导致其他问题。

在深度学习中，我们使用 <strong>随机梯度下降</strong> (SGD)，即对从训练集中随机选取的小批量数据进行梯度下降。权重按以下公式调整：

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### 动量

在 **动量 SGD**, 中，我们会保留前几步梯度的一部分。这类似于我们带着惯性向某处移动时，受到来自另一个方向的冲击，运动轨迹不会立即改变，而会保留一部分原有运动。在这里，我们引入另一个向量 v 来表示 <em>速度</em>:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

这里的参数 &gamma; 表示考虑惯性的程度： &gamma;=0 对应经典 SGD； &gamma;=1 则是纯粹的运动方程。

### Adam、Adagrad 等

由于每一层都会用某个矩阵 W 乘以信号<sub>i</sub>，根据 ||W<sub>i</sub>||的不同，梯度可能会逐渐减小并接近 0，也可能不断增大。这正是梯度爆炸与/梯度消失问题的本质。

解决这个问题的一种方法是在方程中只使用梯度的方向，而忽略其绝对值，即

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||)，其中 ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

这个算法称为 **Adagrad**. 采用相同思路的其他算法还有： **RMSProp**, **Adam**

> **Adam** 被认为是许多应用中效率很高的算法，因此如果你不确定该用哪种算法，就用 Adam。

### 梯度裁剪

梯度裁剪是对上述思路的扩展。当 ||&nabla;&lagran;|| &le; &theta;时，我们在权重优化中使用原始梯度；当 ||&nabla;&lagran;|| > &theta; 时，则将梯度除以它的范数。这里 &theta; 是一个参数，在大多数情况下可以取 &theta;=1 或 &theta;=10.

### 学习率衰减

训练的成功往往取决于学习率参数 &eta;。可以合理地认为，较大的 &eta; 会带来更快的训练速度，而这通常是训练初期所希望的；之后，较小的 &eta; 则有助于微调网络。因此，在大多数情况下，我们希望在训练过程中降低 &eta; 。

可以通过将 &eta; 乘以某个数值 (例如 0.98) ，在每轮训练结束后进行调整；也可以使用更复杂的 <strong>学习率调度策略</strong>.

## 不同的网络架构

为问题选择合适的网络架构可能颇具挑战。通常，我们会选择一种已被证明适用于特定任务 (或类似任务的架构)。这里有一份关于计算机视觉网络架构的 [优秀综述](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) 。

> 选择的架构必须足够强大，能够适应我们拥有的训练样本数量。选择过于强大的模型可能导致 [过拟合](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

另一个好办法是采用能够根据所需复杂度自动调整的架构。在一定程度上， **ResNet** 架构和 **Inception** 都能自动调整。 [更多关于计算机视觉架构的内容](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->