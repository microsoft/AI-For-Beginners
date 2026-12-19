# 使用本地模型比较嵌入

欢迎! 这项可选扩展内容与 [课时 14：嵌入](../../5-NLP/14-Embeddings/README.md)。它让你可以尝试一个 <strong>嵌入模型</strong> (（一种将句子转换为数字列表的模型）) 在自己的电脑上使用 Foundry Local。必需流程无需账户、密钥或付费，并且只有在你同意后才会下载模型。

你将比较两种衡量两个句子相似程度的方法。第一种是简单的 <strong>词袋</strong> 只统计共有的词。第二种是真正的嵌入模型。两种方法都在相同的 20 个虚构课程支持问题上评分，这样你就能亲自看看它们各自在哪些地方表现不佳。

其他课程都不依赖本课，因此你可以现在跳过，之后随时回来学习。

## 你将学到什么

* 如何使用本地嵌入模型将文本转换为向量，以及由 1024 个数字组成的向量是什么样的
* 如何用 <strong>余弦相似度</strong>
* 衡量两段文本的相似度
* 如何用几行 Python 构建词袋基线，以便与嵌入模型进行比较 **最近邻、留一法**, 为方法评分，以及为什么分数需要有 <em>分母</em> (“20 个中有 15 个”，而不是一个单独的百分比)
* 如何手动分析一个错误答案，并判断错误出在方法、标签还是数据上

## 术语简介

| 词语 | 此处的含义 |
|---|---|
| 嵌入 | 模型生成的数字列表，用来表示文本的含义 |
| 向量 | 任意数字列表；此处嵌入由 1024 个数字组成，词袋则由 232 个词频组成 |
| 余弦相似度 | 一个介于 -1 和 1 之间的数值，用于表示两个向量的方向有多一致；数值越高，表示越相似 |
| 词袋 | 统计每个词出现的频率，并忽略词序 |
| 最近邻 | 最相似的 <em>其他</em> 项目 |
| 留一法 | 将每个问题与其他 19 个问题进行比较，绝不与其自身比较 |
| 标准标签 | 在任何方法看到问题之前，我们就确定为正确的答案 |
| 分母 | 分数的总计数：在“20 个中有 15 个”中，分母是 20 |
| 别名 | Foundry Local 目录中模型的短名称 |

## 开始之前

| 所需内容 | 详情 |
|---|---|
| Python | 3.11 至 3.14，这是固定版本的 SDK 声明支持的范围 |
| 磁盘空间 | Python 包约需 300 MB，另需 495 MB 下载模型 (在我们的运行中，它在磁盘上占用了 511 MB) |
| 内存 | 在我们的运行中，脚本峰值内存使用量约为 1.6 GB (1556 MB) |
| 时间 | 请预留几分钟。在我们的运行中，使用 CPU 为 36 个句子生成嵌入耗时 32 到 53 秒；模型已下载的情况下，整个脚本耗时 37 到 58 秒 |
| 账户、密钥或付费 | 均不需要 |
| 测试环境 | 一台搭载 Windows 11 x64 的笔记本电脑，模型在 CPU 上运行 (参见“平台差异”) |

如果你还没有为课程配置 Python，请从这里开始： [如何运行代码](../../0-course-setup/how-to-run.md).

## 安装

在此文件夹中打开终端 (`lessons/X-Extras/X4-Embeddings`) 并创建一个 <strong>虚拟环境</strong>, 用于存放软件包的私有文件夹。

