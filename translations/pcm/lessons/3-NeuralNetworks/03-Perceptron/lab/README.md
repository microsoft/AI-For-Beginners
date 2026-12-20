# Multi-Class Classification with Perceptron

Lab Assignment from [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Task

Use the code wey we develop for this lesson to classify MNIST handwritten digits into two classes, create one multi-class classifier wey fit recognize any digit. Calculate the classification accuracy for the train and test datasets, then print the confusion matrix.

## Hints

1. For each digit, create one dataset for binary classification of “this digit vs. all other digits”
1. Train 10 different perceptrons for binary classification (one for each digit)
1. Define one function wey go classify an input digit

> **Hint**: If we join the weights of all 10 perceptrons into one matrix, we suppose fit apply all 10 perceptrons to the input digits with one matrix multiplication. We fit find the most likely digit by simply applying `argmax` operation to the output.

## Starting Notebook

Start the lab by opening [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->