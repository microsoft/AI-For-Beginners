# 多模态网络

在 Transformer 模型成功解决 NLP 任务后，类似架构也被应用于计算机视觉。多模态模型会结合不同类型的数据，例如图像和文本。本课将介绍 CLIP，它可以将图像与文本进行匹配；接着介绍从文本生成图像的生成器：DALL·E (已停用的模型，仅作为历史资料保留) 以及取而代之的托管文本到图像模型。

## 对比式语言-图像预训练 (CLIP)

CLIP 的核心思路是比较文本提示与图像，并确定图像与提示的匹配程度。

![CLIP 使用独立的图像编码器和文本编码器来比较成对的表示](../../../../../translated_images/zh-CN/clip-arch.b3dbf20b4e8ed8be.webp)

> *图片来自 [OpenAI 的 CLIP 博客文章](https://openai.com/index/clip/)*

模型使用从互联网获取的图像及其说明文字进行训练。对于每个批次，我们取 N 对 (图像、文本)，并将它们转换为向量表示 I<sub>1</sub>，...，I<sub>N</sub> / T<sub>1</sub>，...，T<sub>N</sub>。然后将这些表示进行匹配。损失函数的定义是：最大化对应同一对的向量之间的余弦相似度 (例如 I<sub>i</sub> 和 T<sub>i</sub>)，并最小化其他所有向量对之间的余弦相似度。这就是这种方法称为 <strong>对比式</strong>.

CLIP 模型和库可从 [OpenAI 的 GitHub 仓库](https://github.com/openai/CLIP)获取。该方法在 [OpenAI 的 CLIP 博客文章](https://openai.com/index/clip/)中有所介绍，并在论文 [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf).

中有更详细的说明。完成预训练后，我们可以向模型提供图像和文本提示，以获得相似度分数。对这些分数应用 softmax 会得到所提供候选项之间的相对值，而不是描述为真的校准概率。分数和预测结果取决于所选提示及其备选项。CLIP 可用于多种任务：

<strong>图像分类</strong>

假设我们要将图像分为猫、狗和人类等类别。在这种情况下，我们可以向模型提供一张图像和一系列文本提示: "<em>一张猫的图片</em>", "<em>一张狗的图片</em>", "<em>一张人的图片</em>". 选择相似度分数最高的提示，同时要记住，正确的描述可能不在选项之中。

![同一张 CLIP 示意图：每张图像都会与每个文本提示进行比较并得到分数；分类时选取该图像所在行中分数最高的提示](../../../../../translated_images/zh-CN/clip-class.3af42ef0b2b19369.webp)

> *图片来自 [OpenAI 的 CLIP 博客文章](https://openai.com/index/clip/)*

<strong>基于文本的图像搜索</strong>

我们也可以反过来操作。如果有一组图像，可以将这组图像和一个文本提示传给模型，这样就能找到与给定提示最相似的图像。

## ✍️ 示例： [使用 CLIP 进行图像分类和图像搜索](Clip.ipynb)

打开 [Clip.ipynb](Clip.ipynb) 笔记本，查看 CLIP 的实际效果。

## 使用 VQGAN+CLIP 生成图像

CLIP 也可用于根据文本提示 <strong>生成图像</strong> 。为此，我们需要一个 <strong>生成器模型</strong> ，能够根据某种向量输入生成图像。这类模型之一称为 [VQGAN](https://compvis.github.io/taming-transformers/) (向量量化 GAN).

VQGAN 方法将卷积图像编码器和解码器与学习得到的 <strong>码本</strong>, 结合起来；码本是一组可重复使用的图像组成部分。在训练过程中，基于图像块的 <strong>判别器</strong> 会帮助解码器生成逼真的细节。判别器是一种用于判断图像的每个图像块是否看起来真实的网络。随后，自回归 Transformer 会学习预测码本条目序列，原始研究就是通过这种方式生成新图像的。另有一种由 CLIP 引导的独立优化方法，可以在不从该 Transformer 中采样的情况下使用解码器。

在 [Taming Transformers](https://compvis.github.io/taming-transformers/) 网站上详细了解 VQGAN。

无论是 VQGAN 还是传统 GAN，都不能保证对每种输入都生成连贯的图像。CLIP 引导提供了一种让生成结果朝文本描述靠拢的方法，但不能保证结果一定符合描述。

![生成器生成图像，CLIP 将图像与文本提示进行比较；比较结果用于引导优化](../../../../../translated_images/zh-CN/vqgan.5027fe05051dfa31.webp)

要生成与文本提示对应的图像，我们先从一个随机编码向量开始，并将其传入 VQGAN 以生成图像。然后使用 CLIP 生成一个损失函数，用来表示图像与文本提示的匹配程度。接下来，目标是通过反向传播调整输入向量参数，使损失最小化。

实现 VQGAN+CLIP 的一个库是 [Pixray](https://github.com/pixray/pixray)。其主分支自 2022 年以来没有变化，因此应将其视为历史示例，而不是入门工具。

![Pixray 生成的图片](../../../../../translated_images/zh-CN/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Pixray 生成的图片](../../../../../translated_images/zh-CN/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Pixray 生成的图片](../../../../../translated_images/zh-CN/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
根据提示生成的图片 <em>一位年轻男性文学教师手持书本的水彩特写肖像</em> | 根据提示生成的图片 <em>一位年轻女性计算机科学教师与电脑的油画特写肖像</em> | 根据提示生成的图片 <em>一位年长男性数学教师站在黑板前的油画特写肖像</em>

> 图片来自 **Artificial Teachers** 系列，由 [Dmitry Soshnikov 创作](http://soshnikov.com)

## DALL·E (已停用) 及其替代产品

DALL·E 是 OpenAI 首个广为人知的文本到图像模型系列。它已 <strong>停用</strong>, 因此目前无法运行。不过，了解它仍有历史意义，因为它的两个版本采用了两种不同的思路。

* **DALL·E 1** ([公告](https://openai.com/index/dall-e/)) 是一个拥有 120 亿参数的 GPT-3 版本。它将文本和图像作为一个 token 序列来读取，因此可以用图像 token 接续文本提示。
* **DALL·E 2** ([公告](https://openai.com/index/dall-e-2/)) 采用了 <strong>扩散模型</strong> ，由 CLIP 图像嵌入引导，而不是采用单一 token 序列。扩散模型从随机噪声开始，逐步去除噪声。请参阅 [作者的研究说明](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAI 的 [弃用页面](https://developers.openai.com/api/docs/deprecations) (于 2026-12-11 查阅) 列出了 `dall-e-2` 和 `dall-e-3` ，并注明其关闭日期为 2026 年 5 月 12 日，同时将其图像生成指南作为替代方案。Microsoft Learn 的 [Azure 直接销售的模型列表](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (于 2026-12-11 查阅) 已不再列出任何 DALL·E 模型。我们无法确认 DALL·E 1 是何时停止提供的。

### 如今的文本到图像模型

在 Microsoft Foundry 中，文本到图像模型目前主要来自两个系列：OpenAI 的 **gpt-image** 模型和 Microsoft 的 **MAI-Image** 模型。上面的 Learn 页面列出了 gpt-image 模型，而可选的 [MAI 图像模型实验](../../4-ComputerVision/X1-MAIVision/README.md) 使用 MAI-Image API。

它们与 2021 年和 2022 年的方法有何不同？扩散——DALL·E 2 背后的理念——如今已成为图像生成器的常见基础；Microsoft 在其 [模型卡](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (（我们查阅的 PDF 日期为 2026 年 11 月）)中将 MAI-Image 2.7 描述为基于扩散模型。我们没有找到对 gpt-image 模型进行类似架构说明的资料，因此不对此作出断言。有两个实际差异更容易确认：目前的模型还可以 <strong>编辑</strong> 你提供的图像，而且你是通过自己的部署以托管服务的形式调用它们，而不是自行运行模型。

模型名称和日期变化很快，因此此表仅反映某一时点的情况，并非建议。使用任何模型前，请查看 [Foundry 模型停用计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 。

**截至 2026 年 12 月的图像模型** (Microsoft Learn，于 2026-12-11 查阅)

| 模型 | 阶段 | 停用日期 |
|---|---|---|
| gpt-image-1 | 预览版 | 2026-10-28 (已停用) |
| gpt-image-1-mini | 正式发布 | 2027-04-07 |
| gpt-image-1.5 | 正式发布 | 2027-06-16 |
| gpt-image-2 | 正式发布 | 2027-10-21 |
| gpt-image-2.5-flare | 正式发布 | 2027-09-09 |
| gpt-image-2.5-sunburst | 正式发布 | 2027-09-09 |
| MAI-Image-2.6 和 2.6-Flash | 在停用计划中标为正式发布，在模型页面中标为预览版 | 2027-05-01 |
| MAI-Image-2.7 和 2.7-Flash | 预览版 | 未列出 |

OpenAI 自有 API 的日期可能与 Azure 的日期不同。例如，OpenAI 的弃用页面列出 `gpt-image-2` ，其关闭日期为 2027 年 2 月 10 日，比上面的 Azure 日期更早。请务必查看你将使用的平台。我们也无法确认每个模型是否都向新用户开放，或是否需要注册；Microsoft 的 [受限访问页面](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) 说明，只有标记为受限访问的模型才需要注册。

### 文本转视频

模型也可以根据文本生成短视频。OpenAI 的 Sora 最为知名。OpenAI 的 [帮助文章](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (于 2026-12-11 查阅) 称，Sora 网页版和应用版已于 2026 年 4 月 26 日停止服务，Sora API 则于 2026 年 9 月 24 日停止服务。同一弃用页面列出了 `sora-2` ，且没有一对一的替代产品。然而，在同一天查阅的 Microsoft Learn 模型页面仍将 `sora-2` 描述为“预览版”，我们也无法核实其 Azure 停用日期。由于来源说法不一，本课不使用或推荐任何视频模型。

## 2023 年的图片

这三张图片于 2023 年 6 月使用 DALL·E 2 制作，该模型现已停用。它们展示了当时图像生成器的能力；如果想重做这个实验，请使用当前的模型。

![一位年轻男性文学教师手持书本的水彩特写肖像](../../../../../translated_images/zh-CN/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![一位年轻女性计算机科学教师与电脑的油画特写肖像](../../../../../translated_images/zh-CN/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![一位年长男性数学教师站在黑板前的油画肖像](../../../../../translated_images/zh-CN/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
2023 年 6 月，DALL·E 2 (已停用)。提示： <em>一位年轻男性文学教师手持书本的水彩特写肖像</em> | 2023 年 6 月，DALL·E 2 (已停用)。提示： <em>一位年轻女性计算机科学教师与电脑的油画特写肖像</em> | 2023 年 6 月，DALL·E 2 (已停用)。提示： <em>一位年长男性数学教师站在黑板前的油画特写肖像</em>

生成的图像可能反映训练数据中的偏见，也可能错误呈现人物和细节。请根据预期用途评估输出结果，告知他人图像由 AI 生成，并且不要将生成内容视为证据。

## 试用托管文本到图像模型

如果你想使用当前的托管模型生成和编辑图像，请参阅可选的 [MAI 图像模型实验](../../4-ComputerVision/X1-MAIVision/README.md)。该实验需要 Azure 帐户，每张图像都需要付费，并于 2026-12-11 在一个模型上进行了实时测试。

## 参考资料

* VQGAN 论文： [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP 论文： [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->