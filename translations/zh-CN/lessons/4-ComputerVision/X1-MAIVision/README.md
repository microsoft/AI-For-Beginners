# 可选：使用 MAI 图像模型生成和编辑图像

> **状态：已在一个模型上进行实时测试，但存在限制.** 在 2026-12-11，我们对 `generate` 和 `edit` 操作、Microsoft Entra ID 登录、尺寸检查、图像预算，以及部署名称错误和请求过多时的错误消息 (429) 进行了测试，测试使用的是一个 MAI 图像模型的私有测试部署。API 密钥登录、内容筛选器错误、重定向、JPEG 和多图像编辑，以及超过 1,048,576 像素的尺寸 <strong>未</strong> 进行实时测试 (其中只有部分内容通过本地模拟服务器进行了测试)。该测试模型将于 2027-05-01 退役，因此不符合本课程的六个月规则；本实验未指定默认模型，也不推荐任何模型。请参阅 [开始之前](#before-you-start).

这是一个 <strong>可选的</strong> 托管实验。其余视觉课程都在你自己的计算机上运行。本实验会调用云端模型，因此需要 Azure 帐户和已部署的模型，并且每生成一张图像都要付费。

## 你将学到什么

- 如何让图像模型根据文本 <strong>生成</strong> 图片。
- 如何让它 <strong>编辑</strong> 你提供的图片。
- 如何通过内置图像预算控制实验规模和成本。
- 如何负责任地使用生成的图像。

## MAI 图像模型的能力与局限

MAI 图像模型接受 **文本和图像作为输入，并生成图像作为输出**. 它们可以生成和编辑图片。

它们 <strong>不能</strong> 查看图片并告诉你其中有什么。根据我们在 2026-12-11 查阅的 Microsoft Learn 页面，没有 MAI 模型能执行图像分类、对象检测或分割。这就是为什么本节中的分类、检测和分割课程保持原样。了解这些模型的工作原理正是这些课程的重点。

## 开始之前

### 先检查模型生命周期

模型的可用性变化很快。在 **2026-12-11** 我们发现了以下信息：

| 模型系列 | Microsoft Learn 上的信息 |
|---|---|
| MAI-Image-2.5、2.5-Flash、2.5-Pro | 预览版， **于 2026-11-24 退役** |
| MAI-Image-2.6、2.6-Flash | 在 [退役计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 中列为正式发布，退役日期为 **2027-05-01**. 而 [模型页面](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) 将它们称为预览版。Learn 页面在这方面自相矛盾。 |
| MAI-Image-2.7、2.7-Flash | 预览版。退役计划中尚无相关条目。 |

因此 **撰写本课程时，没有任何 MAI 图像模型既已正式发布，又能确保距离退役日期足够久** 。请打开退役计划，选择仍可用的模型，并在本课程提到 `<your-deployment-name>`的地方使用该模型的部署名称。退役计划才是准确信息来源，而不是本表。

### 费用

每张图像都要付费。我们无法读取当前价格，因为 (Azure 定价页面通过脚本加载价格数据)。开始之前，请查看 [Azure 定价页面](https://azure.microsoft.com/pricing/) 。Microsoft 提供的一个示例列出 $MAI-Image-2.5 每张图像收费 0.05 美元，但该模型已经退役，因此不要依赖这个价格。

笔记本使用 **5 张图像** 并在达到 **10**. 时停止。只有在了解费用的情况下才更改预算。

### 速率限制

新帐户可能会遇到较低的限制。Learn 列出的限制为：2.6 模型的第 1 层每分钟 6 个请求，2.5 模型每分钟 2 个请求；第 0 层 (免费) 限制为 0。如果你遇到“请求过多”错误 (HTTP 429，代码 `RateLimitReached`)，请等待服务在 `retry-after-ms` 标头 (中指明的时间（消息会以秒为单位显示）) 然后重试。容量非常小的部署经常会返回此错误，即使只是连续发送单个请求也是如此。代码不会自动重试，这是有意为之，这样你就不会为隐藏的重试付费。429 错误不会生成图像，因此不计入图像预算。

实时测试中还观察到另外两件事：部署名称错误会返回 HTTP 404，代码为 `DeploymentNotFound`；编辑操作返回的 PNG 尺寸不一定与输入图像相同 (例如，768 x 768 的输入图像返回后变成了 1024 x 1024)，因此要读取结果的尺寸，而不要想当然。

### 你需要准备什么

- Azure 订阅和 Microsoft Foundry 资源。
- 已部署的 MAI 图像模型。部署模型需要 Cognitive Services Contributor 等角色。
- 调用模型的权限。我们无法确定 Entra ID 所需的数据平面角色，因此请咨询资源所有者。
- Python 3 (离线测试使用的是 3.13).

## 设置

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

设置以下环境变量。笔记本会读取这些变量，但绝不会打印它们。

| 变量 | 含义 |
|---|---|
| `MAI_ENDPOINT` | 你的资源地址，例如 `https://<resource>.services.ai.azure.com` (末尾不带路径) |
| `MAI_IMAGE_DEPLOYMENT` | 你为部署指定的名称。没有默认值。 |
| `MAI_API_KEY` | 可选。如果未设置，代码会改用 Microsoft Entra ID 登录。 |

**优先使用 Entra ID.** 它使用你自己的登录信息 (例如，在执行 `az login`) 之后，而且无需担心泄露机密。只有在确有需要时才使用密钥，并将其保存在环境变量中；切勿将其粘贴到笔记本或提交到代码库。

## 运行实验

打开 [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) 并逐个运行单元格。它将：

1. 连接并在发送任何内容之前检查设置。
2. 生成一张马克杯的图像。
3. 编辑该图像。
4. 使用 Pillow 绘制草图，并将其转换成图片。
5. 比较模糊提示与具体提示。
6. 显示剩余预算。

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) 是一个便于阅读的小型客户端。它会在 <strong>发送</strong> 之前检查图像尺寸：默认情况下，每边至少为 768 像素，总像素数最多为 1,048,576 (这是文档中最严格的限制，因此适用于所有模型)。有些模型允许更大的尺寸；MAI Image 2.7 模型卡给出的上限是 4,194,304。如果你的模型允许，可以传入更大的 `Limits` 。

若要运行离线测试 (无需 Azure):

```bash
python -m unittest discover -s tests -v
```

## 负责任地使用图像

即使有 Microsoft 的安全筛选器，图像模型仍可能生成有害或不公平的图片。Learn 将暴力、色情内容、公众人物和商标列为风险领域。

- <strong>不要</strong> 未经同意生成或编辑真实人物的图片，也不要模仿他人。
- <strong>不要</strong> 编辑儿童的照片。默认情况下会拦截对未成年人的照片进行写实风格编辑。
- <strong>不要</strong> 在提示词或输入图像中使用敏感个人数据。
- 生成的人物可能反映训练数据中的偏见。请查看整组图像，而不只看一张。
- **注明图像由 AI 生成** 并在分享时说明。我们在阅读的文章中没有找到有关内置来源信息或水印元数据的说明，因此不要假设文件本身会标明这一点。

如果请求被筛选器拦截，代码会引发 `MAIContentFilterError`。实际错误格式尚未记录，因此代码会检查错误消息来识别此类错误。这只是尽可能做出的判断。

## 延伸阅读

- [在 Microsoft Foundry 中部署和使用 MAI 图像模型](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [模型退役计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Microsoft AI 示例](https://github.com/microsoft-foundry/microsoft-ai-samples) (查找 `mai-image` 文件夹)
- 相关课程： [生成对抗网络](../10-GANs/README.md) 和 [多模态网络](../../X-Extras/X1-MultiModal/README.md)

## 作业

完成 [作业](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->