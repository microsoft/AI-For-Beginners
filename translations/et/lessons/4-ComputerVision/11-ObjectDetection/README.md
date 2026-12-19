# Objektituvastus

Seni käsitletud pildiklassifitseerimise mudelid võtsid sisendiks pildi ja andsid kategoorilise tulemuse, näiteks klassi „number” MNIST-i ülesandes. Paljudel juhtudel ei piisa aga teadmisest, et pildil on objektid – soovime määrata ka nende täpse asukoha. Just seda võimaldab **objektituvastus**.

## [Loengueelne test](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Objektituvastus](../../../../../translated_images/et/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Pilt pärineb allikast [YOLO v2 veebisaidilt](https://pjreddie.com/darknet/yolov2/)

## Lihtsakoeline lähenemine objektituvastusele

Oletame, et soovime pildilt kassi leida. Väga lihtsakoeline lähenemine objektituvastusele oleks järgmine:

1. Jaga pilt mitmeks ruuduks
2. Rakenda igale ruudule pildiklassifitseerimist.
3. Ruudud, mille aktivatsioon on piisavalt suur, võib lugeda vaadeldavat objekti sisaldavaks.

![Lihtsakoeline objektituvastus](../../../../../translated_images/et/naive-detection.e7f1ba220ccd08c6.webp)

> *Pilt pärineb allikast [ülesannete märkmik](ObjectDetection.ipynb)*

See lähenemine pole aga kaugeltki ideaalne, sest algoritm suudab objekti piirdekasti asukoha määrata vaid väga ebatäpselt. Asukoha täpsemaks määramiseks peame kasutama mingit tüüpi **regressiooni** piirdekastide koordinaatide ennustamiseks – selleks vajame spetsiaalseid andmestikke.

## Regressioon objektituvastuses

[See blogipostitus](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) annab suurepärase ja lihtsa sissejuhatuse kujundite tuvastamisse.

## Objektituvastuse andmestikud

Selle ülesande jaoks võite kohata järgmisi andmestikke:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 klassi
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 klassi, piirdekastid ja segmenteerimismaskid

![COCO](../../../../../translated_images/et/coco-examples.71bc60380fa6cceb.webp)

## Objektituvastuse mõõdikud

### Lõike ja ühendi suhe

Pildiklassifitseerimises on algoritmi töö tulemuslikkust lihtne mõõta, kuid objektituvastuses peame hindama nii klassi õigsust kui ka ennustatud piirdekasti asukoha täpsust. Viimase mõõtmiseks kasutame niinimetatud **lõike ja ühendi suhet** (IoU), mis mõõdab, kui hästi kaks kasti (või kaks suvalist ala) kattuvad.

![IoU](../../../../../translated_images/et/iou_equation.9a4751d40fff4e11.webp)

