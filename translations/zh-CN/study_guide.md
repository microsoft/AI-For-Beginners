# 学习指南

本指南可帮助你规划 AI for Beginners 课程的学习。它会说明从哪里开始、每节课要做什么、需要预留多少时间，以及如何判断自己已准备好进入下一阶段。本指南不能替代课程内容。每节课的页面和笔记本仍是准确信息的来源。

链接检查：本指南中的链接已于 2026 年 12 月 11 日检查。

相关页面： [课程 README](./README.md)、 [故障排除指南](./troubleshoot.md)和 [设置指南](./lessons/0-course-setup/setup.md).

## 目录

- [选择学习路径](#choose-your-path)
- [开始之前](#before-you-begin)
- [学习路径](#learning-path)
- [学习技巧](#study-tips)
- [继续学习](#keep-learning)
- [常见问题](#common-problems)

## 选择学习路径

选择最符合你情况的一行。你可以随时更改学习路径。

| 如果你是…… | 从这里开始 | 然后 |
| -- | -- | -- |
| AI 初学者 | [第 1 课](./lessons/1-Intro/README.md)，然后按顺序学习 [学习路径](#learning-path) 中的内容 | 一次学一课。完成测验，并做每课的一个笔记本。 |
| 时间有限 | 下面的 [快速路线](#fast-track) 。 | 以后再回来学习跳过的课程。 |
| 已经熟悉机器学习 | [已经了解 ML？](#already-know-ml) 见下文 | 快速浏览熟悉的课程。遇到不熟悉的笔记本时，停下来完成它们。 |
| 没有 GPU 或云账户 | [没有 GPU，也没有云账户](#no-gpu-no-cloud-account) 见下文 | 从本地开始。你不需要账户就能开始。 |
| 在 TensorFlow 和 PyTorch 之间做选择 | [TensorFlow 还是 PyTorch？](#tensorflow-or-pytorch) 见下文 | 选一个并坚持使用。 |
| 对托管语言模型感兴趣 | [本地模型还是托管模型](#local-or-hosted-ai-models) 见下文 | 先完成核心课程。托管模型是可选的。 |

### AI 初学者

1. 请阅读本指南的 [开始之前](#before-you-begin) 部分。
2. 可选预热： [适合初学者的示例](./examples/README.md) 是简短、独立的程序。请查看该页面所要求的 Python 版本。课程笔记本需要 Python 3.11 或 3.12。
3. 从第 1 课开始，按 [学习路径](#learning-path) 学习。课程规划为 12 周，每周约两课，但你可以放慢进度。

### 快速路线

此学习顺序贯穿课程的一条主线：神经网络基础、计算机视觉、文本、语言模型和伦理。它跳过了符号学习、自建框架以及后续的视觉课程。

| 顺序 | 课程 | 列入快速路线的原因 |
| -- | -- | -- |
| 1 | [第 1 课：人工智能简介与历史](./lessons/1-Intro/README.md) | 为其他所有内容提供基础词汇。 |
| 2 | [第 3 课：感知器](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | 你的第一个可训练模型。 |
| 3 | [第 5 课：框架简介与过拟合](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | 介绍你选择的框架和过拟合。 |
| 4 | [第 7 课：卷积神经网络](./lessons/4-ComputerVision/07-ConvNets/README.md) | 现代图像模型背后的核心理念。 |
| 5 | [第 8 课：预训练网络与迁移学习](./lessons/4-ComputerVision/08-TransferLearning/README.md) | 大多数项目都是从复用现有模型开始的。 |
| 6 | [第 13 课：文本表示](./lessons/5-NLP/13-TextRep/README.md) | 文本如何转换为数字。 |
| 7 | [第 14 课：嵌入](./lessons/5-NLP/14-Embeddings/README.md) | 将词语表示为向量。 |
| 8 | [第 16 课：循环神经网络](./lessons/5-NLP/16-RNN/README.md) | 用于序列的模型。 |
| 9 | [第 18 课：Transformer](./lessons/5-NLP/18-Transformers/README.md) | 当前语言模型背后的架构。 |
| 10 | [第 20 课：预训练大型语言模型](./lessons/5-NLP/20-LangModels/README.md) | 使用预训练语言模型。 |
| 11 | [第 24 课：人工智能伦理与负责任的 AI](./lessons/7-Ethics/README.md) | 不要跳过这一课。 |

整个学习顺序的规划时间：约 12 至 21 小时，不含实验。时间估算的说明见 [开始之前](#before-you-begin).

### 已经了解 ML？

你可以从课程中间开始。课程内容建立在第 III 部分的理念之上（ (神经网络)），所以先快速浏览第 3 至第 5 课。第 5 课介绍框架笔记本，帮助你快速熟悉课程采用的 TensorFlow 或 PyTorch 风格。

| 你的目标 | 从以下课程开始 | 备注 |
| -- | -- | -- |
| 计算机视觉 | [第 7 课：卷积神经网络](./lessons/4-ComputerVision/07-ConvNets/README.md) | 第 6 课介绍 OpenCV 图像处理。如果你还没用过 OpenCV，请学习这一课。 |
| 自然语言处理 | [第 13 课：文本表示](./lessons/5-NLP/13-TextRep/README.md) | 先阅读 [NLP 部分 README](./lessons/5-NLP/README.md) 。其中列出了库的注意事项。 |
| 语言模型 | [第 18 课：Transformer](./lessons/5-NLP/18-Transformers/README.md)，然后学习 [第 20 课](./lessons/5-NLP/20-LangModels/README.md) | 第 14 课和第 16 课可提供有用的背景知识。 |
| 强化学习、遗传算法或智能体 | [第 VI 部分](./lessons/6-Other/21-GeneticAlgorithms/README.md) | 这些课程基本独立于其他课程。 |

### 没有 GPU，也没有云账户

你可以在自己的计算机上学习整门课程。 [如何运行代码](./lessons/0-course-setup/how-to-run.md) 页面说明，无需 Azure 账户、订阅或模型 API 密钥也能跟着学习。

- 从前面的课程开始。它们使用小型示例。
- 后面的视觉和 NLP 课程会训练更大的模型。课程文本指出，有些任务“无法轻易在 CPU 上解决”（ (第 8 课)），而 NLP 部分 README 建议使用 GPU 来处理大型模型。如果训练很慢，请使用较小的选项（ (参见 [学习技巧](#study-tips)) ），或阅读笔记本中保存的输出，而不是重新运行它。
- 在原生 Windows 上，TensorFlow 2.11 及更高版本不支持 CUDA GPU。如何运行页面建议使用 WSL2、Linux，或在 CPU 上运行。
- Binder 会阻止部分网络访问，因此需要下载数据集或模型的笔记本可能无法在 Binder 上运行。
- 有免费的 GPU 选项，例如 Google Colab，但你不需要它们也能开始学习。

### TensorFlow 还是 PyTorch？

大多数课程都提供两个版本的笔记本。第 5 课说明，你可以选择自己偏好的框架，只学习相应的笔记本。至少要完整阅读一个版本，因为笔记本中也包含理论内容。

| 课程 | 提供的内容 |
| -- | -- |
| 2, 3, 4, 6, 21 | 不区分 PyTorch 和 TensorFlow。这些笔记本不会导入这两个框架中的任何一个。 |
| 5 | PyTorch、使用 Keras 的 TensorFlow (底层)，以及 Keras (高层). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | 一个 PyTorch 笔记本和一个 TensorFlow 笔记本。 |
| 8 | 使用 PyTorch 和 TensorFlow 进行迁移学习。“Adversarial Cat”笔记本仅适用于 TensorFlow。 |
| 11 | 两个教授不同内容的笔记本。TensorFlow 笔记本介绍朴素的平铺方法，以及在 Keras 中进行边界框回归。PyTorch 笔记本则实现 IoU、非极大值抑制和 Average Precision，并运行一个预训练检测器。两个都要阅读。 |
| 19 | 仅限 TensorFlow。 |
| 20 | 仅限 PyTorch。 |
| 23, 24 | 不使用框架。第 23 课使用 NetLogo。第 24 课为阅读材料。 |

安装任何内容之前，请先查看课程页面。例如，NLP 课程有两个 requirements 文件，一个用于 PyTorch 笔记本，另一个用于 TensorFlow 笔记本；此外，TensorFlow 命名实体识别笔记本需要先从 Kaggle 下载数据集。

### 本地 AI 模型还是托管 AI 模型

这里的内容对应 [课程 README](./README.md).

| | 本地路线 (从这里开始) | 托管路线 (可选) |
| -- | -- | -- |
| 模型运行位置 | 在你的计算机上 | 在你自己的 Microsoft Foundry 项目中 |
| 所需条件 | 无需 Azure 账户、订阅或 API 密钥 | 需要 Azure 订阅和 Microsoft Entra ID 登录 |
| 费用 | 使用你自己的硬件 | 使用可能产生费用 |
| 由谁管理模型 | 你 | 服务提供方。模型会按已公布的计划停用。 |

核心课程不需要使用托管路线。第 20 课的示例笔记本会在本地运行模型。托管模型课程是可选的： [MAI 图像模型实验](./lessons/4-ComputerVision/X1-MAIVision/README.md) 需要 Azure 账户，每张图像都会产生费用，而且尚未针对实时服务进行测试。如果你尝试使用托管模型，请先查看 [停用计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) ，并查看课程中有关当前模型的信息。

## 开始之前

### 需要了解的内容

- **Python 基础.** 你应该能读懂简短的脚本：变量、循环、函数和列表。你不必是专家。
- **中学程度的数学.** 平均值、简单概率和图的概念就足以入门。课程会在讲解过程中介绍其余内容，包括梯度下降。
- **好奇心.** 你会修改代码并观察结果。

课程不教授高深数学。README 推荐了一本教材供进一步学习。

### 设置计算机

1. 阅读 [开始学习本课程](./lessons/0-course-setup/setup.md).
2. 按照 [如何运行代码](./lessons/0-course-setup/how-to-run.md)中的说明操作。本地路线使用 miniconda 和一个名为 `ai4beg`.
3. 的环境。使用 Python 3.11 或 3.12。 [故障排除指南](./troubleshoot.md) 指出，固定版本的 Keras、TensorFlow 和 Gensim 无法安装在较旧或较新的 Python 版本中。
4. 按照如何运行页面的建议，将互不兼容的课程依赖项安装在不同的环境中。

如果你暂时不想安装任何东西，可以在 GitHub 上阅读课程内容，并查看笔记本中保存的输出。

### 本指南中的级别含义

课程本身没有标注级别。本指南使用三个标签作为规划参考：

| 标签 | 含义 |
| -- | -- |
| 初级 | 主要是阅读和进行少量代码修改。在笔记本电脑上运行很快。 |
| 中级 | 需要训练模型或处理较大的数据集。预计需要等待。 |
| 高级 | 很大程度上需要额外的库、大型下载文件或 GPU。 |

### 时间估算说明

本指南中的所有时间都是规划估算，并非保证。它们根据阅读量和每节课的笔记本数量给出范围。估算基于以下假设：

- 阅读课程页面并完成测验：20 至 40 分钟。
- 完成一个笔记本：45 至 90 分钟。
- 实验：另加 1 至 3 小时。

这些估算不包括设置、下载数据集和模型，以及耗时较长的训练。实际用时取决于你的硬件。

### 测验

每节课都有课前测验和课后测验。这些测验不会造成太大压力。课前测验帮助你为主题做准备，课后测验帮助你巩固记忆。所有测验都在 [在线测验应用](https://ff-quizzes.netlify.app/)中，每节课都会链接到相应的测验。你也可以按照 `etc/quiz-app` 课程 README [中的说明，在本地运行测验应用，相关文件位于](./README.md#quizzes) 文件夹中。

### 可能产生费用的项目

- 在自己的计算机上学习核心课程无需付费服务。
- 托管模型路线是可选的，可能会产生 Azure 订阅费用。MAI 图像实验按图像收费。
- 云 GPU 机器 (例如 Azure 虚拟机，) 也可能产生费用。请查看价格，并在完成后关闭机器。

## 学习路径

此路径遵循课程各部分的顺序。每个表格中的“完成这些内容”列出了课程文件夹中的活动。标记为 <strong>可选</strong> 或 <strong>额外</strong> 的内容可以跳过。

每节课都可以采用 [自学步骤](./lessons/0-course-setup/setup.md) 中介绍的学习流程：

1. 完成课前测验。
2. 阅读课程页面。
3. 运行 notebook，并尝试其中的挑战。
4. 完成课后测验。
5. 完成实验或作业（如果有）。

### 阶段 1：基础知识 (第 1 和第 2 课)

**目标:** 了解什么是 AI、它的发展历程，以及符号 AI 如何表示知识。

**准备:** 无需进行任何设置即可阅读第 1 课。第 2 课包含 notebooks，因此请先完成 [设置](#set-up-your-computer) 。

| 顺序 | 课程 | 要做的事 | 框架 | 预计用时 |
| -- | -- | -- | -- | -- |
| 1 | [AI 简介与历史](./lessons/1-Intro/README.md) | 测验、阅读、挑战。作业 (可选): [Game Jam](./lessons/1-Intro/assignment.md)，一篇短文。 | 无 | 20 到 40 分钟，短文另需约 1 小时 |
| 2 | [知识表示与专家系统](./lessons/2-Symbolic/README.md) | 测验、阅读。Notebooks： [动物](./lessons/2-Symbolic/Animals.ipynb) (专家系统), [家族本体](./lessons/2-Symbolic/FamilyOntology.ipynb), [概念图](./lessons/2-Symbolic/MSConceptGraph.ipynb)。作业 (可选): [构建本体](./lessons/2-Symbolic/assignment.md). | 无 | 三个 notebook 共需 2 到 4 小时 |

**检查点.** 满足以下条件即可继续：

- 解释弱 AI 与强 AI 的区别，并描述图灵测试。
- 区分 AI 的自顶向下方法与自底向上方法。
- 解释专家系统中正向推理与反向推理的区别。
- 描述什么是本体，并举一个简单示例。

### 阶段 2：神经网络 (第 3 至第 5 课)

**目标:** 亲手构建神经网络，然后了解框架如何简化这一过程。学习识别过拟合。

**准备:** 确保电脑上已安装并运行 Python 和 Jupyter。现在选择 TensorFlow 或 PyTorch。

| 顺序 | 课程 | 要做的事 | 框架 | 预计用时 |
| -- | -- | -- | -- | -- |
| 3 | [感知机](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | 测验、阅读、 [感知机 notebook](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb)。实验： [多类别分类](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | 一个 notebook | 1 到 2 小时，实验另需 1 到 3 小时 |
| 4 | [多层感知机与创建我们自己的框架](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | 测验、阅读、 [OwnFramework notebook](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb)。实验： [使用自己的框架处理 MNIST](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | 一个 notebook | 1 到 2 小时，实验另需 1 到 3 小时 |
| 5 | [框架简介与过拟合](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | 测验、阅读。任选其一： [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [使用 Keras 的 TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb)，或 [Keras (高级)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb)。实验： [使用 PyTorch 或 TensorFlow 进行分类](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch、TensorFlow、Keras | 1.5 到 3 小时，实验另需 1 到 3 小时 |

本阶段的 [概览](./lessons/3-NeuralNetworks/README.md) 介绍了神经元模型。如果想加快进度，第 5 课说明你可以跳过底层 notebook，直接学习高级 notebook。

**检查点.** 满足以下条件即可继续：

- 将人工神经元描述为输入、权重和激活函数。
- 用自己的话解释梯度下降和反向传播的作用。
- 使用 MNIST 数字训练模型并报告其准确率。
- 说明如何检测过拟合，并说出一种减少过拟合的方法。

### 阶段 3：计算机视觉 (第 6 至第 12 课，以及扩展内容)

**目标:** 处理图像：处理图像数据、进行分类和生成、在图像中查找对象并标注像素。

**准备:** 熟悉阶段 2 的检查点内容。本阶段的若干 notebook 会下载数据集或预训练模型。

| 顺序 | 课程 | 要做的事 | 框架 | 预计用时 |
| -- | -- | -- | -- | -- |
| 6 | [计算机视觉简介。OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV notebook](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb)。实验： [使用光流检测运动](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 到 2 小时，实验另需 1 到 3 小时 |
| 7 | [卷积神经网络](./lessons/4-ComputerVision/07-ConvNets/README.md) | 一个 notebook： [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb)。阅读： [CNN 架构](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md)。实验： [宠物面孔](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch、TensorFlow | 1 到 2 小时，实验另需 1 到 3 小时 |
| 8 | [预训练网络与迁移学习](./lessons/4-ComputerVision/08-TransferLearning/README.md) | 一个 notebook： [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb)。阅读： [训练技巧](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md)。扩展： [对抗猫](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow)。实验： [Oxford 宠物](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch、TensorFlow | 1.5 到 3 小时，实验另需 1 到 3 小时 |
| 9 | [自编码器与 VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | 一个 notebook： [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb)。作业是 TensorFlow notebook 末尾的任务。 | PyTorch、TensorFlow | 1 到 2 小时 |
| 10 | [生成对抗网络与风格迁移](./lessons/4-ComputerVision/10-GANs/README.md) | 一个 notebook： [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb)。可选： [风格迁移](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch、TensorFlow | 1.5 到 3 小时 |
| 11 | [对象检测](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | 两个 notebook 教授的内容各不相同： [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) 和 [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb)。实验： [头部检测](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch、TensorFlow | 每个 notebook 需 1 到 2 小时，实验另需 1 到 3 小时 |
| 12 | [语义分割。U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | 一个 notebook： [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) 或 [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb)。实验： [人体分割](./lessons/4-ComputerVision/12-Segmentation/lab/README.md)，需要从 Kaggle 手动下载数据集。 | PyTorch、TensorFlow | 1 到 2 小时，实验另需 1 到 3 小时 |
| 可选 | [使用 MAI 图像模型生成和编辑图像](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI notebook](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb)托管版本，需要 Azure 账户，每张图像都要付费，且未经实时验证。请查看课程以了解当前模型。 | 托管模型 | 1 到 2 小时，另需时间设置 Azure |
| 扩展 | [多模态网络、CLIP 和 VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP notebook](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | 参见课程 | 1 到 2 小时 |

本阶段备注：

- 第 15 课还提供了 [使用 Gensim 训练 Word2Vec 和 FastText](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb)。它会训练你自己的向量，并在新闻分类器中进行比较。请使用其 [独立的依赖项](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) ，并搭配 Python 3.11 或 3.12。
- 第 [9 课的 README](./lessons/4-ComputerVision/09-Autoencoders/README.md) 指出，TensorFlow notebook 中的 VAE 部分使用了 Keras 3 不支持的旧版 API，并提供了一个 Keras 示例作为替代。
- 第 [11 课的 README](./lessons/4-ComputerVision/11-ObjectDetection/README.md) 将 YOLO 相关文章标注为历史内容。可以阅读它们了解相关思路。
- MAI 实验用于创建和编辑图像，不用于分类或检测，因此不能替代第 7 至第 12 课。

**检查点.** 满足以下条件即可继续：

- 使用 OpenCV 加载图像并应用简单的滤镜或操作。
- 解释卷积网络的滤波器的作用，以及什么是金字塔架构。
- 描述迁移学习，并使用预训练网络作为特征提取器。
- 解释生成器和判别器如何相互对抗地训练。
- 定义 IoU 和非极大值抑制，并说明分割比检测增加了什么。

### 阶段 4：自然语言处理 (第 13 至第 20 课)

**目标:** 将文本转换为数字，学习词嵌入，然后从循环网络逐步学习到 Transformer 和语言模型。

**准备:** 安装任何内容之前，请先阅读 [NLP 部分的 README](./lessons/5-NLP/README.md) 。其中说明了库的注意事项和 GPU 内存技巧。README 指出，课程的依赖文件已过时，不应不加修改地直接安装。

| 顺序 | 课程 | 要做的事 | 框架 | 预计用时 |
| -- | -- | -- | -- | -- |
| 13 | [文本表示。BoW 和 TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | 一个 notebook： [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb)。作业： [notebooks](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch、TensorFlow | 1 到 2 小时 |
| 14 | [嵌入。Word2Vec 和 GloVe](./lessons/5-NLP/14-Embeddings/README.md) | 一个 notebook： [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb)。作业： [notebooks](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch、TensorFlow | 1 到 2 小时 |
| 15 | [语言建模](./lessons/5-NLP/15-LanguageModeling/README.md) | 一个 CBoW notebook： [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb)。实验： [训练 skip-gram 模型](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch、TensorFlow | 1 到 2 小时，实验另需 1 到 3 小时 |
| 16 | [循环神经网络](./lessons/5-NLP/16-RNN/README.md) | 一个 notebook： [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb)。作业： [notebooks](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch、TensorFlow | 1 到 2 小时 |
| 17 | [生成式循环网络](./lessons/5-NLP/17-GenerativeNetworks/README.md) | 一个 notebook： [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb)。实验： [按词生成文本](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch、TensorFlow | 1 到 2 小时，实验另需 1 到 3 小时 |
| 18 | [Transformer 和 BERT](./lessons/5-NLP/18-Transformers/README.md) | 一个 notebook： [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) 或 [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb)。作业： [参见课程](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch、TensorFlow | 1 到 2 小时 |
| 19 | [命名实体识别](./lessons/5-NLP/19-NER/README.md) | [NER notebook](./lessons/5-NLP/19-NER/NER-TF.ipynb)。实验： [医学实体](./lessons/5-NLP/19-NER/lab/README.md)，需要先注册，然后下载数据集。 | 仅限 TensorFlow | 1 到 2 小时，实验另需 1 到 3 小时 |
| 20 | [预训练大型语言模型](./lessons/5-NLP/20-LangModels/README.md) | [GPT notebook](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb)。它会在本地运行模型。课程中介绍的托管方式是可选的。 | 仅限 PyTorch | 1 到 2 小时 |

本阶段备注：

- 第 20 课将多个模型列为历史内容，它们展示了该领域的发展历程。若要使用当前的托管模型，请查看课程及其链接的退役时间表。
- NLP 部分的 README 建议大型模型使用 GPU，并提供了解决 GPU 内存问题的技巧。

**检查点.** 满足以下条件后即可继续：

- 将句子转换为词袋或 TF-IDF 向量，并说明 TF-IDF 为什么会降低常见词的权重。
- 解释什么是词嵌入，并使用预训练嵌入。
- 描述循环单元和 LSTM 如何记住之前出现的词。
- 从较高层面解释自注意力，并说明 BERT 与循环网络有何不同。
- 说明困惑度衡量的内容，以及本地模型与托管模型的区别。

### 阶段 5：其他技术 (第 21 至 23 课)

**目标:** 了解神经网络主流领域之外的方法：进化、奖励学习和多智能体。

**入门要求:** 第 21 课和第 23 课基本不需要前面阶段的知识。第 22 课需要用到神经网络课程的内容。

| 顺序 | 课程 | 学习内容 | 框架 | 预计用时 |
| -- | -- | -- | -- | -- |
| 21 | [遗传算法](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [遗传算法笔记本](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb)。作业： [丢番图方程](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | 一个笔记本 | 1 至 2 小时 |
| 22 | [深度强化学习](./lessons/6-Other/22-DeepRL/README.md) | 一个 CartPole 笔记本： [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) 或 [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb)。实验： [训练 Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch、TensorFlow | 1.5 至 3 小时，实验另需 1 至 3 小时 |
| 23 | [多智能体系统](./lessons/6-Other/23-MultiagentSystems/README.md) | 阅读和 NetLogo 模型。作业： [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | 无 | 1 至 2 小时 |

第 22 课使用 Gymnasium。尝试策略梯度或 actor-critic 笔记本后，可将其与 [PyTorch 中的深度 Q 网络](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb)进行比较，后者会学习每个动作的价值。其 400 个训练回合需要额外时间。在屏幕上绘制环境需要额外的库和显示器。一次设定随机种子的运行结果不能证明多次运行都可靠。

**检查点.** 满足以下条件后即可继续：

- 描述遗传算法的步骤：种群、选择、交叉和变异。
- 用自己的话解释强化学习中的策略和奖励。
- 运行 Gymnasium 环境，并描述智能体观察到什么、执行什么操作。
- 描述 NetLogo 模型模拟的内容及其局限性。

### 阶段 6：伦理 (第 24 课)

**目标:** 了解负责任 AI 的原则，以及这些原则对你构建的内容为何重要。

**入门要求:** 课程文本提到，到此时你几乎已经完成课程，因此最好把这节课放在最后学习。你也可以按自己的意愿提前阅读。

| 顺序 | 课程 | 学习内容 | 框架 | 预计用时 |
| -- | -- | -- | -- | -- |
| 24 | [AI 伦理与负责任 AI](./lessons/7-Ethics/README.md) | 测验、阅读材料，以及用于自主学习的 Microsoft Learn 路径链接。 | 无 | 20 至 40 分钟 |

**检查点.** 满足以下条件后即可完成课程：

- 说出课程中负责任 AI 的六项原则，并为每项举例。
- 解释为什么仅仅平衡数据并不能保证公平。
- 说出 Responsible AI Toolbox 中的两个工具。

## 学习技巧

1. **重新启动并运行所有单元格.** 在信任笔记本之前，请重新启动内核，并从头运行每个单元格。如何运行页面也建议这样做，因为旧输出无法说明当前代码是否正常运行。
2. **一次只改一项.** 许多笔记本都包含要求你调整代码的挑战。每次只更改一个设置，运行代码，并记下发生了什么变化。
3. **记录学习日志.** 每学完一课，写三行：学到了什么、有什么不明白、接下来想尝试什么。
4. **完成测验.** 第一个测验会告诉你应该关注什么。第二个测验则能检验你记住了什么。
5. **选择一个框架.** 课程中提到，你可以选用一个框架。中途切换会让比较变得困难。
6. **训练速度慢时使用较小的选项.** 故障排除指南建议使用示例数据，NLP README 则建议在内存不足时减小小批量大小。如果等不及，可以查看笔记本中保存的输出。
7. **运行前先阅读.** 运行代码前先检查代码，不要加载来源不可信的笔记本或模型文件。
8. **保持环境隔离.** 如果课程需要不同版本的库，请新建一个环境。不要升级课程环境中的所有库。

## 继续学习

### Microsoft Learn

课程 README 链接了以下模块和学习合集：

- [本课程的 Microsoft Learn 学习合集](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [使用 TensorFlow 进行计算机视觉入门](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [使用 TensorFlow 进行自然语言处理入门](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [践行负责任 AI 原则和实践](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [开始在 Azure 上构建 AI 应用和智能体](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [在 Microsoft Foundry 中开发生成式 AI 应用](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### 其他课程体系

课程 README 列出了同一团队的相关课程。以下是不错的后续学习内容：

| 如果你想学习…… | 可以试试 |
| -- | -- |
| 经典机器学习 | [面向初学者的机器学习](https://aka.ms/ml-beginners) |
| 数据处理 | [面向初学者的数据科学](https://aka.ms/datascience-beginners) |
| 生成式 AI 应用 | [面向初学者的生成式 AI](https://github.com/microsoft/generative-ai-for-beginners) |
| 智能体 | [面向初学者的 AI 智能体](https://github.com/microsoft/ai-agents-for-beginners) |
| 模型上下文协议 | [面向初学者的 MCP](https://github.com/microsoft/mcp-for-beginners) |

完整列表请参阅 [课程 README](./README.md) 中的“其他课程体系”部分。

### 社区

- 加入 [Microsoft Foundry Discord 服务器](https://discord.gg/nTYy5BXMWG) 结识其他学习者。
- 在以下论坛中提出产品问题： [Microsoft Foundry 开发者论坛](https://aka.ms/foundry/forum).
- 加入 [课程讨论](https://github.com/microsoft/AI-For-Beginners/discussions) 或 [提交问题](https://github.com/microsoft/AI-For-Beginners/issues) 来报告你发现的错误。

## 常见问题

以下条目收录在 [故障排除指南](./troubleshoot.md)中。请先查看该指南了解解决步骤。

| 如果你遇到…… | 请阅读 |
| -- | -- |
| `ModuleNotFoundError` 或导入错误，或 Python 版本不正确 | Python 环境问题 (第 2 项) |
| `jupyter: command not found` | 未安装 Jupyter (第 3 项) |
| 版本冲突或关于软件包不兼容的警告 | 依赖项版本冲突 (第 4 项) |
| 缺少配置，或 `KeyError` 缺少某项设置的配置 | 未设置环境变量 (第 5 项) |
| 无法打开的笔记本 | 笔记本无法打开或运行 (第 6 项) |
| 内核崩溃或重启，或内存不足 | 内核崩溃或冻结 (第 7 项) |
| 笔记本运行缓慢 | 笔记本运行缓慢 (第 8 项) |
| 克隆失败 | 存储库无法正确克隆 (第 1 项) |

还是无法解决？先搜索 [现有问题](https://github.com/microsoft/AI-For-Beginners/issues) ，然后提交新问题，并注明课程名称和完整的错误消息。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->