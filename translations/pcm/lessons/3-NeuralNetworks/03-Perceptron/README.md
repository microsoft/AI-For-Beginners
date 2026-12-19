# Introduction to Neural Networks: Perceptron

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ai/quiz/5)

One of the first attempts to build something wey resemble modern neural network happen for 1957, when Frank Rosenblatt from Cornell Aeronautical Laboratory make am. Na hardware implementation dem call "Mark-1", wey dem design to recognize simple geometric shapes, like triangles, squares and circles.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/pcm/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/pcm/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Images [from Wikipedia](https://en.wikipedia.org/wiki/Perceptron)

Dem represent input image with 20x20 photocell array, so the neural network get 400 inputs and one binary output. Simple network get one neuron, wey dem also call am a **threshold logic unit**. Neural network weights work like potentiometers wey need person to adjust by hand during training.

> ✅ Potentiometer na device wey allow person to adjust the resistance of circuit.

> The New York Times write about perceptron for that time: *the embryo of an electronic computer wey [the Navy] the Navy expect say e go fit waka, talk, see, write, reproduce itself, and know say e dey exist.*

## Perceptron Model

Make we suppose say our model get N features. For that case, the input vector go get size N. Perceptron na **binary classification** model, wey mean say e fit tell the difference between two classes of input data. We go assume say for every input vector x, the output of our perceptron go be either +1 or -1, depending on the class. We go calculate the output with this formula:

y(x) = f(w<sup>T</sup>x)

where f na step activation function

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/pcm/activation-func.b4924007c7ce7764.webp"/>

## How to Train Perceptron

To train perceptron, we need find weights vector w wey go classify most of the values correctly; in other words, make e produce the smallest **error**. We define this error E with the **perceptron criterion** for this way:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

where:

* we add only those training data points i wey get wrong classification
* x<sub>i</sub> na the input data, and t<sub>i</sub> na either -1 or +1 for negative and positive examples, as e fit be.

We treat this criterion as function of weights w, and we need minimize am. Many times, dem dey use method wey dem call **gradient descent** to do am. We start with some initial weights w<sup>(0)</sup>, then for every step we update the weights with this formula:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

For here &eta; na wetin dem call **learning rate**, and &nabla;E(w) mean say na the **gradient** of E. After we calculate the gradient, we get

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

The algorithm for Python look like this:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Conclusion

For this lesson, you learn about perceptron, wey be binary classification model, and how to train am by using weights vector.

## 🚀 Challenge

If you wan try build your own perceptron, try the [Two-Class Averaged Perceptron component reference](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) for the [Azure ML designer](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Review & Self Study

To see how we fit use perceptron solve small practice problem and real-life problems, and continue to learn, go to [Perceptron](Perceptron.ipynb) notebook.

Here get one interesting [article about perceptrons](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) too.

## [Assignment](lab/README.md)

For this lesson, we build perceptron for binary classification task, and use am to classify two handwritten digits. For this lab, dem ask you solve the whole digit classification problem; in other words, decide which digit most likely match one given image.

* [Instructions](lab/README.md)
* [Notebook](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->