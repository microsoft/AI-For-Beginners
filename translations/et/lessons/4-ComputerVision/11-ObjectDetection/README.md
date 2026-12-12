# Objektituvastus

Siiani käsitletud pildiklassifitseerimise mudelid võtsid sisendiks pildi ja andsid kategoorilise tulemuse, näiteks klassi „number“ MNIST-i ülesandes. Paljudel juhtudel ei taha me aga lihtsalt teada, et pildil on objektid – tahame määrata ka nende täpse asukoha. Just seda võimaldab **objektituvastus**.

## [Loengueelne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Objektituvastus](../../../../../translated_images/et/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Pilt pärineb saidilt [YOLO v2 veebisait](https://pjreddie.com/darknet/yolov2/)

## Lihtsakoeline lähenemine objektituvastusele

Oletame, et soovime pildilt kassi leida. Väga lihtsakoeline lähenemine objektituvastusele oleks järgmine:

1. Jaga pilt mitmeks paaniks
2. Klassifitseeri iga paan eraldi.
3. Paanid, mille aktiveerumisväärtus ületab piisavalt kõrge läve, võib lugeda vastavat objekti sisaldavateks.

![Lihtsakoeline objektituvastus](../../../../../translated_images/et/naive-detection.e7f1ba220ccd08c6.webp)

> *Pilt pärineb märkmikust [Harjutuste märkmik](ObjectDetection.ipynb)*

See lähenemine pole aga kaugeltki ideaalne, sest algoritm suudab objekti piiritleva ristküliku asukoha määrata vaid väga ebatäpselt. Täpsema asukoha leidmiseks peame kasutama mingit **regressiooni** piiritlevate ristkülikute koordinaatide ennustamiseks – selleks vajame spetsiaalseid andmestikke.

## Regressioon objektituvastuses

[See blogipostitus](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) annab suurepärase ja lihtsa sissejuhatuse kujundite tuvastamisse.

## Objektituvastuse andmestikud

Selle ülesande puhul võite kohata järgmisi andmestikke:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 klassi
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 klassi, piiritlevad ristkülikud ja segmenteerimismaskid

![COCO](../../../../../translated_images/et/coco-examples.71bc60380fa6cceb.webp)

## Objektituvastuse mõõdikud

### Lõike ja ühendosa suhe

Pildiklassifitseerimise algoritmi toimivust on lihtne mõõta, kuid objektituvastuse puhul peame mõõtma nii klassi määramise õigsust kui ka ennustatud piiritleva ristküliku asukoha täpsust. Viimase mõõtmiseks kasutame niinimetatud näitajat **lõike ja ühendosa suhe** (IoU), mis mõõdab, kui hästi kaks ristkülikut (või kaks suvalist piirkonda) kattuvad.

![IoU](../../../../../translated_images/et/iou_equation.9a4751d40fff4e11.webp)

