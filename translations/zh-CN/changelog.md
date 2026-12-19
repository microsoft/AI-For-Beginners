# 更新日志

此文件按时间倒序记录英语课程内容的重要变更。翻译由 [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator)自动完成，因此不在此处列出。若变更会被学习者注意到，请在最新日期下添加一行。 [AGENTS.md](./AGENTS.md) 说明了变更规则。

## 2026年12月12日

- **PyTorch Lightning 简介.** 该 [框架课程](./lessons/3-NeuralNetworks/05-Frameworks/README.md) 现在链接到一个 MNIST 实践笔记本，用于比较手动 PyTorch 训练循环与 Lightning，包括验证曲线、测试和检查点恢复。内容基于 @pravin-python 的贡献。
- **深度 Q 网络.** [第 22 课](./lessons/6-Other/22-DeepRL/README.md) 新增了一个基于 @pravin-python 贡献的 PyTorch CartPole DQN 笔记本。它使用 Gymnasium、回放记忆和目标网络，区分终止状态与时间限制，并报告带随机种子的训练结果和留出评估结果。

一次内容更新：将笔记本迁移到当前的库和模型、修正说明、修复链接，并添加用于确认笔记本是否实际运行过的工具。

### 模型和 AI 服务

- **DALL·E 已退役.** [多模态网络](./lessons/X-Extras/X1-MultiModal/README.md) 现在将 DALL·E 作为历史内容介绍，并说明取代它的图像模型。Pixray VQGAN+CLIP 库被标注为历史示例。
- **新增可选实验.** [使用 MAI 图像模型生成和编辑图像](./lessons/4-ComputerVision/X1-MAIVision/README.md) 是一个托管实验，需要付费。它于 2026-12-11 使用一个模型进行了实时测试 (生成和编辑)，其客户端不会跟随重定向。实时运行表明，该服务会要求客户端等待，并通过 `retry-after-ms` 标头告知，因此客户端现在会读取该标头；受限请求 (HTTP 429) 不再消耗图像额度。实验的状态说明列出了哪些内容经过和未经过实时运行测试。 [计算机视觉概览](./lessons/4-ComputerVision/README.md)、 [GAN 课程](./lessons/4-ComputerVision/10-GANs/README.md) 和多模态课程都链接到了该实验。
- **两个可选的 Foundry 实验.** [Foundry Local](./lessons/X-Extras/X2-FoundryLocal/README.md) 可在自己的计算机上运行小型语言模型，无需帐户或密钥，并且只有在你同意后才会下载内容。你可以对模型在 20 个带标签问题上的表现进行评分，并让它调用只读查询工具。 [云端的 Microsoft Foundry](./lessons/X-Extras/X3-Foundry/README.md) 需要 Azure 订阅，并且可能产生费用。它使用 Microsoft Entra ID 登录，而非密钥；会调用托管部署并创建一个临时提示代理。云端实验于 2026-12-11 使用一个模型进行了一次实时测试。其 README 列出了哪些内容经过和未经过运行测试，并记录该模型未通过课程的六个月生命周期检查，因此实验不会为你指定要部署的模型。
- **可选嵌入实验.** [使用本地模型比较嵌入](./lessons/X-Extras/X4-Embeddings/README.md) 可在自己的计算机上通过 Foundry Local 运行小型嵌入模型，无需帐户或密钥，并且只有在你同意后才会下载内容。它使用 20 个虚构的课程问题和 8 对句子，将该模型与普通词袋方法进行比较。在一台 Windows 11 笔记本电脑上的四次运行中，词袋方法的最近邻在 20 个问题中有 7 个标签正确，而嵌入模型有 15 个正确；README 解释了为什么这只是一次小规模实验，而非基准测试。 [第 14 课](./lessons/5-NLP/14-Embeddings/README.md) 和 [Foundry Local 实验](./lessons/X-Extras/X2-FoundryLocal/README.md) 都链接到了该实验。我们仅在 Windows 上使用 CPU 运行了实际模型；未在 macOS、Linux、GPU 或 NPU 上运行。
- **托管 Foundry 实验中的代理技能.** 该 [Microsoft Foundry 实验](./lessons/X-Extras/X3-Foundry/README.md) 有一个可选的第 5 部分。它在启用和不启用小型纯文本代理技能的情况下提出相同的问题，展示模型是否加载了该技能，并统计该技能带来的额外请求和令牌开销。离线审查器 `skill_review.py`会在发送任何请求之前检查技能文件夹。Agent Framework 会从学习者自己的磁盘读取技能，因此不会在 Foundry 项目中存储任何内容。Foundry 自己的服务端技能属于预览功能，因此实验不会使用它们。新增部分曾于 `--limit 5` (实时运行一次；启用和未启用技能时都答对了 5 题中的 4 题，且模型为 5 个问题中的 3 个加载了技能)；未运行完整的 20 题测试。清理步骤现在是第 9 步。
- **语言模型.** [第 20 课](./lessons/5-NLP/20-LangModels/README.md) 用未经验证的 GPT 声明替换了原有内容，并将 Write With Transformer 链接标注为较早的 GPT-2 演示。 [NLP 概览](./lessons/5-NLP/README.md) 不再将 GPT-3 作为示例介绍。
- **语言模型示例.** [GPT 笔记本](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb) 将无法遵循少样本提示的 2018 年模型 GPT-1 替换为开放模型 SmolLM2-360M。它以 float32 加载模型，因为 bfloat16 检查点在 CPU 上速度极慢。它说明了哪些调用会进行采样，哪些采用贪心策略；保存的输出来自一次完整运行，生成长度较短，且笔记本中明确注明了这些长度。
- **Transformers 课程.** [第 18 课](./lessons/5-NLP/18-Transformers/README.md) 删除了 OpenGPT3 的表述，并改用规范的 BERT 标识符。
- **命名实体识别.** 该 [实验](./lessons/5-NLP/19-NER/lab/README.md) 使用 BiomedBERT 模型名称，并修正了示例代码。
- **历史标注.** 在 [目标检测](./lessons/4-ComputerVision/11-ObjectDetection/README.md) 中的旧 YOLO 和 RetinaNet Keras 仓库现已标注为历史内容。 [深度强化学习](./lessons/6-Other/22-DeepRL/README.md) 修正了 AlphaZero 的表述，并删除了已退役的 Project Bonsai 链接。 [图像分类示例](./examples/03-image-classifier.ipynb) 不再称 MobileNetV2 为最先进模型。
- **模型生命周期检查.** [etc/model-preflight](./etc/model-preflight/README.md) 新增了两项检查，并通过带日期的证据记录托管模型或 Foundry Local 别名是否可在课程中使用。

