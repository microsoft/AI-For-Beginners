# Tricks for Training Deep Learning

As neural networks dey get deeper, training dem dey become more and more difficult. One big problem na wetin dem dey call [gradients wey dey vanish](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) or [gradients wey dey explode](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Dis post](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) give better introduction to dose problems.

To make training deep networks more efficient, get some techniques wey we fit use.

## Make values dey inside reasonable range

To make numerical calculations more stable, we wan make sure say all values inside our neural network dey within reasonable range, usually [-1..1] or [0..1]. E no be strict rule, but floating-point calculations dey work in a way wey mean say values of different sizes no fit dey accurately manipulated together. For example, if we add 10<sup>-10</sup> and 10<sup>10</sup>, we go likely get 10<sup>10</sup>, because dem go "convert" the smaller value make e dey the same scale as the bigger one, and because of dat, we go lose the mantissa.

Most activation functions get non-linear parts around [-1..1], so e make sense to scale all input data to [-1..1] or [0..1] range.

## Initial Weight Initialization

Ideally, we want make values dey for the same range after dem pass through network layers. So e important to initialize weights in a way wey go preserve how values dey distributed.

Normal distribution **N(0,1)** no be good idea, because if we get *n* inputs, the standard deviation of the output go be *&radic;n*, and values fit jump comot from [0..1] range.

Dem dey often use these initializations:

 * Uniform distribution -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** dey make sure say for inputs wey get zero mean and standard deviation of 1, the same mean/and standard deviation go remain
 * **N(0,&radic;2/(n_in+n_out))** -- na wetin dem dey call **Xavier initialization** (`glorot`), e dey help keep signals inside range during both forward and backward propagation

## Batch Normalization

Even if we initialize weights well, dem fit become too big or too small during training, and dem go push signals comot from the correct range. We fit bring signals back by using one of the **normalization** techniques. Get several of dem (Weight normalization, Layer Normalization), but dem dey use Batch Normalization pass.

The idea behind **batch normalization** na to consider all values across the minibatch, then do normalization (wey mean say subtract the mean and divide by the standard deviation) based on dose values. Dem implement am as network layer wey dey do dis normalization after applying the weights, but before the activation function. Because of dis, we go likely get higher final accuracy and faster training.

Na here you go find the [original paper](https://arxiv.org/pdf/1502.03167.pdf) about batch normalization, the [explanation for Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization), and [one good blog post wey introduce the topic](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (and the one [wey dey Russian](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** na interesting technique wey dey remove some random neurons during training. Dem implement am as layer wey get one parameter (percentage of neurons to remove, usually 10%-50%), and during training e dey set random elements of the input vector to zero, before e pass am to the next layer.

Even though dis fit sound strange, you fit see the effect of dropout on training MNIST digit classifier for dis [`Dropout.ipynb`](Dropout.ipynb) notebook. E dey make training faster and help us get higher accuracy with fewer training epochs.

We fit explain dis effect in different ways:

 * We fit see am as random shock wey dey affect the model, wey dey help optimization comot from local minimum
 * We fit also see am as *implicit model averaging*, because we fit say say during dropout we dey train slightly different model

> *Some people dey talk say when person wey don drink try learn something, e go remember am better the next morning than person wey no drink, because brain wey get some neurons wey no dey work properly dey try adapt better to understand the meaning. We never test am ourselves to know whether na true or not*

## How to prevent overfitting

One very important part of deep learning na to fit prevent [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Even though e fit tempt person to use very powerful neural network model, we suppose always balance the number of model parameters with the number of training samples.

> Make sure say you understand the idea of [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) wey we don introduce before!

Get different ways to prevent overfitting:

 * Early stopping -- dey monitor error for validation set continuously, and stop training when validation error start to increase.
 * Explicit Weight Decay / Regularization -- add extra penalty to the loss function when weights get high absolute values, to stop the model from getting very unstable results
 * Model Averaging -- train several models, then average the result. Dis dey help reduce variance.
 * Dropout (Implicit Model Averaging)

## Optimizers / Training Algorithms

Another important part of training na to choose good training algorithm. Even though classical **gradient descent** na reasonable choice, sometimes e fit too slow, or cause other problems.

For deep learning, we dey use **Stochastic Gradient Descent** (SGD), wey mean say we apply gradient descent to minibatches wey we select randomly from the training set. We dey adjust weights with dis formula:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

For **momentum SGD**, we dey keep some of the gradient from previous steps. E be like when we dey move somewhere with momentum, then person punch us for another direction: our path no go change straight away, but e go keep part of the original movement. For here, we introduce another vector v to represent the *speed*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Here, the parameter &gamma; dey show how much we dey consider momentum: &gamma;=0 mean classical SGD; &gamma;=1 na pure motion equation.

### Adam, Adagrad, etc.

Since for each layer we dey multiply signals by some matrix W<sub>i</sub>, e depend on ||W<sub>i</sub>||, the gradient fit either reduce and come close to 0, or increase without limit. Na dis be the main idea behind the Exploding/and Vanishing Gradients problem.

One solution to dis problem na to use only the direction of the gradient for the equation, and ignore the absolute value, wey mean say

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), where ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Dem dey call dis algorithm **Adagrad**. Other algorithms wey dey use the same idea na: **RMSProp**, **Adam**

> **Adam** dem dey consider am as very efficient algorithm for plenty applications, so if you no sure which one to use, use Adam.

### Gradient clipping

Gradient clipping na extension of the idea wey we talk about above. When ||&nabla;&lagran;|| &le; &theta;, we dey use the original gradient to optimize the weights, but when ||&nabla;&lagran;|| > &theta; - we dey divide the gradient by e norm. For here, &theta; na parameter; for most cases, we fit choose &theta;=1 or &theta;=10.

### Learning rate decay

Training success often depend on the learning rate parameter &eta;. E make sense to think say bigger values of &eta; go make training faster, and na wetin we usually want when training just start, while smaller value of &eta; go help us fine-tune the network. So, for most cases, we wan reduce &eta; as training dey go on.

We fit do dis by multiplying &eta; by some number (for example, 0.98) after every training epoch, or by using more complicated **learning rate schedule**.

## Different Network Architectures

To choose the right network architecture for your problem fit hard. Normally, we go choose architecture wey don prove say e dey work for our particular task (or similar task). Na here you go find [one good overview](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) of neural network architectures for computer vision.

> E important to choose architecture wey go strong enough for the number of training samples we get. If you choose model wey too powerful, e fit cause [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Another good option na to use architecture wey go automatically adjust to the complexity wey e need. To some extent, **ResNet** architecture and **Inception** dey adjust themselves. [More information about computer vision architectures](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->