> *Joonis 2, pärit [sellest suurepärasest IoU-d käsitlevast blogipostitusest](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Mõte on lihtne: jagame kahe kujundi lõikepindala nende ühendpindalaga. Kahe identse piirkonna IoU on 1, täielikult lahus olevate piirkondade puhul aga 0. Muudel juhtudel jääb see vahemikku 0–1. Tavaliselt võtame arvesse vaid neid piiritlevaid ristkülikuid, mille IoU ületab teatud väärtuse.

### Keskmine täpsus

Oletame, et soovime mõõta, kui hästi tuvastatakse kindla klassi objekte $C$ . Selle mõõtmiseks kasutame mõõdikut **keskmine täpsus** , mis arvutatakse järgmiselt:

1. Vaatleme täpsuse ja saagise kõverat, mis näitab tuvastamise täpsust olenevalt läviväärtusest (vahemikus 0 kuni 1).
2. Olenevalt läviväärtusest tuvastatakse pildil rohkem või vähem objekte ning täpsuse ja saagise väärtused on erinevad.
3. Kõver näeb välja selline:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Pilt pärineb saidilt [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Antud klassi keskmine täpsus $C$ on selle kõvera alune pindala. Täpsemalt jagatakse saagise telg tavaliselt kümneks osaks ja täpsus arvutatakse nende punktide põhjal:

$$
AP = {1\üle11}\summa_{i=0}^{10}\mbox{Täpsus}(\mbox{Saagis}={i\üle10})
$$

### AP ja IoU

Arvestame ainult selliseid tuvastusi, mille IoU ületab kindlat väärtust. Näiteks PASCAL VOC-i andmestikus kasutatakse tavaliselt väärtust $\mbox{IoU lävi} = 0.5$ , COCO puhul aga mõõdetakse AP-d erinevate väärtuste korral $\mbox{IoU lävi}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Pilt pärineb saidilt [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Keskmiste täpsuste keskmine – mAP

Objektituvastuse põhimõõdikut nimetatakse **keskmiste täpsuste keskmiseks**, ehk **mAP**. See on keskmine täpsus, mis arvutatakse kõigi objektiklasside lõikes ja mõnikord ka erinevate väärtuste korral $\mbox{IoU lävi}$. Täpsemalt on **mAP** arvutamise protsessi kirjeldatud
[selles blogipostituses](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), samuti [siin koos koodinäidetega](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Mitte-maksimaalse mahasurumine

Tuvastajad ennustavad tavaliselt sama objekti kohta mitu kattuvat ristkülikut. Et jätta iga objekti kohta alles vaid üks ristkülik, kasutavad peaaegu kõik tuvastajad viimase sammuna **mitte-maksimaalse mahasurumist** (NMS):

1. Järjesta ristkülikud kindlusskoori järgi ja jäta alles parim.
2. Kõrvalda ülejäänud ristkülikud, mis kattuvad alles jäetud ristkülikuga rohkem kui läviväärtuse võrra (näiteks 0,5) – tõenäoliselt kirjeldavad need sama objekti.
3. Korda sama allesjäänud ristkülikutega.

Eraldi **skoori läviväärtus** kõrvaldab väikese kindlusega ristkülikud. Need kaks parameetrit määravad koos kompromissi märkamata jäänud objektide ja valepositiivsete tuvastuste vahel. IoU, NMS-i ja AP saate ise valmis teha [PyTorchi märkmikus](ObjectDetectionPyTorch.ipynb).

## Objektituvastuse erinevad lähenemised

Objektituvastuse algoritmid jagunevad laias laastus kahte rühma:

* **piirkonna ettepanekute võrgud** (R-CNN, Fast R-CNN, Faster R-CNN). Põhiidee on genereerida **huvipakkuvad piirkonnad** (ROI) ja otsida neis CNN-i abil suurimat aktiveerumisväärtust. See sarnaneb veidi lihtsakoelise lähenemisega, kuid ROI-d genereeritakse nutikamalt. Selliste meetodite üks peamisi puudusi on aeglus, sest peame pilti CNN-klassifikaatoriga mitu korda töötlema.
* **ühe läbimisega** (YOLO, SSD, RetinaNet) meetodite puhul kujundame võrgu nii, et see ennustab nii klasse kui ka ROI-sid ühe läbimisega.

### R-CNN: piirkonnapõhine CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) kasutab [selektiivset otsingut](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) ROI-piirkondade hierarhilise struktuuri loomiseks. Seejärel töödeldakse piirkondi CNN-i tunnuse eraldajate ja SVM-klassifikaatoritega, et määrata objekti klass, ning lineaarse regressiooniga, et määrata *piiritleva ristküliku* koordinaadid. [Ametlik artikkel](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/et/rcnn1.cae407020dfb1d1f.webp)

> *Pilt pärineb van de Sande jt artiklist, ICCV’11*

![RCNN-1](../../../../../translated_images/et/rcnn2.2d9530bb83516484.webp)

> *Pildid pärinevad [sellest blogist](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

See lähenemine sarnaneb R-CNN-iga, kuid piirkonnad määratakse pärast konvolutsioonikihtide rakendamist.

![FRCNN](../../../../../translated_images/et/f-rcnn.3cda6d9bb4188875.webp)

> Pilt pärineb [ametlikust artiklist](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Selle lähenemise põhiidee on kasutada ROI-de ennustamiseks närvivõrku – niinimetatud *piirkonna ettepanekute võrku*. [Artikkel](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/et/faster-rcnn.8d46c099b87ef30a.webp)

> Pilt pärineb [ametlikust artiklist](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: piirkonnapõhine täielikult konvolutsiooniline võrk

See algoritm on isegi Faster R-CNN-ist kiirem. Põhiidee on järgmine:

1. Eraldame tunnused ResNet-101 abil
1. Tunnuseid töödeldakse **asenditundliku skoorikaardiga**. Iga objekt klassidest $C$ jagatakse $k\k korda k$ piirkonnaks ning mudelit treenitakse ennustama objektide osi.
1. Iga osa korral, mis pärineb $k\k korda k$ piirkonnast, annavad kõik võrgud hääle objektiklasside poolt ning valitakse kõige rohkem hääli saanud klass.

![R-FCN-i pilt](../../../../../translated_images/et/r-fcn.13eb88158b99a3da.webp)

> Pilt pärineb [ametlikust artiklist](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO on reaalajas töötav ühe läbimisega algoritm. Põhiidee on järgmine:

 * Pilt jagatakse $S\S korda S$ piirkonnaks
 * Iga piirkonna kohta **CNN** ennustab $n$ võimalikku objekti, *piiritleva ristküliku* koordinaadid ja *kindlusastme*=*tõenäosuse* * IoU.

 ![YOLO](../../../../../translated_images/et/yolo.a2648ec82ee8bb4e.webp)

> Pilt pärineb [ametlikust artiklist](https://arxiv.org/abs/1506.02640)

### Muud algoritmid

* RetinaNet: [ametlik artikkel](https://arxiv.org/abs/1708.02002)
   - [PyTorchi teostus Torchvisionis](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Kerase teostus](https://github.com/fizyr/keras-retinanet)
   - [Objektituvastus RetinaNetiga](https://keras.io/examples/vision/retinanet/) Kerase näidetes
* SSD (ühe kaadriga tuvastaja): [ametlik artikkel](https://arxiv.org/abs/1512.02325)

### Tänapäevased tuvastajad

Objektituvastus areneb kiiresti ning ülaltoodud arhitektuurid on tänapäeval kasutatavate lahenduste aluseks:

* YOLO **YOLO** perekond on algsest versioonist palju kaugemale arenenud (YOLOv2, v3 jne ning hooldatavad [Ultralytics YOLO](https://docs.ultralytics.com/) mudelid). Need mudelid on populaarsed reaalajarakendustes ning neid on lihtne kasutada vaid mõne Pythoni koodireaga.
* **DETR** ([artikkel](https://arxiv.org/abs/2005.12872)) kasutab transformerit, et ennustada fikseeritud suurusega *hulga* ristkülikuid otse, mistõttu pole vaja NMS-i ega käsitsi kujundatud piirkonnaettepanekuid. Eeltreenitud DETR-mudelid on saadaval teegis [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* COCO-l treenitud eeltreenitud Faster R-CNN-i, RetinaNeti, SSD ja muude tuvastajate mudelid on kohe kasutusvalmis paketis [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). Praktikas alustatakse sageli sellise mudeliga ja kohandatakse seda oma andmetel täiendtreeningu abil.

## ✍️ Harjutused: objektituvastus

Jätka õppimist järgmistes märkmikes:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – lihtsakoeline paanidel põhinev lähenemine ja lihtne piiritlevate ristkülikute regressioonimudel Keras-es.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – IoU, mitte-maksimaalse mahasurumise ja keskmise täpsuse nullist rakendamine ning eeltreenitud objektituvastaja käivitamine `torchvision` päris pildil.

## Kokkuvõte

Selles õppetunnis tutvusid põgusalt objektituvastuse eri meetoditega!

## 🚀 Väljakutse

Loe läbi need YOLO-t käsitlevad artiklid ja märkmikud ning proovi neid ise

* [Hea blogipostitus](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) YOLO kirjeldus
 * [Ametlik veebisait](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Kerase teostus](https://github.com/experiencor/keras-yolo2), [samm-sammuline märkmik](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Kerase teostus](https://github.com/experiencor/keras-yolo2), [samm-sammuline märkmik](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Loengujärgne viktoriin](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Kordamine ja iseseisev õppimine

* [Objektituvastus](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardana koostatud
* [Hea objektituvastuse algoritmide võrdlus](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Objektituvastuse süvaõppe algoritmide ülevaade](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Objektituvastuse põhiliste algoritmide samm-sammuline sissejuhatus](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Faster R-CNN-i teostamine Pythonis objektituvastuseks](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Ülesanne: objektituvastus](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->