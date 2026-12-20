# Segmentation

Natutuhan na natin noon ang Object Detection, na nagbibigay-daan sa pagtukoy ng mga bagay sa larawan sa pamamagitan ng paghula sa mga *kahon ng hangganan ng mga ito*. Gayunman, para sa ilang gawain, hindi lang mga kahon ng hangganan ang kailangan natin, kundi mas tumpak ding pagtukoy sa lokasyon ng mga bagay. Tinatawag ang gawaing ito na  **segmentation**.

## [Pagsusulit bago ang aralin](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Maaaring tingnan ang segmentation bilang **pag-uuri ng mga pixel**, samantalang para sa **bawat** pixel ng larawan, kailangan nating hulaan ang klase nito (*background* na isa sa mga klase). May dalawang pangunahing algorithm ng segmentation:

* **Semantic segmentation** ay nagsasabi lamang ng klase ng pixel at hindi pinag-iiba ang magkakaibang bagay na kabilang sa iisang klase
* **Instance segmentation** ang naghahati sa mga klase ayon sa magkakaibang instance.

Halimbawa, magkakaibang bagay ang mga tupang ito sa instance segmentation, ngunit iisang klase lamang ang kinakatawan ng lahat ng tupa sa semantic segmentation.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/tl/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Larawan mula sa [blog post na ito](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

May iba't ibang neural architecture para sa segmentation, ngunit pare-pareho ang estruktura ng mga ito. Sa isang banda, katulad ito ng autoencoder na natutuhan mo noon, ngunit sa halip na buuin muli ang orihinal na larawan, layunin nating buuin ang isang **mask**. Kaya, may mga sumusunod na bahagi ang isang segmentation network:

* **Encoder** ang kumukuha ng mga feature mula sa input na larawan
* **Decoder** na nagbabago sa mga feature na iyon bilang **larawan ng mask**, na kapareho ang laki at bilang ng channel nito sa bilang ng mga klase.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/tl/segm.92442f2cb42ff4fa.webp" width="80%">

> Larawan mula sa [lathalaing ito](https://arxiv.org/pdf/2001.05566.pdf)

Dapat nating bigyang-pansin lalo na ang loss function na ginagamit para sa segmentation. Kapag gumagamit ng mga klasikong autoencoder, kailangan nating sukatin ang pagkakatulad ng dalawang larawan, at maaari nating gamitin ang mean square error (MSE) para rito. Sa segmentation, kinakatawan ng bawat pixel sa target na larawan ng mask ang numero ng klase (na naka-one-hot encode sa ikatlong dimensyon), kaya kailangan nating gumamit ng mga loss function na partikular sa classification—cross-entropy loss, na kinukuha ang average sa lahat ng pixel. Kung binary ang mask— **binary cross-entropy loss** (BCE) ang ginagamit.

> ✅ Paraan ang one-hot encoding upang i-encode ang label ng klase bilang vector na ang haba ay katumbas ng bilang ng mga klase. Tingnan ang [artikulong ito](https://datagy.io/sklearn-one-hot-encode/) tungkol sa paraang ito.

## Segmentation para sa Medical Imaging

Sa araling ito, makikita natin ang segmentation sa aktuwal na paggamit sa pamamagitan ng pagsasanay sa network na kumilala ng mga nunal ng tao (na tinatawag ding mga nunal) sa mga medikal na larawan. Nagmula ang mga larawan sa PH² dermoscopic image database, na inilarawan sa [papel noong 2013 nina Mendonça at mga kasama](https://doi.org/10.1109/EMBC.2013.6610779). Hindi na magagamit ang dating link ng archive, at hindi pa nabeberipika ang kasalukuyang awtorisadong pag-download at mga tuntunin nito. Tingnan ang tala tungkol sa pag-set up ng dataset sa alinman sa mga notebook bago magpatuloy. May 200 larawan ang dataset na ito na kabilang sa tatlong klase: karaniwang nevus, atypical nevus, at melanoma. May katumbas ding **mask** ang lahat ng larawan na nagbabalangkas sa nevus.

> ✅ Angkop na angkop ang paraang ito para sa ganitong uri ng medical imaging, ngunit anu-ano pang mga aplikasyon nito sa totoong mundo ang naiisip mo?

<img alt="navi" src="../../../../../translated_images/tl/navi.2f20b727910110ea.webp"/>

> Larawan mula sa PH<sup>2</sup> Database

Magsasanay tayo ng modelo upang i-segment ang anumang nevus mula sa background nito.

## ✍️ Mga pagsasanay: Semantic Segmentation

Buksan ang mga notebook sa ibaba upang matuto pa tungkol sa iba't ibang semantic segmentation architecture, magsanay sa paggamit ng mga ito, at makita ang mga ito sa aktuwal na paggamit.

* [Semantic Segmentation Pytorch](SemanticSegmentationPytorch.ipynb)
* [Semantic Segmentation TensorFlow](SemanticSegmentationTF.ipynb)

## [Pagsusulit pagkatapos ng aralin](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Konklusyon

Napakahusay na teknik ang segmentation para sa pag-uuri ng larawan, dahil lumalampas ito sa mga kahon ng hangganan at nag-uuri sa antas ng pixel. Ginagamit ito sa medical imaging at sa iba pang aplikasyon.

## 🚀 Hamon

Isa lamang ang body segmentation sa mga karaniwang gawaing maaari nating gawin gamit ang mga larawan ng tao. Kabilang sa iba pang mahahalagang gawain ang **pagtukoy ng skeleton** at **pagtukoy ng pose**. Subukan ang [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) library upang makita kung paano magagamit ang pagtukoy ng pose.

## Pagbabalik-aral at Sariling Pag-aaral

Nagbibigay ang [artikulo sa Wikipedia na ito](https://wikipedia.org/wiki/Image_segmentation) ng magandang pangkalahatang-ideya ng iba't ibang aplikasyon ng teknik na ito. Mag-aral pa nang mag-isa tungkol sa mga subdomain ng Instance segmentation at Panoptic segmentation sa larangang ito.

## [Takdang-aralin](lab/README.md)

Sa laboratoryong ito, subukan ang **segmentation ng katawan ng tao** gamit ang [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) mula sa Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->