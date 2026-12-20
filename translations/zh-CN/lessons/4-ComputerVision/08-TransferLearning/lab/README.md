# 使用迁移学习对 Oxford 宠物进行分类

来自 [面向初学者的 AI 课程](https://github.com/microsoft/ai-for-beginners).

## 任务

想象一下，你需要为宠物托管中心开发一个应用，用于记录所有宠物的信息。此类应用的一项出色功能是能够根据照片自动识别宠物品种。在本次作业中，我们将使用迁移学习，对 [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) 宠物数据集中的真实宠物图像进行分类。

## 数据集

我们将使用原始的 [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) 宠物数据集，其中包含 37 种不同品种的猫和狗。

使用以下代码片段下载数据集：

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## 启动笔记本

打开 [OxfordPets.ipynb](OxfordPets.ipynb)

## 要点

迁移学习和预训练网络使我们能够相对轻松地解决现实世界中的图像分类问题。然而，预训练网络在相似类型的图像上效果良好；如果我们开始对差异很大的图像进行分类 (例如医学图像)，我们很可能会得到差得多的结果。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->