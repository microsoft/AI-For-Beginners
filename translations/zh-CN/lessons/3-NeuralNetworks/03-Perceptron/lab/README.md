# 使用感知机进行多类分类

实验作业，来自 [面向初学者的 AI 课程体系](https://github.com/microsoft/ai-for-beginners).

## 任务

使用本课中为 MNIST 手写数字二分类开发的代码，创建一个能够识别任意数字的多类分类器。计算训练集和测试集上的分类准确率，并打印混淆矩阵。

## 提示

1. 为每个数字创建一个二分类器数据集，区分“该数字与所有其他数字”
1. 训练 10 个用于二分类的不同感知机 (每个数字对应一个)
1. 定义一个对输入数字进行分类的函数

> <strong>提示</strong>: 如果将全部 10 个感知机的权重组合成一个矩阵，就可以通过一次矩阵乘法将这 10 个感知机应用于输入数字。然后，只需对输出应用 `argmax` 操作，就能找到最可能的数字。

## 启动 Notebook

打开以下文件以开始实验 [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->