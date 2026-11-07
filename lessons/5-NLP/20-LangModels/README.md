# Pre-Trained Large Language Models

In all of our previous tasks, we were training a neural network to perform a certain task using labeled dataset. With large transformer models, such as BERT, we use language modelling in self-supervised fashion to build a language model, which is then specialized for specific downstream task with further domain-specific training. However, it has been demonstrated that large language models can also solve many tasks without ANY domain-specific training. A family of models capable of doing that is called **GPT**: Generative Pre-Trained Transformer.

## [Pre-lecture quiz](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Text Generation and Perplexity

The idea of a neural network being able to do general tasks without downstream training is presented in [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) paper. The main idea is the many other tasks can be modeled using **text generation**, because understanding text essentially means being able to produce it. Because the model is trained on a huge amount of text that encompasses human knowledge, it also becomes knowledgeable about wide variety of subjects.

> Understanding and being able to produce text also entails knowing something about the world around us. People  also learn by reading to the large extent, and GPT network is similar in this respect.

Text generation networks work by predicting probability of the next word $$P(w_N)$$ However, unconditional probability of the next word equals to the frequency of the this word in the text corpus. GPT is able to give us **conditional probability** of the next word, given the previous ones: $$P(w_N | w_{n-1}, ..., w_0)$$

> You can read more about probabilities in our [Data Science for Beginners Curriculum](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

Quality of language generating model can be defined using **perplexity**. It is intrinsic metric that allows us to measure the model quality without any task-specific dataset. It is based on the notion of *probability of a sentence* - the model assigns high probability to a sentence that is likely to be real (i.e. the model is not **perplexed** by it), and low probability to sentences that make less sense (eg. *Can it does what?*). When we give our model sentences from real text corpus, we would expect them to have high probability, and low **perplexity**. Mathematically, it is defined as normalized inverse probability of the test set:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**You can experiment with text generation using [Write With Transformer, a Hugging Face demo that runs the older GPT-2 models](https://transformer.huggingface.co/doc/gpt2-large)**. It is an older demo, so it may be slow or unavailable at times. In this editor, you start writing your text, and pressing **[TAB]** will offer you several completion options. If they are too short, or you are not satisfied with them - press [TAB] again, and you will have more options, including longer pieces of text.

## GPT is a Family

GPT is not a single model, but rather a collection of models developed and trained by [OpenAI](https://openai.com). 

Here are three historical examples. They show how the family grew, and they are not recommendations of a model to use today:

| [GPT-2](https://openai.com/index/better-language-models/) (announced 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (described 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (reported 2023) |
| -- | -- | -- |
| A large transformer-based language model with 1.5 billion parameters, trained on a dataset of 8 million web pages. | An autoregressive language model (it predicts each next word from the words before it) with 175 billion parameters. | A multimodal model that accepts image and text inputs and produces text outputs. Its technical report does not disclose the model size. |

The figures come from the linked announcement, paper and report. Because the GPT-4 report gives no size, treat any parameter count you see quoted for GPT-4 as unverified.

## Run a model locally or call a hosted deployment

There are two ways to work with a language model:

* **Local model**: The model runs on your own computer. The [example notebook](GPT-PyTorch.ipynb) in this lesson takes this route: it downloads [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), a small open model (362 million parameters, Apache-2.0 license) that is trained to predict the next word of a text, and runs it with the Hugging Face `transformers` library. The original OpenAI GPT ("GPT-1", 2018) is the historical starting point, but it is too small to follow the notebook's prompts. You need no Azure account, subscription or API key.
* **Hosted model**: A cloud service runs the model for you. In Microsoft Foundry you create a *deployment* (a named model endpoint) in your own Azure subscription and call it by name. This route is optional, needs an Azure subscription and may cost money. The service retires models on a [published retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), so a model you read about in a paper or an older tutorial may no longer be offered. Check which model and version your deployment uses and when it retires.

Optional extras: run a small model on your computer with [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md), or try a hosted deployment with [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Prompt Engineering

Because GPT has been trained on a vast volumes of data to understand language and code, they provide outputs in response to inputs (prompts). Prompts are GPT inputs or queries whereby one provides instructions to models on tasks they next completed. To elicit a desired outcome, you need the most effective prompt which involves selecting the right words, formats, phrases or even symbols. This approach is [Prompt Engineering](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[This documentation](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) provides you with more information on prompt engineering.

## ✍️ Example Notebook: [Playing with a GPT-style model](GPT-PyTorch.ipynb)

Continue your learning in the following notebooks:

* [Generating text with a small GPT-style model and Hugging Face Transformers](GPT-PyTorch.ipynb)

## Conclusion

New general pre-trained language models do not only model language structure, but also contain vast amount of natural language. Thus, they can be effectively used to solve some NLP tasks in zero-shop or few-shot settings.

## [Post-lecture quiz](https://ff-quizzes.netlify.app/en/ai/quiz/40)
