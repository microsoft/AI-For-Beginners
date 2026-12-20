# 在自己的电脑上使用 Foundry Local 运行小型语言模型

欢迎! 本可选扩展将向你展示如何运行一个 <strong>语言模型</strong> (一种读取文本并生成文本的程序) 完全 <strong>在自己的电脑上</strong>. 必修部分无需账户、密钥或付费，并且只有在你同意后才会下载模型。

你将让模型完成两项小任务。首先，它会把 20 个虚构的课程支持问题归为五类，然后你会用普通的 Python 规则 <strong>评估</strong> 它的回答。其次，它会通过调用一个小型只读查询函数来回答问题 (一个 <strong>工具</strong>) 用来查询哪一课涵盖了某个主题。非常小的模型会犯很多错误，而这正是本课的重点：你将衡量这些错误、手动查看其中一些，并判断你能在多大程度上信任这个模型。

其他课程都不依赖本课，因此你现在可以跳过，之后想学时再回来。

## 你将学到什么

* Foundry Local 是什么，以及如何使用它的 Python SDK 运行模型
<em> 如何查看模型的相关信息 (大小、许可、设备) </em>在* 同意下载之前
* 如何发送一条聊天消息，并读取回答、令牌数量和耗时
<em> 如何对 20 个带标签的问题评估模型，以及为什么评分需要有 </em>分母* (“20 个中答对 6 个”，而不只是百分比)
* 如何手动检查一个错误回答，并判断它是模型错误、标签存在争议，还是评分器出了问题
* 模型如何安全地调用工具：检查参数、运行只读函数，再将结果发回

## 什么是 Foundry Local？

**Foundry Local** 是 Microsoft 提供的运行时，可在你自己的设备上运行 AI 模型。它提供 Python **SDK** (软件开发工具包：让你的代码能够使用它的程序包)、一组为日常计算机准备的模型目录，以及对硬件的自动利用，并在无法使用其他硬件时回退到 CPU。每个模型都可能有多个 <em>变体</em>. 变体是针对某类硬件构建的模型版本：处理器 (CPU)图形卡 (GPU) 或神经处理单元 (NPU)。本课始终使用 CPU 变体，以便每位学习者都进行同类型的运行。

使用 SDK 时，模型会运行 **在你自己的 Python 程序内部**, 因此你不必启动单独的服务器。Foundry Local 还提供命令行工具 (目前仍处于预览阶段) 以及可选的本地 Web 服务器。本课两者都不会使用。

隐私是否有保障？Microsoft 的文档称，提示和回答会在设备上处理，而 Foundry Local 仍可能通过网络下载模型和组件，并用于可选的诊断功能。它不需要 Azure 订阅。在本地运行可以让文本留在你的电脑上，但这并不意味着模型一定正确或无害，因此在将模型用于任何真实内容之前，请先阅读“负责任使用”部分。

本课使用的几个术语：

| 术语 | 此处的含义 |
|---|---|
| 模型 | 将你的文本转换为回答的大型数字文件 |
| 别名 | 模型目录中模型的简短名称，例如 `qwen2.5-0.5b` (这个 `0.5b` 表示大约有五亿个可调整的数字，与托管聊天服务背后的模型相比非常小) |
| 令牌 | 一小段文本，大致相当于一个较短的词或词的一部分 |
| 标准标签 | 我们认定正确的答案 <em>在</em> 任何模型看到问题之前 |
| 分母 | 评分所依据的总数：“20 个中答对 6 个”里的分母是 20 |
| 工具 | 一种普通函数，模型可以 <em>请求</em> 你的代码运行 |

## 开始之前

