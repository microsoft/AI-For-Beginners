# 预训练大型语言模型

在我们之前的所有任务中，我们都使用带标签的数据集训练神经网络来执行特定任务。对于 BERT 等大型 Transformer 模型，我们以自监督的方式进行语言建模来构建语言模型，然后通过进一步的领域特定训练，使其适用于特定的下游任务。不过，已有证据表明，大型语言模型即使没有任何领域特定训练，也能解决许多任务。能够做到这一点的一类模型称为 **GPT**: 生成式预训练 Transformer。

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## 文本生成与困惑度

神经网络无需下游训练就能执行通用任务这一想法，在 [《语言模型是无监督的多任务学习者》](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) 论文中有所阐述。其核心思想是，许多其他任务都可以建模为 <strong>文本生成</strong>, 因为理解文本本质上意味着能够生成文本。由于模型是在涵盖人类知识的大量文本上训练的，它也会掌握广泛主题的知识。

> 理解文本并能够生成文本，也意味着对我们周围的世界有所了解。人们在很大程度上也是通过阅读来学习的，GPT 网络在这方面与人类似。

文本生成网络通过预测下一个词的概率来工作 $$P(w_N)$$ 然而，下一个词的无条件概率等于该词在文本语料库中的出现频率。GPT 能够给出下一个词的 <strong>条件概率</strong> ，即在给定前面词语的情况下： $$P(w_N | w_{n-1}, ..., w_0)$$

> 有关概率的更多内容，请参阅我们的 [面向初学者的数据科学课程](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

语言生成模型的质量可以用 <strong>困惑度</strong>. 这是一种内在指标，可以让我们在没有特定任务数据集的情况下衡量模型质量。它基于以下概念： <em>句子的概率</em> ——模型会为可能真实存在的句子赋予较高概率 (（也就是说，模型不会对它感到 <strong>困惑</strong> ）)，而对那些意义不太合理的句子赋予较低概率 (例如 *它能做什么吗?*)。将真实文本语料库中的句子提供给模型时，我们希望它们具有较高概率和较低的 <strong>困惑度</strong>. 从数学上讲，它定义为测试集概率倒数的归一化值：
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**你可以使用以下工具尝试文本生成： [Write With Transformer，这是一个由 Hugging Face 提供、运行旧版 GPT-2 模型的演示](https://transformer.huggingface.co/doc/gpt2-large)**. 这是一个较旧的演示，因此有时可能运行缓慢或无法使用。在此编辑器中，你可以先输入文本，然后按下 **[TAB]** 它会为你提供几个续写选项。如果选项太短或不满意，请再次按下 [TAB] ，你就会看到更多选项，其中包括更长的文本片段。

## GPT 是一个模型系列

GPT 并非单一模型，而是由 [OpenAI](https://openai.com). 

开发和训练的一系列模型。以下是三个历史示例，它们展示了该系列的发展历程，并非对当今应使用哪种模型的建议：

| [GPT-2](https://openai.com/index/better-language-models/) (于 2019 年发布) | [GPT-3](https://arxiv.org/abs/2005.14165) (于 2020 年介绍) | [GPT-4](https://arxiv.org/abs/2303.08774) (于 2023 年发布) |
| -- | -- | -- |
| 一种基于大型 Transformer 的语言模型，拥有 15 亿个参数，使用包含 800 万个网页的数据集训练而成。 | 一种自回归语言模型 (它根据前面的词预测每个下一个词) 拥有 1750 亿个参数。 | 一种多模态模型，可接收图像和文本输入，并生成文本输出。其技术报告未披露模型规模。 |

这些数据来自所链接的公告、论文和报告。由于 GPT-4 报告没有提供模型规模，因此请将任何引用的 GPT-4 参数数量视为未经证实的信息。

## 在本地运行模型或调用托管部署

使用语言模型有两种方式：

* <strong>本地模型</strong>: 模型在你自己的计算机上运行。本课中的 [示例笔记本](GPT-PyTorch.ipynb) 采用这种方式：它会下载 [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M)，这是一个小型开放模型 (拥有 3.62 亿个参数，采用 Apache-2.0 许可证) 该模型经过训练，可以预测文本中的下一个词，并通过 Hugging Face `transformers` 库运行它。OpenAI 最初的 GPT (“GPT-1”，2018 年) 是这一系列模型的历史起点，但它太小，无法按照笔记本中的提示运行。你不需要 Azure 帐户、订阅或 API 密钥。
<em> <strong>托管模型</strong>: 云服务会替你运行模型。在 Microsoft Foundry 中，你可以创建一个 </em>部署* (即一个具有名称的模型终结点) 并在你自己的 Azure 订阅中通过名称调用它。这种方式是可选的，需要 Azure 订阅，也可能产生费用。该服务会按照 [公布的退役计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)停用模型，因此你在论文或旧教程中看到的模型可能已不再提供。请检查部署所使用的模型和版本，以及其退役时间。

可选内容：在自己的计算机上运行小型模型，使用 [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md)，或尝试使用托管部署，借助 [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## 提示工程

由于 GPT 使用海量数据进行训练，以理解语言和代码，因此它会根据输入 (提示)生成输出。提示是 GPT 的输入或查询，其中包含向模型提供的任务指令。要获得理想的结果，需要设计最有效的提示，包括选择恰当的词语、格式、短语，甚至符号。这种方法称为 [提示工程](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[本文档](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) 提供了有关提示工程的更多信息。

## ✍️ 示例笔记本： [体验 GPT 风格的模型](GPT-PyTorch.ipynb)

通过以下笔记本继续学习：

* [使用小型 GPT 风格模型和 Hugging Face Transformers 生成文本](GPT-PyTorch.ipynb)

## 总结

新一代通用预训练语言模型不仅能够建模语言结构，还包含大量自然语言内容。因此，它们可以有效地用于零样本或少样本场景下的一些 NLP 任务。

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->