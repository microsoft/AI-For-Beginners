# Introduction to Neural Networks. Multi-Layered Perceptron

For di section wey pass, you don learn about di simplest neural network model - one-layered perceptron, wey be linear model for classify two classes.

For dis section, we go make dis model more flexible, so e fit:

* do **classification for plenty classes** join classification for two classes
* solve **regression problems** join classification
* separate classes wey no fit separate with straight line

We go still build our own modular framework for Python wey go allow us make different neural network structures.

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## How to define Machine Learning formally

Make we start by defining di Machine Learning problem formally. Make we assume say we get training dataset **X** wey get labels **Y**, and we need build model *f* wey go make predictions wey accurate pass. We dey measure how good di predictions be with **Loss function** &lagran;. Dem dey often use dis loss functions:

* For regression problem, wey we need predict number, we fit use **absolute error** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, or **squared error** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* For classification, we dey use **0-1 loss** (wey basicly be di same thing as **accuracy** of di model), or **logistic loss**.

For one-layer perceptron, function *f* na linear function *f(x)=wx+b* (for dis case *w* na weight matrix, *x* na vector of input features, and *b* na bias vector). For different neural network structures, dis function fit get more complex form.

> For classification, e dey useful make network output probability for each class. To change any numbers to probabilities (for example, to normalize di output), we dey often use **softmax** function &sigma;, and di function *f* go turn to *f(x)=&sigma;(wx+b)*

For di definition of *f* wey dey above, *w* and *b* dem dey call **parameters** &theta;=⟨*w,b*⟩. If we get di dataset ⟨**X**,**Y**⟩, we fit calculate total error for di whole dataset as function of parameters &theta;.

> ✅ **Di aim of training neural network na to reduce di error by changing parameters &theta;**

## Gradient Descent Optimization

Get one method wey plenty people sabi for function optimization wey dem dey call **gradient descent**. Di idea be say we fit calculate derivative (wey dem dey call gradient for multi-dimensional case **gradient**) of di loss function based on parameters, then change di parameters so di error go reduce. We fit define am like dis:

* Set parameters with any random values w<sup>(0)</sup>, b<sup>(0)</sup>
* Do dis step plenty times:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

As we dey train am, we suppose calculate optimization steps using di whole dataset (remember say we dey calculate loss by adding am across all training samples). But for real life, we dey use small parts of di dataset wey dem dey call **minibatches**, and calculate gradients with part of di data. Since we dey pick di part randomly every time, dem dey call dis method **stochastic gradient descent** (SGD).

## Multi-Layered Perceptrons and Backpropagation

One-layer network, as we don see above, fit classify classes wey straight line fit separate. To build model wey get more ability, we fit join some network layers. For maths, dis mean say di function *f* go get more complex form, and we go calculate am in some steps:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

For dis case, &alpha; na **non-linear activation function**, &sigma; na softmax function, and parameters &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Di gradient descent algorithm go still be di same, but e go harder to calculate gradients. If we use chain differentiation rule, we fit calculate derivatives like dis:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Dem dey use chain differentiation rule to calculate derivatives of di loss function based on parameters.

Notice say di part wey dey far left for all dis expressions na di same, so we fit calculate derivatives from di loss function and waka "backwards" through di computational graph. Na why dem dey call di way dem train multi-layered perceptron **backpropagation**, or 'backprop'.

<img alt="compute graph" src="../../../../../translated_images/pcm/ComputeGraphGrad.4626252c0de03507.webp"/>

> Image wey [Dmitry Soshnikov](http://soshnikov.com)

> ✅ We go explain backprop plenty more for our notebook example.  

## Conclusion

For dis lesson, we don build our own neural network library, and use am for one simple two-dimensional classification task.

## 🚀 Challenge

For di notebook wey come with dis lesson, you go build your own framework to make and train multi-layered perceptrons. You go fit see clearly how modern neural networks dey work.

Go to di [OwnFramework](OwnFramework.ipynb) notebook and do wetin dey inside.

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Review and study by yourself

Backpropagation na common algorithm wey dem dey use for AI and ML, and e good make you study am [well well](https://wikipedia.org/wiki/Backpropagation)

## [Assignment](lab/README.md)

For dis lab, dem ask you use di framework wey you build for dis lesson to solve MNIST handwritten digit classification.

* [Instructions](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->