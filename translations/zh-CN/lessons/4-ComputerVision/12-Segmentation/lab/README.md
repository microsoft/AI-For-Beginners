# 人体分割

来自 [人工智能初学者课程](https://github.com/microsoft/ai-for-beginners).

## 任务

例如，在天气预报等视频制作中，我们常常需要从摄像机画面中抠出人物图像，并将其放置在其他视频素材上方。这通常使用 <strong>色度键</strong> 技术来完成：拍摄人物时让其站在纯色背景前，然后去除背景。在本实验中，我们将训练一个神经网络模型来抠出人体轮廓。

## 数据集

我们将使用 [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) ，该数据集来自 Kaggle。请从 Kaggle 手动下载数据集。

## 启动笔记本

打开以下文件以开始实验： [BodySegmentation.ipynb](BodySegmentation.ipynb)

## 要点总结

人体分割只是我们可以对人物图像执行的常见任务之一。其他重要任务包括 <strong>骨架检测</strong> 和 <strong>姿态检测</strong>. 请查看 [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) 库，了解如何实现这些任务。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->