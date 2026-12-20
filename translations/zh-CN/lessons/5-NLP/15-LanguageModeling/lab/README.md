# 训练 Skip-Gram 模型

来自 [面向初学者的 AI 课程](https://github.com/microsoft/ai-for-beginners).

## 任务

在本实验中，我们将挑战你使用 Skip-Gram 技术训练 Word2Vec 模型。训练一个带有嵌入层的网络，以预测 $N$个 token 宽的 Skip-Gram 窗口中的相邻词。你可以使用 [本课中的代码](../CBoW-TF.ipynb)，并稍作修改。

## 数据集

你可以使用任意书籍。你可以在以下网站找到许多免费文本： [古腾堡计划](https://www.gutenberg.org/)，例如，这里有一个《 [爱丽丝梦游仙境](https://www.gutenberg.org/files/11/11-0.txt)) 》（刘易斯·卡罗尔著）的直接链接。或者，你也可以使用莎士比亚的戏剧，并通过以下代码获取：

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## 探索!

如果你有时间并想深入了解这个主题，可以尝试探索以下几个方面：

* 嵌入维度大小会如何影响结果？
* 不同的文本风格会如何影响结果？
* 选取几种差异很大的词及其同义词，获取它们的向量表示，使用 PCA 将维度降至 2 维，并将它们绘制在二维空间中。你能看到什么规律吗？

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->