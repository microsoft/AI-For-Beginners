# 遗传算法

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/41)

<strong>遗传算法</strong> (GA) 基于一种 <strong>进化方法</strong> 来实现人工智能，其中候选解群体会不断进化，以搜索优质解。遗传算法无法保证得到最优结果。该方法于 1975 年由 [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

遗传算法基于以下理念：

* 问题的有效解可以表示为 <strong>基因</strong>
* <strong>交叉</strong> 允许我们将两个解组合起来，从而获得一个新的有效解
* <strong>选择</strong> 用于通过某种 <strong>适应度函数</strong>
* <strong>变异</strong> 用于打破优化过程的稳定状态，帮助我们摆脱局部最小值

如果你想实现遗传算法，需要具备以下条件：

 * 找到一种方法，用 <strong>基因</strong> g&in;&Gamma;
 * 在基因集合 &Gamma; 上，我们需要定义 <strong>适应度函数</strong> fit： &Gamma;&rightarrow;**R**. 函数值越小，解越好。
 * 定义 <strong>交叉</strong> 机制，将两个基因组合起来，得到一个新的有效解；交叉： &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * 定义 <strong>变异</strong> 机制；变异： &Gamma;&rightarrow;&Gamma;.

在许多情况下，交叉和变异都是相当简单的算法，用于处理表示为数值序列或位向量的基因。

遗传算法的具体实现因情况而异，但整体结构如下：

1. 选择初始群体 G&subset;&Gamma;
2. 随机选择一个在此步骤中要执行的操作：交叉或变异
3. <strong>交叉</strong>:
  * 随机选择两个基因 g<sub>1</sub>, g<sub>2</sub> &in; G
  * 计算交叉结果 g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * 如果 fit(g)<fit(g<sub>1</sub>) 或 fit(g)<fit(g<sub>2</sub>) ——用 g 替换群体中对应的基因。
4. <strong>变异</strong> ——选择随机基因 g&in;G，并用 mutate 替换它(g)
5. 从第 2 步开始重复，直到 fit 的值足够小，或达到步骤数上限。

## 典型任务

遗传算法通常用于解决以下任务：

1. 排程优化
1. 最优装箱
1. 最优切割
1. 加速穷举搜索

## ✍️ 练习：遗传算法

继续学习以下笔记本：

前往 [此笔记本](Genetic.ipynb) 查看两个遗传算法应用示例：

1. 公平分配宝藏
1. 八皇后问题

## 总结

遗传算法可用于解决许多问题，包括物流和搜索问题。该领域受到心理学与计算机科学交叉研究的启发。 

## 🚀 挑战

“遗传算法很容易实现，但其行为却难以理解。” [来源](https://wikipedia.org/wiki/Genetic_algorithm) 做一些研究，寻找一个遗传算法的实现示例，例如求解数独谜题，并用草图或流程图说明其工作原理。

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## 复习与自学

观看 [这部精彩的视频](https://www.youtube.com/watch?v=qv6UVOQ0F44) 视频介绍了计算机如何使用经过遗传算法训练的神经网络学习玩超级马里奥。我们将在下一节中进一步了解计算机学习玩这类游戏 [的相关内容](../22-DeepRL/README.md).

## [作业：丢番图方程](Diophantine.ipynb)

你的目标是求解所谓的 <strong>丢番图方程</strong> ——具有整数根的方程。例如，考虑方程 a+2b+3c+4d=30。你需要找到满足该方程的整数根。

*本作业的灵感来自 [这篇文章](https://habr.com/post/128704/).*

提示：

1. 你可以将根的取值范围设为 [0;30]
1. 可以考虑使用根值列表作为基因

使用 [Diophantine.ipynb](Diophantine.ipynb) 作为起点。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->