# Autoencoder dem

Wetaim dem dey train CNNs, wan problem na say we need plenty data wey get label. For image classification, we need divide images into different classes, and na manual work be dat.

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ai/quiz/17)

But we fit wan use raw (wey no get label) data to train CNN feature extractors, wey dem dey call **self-supervised learning**. Instead of labels, we go use training images as both network input and output. The main idea for **autoencoder** na say we go get an **encoder network** wey dey turn input image into some **latent space** (wey normally na just one vector wey get smaller size), then the **decoder network**, wey go try build back the original image.

> ✅ Wan [autoencoder](https://wikipedia.org/wiki/Autoencoder) na “one kind artificial neural network wey dem dey use learn how to code data wey no get label well.”

As we dey train autoencoder to capture as much information from the original image as e fit, so e go rebuild am well, the network dey try find the best **embedding** of input images to capture wetin dem mean.

![Autoencoder diagram](../../../../../translated_images/pcm/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Image from [Keras blog](https://blog.keras.io/building-autoencoders-in-keras.html)

## Where dem dey use Autoencoders

Even though rebuilding original images no look useful by itself, some situations dey wey autoencoders dey especially useful:

* **To reduce image dimension so dem fit visualize am** or **to train image embeddings**. Most times, autoencoders dey give better results pass PCA, because dem dey consider the spatial nature of images and hierarchical features.
* **To remove noise**, that is, to remove noise from the image. Noise carry plenty useless information, so autoencoder no fit squeeze all of am inside small latent space, and so e go capture only the important part of the image. When we dey train denoisers, we start with original images, then use images wey we don add artificial noise to as autoencoder input.
* **Super-resolution**, to increase image resolution. We start with high-resolution images, then use the lower-resolution image as autoencoder input.
* **Generative models**. Once we don train the autoencoder, we fit use the decoder part create new objects from random latent vectors.

## Variational Autoencoders (VAE)

Traditional autoencoders dey somehow reduce the dimension of input data, as dem dey figure out the important features of input images. But latent vectors plenty times no make sense. In other words, if we use MNIST dataset as example, e no easy to figure out which digits match different latent vectors, because latent vectors wey dey close to each other no necessarily match the same digits.

But on the other hand, to train *generative* models, e better make we understand the latent space small. This idea lead us to **variational auto-encoder** (VAE).

VAE na the autoencoder wey dey learn to predict *statistical distribution* of the latent parameters, wey dem dey call **latent distribution**. For example, we fit want make latent vectors follow normal distribution with some mean z<sub>mean</sub> and standard deviation z<sub>sigma</sub> (both mean and standard deviation na vectors wey get some dimension d). Encoder inside VAE dey learn to predict those parameters, then decoder dey take random vector from this distribution to rebuild the object.

To summarize:

 * From input vector, we dey predict `z_mean` and `z_log_sigma` (instead of predicting the standard deviation itself, we dey predict the logarithm of am)
 * We dey sample one vector `sample` from the distribution N(z<sub>mean</sub>,exp(z<sub>log\_sigma</sub>))
 * The decoder dey try decode the original image using `sample` as input vector

 <img src="../../../../../translated_images/pcm/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Image from [this blog post](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) wey Isaak Dykeman write

Variational auto-encoders dey use complex loss function wey get two parts:

* **Reconstruction loss** na the loss function wey dey show how close the rebuilt image dey to the target (e fit be Mean Squared Error, or MSE). Na the same loss function wey normal autoencoders dey use.
* **KL loss**, wey dey make sure say latent variable distributions remain close to normal distribution. E dey based on the idea of [Kullback-Leibler divergence](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) - one measure wey dey estimate how similar two statistical distributions be.

One important advantage of VAEs na say dem dey make am easy small to generate new images, because we know the distribution wey we go sample latent vectors from. For example, if we train VAE with 2D latent vector on MNIST, we fit change the parts of the latent vector to get different digits:

<img alt="vaemnist" src="../../../../../translated_images/pcm/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Image by [Dmitry Soshnikov](http://soshnikov.com)

Notice how images dey blend into each other as we dey get latent vectors from different parts of the latent parameter space. We fit also visualize this space in 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/pcm/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Image by [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Exercises: Autoencoders

Learn more about autoencoders for these notebooks wey relate to am:

* [Autoencoders in TensorFlow](AutoencodersTF.ipynb)
* [Autoencoders in PyTorch](AutoEncodersPyTorch.ipynb)

The VAE section for the TensorFlow notebook dey use old graph-mode APIs and e no dey work with Keras 3. For implementation wey dey current, use the [Keras VAE example](https://keras.io/examples/generative/vae/).

## Properties of Autoencoders

* **Dem depend on the data** - dem dey work well only with the kind images wey dem train on. For example, if we train super-resolution network with flowers, e no go work well with portraits. Na because the network fit create image wey get higher resolution by taking fine details from features wey e learn from the training dataset.
* **Dem lose some information** - the rebuilt image no be the same as the original image. The kind loss dey depend on the *loss function* wey dem use during training
* E dey work with **data wey no get label**

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Conclusion

For this lesson, you learn about different kinds of autoencoders wey AI scientists fit use. You learn how to build dem and use dem to rebuild images. You also learn about VAE and how to use am generate new images.

## 🚀 Challenge

For this lesson, you learn how to use autoencoders for images. But dem fit also work with music! Check out the Magenta project [MusicVAE](https://magenta.tensorflow.org/music-vae) project, wey dey use autoencoders to learn how to rebuild music. Do some [experiments](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) with this library to see wetin you fit create.

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Review & Self Study

To use as reference, read more about autoencoders for these resources:

* [Building Autoencoders in Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Blog post on NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Variational Autoencoders Explained](https://kvfrans.com/variational-autoencoders-explained/)
* [Conditional Variational Autoencoders](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Assignment

For the end of [this notebook using TensorFlow](AutoencodersTF.ipynb), you go see one 'task' - use am as your assignment.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->