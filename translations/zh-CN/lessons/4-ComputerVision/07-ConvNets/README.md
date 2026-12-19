# 卷积神经网络

我们之前已经看到，神经网络非常擅长处理图像，甚至单层感知机也能够以较高的准确率识别 MNIST 数据集中的手写数字。不过，MNIST 数据集非常特殊，所有数字都位于图像中央，这使任务变得更简单。

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/13)

在现实生活中，我们希望无论物体在图像中的具体位置如何，都能识别出图像中的物体。计算机视觉不同于通用分类，因为当我们试图在图像中寻找某个特定物体时，我们会扫描图像，寻找一些特定的 <strong>模式</strong> 及其组合。例如，要寻找一只猫，我们可能会先寻找水平线条，它们可以构成猫的胡须；接着，胡须的某种组合会告诉我们，这实际上是一张猫的图片。模式的相对位置和是否存在很重要，而它们在图像中的确切位置并不重要。

为了提取模式，我们将使用 <strong>卷积滤波器</strong>. 你知道，图像可以表示为一个二维矩阵，或者一个带有颜色深度的三维张量。应用滤波器意味着我们取一个相对较小的 <strong>滤波器核</strong> 矩阵，然后针对原始图像中的每个像素，计算它与邻近点的加权平均值。我们可以将其看作一个小窗口在整幅图像上滑动，并根据滤波器核矩阵中的权重对所有像素求平均。

![垂直边缘滤波器](../../../../../translated_images/zh-CN/filter-vert.b7148390ca0bc356.webp) | ![水平边缘滤波器](../../../../../translated_images/zh-CN/filter-horiz.59b80ed4feb946ef.webp)
----|----

> 图片由 Dmitry Soshnikov 提供

例如，如果对 MNIST 数字应用 3x3 垂直边缘滤波器和水平边缘滤波器，我们就能得到突出显示的区域 (例如，高值区域) 这些区域对应于原始图像中的垂直边缘和水平边缘。因此，这两个滤波器可用于“寻找”边缘。同样，我们可以设计不同的滤波器来寻找其他低级模式：

<img src="../../../../../translated_images/zh-CN/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> 图片来源： [Leung-Malik 滤波器组](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

不过，虽然我们可以手动设计滤波器来提取某些模式，但也可以通过设计网络，让它自动学习这些模式。这是 CNN 背后的主要思想之一。

## CNN 背后的主要思想

CNN 的工作方式基于以下重要思想：

* 卷积滤波器可以提取模式
* 我们可以设计网络，让滤波器通过训练自动学习
* 我们可以用相同的方法在高级特征中寻找模式，而不仅仅是在原始图像中。因此，CNN 的特征提取基于特征层次结构，从低级的像素组合逐步发展到更高级的图像部分组合。

![分层特征提取](../../../../../translated_images/zh-CN/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> 图片来源： [Hislop-Lynch 的一篇论文](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d)，基于 [他们的研究](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ 练习：卷积神经网络

让我们继续探索卷积神经网络的工作原理，以及如何实现可训练的滤波器。请完成相应的笔记本：

* [卷积神经网络 - PyTorch](ConvNetsPyTorch.ipynb)
* [卷积神经网络 - TensorFlow](ConvNetsTF.ipynb)

## 金字塔架构

大多数用于图像处理的 CNN 都采用所谓的金字塔架构。应用于原始图像的第一个卷积层通常包含数量相对较少的滤波器 (8-16)，这些滤波器对应不同的像素组合，例如水平/和垂直笔画线条。在下一个层级，我们会降低网络的空间维度，并增加滤波器的数量，从而对应简单特征的更多可能组合。随着层数增加、逐步接近最终分类器，图像的空间维度会减小，而滤波器的数量会增加。

例如，让我们看看 VGG-16 的架构。该网络在 2014 年 ImageNet 的 top-5 分类中达到了 92.7% 的准确率：

![ImageNet 层](../../../../../translated_images/zh-CN/vgg-16-arch1.d901a5583b3a51ba.webp)

![ImageNet 金字塔](../../../../../translated_images/zh-CN/vgg-16-arch.64ff2137f50dd49f.webp)

> 图片来源： [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## 最著名的 CNN 架构

[继续学习最著名的 CNN 架构](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->