在 Windows 上 (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

在 macOS 或 Linux 上 (我们只测试了 Windows 命令):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` 仅包含一行： `foundry-local-sdk==2.4.1; python_version < "3.15"`。 `==` 有意固定到一个版本：这是我们测试过的版本，而且 [课时 X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) 解释了为什么更新的版本不一定更好。我们没有在 SDK 2.5.0 上尝试此实验。标记 `python_version < "3.15"` 会阻止 pip 在 SDK 不支持的 Python 版本上运行，随后脚本会停止并显示清楚的提示。这个软件包是 `foundry-local-sdk`；名为 `foundry-local` 的软件包则是另一种东西。

## 下载前先了解情况

模型是一个大文件，因此本实验绝不会在你不知情的情况下下载它。首先，查看你的目录中有哪些模型 (此操作不会下载任何内容):

```powershell
python 01_compare_embeddings.py --list
```

*示例运行环境：2026-12-12，Windows 11 x64 笔记本电脑，Python 3.13.14，SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

使用较小的那个。8b 模型大十倍以上，而且我们没有运行它。特意不提供默认别名：由你选择模型。

然后使用别名运行脚本。如果模型不存在且你未同意下载，脚本会打印相关信息，说明没有下载任何内容，然后以退出代码 2 停止：

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

如要同意，请添加标志。下载只会进行一次：

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### 关于课程模型检查的说明

课程提供了一个 [模型预检](../../../etc/model-preflight/README.md) 会在课程使用模型之前对其进行检查。对于 `qwen3-embedding-0.6b` 它接受了目录中的模型信息 (CPU 变体，495 MB， `apache-2.0`公开来源)，但其实时探测只会测试聊天模型或工具调用模型。它无法探测嵌入模型，而且绝不会下载模型。因此，本实验的实时检查就是实验本身：如果模型的任务不是 `embeddings` 或其许可证不是 `apache-2.0` 或 `mit`，此脚本就会拒绝该模型；我们已用真实模型运行过一次 (参见“我们测试了什么”).

## 步骤 1：先预测

打开 `support_questions.json`。其中有 20 个虚构问题，每个问题都有一个标准标签： `setup`, `notebook`, `concept`, `ethics` 或 `other`。例如，“过拟合和欠拟合有什么区别？”的标签是 `concept`.

在运行任何内容之前，先写下你的猜测：20 个问题中，有多少个问题的最近邻与其 <em>相同</em> 标签相同？分别猜猜词袋和嵌入模型的结果。然后运行实验并进行比较。

## 步骤 2：运行

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

脚本按以下顺序执行五项操作：

1. 打印模型信息并进行检查；
2. 一次请求中为 20 个问题和来自 `pairs.json` 的 16 个句子生成嵌入，并打印形状和耗时；
3. 为相同文本构建词袋向量 (词汇表包含 232 个词);
4. 使用每种方法为每个问题找出与其最相似的 <em>其他</em> 问题，并检查标准标签；
5. 打印每种方法的分数、配对表和需要复查的问题。

实用选项： `--limit 10` 仅使用前 10 个问题 (此时分数以 10 为总数)，并且 `--results-json out.json` 保存分数和耗时，不保存向量。

*运行示例 (摘录)，Windows 11 x64 笔记本电脑，CPU，Python 3.13.14，SDK 2.4.1， `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

在同一台电脑上运行四次，两种方法的分数都相同 (20 个中有 7 个，以及 20 个中有 15 个)；只有耗时有所不同。这只是 <strong>一个</strong> 小实验：参见“诚实说明局限”。

## 步骤 3：含义相同还是词语相同？

`pairs.json` 包含 8 对虚构句子。其中四对含义相同，但共有词语很少 (`same_meaning`)；另四对共有词语，但含义不同 (`shared_words`)。脚本会打印两种方法对每对句子计算出的余弦相似度：

| 配对 | 类别 | 词袋 | 嵌入 |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

对于这四对 `same_meaning` 句子，嵌入模型每次给出的数值都高于词袋。对于 p05 和 p06，词袋给出的数值更高，尽管它们的含义不同。请仔细看看 p07 和 p08：嵌入模型给 p07 的评分是 0.964；对于一对被我们标记为 <em>含义</em> 不相同的句子来说，这个分数很高。这是值得分析而不是掩盖的结果：打开 `pairs.json` 并判断问题出在这对句子、我们的标签还是模型上。还要注意，不同模型的余弦值采用不同的尺度，因此一个模型的 0.6 并不等同于另一个模型的 0.6。

## 步骤 4：手动分析一个错误

在我们的运行中，嵌入方法出现了 5 个错误：q03↔q04、q06、q08 和 q10。例如，q03 (“过拟合和欠拟合有什么区别？”，标准标签 `concept`) 的最近邻是 q04 (“训练集对某些群体代表不足会如何导致不公平的结果？”，标准标签 `ethics`) ，余弦相似度为 0.581；而 q04 的最近邻也指向 q03。两者都是关于模型如何从数据中学习的问题，因此读者可能会对标签有不同看法。

挑选一个你自己的错误，并思考三个问题：是 <em>模型</em> 错了，还是 <em>标签</em> 有争议，或者 <em>数据</em> 太少，导致方法找不到更合适的邻居？每个问题写一句话。只有第一种情况才是模型错误。

## 如何阅读输出

* **分数是以某个总数为分母的计数.** “20 个中有 15 个”表示 20 个问题中，有 15 个问题的最近邻与其标签相同。
* **每一 `ERR` 行** 都会显示问题、它的最近邻以及余弦值。检查最近邻的标准标签。
* **脚本会特意以一条警告结束:** 这只是在一个很小的数据集上运行了一次，并不能说明哪种方法更好。

## 练习

1. **更改词汇表.** 在 `embedding_tools.py`中，找到 `tokenize` 并让它剔除这些词 `the`, `a`, `is`, `how` 和 `i`。运行离线测试，然后运行实验。词袋的分数有变化吗？报告分数及其分母。
2. **编写一对新句子.** 在 `pairs.json` 中添加第九对句子；你认为词袋会判断错误，而嵌入模型会判断正确。运行实验。你的预测正确吗？
3. **修改标签.** 将 `support_questions.json` 复制到新文件，修改一个你认为有争议的标准标签，然后使用 `--questions your-file.json`运行。分数如何变化？这说明了以 20 个项目为基础的分数有什么特点？
4. **使用 `--limit`.** 运行时使用 `--limit 10`。为什么以 10 为总数的分数不能与以 20 为总数的分数进行比较？
5. **试试另一个模型.** 如果磁盘空间足够（5773 MB），请运行 `--list` 然后使用 `--consent-download`运行 8b 别名。比较错误的 <em>类型</em> 。绝不要比较来自不同模型的向量。

## 诚实说明局限

* **20 个问题作为基准测试少得远远不够.** 正确答案每多一个或少一个，分数就会变化 5 个百分点。这些问题和标签都是由同一批作者编写的。
* **一次运行无法证明哪种方法更好.** 结果只适用于这个模型、这组数据和这台电脑。
* **这里的词袋是最简单的基线.** 更好的基线 (例如，对低频词赋予更高权重的基线) 可能表现更好，但我们没有测试。
* <strong>不同模型的向量不能相互比较</strong> 因为其中的数字代表不同的含义。
* **仅使用虚构数据.** 除非你有权这样做，否则不要将真实学习者的消息或任何机密内容粘贴到模型中。提示词会保留在你的计算机上，因为此脚本不会通过网络调用来嵌入文本。下载模型需要联网，SDK 也可能仍会为其自身组件连接网络。我们没有检查网络流量。
* **检查许可证.** 此实验仅接受元数据中注明 `apache-2.0` 或 `mit`的模型。元数据是发布者的声明。

## 成本与安全

| 项目 | 预期情况 |
|---|---|
| 费用 | 无。无需账户、密钥或托管服务 |
| 下载 | 一次，约 495 MB，用于 `qwen3-embedding-0.6b` (在我们的运行中，磁盘上约占 511 MB) |
| 内存 | 在我们的运行中，峰值约为 1.6 GB |
| CPU 时间 | 在我们的四次运行中，为 36 个句子生成嵌入需要 32 到 53 秒 |
| 模型的存储位置 | 位于以实验名称命名的缓存文件夹中： `.ai-for-beginners-x4` 如果你没有传入 `--cache-dir` |
| 如何删除它 | 关闭所有正在使用它的程序，然后删除该文件夹。在 Windows 上 (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`。在 macOS 或 Linux 上： `rm -rf ~/.ai-for-beginners-x4`。请先检查路径，因为删除操作无法撤销 |

## 故障排除

| 你看到的情况 | 原因 | 解决方法 |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` 或者 pip 会显示 `Ignoring foundry-local-sdk: markers ...` | 你的 Python 版本比 SDK 支持的版本更新 | 使用 Python 3.11 到 3.14 创建虚拟环境，然后重新安装 |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | 运行脚本的环境中缺少 SDK | 在该环境中安装依赖项 |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | 别名拼写有误，或你的目录中没有列出该别名 | 运行 `--list` 并从中复制一个别名。没有下载任何内容 |
| `This model is not downloaded yet ... Nothing has been downloaded.` | 这是同意步骤，不是错误 | 同意 `--consent-download` |
| `cached: False` 尽管你已经下载了模型 | SDK 查找的是另一个文件夹 | 添加 `--cache-dir <folder with your downloaded models>` |
| 运行需要一分钟或更久 | 在 CPU 上生成嵌入速度较慢，而电脑繁忙时会更慢 | 请稍候，并关闭不需要的程序 |
| 你的得分与示例不同 | SDK 版本、模型文件或硬件不同 | 比较这些数字 <em>及其分母</em> 以及错误类型 |

## 平台差异

根据 Microsoft 文档，Foundry Local 支持 Windows、macOS (Apple 芯片) 和 Linux。 **我们在一台搭载 Windows 11 x64 的笔记本电脑上运行了此实验，模型使用 CPU.** 我们没有在 macOS 或 Linux 上运行，也没有使用 GPU 或 NPU 变体。此实验特意要求使用 CPU 变体，以便每位学习者都能获得同类型的运行结果。

Microsoft Learn 页面“使用 Foundry Local 生成文本嵌入”展示了一种看起来较新的读取嵌入的方法 (一个 `embedding.dimensions` 属性)。固定版本的 SDK 2.4.1 中不存在该属性，因此此实验会在 `01_compare_embeddings.py`中自行解码原始数字。如果你升级到较新的 SDK，请重新运行离线测试和实验。

## 我们测试了什么，未测试什么

| 内容 | 方式 | 状态 |
|---|---|---|
| 数学、词袋、最近邻、评分、格式化、使用模拟 SDK 的 SDK 适配器、同意流程、文档 | 离线测试，无需 SDK 和模型： `python -W error -m unittest discover -s tests`，在 Windows 11 x64 上 | 已执行：在 Python 3.11.18、3.12.16、3.13.14 和 3.14.10 上通过了 70 项测试 |
| 真实模型 | 脚本，Windows 11 x64、CPU、Python 3.13.14、SDK 2.4.1， `qwen3-embedding-0.6b`：运行四次，第一次包含下载 | 已执行 |
| `--list`、未知别名和同意分支 (空缓存文件夹，未下载任何内容) | Python 3.13.14 | 已执行 |
| 8b 模型 | | <strong>未运行</strong> |
| macOS、Linux、GPU 和 NPU | | <strong>未运行</strong> |
| SDK 2.5.0 | | <strong>未运行</strong> |
| 此 README 中的 bash 命令 | | <strong>未运行</strong> |
| 课程针对该模型的预检探测 | 目录检查已通过；实时探测不适用于嵌入模型 (请参阅上方说明) | 部分运行 |

## 运行离线测试

```powershell
python -W error -m unittest discover -s tests
```

这些测试无需 SDK 和模型，耗时不到一秒。

## 接下来可以做什么

如果你想改为试用托管模型，请参阅 [Microsoft Foundry 扩展内容](../X3-Foundry/README.md)。该方式需要 Azure 订阅且可能产生费用，而此实验不依赖它。若要在本地运行小型聊天模型，请参阅 [Foundry Local 扩展内容](../X2-FoundryLocal/README.md).

## 此文件夹中的文件

| 文件 | 用途 |
|---|---|
| `README.md` | 此实验 |
| `01_compare_embeddings.py` | 命令行脚本和 Foundry Local 适配器 |
| `embedding_tools.py` | 辅助代码：余弦、词袋、最近邻、评分、格式化 |
| `support_questions.json` | 20 个虚构问题及其标准标签 (与 X2 中相同的文件) |
| `pairs.json` | 8 对虚构句子 |
| `requirements.txt` | 固定版本的 SDK |
| `tests/test_tools.py` | 辅助代码和数据的离线测试 |
| `tests/test_lab.py` | 使用模拟 SDK 对脚本进行的离线测试 |
| `tests/test_docs.py` | 确保此 README 与代码保持同步的离线测试 |

## 参考资料

* [使用 Foundry Local 生成文本嵌入](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [什么是 Foundry Local？](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local SDK 参考](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [第 14 课：嵌入](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->