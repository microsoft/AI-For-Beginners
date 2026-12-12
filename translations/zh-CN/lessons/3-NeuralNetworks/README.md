# 神经网络简介

![神经网络简介内容摘要涂鸦图](../../../../translated_images/zh-CN/ai-neuralnetworks.1c687ae40bc86e83.webp)

正如我们在引言中所讨论的，实现智能的一种方式是训练一个 <strong>计算机模型</strong> 或一个 <strong>人工大脑</strong>. 自20世纪中叶以来，研究人员尝试了不同的数学模型，直到近些年，这一方向才被证明取得了巨大成功。这些大脑的数学模型被称为 <strong>神经网络</strong>.

> 有时，神经网络也称为 <em>人工神经网络</em>, 即 ANN，以表明我们讨论的是模型，而不是真实的神经元网络。

## 机器学习

神经网络是一个更大领域的一部分，该领域称为 <strong>机器学习</strong>, 其目标是利用数据训练能够解决问题的计算机模型。机器学习是人工智能的重要组成部分，不过，本课程不涉及传统机器学习。

> 请访问我们的独立课程 **[面向初学者的机器学习](http://github.com/microsoft/ml-for-beginners)** 进一步了解经典机器学习。

在机器学习中，我们假设有一个由示例组成的数据集 **X**, 以及相应的输出值 **Y**. 示例通常是由以下内容构成的 N 维向量： <strong>特征</strong>, 而输出称为 <strong>标签</strong>.

我们将讨论两种最常见的机器学习问题：

* <strong>分类</strong>, 我们需要将输入对象划分到两个或更多类别中。
* <strong>回归</strong>, 我们需要为每个输入样本预测一个数值。

> 当我们将输入和输出表示为张量时，输入数据集是一个大小为 M&times;×N 的矩阵，其中 M 是样本数，N 是特征数。输出标签 Y 是大小为 M 的向量。

在本课程中，我们只关注神经网络模型。

## 神经元模型

根据生物学知识，我们知道大脑由神经细胞组成，这些细胞称为 (神经元)，每个神经元都有多个“输入” (树突) 和一个“输出” (轴突)。树突和轴突都能传导电信号，它们之间的连接——称为突触——具有不同程度的导电性，而导电性由神经递质调节。

![神经元模型](../../../../translated_images/zh-CN/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![神经元模型](../../../../translated_images/zh-CN/artneuron.1a5daa88d20ebe6f.webp)
----|----
真实神经元 *([图片](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) 来自维基百科)* | 人工神经元 *(图片由作者提供)*

因此，神经元最简单的数学模型包含若干输入 X<sub>1</sub>, ..., X<sub>N</sub> 以及一个输出 Y，还有一系列权重 W<sub>1</sub>, ..., W<sub>N</sub>。输出的计算方式如下：

<img src="../../../../translated_images/zh-CN/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

其中 f 是某种非线性 <strong>激活函数</strong>.

> 早期的神经元模型见于经典论文 [神经活动中内在观念的逻辑演算](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) 该论文由 Warren McCullock 和 Walter Pitts 于 1943 年发表。Donald Hebb 在其著作《[行为的组织：一种神经心理学理论](https://books.google.com/books?id=VNetYrB8EBoC)》中提出了训练这些网络的方法。

## 本节内容

本节将介绍：
* [感知机](03-Perceptron/README.md)最早用于二分类的神经网络模型之一
* [多层网络](04-OwnFramework/README.md) 及其配套笔记本 [如何构建我们自己的框架](04-OwnFramework/OwnFramework.ipynb)
* [神经网络框架](05-Frameworks/README.md)及以下笔记本： [PyTorch](05-Frameworks/IntroPyTorch.ipynb) 和 [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [过拟合](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->