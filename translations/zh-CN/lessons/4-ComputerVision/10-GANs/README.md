# 生成对抗网络

在上一节中，我们学习了 <strong>生成模型</strong>: 即能够生成与训练数据集中的图像相似的新图像的模型。VAE 是生成模型的一个很好的例子。

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/19)

但是，如果我们尝试用 VAE 生成真正有意义的内容，例如分辨率合理的绘画，就会发现训练难以很好地收敛。对于这种用例，我们应该了解另一种专门面向生成模型的架构—— <strong>生成对抗网络</strong>, 简称 GAN。

GAN 的核心思想是让两个神经网络相互对抗着进行训练：

<img src="../../../../../translated_images/zh-CN/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> 图片来源： [Dmitry Soshnikov](http://soshnikov.com)

> ✅ 一些术语：
> * <strong>生成器</strong> 是一个接收随机向量并据此生成图像的网络
> * <strong>判别器</strong> 是一个接收图像并判断它是否为真实图像的网络 (（来自训练数据集）)，还是由生成器生成的图像。本质上，它是一个图像分类器。

### 判别器

判别器的架构与普通图像分类网络并无不同。最简单的情况下，它可以是全连接分类器，但更常见的是 [卷积网络](../07-ConvNets/README.md).

> ✅ 基于卷积网络的 GAN 称为 [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

CNN 判别器由以下层组成：若干卷积层和池化层 (（空间尺寸逐渐减小）) 以及一个或多个全连接层，用于得到“特征向量”，最后再接一个二分类器。

> ✅ 此处的“池化”是一种缩小图像尺寸的技术。“池化层将某一层中神经元簇的输出合并为下一层中的一个神经元，从而降低数据的维度。”—— [来源](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### 生成器

生成器稍微复杂一些。可以把它看作一个反向的判别器。从一个潜在向量开始 (而不是特征向量)，它通过一个全连接层将向量转换为所需的尺寸/和形状，然后进行反卷积和上采样。这与 <em>解码器</em> 部分相似，后者属于 [自编码器](../09-Autoencoders/README.md).

> ✅ 由于卷积层是以线性滤波器遍历图像的方式实现的，反卷积本质上与卷积相似，因此可以使用相同的层逻辑来实现。

<img src="../../../../../translated_images/zh-CN/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> 图片来源： [Dmitry Soshnikov](http://soshnikov.com)

### 训练 GAN

GAN 被称为 <strong>对抗式</strong> 网络，因为生成器和判别器之间始终存在竞争。在这个过程中，生成器和判别器都会不断改进，因此网络能够学会生成越来越好的图像。

训练分为两个阶段：

<em> <strong>训练判别器</strong>. 这个任务相当简单：用生成器生成一批图像，并将它们标记为 0（表示假图像）；再从输入数据集中取一批图像 (并标记为 1（表示真实图像）)。这样就能得到 </em>判别器损失*, 并进行反向传播。
* <strong>训练生成器</strong>. 这稍微复杂一些，因为我们不知道生成器的预期输出是什么。我们取整个 GAN 网络（由生成器和其后的判别器组成），输入一些随机向量，并期望结果为 1 (即对应真实图像)。然后冻结判别器的参数 (因为我们不希望它在这一步接受训练)，并进行反向传播。

在此过程中，生成器和判别器的损失都不会显著下降。理想情况下，它们应该来回振荡，反映出两个网络的性能都在不断提升。

## ✍️ 练习：GAN

* [TensorFlow 中的 GAN Notebook/Keras](GANTF.ipynb)
* [PyTorch 中的 GAN Notebook](GANPyTorch.ipynb)

### GAN 训练中的问题

众所周知，GAN 尤其难以训练。以下是一些常见问题：

* <strong>模式崩溃</strong>. 生成器只生成种类有限、足以骗过判别器的图像，而没有捕捉到训练数据的多样性。
* <strong>对超参数敏感</strong>. 你常常会发现 GAN 完全无法收敛，而后学习率突然降低，最终使其收敛。
* 保持 <strong>平衡</strong> 生成器与判别器之间的平衡。在许多情况下，判别器损失会相对迅速地降至零，导致生成器无法继续训练。为了解决这个问题，我们可以尝试为生成器和判别器设置不同的学习率，或者在损失已经很低时跳过判别器训练。
* 训练 <strong>高分辨率图像</strong>. 与自编码器面临的问题类似，这个问题是由重建过多卷积网络层而产生伪影引起的。通常可以通过所谓的 <strong>渐进式增长</strong>, 来解决：先用低分辨率图像训练少数几层，然后再“解锁”或添加更多层。另一种方法是在层之间添加额外连接，并同时训练多个分辨率——详情请参阅这篇 [多尺度梯度 GAN 论文](https://arxiv.org/abs/1903.06048) 。

## 风格迁移

GAN 是生成艺术图像的绝佳方式。另一种有趣的技术称为 <strong>风格迁移</strong>, ，它会使用一张 <strong>内容图像</strong>, ，并通过应用另一张 <strong>风格图像</strong>. 

中的滤镜，以不同风格重新绘制它。
* 我们从一张随机噪声图像开始 (也可以从内容图像开始，但为了便于理解，从随机噪声开始更简单)
* 我们的目标是生成一张同时接近内容图像和风格图像的图像。这可以通过两个损失函数来衡量：
   - <strong>内容损失</strong> 根据 CNN 在若干层中从当前图像和内容图像提取的特征计算得出
   - <strong>风格损失</strong> 以一种巧妙的方式，使用 Gram 矩阵计算当前图像与风格图像之间的差异 (更多详情请见 [示例 Notebook](StyleTransfer.ipynb))
* 为了让图像更平滑并去除噪声，我们还引入 <strong>总变差损失</strong>, ，用于计算相邻像素之间的平均距离
* 主要的优化循环使用梯度下降来调整当前图像 (或使用其他优化算法) 以最小化总损失，该损失是三个损失的加权和。 

## ✍️ 示例： [风格迁移](StyleTransfer.ipynb)

## 一种现代方案：托管式图像模型

如今，许多图像生成器和编辑器都基于扩散模型，而非 GAN。扩散模型从随机噪声开始，在文本提示的引导下逐步去除噪声。如果你想试用这类托管模型，可选的 [MAI 图像模型实验](../X1-MAIVision/README.md) 将演示如何生成和编辑图像。该实验需要 Azure 账户，每张图像都需要付费，并于 2026-12-11 在一个模型上进行了实时测试。它不能替代本课内容：本课将讲解生成器和判别器如何相互对抗着进行训练。

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## 总结

在本课中，你学习了 GAN 以及如何训练它们。你还了解了这类神经网络可能面临的特殊挑战，以及克服这些挑战的一些策略。

## 🚀 挑战

使用你自己的图像完成 [风格迁移 Notebook](StyleTransfer.ipynb) 。

## 复习与自学

如需参考资料，请阅读以下关于 GAN 的内容：

* Marco Pasini， [《训练 GAN 一年后总结的 10 条经验》](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
<em> [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN)，一种 </em>事实上的* 值得了解的 GAN 架构
* [《在 Azure ML 上使用 GAN 创作生成艺术》](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## 作业

重新访问与本课相关的两个 Notebook 之一，并使用你自己的图像重新训练 GAN。你能创作出什么？

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->