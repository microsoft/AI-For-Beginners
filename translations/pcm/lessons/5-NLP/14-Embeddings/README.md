# Embeddings

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ai/quiz/27)

When we dey train classifiers wey dey based on BoW or TF/IDF, we dey work with high-dimensional bag-of-words vectors wey get length `vocab_size`, and we dey clearly convert from low-dimensional positional representation vectors go sparse one-hot representation. But this one-hot representation no dey use memory well. Plus, we dey treat each word separately, meaning say one-hot encoded vectors no dey show any semantic similarity between words.

The idea of **embedding** na to represent words with dense vectors wey get lower dimensions, and somehow reflect the semantic meaning of a word. Later, we go discuss how to build meaningful word embeddings, but for now make we just see embeddings as one way to reduce the dimension of a word vector.

So, the embedding layer go take one word as input, and produce output vector wey get specified `embedding_size`. In one way, e dey very similar to one `Linear` layer, but instead of taking one one-hot encoded vector, e fit take word number as input, so we no need create large one-hot-encoded vectors.

When we use embedding layer as the first layer for our classifier network, we fit change from bag-of-words to **embedding bag** model, where we first convert each word for our text to the embedding wey match am, then calculate some aggregate function over all those embeddings, like `sum`, `average` or `max`.  

![Image wey show embedding classifier for five sequence words.](../../../../../translated_images/pcm/embedding-classifier-example.b77f021a7ee67eee.webp)

> Image from the author

## ✍️ Exercises: Embeddings

Continue your learning with these notebooks:
* [Embeddings with PyTorch](EmbeddingsPyTorch.ipynb)
* [Embeddings TensorFlow](EmbeddingsTF.ipynb)

## Semantic Embeddings: Word2Vec

But even though the embedding layer learn to map words to vector representation, this representation no necessarily get much semantic meaning. E go good to learn vector representation where similar words or synonyms get vectors wey dey close to each other according to some vector distance (for example, Euclidean distance).

To do this, we need pre-train our embedding model with plenty text in one particular way. One way to train semantic embeddings dey called [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). E dey based on two main architectures wey dem dey use to produce distributed representation of words:

 - **Continuous bag-of-words** (CBoW) — for this architecture, we dey train the model to predict one word from the context around am. If we get the ngram $(W_{-2},W_{-1},W_0,W_1,W_2)$, the model goal na to predict $W_0$ from $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** e dey reverse the CBoW task: e dey use the current word to predict words for the context around am.

CBoW dey faster, while skip-gram dey slower, but e dey do better work to represent words wey no dey common.

![Image wey show both CBoW and Skip-Gram algorithms wey dey convert words to vectors.](../../../../../translated_images/pcm/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Image from [this paper](https://arxiv.org/pdf/1301.3781.pdf)

Word2Vec pre-trained embeddings (and other similar models, like GloVe) fit also take the place of embedding layer for neural networks. But we need handle vocabularies, because the vocabulary wey dem use to pre-train Word2Vec/and GloVe fit different from the vocabulary for our text corpus. Check the notebooks above to see how we fit solve this problem.

## Contextual Embeddings

One important limitation of traditional pretrained embedding representations like Word2Vec na the problem of word sense disambiguation. Pretrained embeddings fit capture some of the meaning of words based on context, but dem dey encode every possible meaning of one word inside the same embedding. This fit cause problem for downstream models, because plenty words, like the word 'play', get different meanings depending on the context wey dem use am for.

For example, the word 'play' get quite different meanings for these two sentences:

- I go watch **play** for the theatre.
- John wan **play** with im friends.

The pretrained embeddings above dey represent both meanings of the word 'play' inside the same embedding. To solve this limitation, we need build embeddings based on the **language model**, wey dem train with plenty text, and *knows* how words fit join together for different contexts. This tutorial no go cover contextual embeddings, but we go come back to dem when we dey talk about language models later for the course.

## Conclusion

For this lesson, you learn how to build and use embedding layers for TensorFlow and Pytorch so the semantic meanings of words fit show better.

## 🚀 Challenge

Dem don use Word2Vec for some interesting things, including to generate song lyrics and poetry. Check out [this article](https://www.politetype.com/blog/word2vec-color-poems) wey explain how the author use Word2Vec to generate poetry. Watch [this video by Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) too to see another explanation of this technique. Then try use these techniques with your own text corpus, maybe one wey you get from Kaggle.

## Optional Extra: Compare Embeddings on Your Own Computer

If you wan see modern embedding model beside plain bag of words, try the optional [Compare Embeddings with a Local Model](../../X-Extras/X4-Embeddings/README.md) lab. E dey run small model with Foundry Local for your own computer, e no need account or key, and e go download about 495 MB only if you agree. Nothing else for the course depend on am.

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Review & Self Study

Read this paper about Word2Vec: [Efficient Estimation of Word Representations in Vector Space](https://arxiv.org/pdf/1301.3781.pdf)

## [Assignment: Notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->