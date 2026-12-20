# Utambuzi wa Vitu

Miundo ya uainishaji wa picha ambayo tumejadili kufikia sasa ilichukua picha na kutoa matokeo ya kategoria, kama vile darasa la 'namba' katika tatizo la MNIST. Hata hivyo, mara nyingi hatutaki kujua tu kwamba picha inaonyesha vitu — tunataka kuweza kubainisha mahali vilipo kwa usahihi. Hili ndilo hasa lengo la **utambuzi wa vitu**.

## [Jaribio la kabla ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Utambuzi wa Vitu](../../../../../translated_images/sw/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Picha kutoka [tovuti ya YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Mbinu Rahisi ya Utambuzi wa Vitu

Tukidhani tunataka kupata paka kwenye picha, mbinu rahisi sana ya utambuzi wa vitu ingekuwa hivi:

1. Gawa picha katika vigae kadhaa
2. Tekeleza uainishaji wa picha kwenye kila kigae.
3. Vigae vinavyotoa mwitikio mkubwa vya kutosha vinaweza kuchukuliwa kuwa vina kitu husika.

![Utambuzi Rahisi wa Vitu](../../../../../translated_images/sw/naive-detection.e7f1ba220ccd08c6.webp)

> *Picha kutoka [Daftari la Mazoezi](ObjectDetection.ipynb)*

Hata hivyo, mbinu hii haifai kabisa, kwa sababu inairuhusu algoriti kubainisha kisanduku kinachofunga kitu kwa ukaribu mdogo tu. Ili kubainisha mahali kwa usahihi zaidi, tunahitaji kutumia aina fulani ya **urejeshaji** ili kutabiri viwianishi vya visanduku vinavyofunga vitu — na kwa hilo, tunahitaji seti maalumu za data.

## Urejeshaji kwa Utambuzi wa Vitu

[Makala hii ya blogu](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) ina utangulizi mzuri na rahisi wa utambuzi wa maumbo.

## Seti za Data za Utambuzi wa Vitu

