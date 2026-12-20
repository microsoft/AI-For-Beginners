# Mga Kilalang Arkitektura ng CNN

### VGG-16

Ang VGG-16 ay isang network na nakamit ang 92.7% katumpakan sa ImageNet top-5 classification noong 2014. Mayroon itong sumusunod na estruktura ng mga layer:

![Mga Layer ng ImageNet](../../../../../translated_images/tl/vgg-16-arch1.d901a5583b3a51ba.webp)

Gaya ng nakikita mo, sumusunod ang VGG sa tradisyonal na arkitekturang hugis-piramide, na binubuo ng sunod-sunod na convolution-pooling layer.

![Piramide ng ImageNet](../../../../../translated_images/tl/vgg-16-arch.64ff2137f50dd49f.webp)

> Larawan mula sa [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

Ang ResNet ay isang pamilya ng mga modelong iminungkahi ng Microsoft Research noong 2015. Ang pangunahing ideya ng ResNet ay gumamit ng **mga residual block**:

<img src="../../../../../translated_images/tl/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Larawan mula sa [papel na ito](https://arxiv.org/pdf/1512.03385.pdf)

Ang dahilan ng paggamit ng identity pass-through ay upang ipahula sa ating layer **ang pagkakaiba** sa pagitan ng resulta ng isang naunang layer at ng output ng residual block—kaya tinawag itong *residual*. Mas madaling sanayin ang mga block na ito, at makabubuo ng napakalalalim na network sa pamamagitan ng pagsasalansan ng marami sa mga block na ito (ang pinakakaraniwang variant ay ResNet-50, ResNet-101 at ResNet-152, kung saan ang numero ay tumutukoy sa bilang ng mga layer).

Maaari mo ring isipin na kayang iakma ng network na ito ang pagiging kumplikado nito sa dataset. Sa simula, kapag sinisimulan mo pa lang sanayin ang network, mababa ang mga halaga ng weights, at dumaraan ang karamihan sa signal sa mga identity layer na nagsisilbing pass-through. Habang nagpapatuloy ang pagsasanay at lumalaki ang mga weight, tumitindi ang kahalagahan ng mga parameter ng network, at umaangkop ang network upang matugunan ang kinakailangang kakayahang magpahayag ng mga pattern at maiuri nang tama ang mga larawan sa pagsasanay.

### Google Inception

Mas pinauunlad pa ng arkitektura ng Google Inception ang ideyang ito, at binubuo nito ang bawat layer ng network bilang kombinasyon ng ilang magkakaibang landas:

<img src="../../../../../translated_images/tl/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Larawan mula sa [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Dito, kailangan nating bigyang-diin ang papel ng mga 1x1 convolution, dahil sa una ay wala itong saysay. Bakit natin kailangang patakbuhin ang larawan sa isang 1x1 filter? Gayunman, tandaan na gumagana rin ang mga convolution filter sa ilang depth channel (sa orihinal—mga kulay ng RGB; sa mga susunod na layer—mga channel para sa iba't ibang filter), at ginagamit ang 1x1 convolution upang paghaluin ang mga input channel na iyon gamit ang iba't ibang trainable weights. Maaari rin itong tingnan bilang downsampling (pooling) sa dimensyon ng channel.

Narito ang [isang magandang blog post](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) tungkol sa paksang ito, at [ang orihinal na papel](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

Ang MobileNet ay isang pamilya ng mga modelong mas maliit ang laki at angkop para sa mga mobile device. Gamitin ang mga ito kung kapos ka sa resources at kaya mong isakripisyo ang kaunting katumpakan. Ang pangunahing ideya sa likod ng mga ito ay ang tinatawag na **depthwise separable convolution**, na nagbibigay-daan upang katawanin ang mga convolution filter bilang kombinasyon ng mga spatial convolution at 1x1 convolution sa mga depth channel. Lubha nitong binabawasan ang bilang ng mga parameter, kaya mas maliit ang network at mas madali rin itong sanayin gamit ang mas kaunting data.

Narito ang [isang magandang blog post tungkol sa MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Konklusyon

Sa yunit na ito, natutuhan mo ang pangunahing konsepto sa likod ng mga neural network para sa computer vision—ang mga convolutional network. Nakabatay sa CNN ang mga arkitekturang ginagamit sa totoong mundo para sa image classification, object detection, at maging sa mga network na lumilikha ng mga larawan; mas marami lamang silang layer at may ilang karagdagang paraan ng pagsasanay.

## 🚀 Hamon

Sa mga kasamang notebook, may mga tala sa ibaba tungkol sa kung paano makakamit ang mas mataas na katumpakan. Magsagawa ng ilang eksperimento upang malaman kung makakamit mo ang mas mataas na katumpakan.

## [Pagsusulit pagkatapos ng lektyur](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Pagbabalik-aral at Sariling Pag-aaral

Bagaman pinakamadalas gamitin ang mga CNN sa mga gawain sa Computer Vision, mahusay din ang mga ito sa pagkuha ng mga pattern na may takdang laki. Halimbawa, kung tunog ang sinusuri natin, maaari rin tayong gumamit ng CNN upang maghanap ng mga partikular na pattern sa audio signal—kung gayon, magiging isang dimensyon ang mga filter (at tatawagin itong 1D-CNN). Gayundin, minsan ginagamit ang 3D-CNN upang kumuha ng mga feature sa espasyong maraming dimensyon, gaya ng ilang partikular na pangyayaring nagaganap sa video—kayang matukoy ng CNN ang mga pattern ng pagbabago ng mga feature sa paglipas ng panahon. Magsagawa ng pagbabalik-aral at sariling pag-aaral tungkol sa iba pang mga gawaing maaaring isagawa gamit ang mga CNN.

## [Takdang-aralin](lab/README.md)

Sa laboratoryong ito, inaatasan kang uriin ang iba't ibang lahi ng pusa at aso. Mas kumplikado ang mga larawang ito kaysa sa dataset ng MNIST at mas mataas ang dimensyon ng mga ito; mayroon ding mahigit 10 klase.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->