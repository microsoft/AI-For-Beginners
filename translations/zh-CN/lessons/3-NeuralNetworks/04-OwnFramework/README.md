# 神经网络简介：多层感知机

在上一节中，你了解了最简单的神经网络模型——单层感知机，这是一种线性二分类模型。

本节将把这个模型扩展为一个更灵活的框架，使我们能够：

* 进行 <strong>多类别分类</strong> （而不局限于二分类）
* 解决 <strong>回归问题</strong> 以及分类问题
* 区分不可线性分离的类别

我们还将用 Python 开发自己的模块化框架，以便构建不同的神经网络架构。

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## 机器学习的形式化定义

让我们先对机器学习问题进行形式化定义。假设我们有一个训练数据集 **X** 及其标签 **Y**, 并且需要构建一个模型 *f* 以尽可能准确地进行预测。预测质量由 <strong>损失函数</strong> &lagran;衡量。常用的损失函数如下：

* 对于回归问题（需要预测一个数值），可以使用 <strong>绝对误差</strong> &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|，或 <strong>平方误差</strong> &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* 对于分类问题，我们使用 **0-1 损失** (它本质上与模型的 <strong>准确率</strong> 相同)，或使用 <strong>逻辑损失</strong>.

对于单层感知机，函数 *f* 定义为线性函数 *f(x)=wx+b* (其中 *w* 是权重矩阵， *x* 是输入特征向量，而 *b* 是偏置向量)。对于不同的神经网络架构，这个函数可以采用更复杂的形式。

> 在分类问题中，通常希望网络输出对应类别的概率。为了将任意数值转换为概率 (例如，对输出进行归一化)，我们通常使用 **softmax** 函数 &sigma;，函数 *f* 变为 *f(x)=&sigma;(wx+b)*

在上面 *f* 的定义中， *w* 和 *b* 称为 <strong>参数</strong> &theta;=⟨*w,b*⟩. 给定数据集 ⟨**X**,**Y**⟩, 我们可以将整个数据集上的总体误差计算为参数的函数 &theta;.

> ✅ **神经网络训练的目标是通过改变参数来最小化误差 &theta;**

## 梯度下降优化

一种广为人知的函数优化方法称为 <strong>梯度下降</strong>. 其思路是计算导数 (在多维情况下，这称为 <strong>梯度</strong>) 然后计算损失函数相对于参数的梯度，并以使误差减小的方式调整参数。可以将其形式化如下：

* 用一些随机值初始化参数 w<sup>(0)</sup>，b<sup>(0)</sup>
* 多次重复以下步骤：
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

训练过程中，优化步骤应基于整个数据集计算 (（请记住，损失是对所有训练样本求和计算的）)。不过，现实中我们会取数据集的一小部分，称为 <strong>小批量</strong>, ，并基于数据子集计算梯度。由于每次都随机抽取子集，因此这种方法称为 <strong>随机梯度下降</strong> (SGD).

## 多层感知机与反向传播

如上所述，单层网络能够对线性可分的类别进行分类。要构建更强大的模型，我们可以组合网络的多个层。从数学上说，这意味着函数 *f* 的形式会更复杂，并且会分多个步骤计算：
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

这里， &alpha; 是一个 <strong>非线性激活函数</strong>, &sigma; 是 softmax 函数，而参数 &theta;=<*w<sub>1</sub>，b<sub>1</sub>，w<sub>2</sub>，b<sub>2</sub>*>.

梯度下降算法保持不变，但梯度的计算会更加复杂。根据链式求导法则，我们可以这样计算导数：

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ 链式求导法则用于计算损失函数相对于参数的导数。

请注意，所有这些表达式最左侧的部分都相同，因此我们可以从损失函数开始，沿着计算图向“后方”计算导数。多层感知机的这种训练方法因此称为 <strong>反向传播</strong>, 或简称“反向传播”（backprop）。

<img alt="compute graph" src="../../../../../translated_images/zh-CN/ComputeGraphGrad.4626252c0de03507.webp"/>

> 图片来源： [Dmitry Soshnikov](http://soshnikov.com)

> ✅ 我们将在笔记本示例中更详细地介绍反向传播。  

## 总结

本课中，我们构建了自己的神经网络库，并将其用于一个简单的二维分类任务。

## 🚀 挑战

在配套的笔记本中，你将实现自己的多层感知机构建与训练框架，并详细了解现代神经网络的运行方式。

请继续学习 [OwnFramework](OwnFramework.ipynb) 笔记本，并完成其中的练习。

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## 复习与自学

反向传播是 AI 和 ML 中常用的算法，值得深入学习 [更多内容](https://wikipedia.org/wiki/Backpropagation)

## [作业](lab/README.md)

在本实验中，请使用本课构建的框架来解决 MNIST 手写数字分类问题。

* [说明](lab/README.md)
* [笔记本](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->