# Ethical and Responsible AI

You have almost finished this course, and I hope that by now you clearly see that AI is based on a number of formal mathematical methods that allow us to find relationships in data and train models to replicate some aspects of human behavior. At this point in history, we consider AI to be a very powerful tool to extract patterns from data, and to apply those patterns to solve new problems.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

However, in science fiction we often see stories where AI presents a danger to humankind. Usually those stories are centered around some sort of AI rebellion, when AI decides to confront human beings. This implies that AI has some sort of emotion or can take decisions unforeseen by its developers.

The real risks are more ordinary. Many models in this course use numerical computation to learn patterns, while other AI systems use symbolic rules. Either kind can cause harm through misuse, or through mistakes and design choices, even when nobody intends harm.

## Principles of Responsible AI

To avoid this accidental or purposeful misuse of AI, Microsoft states the important [Principles of Responsible AI](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). The six principles are:

* **Fairness**: AI systems should treat all people fairly. A hiring model trained on past hiring decisions can repeat past discrimination. Check the training data and the results for different groups of people, and involve the people who are affected. Balancing the data alone does not make a system fair.
* **Reliability and safety**: AI systems should perform reliably and safely. Models make mistakes, and they can behave differently on data that is unlike the data they were tested on. Test the model in the setting where it will be used. Think about how it could fail, and add safeguards that match the possible harm. A model's score is not always a true probability: a model that says "90% sure" may be right less often than 90% of the time.
* **Privacy and security**: AI systems should be secure and respect privacy. A model can memorize parts of its training data and reveal them later. Collect only the sensitive data you need, control who can access it, and review the risks for the whole life of the system. Training a model on data does not make that data private.
* **Inclusiveness**: AI systems should empower everyone and engage all people, regardless of their backgrounds. Involve people with different needs and backgrounds, including people with disabilities, when you design and test a system. Check that it is accessible and that it works well for groups that appear rarely in the data.
* **Transparency**: AI systems should be understandable. Tell people when AI is used, what it is for, and what its limits are. An interpretable model is one whose decisions people can explain. That helps, but it does not show by itself that a system is safe or fair.
* **Accountability**: People should be accountable for AI systems. Decide which people and organizations are responsible for decisions, for monitoring, and for fixing problems. Human oversight only works when those people have the authority to challenge or correct a result. Adding a person to a workflow is not enough.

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

Take this [Learn module](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) to learn more about responsible AI.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ai/quiz/48/)
