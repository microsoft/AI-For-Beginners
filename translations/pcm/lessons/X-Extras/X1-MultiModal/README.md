# Netwọk̀ Mọ́dèlì Ọ̀pọ̀-Modal

After transformer model don succeed for solving NLP tasks, dem don apply similar architectures to computer vision. Multimodal models dey combine different kinds of data, like images and text. This lesson introduce CLIP, wey dey match images to text, and then the generators wey dey create images from text: DALL·E (mọdẹl wey dem don retire, dem keep am as history) and the hosted text-to-image models wey replace am.

## Pre-training Weh Dey Compare Language and Image (CLIP)

The main idea of CLIP na to fit compare text prompts with image and determine how well the image match the prompt.

![CLIP dey use separate image and text encoders to compare paired representations](../../../../../translated_images/pcm/clip-arch.b3dbf20b4e8ed8be.webp)

> *Picture from [OpenAI CLIP blog post](https://openai.com/index/clip/)*

Dem train the model with images wey dem get from Internet and their captions. For each batch, we take N pairs of (image, text), and change dem to some vector representations I<sub>1</sub>,..., I<sub>N</sub> / T<sub>1</sub>, ..., T<sub>N</sub>. Dem go then match those representations together. Dem define the loss function to increase cosine similarity between vectors wey belong to one pair (for example I<sub>i</sub> and T<sub>i</sub>), and reduce cosine similarity between all the other pairs. Na why dem call this approach **contrastive**.

You fit get the CLIP model and library from [OpenAI GitHub repository](https://github.com/openai/CLIP). Dem describe the approach for [OpenAI CLIP blog post](https://openai.com/index/clip/), and explain am well-well for the paper [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf).

After dem don pre-train this model, we fit give am images and text prompts to get similarity scores. If we apply softmax to the scores, e go produce relative values for the candidates we supply, no be calibrated probabilities say description na true. The prompts and alternatives we choose dey affect the scores and predictions. We fit use CLIP for different tasks:

**Image Classification**

Make we say we need classify images as cats, dogs or humans. For this case, we fit give the model one image and series of text prompts: "*picture of cat*", "*picture of dog*", "*picture of human*". Choose the prompt wey get the highest similarity score, but remember say the correct description fit no dey among the choices.

![The same CLIP diagram: e score each image against every text prompt for grid; classification choose the highest score for one image row](../../../../../translated_images/pcm/clip-class.3af42ef0b2b19369.webp)

> *Picture from [OpenAI CLIP blog post](https://openai.com/index/clip/)*

**Text-Based Image Search**

We fit do the opposite too. If we get collection of images, we fit pass the collection to the model, plus one text prompt - this go give us the image wey resemble the prompt pass.

## ✍️ Example: [Use CLIP for Image Classification and Image Search](Clip.ipynb)

Open [Clip.ipynb](Clip.ipynb) notebook to see how CLIP dey work.

## Image Generation with VQGAN+CLIP

We fit use CLIP too for **image generation** from text prompt. To do this, we need **generator model** wey fit generate images from some vector input. Dem call one of these models [VQGAN](https://compvis.github.io/taming-transformers/) (Vector-Quantized GAN).

The VQGAN approach dey combine convolutional image encoder and decoder with learned **codebook**, collection of image parts wey dem fit reuse. During training, patch-based **discriminator** dey help the decoder produce realistic details. The discriminator na network wey dey judge whether each image patch look real. Autoregressive transformer go then learn to predict sequences of codebook entries, na so the original work dey generate new images. Separate CLIP-guided optimization fit use the decoder without sampling from that transformer.

Learn more about VQGAN for [Taming Transformers](https://compvis.github.io/taming-transformers/) website.

VQGAN and ordinary GAN no dey guarantee say every input go produce coherent image. CLIP guidance give way to direct generation toward text description, but e no guarantee say the result go match am.

![Generator dey produce image wey CLIP dey compare with text prompt; the comparison dey guide optimization](../../../../../translated_images/pcm/vqgan.5027fe05051dfa31.webp)

To generate image wey match text prompt, we start with some random encoding vector wey we pass through VQGAN to produce image. Then CLIP dey produce loss function wey show how well the image match the text prompt. The goal na to reduce this loss, using back propagation to adjust the input vector parameters.

One library wey implement VQGAN+CLIP na [Pixray](https://github.com/pixray/pixray). Dem never change its main branch since 2022, so treat am as historical example, no be tool to start with.

![Picture wey Pixray produce](../../../../../translated_images/pcm/a_closeup_watercolor_portrait_of_young_male_teacher_of_literature_with_a_book.2384968e9db8a0d0.webp) |  ![Picture wey Pixray produce](../../../../../translated_images/pcm/a_closeup_oil_portrait_of_young_female_teacher_of_computer_science_with_a_computer.e0b6495f210a4390.webp) | ![Picture wey Pixray produce](../../../../../translated_images/pcm/a_closeup_oil_portrait_of_old_male_teacher_of_math.5362e67aa7fc2683.webp)
----|----|----
Picture wey dem generate from prompt *closeup watercolor portrait of young male teacher of literature with a book* | Picture wey dem generate from prompt *closeup oil portrait of young female teacher of computer science with a computer* | Picture wey dem generate from prompt *closeup oil portrait of old male teacher of mathematics in front of blackboard*

> Pictures from **Artificial Teachers** collection by [Dmitry Soshnikov](http://soshnikov.com)

## DALL·E (wey dem retire) and wetin replace am

DALL·E na OpenAI first text-to-image family wey plenty people know. Dem don **retire am**, so you no fit run am today. E still worth knowing as history, because the two versions use two different ideas.

* **DALL·E 1** ([announcement](https://openai.com/index/dall-e/)) na GPT-3 version wey get 12 billion parameters. E read the text and image as one stream of tokens, so e fit continue text prompt with image tokens.
* **DALL·E 2** ([announcement](https://openai.com/index/dall-e-2/)) use **diffusion model** wey CLIP image embeddings guide instead of one token stream. Diffusion model dey start from random noise and remove am small-small. See the [authors research description](https://openai.com/index/hierarchical-text-conditional-image-generation-with-clip-latents/).

OpenAI [deprecations page](https://developers.openai.com/api/docs/deprecations) (wey dem read on 2026-12-11) list `dall-e-2` and `dall-e-3` with shutdown date of 12 May 2026 and point to its image generation guide as the replacement. Microsoft Learn [list of models wey dem sell directly through Azure](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) (wey dem read on 2026-12-11) no list any DALL·E model again. We no fit confirm when DALL·E 1 stop to dey available.

### Today text-to-image models

For Microsoft Foundry, text-to-image models now mostly come from two families: OpenAI **gpt-image** models and Microsoft **MAI-Image** models. The Learn page wey dey above list the gpt-image models, and the optional [MAI image models lab](../../4-ComputerVision/X1-MAIVision/README.md) dey use the MAI-Image API.

How dem different from the 2021 and 2022 approaches? Diffusion, the idea wey dey behind DALL·E 2, don become common foundation for image generators, and Microsoft describe MAI-Image 2.7 as diffusion-based for its [model card](https://microsoft.ai/pdf/MAI-Image-2.7-Model-Card.pdf) (the PDF wey we read get November 2026 date). We no fit find similar architecture description for the gpt-image models, so we no dey claim say dem get one. Two practical differences dey easier to check: current models fit also **edit** image wey you supply, and you call dem as hosted service with your own deployment, no be by running model yourself.

Model names and dates dey change quick, so this table na snapshot, no be recommendation. Check the [Foundry model retirement schedule](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) before you use any model.

**Image models as of December 2026** (Microsoft Learn, wey dem read on 2026-12-11)

| Model | Stage | Retirement date |
|---|---|---|
| gpt-image-1 | Preview | 2026-10-28 (don retire already) |
| gpt-image-1-mini | GA | 2027-04-07 |
| gpt-image-1.5 | GA | 2027-06-16 |
| gpt-image-2 | GA | 2027-10-21 |
| gpt-image-2.5-flare | GA | 2027-09-09 |
| gpt-image-2.5-sunburst | GA | 2027-09-09 |
| MAI-Image-2.6 and 2.6-Flash | GA for retirement schedule, Preview for models page | 2027-05-01 |
| MAI-Image-2.7 and 2.7-Flash | Preview | dem no list am |

Dates for OpenAI own API fit different from Azure dates. For example, OpenAI deprecations page list `gpt-image-2` with shutdown date of 10 February 2027, wey earlier pass the Azure date above. Always check the platform wey you go use. We no fit confirm too whether every model dey open to new users or e need registration; Microsoft [limited access page](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/limited-access) talk say na only models wey dem mark as limited access need registration.

### Text-to-video

Models fit generate short videos from text too. OpenAI Sora na the one wey people know pass. OpenAI [help article](https://help.openai.com/en/articles/20001152-what-to-know-about-the-sora-discontinuation) (wey dem read on 2026-12-11) talk say dem discontinue the Sora website and app on 26 April 2026 and the Sora API on 24 September 2026. The same deprecations page list `sora-2` without one-to-one replacement. But Microsoft Learn models page still describe `sora-2` as "in preview" that same day, and we no fit verify its Azure shutdown date. Because the sources no agree, this lesson no use or recommend video model.

## Pictures from 2023

Dem make these three pictures for June 2023 with DALL·E 2, wey dem don retire now. Dem show wetin image generators fit do that time; use current model if you wan repeat the experiment.

![Closeup watercolor portrait of young male literature teacher wey dey hold book](../../../../../translated_images/pcm/DALL·E%202023-06-20%2015.56.56%20-%20a%20closeup%20watercolor%20portrait%20of%20young%20male%20teacher%20of%20literature%20with%20a%20book.6c235e8271d9ed10.webp) |  ![Closeup oil portrait of young female computer science teacher with computer](../../../../../translated_images/pcm/DALL·E%202023-06-20%2015.57.43%20-%20a%20closeup%20oil%20portrait%20of%20young%20female%20teacher%20of%20computer%20science%20with%20a%20computer.f21dc4166340b6c8.webp) | ![Oil portrait of older male mathematics teacher wey stand for front of blackboard](../../../../../translated_images/pcm/DALL·E%202023-06-20%2015.58.42%20-%20%20a%20closeup%20oil%20portrait%20of%20old%20male%20teacher%20of%20mathematics%20in%20front%20of%20blackboard.d331c2dfbdc3f7c4.webp)
----|----|----
June 2023, DALL·E 2 (wey dem retire). Prompt: *closeup watercolor portrait of young male teacher of literature with a book* | June 2023, DALL·E 2 (wey dem retire). Prompt: *closeup oil portrait of young female teacher of computer science with a computer* | June 2023, DALL·E 2 (wey dem retire). Prompt: *closeup oil portrait of old male teacher of mathematics in front of blackboard*

Images wey dem generate fit show bias from training data or misrepresent people and details. Check whether outputs fit the way you wan use dem, tell people when AI generate an image, and no treat generated content as evidence.

## Try hosted text-to-image model

If you wan generate and edit images with current hosted model, check the optional [MAI image models lab](../../4-ComputerVision/X1-MAIVision/README.md). E need Azure account, e cost money for each image, and dem test am live with one model on 2026-12-11.

## References

* VQGAN Paper: [Taming Transformers for High-Resolution Image Synthesis](https://compvis.github.io/taming-transformers/paper/paper.pdf)
* CLIP Paper: [Learning Transferable Visual Models From Natural Language Supervision](https://arxiv.org/pdf/2103.00020.pdf)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->