# Multi-Modal Networks

After the success of transformer models for solving NLP tasks, similar architectures have been applied to computer vision. Multimodal models combine different kinds of data, such as images and text. This lesson introduces CLIP and DALL·E as historical examples of distinct approaches: matching images to text and generating images from text.

## Contrastive Language–Image Pre-training (CLIP)

The main idea of CLIP is to be able to compare text prompts with an image and determine how well the image corresponds to the prompt.

![CLIP uses separate image and text encoders to compare paired representations](images/clip-arch.png)

> *Picture from [this blog post](https://openai.com/blog/clip/)*

The model is trained on images obtained from the Internet and their captions. For each batch, we take N pairs of (image, text), and convert them to some vector representations I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Those representations are then matched together. The loss function is defined to maximize the cosine similarity between vectors corresponding to one pair (eg. I<sub>i</sub> and T<sub>i</sub>), and minimize cosine similarity between all other pairs. That is the reason this approach is called **contrastive**.

CLIP model/library is available from [OpenAI GitHub](https://github.com/openai/CLIP). The approach is described in [this blog post](https://openai.com/blog/clip/), and in more detail in [this paper](https://arxiv.org/pdf/2103.00020.pdf).

Once this model is pre-trained, we can give it images and text prompts to obtain similarity scores. Applying softmax to the scores produces relative values for the supplied candidates, not calibrated probabilities that a description is true. The scores and predictions depend on the prompts and alternatives chosen. CLIP can be used for several tasks:

**Image Classification**

Suppose we need to classify images between, say, cats, dogs and humans. In this case, we can give the model an image and a series of text prompts: "*a picture of a cat*", "*a picture of a dog*", "*a picture of a human*". Select the prompt with the highest similarity score, while remembering that the correct description may not be among the choices.

![An image is compared with text descriptions to select the closest match](images/clip-class.png)

> *Picture from [this blog post](https://openai.com/blog/clip/)*

**Text-Based Image Search**

We can also do the opposite. If we have a collection of images, we can pass this collection to the model, and a text prompt - this will give us the image that is most similar to a given prompt.

## ✍️ Example: [Using CLIP for Image Classification and Image Search](Clip.ipynb)

Open the [Clip.ipynb](Clip.ipynb) notebook to see CLIP in action.

## Image Generation with VQGAN+ CLIP

CLIP can also be used for **image generation** from a text prompt. In order to do this, we need a **generator model** that will be able to generate images based on some vector input. One of such models is called [VQGAN](https://compvis.github.io/taming-transformers/) (Vector-Quantized GAN).

The VQGAN approach combines a convolutional image encoder and decoder with a learned discrete codebook of image parts. The original work also uses a patch-based discriminator during training and an autoregressive transformer to model sequences of codebook entries. See the [authors' explanation](https://compvis.github.io/taming-transformers/). A separate CLIP-guided optimization can use the decoder without sampling from that transformer.

Learn more about VQGAN at the [Taming Transformers](https://compvis.github.io/taming-transformers/) web site.

Neither a VQGAN nor a conventional GAN guarantees a coherent image for every input. CLIP guidance provides a way to steer generation toward a text description, without guaranteeing that the result matches it.

![A generator produces an image that CLIP compares with a text prompt; the comparison guides optimization](images/vqgan.png)

To generate an image corresponding to a text prompt, we start with some random encoding vector that is passed through VQGAN to produce an image. Then CLIP is used to produce a loss function that shows how well the image corresponds to the text prompt. The goal then is to minimize this loss, using back propagation to adjust the input vector parameters.

A great library that implements VQGAN+CLIP is [Pixray](http://github.com/pixray/pixray)

![Picture produced by Pixray](images/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.png) |  ![Picture produced by pixray](images/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.png) | ![Picture produced by Pixray](images/a_closeup_oil_portrait_of_old_male_teacher_of_math.png)
----|----|----
Picture generated from prompt *a closeup watercolor portrait of young male teacher of literature with a book* | Picture generated from prompt *a closeup oil portrait of young female teacher of computer science with a computer* | Picture generated from prompt *a closeup oil portrait of old male teacher of mathematics in front of blackboard*

> Pictures from **Artificial Teachers** collection by [Dmitry Soshnikov](http://soshnikov.com)

## DALL-E
### [DALL-E 1](https://openai.com/index/dall-e/)
DALL-E is a version of GPT-3 trained to generate images from prompts. It has been trained with 12-billion parameters.

Unlike CLIP, DALL-E receives both text and image as a single stream of tokens for both images and text. Therefore, from multiple prompts, you can generate images based on the text.

### [DALL-E 2](https://openai.com/index/dall-e-2/)
DALL·E 2 is a later text-to-image system. Its approach uses diffusion models conditioned on CLIP image embeddings, rather than DALL·E 1's single autoregressive token stream. See the [authors' research description](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

These are historical examples, not recommendations of a current model. Generated images and image–text matching can reflect training-data biases or misrepresent people and details. Evaluate outputs for the intended use and avoid treating generated content as evidence.

Examples of image genrations with DALL-E:
![Picture produced by Pixray](images/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.png) |  ![Picture produced by pixray](images/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.png) | ![Picture produced by Pixray](images/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.png)
----|----|----
Picture generated from prompt *a closeup watercolor portrait of young male teacher of literature with a book* | Picture generated from prompt *a closeup oil portrait of young female teacher of computer science with a computer* | Picture generated from prompt *a closeup oil portrait of old male teacher of mathematics in front of blackboard*

## Trying a hosted text-to-image model

If you want to generate and edit images with a current hosted model, see the optional [MAI image models lab](../../4-ComputerVision/X1-MAIVision/README.md). It needs an Azure account, costs money per image, and has not been live-validated.

## References

* VQGAN Paper: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP Paper: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)