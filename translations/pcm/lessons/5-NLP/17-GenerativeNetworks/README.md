# Generative networks

## [Quiz before lesson](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Recurrent Neural Networks (RNNs) and dia gated cell variants like Long Short Term Memory Cells (LSTMs) and Gated Recurrent Units (GRUs) give way to model language because dem fit learn how words dey follow one another and predict di next word for sequence. Dis one allow us use RNNs for **generative tasks**, like normal text generation, machine translation, and even image captioning.

> ✅ Think of all di times wey generative tasks like text completion don help you as you dey type. Do small research on your favourite apps to see whether dem use RNNs.

For di RNN architecture wey we discuss for di previous unit, each RNN unit produce di next hidden state as output. But we fit also add another output to each recurrent unit, wey go allow us produce one **sequence** (wey get di same length as di original sequence). Plus, we fit use RNN units wey no dey receive input for every step, but just take one initial state vector, then produce one sequence of outputs.

Dis one allow different neural architectures like di ones wey dey di picture below:

![Picture wey show common recurrent neural network patterns.](../../../../../translated_images/pcm/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Picture from blog post [Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) by [Andrej Karpaty](http://karpathy.github.io/)

* **One-to-one** na traditional neural network wey get one input and one output
* **One-to-many** na generative architecture wey dey take one input value and generate one sequence of output values. For example, if we wan train one **image captioning** network wey go produce text description of picture, we fit use picture as input, pass am through CNN to get im hidden state, then make recurrent chain generate di caption word by word
* **Many-to-one** na di RNN architectures wey we describe for di previous unit, like text classification
* **Many-to-many**, or **sequence-to-sequence** dey match tasks like **machine translation**, wey we get one RNN first collect all di information from input sequence enter hidden state, then another RNN chain unfold dis state into output sequence.

For dis unit, we go focus on simple generative models wey fit help us generate text. To make am simple, we go use character-level tokenization.

We go train dis RNN to generate text one step after another. For each step, we go take sequence of characters wey get length `nchars`, then ask di network to generate di next output character for each input character:

![Picture wey show one example of RNN generating di word 'HELLO'.](../../../../../translated_images/pcm/rnn-generate.56c54afb52f9781d.webp)

When we dey generate text (during inference), we start with one **prompt**, wey we pass through RNN cells to generate im intermediate state, then generation start from dis state. We generate one character at a time, and pass di state and di character wey we generate to another RNN cell to generate di next one, until we don generate enough characters.

<img src="../../../../../translated_images/pcm/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Picture by di author

## ✍️ Exercises: Generative Networks

Continue your learning with di notebooks wey dey below:

* [Generative Networks with PyTorch](GenerativePyTorch.ipynb)
* [Generative Networks with TensorFlow](GenerativeTF.ipynb)

## Soft text generation and temperature

Di output of each RNN cell na probability distribution of characters. If we always choose di character wey get di highest probability as di next character for generated text, di text fit dey go round and round between di same character sequences, like for dis example:

```
today of the second the company and a second the company ...
```

But if we check di probability distribution for di next character, di difference between some of di highest probabilities fit no big, for example one character fit get probability 0.2, another one 0.19, and so on. For example, when we dey find di next character for di sequence '*play*', di next character fit equally be space or **e** (like for di word *player*).

Dis one show say e no always make sense to choose di character wey get higher probability, because choosing di second highest one fit still give us meaningful text. E better make we **sample** characters from di probability distribution wey di network output give. We fit also use one parameter, **temperature**, wey go make di probability distribution flatter if we wan add more randomness, or make am steeper if we wan stick more to di characters wey get highest probability.

Explore how dem implement dis soft text generation for di notebooks wey dey linked above.

## Conclusion

Even though text generation fit useful by itself, di main benefits come from di ability to generate text with RNNs from one initial feature vector. For example, dem dey use text generation as part of machine translation (sequence-to-sequence; for dis case, dem use di state vector from *encoder* to generate or *decode* di translated message), or to generate text description of image (for dis case, di feature vector go come from CNN extractor).

## 🚀 Challenge

Learn some lessons about dis topic for Microsoft Learn

* Text Generation with [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Quiz after lesson](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Review & Self Study

Here be some articles wey fit add to wetin you know

* Different ways to generate text with Markov Chain, LSTM and GPT-2: [blog post](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Sample of text generation for [Keras documentation](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Assignment](lab/README.md)

We don see how to generate text one character at a time. For di lab, you go explore text generation at word level.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->