> *Joonis 2 pärineb allikast [see suurepärane IoU-d käsitlev blogipostitus](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Mõte on lihtne – jagame kahe kujundi lõike pindala nende ühendpindalaga. Kahe identse ala korral oleks IoU 1, täielikult eraldatud alade korral aga 0. Muudel juhtudel jääb väärtus vahemikku 0 kuni 1. Tavaliselt arvestame ainult neid piirdekaste, mille IoU ületab teatud väärtuse.

### Keskmine täpsus

Oletame, et soovime mõõta, kui hästi tuvastatakse teatud objektiklassi $C$ . Selle mõõtmiseks kasutame **keskmise täpsuse** mõõdikuid, mille arvutamine käib järgmiselt:

1. Vaatleme täpsuse ja saagise kõverat, mis näitab täpsust sõltuvalt tuvastusläve väärtusest (vahemikus 0 kuni 1).
2. Olenevalt lävest tuvastatakse pildil rohkem või vähem objekte ning täpsuse ja saagise väärtused erinevad.
3. Kõver näeb välja järgmine:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Pilt pärineb allikast [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Klassi $C$ keskmine täpsus on selle kõvera alune pindala. Täpsemalt jagatakse saagise telg tavaliselt kümneks osaks ning täpsus arvutatakse kõigi nende punktide põhjal:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP ja IoU

Arvestame ainult neid tuvastusi, mille IoU ületab teatud väärtuse. Näiteks kasutatakse PASCAL VOC-i andmestikus tavaliselt väärtust $\mbox{IoU lävi} = 0.5$ , COCO-s aga mõõdetakse AP-d mitme erineva väärtuse korral: $\mbox{IoU lävi}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Pilt pärineb allikast [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Keskmiste täpsuste keskmine – mAP

Objektituvastuse peamist mõõdikut nimetatakse **keskmiste täpsuste keskmiseks**, ehk **mAP-iks**. See on kõigi objektiklasside keskmine Average Precisioni väärtus, mida mõnikord keskmistatakse ka üle $\mbox{IoU läve}$. Täpsemalt kirjeldatakse **mAP-i** arvutamist
[selles blogipostituses](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)ja ka [siin koos koodinäidetega](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Mitte-maksimaalse tulemuse mahasurumine

Tuvastid ennustavad tavaliselt sama objekti kohta mitu kattuvat kasti. Et jätta iga objekti kohta alles ainult üks kast, lõpetab peaaegu iga tuvastusalgoritm töö sammuga **mitte-maksimaalse tulemuse mahasurumine** (NMS):

1. Sorteeri kastid usaldusskoori järgi ja jäta parim alles.
2. Eemalda kõik ülejäänud kastid, mis kattuvad alles jäetud kastiga nii, et IoU ületab läve (nt 0,5) – tõenäoliselt kirjeldavad need sama objekti.
3. Korda seda allesjäänud kastidega.

Eraldi **skoorilävi** eemaldab väikese usaldusskooriga kastid. Need kaks parameetrit määravad koos möödalastud objektide ja valepositiivsete tuvastuste vahelise kompromissi. IoU, NMS-i ja AP saate ise juurutada [PyTorchi märkmikus](ObjectDetectionPyTorch.ipynb).

## Objektituvastuse eri lähenemised

Objektituvastuse algoritmid jagunevad kahte laia kategooriasse:

* **Piirkonnaettepanekute võrgud** (R-CNN, Fast R-CNN, Faster R-CNN). Põhiidee on luua **huvipiirkonnad** (ROI) ning käivitada nende peal CNN, otsides maksimaalset aktivatsiooni. See sarnaneb veidi lihtsakoelise lähenemisega, kuid ROI-d luuakse nutikamalt. Selliste meetodite üks suurimaid puudusi on aeglus, sest CNN-klassifikaatorit tuleb pildi peal mitu korda rakendada.
* **Ühe läbimisega** (YOLO, SSD, RetinaNet) meetodite puhul kavandame võrgustiku nii, et see ennustab ühe läbimisega nii klassid kui ka ROI-d.

### R-CNN: piirkonnapõhine CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) kasutab [Selective Searchi](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) ROI-piirkondade hierarhilise struktuuri loomiseks. Seejärel läbivad need CNN-i tunnuse eraldajad ja SVM-klassifikaatorid, mis määravad objekti klassi, ning lineaarse regressiooni, mis määrab *piirdekasti* koordinaadid. [Ametlik artikkel](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/et/rcnn1.cae407020dfb1d1f.webp)

> *Pilt pärineb van de Sande jt artiklist, ICCV’11*

![RCNN-1](../../../../../translated_images/et/rcnn2.2d9530bb83516484.webp)

> *Pildid pärinevad allikast [see blogi](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

See lähenemine sarnaneb R-CNN-iga, kuid piirkonnad määratakse pärast konvolutsioonikihtide rakendamist.

![FRCNN](../../../../../translated_images/et/f-rcnn.3cda6d9bb4188875.webp)

> Pilt pärineb allikast [ametlik artikkel](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Selle lähenemise põhiidee on kasutada närvivõrku ROI-de ennustamiseks – seda nimetatakse *piirkonnaettepanekute võrguks*. [Artikkel](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/et/faster-rcnn.8d46c099b87ef30a.webp)

> Pilt pärineb allikast [ametlik artikkel](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: piirkonnapõhine täiskonvolutsiooniline võrk

See algoritm on veelgi kiirem kui Faster R-CNN. Põhiidee on järgmine:

1. Eraldame tunnused ResNet-101 abil
1. Tunnuseid töödeldakse **asenditundliku skoorikaardi abil**. Iga objekt $C$ klassist jaotatakse $k\korda k$ piirkonnaks ning mudel treenitakse objekte osade kaupa ennustama.
1. Iga osa kohta $k\korda k$ piirkonnas annavad kõik võrgud hääle objektiklasside poolt ning valitakse suurima häälte arvuga klass.

![r-fcn pilt](../../../../../translated_images/et/r-fcn.13eb88158b99a3da.webp)

> Pilt pärineb allikast [ametlik artikkel](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO on reaalajas töötav ühe läbimisega algoritm. Põhiidee on järgmine:

 * Pilt jaotatakse $S\korda S$ piirkonnaks
 * Iga piirkonna kohta **CNN** ennustab $n$ võimalikku objekti, *piirdekasti* koordinaadid ja *usaldus*=*tõenäosuse* * IoU.

 ![YOLO](../../../../../translated_images/et/yolo.a2648ec82ee8bb4e.webp)

> Pilt pärineb allikast [ametlik artikkel](https://arxiv.org/abs/1506.02640)

### Muud algoritmid

* RetinaNet: [ametlik artikkel](https://arxiv.org/abs/1708.02002)
   - [PyTorchi teostus Torchvisionis](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Kerase teostus](https://github.com/fizyr/keras-retinanet) (ajalooline, pole pärast 2023. aasta märtsi uuendatud)
   - [Objektituvastus RetinaNetiga](https://keras.io/examples/vision/retinanet/) Kerase näidetes
* SSD (Single Shot Detector): [ametlik artikkel](https://arxiv.org/abs/1512.02325)

### Tänapäevased tuvastid

Objektituvastus areneb kiiresti ning ülaltoodud arhitektuurid on tänapäeval kasutatavate lahenduste aluseks:

* Perekond **YOLO** on algsest versioonist palju kaugemale arenenud (YOLOv2, v3, ... ning edasiarendatud [Ultralytics YOLO](https://docs.ultralytics.com/) mudelid). Need mudelid on populaarsed reaalajarakendustes ja neid on lihtne kasutada vaid mõne Pythoni koodireaga.
* **DETR** ([artikkel](https://arxiv.org/abs/2005.12872)) kasutab trafomudelit fikseeritud suurusega *hulga* kastide otse ennustamiseks, mistõttu pole vaja NMS-i ega käsitsi kavandatud piirkonnaettepanekuid. Eeltreenitud DETR-mudelid on saadaval teegis [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* COCO-l treenitud eeltreenitud Faster R-CNN-i, RetinaNeti, SSD ja teiste tuvastite mudelid on kohe kasutamiseks saadaval paketis [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). Praktikas alustatakse sageli sellisest mudelist ning kohandatakse seda oma andmetel edasiõppe abil.

## ✍️ Harjutused: objektituvastus

Jätka õppimist järgmistes märkmikes:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – ruudustikul põhinev lihtsakoeline lähenemine ja lihtne piirdekasti regressioonimudel Keras-es.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – IoU, mitte-maksimaalse tulemuse mahasurumise ja keskmise täpsuse nullist juurutamine ning eeltreenitud objektituvasti käivitamine `torchvision` päris pildil.

## Kokkuvõte

Selles õppetunnis tegite kiire ülevaate kõigist eri viisidest, kuidas objektituvastust saab teha!

## 🚀 Väljakutse

Lugege läbi need YOLO-t käsitlevad artiklid ja märkmikud. Need on ajaloolised: neis käsitletakse algset YOLO-t ja YOLOv2-t ning kasutatakse Keras 2 ja TensorFlow 1 ajastu koodi, mida pole pärast 2023. aastat uuendatud. Lugege neid ideede mõistmiseks, mitte koodi käivitamiseks. Tuvasti proovimiseks kasutage eeltreenitud torchvisioni mudeleid märkmikus [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) või edasiarendatud [Ultralytics YOLO](https://docs.ultralytics.com/models/) mudeleid.

* [Hea blogipostitus](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) YOLO kirjeldus (2018)
 * [Ametlik veebisait](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Kerase teostus](https://github.com/experiencor/keras-yolo2) (ajalooline, viimati uuendatud 2023. aasta märtsis), [samm-sammuline märkmik](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Kerase teostus](https://github.com/experiencor/keras-yolo2) (ajalooline), [samm-sammuline märkmik](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Loengujärgne test](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Kordamine ja iseseisev õpe

* [Objektituvastus](https://tjmachinelearning.com/lectures/1718/obj/) autor Nikhil Sardana
* [Hea objektituvastuse algoritmide võrdlus](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Objektituvastuse süvaõppe algoritmide ülevaade](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Samm-sammuline sissejuhatus objektituvastuse põhilistesse algoritmidesse](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Faster R-CNN-i teostus Pythonis objektide tuvastamiseks](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Ülesanne: objektide tuvastamine](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->