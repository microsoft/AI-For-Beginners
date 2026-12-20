# CNN Architecture Weh People Know Well

### VGG-16

VGG-16 na network wey get 92.7% accuracy for ImageNet top-5 classification for 2014. E get dis layer structure:

![ImageNet Layers](../../../../../translated_images/pcm/vgg-16-arch1.d901a5583b3a51ba.webp)

As you fit see, VGG dey follow traditional pyramid architecture, wey be sequence of convolution-pooling layers.

![ImageNet Pyramid](../../../../../translated_images/pcm/vgg-16-arch.64ff2137f50dd49f.webp)

> Picture from [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet na family of models wey Microsoft Research propose for 2015. Di main idea for ResNet na to use **residual blocks**:

<img src="../../../../../translated_images/pcm/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Picture from [dis paper](https://arxiv.org/pdf/1512.03385.pdf)

Di reason to use identity pass-through na make our layer predict **di difference** between di result from one layer before am and di output of di residual block - na why dem call am *residual*. E much easier to train those blocks, and person fit build very deep networks by stacking plenty of dem (di variants wey common pass na ResNet-50, ResNet-101 and ResNet-152, where di number na how many layers dey).

You fit still think of dis network as something wey fit adjust e complexity to di dataset. At di beginning, when you just start to train di network, di weight values dey small, and most of di signal dey pass through identity layers. As training dey go on and weights dey become bigger, di importance of network parameters dey grow, and di networks dey adjust to get di expressive power wey dem need to classify training images well.

### Google Inception

Google Inception architecture carry dis idea go one step further, and build each network layer as combination of different paths:

<img src="../../../../../translated_images/pcm/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Picture from [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

For here, we need emphasize di work wey 1x1 convolutions dey do, because at first dem no make sense. Why we go need run 1x1 filter through di image? But you need remember say convolution filters dey work with different depth channels too (at first - RGB colors, for later layers - channels for different filters), and dem dey use 1x1 convolution to mix those input channels together with different trainable weights. Person fit also see am as downsampling (pooling) for channel dimension.

Na here you go find [one good blog post](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) about di matter, and [di original paper](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet na family of models wey dem reduce dia size, and wey fit mobile devices. Use dem if resources no plenty, and you fit sacrifice small accuracy. Di main idea behind dem na wetin dem dey call **depthwise separable convolution**, wey dey allow person represent convolution filters as combination of spatial convolutions and 1x1 convolution across depth channels. Dis dey reduce di number of parameters well well, so di network go smaller and e go easier to train with less data too.

Na here you go find [one good blog post about MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Conclusion

For dis unit, you don learn di main idea behind computer vision neural networks - convolutional networks. Real-life architectures wey dey power image classification, object detection, and even image generation networks, all dey based on CNNs, just with more layers and some extra training tricks.

## 🚀 Challenge

For di notebooks wey come with dis, you go find notes for di bottom about how to get better accuracy. Try some experiments see whether you fit get higher accuracy.

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Review & Self Study

Even though dem dey use CNNs mostly for Computer Vision tasks, dem dey generally good for pulling out patterns wey get fixed size. For example, if we dey work with sounds, we fit also wan use CNNs to find some specific patterns for audio signal - for dat case, filters go be 1-dimensional (and dem go call dis CNN 1D-CNN). Sometimes dem dey use 3D-CNN too to pull out features for multi-dimensional space, like certain events wey dey happen for video - CNN fit catch some patterns of how features dey change over time. Do some review and self-study about other tasks wey person fit do with CNNs.

## [Assignment](lab/README.md)

For dis lab, na your work to classify different cat and dog breeds. Dis images get more complexity pass MNIST dataset and dem get higher dimensions, and classes dey more than 10.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->