Unaweza kukutana na seti zifuatazo za data kwa kazi hii:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - madarasa 20
* [COCO](http://cocodataset.org/#home) - Vitu vya Kawaida Katika Muktadha. Madarasa 80, visanduku vinavyofunga vitu na barakoa za ugawaji

![COCO](../../../../../translated_images/sw/coco-examples.71bc60380fa6cceb.webp)

## Vipimo vya Utambuzi wa Vitu

### Makutano Juu ya Muungano

Kwa uainishaji wa picha ni rahisi kupima utendaji wa algoriti, lakini kwa utambuzi wa vitu tunahitaji kupima usahihi wa darasa na pia usahihi wa mahali pa kisanduku kinachofunga kitu kilichokadiriwa. Kwa kipimo hiki cha pili, tunatumia kinachoitwa **Makutano Juu ya Muungano** (IoU), kinachopima jinsi visanduku viwili (au maeneo yoyote mawili) yanavyoingiliana.

![IoU](../../../../../translated_images/sw/iou_equation.9a4751d40fff4e11.webp)

> *Mchoro wa 2 kutoka [makala hii bora ya blogu kuhusu IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Wazo ni rahisi — tunagawanya eneo la makutano ya maumbo mawili kwa eneo la muungano wao. Kwa maeneo mawili yanayofanana kabisa, IoU itakuwa 1, ilhali kwa maeneo yasiyokutana kabisa itakuwa 0. Vinginevyo, thamani itakuwa kati ya 0 na 1. Kwa kawaida tunazingatia tu visanduku vinavyofunga vitu ambavyo IoU yake inazidi thamani fulani.

### Usahihi Wastani

Tuseme tunataka kupima jinsi darasa fulani la vitu $C$ linavyotambuliwa. Ili kulipima, tunatumia vipimo vya **Usahihi Wastani** vinavyokokotolewa kama ifuatavyo:

1. Chukulia kuwa mkunjo wa Usahihi dhidi ya Urejeshaji unaonyesha usahihi kulingana na thamani ya kizingiti cha utambuzi (kuanzia 0 hadi 1).
2. Kulingana na kizingiti, tutapata vitu vingi au vichache zaidi vilivyotambuliwa kwenye picha, pamoja na thamani tofauti za usahihi na urejeshaji.
3. Mkunjo utaonekana hivi:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Picha kutoka [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Usahihi Wastani wa darasa fulani $C$ ni eneo lililo chini ya mkunjo huu. Kwa usahihi zaidi, mhimili wa Urejeshaji kwa kawaida hugawanywa katika sehemu 10, na Usahihi hukokotolewa kwa wastani wa pointi hizo zote:

$$
AP = {1\zaidi ya 11}\jumla_{i=0}^{10}\kisanduku{Usahihi}(\kisanduku{Urejeshaji}={i\zaidi ya 10})
$$

### AP na IoU

Tutazingatia tu utambuzi ambao IoU yake inazidi thamani fulani. Kwa mfano, katika seti ya data ya PASCAL VOC kwa kawaida $\kisanduku{Kizingiti cha IoU} = 0.5$ huchukuliwa kuwa thamani iliyowekwa, ilhali katika COCO AP hupimwa kwa thamani tofauti za $\kisanduku{Kizingiti cha IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Picha kutoka [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Usahihi Wastani wa Wastani - mAP

Kipimo kikuu cha Utambuzi wa Vitu huitwa **Usahihi Wastani wa Wastani**, au **mAP**. Ni thamani ya Usahihi Wastani iliyokokotolewa kwa wastani katika madarasa yote ya vitu, na wakati mwingine pia kwa wastani wa $\kisanduku{Kizingiti cha IoU}$. Kwa maelezo zaidi, mchakato wa kukokotoa **mAP** umeelezwa
[katika makala hii ya blogu](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), na pia [hapa pamoja na mifano ya msimbo](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Ukandamizaji Usio wa Kiwango cha Juu

Kwa kawaida, vigunduzi hutabiri visanduku kadhaa vinavyopishana kwa kitu kilekile. Ili kubakiza kisanduku kimoja tu kwa kila kitu, karibu kila kigunduzi humalizia kwa kutumia **Ukandamizaji Usio wa Kiwango cha Juu** (NMS):

1. Panga visanduku kulingana na alama ya uhakika na ubakize kilicho bora zaidi.
2. Tupa visanduku vingine vyote vinavyopishana na kisanduku kilichobakizwa kwa IoU inayozidi kizingiti (kwa mfano, 0.5) - kuna uwezekano mkubwa vinaelezea kitu kilekile.
3. Rudia hatua hii kwa visanduku vilivyosalia.

Kizingiti tofauti cha **alama** huondoa visanduku visivyo na uhakika mkubwa. Kwa pamoja, vigezo hivi viwili hudhibiti uwiano kati ya vitu visivyogunduliwa na tahadhari za uongo. Unaweza kutekeleza IoU, NMS na AP mwenyewe katika [daftari la PyTorch](ObjectDetectionPyTorch.ipynb).

## Mbinu Tofauti za Utambuzi wa Vitu

Kuna makundi mawili mapana ya algoriti za utambuzi wa vitu:

* **Mitandao ya Mapendekezo ya Maeneo** (R-CNN, Fast R-CNN, Faster R-CNN). Wazo kuu ni kutengeneza **Maeneo Yanayovutia** (ROI) kisha kutekeleza CNN juu yake, na kutafuta mwitikio wa juu zaidi. Hii inafanana kidogo na mbinu rahisi, isipokuwa kwamba ROI hutengenezwa kwa njia bora zaidi. Mojawapo ya kasoro kuu za mbinu hizi ni kasi yake ndogo, kwa sababu tunahitaji kupitisha picha kwenye kiainishaji cha CNN mara nyingi.
* **Ya Pasi Moja** (YOLO, SSD, RetinaNet) mbinu. Katika usanifu huu, tunabuni mtandao ili utabiri madarasa na ROI kwa pasi moja.

### R-CNN: CNN ya Kanda

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) hutumia [Utafutaji Teule](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) kutengeneza muundo wa ngazi za maeneo ya ROI, ambayo baadaye hupitishwa kwenye vitoa vipengele vya CNN na viainishaji vya SVM ili kubainisha darasa la kitu, na urejeshaji wa mstari ili kubainisha viwianishi vya *kisanduku kinachofunga kitu* . [Makala Rasmi](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/sw/rcnn1.cae407020dfb1d1f.webp)

> *Picha kutoka van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/sw/rcnn2.2d9530bb83516484.webp)

> *Picha kutoka [blogu hii](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Mbinu hii inafanana na R-CNN, lakini maeneo hufafanuliwa baada ya kutumia tabaka za konvolusheni.

![FRCNN](../../../../../translated_images/sw/f-rcnn.3cda6d9bb4188875.webp)

> Picha kutoka [Makala Rasmi](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Wazo kuu la mbinu hii ni kutumia mtandao wa neva kutabiri ROI — unaoitwa *Mtandao wa Mapendekezo ya Maeneo*. [Makala](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/sw/faster-rcnn.8d46c099b87ef30a.webp)

> Picha kutoka [makala rasmi](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Mtandao wa Kikonvolusheni Kamili wa Kanda

Algoriti hii ina kasi zaidi hata kuliko Faster R-CNN. Wazo kuu ni hili:

1. Tunatoa vipengele kwa kutumia ResNet-101
1. Vipengele huchakatwa na **Ramani ya Alama Inayozingatia Nafasi**. Kila kitu kutoka katika $C$ madarasa hugawanywa katika $k\mara k$ maeneo, na tunafundisha mtandao kutabiri sehemu za vitu.
1. Kwa kila sehemu kutoka katika $k\mara k$ maeneo, mitandao yote hupiga kura kuhusu madarasa ya vitu, na darasa la kitu lenye kura nyingi zaidi huchaguliwa.

![picha ya r-fcn](../../../../../translated_images/sw/r-fcn.13eb88158b99a3da.webp)

> Picha kutoka [makala rasmi](https://arxiv.org/abs/1605.06409)

### YOLO - Unaangalia Mara Moja Tu

YOLO ni algoriti ya pasi moja inayofanya kazi kwa wakati halisi. Wazo kuu ni hili:

 * Picha hugawanywa katika $S\mara S$ maeneo
 * Kwa kila eneo, **CNN** hutabiri $n$ vitu vinavyowezekana, *viwianishi vya kisanduku kinachofunga kitu na* uwezekano wa *uhakika*=*wa* * IoU.

 ![YOLO](../../../../../translated_images/sw/yolo.a2648ec82ee8bb4e.webp)

> Picha kutoka [makala rasmi](https://arxiv.org/abs/1506.02640)

### Algoriti Nyingine

* RetinaNet: [makala rasmi](https://arxiv.org/abs/1708.02002)
   - [Utekelezaji wa PyTorch katika Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Utekelezaji wa Keras](https://github.com/fizyr/keras-retinanet) (wa kihistoria, haujasasishwa tangu Machi 2023)
   - [Utambuzi wa Vitu kwa RetinaNet](https://keras.io/examples/vision/retinanet/) katika Mifano ya Keras
* SSD (Kigunduzi cha Picha Moja): [makala rasmi](https://arxiv.org/abs/1512.02325)

### Vigunduzi vya Kisasa

Utambuzi wa vitu ni uga unaobadilika kwa kasi, na usanifu ulio hapo juu ndio msingi wa mifumo inayotumika leo:

* Familia ya **YOLO** imeendelea kubadilika sana tangu toleo la awali (YOLOv2, v3, ... na modeli zinazodumishwa za [Ultralytics YOLO](https://docs.ultralytics.com/) mifano). Modeli hizi ni maarufu kwa matumizi ya wakati halisi na ni rahisi kutumia kwa mistari michache tu ya Python.
* **DETR** ([makala](https://arxiv.org/abs/2005.12872)) hutumia transformer kutabiri *seti* ya visanduku vya ukubwa usiobadilika moja kwa moja, kwa hiyo haihitaji NMS wala mapendekezo ya maeneo yaliyobuniwa kwa mkono. Modeli za DETR zilizofunzwa awali zinapatikana katika maktaba ya [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Vigunduzi vya Faster R-CNN, RetinaNet, SSD na vingine vilivyofunzwa awali kwa COCO vinapatikana moja kwa moja katika [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). Kwa kawaida, utaanza kutumia modeli kama hiyo na kuifundisha zaidi kwa data yako mwenyewe.

## ✍️ Mazoezi: Utambuzi wa Vitu

Endelea kujifunza katika daftari zifuatazo:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - mbinu rahisi ya kutumia vigae na modeli rahisi ya urejeshaji wa kisanduku kinachofunga kitu katika Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - tekeleza IoU, ukandamizaji usio wa kiwango cha juu na Usahihi Wastani kuanzia mwanzo, kisha endesha kigunduzi cha vitu kilichofunzwa awali `torchvision` kwenye picha halisi.

## Hitimisho

Katika somo hili ulipitia kwa haraka njia mbalimbali za kutekeleza utambuzi wa vitu!

## 🚀 Changamoto

Soma makala na daftari hizi kuhusu YOLO. Ni za kihistoria: zinahusu YOLO ya awali na YOLOv2 na zinatumia msimbo wa enzi ya Keras 2 na TensorFlow 1 ambao haujasasishwa tangu 2023. Kwa hiyo, zisome ili kuelewa mawazo badala ya kuziendesha. Ili kujaribu kigunduzi mwenyewe, tumia modeli za torchvision zilizofunzwa awali katika [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) au modeli zinazodumishwa za [Ultralytics YOLO](https://docs.ultralytics.com/models/) .

* [Makala nzuri ya blogu](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) inayoelezea YOLO (2018)
 * [Tovuti rasmi](https://pjreddie.com/darknet/yolo/)
 * Yolo: [utekelezaji wa Keras](https://github.com/experiencor/keras-yolo2) (wa kihistoria, ulisasishwa mara ya mwisho Machi 2023), [daftari la hatua kwa hatua](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [utekelezaji wa Keras](https://github.com/experiencor/keras-yolo2) (wa kihistoria), [daftari la hatua kwa hatua](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Jaribio la baada ya somo](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Mapitio na Kujisomea

* [Utambuzi wa Vitu](https://tjmachinelearning.com/lectures/1718/obj/) na Nikhil Sardana
* [Ulinganisho mzuri wa algoriti za utambuzi wa vitu](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Mapitio ya Algoriti za Kujifunza kwa Kina za Utambuzi wa Vitu](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Utangulizi wa Hatua kwa Hatua wa Algoriti za Msingi za Utambuzi wa Vitu](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Utekelezaji wa Faster R-CNN katika Python kwa ajili ya Utambuzi wa Vitu](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Kazi: Utambuzi wa Vitu](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->