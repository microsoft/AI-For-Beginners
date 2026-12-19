# Segmentation

We don learn before about Object Detection, wey dey allow us locate objects for image by predicting dia *bounding boxes*. But for some tasks, we no need only bounding boxes, but also more precise object localization. Dem dey call dis task  **segmentation**.

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ai/quiz/23)

We fit see segmentation as **pixel classification**, but for **every** pixel for image, we gats predict im class (*background* wey be one of di classes). Get two main segmentation algorithms:

* **Semantic segmentation** only dey tell us di pixel class, e no dey distinguish different objects wey belong to di same class
* **Instance segmentation** dey divide classes into different instances.

For example, these sheep na different objects, but for semantic segmentation, all sheep dey represent one class.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/pcm/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Image from [this blog post](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Different neural architectures dey for segmentation, but dem all get di same structure. E kind of resemble di autoencoder wey you learn about before, but instead of breaking down di original image, our goal na to break down one **mask**. So, segmentation network get these parts:

* **Encoder** dey extract features from input image
* **Decoder** dey turn those features into di **mask image**, wey get di same size and number of channels wey match di number of classes.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/pcm/segm.92442f2cb42ff4fa.webp" width="80%">

> Image from [this publication](https://arxiv.org/pdf/2001.05566.pdf)

We suppose especially mention di loss function wey dem dey use for segmentation. When we use classical autoencoders, we need measure how similar two images be, and we fit use mean square error (MSE) to do am. For segmentation, each pixel for di target mask image dey represent di class number (one-hot-encoded along the third dimension), so we need use loss functions wey dem design for classification - cross-entropy loss, wey dem average across all pixels. If di mask na binary - **binary cross-entropy loss** (BCE) dem dey use.

> ✅ One-hot encoding na one way to encode class label into vector wey im length equal di number of classes. Make you check [this article](https://datagy.io/sklearn-one-hot-encode/) about this technique.

## Segmentation for Medical Imaging

For dis lesson, we go see segmentation as e dey work by training di network to recognize human nevi (wey dem also dey call moles) for medical images. Di image source na di PH² dermoscopic image database, wey dem describe for [Mendonça and colleagues' 2013 paper](https://doi.org/10.1109/EMBC.2013.6610779). Di old archive link no dey work, and dem never verify any current authorized download or di terms. Check di dataset setup note for either notebook before you continue. Dis dataset get 200 images wey belong to three classes: typical nevus, atypical nevus, and melanoma. All images also get one matching **mask** wey outline di nevus.

> ✅ Dis technique dey especially suitable for dis kind medical imaging, but wetin other real-world uses you fit imagine?

<img alt="navi" src="../../../../../translated_images/pcm/navi.2f20b727910110ea.webp"/>

> Image from the PH<sup>2</sup> Database

We go train one model to segment any nevus from im background.

## ✍️ Practice: Semantic Segmentation

Open di notebooks below to learn more about different semantic segmentation architectures, practice how to work with dem, and see dem for action.

* [Semantic Segmentation Pytorch](SemanticSegmentationPytorch.ipynb)
* [Semantic Segmentation TensorFlow](SemanticSegmentationTF.ipynb)

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Wetin we don learn

Segmentation na powerful technique for image classification, wey dey move beyond bounding boxes reach classification for each pixel. Dem dey use am for medical imaging, among other things.

## 🚀 Challenge

Body segmentation na one of di common tasks we fit do with images of people. Other important tasks include **skeleton detection** and **pose detection**. Try out [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) library to see how dem fit use pose detection.

## Review and Self-Study

Dis [wikipedia article](https://wikipedia.org/wiki/Image_segmentation) dey give good overview of di different ways dem dey use dis technique. Learn more by yourself about di subdomains of Instance segmentation and Panoptic segmentation for dis field of study.

## [Assignment](lab/README.md)

For dis lab, try **human body segmentation** using [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) from Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->