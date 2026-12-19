# Big Pre-Trained Language Models

For all the tasks wey we don do before now, we dey train neural network to do one particular task with labeled dataset. With big transformer models, like BERT, we dey use language modeling for self-supervised way to build language model, then we dey specialize am for particular downstream task with more training wey focus on that domain. But dem don show say big language models fit solve plenty tasks even without ANY training wey focus on one domain. Dem dey call one group of models wey fit do this **GPT**: Generative Pre-Trained Transformer.

## [Quiz before lesson](https://ff-quizzes.netlify.app/en/ai/quiz/39)

## Text Generation and Perplexity

Dem present the idea say neural network fit do general tasks without downstream training for [Language Models are Unsupervised Multitask Learners](https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf) paper. The main idea na say dem fit model plenty other tasks with **text generation**, because to understand text, you need to fit produce am. Since dem train the model with plenty text wey contain human knowledge, e come sabi plenty different topics too.

> To understand text and fit produce am, person need know something about the world around us too. People dey learn plenty things by reading, and GPT network dey similar for this way.

Text generation networks dey work by predicting the probability of the next word $$P(w_N)$$ But the unconditional probability of the next word na the same as how often the word dey show for the text corpus. GPT fit give us **conditional probability** of the next word, based on the ones wey come before am: $$P(w_N | w_{n-1}, ..., w_0)$$

> You fit read more about probabilities for our [Data Science for Beginners Curriculum](https://github.com/microsoft/Data-Science-For-Beginners/tree/main/1-Introduction/04-stats-and-probability)

We fit define the quality of language generation model with **perplexity**. Na metric wey come from inside the model, and e let us measure model quality without any dataset wey focus on one task. E dey based on the idea of *probability of a sentence* — the model dey give high probability to sentence wey fit be real (that is, the model no dey **perplexed** by am), and e dey give low probability to sentences wey no make too much sense (for example *E fit do wetin?*). When we give our model sentences from real text corpus, we expect say dem go get high probability and low **perplexity**. For mathematics, dem define am as the inverse probability of the test set, wey dem don normalize:
$$
\mathrm{Perplexity}(W) = \sqrt[N]{1\over P(W_1,...,W_N)}
$$ 

**You fit try text generation with [Write With Transformer, a Hugging Face demo wey dey run the older GPT-2 models](https://transformer.huggingface.co/doc/gpt2-large)**. Na old demo, so e fit slow or no dey work sometimes. For this editor, you go start to write your text, then press **[TAB]** go show you some options to complete am. If dem too short, or you no like dem, press [TAB] again, and you go get more options, including longer text.

## GPT Na One Family

GPT no be one model by itself, but na collection of models wey [OpenAI](https://openai.com). 

Here na three examples from history. Dem show how the family grow, and dem no be recommendations for which model to use today:

| [GPT-2](https://openai.com/index/better-language-models/) (dem announce am for 2019) | [GPT-3](https://arxiv.org/abs/2005.14165) (dem describe am for 2020) | [GPT-4](https://arxiv.org/abs/2303.08774) (dem report am for 2023) |
| -- | -- | -- |
| Na big language model wey transformer be the base, e get 1.5 billion parameters, and dem train am with dataset of 8 million web pages. | Na autoregressive language model (e dey predict each next word from the words wey come before am) wey get 175 billion parameters. | Na multimodal model wey dey accept image and text as input, then e dey produce text as output. E no show the model size for the technical report. |

The figures come from the announcement, paper and report wey the links point to. Since the GPT-4 report no give the size, no treat any parameter count wey you see for GPT-4 as confirmed.

## Run model for your computer or call hosted deployment

You fit work with language model in two ways:

* **Local model**: The model dey run for your own computer. The [example notebook](GPT-PyTorch.ipynb) for this lesson use this method: e dey download [`HuggingFaceTB/SmolLM2-360M`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M), one small open model (wey get 362 million parameters and Apache-2.0 license) wey dem train to predict the next word for text, and e dey run am with the Hugging Face `transformers` library. The original OpenAI GPT ("GPT-1", 2018) na where the history start, but e too small to follow the notebook prompts. You no need Azure account, subscription or API key.
* **Hosted model**: Cloud service dey run the model for you. For Microsoft Foundry, you go create *deployment* (one model endpoint wey get name) for your own Azure subscription, then you go call am by name. You no must use this method; e need Azure subscription and e fit cost money. The service dey retire models based on one [published retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule), so dem fit don stop to offer model wey you read about for paper or old tutorial. Check which model and version your deployment dey use, and when dem go retire am.

Optional extras: run small model for your computer with [Foundry Local](../../X-Extras/X2-FoundryLocal/README.md), or try hosted deployment with [Microsoft Foundry](../../X-Extras/X3-Foundry/README.md).

## Prompt Engineering

Because dem don train GPT with plenty data to understand language and code, e dey provide outputs based on inputs (prompts). Prompts na GPT inputs or queries wey you dey use to give models instructions about the tasks wey you want make dem do next. To get the result wey you want, you need the most effective prompt, and that one involve choosing the right words, formats, phrases or even symbols. Dem dey call this approach [Prompt Engineering](https://learn.microsoft.com/en-us/shows/ai-show/the-basics-of-prompt-engineering-with-azure-openai-service?WT.mc_id=academic-77998-bethanycheum)

[This documentation](https://learn.microsoft.com/en-us/azure/foundry/openai/concepts/prompt-engineering?WT.mc_id=academic-77998-bethanycheum) go give you more information about prompt engineering.

## ✍️ Example Notebook: [Try one GPT-style model](GPT-PyTorch.ipynb)

Continue your learning with these notebooks:

* [Generate text with small GPT-style model and Hugging Face Transformers](GPT-PyTorch.ipynb)

## Conclusion

New general pre-trained language models no just model how language dey work; dem also contain plenty natural language. So, dem fit help solve some NLP tasks well when you use zero-shot or few-shot settings.

## [Quiz after lesson](https://ff-quizzes.netlify.app/en/ai/quiz/40)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->