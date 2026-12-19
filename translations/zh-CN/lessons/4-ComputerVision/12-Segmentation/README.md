# 图像分割

我们之前了解过目标检测，它可以通过预测物体的 <em>边界框</em>. 然而，对于某些任务，我们不仅需要边界框，还需要更精确地定位物体。这项任务称为  <strong>分割</strong>.

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/23)

分割可以看作是 <strong>像素分类</strong>, 而对于 <strong>每个</strong> 图像像素，我们都必须预测其类别 (<em>背景</em> 是其中一个类别)。主要有两种分割算法：

* <strong>语义分割</strong> 只标明像素类别，不区分同一类别中的不同物体
* <strong>实例分割</strong> 会将类别划分为不同的实例。

例如，在实例分割中，这些羊是不同的物体；而在语义分割中，所有羊都属于同一个类别。

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/zh-CN/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> 图片来自 [这篇博客文章](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

分割有多种不同的神经网络架构，但它们的结构都相同。从某种程度上说，它与之前学过的自编码器相似；不过，我们的目标不是解构原始图像，而是解构一个 <strong>掩码</strong>. 因此，分割网络由以下部分组成：

* <strong>编码器</strong> 从输入图像中提取特征
* <strong>解码器</strong> 将这些特征转换为 <strong>掩码图像</strong>, 其大小与输入图像相同，通道数则对应类别数。

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/zh-CN/segm.92442f2cb42ff4fa.webp" width="80%">

> 图片来自 [这篇论文](https://arxiv.org/pdf/2001.05566.pdf)

还应特别提到分割所用的损失函数。使用经典自编码器时，我们需要衡量两幅图像之间的相似度，可以使用均方误差 (MSE) 来实现。在分割任务中，目标掩码图像中的每个像素都表示类别编号 (沿第三维进行独热编码)，因此我们需要使用专用于分类的损失函数——交叉熵损失，并对所有像素取平均。如果掩码是二值的，则使用 <strong>二元交叉熵损失</strong> (BCE) 。

> ✅ 独热编码是一种将类别标签编码为向量的方法，向量长度等于类别数。请参阅 [这篇文章](https://datagy.io/sklearn-one-hot-encode/) 了解这种技术。

## 医学影像分割

本课中，我们将训练网络识别医学图像中的人体痣 (也称为色素痣) 。图像来源为 PH² 皮肤镜图像数据库，相关介绍见 [Mendonça 等人于 2013 年发表的论文](https://doi.org/10.1109/EMBC.2013.6610779)。之前提供的归档链接已失效，目前尚未核实经过授权的下载方式及其条款。开始前，请参阅任一笔记本中的数据集设置说明。该数据集包含 200 张图像，分为三类：典型痣、非典型痣和黑色素瘤。所有图像还包含相应的 <strong>掩码</strong> 用于勾勒痣的轮廓。

> ✅ 这种技术特别适用于这类医学影像，但你还能想到哪些其他现实应用？

<img alt="navi" src="../../../../../translated_images/zh-CN/navi.2f20b727910110ea.webp"/>

> 图片来自 PH<sup>2</sup> 数据库

我们将训练一个模型，从背景中分割出任何痣。

## ✍️ 练习：语义分割

打开下面的笔记本，进一步了解不同的语义分割架构，练习使用它们，并查看实际效果。

* [语义分割 PyTorch](SemanticSegmentationPytorch.ipynb)
* [语义分割 TensorFlow](SemanticSegmentationTF.ipynb)

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## 总结

分割是一种非常强大的图像分类技术，它突破了边界框的限制，实现像素级分类。除其他应用外，这项技术还用于医学影像。

## 🚀 挑战

人体分割只是我们可以对人物图像进行的常见任务之一。其他重要任务还包括 <strong>骨架检测</strong> 和 <strong>姿态检测</strong>. 试用 [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) 库，看看如何利用它进行姿态检测。

## 复习与自主学习

这篇 [维基百科文章](https://wikipedia.org/wiki/Image_segmentation) 很好地概述了这项技术的各种应用。请自行进一步了解这一研究领域中的实例分割和全景分割子领域。

## [作业](lab/README.md)

在本实验中，尝试使用 <strong>人体分割</strong> 和 [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) （来自 Kaggle）。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->