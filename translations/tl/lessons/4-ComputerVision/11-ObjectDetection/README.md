# Pagtukoy ng mga Bagay

Ang mga modelo ng pag-uuri ng larawan na natalakay natin sa ngayon ay tumatanggap ng larawan at nagbibigay ng kategoryang resulta, gaya ng klase na 'numero' sa isang problema sa MNIST. Gayunpaman, sa maraming pagkakataon, hindi lang natin gustong malaman na may mga bagay sa isang larawan—gusto rin nating matukoy ang eksaktong lokasyon ng mga ito. Ito mismo ang layunin ng **pagtukoy ng mga bagay**.

## [Pagsusulit bago ang leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Pagtukoy ng mga Bagay](../../../../../translated_images/tl/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Larawan mula sa [website ng YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Isang Payak na Paraan sa Pagtukoy ng mga Bagay

Ipagpalagay na gusto nating makakita ng pusa sa isang larawan. Isang napakapayak na paraan ng pagtukoy ng mga bagay ang sumusunod:

1. Hatiin ang larawan sa ilang tile
2. Isagawa ang pag-uuri ng larawan sa bawat tile.
3. Maaaring ituring na naglalaman ng bagay na hinahanap ang mga tile na may sapat na mataas na activation.

![Payak na Pagtukoy ng mga Bagay](../../../../../translated_images/tl/naive-detection.e7f1ba220ccd08c6.webp)

> *Larawan mula sa [Exercise Notebook](ObjectDetection.ipynb)*

Gayunpaman, malayo sa pagiging mainam ang paraang ito, dahil napakadi-tumpak lamang nitong natutukoy ang bounding box ng bagay. Para matukoy ang lokasyon nang mas eksakto, kailangan nating gumamit ng isang uri ng **regression** upang mahulaan ang mga coordinate ng mga bounding box—at para rito, kailangan natin ng mga partikular na dataset.

## Regression para sa Pagtukoy ng mga Bagay

[Ang post sa blog na ito](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) ay nagbibigay ng mahusay at madaling maunawaang panimula sa pagtukoy ng mga hugis.

## Mga Dataset para sa Pagtukoy ng mga Bagay

Maaaring makita mo ang mga sumusunod na dataset para sa gawaing ito:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 klase
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 klase, mga bounding box at segmentation mask

![COCO](../../../../../translated_images/tl/coco-examples.71bc60380fa6cceb.webp)

## Mga Sukatan sa Pagtukoy ng mga Bagay

### Intersection over Union

Madaling sukatin kung gaano kahusay gumagana ang algorithm sa pag-uuri ng larawan. Sa pagtukoy naman ng mga bagay, kailangan nating sukatin kapwa ang kawastuhan ng klase at ang katumpakan ng natukoy na lokasyon ng bounding box. Para sa huli, ginagamit natin ang tinatawag na **Intersection over Union** (IoU), na sumusukat kung gaano kalaki ang pagkakasapaw ng dalawang box (o dalawang arbitraryong lugar) .

![IoU](../../../../../translated_images/tl/iou_equation.9a4751d40fff4e11.webp)

