# 可复现的笔记本执行

此运行器可帮助贡献者展示哪些笔记本单元格实际运行过，使用
哪个源代码修订版本和 Python 环境。它会保存已执行的笔记本副本
和 JSON 报告，而不会替换源笔记本。

执行成功并不能证明模型质量。还要审查学习
目标、评估方法和测得的结果，以及执行
报告。翻译文件夹始终会被排除。

## 准备隔离环境

使用你正在审查的课程所支持的 Python 版本。虚拟
环境可将其软件包与其他课程及系统
Python 隔离。先安装与课程兼容的依赖项，然后安装此文件夹中的
测试工具。

例如，在 PowerShell 中从仓库根目录运行：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

安装时请使用组织批准的软件包源或路由封装器。
不要将内部软件包源 URL 或凭据放入 requirements 文件。
运行器不会为你安装软件包或下载 PR 代码。

测试工具不包含 PyTorch、TensorFlow、数据集或模型权重。
对每个不兼容的依赖栈使用单独的环境。不要为了在一个
命令中运行所有测试套件而混用 TensorFlow 和 PyTorch 课程环境
。

## 运行完整笔记本

首先审查笔记本代码：执行代码可能会下载数据、在
课程目录中创建文件并访问你的环境。运行器不是沙箱。
每个笔记本都会使用启动运行器的同一个 Python 可执行文件启动全新内核，
无论笔记本保存的内核名称是什么。

源代码根目录可以是此检出副本，也可以是精确 PR
修订版的单独检出副本。选择一个新的证据目录 **在……之外** 该检出副本：

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

使用 `--notebook` 多次，以运行多个笔记本。或者，选择
一个预定义套件：

| 套件 | 源代码覆盖范围 | 相关 PR |
|---|---|---|
| `nlp` | 七个 NLP PyTorch 笔记本，包括 GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Lightning 简介 | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim 词嵌入 | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

这些套件指定的是路径，而非已批准或已合并的实现。所选检出副本中
不存在的笔记本会明确导致失败，而不会被跳过。
将 `--root` 指向适当的、经过审查的 PR 检出副本以测试新增内容。
保留此分支上的测试脚本，并对那个单独的源代码运行它：

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` 是每个单元格的秒数上限 <strong>每个单元格</strong>, 包括训练/下载
单元格。出错或超时会使命令以非零状态退出，并保留
部分执行的笔记本。绝不会覆盖已有的证据目录。
笔记本标签，例如 `skip-execution` 或 `raises-exception` 不会隐藏失败。

## 诚实地使用冒烟测试结果

冒烟测试只执行前几个非空代码单元格。它可以快速发现
导入或设置错误，但不能证明训练、
评估或后续练习有效。

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

报告会写明 `smoke_passed`，绝不会写明 `passed`，即使笔记本比冒烟测试限制更短
。完整运行绝不接受 `--max-cells`。两种模式都不会
悄悄重写模型、减少轮数或替换不可用的资源。

## 解读证据

阅读 `report.json` 以及位于……下的已执行笔记本 `notebooks/`.
报告包含 Git 修订版本和脏状态标记、源文件 SHA-256 哈希、Python
可执行文件/版本、已安装的软件包版本、请求的随机种子/设备、单元格
数量、耗时、依赖项一致性和执行错误。

运行器会在执行前清除已保存的输出，并要求 `pip check` 通过，
默认使用 CPU 可见的 CUDA 设置，并在每个笔记本运行前为 Python 及任何已安装的
NumPy/PyTorch 软件包设置随机种子。使用 `--device auto` 以保留你的
环境的 GPU 可见性，并使用 `--seed` 更改初始随机种子。笔记本
代码可以覆盖这些设置；请记录其行为。仅靠随机种子并不能
保证在不同硬件、软件包版本或数据集上获得完全相同的结果。

为确保可复现，请使用干净的检出副本，并保留兼容的环境
规范以及版本清单。脏状态标记意味着
仅凭提交无法复现源代码：还要保留经过审查的补丁。
软件包清单包含名称和/版本，而非私有注册表 URL。
已执行的输出和错误消息仍可能包含敏感信息；
分享前请审查这些产物。

对经过审查的贡献，请使用以下其他检查：

| 领域 | 除成功执行外还需检查的证据 |
|---|---|
| NLP 依赖项 | 支持的 Python 版本、干净的依赖解析、实际使用的模型，以及任何省略的预训练向量下载。修改过或部分运行的内容不等同于未修改的完整运行。 |
| DQN | 训练/评估奖励、回合数、随机种子和实测 CPU 运行时间。不要因为没有异常就推断训练已收敛。 |
| NER | 对无效/或孤立 BIO 标签，在实体解码器和评估之间保持一致的处理；提供一个明确的小型示例以及留出集实体级分数。 |
| Lightning | 实际的训练、验证和测试循环调用；记录器/绘图输出。 `trainer.fit(...)` 不会执行测试循环。 |
| Gensim | 仅含未知词的文章、空批处理，以及每种比较都使用独立的初始嵌入。 |

运行器会记录发生的情况；它不会自动认证这些
科学检查，也不会宣称不受支持的软件包组合是安全的。

## 测试测试工具

运行器测试会在临时 Git 仓库中执行生成的微型笔记本。
额外的课程逻辑测试会加载 PyTorch
简介和遗传算法笔记本中的实际定义，必要时使用轻量级张量替身
。它们需要测试工具的依赖项，但不需要 ML 软件包、
数据集或模型下载。

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

测试涵盖源代码保留、解释器/工作目录选择、
全新内核、可见的单元格失败和超时、缺失的笔记本、明确的
冒烟测试报告、依赖冲突和排除路径。
课程检查涵盖参数/梯度更新、N 皇后回溯和
PyTorch 分割模型的输出。对于最后一项，它们会读取
笔记本源代码并检查模型是否返回原始分数，正如损失函数和
掩码阈值所要求的那样。它们不能证明真实的 PyTorch 执行或
训练收敛。

NLP 辅助函数和 NER 回归测试还需要课程依赖项中的 NumPy，
但不需要 PyTorch、TensorFlow、数据集或模型下载：

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

这些测试会加载实际的辅助函数和笔记本准备/评估
单元格。轻量级框架替身会检查按样本加权的损失、未知
词元、留出句子划分和填充掩码；完整框架执行
仍是单独的验证步骤。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->