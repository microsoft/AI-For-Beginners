# 自动编码器

训练 CNN 时，问题之一是我们需要大量带标签的数据。对于图像分类，我们需要将图像分成不同类别，这需要人工完成。

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/17)

然而，我们可能希望使用原始的 (未标注) 数据来训练 CNN 特征提取器，这称为 <strong>自监督学习</strong>. 我们不会使用标签，而是将训练图像同时作为网络的输入和输出。 <strong>自动编码器</strong> 的主要思想是，我们会使用一个 <strong>编码器网络</strong> 将输入图像转换到某个 <strong>潜在空间</strong> (通常它只是一个尺寸较小的向量)，然后由 <strong>解码器网络</strong>, 尝试重建原始图像。

> ✅ [自动编码器](https://wikipedia.org/wiki/Autoencoder) 是“一种用于学习未标注数据的高效编码的人工神经网络”。

由于我们训练自动编码器的目标是尽可能多地捕获原始图像中的信息，以便准确重建图像，因此网络会尝试找到输入图像的最佳 <strong>嵌入</strong> 来捕捉图像的含义。л。

![自动编码器示意图](../../../../../translated_images/zh-CN/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> 图片来自 [Keras 博客](https://blog.keras.io/building-autoencoders-in-keras.html)

## 自动编码器的应用场景

虽然重建原始图像本身似乎没什么用处，但自动编码器在以下几种场景中特别有用：

* <strong>降低图像维度以便可视化</strong> 或 <strong>训练图像嵌入</strong>. 通常，自动编码器的效果比 PCA 更好，因为它会考虑图像的空间特性和层次特征。
* <strong>去噪</strong>, 即去除图像中的噪声。由于噪声包含大量无用信息，自动编码器无法将其全部拟合到相对较小的潜在空间中，因此只会捕获图像的重要部分。训练去噪器时，我们从原始图像开始，并使用人为添加噪声后的图像作为自动编码器的输入。
* <strong>超分辨率</strong>, 提高图像分辨率。我们从高分辨率图像开始，并使用低分辨率图像作为自动编码器的输入。
* <strong>生成模型</strong>. 训练好自动编码器后，可以使用解码器部分从随机潜在向量生成新对象。

## 变分自动编码器 (VAE)

传统自动编码器会以某种方式降低输入数据的维度，从而找出输入图像的重要特征。然而，潜在向量往往并没有太明确的含义。换句话说，以 MNIST 数据集为例，弄清楚哪些数字对应不同的潜在向量并不容易，因为彼此接近的潜在向量不一定对应相同的数字。

另一方面，要训练 <em>生成</em> 模型，最好能对潜在空间有所了解。由此我们引出了 <strong>变分自动编码器</strong> (VAE).

VAE 是一种能够学习预测潜在参数的 <em>统计分布</em> 的自动编码器，这种分布称为 <strong>潜在分布</strong>. 例如，我们可能希望潜在向量服从正态分布，其均值为 z<sub>均值</sub> ，标准差为 z<sub>西格玛</sub> (均值和标准差都是维度为 d 的向量)。VAE 中的编码器会学习预测这些参数，然后解码器从该分布中随机取一个向量来重建对象。

总结：

 * 根据输入向量，我们预测 `z_mean` 和 `z_log_sigma` (我们不直接预测标准差本身，而是预测它的对数)
 * 我们从分布 `sample` N(z<sub>均值</sub>，exp(z<sub>log\_西格玛</sub>))
 * 解码器尝试使用 `sample` 作为输入向量来解码原始图像

 <img src="../../../../../translated_images/zh-CN/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> 图片来自 [这篇博客文章](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) 作者：Isaak Dykeman

变分自动编码器使用复杂的损失函数，由两部分组成：

* <strong>重建损失</strong> 是用于衡量重建图像与目标图像有多接近的损失函数 (可以是均方误差（MSE）)。它与普通自动编码器使用的损失函数相同。
* **KL 损失**, 它确保潜变量分布接近正态分布，其依据是 [Kullback-Leibler 散度](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) ——一种用于估算两个统计分布相似程度的度量。

VAE 的一个重要优势是能够让我们相对轻松地生成新图像，因为我们知道应该从哪个分布中采样潜在向量。例如，如果我们使用 MNIST 上的二维潜在向量训练 VAE，就可以改变潜在向量的各个分量来生成不同的数字：

<img alt="vaemnist" src="../../../../../translated_images/zh-CN/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> 图片作者： [Dmitry Soshnikov](http://soshnikov.com)

可以看到，随着我们从潜在参数空间的不同区域获取潜在向量，图像会逐渐融合。我们也可以在二维空间中将该空间可视化：

<img alt="vaemnist cluster" src="../../../../../translated_images/zh-CN/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> 图片作者： [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ 练习：自动编码器

通过以下配套笔记本进一步了解自动编码器：

* [TensorFlow 中的自动编码器](AutoencodersTF.ipynb)
* [PyTorch 中的自动编码器](AutoEncodersPyTorch.ipynb)

TensorFlow 笔记本中的 VAE 部分使用了旧版图模式 API，与 Keras 3 不兼容。如需当前的实现，请使用 [Keras VAE 示例](https://keras.io/examples/generative/vae/).

## 自动编码器的特性

* <strong>数据专用</strong> ——它们只能很好地处理训练时使用的那类图像。例如，如果我们在花朵图像上训练超分辨率网络，它就无法很好地处理人像。这是因为网络可以利用从训练数据集中学到的特征细节来生成更高分辨率的图像。
<em> <strong>有损</strong> ——重建图像与原始图像并不相同。有损的性质由训练期间使用的 </em>损失函数* 决定
* 适用于 <strong>未标注数据</strong>

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## 总结

本课介绍了 AI 研究人员可使用的各种自动编码器。你学习了如何构建自动编码器，以及如何用它们重建图像。你还学习了 VAE，以及如何用它生成新图像。

## 🚀 挑战

本课介绍了如何将自动编码器用于图像。不过，它们也可以用于音乐! 了解一下 Magenta 项目的 [MusicVAE](https://magenta.tensorflow.org/music-vae) 项目，它使用自动编码器学习重建音乐。用这个库做一些 [实验](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) 看看你能创作出什么。

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## 复习与自学

可参考以下资源，进一步了解自动编码器：

* [使用 Keras 构建自动编码器](https://blog.keras.io/building-autoencoders-in-keras.html)
* [NeuroHive 博客文章](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [变分自动编码器详解](https://kvfrans.com/variational-autoencoders-explained/)
* [条件变分自动编码器](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## 作业

在 [这个使用 TensorFlow 的笔记本](AutoencodersTF.ipynb)的末尾，你会找到一个“任务”——请将其作为作业完成。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->