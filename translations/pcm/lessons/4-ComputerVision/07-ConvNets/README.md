# Convolutional Neural Networks

We don don see before say neural networks dey handle images well well, and even one-layer perceptron fit recognize handwritten digits from MNIST dataset with reasonable accuracy. But MNIST dataset special well well, and all the digits dey center inside the image, wey make the task easier.

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ai/quiz/13)

For real life, we wan fit recognize objects for picture no matter their exact position inside the image. Computer vision different from general classification, because when we dey try find one particular object for picture, we dey scan the image to look for some particular **patterns** and how dem join together. For example, when we dey look for cat, we fit first look for horizontal lines wey fit form whiskers, then one particular combination of whiskers fit tell us say na really picture of cat. The relative position and presence of certain patterns matter, no be their exact position for the image.

To extract patterns, we go use the idea of **convolutional filters**. As una sabi, dem dey represent image as 2D-matrix, or 3D-tensor with color depth. To apply filter mean say we go take one fairly small **filter kernel** matrix, then for each pixel for the original image, we go calculate the weighted average with the points wey dey around am. We fit see am like small window wey dey slide across the whole image, dey average all the pixels according to the weights for the filter kernel matrix.

![Vertical Edge Filter](../../../../../translated_images/pcm/filter-vert.b7148390ca0bc356.webp) | ![Horizontal Edge Filter](../../../../../translated_images/pcm/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Image wey Dmitry Soshnikov make

For example, if we apply 3x3 vertical edge and horizontal edge filters to the MNIST digits, we fit get highlights (for example, high values) for places wey get vertical and horizontal edges for our original image. So we fit use those two filters to “look for” edges. Na so too, we fit design different filters to look for other low-level patterns:

<img src="../../../../../translated_images/pcm/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Image of [Leung-Malik Filter Bank](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

But even though we fit design the filters by hand to extract some patterns, we fit also design the network so e go learn the patterns by itself. Na one of the main ideas wey dey behind CNN.

## Main ideas wey dey behind CNN

The way CNNs dey work depend on these important ideas:

* Convolutional filters fit extract patterns
* We fit design the network so the filters go train by themselves
* We fit use the same approach to find patterns for high-level features, no be only for the original image. So CNN feature extraction dey work on hierarchy of features, starting from low-level combinations of pixels, go reach higher-level combinations of picture parts.

![Hierarchical Feature Extraction](../../../../../translated_images/pcm/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Image from [paper by Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), wey base on [their research](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Exercises: Convolutional Neural Networks

Make we continue to explore how convolutional neural networks dey work, and how we fit get filters wey fit train, as we work through the notebooks wey relate to am:

* [Convolutional Neural Networks - PyTorch](ConvNetsPyTorch.ipynb)
* [Convolutional Neural Networks - TensorFlow](ConvNetsTF.ipynb)

## Pyramid Architecture

Most CNNs wey dem dey use for image processing dey follow wetin dem dey call pyramid architecture. The first convolutional layer wey dem apply to the original images usually get small number of filters (8-16), wey dey match different combinations of pixels, like horizontal/and vertical lines of strokes. For the next level, we dey reduce the network spatial dimension, and increase the number of filters, wey match more possible combinations of simple features. For each layer, as we dey move towards the final classifier, the image spatial dimensions dey reduce, and the number of filters dey increase.

As example, make we look the architecture of VGG-16, one network wey get 92.7% accuracy for ImageNet top-5 classification for 2014:

![ImageNet Layers](../../../../../translated_images/pcm/vgg-16-arch1.d901a5583b3a51ba.webp)

![ImageNet Pyramid](../../../../../translated_images/pcm/vgg-16-arch.64ff2137f50dd49f.webp)

> Image from [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## CNN Architectures Wey People Know Pass

[Continue your study about the CNN architectures wey people know pass](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->