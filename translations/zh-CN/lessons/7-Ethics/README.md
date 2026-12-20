# 合乎伦理且负责任的 AI

你即将完成本课程，希望现在你已经清楚地认识到，AI 建立在多种形式化数学方法之上，这些方法使我们能够发现数据中的关系，并训练模型来模拟人类行为的某些方面。在当下，我们认为 AI 是一种非常强大的工具，可用于从数据中提取模式，并运用这些模式解决新问题。

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

然而，在科幻作品中，我们经常会看到 AI 对人类构成威胁的故事。这些故事通常围绕某种 AI 叛变展开，即 AI 决定与人类对抗。这意味着 AI 具有某种情感，或者能够做出开发者未曾预料到的决定。

现实中的风险要平常得多。本课程中的许多模型通过数值计算来学习模式，而其他 AI 系统则使用符号规则。无论是哪一种，都可能因滥用、错误或设计选择而造成伤害，即使没有人有意为之。

## 负责任 AI 的原则

为避免有意或无意地滥用 AI，Microsoft 提出了重要的 [负责任 AI 的原则](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste)。这六项原则是：

* <strong>公平性</strong>: AI 系统应公平地对待所有人。根据以往招聘决策训练的招聘模型可能会重蹈过去歧视的覆辙。请检查训练数据和不同人群的结果，并让受影响的人参与其中。仅仅平衡数据并不能让系统变得公平。
* <strong>可靠性与安全性</strong>: AI 系统应可靠且安全地运行。模型会出错，而且在与测试数据不同的数据上可能会表现不同。请在模型实际使用的环境中进行测试。考虑模型可能出现的故障，并采取与潜在危害相称的防护措施。模型的分数并不总是真实概率：一个声称“有 90% 把握”的模型，正确率可能不到 90%。
* <strong>隐私与安全</strong>: AI 系统应安全可靠并尊重隐私。模型可能会记住部分训练数据，并在之后将其泄露。只收集所需的敏感数据，控制访问权限，并审查系统整个生命周期中的风险。用数据训练模型并不会让这些数据变得私密。
* <strong>包容性</strong>: AI 系统应赋能所有人，并让所有人都能参与其中，不论其背景如何。在设计和测试系统时，应让拥有不同需求和背景的人参与其中，包括残障人士。请检查系统是否易于使用，并能否为在数据中很少出现的群体提供良好支持。
* <strong>透明度</strong>: AI 系统应易于理解。应告知人们何时使用了 AI、它的用途是什么，以及它有哪些局限。可解释模型是指人们能够说明其决策依据的模型。这固然有帮助，但本身并不能证明系统安全或公平。
* <strong>问责制</strong>: 人们应对 AI 系统负责。明确哪些个人和组织负责决策、监控和解决问题。只有在相关人员有权质疑或纠正结果时，人工监督才会有效。仅仅在工作流程中加入一个人是不够的。

## 负责任 AI 工具

Microsoft 开发了 [Responsible AI Toolbox](https://github.com/microsoft/responsible-ai-toolbox) ，其中包含一系列工具：

* Interpretability Dashboard (InterpretML)
* Fairness Dashboard (FairLearn)
* Error Analysis Dashboard
* Responsible AI Dashboard，其中包括

   - EconML——用于因果分析的工具，重点关注假设情境问题
   - DiCE——用于反事实分析的工具，可帮助你了解需要更改哪些特征才能影响模型的决策

有关 AI 伦理的更多信息，请访问 [本课程](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) Machine Learning Curriculum 上的课程，其中包含作业。

## 复习与自主学习

学习此 [学习模块](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) 进一步了解负责任 AI。

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->