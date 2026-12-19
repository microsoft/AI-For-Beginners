# Deep Learning Training Tricks

As neural networks dey become deeper, e dey more and more hard to train dem. One major problem na wetin dem dey call [vanishing gradients](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) or [exploding gradients](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [This post](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) dey give better introduction to those problems.

To make training deep networks more efficient, get some techniques we fit use.

## Keeping values within reasonable interval

To make numerical calculations more stable, we wan make sure say all values inside our neural network dey within reasonable scale, usually [-1..1] or [0..1]. E no be very strict requirement, but the way floating point calculations work mean say values wey get different sizes no fit dey handled accurately together. For example, if we add 10<sup>-10</sup> and 10<sup>10</sup>, we go likely get 10<sup>10</sup>, because dem go likely change the smaller value to the same scale as the bigger one, and because of dat we go lose the mantissa.

Most activation functions get non-linear parts around [-1..1], so e make sense to scale all input data to [-1..1] or [0..1] interval.

## Initial Weight Initialization

Ideally, we wan make sure say values dey within the same range after dem pass through network layers. So e important to initialize weights in a way wey go preserve the distribution of values.

Normal distribution **N(0,1)** no be good idea, because if we get *n* inputs, the standard deviation of the output go be *&radic;n*, and values go likely jump out of [0..1] interval.

Dem dey often use these initializations:

 * Uniform distribution -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** dey make sure say for inputs wey get zero mean and standard deviation of 1, the same mean/and standard deviation go remain
 * **N(0,&radic;2/(n_in+n_out))** -- wey dem dey call **Xavier initialization** (`glorot`), e help keep the signals within range as dem dey move forward and backward

## Batch Normalization

Even if we initialize weights well, dem fit become too big or too small during training, and dat go make signals move out of the correct range. We fit bring signals back by using one of the **normalization** techniques. Even though some different ones dey (Weight normalization, Layer Normalization), Batch Normalization na the one dem dey use pass.

The idea of **batch normalization** na to consider all values across the minibatch, then normalize dem (wey mean subtract the mean and divide by the standard deviation) wey we calculate from those values. Dem implement am as network layer wey dey do this normalization after applying the weights, but before the activation function. Because of this, we go likely get higher final accuracy and faster training.

See the [original paper](https://arxiv.org/pdf/1502.03167.pdf) about batch normalization, the [explanation on Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization), and [one good introductory blog post](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (and the one [wey dey Russian](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** na interesting technique wey dey remove some random neurons during training. Dem implement am as a layer too, with one parameter (wey show the percentage of neurons to remove, usually 10%-50%), and during training e dey turn random parts of the input vector to zero before e pass am to the next layer.

Though e fit sound like strange idea, you fit see wetin dropout dey do to training MNIST digit classifier for this [`Dropout.ipynb`](Dropout.ipynb) notebook. E dey make training faster and help us get higher accuracy with fewer training epochs.

We fit explain this effect in different ways:

 * We fit see am as random shock wey dey affect the model, and wey dey move optimization comot from local minimum
 * We fit also see am as *implicit model averaging*, because we fit talk say during dropout, we dey train slightly different model

> *Some people dey talk say when drunk person try learn something, e go remember am better the next morning than person wey no drink, because brain wey get some neurons wey no dey work well dey try adapt better to understand the meaning. We never test ourselves to know whether this one true or not*

## Preventing overfitting

One very important part of deep learning na to fit prevent [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Even though e fit tempt us to use very powerful neural network model, we suppose always balance the number of model parameters with the number of training samples.

> Make sure say you understand the idea of [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) wey we don introduce before!

Get different ways to prevent overfitting:

 * Early stopping -- dey check error for validation set all the time, then stop training when validation error start to increase.
 * Explicit Weight Decay / Regularization -- add extra penalty to the loss function when weights get high absolute values, to stop the model from getting very unstable results
 * Model Averaging -- train several models, then average the results. This one dey help reduce variance.
 * Dropout (Implicit Model Averaging)

## Optimizers / Training Algorithms

Another important part of training na to choose good training algorithm. Even though classical **gradient descent** na reasonable choice, e fit sometimes slow too much or cause other problems.

For deep learning, we dey use **Stochastic Gradient Descent** (SGD), wey be gradient descent wey dey apply to minibatches wey dem select randomly from the training set. Dem dey adjust weights with this formula:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

For **momentum SGD**, we dey keep part of the gradient from previous steps. E be like when we dey move somewhere with momentum, then person hit us from another direction: our path no go change at once, but e go keep part of the original movement. Here, we introduce another vector v to represent the *speed*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Here, the parameter &gamma; dey show how much we dey consider momentum: &gamma;=0 mean say e be classical SGD; &gamma;=1 mean say e be pure motion equation.

### Adam, Adagrad, etc.

Since for each layer we dey multiply signals by some matrix W<sub>i</sub>, depending on ||W<sub>i</sub>||, the gradient fit either reduce and come near 0, or continue to increase without limit. Na this be the main idea behind the Exploding/Vanishing Gradients problem.

One way to solve this problem na to use only the direction of the gradient for the equation, and ignore the absolute value, wey mean say

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), where ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Dem dey call this algorithm **Adagrad**. Other algorithms wey dey use the same idea na: **RMSProp**, **Adam**

> **Adam** dem dey see am as very efficient algorithm for plenty applications, so if you no sure which one to use, use Adam.

### Gradient clipping

Gradient clipping na another way to extend the idea above. When ||&nabla;&lagran;|| &le; &theta;, we dey use the original gradient to optimize the weights, but when ||&nabla;&lagran;|| > &theta; - we dey divide the gradient by its norm. Here, &theta; na parameter, and for most cases we fit use &theta;=1 or &theta;=10.

### Learning rate decay

Training success often dey depend on the learning rate parameter &eta;. E make sense to assume say bigger values of &eta; go make training faster, and na wetin we usually want when training just start; later, smaller value of &eta; go help us fine-tune the network. So, for most cases we wan reduce &eta; as training dey go on.

We fit do this by multiplying &eta; by some number (for example, 0.98) after each training epoch, or by using more complicated **learning rate schedule**.

## Different Network Architectures

To choose the right network architecture for your problem fit tricky. Normally, we go choose architecture wey don already prove say e dey work for our particular task (or similar one). See this [good overview](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) of neural network architectures for computer vision.

> E important to choose architecture wey get enough power for the number of training samples we get. If we choose model wey too powerful, e fit cause [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Another good way na to use architecture wey go automatically adjust to the complexity wey the task need. To some level, **ResNet** architecture and **Inception** fit adjust themselves. [More on computer vision architectures](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->