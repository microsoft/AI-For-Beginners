# 命名实体识别

到目前为止，我们主要关注的是一项 NLP 任务——分类。不过，神经网络还可以完成其他 NLP 任务。其中一项任务是 **[命名实体识别](https://wikipedia.org/wiki/Named-entity_recognition)** (NER)，它用于识别文本中的特定实体，例如地点、人名、日期时间区间、化学式等。

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## NER 使用示例

假设你想开发一个自然语言聊天机器人，类似于 Amazon Alexa 这样的语音助手。智能聊天机器人的工作方式是 <em>理解</em> 用户想要什么，方法是对输入句子进行文本分类。分类的结果称为 <strong>意图</strong>, 它决定聊天机器人应该做什么。

<img alt="Bot NER" src="../../../../../translated_images/zh-CN/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> 图片由作者提供

不过，用户可能会在短语中提供一些参数。例如，询问天气时，她可能会指定地点或日期。机器人应该能够理解这些实体，并在执行操作前相应地填入参数槽位。这正是 NER 发挥作用的地方。

> ✅ 另一个例子是 [分析医学科学论文](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/)。我们需要查找的主要内容之一是特定医学术语，例如疾病和药物质。少数疾病或许可以通过子字符串搜索提取出来，但化合物和药物名称等更复杂的实体则需要更复杂的方法。

## 将 NER 视为词元分类

NER 模型本质上是 <strong>词元分类模型</strong>, 因为我们需要针对每个输入词元判断它是否属于某个实体；如果属于，还要判断它属于哪一类实体。

请看下面这个论文标题：

<strong>三尖瓣反流</strong> 和 <strong>碳酸锂</strong> <strong>毒性</strong> 发生于一名新生儿。

这里的实体有：

* 三尖瓣反流是一种疾病 (`DIS`)
* 碳酸锂是一种化学物质 (`CHEM`)
* 毒性也是一种疾病 (`DIS`)

请注意，一个实体可能跨越多个词元。而且，就像这个例子一样，我们需要区分两个相邻的实体。因此，通常会为每种实体使用两个类别：一个标记实体的第一个词元 (通常使用 `B-` 前缀表示， <strong>b</strong>表示开始)，另一个标记实体的后续部分 (`I-`用 <strong>i</strong>表示内部词元)。此外，我们还使用 `O` 来表示所有其他 <strong>o</strong>词元。这种词元标注方式称为 [BIO 标注](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (或 IOB 标注)。标注后，我们的标题会如下所示：

词元 | 标签
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### 读取和编写 BIO 标签

这个 `B-` 前缀使我们能够区分相邻的同类型实体，因为每个新的 `B-` 标签都会开始一个新实体。下面来看一个通用示例，其中包含人物 (`PER`)、组织 (`ORG`) 和地点 (`LOC`) 实体：

词元 | 标签 | 说明
------|-----|--------
Angela | B-PER | 从这里开始一个新的人物实体
Merkel | I-PER | ……并在此继续
visited | O | 不属于任何实体
the | O |
United | B-ORG | 从这里开始一个新组织
Nations | I-ORG | ……并在此继续
in | O |
New | B-LOC | 从这里开始一个新地点
York | I-LOC | ……并在此继续
. | O |

从标签还原实体只需简单循环：遇到每个 `B-X`时开始一个新实体，遇到同类型的每个 `I-X` 时扩展实体，并在遇到 `O` (或下一个实体时关闭实体)。模型可能会生成一个孤立的 `I-X`：前面没有该类型实体的内部标签。与 `seqeval`的默认评估方式一样，我们将其视为新实体的开始，即使实体类型发生变化也是如此：

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

对上表调用它会返回 `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

对于 `["met", "Angela", "Merkel", "."]` 这些标签 `O I-PER I-PER O`，解码器会返回 `[("PER", "Angela Merkel")]`。与黄金标签相比， `O B-PER I-PER O`, `seqeval` 得到 F1 = 1.0：返回的实体与评分所用实体一致。如果 `I-ORG` 后面跟着 `I-PER`，它会开始一个组织实体，而不是扩展人物实体。

上面介绍的方案有时称为 IOB2。你也可能会遇到 *IOB1* (在这种方案中， `B-` 仅用于分隔两个相邻的同类型实体) ，以及 *BIOES* (它还增加了 `E-` 用于标记 <strong>e</strong>实体结尾，以及 `S-` 用于标记 <strong>s</strong>单词元实体)。这些方案的思路相同；只需确保在训练和评估中始终使用同一种方案。

由于我们需要在词元和类别之间建立一一对应关系，因此可以根据这张图训练右侧的 <strong>多对多</strong> 神经网络模型：

![展示常见循环神经网络模式的图片。](../../../../../translated_images/zh-CN/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *图片来源： [这篇博客文章](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) ，作者是 [Andrej Karpathy](http://karpathy.github.io/)。NER 词元分类模型对应图中最右侧的网络架构.*

## 训练 NER 模型

由于 NER 模型本质上是词元分类模型，我们可以使用已经熟悉的 RNN 来完成这项任务。在这种情况下，循环网络的每个模块都会返回一个标签 ID。 [TensorFlow 笔记本](NER-TF.ipynb) 展示了如何训练用于词元分类的 LSTM。

### 微调预训练 Transformer

LSTM 是一个不错的起点，但在实际中，大多数现代 NER 系统都会微调预训练的 Transformer，例如 [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (参见 [前几课](../18-Transformers/README.md))。预训练模型已经对语言有了很多“了解”，因此只需相对较小的标注数据集和适量训练即可。步骤如下：

1. 取一个预训练模型，并在 <strong>每个</strong> 词元的输出向量上方添加一个小型分类层 (在 [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) 库中，这就是 `AutoModelForTokenClassification`)。输出类别的数量为 `2 * (number of entity types) + 1`：一个 `B-` ，以及每种实体类型各一个 `I-` 类别，此外还有一个 `O`.
2. 将数据集转换为带 BIO 标签的词语，并使用预训练模型的分词器对其进行分词 (下一节会对此作进一步介绍).
3. 使用常规交叉熵损失进行训练，该损失针对每个词元计算，并采用较小的学习率 (大约 `2e-5` 至 `5e-5`) 训练几个轮次。
4. 使用实体级指标评估模型 (见下文) 在留出的数据集上进行评估，然后在你自己的句子上运行模型。

### 子词词元与标签对齐

实际应用中存在一个问题：Transformer 模型处理的不是完整单词，而是 <strong>子词词元</strong>: 罕见词会被拆分成多个片段，并且会在句子中加入 `[CLS]` 和 `[SEP]` 等特殊词元。因此，词元数量不再与词级标签数量一致! 例如，通用的 BERT 分词器会将单词 `Tricuspid` 拆分为 `Tri`, `##cus` 和 `##pid` (，其中 `##` 前缀表示单词的延续部分)，所以我们必须决定如何处理属于该单词的单个标签 `B-DIS` 。

分词器可以帮助我们：它能告诉我们每个词元来自哪个原始单词 (`word_ids()` 在 Hugging Face tokenizers 中)。最常见的策略是：

* 将单词的标签赋给 <strong>第一个</strong> 子词词元；
* 将特殊值 `-100` 赋给其他所有词元 (（特殊词元和延续片段）)。这是 PyTorch 的交叉熵损失默认忽略的值，因此这些位置不会计入训练损失，并且会在评估时跳过。

词元 | 单词 | 用于训练的标签
------|------|------------------------
[CLS] | *(特殊)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(特殊)* | -100

另一种做法是给单词的所有片段都添加标签，将 `B-DIS` 改为 `I-DIS` 用于延续片段。无论选择哪种方式，在预测时都要读取第一个子词的标签，并将其视为整个单词的标签。 [示例笔记本](NER-PyTorch.ipynb) 展示了如何在实践中实现这种对齐。

## 评估 NER 模型

我们如何判断一个 NER 模型的效果好不好？首先可以衡量 <strong>词元准确率</strong>: 即标签正确的词元所占的百分比。不幸的是，这个数字非常容易误导，因为在大多数文本中，绝大多数词元都属于 `O` (在常用的 CoNLL-2003 数据集中，这一比例超过 80%)。一个总是输出 `O` 的“模型”即使一个实体也没找到，也能获得很高的准确率!

我们真正关心的是是否找到了完整的 <strong>实体</strong>. 。在 <strong>实体级</strong> 评估中，只有当预测实体的边界 <em>和</em> 类型都与真实的 (标注) 实体完全一致时，才算正确。然后我们可以统计：

* **真正例 (TP)**: 与某个标注实体完全匹配的预测实体；
* **假正例 (FP)**: 与任何标注实体都不匹配的预测实体；
* **假负例 (FN)**: 模型漏掉的标注实体。

据此可以计算 <strong>精确率</strong> = TP / (TP + FP) (找到的实体中有多少是正确的), <strong>召回率</strong> = TP / (TP + FN) (真实实体中有多少被找到了)，以及 **F1**, ，它们的调和平均数：2 × * 精确率 * × 召回率 / (÷（精确率 + 召回率）).

下面来看一个简短句子中的计算过程：

词元 | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
黄金标签 | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
预测结果 | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

模型的 9 个词元中有 7 个预测正确 (词元准确率为 78%)。黄金实体为 `Barack Obama` (PER), `Honolulu` (LOC) 和 `Hawaii` (LOC)。模型找到了 `Obama` (PER), `Honolulu` 和 `Hawaii`。只有最后两个是完全匹配，因此 TP = 2，FP = 1 (`Obama`（边界错误）)，FN = 1 (`Barack Obama`)，精确率 = 召回率 = F1 = 2/÷ 3 ≈ 0.67。边界稍有偏差就会被算作完全漏检，因此实体级分数通常低于词元准确率，也更能反映真实情况。

你不必自己实现这些指标： [`seqeval`](https://github.com/chakki-works/seqeval) 库可以根据 BIO 标签列表计算实体级精确率、召回率和 F1，既可以按实体类型分别计算，也可以计算总体结果：

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ 如果有多种实体类型，可以通过不同方式对各类型的分数求平均 (<em>微观</em> 平均会将所有实体放在一起计算； <em>宏观</em> 平均则为每种类型赋予相同权重)。如果某种罕见实体类型对你的应用特别重要，你会关注哪一种？

## ✍️ 示例笔记本：NER

在以下笔记本中继续学习：

* [使用 TensorFlow 进行 NER](NER-TF.ipynb)
* [使用 PyTorch 和 Transformers 进行 NER](NER-PyTorch.ipynb) ——微调一个小型预训练 Transformer (DistilBERT) 在 CoNLL-2003 的一个子集上

对于 PyTorch 笔记本，请在与 TensorFlow 课程不同的独立环境中使用 Python 3.11 或 3.12。在此文件夹中，使用以下命令创建环境 `python -m venv .venv` (检查 `python --version` 首先)。使用适用于你操作系统的命令安装课程所需的软件包：

| 操作系统 | 安装命令 |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS 或 Linux | `.venv/bin/python -m pip install -r requirements.txt` |

在 VS Code 或现有的 Jupyter 安装中打开笔记本，并选择此 `.venv` 环境的内核。请将笔记本的工作目录设为本课程文件夹。第一个笔记本单元也会运行 `%pip install -r requirements.txt`；没有任何隐藏的、未固定版本的安装步骤。首次下载软件包、数据集和模型时需要联网。默认实验使用 2,000 个训练句子训练 3 个 epoch，验证集和测试集各使用 500 个句子。

本课程将 NumPy 2 和 PyArrow 一起固定版本，因为当前的 PyArrow wheel 需要 NumPy 2。不要在课程的 Gensim 环境中安装这套软件包，因为该环境需要 NumPy 1。

**EXECUTED-FULL，2026-12-12:** 在 Linux Docker CPU 环境中，使用 Python 3.12.16、PyTorch 2.15.0、Transformers 5.26.0、Datasets 5.2.0、seqeval 1.2.2、NumPy 2.2.6 和 PyArrow 26.0.1，按照默认设置运行了全部 17 个代码单元。笔记本耗时 630.29 秒 (约 10.5 分钟)，使用 2 个计算线程，容器限制为 4 个 CPU。验证集实体精确率/召回率/F1 分数为 0.860/0.868/0.864；测试集实体 F1 为 0.829。验证集 token 准确率为 97.7%，而始终预测 `O`时为 83.6%。这些是一次设定随机种子的运行结果，不保证能够复现，也不是硬件基准测试。自定义句子的示例仍将 `Eiffel Tower` 误分类为组织。

在仓库根目录中，运行解码器回归测试： `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** 在相同环境中，全部四项测试均已通过，验证了本课程的代码片段和笔记本是否与 `seqeval`一致。若要使用已执行的副本和 JSON 报告重新运行整个笔记本，请使用 [笔记本测试工具](../../../etc/notebook-tests/README.md)；其执行依赖项与本课程的 requirements 文件相互独立。原生 Windows、macOS 和 GPU 训练 <strong>未运行</strong>: 本次检查仅使用了 Linux Docker CPU。TensorFlow 笔记本和可选挑战变体均未更改，也未重新运行。

**开放权重模型检查，2026-12-12.** 模型和分词器均可加载 `distilbert/distilbert-base-cased` ，使用指定的修订版本 `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`，并使用 safetensors 权重。 [发布方固定版本的模型卡](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) 和 [当前 Transformers 文档](https://huggingface.co/docs/transformers/model_doc/distilbert) 介绍了对 token 分类的支持。发布方未提供弃用或停止维护的日期，因此生命周期日期及未来六个月内的可用性 <strong>未经验证</strong>. 这是本地练习，并非对托管模型生命周期的批准。该数据集也固定到了修订版本 `3a0c0677d3177b6122fceed3239dda7a5de6a514`；使用前请查看其 [数据集卡和许可证](https://huggingface.co/datasets/tomaarsen/conll2003) 。

> **数据集.** `NER-TF.ipynb` 使用 Kaggle 上的 [命名实体识别标注语料库](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)进行训练。该文件 `ner_dataset.csv` 不在此仓库中：请从 Kaggle 下载，并在运行笔记本前将它放在笔记本旁边。

## 结论

NER 模型是一种 **token 分类模型**, 这意味着它可用于执行 token 分类。这是 NLP 中一项非常常见的任务，有助于识别文本中的特定实体，包括地点、姓名、日期等。

## 🚀 挑战

完成下面链接的作业，训练一个用于识别医学术语的命名实体识别模型，然后尝试在另一个数据集上使用它。

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## 复习与自主学习

阅读博客文章 [《循环神经网络的惊人效能》](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) 并按照该文章的“延伸阅读”部分进行学习，以加深理解。

## [作业](lab/README.md)

本课的作业要求你训练一个医学实体识别模型。你可以先按照本课所述训练 LSTM 模型，然后继续尝试使用 BERT Transformer 模型。请阅读 [说明](lab/README.md) 了解全部详情。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->