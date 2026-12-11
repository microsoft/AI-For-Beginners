# Ethical and Responsible AI

You have almost finished this course, and I hope that by now you clearly see that AI is based on a number of formal mathematical methods that allow us to find relationships in data and train models to replicate some aspects of human behavior. At this point in history, we consider AI to be a very powerful tool to extract patterns from data, and to apply those patterns to solve new problems.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

However, in science fiction we often see stories where AI presents a danger to humankind. Usually those stories are centered around some sort of AI rebellion, when AI decides to confront human beings. This implies that AI has some sort of emotion or can take decisions unforeseen by its developers.

Many models in this course use numerical computation to learn patterns, while other AI systems use symbolic rules. Both can cause harm through misuse or through errors and design choices, even without malicious intent.

## Principles of Responsible AI

To avoid this accidental or purposeful misuse of AI, Microsoft states the important [Principles of Responsible AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). The following concepts underpin these principles:

* **Fairness**: A hiring model trained on historical decisions can reproduce past discrimination. Examine data, outcomes, and error rates across relevant groups, with input from affected people. Balancing data alone does not guarantee fairness.
* **Reliability and safety**: Models can make mistakes and may behave differently outside their test data. Evaluate performance in the intended setting, test foreseeable failures, and design safeguards appropriate to the potential harm. Not all model outputs are probabilities, and probabilities are not necessarily well calibrated.
* **Privacy and security**: Training data can sometimes be memorized or exposed. Minimize sensitive data, protect access, and assess privacy and security risks throughout the system's lifecycle; training a model does not automatically make data private.
* **Inclusiveness**: Involve people with different needs and backgrounds, including people with disabilities, when designing and evaluating systems. Check accessibility and whether the system works for groups underrepresented in the data.
* **Transparency**: Explain when AI is used, its intended purpose, and important limitations. Interpretability can help people understand a system, but it does not by itself establish that the system is safe or fair.
* **Accountability**: Identify the people and organizations responsible for decisions, monitoring, and remedies. Meaningful human oversight needs clear authority and a way to challenge or correct outcomes; simply adding a person to a workflow is not enough.

## Tools for Responsible AI

Microsoft has developed the [Responsible AI Toolbox](https://github.com/microsoft/responsible-ai-toolbox) which contains a set of tools:

* Interpretability Dashboard (InterpretML)
* Fairness Dashboard (FairLearn)
* Error Analysis Dashboard
* Responsible AI Dashboard that includes

   - EconML - tool for Causal Analysis, which focuses on what-if questions
   - DiCE - tool for Counterfactual Analysis allows you to see which features need to be changed to affect the decision of the model

For more information about AI Ethics, please visit [this lesson](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) on the Machine Learning Curriculum which includes assignments.

## Review & Self Study

Take this [Learn Path](https://docs.microsoft.com/learn/modules/responsible-ai-principles/?WT.mc_id=academic-77998-cacaste) to learn more about responsible AI.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ai/quiz/48/)
