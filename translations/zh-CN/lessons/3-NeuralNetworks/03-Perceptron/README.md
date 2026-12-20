# 神经网络简介：感知机

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/5)

1957 年，康奈尔航空实验室的 Frank Rosenblatt 首次尝试实现类似现代神经网络的系统。这是一种名为“Mark-1”的硬件实现，旨在识别三角形、正方形和圆形等基本几何图形。

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/zh-CN/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/zh-CN/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> 图片 [来自维基百科](https://en.wikipedia.org/wiki/Perceptron)

输入图像由 20x20 的光电池阵列表示，因此神经网络有 400 个输入和一个二元输出。一个简单的网络包含一个神经元，也称为 <strong>阈值逻辑单元</strong>. 神经网络的权重相当于电位器，在训练阶段需要手动调节。

> ✅ 电位器是一种允许用户调节电路电阻的设备。

> 《纽约时报》当时这样报道感知机： *一种电子计算机的雏形， [the Navy] 人们期望它将能够行走、说话、看见、写作、自我复制，并意识到自己的存在.*

## 感知机模型

假设模型中有 N 个特征，这种情况下输入向量的大小为 N。感知机是一种 <strong>二元分类</strong> 模型，也就是说，它可以区分两类输入数据。我们假设对于每个输入向量 x，感知机的输出将为 +1 或 -1，具体取决于其类别。输出将使用以下公式计算：

y(x) = f(w<sup>T</sup>x)

其中 f 是阶跃激活函数

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/zh-CN/activation-func.b4924007c7ce7764.webp"/>

## 训练感知机

要训练感知机，我们需要找到一个权重向量 w，使其能够正确分类大多数值，也就是说，使 <strong>误差</strong>. 最小。误差 E 定义为 <strong>感知机准则</strong> 如下：

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

其中：

* 总和针对导致错误分类的训练数据点 i 计算
* x<sub>i</sub> 是输入数据，而 t<sub>i</sub> 对于负例和正例，分别为 -1 或 +1。

该准则被视为权重 w 的函数，我们需要将其最小化。通常会使用一种称为 <strong>梯度下降</strong> 的方法，先从一些初始权重 w<sup>(0)</sup>开始，然后在每一步按照以下公式更新权重：

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

其中 &eta; 是所谓的 <strong>学习率</strong>, 而 &nabla;E(w) 表示 <strong>梯度</strong> E。计算梯度后，我们得到

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

算法的 Python 代码如下：

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## 总结

在本课中，你学习了感知机（一种二元分类模型），以及如何使用权重向量对其进行训练。

## 🚀 挑战

如果你想尝试构建自己的感知机，可以试试 [双类平均感知机组件参考](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) 中的 [Azure ML 设计器](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## 复习与自学

要了解如何使用感知机解决一个简单问题和现实生活中的问题，并继续学习，请前往 [感知机](Perceptron.ipynb) 笔记本。

这里还有一篇有趣的 [关于感知机的文章](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) 也值得一读。

## [作业](lab/README.md)

在本课中，我们实现了一个用于二元分类任务的感知机，并用它对两种手写数字进行分类。在本实验中，你需要完整解决数字分类问题，也就是说，确定给定图像最可能对应哪个数字。

* [说明](lab/README.md)
* [笔记本](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->