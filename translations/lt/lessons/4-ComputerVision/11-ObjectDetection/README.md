# Objektų aptikimas

Iki šiol nagrinėti vaizdų klasifikavimo modeliai priimdavo vaizdą ir pateikdavo kategorinį rezultatą, pavyzdžiui, klasę „skaičius“ MNIST užduotyje. Tačiau dažnai norime ne tik sužinoti, kad vaizde pavaizduoti objektai – norime nustatyti tikslią jų vietą. Būtent tai ir yra **objektų aptikimas**.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Objektų aptikimas](../../../../../translated_images/lt/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Vaizdas iš [YOLO v2 svetainės](https://pjreddie.com/darknet/yolov2/)

## Naivus objektų aptikimo būdas

Tarkime, norime vaizde rasti katę. Labai naivus objektų aptikimo būdas būtų toks:

1. Padalyti vaizdą į kelias sritis
2. Kiekvienai sričiai pritaikyti vaizdo klasifikavimą.
3. Sritis, kuriose aktyvacija pakankamai didelė, galima laikyti turinčiomis ieškomą objektą.

![Naivus objektų aptikimas](../../../../../translated_images/lt/naive-detection.e7f1ba220ccd08c6.webp)

> *Vaizdas iš [Praktinių užduočių bloknoto](ObjectDetection.ipynb)*

Tačiau šis būdas toli gražu nėra idealus, nes pagal jį algoritmas objekto aprėpiantįjį stačiakampį gali nustatyti tik labai netiksliai. Norint nustatyti tikslesnę vietą, reikia taikyti tam tikrą **regresiją** aprėpiančiųjų stačiakampių koordinatėms numatyti – tam reikia specialių duomenų rinkinių.

## Regresija objektams aptikti

[Šiame tinklaraščio įraše](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) pateikiamas puikus, lengvai suprantamas įvadas į formų aptikimą.

## Objektų aptikimo duomenų rinkiniai

Šiai užduočiai galite susidurti su šiais duomenų rinkiniais:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 klasių
* [COCO](http://cocodataset.org/#home) – „Common Objects in Context“. 80 klasių, aprėpiantieji stačiakampiai ir segmentavimo kaukės

![COCO](../../../../../translated_images/lt/coco-examples.71bc60380fa6cceb.webp)

## Objektų aptikimo metrikos

### Sankirtos ir sąjungos santykis

Vaizdų klasifikavimo atveju nesunku išmatuoti algoritmo veikimą, o objektų aptikimo atveju reikia įvertinti ir klasės nustatymo teisingumą, ir numatytos aprėpties vietos tikslumą. Pastarajam įvertinti naudojame vadinamąjį **sankirtos ir sąjungos santykį** (IoU), kuris parodo, kiek sutampa du stačiakampiai (arba dvi bet kokios sritys) .

![IoU](../../../../../translated_images/lt/iou_equation.9a4751d40fff4e11.webp)

> *2 paveikslas iš [šio puikaus tinklaraščio įrašo apie IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Idėja paprasta – dviejų figūrų sankirtos plotą padalijame iš jų sąjungos ploto. Dviejų vienodų sričių IoU būtų 1, o visiškai nesikertančių sričių – 0. Kitais atvejais jis svyruoja nuo 0 iki 1. Paprastai atsižvelgiame tik į tuos aprėpiančiuosius stačiakampius, kurių IoU viršija tam tikrą reikšmę.

### Vidutinis tikslumas

Tarkime, norime išmatuoti, kaip gerai atpažįstama tam tikra objektų klasė $C$ . Tam naudojame **vidutinio tikslumo** metriką, kuri apskaičiuojama taip:

1. Tikslumo ir atkūrimo kreivė parodo tikslumą, priklausantį nuo aptikimo slenkstinės reikšmės (nuo 0 iki 1).
2. Priklausomai nuo slenkstinės reikšmės, vaizde aptiksime daugiau arba mažiau objektų, o tikslumo ir atkūrimo reikšmės skirsis.
3. Kreivė atrodys taip:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Vaizdas iš [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Vidutinis tam tikros klasės tikslumas $C$ yra plotas po šia kreive. Tiksliau, atkūrimo ašis paprastai padalijama į 10 dalių, o tikslumas apskaičiuojamas kaip visų tų taškų vidurkis:

$$
AP = {1\per11}\suma_{i=0}^{10}\mbox{Tikslumas}(\mbox{Atkūrimas}={i\per10})
$$

### AP ir IoU

Atsižvelgsime tik į tuos aptikimus, kurių IoU viršija tam tikrą reikšmę. Pavyzdžiui, PASCAL VOC duomenų rinkinyje paprastai $\mbox{IoU slenkstis} = 0.5$ laikomas tokiu, o COCO AP matuojamas esant skirtingoms $\mbox{IoU slenksčio}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Vaizdas iš [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Vidutinis vidutinis tikslumas – mAP

Pagrindinė objektų aptikimo metrika vadinama **vidutiniu vidutiniu tikslumu**, arba **mAP**. Tai vidutinio tikslumo reikšmė, apskaičiuota kaip visų objektų klasių, o kartais ir skirtingų $\mbox{IoU slenksčio}$vidurkis. Išsamiau, kaip apskaičiuojama **mAP** aprašyta
[šiame tinklaraščio įraše](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), taip pat [čia pateikiami kodo pavyzdžiai](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Ne maksimalaus slopinimo metodas

Detektoriai paprastai tam pačiam objektui numato kelis persidengiančius stačiakampius. Kad kiekvienam objektui liktų tik vienas stačiakampis, beveik kiekvienas detektorius užbaigia veikimą taikydamas **ne maksimalaus slopinimo metodą** (NMS):

1. Surikiuokite stačiakampius pagal patikimumo balą ir palikite geriausią.
2. Atmeskite visus likusius stačiakampius, kurių IoU su paliktuoju viršija slenkstinę reikšmę (pavyzdžiui, 0,5) – greičiausiai jie aprašo tą patį objektą.
3. Kartokite su likusiais stačiakampiais.

Atskira **balų slenkstinė reikšmė** pašalina mažo patikimumo stačiakampius. Kartu šie du parametrai valdo kompromisą tarp nepastebėtų objektų ir klaidingų aptikimų. IoU, NMS ir AP galite įgyvendinti patys šiame [PyTorch bloknote](ObjectDetectionPyTorch.ipynb).

## Skirtingi objektų aptikimo būdai

Objektų aptikimo algoritmus galima suskirstyti į dvi plačias grupes:

* **Regionų pasiūlymo tinklai** (R-CNN, Fast R-CNN, Faster R-CNN). Pagrindinė idėja – generuoti **dominamas sritis** (ROI) ir apdoroti jas CNN, ieškant didžiausios aktyvacijos. Tai šiek tiek primena naivųjį būdą, tik ROI generuojamos išmaniau. Vienas pagrindinių šių metodų trūkumų – lėtumas, nes CNN klasifikatorių vaizdui reikia taikyti daug kartų.
* **Vieno praėjimo** (YOLO, SSD, RetinaNet) metodai. Šiose architektūrose tinklas kuriamas taip, kad vienu praėjimu numatytų ir klases, ir ROI.

### R-CNN: regionais pagrįstas CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) naudoja [selektyviąją paiešką](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) hierarchinei ROI sričių struktūrai generuoti. Tada šios sritys perduodamos CNN požymių išskyrimo moduliams ir SVM klasifikatoriams objekto klasei nustatyti, o tiesinei regresijai – *aprėpiančiojo stačiakampio* koordinatėms nustatyti. [Oficialus straipsnis](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/lt/rcnn1.cae407020dfb1d1f.webp)

> *Vaizdas iš van de Sande ir kt., ICCV’11*

![RCNN-1](../../../../../translated_images/lt/rcnn2.2d9530bb83516484.webp)

> *Vaizdai iš [šio tinklaraščio](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Šis būdas panašus į R-CNN, tačiau sritys apibrėžiamos pritaikius konvoliucinius sluoksnius.

![FRCNN](../../../../../translated_images/lt/f-rcnn.3cda6d9bb4188875.webp)

> Vaizdas iš [oficialaus straipsnio](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Pagrindinė šio būdo idėja – naudoti neuroninį tinklą ROI numatyti, t. y. vadinamąjį *regionų pasiūlymo tinklą*. [Straipsnis](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/lt/faster-rcnn.8d46c099b87ef30a.webp)

> Vaizdas iš [oficialaus straipsnio](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: regionais pagrįstas visiškai konvoliucinis tinklas

Šis algoritmas dar greitesnis už Faster R-CNN. Pagrindinė idėja tokia:

1. Požymius išskiriame naudodami ResNet-101
1. Požymiai apdorojami naudojant **padėties atžvilgiu jautrų balų žemėlapį**. Kiekvienas objektas iš $C$ klasių padalijamas į $k\kart k$ sritis, o modelis mokomas numatyti objektų dalis.
1. Kiekvienai daliai iš $k\kart k$ sričių visi tinklai balsuoja už objektų klases, o pasirenkama daugiausia balsų surinkusi objekto klasė.

![r-fcn vaizdas](../../../../../translated_images/lt/r-fcn.13eb88158b99a3da.webp)

> Vaizdas iš [oficialaus straipsnio](https://arxiv.org/abs/1605.06409)

### YOLO – pamatai tik kartą

YOLO yra realiojo laiko vieno praėjimo algoritmas. Pagrindinė idėja tokia:

 * Vaizdas padalijamas į $S\kart S$ sritis
 * Kiekvienai sričiai **CNN** numato $n$ galimų objektų, *aprėpiančiojo stačiakampio* koordinates ir *patikimumo*=*tikimybę* * IoU.

 ![YOLO](../../../../../translated_images/lt/yolo.a2648ec82ee8bb4e.webp)

> Vaizdas iš [oficialaus straipsnio](https://arxiv.org/abs/1506.02640)

### Kiti algoritmai

* RetinaNet: [oficialus straipsnis](https://arxiv.org/abs/1708.02002)
   - [PyTorch įgyvendinimas Torchvision bibliotekoje](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras įgyvendinimas](https://github.com/fizyr/keras-retinanet) (istorinis, neatnaujintas nuo 2023 m. kovo)
   - [Objektų aptikimas naudojant RetinaNet](https://keras.io/examples/vision/retinanet/) Keras pavyzdžiuose
* SSD (vieno kadro detektorius): [oficialus straipsnis](https://arxiv.org/abs/1512.02325)

### Šiuolaikiniai detektoriai

Objektų aptikimo sritis sparčiai keičiasi, o pirmiau aptartos architektūros yra dabartinių metodų pagrindas:

* Šeima **YOLO** nuo pradinės versijos gerokai išsivystė (YOLOv2, v3, ... ir palaikomi [Ultralytics YOLO](https://docs.ultralytics.com/) modeliai). Šie modeliai populiarūs realiojo laiko taikomosiose programose, be to, juos lengva naudoti parašius vos kelias Python kodo eilutes.
* **DETR** ([straipsnyje](https://arxiv.org/abs/2005.12872)) naudojamas transformeris, tiesiogiai numatantis fiksuoto dydžio *rinkinį* stačiakampių, todėl nereikia NMS ar rankiniu būdu kuriamų regionų pasiūlymų. Iš anksto apmokytus DETR modelius rasite [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) bibliotekoje.
* Iš anksto apmokyti Faster R-CNN, RetinaNet, SSD ir kiti su COCO apmokyti detektoriai iškart pasiekiami [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). Praktikoje dažnai pradedama nuo tokio modelio ir jis papildomai apmokomas naudojant savo duomenis.

## ✍️ Užduotys: objektų aptikimas

Mokykitės toliau naudodami šiuos bloknotus:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – naivusis sričių skaidymo į plyteles būdas ir paprastas aprėpiančiojo stačiakampio regresijos modelis naudojant Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – nuo pradžių įgyvendinkite IoU, ne maksimalaus slopinimo metodą ir vidutinį tikslumą, o iš anksto apmokytą objektų detektorių paleiskite `torchvision` su realiu vaizdu.

## Išvados

Šioje pamokoje apžvelgėte įvairius objektų aptikimo būdus!

## 🚀 Iššūkis

Perskaitykite šiuos straipsnius ir bloknotus apie YOLO. Jie yra istoriniai: juose aptariami originalusis YOLO ir YOLOv2, naudojamas Keras 2 ir TensorFlow 1 laikotarpio kodas, neatnaujintas nuo 2023 m. Tad skaitykite juos norėdami suprasti idėjas, o ne vykdyti kodą. Jei norite patys išbandyti detektorių, naudokite iš anksto apmokytus torchvision modelius, pateiktus [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) arba palaikomus [Ultralytics YOLO](https://docs.ultralytics.com/models/) modelius.

* [Geras tinklaraščio įrašas](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) apie YOLO (2018)
 * [Oficiali svetainė](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras įgyvendinimas](https://github.com/experiencor/keras-yolo2) (istorinis, paskutinį kartą atnaujintas 2023 m. kovą), [nuoseklus bloknotas](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras įgyvendinimas](https://github.com/experiencor/keras-yolo2) (istorinis), [nuoseklus bloknotas](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Apžvalga ir savarankiškas mokymasis

* [Objektų aptikimas](https://tjmachinelearning.com/lectures/1718/obj/) parengė Nikhil Sardana
* [Geras objektų aptikimo algoritmų palyginimas](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Objektų aptikimo giliojo mokymosi algoritmų apžvalga](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Žingsnis po žingsnio: įvadas į pagrindinius objektų aptikimo algoritmus](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Faster R-CNN įgyvendinimas Python kalba objektų aptikimui](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Užduotis: objektų aptikimas](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->