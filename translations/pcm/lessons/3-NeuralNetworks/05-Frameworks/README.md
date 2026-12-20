# Frameworks fọ Neural Network

As we don don learn, make we fit train neural networks well-well, we need do two things:

* Make we fit work on tensors, like multiply, add, and calculate some functions like sigmoid or softmax
* Make we calculate gradients for all expressions, so we fit use gradient descent take optimize

## [Quiz before lesson](https://ff-quizzes.netlify.app/en/ai/quiz/9)

While di `numpy` library fit do di first part, we need some way to calculate gradients. For [our framework](../04-OwnFramework/OwnFramework.ipynb) wey we don build for di section before, we need manually program all di derivative functions inside di `backward` method, wey dey do backpropagation. E go better make framework give us chance to calculate gradients for *any expression* wey we fit define.

Another important thing na to fit do calculations for GPU, or any oda special computing units, like [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Training deep neural network need *plenty* calculations, and to fit run dem in parallel for GPUs dey very important.

> ✅ To **run in parallel** na to do independent parts at di same time, for example for plenty processing units inside one GPU or across different devices.

Two neural network frameworks wey people dey use well-well na [TensorFlow](https://www.tensorflow.org/) and [PyTorch](https://pytorch.org/). Both get tensor operations and automatic differentiation. [Keras](https://keras.io/keras_3/) get APIs wey make e easier to build models and train dem; Keras 3 fit use TensorFlow, PyTorch, or JAX as e backend. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) get higher-level training tools for PyTorch.

Low-Level API | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
High-level API| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 fit also run on PyTorch or JAX, so dis table show di pairing wey people dey use normally, no be di only one.

**Low-level APIs** for both frameworks let you build wetin dem dey call **computational graphs**. Dis graph define how to calculate di output (wey usually na di loss function) with di input parameters wey dem give, and e fit run di calculation for GPU if GPU dey available. Some functions fit differentiate dis computational graph and calculate gradients, wey you fit use to optimize model parameters.

**High-level APIs** make e easier to build and train neural networks. Simple model fit be layers wey follow one another, while more complex models fit get branches or shared layers. Keras get one `fit` method; oda libraries fit arrange dia training interfaces in different ways.

Di high-level API let you build common neural networks sharp-sharp without worrying about plenty details. At di same time, low-level API give you much more control over di training process, so researchers dey use dem well-well when dem dey work on new neural network designs.

E important too to understand say you fit use both APIs together. For example, you fit develop your own network layer design with low-level API, then use am inside bigger network wey you build and train with high-level API. Or you fit define network with high-level API as layers wey follow one another, then use your own low-level training loop to optimize am. Both APIs use di same basic ideas underneath, and dem design dem to work well together.

## Learning

For dis course, we provide most of di content for both PyTorch and TensorFlow. You fit choose di framework wey you prefer and only go through di notebooks wey match am. If you no sure which framework to choose, read some discussions for internet about **PyTorch vs. TensorFlow**. You fit also check both frameworks to understand dem better.

Where e dey possible, we go use High-Level APIs to make things simple. But we believe say e important to understand how neural networks dey work from di beginning, so at first we go start by working with low-level API and tensors. But if you wan start quick and no wan spend plenty time learning dis details, you fit skip dem and go straight to high-level API notebooks.

## ✍️ Exercises: Frameworks

Continue your learning for dis notebooks:

Low-Level API | [TensorFlow+Keras Notebook](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
High-level API| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

After you don sabi di frameworks well, make we recap wetin overfitting mean.

# Overfitting

Overfitting na one very important concept for machine learning, and e important well-well to understand am correctly!

Make we look dis problem of approximating 5 dots (wey `x` show for di graphs below):

![linear](../../../../../translated_images/pcm/overfit1.f24b71c6f652e59e.webp) | ![overfit](../../../../../translated_images/pcm/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Linear model, 2 parameters** | **Non-linear model, 7 parameters**
Training error = 5.3 | Training error = 0
Validation error = 5.1 | Validation error = 20

* For di left side, we see one good straight line approximation. Because di number of parameters dey okay, di model understand di pattern of how di points dey spread.
* For di right side, di model get too much power. Because we get only 5 points and di model get 7 parameters, e fit adjust itself to pass through all di points, so training error go be 0. But dis one stop di model from understanding di correct pattern inside di data, so di validation error dey very high.

E very important to find di correct balance between how rich di model be (number of parameters) and di number of training samples.

## Why overfitting dey happen

  * Training data no plenty
  * Model get too much power
  * Too much noise for di input data

## How to detect overfitting

As you fit see from di graph above, you fit detect overfitting when training error dey very low but validation error dey high. Normally as training dey go on, we go see both training and validation errors start to reduce, then after some time validation error fit stop reducing and start to rise. Dis one go show say overfitting dey happen, and e mean say we probably suppose stop training for dat point (or at least save one snapshot of di model).

![overfitting](../../../../../translated_images/pcm/Overfitting.408ad91cd90b4371.webp)

## How to prevent overfitting

If you see say overfitting dey happen, you fit do one of dis things:

 * Increase di amount of training data
 * Reduce how complex di model be
 * Use some [regularization technique](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), like [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), wey we go look later.

## Overfitting and Bias-Variance Tradeoff

Overfitting na actually one example of more general problem for statistics wey dem dey call [Bias-Variance Tradeoff](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). If we consider di possible sources of error for our model, we go see two types of errors:

* **Bias errors** dey happen because our algorithm no fit capture di relationship between training data correctly. E fit happen because our model no get enough power (**underfitting**).
* **Variance errors**, wey dey happen when di model dey approximate noise for di input data instead of meaningful relationship (**overfitting**).

For bias-variance terms, model wey get high variance dey fit noise for di training data, so training error fit continue to reduce while validation error start to rise. **Early stopping** mean say you end training when validation error stop improving. Regularization na another way to reduce overfitting. None of dem guarantee say model go work well for new data.

## Conclusion

For dis lesson, you don learn di differences between di different APIs for di two AI frameworks wey people dey use pass, TensorFlow and PyTorch. Apart from dat, you don learn about one very important topic, overfitting.

## 🚀 Challenge

For di notebooks wey come with dis lesson, you go find 'tasks' for di bottom; go through di notebooks and complete di tasks.

## [Quiz after lesson](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Review & Self Study

Do some research about dis topics:

- TensorFlow
- PyTorch
- Overfitting

Ask yourself dis questions:

- Wetin be di difference between TensorFlow and PyTorch?
- Wetin be di difference between overfitting and underfitting?

## [Assignment](lab/README.md)

For dis lab, dem ask you to solve two classification problems with single- and multi-layered fully-connected networks, using PyTorch or TensorFlow.

* [Instructions](lab/README.md)
* [Notebook](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->