# Pagtukoy ng Bagay

Ang mga modelo ng pag-uuri ng larawan na natalakay natin sa ngayon ay tumanggap ng larawan at nagbigay ng kategoryang resulta, gaya ng klaseng 'numero' sa isang problema sa MNIST. Gayunman, sa maraming pagkakataon, hindi lang natin gustong malaman na may mga bagay sa isang larawan—gusto rin nating matukoy ang eksaktong lokasyon ng mga ito. Ito mismo ang layunin ng **pagtukoy ng bagay**.

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Pagtukoy ng Bagay](../../../../../translated_images/tl/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Larawan mula sa [website ng YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Payak na Paraan sa Pagtukoy ng Bagay

Kung ipagpapalagay na gusto nating makakita ng pusa sa isang larawan, ganito ang isang napakapayak na paraan ng pagtukoy ng bagay:

1. Hatiin ang larawan sa ilang tile
2. Magsagawa ng pag-uuri ng larawan sa bawat tile.
3. Maaaring ituring na naglalaman ng bagay na hinahanap ang mga tile na may sapat na mataas na activation.

![Payak na Pagtukoy ng Bagay](../../../../../translated_images/tl/naive-detection.e7f1ba220ccd08c6.webp)

> *Larawan mula sa [Notebook ng Pagsasanay](ObjectDetection.ipynb)*

Gayunman, hindi mainam ang paraang ito dahil napakalabo lamang nitong natutukoy ang bounding box ng bagay. Para sa mas eksaktong lokasyon, kailangan nating magpatakbo ng isang uri ng **regresyon** upang mahulaan ang mga coordinate ng mga bounding box—at para rito, kailangan natin ng mga partikular na dataset.

## Regresyon para sa Pagtukoy ng Bagay

[Ang post sa blog na ito](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) ay nagbibigay ng mahusay at madaling sundang panimula sa pagtukoy ng mga hugis.

## Mga Dataset para sa Pagtukoy ng Bagay

Maaari mong makita ang mga sumusunod na dataset para sa gawaing ito:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 klase
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 klase, mga bounding box at mga segmentation mask

![COCO](../../../../../translated_images/tl/coco-examples.71bc60380fa6cceb.webp)

## Mga Sukatan sa Pagtukoy ng Bagay

### Intersection over Union

Madaling sukatin kung gaano kahusay gumagana ang algorithm para sa pag-uuri ng larawan, ngunit sa pagtukoy ng bagay, kailangan nating sukatin kapwa ang kawastuhan ng klase at ang katumpakan ng hinulaang lokasyon ng bounding box. Para sa huli, ginagamit natin ang tinatawag na **Intersection over Union** (IoU), na sumusukat kung gaano kalaki ang pag-overlap ng dalawang kahon (o dalawang arbitraryong lugar) .

![IoU](../../../../../translated_images/tl/iou_equation.9a4751d40fff4e11.webp)

> *Larawan 2 mula sa [mahusay na post sa blog na ito tungkol sa IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Simple ang ideya—hahatiin natin ang lugar ng interseksiyon ng dalawang hugis sa lugar ng kanilang union. Para sa dalawang magkaparehong lugar, magiging 1 ang IoU, samantalang magiging 0 ito para sa mga lugar na walang overlap. Kung hindi, magbabago ito mula 0 hanggang 1. Karaniwan, isinasaalang-alang lamang natin ang mga bounding box na may IoU na lampas sa isang partikular na halaga.

### Average Precision

Ipagpalagay na gusto nating sukatin kung gaano kahusay nakikilala ang isang partikular na klase ng mga bagay na $C$ . Upang sukatin ito, ginagamit natin ang mga sukatan ng **Average Precision** , na kinakalkula gaya ng sumusunod:

1. Isaalang-alang ang Precision-Recall curve na nagpapakita ng katumpakan batay sa halaga ng threshold ng pagtukoy (mula 0 hanggang 1).
2. Depende sa threshold, mas marami o mas kaunting bagay ang matutukoy natin sa larawan, at magkakaiba ang mga halaga ng precision at recall.
3. Ganito ang magiging hitsura ng curve:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Larawan mula sa [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Ang average na Precision para sa isang partikular na klase na $C$ ay ang lawak sa ilalim ng curve na ito. Higit na eksakto, karaniwang hinahati sa 10 bahagi ang axis ng Recall, at kinukuha ang average ng Precision sa lahat ng puntong iyon:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP at IoU

Isasaalang-alang lamang natin ang mga pagtukoy na may IoU na lampas sa isang partikular na halaga. Halimbawa, sa dataset na PASCAL VOC, karaniwang $\mbox{IoU Threshold} = 0.5$ ang ipinapalagay, samantalang sa COCO, sinusukat ang AP para sa iba't ibang halaga ng $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Larawan mula sa [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Mean Average Precision - mAP

Ang pangunahing sukatan para sa Pagtukoy ng Bagay ay tinatawag na **Mean Average Precision**, o **mAP**. Ito ang halaga ng Average Precision na kinukuha ang average sa lahat ng klase ng bagay, at kung minsan ay pati sa iba't ibang $\mbox{IoU Threshold}$. Mas detalyadong inilalarawan ang pagkalkula ng **mAP** sa
[post sa blog na ito](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), at pati [dito, kasama ang mga halimbawa ng code](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Non-Maximum Suppression

Karaniwang nanghuhula ang mga detector ng ilang magkakapatong na kahon para sa iisang bagay. Upang mag-iwan lamang ng isang kahon bawat bagay, nagtatapos ang halos lahat ng detector sa **Non-Maximum Suppression** (NMS):

1. Pagbukud-bukurin ang mga kahon ayon sa confidence score at panatilihin ang pinakamataas ang score.
2. Alisin ang lahat ng natitirang kahon na nag-o-overlap sa napanatiling kahon nang higit sa threshold ng IoU (halimbawa, 0.5) —malamang na inilalarawan ng mga ito ang iisang bagay.
3. Ulitin ito sa mga natitirang kahon.

Inaalis ng hiwalay na **threshold ng score** ang mga kahong mababa ang confidence. Magkasamang kinokontrol ng dalawang parameter na ito ang balanse sa pagitan ng mga hindi natukoy na bagay at mga maling alarma. Maaari mong ikaw mismo ang magpatupad ng IoU, NMS at AP sa [notebook ng PyTorch](ObjectDetectionPyTorch.ipynb).

## Iba't Ibang Paraan ng Pagtukoy ng Bagay

May dalawang malawak na kategorya ng mga algorithm sa pagtukoy ng bagay:

* **Mga Region Proposal Network** (R-CNN, Fast R-CNN, Faster R-CNN). Ang pangunahing ideya ay bumuo ng **Mga Rehiyon ng Interes** (ROI) at patakbuhin ang CNN sa mga ito upang hanapin ang pinakamataas na activation. Medyo kahawig ito ng payak na paraan, maliban sa mas matalinong paraan ng pagbuo sa mga ROI. Isa sa mga pangunahing kahinaan ng ganitong mga paraan ay mabagal ang mga ito dahil kailangan nating patakbuhin nang maraming ulit ang CNN classifier sa larawan.
* **Isang pasada** (YOLO, SSD, RetinaNet) na mga paraan. Sa mga arkitekturang ito, idinisenyo natin ang network upang mahulaan ang mga klase at ROI sa iisang pasada.

### R-CNN: CNN na Batay sa mga Rehiyon

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) ay gumagamit ng [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) upang bumuo ng herarkikal na estruktura ng mga rehiyon ng ROI, na pagkatapos ay ipinapadaan sa mga CNN feature extractor at SVM classifier upang matukoy ang klase ng bagay, at sa linear regression upang matukoy ang mga coordinate ng *bounding box* . [Opisyal na Papel](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/tl/rcnn1.cae407020dfb1d1f.webp)

> *Larawan mula kina van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/tl/rcnn2.2d9530bb83516484.webp)

> *Mga larawan mula sa [blog na ito](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Katulad ng R-CNN ang paraang ito, ngunit tinutukoy ang mga rehiyon pagkatapos mailapat ang mga convolution layer.

![FRCNN](../../../../../translated_images/tl/f-rcnn.3cda6d9bb4188875.webp)

> Larawan mula sa [Opisyal na Papel](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Ang pangunahing ideya ng paraang ito ay gumamit ng neural network upang mahulaan ang mga ROI—ang tinatawag na *Region Proposal Network*. [Papel](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/tl/faster-rcnn.8d46c099b87ef30a.webp)

> Larawan mula sa [opisyal na papel](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Ganap na Convolutional Network na Batay sa mga Rehiyon

Mas mabilis pa ang algorithm na ito kaysa sa Faster R-CNN. Ganito ang pangunahing ideya:

1. Kumukuha tayo ng mga feature gamit ang ResNet-101
1. Pinoproseso ang mga feature gamit ang **Position-Sensitive Score Map**. Hinahati ang bawat bagay mula sa mga klase na $C$ sa $k\beses k$ na rehiyon, at sinasanay natin ang modelo na hulaan ang mga bahagi ng mga bagay.
1. Para sa bawat bahagi mula sa $k\beses k$ na mga rehiyon, bumoboto ang lahat ng network para sa mga klase ng bagay, at pinipili ang klaseng may pinakamaraming boto.

![larawan ng r-fcn](../../../../../translated_images/tl/r-fcn.13eb88158b99a3da.webp)

> Larawan mula sa [opisyal na papel](https://arxiv.org/abs/1605.06409)

### YOLO - Isang Tingin Lang

Ang YOLO ay isang real-time na algorithm na gumagamit ng iisang pasada. Ganito ang pangunahing ideya:

 * Hinahati ang larawan sa $S\beses S$ na mga rehiyon
 * Para sa bawat rehiyon, **ang CNN** ay naghuhula ng $n$ posibleng bagay, *mga coordinate ng bounding box at* mga coordinate ng bounding box at *confidence*=*na posibilidad ng* * IoU.

 ![YOLO](../../../../../translated_images/tl/yolo.a2648ec82ee8bb4e.webp)

> Larawan mula sa [opisyal na papel](https://arxiv.org/abs/1506.02640)

### Iba Pang Algorithm

* RetinaNet: [opisyal na papel](https://arxiv.org/abs/1708.02002)
   - [Pagpapatupad sa PyTorch gamit ang Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Pagpapatupad sa Keras](https://github.com/fizyr/keras-retinanet)
   - [Pagtukoy ng Bagay gamit ang RetinaNet](https://keras.io/examples/vision/retinanet/) sa Keras Samples
* SSD (Single Shot Detector): [opisyal na papel](https://arxiv.org/abs/1512.02325)

### Mga Makabagong Detector

Mabilis ang pag-unlad sa larangan ng pagtukoy ng bagay, at pundasyon ng mga ginagamit ngayon ang mga arkitekturang nabanggit sa itaas:

* Patuloy na umunlad ang pamilya ng **YOLO** nang higit pa sa orihinal na bersiyon (gaya ng YOLOv2, v3, ... at ng pinananatili [Ultralytics YOLO](https://docs.ultralytics.com/) na mga modelo). Sikat ang mga modelong ito para sa mga real-time na application at madaling gamitin sa iilang linya lamang ng Python.
* **Gumagamit ang** ([papel ng DETR](https://arxiv.org/abs/2005.12872)) ng transformer upang direktang mahulaan ang nakapirming laki ng *set* ng mga kahon, kaya hindi nito kailangan ang NMS o mga panukalang rehiyong dinisenyo nang mano-mano. Makukuha ang mga pretrained na modelo ng DETR sa library na [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Handa nang gamitin sa [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)ang mga pretrained na Faster R-CNN, RetinaNet, SSD at iba pang detector na sinanay sa COCO. Sa aktuwal na paggamit, madalas kang magsimula sa gayong modelo at mag-fine-tune nito gamit ang sarili mong data.

## ✍️ Mga Pagsasanay: Pagtukoy ng Bagay

Ipagpatuloy ang iyong pag-aaral sa mga sumusunod na notebook:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - ang payak na pamamaraang gumagamit ng mga tile at isang simpleng modelo ng regresyon ng bounding box sa Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - ipatupad mula sa simula ang IoU, non-maximum suppression at Average Precision, at magpatakbo ng pretrained na detector ng bagay mula sa `torchvision` sa isang tunay na larawan.

## Konklusyon

Sa araling ito, mabilis mong nasuri ang iba't ibang paraan ng pagsasagawa ng pagtukoy ng bagay!

## 🚀 Hamon

Basahin ang mga artikulo at notebook na ito tungkol sa YOLO at subukan ang mga ito mismo

* [Magandang post sa blog](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) na naglalarawan sa YOLO
 * [Opisyal na site](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Pagpapatupad sa Keras](https://github.com/experiencor/keras-yolo2), [notebook na sunod-sunod ang mga hakbang](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Pagpapatupad sa Keras](https://github.com/experiencor/keras-yolo2), [notebook na sunod-sunod ang mga hakbang](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Pagbabalik-aral at Sariling Pag-aaral

* [Pagtukoy ng Bagay](https://tjmachinelearning.com/lectures/1718/obj/) ni Nikhil Sardana
* [Mahusay na paghahambing ng mga algorithm sa pagtukoy ng bagay](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Pagsusuri sa mga Algorithm ng Deep Learning para sa Pagtukoy ng Bagay](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Sunod-sunod na Panimula sa mga Pangunahing Algorithm ng Pagtukoy ng Bagay](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Pagpapatupad ng Faster R-CNN sa Python para sa Pagtukoy ng Bagay](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Takdang-Aralin: Pagtukoy ng Bagay](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->