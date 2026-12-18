# 适合初学者的 AI 示例

欢迎! 此目录包含简单、独立的示例，帮助你开始学习 AI 和机器学习。每个示例都适合初学者，并附有详细注释和分步讲解。

## 📚 示例概览

| 示例 | 说明 | 难度 | 先决条件 |
|---------|-------------|------------|---------------|
| [AI 世界，你好](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | 你的第一个 AI 程序——简单的模式识别 | ⭐ 初学者 | Python 基础 |
| [简单神经网络](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | 从头开始构建神经网络 | ⭐⭐ 初学者进阶 | Python、基础数学 |
| [图像分类器](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | 使用预训练模型对图像进行分类 | ⭐⭐ 初学者进阶 | Python、numpy |
| [文本情感分析](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | 分析文本情感 (正面/负面) | ⭐⭐ 初学者进阶 | Python |

## 🚀 入门指南

### 先决条件

请确保已安装 Python (建议使用 3.8 或更高版本)。安装所需的软件包：

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

或者使用主课程中的 conda 环境：

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### 运行示例

**对于 Python 脚本 (.py 文件):**
```bash
python 01-hello-ai-world.py
```

**对于 Jupyter 笔记本 (.ipynb 文件):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 学习路径

建议按顺序学习这些示例：

1. **从“AI 世界，你好"** - 学习模式识别的基础知识
2. <strong>构建一个简单的神经网络</strong> - 了解神经网络的工作原理
3. <strong>试试图像分类器</strong> - 通过真实图像体验 AI
4. <strong>分析文本情感</strong> - 探索自然语言处理

## 💡 给初学者的建议

- <strong>仔细阅读代码注释</strong> - 注释解释了每一行的作用
- **动手尝试!** - 尝试更改数值，看看会发生什么
- <strong>不用担心自己无法理解所有内容</strong> - 学习需要时间
- <strong>提出问题</strong> - 使用 [讨论区](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 后续步骤

完成这些示例后，继续探索完整课程：
- [AI 入门](../lessons/1-Intro/README.md)
- [神经网络](../lessons/3-NeuralNetworks/README.md)
- [计算机视觉](../lessons/4-ComputerVision/README.md)
- [自然语言处理](../lessons/5-NLP/README.md)

## 🤝 参与贡献

觉得这些示例有帮助吗？欢迎帮助我们改进：
- 报告问题或提出改进建议
- 添加更多适合初学者的示例
- 改进文档和注释

---

*记住：每位专家都曾是初学者。祝你学习愉快！! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->