# Modelin Lẹ́ńgweji

Semantic embeddings, like Word2Vec and GloVe, na actually the first step towards **modelin lẹ́ńgweji** - wey dey create models wey somehow *understand* (or *represent*) the nature of the language.

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ai/quiz/29)

The main idea for modelin lẹ́ńgweji na to train dem with unlabeled datasets without supervision. This one important because plenty unlabeled text dey available, but the amount of labeled text go always depend on how much effort we fit put for labeling. Most times, we fit build language models wey fit **predict missing words** for the text, because e easy to mask one random word for text and use am as training sample.

## Training Embeddings

For our examples before, we use semantic embeddings wey dem don train already, but e dey interesting to see how dem fit train those embeddings. Several ideas fit work:

* **N-Gram** modelin lẹ́ńgweji, where we predict one token by checking N tokens wey come before am (N-gram)
* **Continuous Bag-of-Words** (CBoW), where we predict the token for the middle $W_0$ inside one sequence of tokens $W_{-N}$, ..., $W_N$.
* **Skip-gram**, where we predict a set of tokens wey dey near am {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} from the token for the middle $W_0$.

![image from paper about how to turn words into vectors](../../../../../translated_images/pcm/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Image from [this paper](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Example Notebooks: Train CBoW model

Continue your learning with these notebooks:

* [Train CBoW Word2Vec with TensorFlow](CBoW-TF.ipynb)
* [Train CBoW Word2Vec with PyTorch](CBoW-PyTorch.ipynb)

## Train Word2Vec and FastText with Gensim

After you write your own training loop, try one library wey go handle the loop for you. [Train Word2Vec and FastText with Gensim](Embeddings-Gensim.ipynb), wey @pravin-python contribute originally, dey train CBoW, skip-gram and FastText embeddings with AG News. E dey check similar words, show the vectors visually, save dem and load dem back, and compare frozen and fine-tuned embeddings inside one news classifier.

Use Python 3.11 or 3.12 with Gensim 4.4.0. Install this notebook [requirements](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) inside another environment; the file keep NumPy 1.26.4 and SciPy 1.17.1 together. Full CPU runs for Linux Docker on 2026-12-12 take 143 seconds with Python 3.11.18 and 151 seconds with Python 3.12.16, using four CPUs and the default data and training settings. These na measurements, no be time limits; other machines fit take longer. The notebook explain how e dey handle articles wey no get any known words.

## Conclusion

For the lesson before, we don see say word embeddings dey work like magic! Now we know say e no too hard to train word embeddings, and if we need am, we suppose fit train our own word embeddings for text wey concern one particular field. 

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Review and Self Study

* [Official PyTorch tutorial on Language Modeling](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Official TensorFlow tutorial on how to train Word2Vec model](https://www.TensorFlow.org/tutorials/text/word2vec).
* See the [Gensim Word2Vec documentation](https://radimrehurek.com/gensim/models/word2vec.html) for the library training parameters.

## 🚀 [Assignment: Train Skip-Gram Model](lab/README.md)

For the lab, we challenge you to change the code from this lesson so e go train skip-gram model instead of CBoW. [Read the details](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->