### 不再能运行的代码

- **PyTorch NER 贡献.** [第 19 课](./lessons/5-NLP/19-NER/README.md) 新增了 @pravin-python 的 Transformer 微调笔记本，与 TensorFlow LSTM 示例并列；其中包含固定版本的课程依赖、不可变的模型和数据集修订版本，以及实体级评估。笔记本和课程对孤立 `I-` 标签的解码方式保持一致； `seqeval`针对孤立标签和实体类型变更编写了专门测试。开放权重模型的生命周期日期仍明确标记为未经验证。
- **训练自己的嵌入.** [第 15 课](./lessons/5-NLP/15-LanguageModeling/README.md#training-word2vec-and-fasttext-with-gensim) 新增了 @pravin-python 使用 Gensim 编写的 Word2Vec 和 FastText 笔记本，并与当前课程辅助工具协调一致。它包含独立的 Python 3.11/3.12 环境，并检查空白文章或仅含未知词的文章是否会生成空嵌入词袋，而不是无关单词。
- **计算机视觉.** 以下笔记本： [迁移学习](./lessons/4-ComputerVision/08-TransferLearning/README.md), [自编码器](./lessons/4-ComputerVision/09-Autoencoders/README.md), [风格迁移](./lessons/4-ComputerVision/10-GANs/README.md) 以及 [分割](./lessons/4-ComputerVision/12-Segmentation/README.md) 均使用当前的 TorchVision 和 Keras API。
- **分割.** 第 [12 课](./lessons/4-ComputerVision/12-Segmentation/README.md) 中的 PyTorch 笔记本不再生成全为前景的掩码。
- **自然语言处理.** 共享的 `torchnlp.py` 第 14、16、17 和 18 课中的辅助工具，以及以下笔记本： [嵌入](./lessons/5-NLP/14-Embeddings/README.md), [RNN](./lessons/5-NLP/16-RNN/README.md), [Transformer](./lessons/5-NLP/18-Transformers/README.md) 和 [命名实体识别](./lessons/5-NLP/19-NER/README.md) 修正了 BERT 输入、未知词元处理和 NER 评估。
- **不依赖 torchtext 的第 13 课.** [文本表示](./lessons/5-NLP/13-TextRep/README.md) 使用标准库辅助工具加载 AG News 并构建词汇表 `nlpdata.py`，因为 torchtext 已不再维护。下载内容会进行哈希校验，下载的数据会被 Git 忽略，且该辅助工具有离线测试。这是一个原型。
- **Gymnasium.** CartPole 笔记本和 [第 22 课](./lessons/6-Other/22-DeepRL/README.md) 中的 MountainCar 实验 `gym` 从旧的 `Qbest = Q` 包迁移到了 Gymnasium。PyTorch CartPole 笔记本设置了随机种子，以便复现结果。Q-learning 笔记本保留了最佳 Q 表的实际副本：
- **概念图.** 该 [ConceptNet 笔记本](./lessons/2-Symbolic/MSConceptGraph.ipynb) 会显示请求失败，而不是将其隐藏。
- **用于 NLP 的 TensorFlow 笔记本.** 以下 TensorFlow 笔记本： [文本表示](./lessons/5-NLP/13-TextRep/README.md), [语言建模](./lessons/5-NLP/15-LanguageModeling/README.md), [RNN](./lessons/5-NLP/16-RNN/README.md) 以及 [文本生成](./lessons/5-NLP/17-GenerativeNetworks/README.md) 都使用 Keras 3 `TextVectorization`。嵌入笔记本迁移到 Gensim 4 和 Keras 3；命名实体识别笔记本会重新加载其数据集；Transformer 笔记本删除了 Keras 3 无法运行的 BERT 单元。
- **删除从零实现的笔记本.** `lessons/6-Other/22-DeepRL/tmp.ipynb` 已删除。没有任何内容链接到它；它导入了旧的 `gym` 包，并使用了一个 Keras 优化器参数 (`lr`) 而 Keras 3 不接受该参数。

### 说明修正

- [简介](./lessons/1-Intro/README.md)：更新了语音助手示例。
- [符号式 AI](./lessons/2-Symbolic/README.md), [你自己的框架](./lessons/3-NeuralNetworks/04-OwnFramework/README.md), [PyTorch 和 Keras](./lessons/3-NeuralNetworks/05-Frameworks/README.md) 以及 [AI 伦理](./lessons/7-Ethics/README.md)：修正了说明。
- [遗传算法](./lessons/6-Other/21-GeneticAlgorithms/README.md)：描述不再承诺得到最优解。
- 伦理课程的测验后问题不再指出歧视只有单一原因。此项修改以及以下两处测验错字修正都位于英语测验源文件中， `etc/quiz-src/questions-en.txt`。测验应用加载的英语测验数据 (来自 `etc/quiz-app/src/assets/translations/en`第 9、18 和 24 课所在的文件夹；该文件夹保存英语源文件，并非翻译内容) 会根据该源文件使用 `etc/quiz-src/qzmkjson.py`重新生成，且所有 25 个文件的生成结果都与仓库一致。我们没有构建或运行测验应用。
- [CNN 架构](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md)：修正了 ResNet 变体名称和模块数量。
- [迁移学习](./lessons/4-ComputerVision/08-TransferLearning/README.md)：模型建议如实说明了各模型的适用场景，宠物品种数量已修正，TensorFlow 笔记本中关于验证集与测试集的表述也已修正。
- [分割](./lessons/4-ComputerVision/12-Segmentation/README.md)：明确标识了 PH2 数据集，并解释了评分结果。
- 嵌入笔记本：正确描述了 GloVe，修正了 Word2Vec 与 GloVe 混淆的问题，并明确标注仅在训练数据上测得的准确率。
- 恢复了 PyTorch Transformer 笔记本中关于 BERT 输入和训练的说明；NER 笔记本则向初学者解释了留出评估。
- [自编码器](./lessons/4-ComputerVision/09-Autoencoders/README.md)：PyTorch 笔记本中的对抗自编码器从未训练判别器，因为其前向传播跳过了最后一层，且更新步骤使用了解码器的优化器。现已修复并能够训练。变分自编码器使用损失函数所假设的标准差 `exp(0.5 * z_log)` 进行采样；去噪器会为每个批次生成新的噪声； `vae.png` 图表现已添加替代文本。
- [你自己的框架](./lessons/3-NeuralNetworks/04-OwnFramework/README.md)：笔记本不再反向描述 0-1 损失。该损失用于统计错误次数，现在公式、代码和图表彼此一致。
- PyTorch 嵌入笔记本确实会将 word2vec 向量复制到嵌入矩阵中 (对某一行的 `.data` 进行赋值并没有任何效果)，而 CBoW 笔记本也不再交换训练集和测试集。
- [风格迁移](./lessons/4-ComputerVision/10-GANs/README.md)：第一个笔记本中的图像下载现在可在 Windows 上正常工作，并且不会再覆盖仓库中的图像；该笔记本会在 `preprocess_input`之前将图像转换为 float32，因为 uint8 值会发生回绕。第二个使用 TensorFlow 1 图代码的笔记本已改写为适用于 Keras 3。
- 修复了 8 个笔记本中的 15 处拼写错误、英文测验源文件中的 2 处错误、测验应用 README 中的测验数量，以及 README 表格和测验说明中的 6 处小错误。

### 无障碍

- 中的图表 [自然语言处理](./lessons/5-NLP/18-Transformers/README.md) 和 [分割](./lessons/4-ComputerVision/12-Segmentation/README.md) 课程现已添加屏幕阅读器用户可用的描述。
- 中的笔记本链接 [符号 AI 课程](./lessons/2-Symbolic/README.md) 使用了描述性链接文本。

### 链接

- 修复了以下课程中指向 PyTorch Lightning、Microsoft Concept Graph 和一篇 arXiv 论文的失效链接： [多智能体课程](./lessons/6-Other/23-MultiagentSystems/README.md)。修复了框架课程中的 Dropout 锚点。通过 DOI 链接到 PH2 论文。为伦理测验链接添加了尾部斜杠。
- 修复了根目录 README、思维导图和若干课程页面中的其他失效链接和已迁移链接。

### 安装与环境

- 将隔离的第 15 课 Gensim 环境更新为 Gensim 4.4.0、Matplotlib 3.11.2 和 scikit-learn 1.9.1。固定 SciPy 1.17.1，该版本支持课程在 Python 3.11 和 3.12 上使用 NumPy 1.26.4。
- 使 TensorFlow 和 TensorBoard 2.21 与 TensorFlow Text 2.21.1 及 TensorFlow Datasets 4.9.10 保持一致。一起更新 imageio 和 scikit-image，并补上缺失的 TensorFlow Datasets 前置依赖。保留 NumPy 1.26 和 SciPy 1.13：固定 Keras 3.15，因为 Keras 3.16 在 NumPy 1.26 下保存权重时会失败；同时固定 PyArrow 25。移除未使用的 TensorFlow Hub 依赖，因为它在当前 setuptools 下导入失败。添加离线检查，覆盖数据集准备、训练、模型保存和加载、TensorBoard 事件、图像缩放及 Parquet 文件。
- 在课程、开发容器和 Binder 的依赖要求中，将 Gensim 更新到 4.4.0，并同步更新 smart-open 到 10.0.3。保留现有的 NumPy、SciPy 和 TensorFlow 版本。添加离线检查，用于训练一个小型 Word2Vec 模型以及读写压缩词向量；完整的预训练嵌入笔记本仍需单独验证。
- 移除了未使用的旧版 `.devcontainer/Dockerfile`，它安装软件包时不会检查制品哈希值。当前开发容器仍使用由 `.devcontainer/devcontainer.json`选择的镜像和 conda 环境；其设置未作更改。MAI 图像实验室的离线模拟服务器现在会对响应头中的控制字符进行编码，并添加了针对重定向标头的回归测试。
- 已更新 [设置](./lessons/0-course-setup/setup.md) 和 [运行方法](./lessons/0-course-setup/how-to-run.md) 指南。现在明确说明了受支持的 Python 版本：Python 3.11 或 3.12，正如 [troubleshoot.md](./troubleshoot.md) 中所解释的那样。
- `requirements.txt`, `.devcontainer/requirements.txt` 并 `binder/requirements.txt` 添加 Gymnasium 和 PyTorch Lightning，并修正 Binder 的 Keras 版本固定。
- 根目录和开发容器的依赖要求现在固定 `transformers` 5.26.0 和 `tokenizers` 0.23.3，且这三个文件都不再列出旧的 `gym` 软件包，因为没有课程会导入它 (课程使用的是 Gymnasium)。我们在新的 Python 3.12 环境中安装了较早版本的根目录依赖文件，其中仍列有 `gym`， (TensorFlow 2.17.0、Keras 3.16.0): `pip check` 安装过程顺利，两个 TensorFlow 笔记本完整运行，另外四个笔记本的前六个单元也运行成功。我们尚未安装目前的最终依赖文件；解析器检查显示，只有 `promise`（pip 会从源代码构建）在 Python 3.12 上没有 wheel。其他 TensorFlow 笔记本未在此环境中运行。调用 `tfds.load` 的六个自然语言处理笔记本需要改用 `lessons/5-NLP/requirements-tf.txt` ；对于固定版本的 TensorFlow 2.17，pip 会选择 `protobuf` 4.25.9 和 `tensorflow-metadata` 1.21.0，而使用这两个版本时 `import tensorflow_datasets` 会失败 (我们在未安装 TensorFlow 的情况下复现了此问题； [troubleshoot.md](./troubleshoot.md) 中列出了错误文本).
- 几乎为空的占位软件包 `huggingface==0.0.1` 不再出现在根目录、开发容器、Binder 和 TensorFlow 自然语言处理依赖文件的版本固定列表中。它没有声明任何依赖，也没有课程会导入它：课程使用的是 `transformers` 和 `tokenizers`.
- README 说明了如何在本地模型和托管模型路线之间进行选择；运行方法页面则介绍了可选的语言模型扩展依赖。
- 根目录中的环境文件 (`environment.yml` 、 `.devcontainer` 和 `binder`) 开发容器镜像不再安装 torchtext 和 torchdata。没有课程会导入它们，而且 torchtext 的最后一个版本是为 PyTorch 2.3.0 构建的，因此保留它会阻碍 PyTorch 更新。
- `environment.yml` (根目录中的 `.devcontainer`) 现在固定使用 Python 3.12，而不再留空版本。对于 Python 3.13 或更高版本，pip 解析器找不到固定版本的 TensorFlow、Gensim 和 pandas 对应的 wheel。Binder 保留 Python 3.11，这是 repo2docker 支持最好的版本；并且 `tensorflow-text` 在 2026 年 12 月的解析器检查中，2.17.0 可在 3.11 上解析成功，但在 3.12 上不行。 [运行方法](./lessons/0-course-setup/how-to-run.md) 对此作了说明。这些版本固定仅通过 pip 解析器进行了检查：进行此更改的机器未安装 conda 或 Docker，因此没有构建 conda 环境、开发容器或 Binder 镜像。
- 开发容器以其 Python 3.12 conda 环境命名，其默认解释器现在指向 `/opt/conda/envs/ai4beg/bin/python`，conda 通常会在此处创建 `ai4beg` 环境。该路径尚未验证，因为没有构建开发容器。
- `binder/postBuild.sh` 已删除。repo2docker 会运行名为 `postBuild`的文件，因此 Binder 从未运行此脚本；而脚本中唯一的一行 `conda update -n base -c conda-forge conda`也没有 `-y` 。
- `lessons/5-NLP/requirements-pytorch.txt` 用笔记本实际导入的依赖替换了原有版本固定项，并且 `lessons/5-NLP/requirements-tf.txt` 升级到 TensorFlow 2.21 和 Keras 3。TensorFlow 依赖文件不再列出 `transformers`，因为 Transformers v5 移除了其 TensorFlow 后端，而且没有 TensorFlow 笔记本会导入它。文件还添加了 `importlib_resources`，它 `tensorflow-datasets` 会被导入，但仅针对低于 3.9 的 Python 版本声明；没有它时 `tfds.load` 在全新安装中会失败。

### 测试与验证证据

- [etc/notebook-tests](./etc/notebook-tests/README.md) 添加了一个测试框架，可在全新内核中运行笔记本，并将已执行的副本和 JSON 报告保存在检出目录之外。它还包含针对自然语言处理辅助函数和 NER 评估的回归测试。
- [etc/compat-check](./etc/compat-check/README.md) 是一个可选的检查工具。它会询问 pip 解析器，在 Python 3.11 至 3.15 上，Windows 和 Linux 是否能从 wheel 安装每个依赖文件中的软件包，并且不会安装任何内容。它附带已记录的结果，因此测试可离线运行；还附带一个草拟的 CI 工作流，该工作流保存在 `.github` 之外，且未启用。
- MAI、Foundry Local、托管版 Foundry 和嵌入实验室都各自提供离线测试。托管实验室的 README 说明了哪些部分已针对真实服务运行，哪些尚未运行。
- 我们在 Windows 上使用多个 Python 版本运行了离线测试。compat-check 测试 (87) 和模型预检测试 (172) 在 Python 3.10 至 3.15 上均通过；Foundry Local 实验室的测试 (62) 在 3.11 至 3.15 上通过。Foundry Local SDK 2.4.1 也可在 3.14 上安装并导入。托管版 Foundry 实验室的测试 (275) 在 3.11、3.12、3.13 和 3.14 上通过；在 3.15 上，其脚本按设计会停止并显示版本消息。嵌入实验室的测试 (70) 在 3.11 至 3.15 上通过，MAI 实验室的测试 (22) 在 3.11 至 3.14 上通过。笔记本测试框架的测试 (18) 以及自然语言处理辅助函数测试 (18 项，其中 1 项跳过) 在 3.14 和 3.15 上通过。
- 我们将 `lessons/5-NLP/requirements-pytorch.txt` 和 `lessons/5-NLP/requirements-tf.txt` 安装到了新的 Python 3.13 环境中 (`pip check` 安装过程顺利) ，并让七个 PyTorch 笔记本和六个 TensorFlow Datasets 笔记本运行了各自前六个代码单元。这些是冒烟测试，并非完整运行。此检查发现 TensorFlow 文件中缺少 `importlib_resources` 这一行。

### 文档

- [AGENTS.md](./AGENTS.md) 已重写。现在其中规定了翻译规则 (不得手动编辑)、模型规则 (不得使用已弃用模型，最好保证至少六个月的可用期，并进行替换和重新验证) 以及证据要求。
- [CONTRIBUTING.md](./CONTRIBUTING.md) 已按照相同规则重写，并加入了拉取请求检查清单。 [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md), [SUPPORT.md](./SUPPORT.md) 和本更新日志都是根目录下新增的文件，现在还添加了一个 [拉取请求模板](./.github/PULL_REQUEST_TEMPLATE.md).
- 现在可通过以下项目提交翻译反馈： [Co-op Translator 问题跟踪](https://github.com/Azure/co-op-translator/issues/new/choose). [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md) 解释了原因，仓库内的翻译表单也已替换为指向该项目的链接。
- [study_guide.md](./study_guide.md) 是新增文件。它帮助学习者选择学习路径、规划每节课所需时间，并判断何时可以进入下一阶段；README 中也添加了指向它的链接。
- [troubleshoot.md](./troubleshoot.md) 不再让学习者前往 Microsoft 已停用的 Azure Notebooks，而是推荐使用 Azure Machine Learning 中的笔记本。它还新增了一条说明，介绍一个似乎卡在卷积步骤上的 TensorFlow 笔记本、可尝试的一项设置，以及我们的测量结果。

### 致谢

- 本次更新包含了两项此前以拉取请求形式提交的贡献，作者信息已列在提交记录中：@SoulmatelynchVFX 修复了 [思维导图](./etc/Mindmap.md) ([#785](https://github.com/microsoft/AI-For-Beginners/pull/785)) 中的过拟合条目，@crispyaus 修正了 [自编码器](./lessons/4-ComputerVision/09-Autoencoders/README.md) 和 [语言模型](./lessons/5-NLP/20-LangModels/README.md) 课程中的拼写错误 ([#783](https://github.com/microsoft/AI-For-Beginners/pull/783))。@Lanqiao-Luca 的 [#788](https://github.com/microsoft/AI-For-Beginners/pull/788)恢复了课程和伦理测验链接，与本次更新中已包含的修复有所重叠。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->