> *Larawan 2 mula sa [napakahusay na post sa blog na ito tungkol sa IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Simple ang ideya—hinahati natin ang lawak ng pinagkakasalubungan ng dalawang hugis sa lawak ng pinag-isang bahagi ng mga ito. Kung magkapareho ang dalawang lugar, magiging 1 ang IoU; kung wala naman silang anumang pinagkakasalubungan, magiging 0 ito. Kung hindi, magbabago ito mula 0 hanggang 1. Karaniwan, mga bounding box lamang na lampas sa isang partikular na halaga ang IoU ang isinasaalang-alang natin.

### Average Precision

Ipagpalagay na gusto nating sukatin kung gaano kahusay nakikilala ang isang partikular na klase ng mga bagay $C$ . Para sukatin ito, ginagamit natin ang mga sukatan ng **Average Precision** , na kinakalkula gaya ng sumusunod:

1. Isaalang-alang ang kurbang Precision-Recall, na nagpapakita ng katumpakan depende sa halaga ng threshold ng pagtukoy (mula 0 hanggang 1).
2. Depende sa threshold, mas marami o mas kaunting bagay ang matutukoy sa larawan, at magkakaiba rin ang mga halaga ng precision at recall.
3. Ganito ang magiging hitsura ng kurba:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Larawan mula sa [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Ang average na Precision para sa isang partikular na klase $C$ ay ang lawak sa ilalim ng kurbang ito. Mas eksakto, karaniwang hinahati sa 10 bahagi ang axis ng Recall, at kinukuha ang average ng Precision sa lahat ng puntong iyon:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP at IoU

Isasaalang-alang lamang natin ang mga detection na lampas sa isang partikular na halaga ang IoU. Halimbawa, sa dataset ng PASCAL VOC, karaniwang ipinapalagay na $\mbox{IoU Threshold} = 0.5$ , samantalang sa COCO, sinusukat ang AP sa iba't ibang halaga ng $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Larawan mula sa [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Mean Average Precision - mAP

Ang pangunahing sukatan para sa Pagtukoy ng mga Bagay ay tinatawag na **Mean Average Precision**, o **mAP**. Ito ang average ng halaga ng Average Precision sa lahat ng klase ng bagay, at kung minsan ay kinukuha rin ang average sa iba-ibang $\mbox{IoU Threshold}$. Mas detalyadong inilalarawan ang proseso ng pagkalkula ng **mAP** sa post sa blog na ito
[sa post sa blog na ito](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), at gayundin [dito, na may mga halimbawa ng code](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Non-Maximum Suppression

Karaniwang hinuhulaan ng mga detector ang ilang magkakapatong na box para sa iisang bagay. Para isa na lang ang matira para sa bawat bagay, nagtatapos ang halos lahat ng detector sa **Non-Maximum Suppression** (NMS):

1. Ayusin ang mga box ayon sa confidence score at panatilihin ang may pinakamataas na score.
2. Alisin ang lahat ng natitirang box na may IoU na lampas sa isang threshold kung ihahambing sa pinanatiling box (halimbawa, 0.5) —malamang na inilalarawan ng mga ito ang iisang bagay.
3. Ulitin ang proseso para sa mga natitirang box.

May hiwalay na **score threshold** na nag-aalis sa mga box na mababa ang confidence. Magkasamang kinokontrol ng dalawang parameter na ito ang balanse sa pagitan ng mga bagay na hindi natukoy at mga maling alerto. Maaari mong ikaw mismo ang magpatupad ng IoU, NMS at AP sa [PyTorch notebook](ObjectDetectionPyTorch.ipynb).

## Iba't Ibang Paraan ng Pagtukoy ng mga Bagay

May dalawang malawak na kategorya ng mga algorithm sa pagtukoy ng mga bagay:

* **Region Proposal Networks** (R-CNN, Fast R-CNN, Faster R-CNN). Ang pangunahing ideya ay bumuo ng **Mga Rehiyon ng Interes** (ROI) at patakbuhin ang CNN sa mga ito upang hanapin ang pinakamataas na activation. Medyo kahawig ito ng payak na paraan, maliban sa mas matalinong pagbuo ng mga ROI. Isa sa mga pangunahing kahinaan ng mga paraang ito ay mabagal ang mga ito, dahil kailangan nating patakbuhin nang maraming ulit ang CNN classifier sa larawan.
* **Isahang pasada** (YOLO, SSD, RetinaNet) na mga pamamaraan. Sa mga arkitekturang ito, idinisenyo natin ang network upang mahulaan ang mga klase at ROI sa iisang pasada.

### R-CNN: Region-Based CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) ay gumagamit ng [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) upang bumuo ng herarkikal na estruktura ng mga rehiyon ng ROI, na pagkatapos ay ipinapasok sa mga CNN feature extractor at SVM classifier upang matukoy ang klase ng bagay, at sa linear regression upang matukoy ang mga coordinate ng *bounding box* . [Opisyal na Papel](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/tl/rcnn1.cae407020dfb1d1f.webp)

> *Larawan mula kina van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/tl/rcnn2.2d9530bb83516484.webp)

> *Mga larawan mula sa [blog na ito](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Kahawig ng R-CNN ang paraang ito, ngunit itinatakda ang mga rehiyon pagkatapos mailapat ang mga convolution layer.

![FRCNN](../../../../../translated_images/tl/f-rcnn.3cda6d9bb4188875.webp)

> Larawan mula sa [opisyal na papel](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Ang pangunahing ideya ng paraang ito ay gumamit ng neural network upang mahulaan ang mga ROI—ang tinatawag na *Region Proposal Network*. [Papel](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/tl/faster-rcnn.8d46c099b87ef30a.webp)

> Larawan mula sa [opisyal na papel](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Region-Based Fully Convolutional Network

Mas mabilis pa ang algorithm na ito kaysa sa Faster R-CNN. Ganito ang pangunahing ideya:

1. Kumukuha tayo ng mga feature gamit ang ResNet-101
1. Pinoproseso ang mga feature gamit ang **Position-Sensitive Score Map**. Hinahati ang bawat bagay mula sa $C$ klase sa $k\beses na k$ rehiyon, at sinasanay natin ang modelo upang mahulaan ang mga bahagi ng mga bagay.
1. Para sa bawat bahagi mula sa $k\beses na k$ rehiyon, bumoboto ang lahat ng network para sa mga klase ng bagay, at pinipili ang klase ng bagay na may pinakamaraming boto.

![larawan ng r-fcn](../../../../../translated_images/tl/r-fcn.13eb88158b99a3da.webp)

> Larawan mula sa [opisyal na papel](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

Ang YOLO ay isang real-time na algorithm na gumagamit ng iisang pasada. Ganito ang pangunahing ideya:

 * Hinahati ang larawan sa $S\beses na S$ rehiyon
 * Para sa bawat rehiyon, **CNN** ay naghuhula ng $n$ posibleng bagay, *mga coordinate ng* bounding box at *posibilidad ng*=*confidence* * IoU.

 ![YOLO](../../../../../translated_images/tl/yolo.a2648ec82ee8bb4e.webp)

> Larawan mula sa [opisyal na papel](https://arxiv.org/abs/1506.02640)

### Iba Pang Algorithm

* RetinaNet: [opisyal na papel](https://arxiv.org/abs/1708.02002)
   - [Implementasyon sa PyTorch sa Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementasyon sa Keras](https://github.com/fizyr/keras-retinanet) (makasaysayan, hindi na na-update mula Marso 2023)
   - [Pagtukoy ng mga Bagay gamit ang RetinaNet](https://keras.io/examples/vision/retinanet/) sa Keras Samples
* SSD (Single Shot Detector): [opisyal na papel](https://arxiv.org/abs/1512.02325)

### Mga Makabagong Detector

Mabilis ang pag-unlad sa larangan ng pagtukoy ng mga bagay, at nagsisilbing pundasyon ang mga arkitekturang nasa itaas para sa mga ginagamit ngayon:

* Patuloy na umuunlad ang **YOLO** family at higit na lumawak mula sa orihinal na bersyon (YOLOv2, v3, ... at ang patuloy na pinananatiling [Ultralytics YOLO](https://docs.ultralytics.com/) mga modelo). Sikat ang mga modelong ito para sa mga real-time na aplikasyon, at madali itong gamitin gamit lamang ang ilang linya ng Python.
* **DETR** ([papel](https://arxiv.org/abs/2005.12872)) ay gumagamit ng transformer upang direktang mahulaan ang nakapirming laki ng *set* ng mga box, kaya hindi nito kailangan ang NMS o mga panukalang rehiyon na dinisenyo nang mano-mano. Makukuha agad ang mga pretrained na modelo ng DETR sa [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) library.
* Agad ding magagamit sa [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)ang mga pretrained na Faster R-CNN, RetinaNet, SSD at iba pang detector na sinanay gamit ang COCO. Sa aktuwal na paggamit, madalas kang magsimula sa ganitong modelo at mag-fine-tune nito gamit ang sarili mong data.

## ✍️ Mga Ehersisyo: Pagtukoy ng mga Bagay

Ipagpatuloy ang pag-aaral gamit ang mga sumusunod na notebook:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - ang payak na paraang nakabatay sa mga tile at isang simpleng modelo ng regression ng bounding box sa Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - ipatupad mula sa simula ang IoU, non-maximum suppression at Average Precision, at magpatakbo ng pretrained na object detector `torchvision` sa isang totoong larawan.

## Konklusyon

Sa araling ito, mabilis mong nasuri ang iba't ibang paraan ng pagtukoy ng mga bagay!

## 🚀 Hamon

Basahin ang mga artikulo at notebook na ito tungkol sa YOLO. Makasaysayan ang mga ito: tumatalakay ang mga ito sa orihinal na YOLO at YOLOv2 at gumagamit ng code mula sa panahon ng Keras 2 at TensorFlow 1 na hindi na na-update mula 2023. Kaya basahin ang mga ito upang maunawaan ang mga ideya sa halip na patakbuhin ang mga ito. Para subukan mismo ang isang detector, gamitin ang mga pretrained na modelo ng torchvision sa [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) o ang patuloy na pinananatiling [Ultralytics YOLO](https://docs.ultralytics.com/models/) mga modelo.

* [Magandang post sa blog](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) na naglalarawan sa YOLO (2018)
 * [Opisyal na site](https://pjreddie.com/darknet/yolo/)
 * Yolo: [implementasyon sa Keras](https://github.com/experiencor/keras-yolo2) (makasaysayan, huling na-update noong Marso 2023), [sunod-sunod na notebook](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [implementasyon sa Keras](https://github.com/experiencor/keras-yolo2) (makasaysayan), [sunod-sunod na notebook](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Pagsusulit pagkatapos ng leksiyon](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Pagbabalik-aral at Sariling Pag-aaral

* [Pagtukoy ng mga Bagay](https://tjmachinelearning.com/lectures/1718/obj/) ni Nikhil Sardana
* [Mahusay na paghahambing ng mga algorithm sa pagtukoy ng mga bagay](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Pagsusuri sa mga Algorithm ng Deep Learning para sa Pagtukoy ng mga Bagay](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Isang Sunod-sunod na Panimula sa mga Pangunahing Algorithm sa Pagtukoy ng mga Bagay](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Pagpapatupad ng Faster R-CNN sa Python para sa Pagtukoy ng mga Bagay](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Takdang-Aralin: Pagtukoy ng mga Bagay](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->