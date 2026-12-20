# 著名的 CNN 架构

### VGG-16

VGG-16 是一个网络，在 2014 年 ImageNet 的 top-5 分类中达到了 92.7% 的准确率。它具有以下层结构：

![ImageNet 层](../../../../../translated_images/zh-CN/vgg-16-arch1.d901a5583b3a51ba.webp)

如你所见，VGG 遵循传统的金字塔架构，由一系列卷积层和池化层组成。

![ImageNet 金字塔](../../../../../translated_images/zh-CN/vgg-16-arch.64ff2137f50dd49f.webp)

> 图片来源： [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet 是 Microsoft Research 于 2015 年提出的一系列模型。ResNet 的主要思想是使用 <strong>残差块</strong>:

<img src="../../../../../translated_images/zh-CN/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> 图片来源： [这篇论文](https://arxiv.org/pdf/1512.03385.pdf)

使用恒等直连的原因是让我们的层预测 <strong>差值</strong> 前一层的结果与残差块输出之间的差值——因此得名 <em>残差</em>. 这些块更容易训练，而且可以通过堆叠许多这样的块来构建非常深的网络 (最常见的变体是 ResNet-50、ResNet-101 和 ResNet-152，其中数字表示层数).

你也可以把这个网络看作能够根据数据集调整自身复杂度。刚开始训练网络时，权重值较小，大部分信号会通过恒等直连层传递。随着训练的进行，权重变大，网络参数的重要性也随之增加，网络会进行调整，以具备正确分类训练图像所需的表达能力。

### Google Inception

Google Inception 架构将这一思路进一步推进，把每个网络层构建为若干不同路径的组合：

<img src="../../../../../translated_images/zh-CN/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> 图片来源： [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

这里需要强调 1x1 卷积的作用，因为乍看之下它们似乎毫无意义。为什么要用 1x1 滤波器处理图像？不过，你需要记住，卷积滤波器也会作用于多个深度通道 (最初是 RGB 颜色，后续层中则是不同滤波器对应的通道)，而 1x1 卷积用于通过不同的可训练权重将这些输入通道混合在一起。它也可以看作是在 (池化) 通道维度上进行下采样。

这里有 [一篇不错的博客文章](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) 介绍这个主题，还有 [原始论文](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet 是一系列体积较小、适用于移动设备的模型。如果资源有限，而且可以牺牲一点准确率，就可以使用它们。其核心思想是所谓的 <strong>深度可分离卷积</strong>, 它可以将卷积滤波器表示为空间卷积与沿深度通道进行的 1x1 卷积的组合。这大幅减少了参数数量，使网络体积更小，也更容易用较少的数据进行训练。

这里有 [一篇关于 MobileNet 的不错的博客文章](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## 总结

在本单元中，你学习了计算机视觉神经网络背后的主要概念——卷积网络。用于图像分类、目标检测，甚至图像生成的实际架构都基于 CNN，只是层数更多，并采用了一些额外的训练技巧。

## 🚀 挑战

配套的笔记本底部有关于如何提高准确率的说明。做一些实验，看看能否获得更高的准确率。

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## 复习与自学

虽然 CNN 最常用于计算机视觉任务，但它们通常也擅长提取固定大小的模式。例如，如果我们处理的是声音，也可以使用 CNN 在音频信号中寻找特定模式——在这种情况下，滤波器将是一维的 (这种 CNN 称为 1D-CNN)。此外，有时也会使用 3D-CNN 来提取多维空间中的特征，例如视频中发生的某些事件——CNN 可以捕捉特征随时间变化的某些模式。请复习并自学 CNN 还可以用于哪些其他任务。

## [作业](lab/README.md)

在本实验中，你需要对不同品种的猫和狗进行分类。这些图像比 MNIST 数据集更复杂、维度更高，而且类别数超过 10 个。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->