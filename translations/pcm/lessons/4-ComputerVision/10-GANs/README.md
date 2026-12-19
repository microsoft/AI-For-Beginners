# Generative Adversarial Networks

For the section wey pass, we learn about **generative models**: models wey fit create new images wey resemble the ones for the training dataset. VAE na good example of generative model.

## [Quiz before lesson](https://ff-quizzes.netlify.app/en/ai/quiz/19)

But if we try create something wey get real meaning, like painting for reasonable resolution, with VAE, we go see say training no dey converge well. For this kind work, we need learn another architecture wey dem design specially for generative models - **Generative Adversarial Networks**, or GANs.

The main idea of GAN na to get two neural networks wey go train against each oda:

<img src="../../../../../translated_images/pcm/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Image na from [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Small vocabulary matter:
> * **Generator** na network wey dey collect some random vector, then e produce image as result
> * **Discriminator** na network wey dey collect image, then e suppose tell whether na real image (from training dataset), or na generator create am. E dey work like image classifier.

### Discriminator

The architecture of discriminator no different from ordinary image classification network. For the simplest case, e fit be fully-connected classifier, but e likely go be [convolutional network](../07-ConvNets/README.md).

> ✅ Dem dey call GAN wey use convolutional networks [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

CNN discriminator get these layers: several convolutions+poolings (wey dey reduce the spatial size) and one or more fully-connected layers to get "feature vector", plus final binary classifier.

> ✅ 'Pooling' for this context na technique wey dey reduce image size. "Pooling layers dey reduce data dimensions by joining the outputs of neuron groups for one layer into one neuron for the next layer." - [source](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generator

Generator get small more complication. You fit see am as discriminator wey dem turn upside down. E start from latent vector (instead of feature vector), e get fully-connected layer wey go change am to the size wey dem need/shape, followed by deconvolutions+upscaling. This resemble the *decoder* part of [autoencoder](../09-Autoencoders/README.md).

> ✅ Since dem dey implement convolution layer as linear filter wey dey pass through image, deconvolution dey work almost like convolution, and dem fit implement am with the same layer logic.

<img src="../../../../../translated_images/pcm/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Image na from [Dmitry Soshnikov](http://soshnikov.com)

### How to train GAN

Dem dey call GANs **adversarial** because generator and discriminator dey compete with each other all the time. As dem dey compete, both generator and discriminator dey improve, so the network learn to produce better and better pictures.

Training dey happen for two stages:

* **Training the discriminator**. This work no too hard: we use generator create one batch of images and label dem 0, wey mean fake image, then we collect one batch of images from the input dataset (wey get label 1, meaning real image). We get some *discriminator loss*, and do backprop.
* **Training the generator**. This one get small more complication, because we no know the expected output for generator directly. We take the whole GAN network wey get generator first, then discriminator, give am some random vectors, and expect the result to be 1 (wey represent real images). Then we freeze the discriminator parameters (because we no want am to train for this step), and do backprop.

As this dey happen, the losses for both generator and discriminator no dey go down by much. For the ideal case, dem suppose dey rise and fall, as both networks dey improve how dem perform.

## ✍️ Exercises: GANs

* [GAN Notebook for TensorFlow/Keras](GANTF.ipynb)
* [GAN Notebook for PyTorch](GANPyTorch.ipynb)

### Problems wey dey happen when training GAN

People know say GANs dey especially hard to train. Here be some problems:

* **Mode Collapse**. Generator dey produce small variety of images wey fit fool discriminator, instead of capturing all the different kinds of data for training.
* **Sensitivity to hyperparameters**. Many times you fit see say GAN no dey converge at all, then learning rate suddenly go down and e start to converge.
* To maintain **balance** between generator and discriminator. For many cases, discriminator loss fit reach zero quick quick, so generator no go fit train again. To solve this, we fit set different learning rates for generator and discriminator, or skip discriminator training if the loss don too low.
* Training for **high resolution**. Like the same problem wey dey happen with autoencoders, this problem dey happen because reconstructing too many convolutional network layers dey cause artifacts. Dem normally solve this problem with wetin dem call **progressive growing**, where dem go first train small number of layers on low-res images, then dem go "unblock" or add more layers. Another solution na to add extra connections between layers and train several resolutions at once - see this [Multi-Scale Gradient GANs paper](https://arxiv.org/abs/1903.06048) to get more details.

## Style Transfer

GANs na fine way to create artistic images. Another interesting technique na wetin dem call **style transfer**, wey dey take one **content image**, then draw am again with different style, using filters from **style image**. 

Na so e dey work:
* We go start with random noise image (or with content image, but e easy pass to understand am if we start with random noise)
* Our goal na to create image wey go resemble both content image and style image. Two loss functions go determine this:
   - **Content loss** dem dey calculate am based on features wey CNN extract from current image and content image for some layers
   - **Style loss** dem dey calculate am between current image and style image in clever way wey use Gram matrices (check [example notebook](StyleTransfer.ipynb))
* To make the image smoother and remove noise, we also add **Variation loss**, wey dey calculate average distance between pixels wey dey side by side
* The main optimization loop dey adjust the current image with gradient descent (or some other optimization algorithm) to reduce the total loss, wey na weighted sum of all three losses. 

## ✍️ Example: [Style Transfer](StyleTransfer.ipynb)

## A modern way: image models wey dey hosted

Today, dem dey build plenty image generators and editors with diffusion models instead of GANs. Diffusion model dey start with random noise, then remove am small small, guided by text prompt. If you wan try hosted model of this kind, the optional [MAI image models lab](../X1-MAIVision/README.md) go show you how to create and edit images. E need Azure account, e dey cost money for each image, and dem test am live on one model for 2026-12-11. E no replace this lesson: for here, you go learn how generator and discriminator dey train against each other.

## [Quiz after lesson](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Conclusion

For this lesson, you learn about GANS and how to train dem. You also learn about the special challenges wey this kind Neural Network fit face, and some ways to get past dem.

## 🚀 Challenge

Go through the [Style Transfer notebook](StyleTransfer.ipynb) using your own images.

## Review & Self Study

For reference, read more about GANs for these resources:

* Marco Pasini, [10 Lessons I Learned Training GANs for one Year](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), one *de facto* GAN architecture to consider
* [Creating Generative Art using GANs on Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Assignment

Go back to one of the two notebooks wey connect to this lesson and train GAN again with your own images. Wetin you fit create?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->