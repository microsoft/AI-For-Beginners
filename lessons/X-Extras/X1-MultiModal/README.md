# Multi-Modal Networks

After the success of transformer models for solving NLP tasks, similar architectures have been applied to computer vision. Multimodal models combine different kinds of data, such as images and text. This lesson introduces CLIP, which matches images to text, and then the generators that create images from text: DALL·E (a retired model, kept as history) and the hosted text-to-image models that replaced it.

## Contrastive Language–Image Pre-training (CLIP)

The main idea of CLIP is to be able to compare text prompts with an image and determine how well the image corresponds to the prompt.

![CLIP uses separate image and text encoders to compare paired representations](images/clip-arch.png)

> *Picture from [OpenAI's CLIP blog post](https://openai.com/index/clip/)*

The model is trained on images obtained from the Internet and their captions. For each batch, we take N pairs of (image, text), and convert them to some vector representations I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Those representations are then matched together. The loss function is defined to maximize the cosine similarity between vectors corresponding to one pair (eg. I<sub>i</sub> and T<sub>i</sub>), and minimize cosine similarity between all other pairs. That is the reason this approach is called **contrastive**.

The CLIP model and library are available from [OpenAI's GitHub repository](https://github.com/openai/CLIP). The approach is described in [OpenAI's CLIP blog post](https://openai.com/index/clip/), and in more detail in the paper [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf).

Once this model is pre-trained, we can give it images and text prompts to obtain similarity scores. Applying softmax to the scores produces relative values for the supplied candidates, not calibrated probabilities that a description is true. The scores and predictions depend on the prompts and alternatives chosen. CLIP can be used for several tasks:

**Image Classification**

Suppose we need to classify images between, say, cats, dogs and humans. In this case, we can give the model an image and a series of text prompts: "*a picture of a cat*", "*a picture of a dog*", "*a picture of a human*". Select the prompt with the highest similarity score, while remembering that the correct description may not be among the choices.

![The same CLIP diagram: each image is scored against every text prompt in a grid; classification picks the highest score in one image's row](images/clip-class.png)

> *Picture from [OpenAI's CLIP blog post](https://openai.com/index/clip/)*

**Text-Based Image Search**

We can also do the opposite. If we have a collection of images, we can pass this collection to the model, and a text prompt - this will give us the image that is most similar to a given prompt.

## ✍️ Example: [Using CLIP for Image Classification and Image Search](Clip.ipynb)

Open the [Clip.ipynb](Clip.ipynb) notebook to see CLIP in action.

## Image Generation with VQGAN+CLIP

CLIP can also be used for **image generation** from a text prompt. In order to do this, we need a **generator model** that will be able to generate images based on some vector input. One of such models is called [VQGAN](https://compvis.github.io/taming-transformers/) (Vector-Quantized GAN).

The VQGAN approach combines a convolutional image encoder and decoder with a learned **codebook**, a collection of reusable image parts. During training, a patch-based **discriminator** helps the decoder produce realistic detail. The discriminator is a network that judges whether each patch of an image looks real. An autoregressive transformer then learns to predict sequences of codebook entries, which is how the original work generates new images. A separate CLIP-guided optimization can use the decoder without sampling from that transformer.

Learn more about VQGAN at the [Taming Transformers](https://compvis.github.io/taming-transformers/) web site.

Neither a VQGAN nor a conventional GAN guarantees a coherent image for every input. CLIP guidance provides a way to steer generation toward a text description, without guaranteeing that the result matches it.

![A generator produces an image that CLIP compares with a text prompt; the comparison guides optimization](images/vqgan.png)

To generate an image corresponding to a text prompt, we start with some random encoding vector that is passed through VQGAN to produce an image. Then CLIP is used to produce a loss function that shows how well the image corresponds to the text prompt. The goal then is to minimize this loss, using back propagation to adjust the input vector parameters.

A library that implemented VQGAN+CLIP was [Pixray](https://github.com/pixray/pixray). Its main branch has not changed since 2022, so treat it as a historical example rather than a tool to start with.

![Picture produced by Pixray](images/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.png) |  ![Picture produced by Pixray](images/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.png) | ![Picture produced by Pixray](images/a_closeup_oil_portrait_of_old_male_teacher_of_math.png)
----|----|----
Picture generated from prompt *a closeup watercolor portrait of young male teacher of literature with a book* | Picture generated from prompt *a closeup oil portrait of young female teacher of computer science with a computer* | Picture generated from prompt *a closeup oil portrait of old male teacher of mathematics in front of blackboard*

> Pictures from **Artificial Teachers** collection by [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (retired) and what replaced it

DALL·E was OpenAI's first widely known text-to-image family. It is **retired**, so you cannot run it today. It is still worth knowing as history, because the two versions used two different ideas.

* **DALL·E 1** ([announcement](https://openai.com/index/dall-e/)) was a version of GPT-3 with 12 billion parameters. It read the text and the image as one stream of tokens, so it could continue a text prompt with the tokens of an image.
* **DALL·E 2** ([announcement](https://openai.com/index/dall-e-2/)) used a **diffusion model** guided by CLIP image embeddings instead of one token stream. A diffusion model starts from random noise and removes it step by step. See the [authors' research description](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAI's [deprecations page](https://developers.openai.com/api/docs/deprecations) (read on 2026-12-11) lists `dall-e-2` and `dall-e-3` with a shutdown date of 12 May 2026 and points to its image generation guide as the replacement. Microsoft Learn's [list of models sold directly by Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (read on 2026-12-11) no longer lists any DALL·E model. We could not confirm when DALL·E 1 stopped being available.

### Today's text-to-image models

In Microsoft Foundry, text-to-image models now come mainly from two families: OpenAI's **gpt-image** models and Microsoft's **MAI-Image** models. The Learn page above lists the gpt-image models, and the optional [MAI image models lab](../../4-ComputerVision/X1-MAIVision/README.md) uses the MAI-Image API.

How do they differ from the 2021 and 2022 approaches? Diffusion, the idea behind DALL·E 2, is now a common base for image generators, and Microsoft describes MAI-Image 2.7 as diffusion-based in its [model card](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (the PDF we read is dated November 2026). We could not find a comparable architecture description for the gpt-image models, so we do not claim one. Two practical differences are easier to check: current models can also **edit** an image you supply, and you call them as a hosted service with your own deployment, not by running a model yourself.

Model names and dates change quickly, so this table is a snapshot, not a recommendation. Check the [Foundry model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) before you use any model.

**Image models as of December 2026** (Microsoft Learn, read on 2026-12-11)

| Model | Stage | Retirement date |
|---|---|---|
| gpt-image-1 | Preview | 2026-10-28 (already retired) |
| gpt-image-1-mini | GA | 2027-04-07 |
| gpt-image-1.5 | GA | 2027-06-16 |
| gpt-image-2 | GA | 2027-10-21 |
| gpt-image-2.5-flare | GA | 2027-09-09 |
| gpt-image-2.5-sunburst | GA | 2027-09-09 |
| MAI-Image-2.6 and 2.6-Flash | GA on the retirement schedule, Preview on the models page | 2027-05-01 |
| MAI-Image-2.7 and 2.7-Flash | Preview | not listed |

The dates for OpenAI's own API can differ from the Azure dates. For example, OpenAI's deprecations page lists `gpt-image-2` with a shutdown date of 10 February 2027, earlier than the Azure date above. Always check the platform you will use. We also could not confirm whether every model is open to new users or needs a registration; Microsoft's [limited access page](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) says registration is needed only for models marked as limited access.

### Text-to-video

Models can also generate short videos from text. OpenAI's Sora is the best known. OpenAI's [help article](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (read on 2026-12-11) says the Sora web and app experiences were discontinued on 26 April 2026 and the Sora API on 24 September 2026. The same deprecations page lists `sora-2` with no one-to-one replacement. Yet Microsoft Learn's models page still described `sora-2` as "in preview" on the same day, and we could not verify its Azure shutdown date. Because the sources disagree, this lesson does not use or recommend a video model.

## Pictures from 2023

These three pictures were made in June 2023 with DALL·E 2, which is now retired. They show what image generators could do then; use a current model if you want to repeat the experiment.

![A closeup watercolor portrait of a young male literature teacher holding a book](images/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.png) |  ![A closeup oil portrait of a young female computer science teacher with a computer](images/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.png) | ![An oil portrait of an older male mathematics teacher standing in front of a blackboard](images/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.png)
----|----|----
June 2023, DALL·E 2 (retired). Prompt: *a closeup watercolor portrait of young male teacher of literature with a book* | June 2023, DALL·E 2 (retired). Prompt: *a closeup oil portrait of young female teacher of computer science with a computer* | June 2023, DALL·E 2 (retired). Prompt: *a closeup oil portrait of old male teacher of mathematics in front of blackboard*

Generated images can reflect biases in training data or misrepresent people and details. Evaluate outputs for the intended use, tell people when an image is AI-generated, and do not treat generated content as evidence.

## Trying a hosted text-to-image model

If you want to generate and edit images with a current hosted model, see the optional [MAI image models lab](../../4-ComputerVision/X1-MAIVision/README.md). It needs an Azure account, costs money per image, and was tested live on one model on 2026-12-11.

## References

* VQGAN Paper: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP Paper: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)