| 所需条件 | 详细信息 |
|---|---|
| Python | 3.11 至 3.14，这是固定版本 SDK 声明支持的范围。我们在 Python 3.13.14 上使用真实模型运行了本课，并在该范围内的每个版本上运行了单元测试 (参阅 [我们测试了什么，以及没有测试什么](#what-we-tested-and-what-we-did-not)) |
| 磁盘空间 | Python 程序包约需 300 MB，另加我们测试的模型所需的 822 MB（需在你同意下载后） |
| 内存 | 在我们的运行中，脚本的峰值内存用量约为 1.6 GB |
| 耗时 | 预留几分钟。在我们的运行中，SDK 启动耗时为 20 到 36 秒，整课耗时为 97 秒 (我们最快的一次脚本运行) 至 213 秒 (笔记本运行) 在一台繁忙的电脑上 |
| 账户、密钥或付款 | 都不需要 |
| 测试环境 | 一台搭载 Windows 11 x64 的笔记本电脑，模型在 CPU 上运行 (参阅“平台差异”) |

如果你还没有为本课程配置 Python，请从这里开始 [如何运行代码](../../0-course-setup/how-to-run.md).

## 安装

在此文件夹中打开终端 (`lessons/X-Extras/X2-FoundryLocal`) 并创建一个 <strong>虚拟环境</strong>. 这是一个独立的程序包文件夹，因此本课不会更改你的其他 Python 环境。

在 Windows 上 (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

在 macOS 或 Linux 上 (我们只测试了 Windows 命令):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` 必须输出 3.11 到 3.14 之间的版本。如果改用本课程的 conda 环境，请先在该环境中运行 `python --version` 因为此 SDK 无法安装在较旧或较新的版本上。 `pip install -r requirements.txt` 接下来会安装 SDK 及其所需内容，这是唯一的安装步骤。你不必安装 Foundry Local 命令行工具。

脚本不需要其他内容。若要运行 <strong>笔记本</strong> 并使用新建的虚拟环境，该环境还需要笔记本内核：运行 `pip install ipykernel` 在那里 (我们使用以下环境运行笔记本 `ipykernel` 7.4.0)，或者使用已包含笔记本内核的本课程 conda 环境。

### 为什么 SDK 要使用这个特定版本？

`requirements.txt` 内容只有一行： `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** 特意固定为一个版本。我们选择的是通过检查的最新版本，而不是现有的最新版本：在 2026-12-11，我们使用的程序包索引上最新版本是 2.5.0。在一个不属于此文件夹的小型工具测试中 (一个天气工具，接着发送工具结果的第二个请求)，2.4.1 在回答中使用了结果，但 2.5.0 执行了同样的工具调用后，却回答：“抱歉，我无法协助处理该请求。”我们在 2026-12-11 对 2.4.1 和 2.5.0 进行了这项测试。此前对 2.2.1、2.3.0、2.3.1 和 2.4.0 的检查也得到了正确回答，但我们没有再次测试这些版本。普通聊天在 2.5.0 上运行正常。测试使用了一个非常小的模型，因此我们无法判断较大的模型是否也会受到影响，而且我们没有在 2.5.0 上运行本课自己的脚本。我们固定使用 2.4.1。如果以后想使用更新的 SDK，请先重新运行单元测试和工具步骤，再决定是否信任它。
* **`; python_version < "3.15"`** 是一个 <em>标记</em>. 它会告诉 pip 仅在 Python 低于 3.15 时使用这一行，因为 SDK 自身的元数据声明支持 Python 3.11 到 3.14。在 Python 3.15 上，pip 会输出 `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` 并且不会安装任何内容，之后脚本会停止并显示清晰的提示 (参阅“故障排除”).
* 这个程序包名为 **`foundry-local-sdk`**. 一个名为 `foundry-local` (不含 `-sdk`) 的程序包并不是这个 SDK，因此不要安装它。

### 检查安装 (不会下载模型)

```powershell
python foundry_local_labeller.py --list
```

这会启动 Foundry Local，列出本课可以使用的模型，并且不会下载任何模型。在我们的运行中，首次启动耗时为 20 到 36 秒。列表经过刻意限制：模型必须声明其许可为 `apache-2.0` 或 `mit`，必须有 CPU 变体，并且必须是用于聊天或编程的文本模型。

*示例运行：2026-12-11，Windows 11 x64 笔记本电脑，Python 3.13.14，SDK 2.4.1 (摘录：真实输出中的三行，来自 `--list` 命令，其他行已省略):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

每行显示别名、下载大小、SDK 是否在其查找的文件夹中找到模型 (`downloaded`)，以及模型目录是否称该模型支持工具调用。最后一项只是发布者的说法，并不能作为证明，因此本课会在“让模型调用工具”部分通过真实的往返调用进行测试。我们只测试了 `qwen2.5-0.5b`。保留其他行是为了让你了解自己的模型目录中有哪些内容。

这里 `downloaded=no` 显示了相关输出，尽管模型已经在那台电脑上，因为我们没有告诉脚本模型所在的位置。“下载前先查看”和“故障排除”会解释原因。

## 下载前先查看

模型是大型文件，因此课程绝不应在你不知情的情况下下载模型。本课绝不会这样做。模型缺失时，脚本会先打印相关信息，然后停止；只有添加 `--consent-download` (后才会下载；如果在笔记本中修改 `I_CONSENT_TO_DOWNLOAD` 为 `True`).

| 情况 | 会发生什么 |
|---|---|
| 模型已在你的电脑上 | 无需下载，课程会继续 |
| 模型缺失，且你尚未同意 | 脚本会打印相关信息，说明没有下载任何内容，然后以退出代码 2 停止 |
| 模型缺失，且你已添加 `--consent-download` | 脚本会下载模型，每完成 10% 就打印一行，然后继续 |

相关信息包括别名、确切的变体、设备、下载大小、许可，以及文件将存储的文件夹。以下是在 SDK 默认模型文件夹为空的电脑上看到的情况：

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*示例运行：2026-12-11，Windows 11 x64 笔记本电脑，Python 3.13.14，SDK 2.4.1，别名 qwen2.5-0.5b (真实输出，退出代码 2，未下载任何内容):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

同意之前请阅读这些信息。确认有足够的磁盘空间，并确认你愿意使用当前网络连接，同时阅读模型的许可。所列许可是发布者的说法，因此在基于该模型构建任何内容之前，请阅读实际许可。若要同意：

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

我们没有实际运行下载，因为我们使用的电脑上已经有该模型，因此没有可供展示的真实下载输出。单元测试使用虚拟模型测试了决策逻辑。

如果你之前使用 Foundry Local 命令行工具下载过模型，SDK 查找的文件夹可能与该工具使用的文件夹不同。我们的电脑上确实如此：SDK 显示 `cached: False` ，直到我们添加了 `--cache-dir <folder with your downloaded models>`。命令行工具的 `foundry cache location` 会显示其文件夹。

## ✍️ 示例： [使用 Foundry Local 标注问题并调用工具](X2-FoundryLocal.ipynb)

打开 [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) 笔记本并逐个运行单元格。选择内核 (Python 环境) 你在其中运行了 `pip install -r requirements.txt`。笔记本会逐步讲解每个步骤，并保存了一次真实运行的输出，方便你比较结果。除非你修改 `I_CONSENT_TO_DOWNLOAD`.

更喜欢使用终端？在此文件夹中运行相同课程的脚本：

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| 选项 | 功能 |
|---|---|
| `--alias` | 要使用的模型别名。此项必填，且没有默认值。 `qwen2.5-0.5b` 是我们 <em>测试过的</em>, 并非推荐 |
| `--list` | 列出本课可以使用的模型，然后停止 |
| `--cache-dir` | 存放已下载模型的文件夹。省略此项即可使用 SDK 的默认文件夹 |
| `--consent-download` | 如果模型缺失，则同意下载 |
| `--system-prompt-file` | 使用文本文件中的自定义系统提示，而不是内置提示 |
| `--limit N` | 只使用前 N 个问题。评分会以 N 作为分母 |
| `--skip-tool` | 跳过工具往返调用 |
| `--results-json` | 将原始答案、耗时和得分写入 JSON 文件 |
| `--questions` | 使用另一个带标签的问题文件 |

脚本在成功完成时以 0 退出，发生错误时以 1 退出，跳过时以 2 退出 (例如，不在目录中的别名，或尚未下载且未获同意使用的模型).

`qwen2.5-0.5b` 是一个较旧系列中的小型模型。较新的小型模型可能表现更好，但我们没有测试其他模型，而且每个新模型都需要单独决定是否下载并进行单独检查。

以下输出来自我们运行脚本和笔记本的结果。它们都是真实的，只有标明“节选”的代码块经过了编辑。

> **示例运行于 2026-12-11，Windows 11 x64 笔记本电脑 (Intel Core Ultra 9 285H，63 GB 内存；模型在 CPU 上运行；电脑当时与其他程序共享且负载繁忙)，Python 3.13.14， `foundry-local-sdk` 2.4.1，别名 `qwen2.5-0.5b`.** 这台电脑上已经有该模型，我们将 `--cache-dir` 指向了它。你的耗时会有所不同。

## 一次聊天补全

一次 <strong>聊天补全</strong> 包含一个问题和一个答案。脚本将模型加载到内存中 (笔记本运行中耗时 9.2 秒) 并让它用一句话解释感知器，答案上限设为 80 个词元，这样速度较慢的电脑就不用等一篇长文。

*示例运行于 2026-12-11，SDK 2.4.1，别名 `qwen2.5-0.5b` (脚本运行，节选):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

注意以下几点：

* 答案在句子中途停止了。 `finish: length` 表示是我们的 80 个词元限制导致答案结束，而不是模型本身。 `finish: stop` 则表示模型自行完成了回答。
<em> 我们要求它 </em>一* 句话，却得到了好几句。小型模型经常不遵守长度要求。
* 流畅不代表正确。“二元分类”指的是两个类别，但答案却说“两个或更多组”。流畅的文字可能掩盖错误，因此本课的其余部分会对答案评分，而不是相信它们读起来有多顺。
<em> 温度为 0，这意味着模型总是选择概率最高的下一个词元，因此同一个问题应该得到相同的答案。这使结果具有 </em>可重复性*. 但这并不意味着结果正确。

## 为问题添加标签并为答案评分

`support_questions.json` 包含 20 个 <strong>虚构的</strong> 学习者可能会向本课程提出的问题，没有使用任何真实学习者数据。每个问题都有一个标准标签。共有五个标签 (`setup`, `notebook`, `concept`, `ethics` 以及 `other`) ，每个标签各有四个问题。如果一个程序总是猜 <em>同一个</em> 标签，那么 20 个问题中会答对 4 个；随机猜测的平均正确数也一样 (五分之一)。模型必须超过这个数字，才能证明自己确实有用。

这个 <strong>系统提示</strong> 是模型在每个问题之前读取的指令。以下是内置提示：

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

每个问题都会发送给模型，作为 `Question: <the question>` 后接 `Label:`，并且每次都在一个新的聊天会话中进行，因此一个问题不会看到另一个问题。每个答案最多为 16 个词元。

模型不一定总会只回复一个干净利落的词，因此评分器采用严格而简单的规则。 `normalise_answer` 会去掉两端的空格，将答案转换为小写，并保留其 <strong>第一段连续字母</strong>. 因此 `Setup.` 和 `**Setup**` 会变成 `setup`，而 `I think this is about ethics` 会变成 `i`，这不是一个标签。空答案或不属于五个标签之一的答案都会被计为 <strong>无效</strong>. 它是错误答案，并且仍计入总共 20 个答案。你可能不认同这条规则。这是我们 <em>自己</em> 制定的规则；采用不同规则会得到不同的分数。

`score_labels` 会将规范化后的答案与标准标签进行比较。它会返回正确数、总数 (即分母)、无效答案数，以及一张 <strong>混淆表</strong>: 每行对应一个标准标签，每列对应一个答案，因此正确答案位于对角线上。它不打印百分比，因为对 20 个问题计算百分比会显得比实际情况精确得多。

*示例运行于 2026-12-11，SDK 2.4.1，别名 `qwen2.5-0.5b` (使用内置提示的脚本运行，节选):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

解读方法：

* 模型答对了 **20 个中答对 6 个** ；而总是猜同一个标签会答对 20 个中的 4 个。多答对两个问题 <strong>并非</strong> 分类器表现良好的证据，而且只有 20 个问题时，一两个答案就能改变结果。
* 模型 <strong>从未</strong> 回答 `concept` 或 `other`。它有 `notebook` 8 次回答了该词，另有 `ethics` 7 次回答了该词，因此 20 个答案中有 15 个只用了这两个词。
* 20 个答案中有 3 个是 <strong>无效的</strong>: `activation`, `convolutions` ，而 `language` 是从问题中照搬的词，不是标签。
* 答案很短 (20 个答案总共用了 37 个补全文本词元)，但每次调用都会重新发送指令和问题。这就是 2636 个提示词元的由来。
* 这些耗时是在一台负载繁忙、由多人共享的电脑上测得的。同样的 20 个问题在这次脚本运行中用了 70.21 秒，在笔记本运行中用了 84.74 秒；两次运行得到的 20 个原始答案也相同。

### 如实记录一次提示词修改

第一次运行后，我们尝试了 <strong>一处</strong> 提示词修改：将最后一行 `Reply with the label only: one lowercase word and nothing else.`改为 `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` 以下是我们进行的所有运行：

| 运行方式 (脚本或笔记本) | 提示词 | 正确数 | 无效数 | 20 次调用的耗时 |
|---|---|---|---|---|
| 脚本 | 内置 | 20 个中答对 6 个 | 20 个中无效 3 个 | 70.21 秒 |
| 笔记本 | 内置 | 20 个中答对 6 个 | 20 个中无效 3 个 | 84.74 秒 |
| 脚本 | 修改最后一行 | 20 个中答对 7 个 | 20 个中无效 4 个 | 47.83 秒 |

* 修改后的那一行改变了 **20 个答案中的 15 个** (规范化后只有 5 个答案保持不变)，但分数只变动了一个问题 (从 20 个中答对 6 个变成 7 个) 无效答案数则从 3 个变成 4 个。20 个问题中只多答对一个，属于噪声，而非进步。
* 模型的盲点发生了变化。使用内置提示时，它从未回答 `concept` 或 `other`。修改最后一行后，它从未回答 `setup` 或 `notebook`.
<em> 我们是在 </em>阅读了模型对这同样 20 个问题的错误答案后* 才编辑提示词，因此 20 个中答对 7 个这个结果 <strong>并不是公平的估计</strong> 无法反映修改后的提示词在新问题上的表现。问题和提示词的作者也相同。请将所有这些数字视为课堂练习，而不是基准测试。

## 手动复查一个错误

分数无法揭示 <em>答案错误的原因</em> ，因此脚本会在标注结束时列出所有未被判为正确的问题 (上面的运行中 20 个有 14 个)并附上原始答案。你需要亲自阅读其中一些。下面逐步复查一个例子。

*示例运行于 2026-12-11，SDK 2.4.1，别名 `qwen2.5-0.5b` (脚本运行，节选：14 个条目中的 2 个):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**q17 的逐步复查示例**

1. **阅读问题.** 它提到了某个特定课程笔记本及其中的一个单元格。提示词说明， `notebook` 的意思是“关于运行某个特定课程笔记本的问题”，因此标准标签符合提示词的定义。
2. **阅读提示词中的其他定义.** `setup` 是“安装或配置软件、环境、内核、硬件或云工作区”。它列出了 <em>内核</em>, ，而内核在加载图像时不断重启可能是内存问题，这属于硬件问题。提示词给出了两种可能的方向。
3. **作出判断.** 这是一个 <strong>存在争议的标准标签</strong> ，而且标签定义彼此重叠。这并非明显的模型错误：另一位读者也有理由选择 `setup`.
4. **决定如何处理.** 保留原有标准标签。看到模型的答案后再修改标签，会以错误的理由提高分数。如果你想修改标签或定义，请在 <em>运行</em> 之前进行，然后重新为全部 20 个问题评分。

**并非所有错误都像这个例子.** 请阅读 q03：“过拟合和欠拟合有什么区别？”，它被判为 `ethics`。无论如何解读这个问题，都无法让 `ethics` 成为正确答案，因此这是一个明确的模型错误。按类型归类错误，比单看分数更有信息量。另外，如果将 q17 的标准标签改为 `setup`，第一次运行的得分就会从 20 个中答对 6 个变为 7 个：一个有争议的标签就能让分数相差整整一个问题，这说明 20 个问题能告诉我们的实在有限。

## 让模型调用工具

一个 <strong>工具</strong> (也称为 <em>函数调用</em>) 是模型可以要求你的代码运行的普通 Python 函数。模型本身不会运行任何东西：它会写出工具名称和一些参数，而 <strong>由你的代码决定</strong> 是否运行它。本课中的工具是 `lookup_lesson(topic)`。它刻意设计得小巧且安全：它只读取写在 `foundry_local_labeller.py`中的表格，不打开任何文件、不使用网络，并返回课程的标题和路径，或者 `error`.

这一来一回分为四个步骤：

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**绝不要信任来自模型的参数.** 它们以文本形式传入，而文本可能为空、过长、类型错误，甚至不是 JSON。 `run_tool_call` 会检查工具名称和参数 <em>再</em> 执行查找：必须恰好有一个键 `topic`，其值为长度在 1 到 60 个字符之间的字符串。这些调用是我们编造的 (并非模型输出):

*示例运行于 2026-12-11，SDK 2.4.1 (笔记本运行；此代码块不涉及模型):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

现在来看模型参与的真实往返过程。我们 <em>强制</em> 执行第一步，使用 `ToolChoice.REQUIRED`，这样演示就总会展示一次工具调用。

*示例运行于 2026-12-11，SDK 2.4.1，别名 `qwen2.5-0.5b` (脚本运行):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

注意以下几点：

* **往返过程成功了.** 模型写出了 `{"topic":"perceptron"}`，我们的代码检查了它、执行了查找，并将结果发回。由于我们强制执行了第一步，这次运行无法说明模型是否会自行选择使用该工具。我们没有测试这一点。
* **将最终文本与工具结果进行对照.** 第一句话与标题相符 `Perceptron` 以及文件夹相符 `lessons/3-NeuralNetworks/03-Perceptron/` (模型省略了文件名 `README.md`)。第二句话 <strong>并非</strong> 来自工具；工具只返回了标题和路径。那句话是模型添加的，而且信息量很少。工具结果可以支持答案的一部分，但不一定能支持全部内容。
* **`True` 最后一行中的内容只是一个薄弱的检查.** 它只说明答案提到了课程文件夹或路径，并不能说明答案中的每项说法都有依据。

## 练习

每项练习只使用笔记本、脚本和此文件夹，无需进一步下载。

1. **手动复查一个错误.** 从你的错误列表中挑选一个问题，要求它 <em>不是</em> q17。写下问题、标准标签、原始答案和你的判断： <em>模型错误</em>, <em>存在争议的标准标签</em>, <em>评分器过于严格</em> 或 <em>提示词不清晰</em>. 如果你选择“存在争议的标准标签”，请说明你会给出哪个标签以及原因。模板：

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **超过基线?** 将模型的得分与“总是猜同一个标签”所得的 20 个中答对 4 个进行比较。只有 20 个问题时，这个差异是否足以说明问题？你还需要了解什么？
3. **更改提示词，然后进行公平的检查.** 将系统提示词复制到自己的文本文件中，更改措辞，然后运行脚本并使用 `--system-prompt-file`。记录你尝试过的每一种措辞。如果你在查看这 20 个问题时调整措辞，新分数就不再是公平的估计。先写 5 到 10 个 <strong>新</strong> 个带有标准标签的问题 <em>再</em> 运行它们，并报告两个分数及其分母。
4. **教工具一个新词.** 工具还不认识单词“neuron”，所以 `lookup_lesson("neuron")` 会返回错误。在 `foundry_local_labeller.py`中，添加 `"neuron"` 到 `LESSONS` 表格中 Perceptron 条目的关键词，然后调用 `lookup_lesson("neuron")` 并检查它现在是否会返回 Perceptron 课程。接着在此文件夹中运行单元测试： `python -m unittest discover -s tests`。它们不需要 SDK 或模型。最后，将你的关键词改为 `"Neuron"` 首字母大写，然后再次运行测试。哪个测试会失败，为什么查找也会失败？ (提示：查找会先将主题转换为小写，然后再进行比较。)

## 负责任地使用

* **拥有五亿参数的模型并不是一个好的分类器.** 上面的分数就是证据。此外，这个分数是基于 20 个虚构问题得出的，这些问题由提示词的作者编写，因此请将其视为课堂练习，而不是基准测试。不要使用这种模型来决定任何与真实人物有关的事情，包括真实学习者的消息。
* **即使调用了工具，也要检查模型的回答.** “让模型调用工具”中的最终文本包含一项工具从未返回的断言。在复述回答之前，请先将其与工具结果进行比较。
* **使用虚构数据或已获同意的数据.** 除非你有权这样做并且知道文本会被发送到哪里，否则不要将真实学习者的消息、个人数据或任何机密内容粘贴到模型中。本地运行会让 <em>模型</em> 留在你的计算机上。本课程会告知 SDK 不发送非必要的遥测数据，但我们没有检查网络流量，因此无法保证没有任何内容离开你的计算机。下载模型确实会使用网络。
* **为工具设置防护措施.** 验证模型发送的内容，只开放必要的功能；除非有人批准，否则让工具保持只读，并记录运行过的内容。 `lookup_lesson` 只读取固定表格，不做其他操作。
* **检查许可证.** 本课程只接受元数据中声明许可证为 `apache-2.0` 或 `mit`的模型。元数据只是发布者的声明，因此在基于任何模型进行开发之前，请阅读其许可证。
* **说明你的测量方式.** 始终报告分数及其分母、模型、SDK 版本和提示词，并说明你是否在看到错误后更改了提示词。

## 故障排除

下面这些情况在尝试新事物时都很常见，并不意味着你操作有误。

| 你看到的情况 | 发生原因 | 解决方法 |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` 或者 pip 输出 `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | 你的 Python 版本比 SDK 支持的版本范围更新 | 使用 Python 3.11 创建新的虚拟环境，然后重新安装 |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | 运行代码的环境中缺少 SDK。在笔记本中，这指的是内核环境，而不是终端环境 | 在该环境中安装依赖项，然后重启内核 |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | 别名拼写有误，或者你的目录中没有列出该别名 | 运行 `--list` 并从中复制一个别名。不会下载任何模型 |
| `This model is not downloaded yet ... Nothing has been downloaded.` | 这是同意步骤，不是错误 | 同意 `--consent-download`，或阅读下一行 |
| `cached: False` 或 `downloaded=no`，但你已经下载了模型 | SDK 查找的文件夹与模型所在的文件夹不同 | 添加 `--cache-dir <folder with your downloaded models>` (到笔记本中，并设置 `CACHE_DIR`) |
| 你在笔记本中更改了 `CACHE_DIR` ，但没有任何变化 | SDK 已经在此内核中运行，并保留了首次设置 | 重启内核，并从头开始重新运行各个单元格 |
| 首次启动很慢，或者整个运行过程需要几分钟 | 在我们的运行中，SDK 启动耗时 20 到 36 秒；计算机繁忙时会更慢 | 请耐心等待，并关闭不需要的程序。在我们的运行中，脚本峰值内存用量约为 1.6 GB |
| 回答在句子中途停止，并显示 `finish: length` | 令牌数限制使回答结束 | 调高 `max_output_tokens`，或者接受它，就像标注步骤有意采用的做法一样 |
| 你的分数与这里的示例不同 | 不同的 SDK 版本、模型文件、硬件或提示词会产生不同的回答 | 比较数字 <em>及其分母</em>, 并比较错误类型，而不是精确分数 |
| 自行升级 SDK 后，工具步骤会回答“抱歉，我无法协助处理此请求。” | 这是我们在 SDK 2.5.0 上进行小型工具测试时看到的情况 (请参阅“为什么使用这个特定版本的 SDK？”) | 恢复到固定版本，或者重新运行工具步骤和单元测试，然后再决定是否信任新版本 |
| 工具步骤因错误而停止，错误中提到了 `multi-call assistant turn` (脚本会输出 `FAILED: FoundryLocalException: ...`) | 模型在一个回答中请求了两次工具调用，但 `ask_with_tool` 只为第一次调用返回结果，而 SDK 要求每次调用都必须有结果。我们在本课程的三次运行中没有遇到这种情况 (两次脚本运行和一次笔记本运行) | 使用 `--skip-tool`跳过此步骤，或者更改 `ask_with_tool` ，使其回答每次调用：每个调用 ID 对应一个 `ToolResultItem` ，并在同一个后续请求中全部发送 |

## 平台差异

根据 Microsoft 的文档，Foundry Local 支持 Windows、macOS (Apple 芯片) 和 Linux。 **我们在一台搭载 Windows 11 x64 的笔记本电脑上运行了本课程，模型使用 CPU 运行.** 这台笔记本电脑还配有图形处理器 (GPU) 以及神经处理单元 (NPU)，但我们没有使用它们。我们没有在 macOS 或 Linux 上运行本课程，因此无法确认固定版本的 SDK 是否能在这些系统上安装，也无法确认你的目录中是否有相同的别名和 CPU 变体。运行 `--list` 查看你的计算机支持什么。如果缺少某个别名，脚本会显示清晰的提示并停止，不会下载任何内容。

本课程有意选择模型的 **CPU 变体** ，以便每位学习者都能进行同类型的运行。目录中也可能提供 GPU 和 NPU 变体。我们没有测试这些变体，它们可能运行得更快或表现不同。Windows 与 macOS 或 Linux 上创建和激活虚拟环境的命令有所不同 (请参阅“安装”)，而下载模型的默认文件夹取决于你的系统；如果脚本找不到已下载的模型，请添加 `--cache-dir` 。

## 我们测试了什么，以及没有测试什么

| 项目 | 方式 | 状态 |
|---|---|---|
| 评分器、查找工具、参数检查、回答规范化、同意判断 | 使用伪模型进行的 62 项单元测试，无 SDK、无模型： `python -W error -m unittest discover -s tests`，Python 3.13.14 | 已执行 |
| 在该范围内其他版本上运行相同的 62 项单元测试 | 在未安装 SDK 的环境中，使用 Python 3.11.18、3.12.16、3.14.10 和 3.15.2，在 Windows 11 x64 上运行相同命令 (测试不需要 SDK) | 已执行 |
| 在 Python 3.14 上安装 SDK | 在 Python 3.14.10 的新虚拟环境中， `pip install -r requirements.txt` 安装了 `foundry-local-sdk` 2.4.1 和 `onnxruntime` 1.31.0，并且两者都能导入。这里的 62 项测试也全部通过。没有加载模型 | 已执行 (冒烟测试) |
| 使用真实模型进行聊天补全、20 个问题的标注以及工具往返调用 | 脚本，Windows 11 x64，CPU，Python 3.13.14，SDK 2.4.1， `qwen2.5-0.5b` (运行两次，其中一次更改了提示词) | 已执行 |
| 笔记本 | 在模型已下载到计算机的情况下，在全新内核中从头到尾运行一次 | 已执行 |
| 同意分支 | 在 SDK 默认文件夹中没有模型的计算机上运行脚本 | 已执行 |
| 跳过消息 | 不存在的别名 (Python 3.13.14) 和 Python 3.15.2 (使用 pip dry run 和脚本，未安装 SDK) | 已执行 |
| 下载过程本身 | | <strong>未运行</strong> (模型已在计算机上) |
| 在 Python 3.11、3.12 和 3.14 上使用真实模型运行脚本，并在 3.11 和 3.12 上安装 SDK | | <strong>未运行</strong> |
| macOS、Linux、GPU 和 NPU 变体 | | <strong>未运行</strong> |
| 除 `qwen2.5-0.5b`之外的任何模型；让模型自行选择工具 | | <strong>未运行</strong> |
| 在 SDK 2.4.1 和 2.5.0 上进行的小型工具测试，不属于此文件夹的内容 | 一个天气工具，随后发出第二个请求并传回结果：Windows 11 x64，CPU，Python 3.13.14， `qwen2.5-0.5b` | 已执行 |
| 使用本课程自带的脚本和 SDK 2.5.0 | | <strong>未运行</strong> (请参阅“为什么使用这个特定版本的 SDK？”) |

## 接下来可以做什么

如果你想试用托管模型，请参阅 [Microsoft Foundry 扩展](../X3-Foundry/README.md)。这种方式需要 Azure 订阅，可能会产生费用，而且本课程并不依赖它。若想了解本地模型如何将句子转换为向量，可以试试 [嵌入扩展](../X4-Embeddings/README.md).

## 此文件夹中的文件

| 文件 | 说明 |
|---|---|
| `README.md` | 本课程 |
| `X2-FoundryLocal.ipynb` | 笔记本，其中保存了一次真实运行的输出 |
| `foundry_local_labeller.py` | 辅助代码和命令行脚本：评分器、查找工具和 Foundry Local 适配器 |
| `support_questions.json` | 包含标准标签的 20 个虚构问题 |
| `requirements.txt` | 固定版本的 SDK |
| `tests/test_scorer.py` | 离线单元测试 |

## 参考资料

* [什么是 Foundry Local？](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [开始使用 Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Foundry Local SDK 参考](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Foundry Local CLI 参考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (该命令行工具处于预览阶段)
* [GitHub 上的 Foundry Local](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->