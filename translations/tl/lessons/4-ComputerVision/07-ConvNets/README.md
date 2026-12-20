# Mga Convolutional Neural Network

Nakita na natin dati na mahusay humawak ng mga larawan ang mga neural network, at nakakakilala pa nga ng mga sulat-kamay na digit mula sa MNIST dataset ang isang perceptron na may iisang layer lamang nang may katanggap-tanggap na katumpakan. Gayunman, natatangi ang MNIST dataset, at nakasentro ang lahat ng digit sa loob ng larawan, kaya mas simple ang gawain.

## [Pagsusulit bago ang lektura](https://ff-quizzes.netlify.app/en/ai/quiz/13)

Sa totoong buhay, nais nating makakilala ng mga bagay sa isang larawan anuman ang eksaktong kinalalagyan ng mga ito. Naiiba ang computer vision sa pangkalahatang klasipikasyon, dahil kapag sinusubukan nating hanapin ang isang partikular na bagay sa larawan, sinusuri natin ito upang maghanap ng ilang partikular na **pattern** at mga kumbinasyon ng mga ito. Halimbawa, kapag naghahanap ng pusa, maaari muna tayong maghanap ng mga pahalang na linya na maaaring maging mga bigote, at pagkatapos, maaaring ipahiwatig ng isang partikular na kombinasyon ng mga bigote na larawan nga ito ng pusa. Mahalaga ang relatibong posisyon at paglitaw ng ilang pattern, hindi ang eksaktong posisyon ng mga ito sa larawan.

Upang makuha ang mga pattern, gagamitin natin ang konsepto ng **mga convolutional filter**. Gaya ng alam ninyo, kinakatawan ang isang larawan ng 2D-matrix, o 3D-tensor na may lalim ng kulay. Ang paglalapat ng filter ay nangangahulugang kukuha tayo ng medyo maliit na **filter kernel** matrix, at para sa bawat pixel sa orihinal na larawan, kukuwentahin natin ang weighted average nito kasama ng mga kalapit na punto. Maihahalintulad natin ito sa isang maliit na bintanang dumudulas sa buong larawan at kinukuha ang average ng lahat ng pixel ayon sa mga timbang sa matrix ng filter kernel.

![Filter para sa patayong gilid](../../../../../translated_images/tl/filter-vert.b7148390ca0bc356.webp) | ![Filter para sa pahalang na gilid](../../../../../translated_images/tl/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Larawan ni Dmitry Soshnikov

Halimbawa, kung ilalapat natin sa mga digit ng MNIST ang mga 3x3 na filter para sa patayo at pahalang na gilid, makakakuha tayo ng mga highlight (hal. matataas na halaga) sa mga bahaging may patayo at pahalang na gilid sa orihinal nating larawan. Kaya magagamit ang dalawang filter na ito upang "maghanap" ng mga gilid. Gayundin, maaari tayong magdisenyo ng iba't ibang filter upang maghanap ng iba pang mabababang antas na pattern:

<img src="../../../../../translated_images/tl/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Larawan ng [Leung-Malik Filter Bank](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Gayunman, bagaman maaari tayong manu-manong magdisenyo ng mga filter upang kumuha ng ilang pattern, maaari rin nating idisenyo ang network sa paraang awtomatiko nitong matutuhan ang mga pattern. Isa ito sa mga pangunahing ideya sa likod ng CNN.

## Pangunahing ideya sa likod ng CNN

Nakabatay sa sumusunod na mahahalagang ideya ang paraan ng paggana ng mga CNN:

* Nakakakuha ng mga pattern ang mga convolutional filter
* Maaari nating idisenyo ang network sa paraang awtomatikong matutuhan ang mga filter
* Maaari rin nating gamitin ang parehong pamamaraan upang makahanap ng mga pattern sa mga feature na may mataas na antas, hindi lamang sa orihinal na larawan. Kaya gumagana ang pagkuha ng feature ng CNN sa isang herarkiya ng mga feature, mula sa mga kumbinasyon ng pixel na mababa ang antas hanggang sa mga kumbinasyon ng mga bahagi ng larawan na mas mataas ang antas.

![Herarkikal na Pagkuha ng Feature](../../../../../translated_images/tl/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Larawan mula sa [isang papel nina Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), batay sa [kanilang pananaliksik](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Mga Ehersisyo: Convolutional Neural Network

Ipagpatuloy natin ang pagtuklas kung paano gumagana ang mga convolutional neural network at kung paano tayo makakagawa ng mga filter na natuturuan, sa pamamagitan ng pagsagot sa mga kaukulang notebook:

* [Convolutional Neural Networks - PyTorch](ConvNetsPyTorch.ipynb)
* [Convolutional Neural Networks - TensorFlow](ConvNetsTF.ipynb)

## Arkitekturang Pyramide

Karamihan sa mga CNN na ginagamit sa pagproseso ng larawan ay sumusunod sa tinatawag na arkitekturang pyramide. Karaniwang may medyo kaunting filter ang unang convolutional layer na inilalapat sa mga orihinal na larawan (8-16), na tumutugma sa iba't ibang kumbinasyon ng pixel, gaya ng mga pahalang na/at patayong linya ng mga stroke. Sa susunod na antas, binabawasan natin ang spatial na dimensyon ng network at dinaragdagan ang bilang ng mga filter, na tumutugma sa mas maraming posibleng kumbinasyon ng mga payak na feature. Sa bawat layer, habang papalapit tayo sa panghuling classifier, lumiliit ang spatial na dimensyon ng larawan at dumarami ang mga filter.

Bilang halimbawa, tingnan natin ang arkitektura ng VGG-16, isang network na nakamit ang 92.7% katumpakan sa top-5 classification ng ImageNet noong 2014:

![Mga Layer ng ImageNet](../../../../../translated_images/tl/vgg-16-arch1.d901a5583b3a51ba.webp)

![Pyramid ng ImageNet](../../../../../translated_images/tl/vgg-16-arch.64ff2137f50dd49f.webp)

> Larawan mula sa [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Mga Pinakakilalang Arkitektura ng CNN

[Ipagpatuloy ang pag-aaral tungkol sa mga pinakakilalang arkitektura ng CNN](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->