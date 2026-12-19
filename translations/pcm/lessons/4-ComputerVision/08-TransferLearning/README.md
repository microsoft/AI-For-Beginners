# Network we train before and Transfer Learning

Training CNNs fit take plenty time, and e need plenty data for the work. But most of the time dey go to learn the best low-level filters wey network fit use take extract patterns from images. One natural question come up — we fit use neural network wey dem train on one dataset, then adjust am to classify different images without doing the whole training process?

## [Quiz before lesson](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Dem dey call this approach **transfer learning**, because we dey transfer some knowledge from one neural network model go another one. For transfer learning, we dey usually start with model wey dem don train before on one large image dataset, like **ImageNet**. Those models fit already do good work to extract different features from general images, and for many cases, to just build classifier on top of those extracted features fit give good result.

> ✅ Transfer Learning na term wey you fit find for other academic fields, like Education. E mean the process of taking knowledge from one area and applying am to another one.

## Pre-Trained Models as Feature Extractors

The convolutional networks wey we talk about for the section before get plenty layers, and dem suppose extract some features from the image, starting from low-level pixel combinations (like horizontal/vertical line or stroke), reach higher-level combinations of features, wey match things like eye or flame. If we train CNN with dataset wey big reach and get different kinds of general images, the network suppose learn to extract those common features.

Keras and PyTorch both get functions wey make am easy to load pre-trained neural network weights for some common architectures, and dem train most of dem with ImageNet images. The ones we dey use pass dey described for the [CNN Architectures](../07-ConvNets/CNN_Architectures.md) page from the lesson before. You fit especially consider to use one of these:

* **VGG-16/VGG-19** na models wey no too complex but still dey give good accuracy, so dem good to try first to see how transfer learning dey work. But dem big (the VGG-16 weights dey about 500 MB), so for real projects, newer models like ResNet go often give you better accuracy for the size.
* **ResNet** na group of models wey Microsoft Research propose for 2015. Dem get more layers pass VGG, but dem dey usually more accurate and need fewer parameters.
* **MobileNet** na group of models wey size don reduce, wey fit mobile devices. Use dem if your resources no plenty and you fit sacrifice small accuracy.

Na so some sample features wey VGG-16 network extract from cat picture look:

![Features wey VGG-16 extract](../../../../../translated_images/pcm/features.6291f9c7ba3a0b95.webp)

## Cats vs. Dogs Dataset

For this example, we go use dataset of [Cats and Dogs](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), wey near well-well to image classification situation for real life.

## ✍️ Exercise: Transfer Learning

Make we see transfer learning as e dey work for the notebooks wey go with am:

* [Transfer Learning - PyTorch](TransferLearningPyTorch.ipynb)
* [Transfer Learning - TensorFlow](TransferLearningTF.ipynb)

## Make Adversarial Cat Dey Visible

Neural network wey dem train before get different patterns inside im *brain*, including ideas of **ideal cat** (and ideal dog, ideal zebra, and so on.)E go make sense if we fit somehow **show this image**. But e no simple, because the patterns spread across all the network weights, and dem arrange am for hierarchical structure too.

One way we fit try na to start with random image, then try to use **gradient descent optimization** technique to adjust the image so the network go start to think say na cat. 

![Image Optimization Loop](../../../../../translated_images/pcm/ideal-cat-loop.999fbb8ff306e044.webp)

But if we do this, we go get something wey resemble random noise well-well. Na because *plenty ways dey to make network think say the input image na cat*, including some wey no make visual sense. Although those images get plenty patterns wey dey typical of cat, nothing dey make dem look clearly different by sight.

To make the result better, we fit add another term to the loss function, wey dem dey call **variation loss**. Na metric wey show how similar neighboring pixels for the image be. When variation loss go down, the image go smooth more and noise go comot — so patterns wey look better by sight go show. Na example of those kind "ideal" images be this; dem classify dem as cat and zebra with high probability:

![Ideal Cat](../../../../../translated_images/pcm/ideal-cat.203dd4597643d6b0.webp) | ![Ideal Zebra](../../../../../translated_images/pcm/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Ideal Cat* | *Ideal Zebra*

We fit use similar approach to do wetin dem dey call **adversarial attacks** on neural network. Make we say we wan fool neural network make dog look like cat. If we take dog image wey network recognize as dog, we fit adjust am small using gradient descent optimization, until the network start to classify am as cat:

![Picture of a Dog](../../../../../translated_images/pcm/original-dog.8f68a67d2fe0911f.webp) | ![Picture of dog wey dem classify as cat](../../../../../translated_images/pcm/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Original picture of dog* | *Picture of dog wey dem classify as cat*

See the code wey fit reproduce the results above for this notebook:

* [Ideal and Adversarial Cat - TensorFlow](AdversarialCat_TF.ipynb)
## Conclusion

If you use transfer learning, you fit quickly put together classifier for custom object classification task and get high accuracy. You fit see say the more complex tasks wey we dey solve now need more computing power, and CPU no fit solve dem easily. For the next unit, we go try use lighter implementation to train the same model with fewer computing resources, and accuracy go reduce just small.

## 🚀 Challenge

For the notebooks wey go with am, notes dey for the bottom wey explain how transfer knowledge dey work best with training data wey get some similarity (a new kind of animal, maybe). Do some experiments with image types wey completely new, to see how well or badly your transfer knowledge models dey perform.

## [Quiz after lesson](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Review & Self Study

Read through [TrainingTricks.md](TrainingTricks.md) to know more about some other ways to train your models.

## [Assignment](lab/README.md)

For this lab, we go use real-life [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) pets dataset wey get 37 breeds of cats and dogs, and we go build transfer learning classifier.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->