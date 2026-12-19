# Introduction to Neural Networks. Multi-Layered Perceptron

For di previous section, you learn about di simplest neural network model - one-layered perceptron, wey be linear two-class classification model.

For dis section, we go make dis model more flexible, so e go fit:

* do **multi-class classification** join two-class
* solve **regression problems** join classification
* separate classes wey no fit separate with straight line

We go still build our own modular framework for Python wey go allow us create different neural network architectures.

## [Quiz before lesson](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## How Machine Learning Problem Be Defined

Make we start by defining di Machine Learning problem. Make we say we get training dataset **X** wey get labels **Y**, and we need build model *f* wey go make predictions wey accurate pass. We dey measure how good di predictions be with **Loss function** &lagran;. Dem dey often use dis loss functions:

* For regression problem, when we need predict number, we fit use **absolute error** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, or **squared error** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* For classification, we fit measure **0-1 loss**, di fraction of predictions wey no correct. For ordinary single-label classification, e equal 1 minus accuracy. To train with gradient descent, dem dey commonly use differentiable loss like **logistic loss** instead.

For one-level perceptron, dem define function *f* as linear function *f(x)=wx+b* (wey *w* be di weight matrix, *x* be di vector of input features, and *b* be bias vector). For different neural network architectures, dis function fit get more complex form.

> For classification, e often good make network output probabilities for di matching classes. To turn any numbers into probabilities (for example, to normalize di output), we dey often use **softmax** function &sigma;, and di function *f* go turn to *f(x)=&sigma;(wx+b)*

For di definition of *f* wey dey above, *w* and *b* dem dey call **parameters** &theta;=⟨*w,b*⟩. With di dataset ⟨**X**,**Y**⟩, we fit calculate total error for di whole dataset as function of di parameters &theta;.

> ✅ **Di goal of training neural network na to reduce di error by changing di parameters &theta;**

## Gradient Descent Optimization

One well-known method for optimizing function na **gradient descent**. Di idea be say we fit calculate derivative (wey dem dey call **gradient**) for di loss function with respect to di parameters, then change di parameters so di error go reduce. We fit define am like dis:

* Set parameters with some random values w<sup>(0)</sup>, b<sup>(0)</sup>
* Repeat dis step plenty times:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

During training, dem suppose calculate optimization steps by using di whole dataset (remember say dem dey calculate loss as sum across all training samples). But for real life, we dey take small parts of di dataset wey dem dey call **minibatches**, and calculate gradients from part of di data. Since dem dey pick di part randomly each time, dem dey call dis method **stochastic gradient descent** (SGD).

## Multi-Layered Perceptrons and Backpropagation

As we don see above, one-layer network fit classify classes wey fit separate with straight line. To build richer model, we fit join several network layers. For mathematics, dis mean say di function *f* go get more complex form, and dem go calculate am in several steps:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

For dis case, &alpha; na **non-linear activation function**, &sigma; na softmax function, and parameters &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Di gradient descent algorithm go remain di same, but e go harder to calculate gradients. Since we get chain differentiation rule, we fit calculate derivatives like dis:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Dem dey use chain differentiation rule to calculate derivatives of di loss function with respect to di parameters.

Notice say di left-most part of all dis expressions na di same, so we fit calculate derivatives well by starting from di loss function and moving "backwards" through di computational graph. Dem dey call dis gradient calculation **backpropagation**, or 'backprop'; optimizer like gradient descent go then use di gradients to update di parameters.

<img alt="compute graph" src="../../../../../translated_images/pcm/ComputeGraphGrad.4626252c0de03507.webp"/>

> Image by [Dmitry Soshnikov](http://soshnikov.com)

> ✅ We go explain backprop well-well for our notebook example.  

## Conclusion

For dis lesson, we don build our own neural network library, and we don use am for one simple two-dimensional classification task.

## 🚀 Challenge

For di notebook wey come with dis lesson, you go create your own framework to build and train multi-layered perceptrons. You go fit see well-well how modern neural networks dey work.

Go to di [OwnFramework](OwnFramework.ipynb) notebook and work through am.

## [Quiz after lesson](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Review & Self Study

Backpropagation na common algorithm wey dem dey use for AI and ML, and e worth studying [more well-well](https://wikipedia.org/wiki/Backpropagation)

## [Assignment](lab/README.md)

For dis lab, dem ask you to use di framework wey you build for dis lesson to solve MNIST handwritten digit classification.

* [Instructions](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->