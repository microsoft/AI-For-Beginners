# Attention Mechanisms and Transformers

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ai/quiz/35)

One of di most important wahala for NLP area na **machine translation**, wey dey underneath tools like Google Translate. For dis section, we go focus on machine translation, or, more generally, any *sequence-to-sequence* task (wey dem still dey call **sentence transduction**).

With RNNs, dem dey do sequence-to-sequence wit two recurrent networks. One network, di **encoder**, dey squeeze input sequence enter one hidden state, while anoda network, di **decoder**, dey unfold dis hidden state into translated result. Dis method get some problems:

* Di final state of di encoder network dey find am hard to remember di beginning of sentence, so di model no dey work well for long sentences
* All di words for one sequence get di same effect on di result. But for real life, some words for di input sequence dey affect sequential outputs pass other ones.

**Attention Mechanisms** dey provide way to give different weights to how each input vector context affect each RNN output prediction. Dem dey do am by creating shortcuts between intermediate states of di input RNN and di output RNN. So, when dem dey generate output symbol y<sub>t</sub>, we go consider all di input hidden states h<sub>i</sub>, with different weight coefficients &alpha;<sub>t,i</sub>.

![Image wey dey show encoder/decoder model wit additive attention layer](../../../../../translated_images/pcm/encoder-decoder-attention.7a726296894fb567.webp)

> Di encoder-decoder model wit additive attention mechanism for [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), as dem cite am from [dis blog post](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Di attention matrix {&alpha;<sub>i,j</sub>} go show how much some input words dey contribute to generating one word for di output sequence. Na example of dis kind matrix be dis one:

![Image wey dey show sample alignment wey RNNsearch-50 find, taken from Bahdanau - arviz.org](../../../../../translated_images/pcm/bahdanau-fig3.09ba2d37f202a6af.webp)

> Figure from [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Fig.3)

Attention mechanisms na important reason why NLP dey reach di current state-of-the-art level, or near am. But adding attention dey increase di number of model parameters plenty, wey cause scaling problems for RNNs. One main thing wey limit RNN scaling na say di models dey recurrent, so training hard to batch and parallelize. For RNN, dem need to process each item for sequence one after anoda, so e no easy to parallelize.

![Encoder dey read Chinese characters as decoder dey produce di English phrase "Knowledge is power".](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Figure from [Google's Blog](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

When dem combine attention mechanisms wit dis limitation, e lead to di Transformer models we know and dey use today, from BERT (2018) reach di GPT family of large language models.

## Transformer models

One main idea behind transformers na to avoid di sequential nature of RNNs and create model wey fit run in parallel during training. Dem achieve dis by using two ideas:

* positional encoding
* use self-attention mechanism to catch patterns instead of RNNs (or CNNs) (na why dem call di paper wey introduce transformers *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Positional Encoding/Embedding

Na dis be di idea of positional encoding. 
1. When we dey use RNNs, di number of steps dey show di tokens' relative positions, so we no need to represent am directly. 
2. But once we switch to attention, we need to know di tokens' relative positions inside one sequence. 
3. To get positional encoding, we add one sequence of token positions to our sequence of tokens (dat is, one sequence of numbers 0, 1, 2, ...; di figure wey dey below start counting from 1, but e work di same way).
4. After dat, we mix di token position wit one token embedding vector. To turn di position (integer) into vector, we fit use different methods:

* Trainable embedding, similar to token embedding. Na dis approach we dey use here. We apply embedding layers to both tokens and their positions, so we get embedding vectors wey get di same dimensions, then we add dem together.
* Fixed position encoding function, as di original paper propose.

<img src="../../../../../translated_images/pcm/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Image wey di author make

Di result we get with positional embedding represent both di original token and its position inside one sequence.

### Multi-Head Self-Attention

Next, we need to catch some patterns inside our sequence. To do dis, transformers dey use **self-attention** mechanism, wey basically mean say attention dey apply to di same sequence as both input and output. Self-attention allow us to consider **context** inside di sentence, and see which words dey relate to each oda. For example, e allow us see which words pronouns refer to, like *it*, and e still let us consider di context:

![For "The animal didn't cross the street because it was too tired", attention from "it" dey strongest on "animal". When "tired" change to "wide", e dey strongest on "street".](../../../../../translated_images/pcm/CoreferenceResolution.861924d6d384a7d6.webp)

> Image from di [Google Blog](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

For transformers, we dey use **Multi-Head Attention** so di network fit catch several different kinds of dependencies, for example, long-term versus short-term word relationships, co-reference versus something else, and so on.

[TensorFlow Notebook](TransformersTF.ipynb) get more details about how dem implement transformer layers.

### Encoder-Decoder Attention

For transformers, dem dey use attention for two places:

* To catch patterns inside di input text by using self-attention
* To do sequence translation - na di attention layer between encoder and decoder dey do am.

Encoder-decoder attention dey very similar to di attention mechanism wey RNNs dey use, as we describe for di beginning of dis section. Dis animated diagram dey explain wetin encoder-decoder attention dey do.

![Animated GIF wey dey show how dem dey do evaluations for transformer models.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Since dem dey map each input position to each output position independently, transformers fit parallelize better pass RNNs, so dem fit support much bigger and more expressive language models. Each attention head fit learn different relationships between words wey improve downstream Natural Language Processing tasks.

## BERT

**BERT** (Bidirectional Encoder Representations from Transformers) na one very large multi-layer transformer network wey get 12 layers for *BERT-base*, and 24 for *BERT-large*. First, dem dey pre-train di model with one large collection of text data (WikiPedia + books) using unsupervised training (to predict masked words inside sentence). During pre-training, di model dey absorb plenty language understanding wey fit later help am work with other datasets through fine-tuning. Dem dey call dis process **transfer learning**.

![BERT dey receive one sentence wey get one masked word and predict di word from di output for di masked position.](../../../../../translated_images/pcm/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Image [source](http://jalammar.github.io/illustrated-bert/)

## ✍️ Exercises: Transformers

Continue your learning for dis notebooks:

* [Transformers in PyTorch](TransformersPyTorch.ipynb)
* [Transformers in TensorFlow](TransformersTF.ipynb)

## Conclusion

For dis lesson, you learn about Transformers and Attention Mechanisms, wey all be important tools for NLP toolbox. Plenty different Transformer architecture dey, including BERT, DistilBERT, BigBird, GPT and more, wey fit fine-tune. Di [HuggingFace package](https://github.com/huggingface/) dey provide repository to train plenty of dis architectures wit PyTorch. Transformers v5 no longer support TensorFlow, so di [TensorFlow notebook](TransformersTF.ipynb) dey build one transformer block wit Keras and e no dey use Hugging Face models.

## 🚀 Challenge

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Review & Self Study

* [Blog post](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), wey dey explain di classical [Attention is all you need](https://arxiv.org/abs/1706.03762) paper about transformers.
* [One series of blog posts](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) about transformers, wey dey explain di architecture in detail.

## [Assignment](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->