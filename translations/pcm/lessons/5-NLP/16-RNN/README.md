# Recurrent Neural Networks

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ai/quiz/31)

For di sections wey don pass, we don dey use rich semantic representations of text and simple linear classifier on top of embeddings. Wetin dis architecture dey do na to capture di combined meaning of words for sentence, but e no dey consider di **order** of words, because di aggregation operation on top of embeddings don remove dis information from di original text. Since dese models no fit model word order, dem no fit solve more complex or ambiguous tasks like text generation or question answering.

To capture di meaning of text sequence, we need use another neural network architecture wey dem dey call **recurrent neural network**, or RNN. For RNN, we dey pass our sentence through di network one symbol at a time, and di network dey produce some **state**, wey we go pass back to di network together with di next symbol.

![RNN](../../../../../translated_images/pcm/rnn.27f5c29c53d727b5.webp)

> Image na from di author

If di input sequence of tokens na X<sub>0</sub>,...,X<sub>n</sub>, RNN dey create sequence of neural network blocks, and train dis sequence from beginning to end using backpropagation. Each network block dey take pair (X<sub>i</sub>,S<sub>i</sub>) as input, and dey produce S<sub>i+1</sub> as result. Di final state S<sub>n</sub> or (output Y<sub>n</sub>) go enter linear classifier to produce di result. All di network blocks dey share di same weights, and dem dey train from beginning to end using one backpropagation pass.

Because state vectors S<sub>0</sub>,...,S<sub>n</sub> dey pass through di network, e fit learn di sequential dependencies between words. For example, when di word *not* show for anywhere inside di sequence, e fit learn to negate certain elements inside di state vector, wey go result in negation.

> ✅ Since all di weights for di RNN blocks for di picture above dey shared, dem fit represent di same picture as one block (for di right) with recurrent feedback loop, wey dey pass di output state of di network go back to di input.

## How RNN Cell Be

Make we see how dem organize simple RNN cell. E dey accept di previous state S<sub>i-1</sub> and current symbol X<sub>i</sub> as inputs, and e gats produce di output state S<sub>i</sub> (and sometimes, we dey also interested in another output Y<sub>i</sub>, like di case with generative networks).

Simple RNN cell get two weight matrices inside: one dey transform input symbol (make we call am W), and another one dey transform input state (H). For dis case, dem dey calculate di network output like dis &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), where &sigma; na di activation function and b na extra bias.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/pcm/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Image na from di author

For many cases, dem dey pass input tokens through embedding layer before dem enter di RNN, to reduce di dimensions. For dis case, if di dimension of di input vectors na *emb_size*, and state vector na *hid_size* - di size of W na *emb_size*&times;*hid_size*, and di size of H na *hid_size*&times;*hid_size*.

## Long Short Term Memory (LSTM)

One of di main problems with classical RNNs na di so-called **vanishing gradients** problem. Because dem dey train RNNs from beginning to end with one backpropagation pass, e dey hard for di network to pass error back to di first layers, so di network no fit learn relationships between tokens wey far from each other. One way to avoid dis problem na to introduce **clear state management** by using wetin dem dey call **gates**. Two architectures of dis kind wey people sabi well na: **Long Short Term Memory** (LSTM) and **Gated Relay Unit** (GRU).

![Image wey dey show example of long short term memory cell](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Image source no don decide yet

Dem organize LSTM Network in a way wey resemble RNN, but dem dey pass two states from one layer go di next: di actual state C, and di hidden vector H. For each unit, dem dey join di hidden vector H<sub>i</sub> with input X<sub>i</sub>, and dem dey control wetin go happen to state C through **gates**. Each gate na neural network wey get sigmoid activation (output wey dey between [0,1]), wey you fit see as bitwise mask when dem multiply am by di state vector. Di gates wey dey here na dese (from left go right for di picture above):

* Di **forget gate** dey take hidden vector and decide which parts of vector C we need forget, and which ones to pass through.
* Di **input gate** dey take some information from di input and hidden vectors, then put am inside state.
* Di **output gate** dey transform state through linear layer with *tanh* activation, then e dey select some of di parts using hidden vector H<sub>i</sub> to produce new state C<sub>i+1</sub>.

You fit see di parts of state C as some flags wey fit switch on and off. For example, when we see name *Alice* inside di sequence, we fit assume say e dey refer to female character, then raise flag for di state to show say female noun dey inside di sentence. When we later see phrases *and Tom*, we go raise di flag wey show say plural noun dey. So by changing di state, we supposedly fit keep track of di grammatical properties of parts of sentence.

> ✅ Dis great article na excellent resource to understand wetin dey inside LSTM [Understanding LSTM Networks](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) wey Christopher Olah write.

## Bidirectional and Multilayer RNNs

We don discuss recurrent networks wey dey work for one direction, from di beginning of sequence reach di end. E look natural, because e resemble how we dey read and listen to speech. But since for many real-life cases we fit access any part of di input sequence directly, e fit make sense to run recurrent computation for both directions. Dem dey call dis kind networks **bidirectional** RNNs. When we dey use bidirectional network, we go need two hidden state vectors, one for each direction.

Recurrent network, whether e dey go one direction or both directions, dey capture certain patterns inside sequence, and e fit store dem inside state vector or pass dem to output. Like convolutional networks, we fit build another recurrent layer on top of di first one to capture patterns wey dey higher level, and build on top of di low-level patterns wey di first layer extract. Dis one bring us to di idea of **multi-layer RNN** wey get two or more recurrent networks, where di output of di previous layer dey pass to di next layer as input.

![Image wey dey show Multilayer long-short-term-memory RNN](../../../../../translated_images/pcm/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Picture from [dis wonderful post](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) wey Fernando López write*

## ✍️ Exercises: Embeddings

Continue your learning for dese notebooks:

* [RNNs with PyTorch](RNNPyTorch.ipynb)
* [RNNs with TensorFlow](RNNTF.ipynb)

## Conclusion

For dis unit, we don see say dem fit use RNNs for sequence classification, but actually, dem fit handle plenty more tasks, like text generation, machine translation, and others. We go look into dese tasks for di next unit.

## 🚀 Challenge

Read some literature about LSTMs and think about how people dey use dem:

- [Grid Long Short-Term Memory](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Show, Attend and Tell: Neural Image Caption
Generation with Visual Attention](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Review & Self Study

- [Understanding LSTM Networks](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) wey Christopher Olah write.

## [Assignment: Notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->