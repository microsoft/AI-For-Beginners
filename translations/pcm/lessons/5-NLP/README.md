# How Computers Dey Process Human Language

![Summary of NLP tasks inside one doodle](../../../../translated_images/pcm/ai-nlp.b22dcb8ca4707cea.webp)

For dis section, we go focus on how to use Neural Networks to handle tasks wey relate to **Processing of Natural Language (NLP)**. Plenty NLP problems dey wey we want make computers fit solve:

* **Text classification** na one common classification problem wey concern text sequences. Examples na to classify email messages as spam or no-spam, or group articles as sports, business, politics, and so on. Plus, when we dey develop chat bots, many times we need understand wetin user wan talk -- for dis case, we dey deal with **intent classification**. Many times, intent classification need make we handle plenty categories.
* **Sentiment analysis** dey identify the feeling wey text show. E fit be classification task (for example, positive or negative) or e fit be regression task (wey dey predict one continuous score). For **aspect-based sentiment analysis** (ABSA), we dey link feeling to different aspects, for example: *For dis restaurant, I like the food, but the atmosphere no good at all*.
* **Named Entity Recognition** (NER) na the problem of picking out particular entities from text. For example, we fit need understand say for the phrase *I need fly go Paris tomorrow* the word *tomorrow* mean DATE, and *Paris* na LOCATION.  
* **Keyword extraction** be like NER, but we need automatically pick out words wey matter to the sentence meaning, without training beforehand for particular entity types.
* **Text clustering** fit help when we wan group similar sentences together, for example, similar requests inside technical support chats.
* **Question answering** na when model fit answer one particular question. The model dey receive one text passage and one question as input, then e need show the place for the text wey contain the answer (or, sometimes, generate the answer text).
* **Text Generation** na when model fit generate new text. We fit see am as classification task wey dey predict the next letter/word based on some *text prompt*. Advanced text generation models, wey people dey call large language models (one example na the GPT family; see [lesson 20](./20-LangModels/README.md)), fit solve other NLP tasks like classification too, by using one technique wey dem dey call [prompt programming](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) or [prompt engineering](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Text summarization** na technique wey we use when we want computer to "read" long text and summarize am in a few sentences.
* **Machine translation** fit be seen as combining understanding of text for one language with generating text for another language.

At first, dem dey solve most NLP tasks with traditional methods like grammars. For example, for machine translation, parsers dey change the original sentence into syntax tree, then dem dey extract higher-level semantic structures to show the sentence meaning. Dem dey use dis meaning and the grammar of the target language to generate the result. Today, neural networks dey solve plenty NLP tasks more effectively.

> Many classical NLP methods dey inside [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) Python library. One very useful [NLTK Book](https://www.nltk.org/book/) dey available online, and e explain how to solve different NLP tasks with NLTK.

For our course, we go mostly focus on using Neural Networks for NLP, and we go use NLTK when e need.

We don already learn how to use neural networks with tabular data and images. The main difference between those data types and text na say text be sequence wey fit get different lengths, but image input size dey known from the start. Convolutional networks fit pick out patterns from input data, but patterns for text dey more complex. For example, negation fit dey far away from the subject by any number of words (for example, *I no like oranges*, compared with *I no like those big colorful tasty oranges*), but we still need interpret both as one pattern. So, to handle language, we need introduce new types of neural networks, like *recurrent networks* and *transformers*.

## Install Libraries

The PyTorch requirements (`requirements-pytorch.txt`) and TensorFlow requirements (`requirements-tf.txt`) don change for these notebooks. In particular:

* The PyTorch notebooks no longer dey use `torchtext`, wey [development don stop](https://docs.pytorch.org/text/stable/). Dem dey load data and build vocabularies with the small `nlpdata.py` helper inside each lesson folder, and the GloVe vectors inside the embeddings notebook come from `gensim.downloader`.
* The TensorFlow notebooks dey use Keras 3 with the versions pinned inside [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). The file no include Hugging Face Transformers: [Transformers v5 don remove the TensorFlow backend](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), so the TensorFlow transformer notebook dey build its own transformer block and no fine-tune Hugging Face BERT models; use the PyTorch notebook for that.
* `tensorflow_text` no get Windows wheels, so dem dey install am for Linux and macOS only. None of the TensorFlow notebooks need am.
* `tensorflow-datasets` imports `importlib_resources` but e only declare am for Python versions below 3.9, so this file and the course requirements list am. Dem also pin PyArrow 25.0.0 to keep compatibility with the course NumPy 1.26 environment. The root requirements now dey use the same TensorFlow 2.21 family; older TensorFlow 2.17 environments fit get protobuf conflict (see [troubleshoot.md](../../troubleshoot.md)).
* The TensorFlow named entity recognition notebook need the `ner_dataset.csv` file from [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), wey you must download put inside the notebook folder.

Use one isolated environment and check the dependencies for the notebook wey you choose. The two frameworks get separate requirements.

**EXECUTED-FULL:** We install the current TensorFlow requirements together with the course and Binder requirements inside Linux Docker, using Python 3.11.18 and 3.12.16, NumPy 1.26.4, and SciPy 1.13.1. From the repository root, `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` pass all eight offline checks, including dataset preparation, tokenization, training, and model saving.

**EXECUTED-SMOKE:** We install earlier versions of these requirements on Python 3.13, where the six TensorFlow Datasets notebooks and seven PyTorch notebooks run through their first six code cells.

**NOT RUN:** We no run the NLP notebooks from start to finish again on the updated stack. Some of dem dey download datasets or pretrained models (the embeddings notebook dey download about 1.7 GB), and dis fit need plenty disk space and network access.

> You fit try NLP with TensorFlow on [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Notes about the PyTorch helper code

The PyTorch helpers dey reserve index 0 for padding and index 1 for unknown words inside their dataset vocabulary. When you use external vocabulary without `<unk>`, provide one `unk` index for `encode` and make sure say the model get one matching embedding row. The reported epoch loss na the sample-weighted average of scalar batch losses; divide sum-reduced losses by the number of examples.

## GPU Warning

For dis section, some examples go train quite large models.
* **Use Computer Wey Get GPU**: E better make you run your notebooks on computer wey get GPU, so you no go wait too long when you dey work with large models.
* **GPU Memory Limits**: When you run am on GPU, sometimes GPU memory fit finish, especially when you dey train large models.
* **GPU Memory Use**: The amount of GPU memory wey training use depend on different things, including the minibatch size.
* **Reduce Minibatch Size**: If GPU memory cause problem for you, try reduce the minibatch size for your code as one possible solution.
* **Freeing TensorFlow GPU Memory**: Older TensorFlow versions fit fail to release GPU memory properly when you train plenty models inside one Python kernel. To manage GPU memory use well, you fit set TensorFlow to allocate GPU memory only when e need am.
* **Add Code**: To make TensorFlow increase GPU memory allocation only when e need am, add this code to your notebooks:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

If you wan learn about NLP from the classic ML point of view, visit [this set of lessons](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## For Dis Section
For dis section, we go learn about:

* [How to represent text as tensors](13-TextRep/README.md)
* [Word Embeddings](14-Embeddings/README.md)
* [Language Modeling](15-LanguageModeling/README.md)
* [Recurrent Neural Networks](16-RNN/README.md)
* [Generative Networks](17-GenerativeNetworks/README.md)
* [Transformers](18-Transformers/README.md)
* [Named Entity Recognition](19-NER/README.md)
* [Pre-Trained Large Language Models](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->