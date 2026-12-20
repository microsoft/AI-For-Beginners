# Representashon Text olsem Tensors

## [Quiz bifor lecture](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Klassifikeshon Text

For di di first part of dis section, we go focus on **task to klassify text** . We go use di [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) Dataset, wey get news articles like dis one:

* Kategori: Sci/Tech
* Title: Company for Ky. Win Grant to Study Peptides (AP)
* Body: AP - Company wey chemistry researcher for University of Louisville start, win grant to develop...

Our goal na to put di news item inside one of di categories based on di text.

## How to represent text

If we wan solve Natural Language Processing (NLP) tasks wit neural networks, we need one way to represent text as tensors. Computers already dey represent text characters as numbers wey connect to fonts for your screen, using encodings like ASCII or UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/pcm/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Source of image](https://www.seobility.net/en/wiki/ASCII)

As humans, we sabi wetin each letter **stand for**, and how all di characters join together to form words for sentence. But computers by demself no get dis kind understanding, so neural network gats learn di meaning during training.

So, we fit use different methods to represent text:

* **Representashon for character level**, na when we represent text by treating each character as number. If we get *C* different characters for our text corpus, di word *Hello* go get representashon as 5x*C* tensor. Each letter go match one tensor column for one-hot encoding.
* **Representashon for word level**, wey we create one **vocabulary** of all di words for our text, then represent words using one-hot encoding. Dis method get small advantage, because each letter by itself no get much meaning, so when we use higher-level semantic concepts - words - we make di neural network task simpler. But, since dictionary size big, we gats handle sparse tensors wey get plenty dimensions.

No matter which representashon we use, first we gats turn di text into sequence of **tokens**, wey one token fit be character, word, or sometimes even part of word. Then, we turn di token into number, usually using **vocabulary**, and we fit feed dis number into neural network with one-hot encoding.

## N-Grams

For natural language, na context dey show di exact meaning of words. For example, meanings of *neural network* and *fishing network* no be di same at all. One way to consider dis na to build our model around pairs of words, and count word pairs as separate vocabulary tokens. With dis method, di sentence *I like to go fishing* go get representashon as dis sequence of tokens: *I like*, *like to*, *to go*, *go fishing*. Di problem with dis method na say dictionary size go grow plenty, and combinations like *go fishing* and *go shopping* go get represented by different tokens, wey no get any semantic similarity even though dem get di same verb.  

For some cases, we fit also use tri-grams -- combinations of three words. Na so dem often call dis method **n-grams**. E good too to use n-grams with character-level representashon; for dis case, n-grams go roughly match different syllables.

## Bag-of-Words and TF/IDF

When we dey solve tasks like text classification, we gats fit represent text with one vector wey get fixed size, wey we go use as input for di final dense classifier. One simple way to do dis na to join all di individual word representations, for example, by adding dem together. If we add one-hot encodings for each word, we go get vector of frequencies wey show how many times each word appear inside di text. Dem dey call dis kind text representashon **bag of words** (BoW).

<img src="../../../../../translated_images/pcm/bow.3811869cff59368d.webp" width="90%"/>

> Image wey di author make

BoW basically show which words dey inside text and how many times dem appear, and dis fit really show wetin di text dey talk about. For example, news article about politics likely go get words like *president* and *country*, but scientific publication fit get words like *collider*, *discovered*, and so on. So, word frequencies fit show wetin text dey talk about for many cases.

Di problem with BoW na say some common words, like *and*, *is*, and others, dey appear for most texts, and dem get di highest frequencies, so dem dey cover up di words wey really matter. We fit reduce di importance of those words by checking how often dem dey show up for di whole collection of documents. Na dis be di main idea behind TF/IDF method, wey we explain better for di notebooks wey dey with dis lesson.

But none of those methods fit fully consider di **meaning** of text. We need more powerful neural network models to do dis, and we go discuss dem later for dis section.

## ✍️ Exercises: How to Represent Text

Continue your learning with di notebooks wey dey below:

* [Representashon Text with PyTorch](TextRepresentationPyTorch.ipynb)
* [Representashon Text with TensorFlow](TextRepresentationTF.ipynb)

## Conclusion

Up to now, we don study methods wey fit add frequency weight to different words. But dem no fit represent meaning or order. As famous linguist J. R. Firth talk for 1935, "Di complete meaning of one word always depend on context, and nobody fit take any study of meaning seriously if e no consider context." Later for dis course, we go learn how to capture information about context from text using language modeling.

## 🚀 Challenge

Try some other exercises with bag-of-words and different data models. You fit get inspiration from dis [competition for Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Review and Study by Yourself

Practice your skills with text embeddings and bag-of-words methods for [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Assignment: Notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->