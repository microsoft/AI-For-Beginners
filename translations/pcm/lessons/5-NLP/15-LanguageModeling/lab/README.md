# Train Skip-Gram Model

Lab Assignment from [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Task

For dis lab, dem dey challenge you to train one Word2Vec model wit Skip-Gram technique. Train one network wey get embedding to predict words wey dey near am inside $N$-tokens-wide Skip-Gram window. You fit use di [code from dis lesson](../CBoW-TF.ipynb), and change am small-small.

## Di Dataset

You fit use any book. You fit find plenty free text for [Project Gutenberg](https://www.gutenberg.org/), for example, here na direct link go [Alice's Adventures in Wonderland](https://www.gutenberg.org/files/11/11-0.txt)) by Lewis Carroll. Or, you fit use Shakespeare's plays, wey you fit get wit dis code:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Explore!

If you get time and want make you understand di topic more, try explore some things:

* How embedding size dey affect di results?
* How different writing styles dey affect di result?
* Take some words from very different categories and their synonyms, get their vector representations, use PCA to reduce dimensions to 2, and plot dem for 2D space. You dey see any patterns?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->