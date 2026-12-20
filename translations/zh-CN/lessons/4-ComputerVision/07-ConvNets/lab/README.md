# 宠物面孔分类

来自 [面向初学者的 AI 课程](https://github.com/microsoft/ai-for-beginners).

## 任务

想象一下，你需要为宠物托管中心开发一个应用，用于登记所有宠物。此类应用的一项出色功能是自动根据照片识别品种。利用神经网络可以很好地实现这一功能。

你需要训练一个卷积神经网络，使用 **Pet Faces** 数据集对不同品种的猫和狗进行分类。

## 数据集

我们将使用 [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/)，其中包含 37 种不同品种的猫和狗的图像。

![我们将使用的数据集](../../../../../../translated_images/zh-CN/data.50b2a9d5484bdbf0.webp)

使用以下代码片段下载数据集：

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**注意:** Oxford-IIIT Pet Dataset 中的图像按文件名组织 (例如， `Abyssinian_1.jpg`, `Bengal_2.jpg`)。笔记本中包含将这些图像整理到按品种划分的子目录中的代码，以便更轻松地进行分类。

## 启动笔记本

打开 [PetFaces.ipynb](PetFaces.ipynb)

## 总结

你从头开始解决了一个相对复杂的图像分类问题! 类别数量相当多，但你仍然取得了不错的准确率! 同时，衡量 top-k 准确率也很有意义，因为有些类别即使对人来说也很难区分，容易混淆。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->