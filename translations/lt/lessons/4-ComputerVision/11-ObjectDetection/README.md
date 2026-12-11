# Objektų aptikimas

Iki šiol nagrinėti vaizdų klasifikavimo modeliai priimdavo vaizdą ir pateikdavo kategorinį rezultatą, pavyzdžiui, klasę „skaičius“ MNIST uždavinyje. Tačiau daugeliu atvejų norime ne tik žinoti, kad vaizde pavaizduoti objektai – norime tiksliai nustatyti jų vietą. Būtent tai ir yra **objektų aptikimo**.

## [Testas prieš paskaitą](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Objektų aptikimas](../../../../../translated_images/lt/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Vaizdas iš [YOLO v2 svetainės](https://pjreddie.com/darknet/yolov2/)

## Paprastas objektų aptikimo būdas

Tarkime, norime vaizde rasti katę. Labai paprastas objektų aptikimo būdas būtų toks:

1. Padalyti vaizdą į kelias sritis
2. Kiekvienoje srityje atlikti vaizdo klasifikavimą.
3. Sritis, kuriose aktyvumas pakankamai didelis, galima laikyti turinčiomis ieškomą objektą.

![Paprastas objektų aptikimas](../../../../../translated_images/lt/naive-detection.e7f1ba220ccd08c6.webp)

> *Vaizdas iš [Praktinio darbo užrašinės](ObjectDetection.ipynb)*

Tačiau šis metodas toli gražu nėra idealus, nes algoritmas gali nustatyti objekto ribojantįjį langelį tik labai apytiksliai. Kad vietą nustatytume tiksliau, turime taikyti tam tikrą **regresiją** ribojančiųjų langelių koordinatėms nuspėti, o tam reikia specialių duomenų rinkinių.

## Regresija objektams aptikti

[Šiame tinklaraščio įraše](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) pateikiamas puikus ir nesudėtingas įvadas į formų aptikimą.

## Objektų aptikimo duomenų rinkiniai

Šiam uždaviniui galite pasitelkti šiuos duomenų rinkinius:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 klasių
* [COCO](http://cocodataset.org/#home) – „Common Objects in Context“ (įprasti objektai kontekste). 80 klasių, ribojantieji langeliai ir segmentavimo kaukės

![COCO](../../../../../translated_images/lt/coco-examples.71bc60380fa6cceb.webp)

## Objektų aptikimo metrikos

### Sankirtos ir sąjungos santykis

Vaizdų klasifikavimo atveju nesunku įvertinti, kaip gerai veikia algoritmas, tačiau objektų aptikimo atveju turime įvertinti ir klasės teisingumą, ir numatytos ribojančiojo langelio vietos tikslumą. Pastarajam įvertinti naudojame vadinamąjį **sankirtos ir sąjungos santykį** (IoU), kuris parodo, kiek sutampa du langeliai (arba bet kurios dvi sritys) .

![IoU](../../../../../translated_images/lt/iou_equation.9a4751d40fff4e11.webp)

> *2 pav. iš [šio puikaus tinklaraščio įrašo apie IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Idėja paprasta – dviejų figūrų sankirtos plotą padalijame iš jų sąjungos ploto. Dviejų vienodų sričių IoU būtų 1, o visiškai nesikertančių sričių – 0. Kitais atvejais jo reikšmė svyruoja nuo 0 iki 1. Paprastai atsižvelgiame tik į tuos ribojančiuosius langelius, kurių IoU viršija tam tikrą reikšmę.

### Vidutinis tikslumas

Tarkime, norime įvertinti, kaip gerai atpažįstami tam tikros klasės objektai $C$ . Tam naudojame **vidutinio tikslumo** metriką, kuri apskaičiuojama taip:

1. Apsvarstykime tikslumo ir atkūrimo kreivę, rodančią tikslumą priklausomai nuo aptikimo slenkstinės reikšmės (nuo 0 iki 1).
2. Priklausomai nuo slenkstinės reikšmės, vaizde aptiksime daugiau arba mažiau objektų, o tikslumo ir atkūrimo reikšmės skirsis.
3. Kreivė atrodys taip:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Vaizdas iš [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Klasės $C$ vidutinis tikslumas yra plotas po šia kreive. Tiksliau, atkūrimo ašis paprastai padalijama į 10 dalių, o tikslumas apskaičiuojamas kaip visų tų taškų vidurkis:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Tikslumas}(\mbox{Atkūrimas}={i\over10})
$$

### AP ir IoU

Atsižvelgsime tik į tuos aptikimus, kurių IoU viršija tam tikrą reikšmę. Pavyzdžiui, PASCAL VOC duomenų rinkinyje paprastai $\mbox{IoU slenkstinė reikšmė} = 0.5$ laikoma tokia, o COCO duomenų rinkinyje AP matuojamas esant skirtingoms $\mbox{IoU slenkstinėms reikšmėms}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Vaizdas iš [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Vidutinis vidutinis tikslumas – mAP

Pagrindinė objektų aptikimo metrika vadinama **vidutiniu vidutiniu tikslumu**, arba **mAP**. Tai vidutinis tikslumas, apskaičiuotas visoms objektų klasėms, o kartais ir pagal $\mbox{IoU slenkstinę reikšmę}$. Išsamiau **mAP** apskaičiavimo procesas aprašytas
[šiame tinklaraščio įraše](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), taip pat [čia pateikiami kodo pavyzdžiai](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Nemaksimalus slopinimas

Detektoriai paprastai numato kelis persidengiančius to paties objekto langelius. Kad kiekvienam objektui liktų tik vienas langelis, beveik kiekvienas detektorius atlieka **nemaksimalų slopinimą** (NMS):

1. Surikiuokite langelius pagal pasikliovimo įvertį ir palikite geriausią.
2. Atmeskite visus likusius langelius, kurie su paliktu langeliu persidengia labiau nei nustatyta IoU slenkstinė reikšmė (pvz., 0,5) – greičiausiai jie apibūdina tą patį objektą.
3. Pakartokite su likusiais langeliais.

Atskira **įverčio slenkstinė reikšmė** pašalina langelius, kuriais mažai pasitikima. Kartu šie du parametrai valdo kompromisą tarp nepastebėtų objektų ir klaidingų aptikimų. IoU, NMS ir AP galite įgyvendinti patys naudodami [PyTorch užrašinę](ObjectDetectionPyTorch.ipynb).

## Skirtingi objektų aptikimo metodai

Objektų aptikimo algoritmai skirstomi į dvi plačias grupes:

* **Regionų pasiūlymo tinklai** (R-CNN, Fast R-CNN, Faster R-CNN). Pagrindinė idėja – sukurti **dominančius regionus** (ROI) ir juose ieškoti didžiausio aktyvumo naudojant CNN. Tai šiek tiek primena paprastą metodą, tačiau ROI generuojami sumaniau. Vienas pagrindinių šių metodų trūkumų – lėtumas, nes vaizdui reikia atlikti daug CNN klasifikatoriaus perėjimų.
* **Vieno perėjimo** (YOLO, SSD, RetinaNet) metodai. Šiose architektūrose tinklas kuriamas taip, kad vienu perėjimu numatytų ir klases, ir ROI.

### R-CNN: regionais pagrįstas CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) naudoja [selektyviąją paiešką](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) hierarchinei ROI regionų struktūrai generuoti. Tada šie regionai perduodami CNN požymių ištraukikliams ir SVM klasifikatoriams objekto klasei nustatyti, o tiesinei regresijai – *ribojančiojo langelio* koordinatėms nustatyti. [Oficialus straipsnis](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/lt/rcnn1.cae407020dfb1d1f.webp)

> *Vaizdas iš van de Sande ir kt., ICCV’11*

![RCNN-1](../../../../../translated_images/lt/rcnn2.2d9530bb83516484.webp)

> *Vaizdai iš [šio tinklaraščio](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Šis metodas panašus į R-CNN, tačiau regionai apibrėžiami pritaikius konvoliucinius sluoksnius.

![FRCNN](../../../../../translated_images/lt/f-rcnn.3cda6d9bb4188875.webp)

> Vaizdas iš [oficialaus straipsnio](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Pagrindinė šio metodo idėja – neuroniniu tinklu numatyti ROI, t. y. naudoti vadinamąjį *regionų pasiūlymo tinklą*. [Straipsnis](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/lt/faster-rcnn.8d46c099b87ef30a.webp)

> Vaizdas iš [oficialaus straipsnio](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: regionais pagrįstas visiškai konvoliucinis tinklas

Šis algoritmas dar greitesnis už Faster R-CNN. Pagrindinė idėja tokia:

1. Požymius ištraukiame naudodami ResNet-101
1. Požymiai apdorojami naudojant **padėčiai jautrų įverčių žemėlapį**. Kiekvienas iš $C$ klasių objektų padalijamas į $k\kart k$ sritis, o tinklas mokomas nuspėti objektų dalis.
1. Kiekvienos dalies iš $k\kart k$ sričių atžvilgiu visi tinklai balsuoja už objektų klases, o pasirenkama daugiausia balsų surinkusi klasė.

![r-fcn vaizdas](../../../../../translated_images/lt/r-fcn.13eb88158b99a3da.webp)

> Vaizdas iš [oficialaus straipsnio](https://arxiv.org/abs/1605.06409)

### YOLO – „You Only Look Once“

YOLO yra realiojo laiko vieno perėjimo algoritmas. Pagrindinė idėja tokia:

 * Vaizdas padalijamas į $S\kart S$ sritis
 * Kiekvienai sričiai **CNN** numato $n$ galimų objektų, *ribojančiojo langelio* koordinates ir *pasikliovimo*=*tikimybę* * IoU.

 ![YOLO](../../../../../translated_images/lt/yolo.a2648ec82ee8bb4e.webp)

> Vaizdas iš [oficialaus straipsnio](https://arxiv.org/abs/1506.02640)

### Kiti algoritmai

* RetinaNet: [oficialus straipsnis](https://arxiv.org/abs/1708.02002)
   - [PyTorch įgyvendinimas Torchvision bibliotekoje](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras įgyvendinimas](https://github.com/fizyr/keras-retinanet)
   - [Objektų aptikimas naudojant RetinaNet](https://keras.io/examples/vision/retinanet/) Keras pavyzdžiuose
* SSD (vieno kadro detektorius): [oficialus straipsnis](https://arxiv.org/abs/1512.02325)

### Šiuolaikiniai detektoriai

Objektų aptikimo sritis sparčiai vystosi, o pirmiau aptartos architektūros yra šiandien naudojamų metodų pagrindas:

* YOLO **YOLO** šeima toliau vystėsi ir gerokai pranoko pradinę versiją (YOLOv2, v3 ir kt., taip pat palaikomi [Ultralytics YOLO](https://docs.ultralytics.com/) modeliai). Šie modeliai populiarūs realiojo laiko programose ir juos lengva naudoti vos keliomis Python kodo eilutėmis.
* **DETR** ([straipsnyje](https://arxiv.org/abs/2005.12872)) naudojamas transformeris, kuris tiesiogiai numato fiksuoto dydžio *rinkinį* langelių, todėl nereikia NMS ar rankiniu būdu kuriamų regionų pasiūlymų. Iš anksto paruoštus DETR modelius galima rasti [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) bibliotekoje.
* Iš anksto paruošti Faster R-CNN, RetinaNet, SSD ir kiti COCO duomenimis apmokyti detektoriai iškart prieinami [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). Praktiškai dažnai pradedama nuo tokio modelio ir jis papildomai apmokomas su savais duomenimis.

## ✍️ Užduotys: objektų aptikimas

Tęskite mokymąsi šiose užrašinėse:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – paprastas metodas, kai vaizdas padalijamas į sritis, ir paprastas ribojančiųjų langelių regresijos modelis sistemoje Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – nuo nulio įgyvendinkite IoU, nemaksimalų slopinimą ir vidutinį tikslumą, o iš anksto paruoštą objektų detektorių paleiskite `torchvision` su tikru vaizdu.

## Išvada

Šioje pamokoje trumpai apžvelgėte įvairius objektų aptikimo būdus!

## 🚀 Iššūkis

Perskaitykite šiuos straipsnius ir užrašines apie YOLO ir išbandykite jas patys

* [Geras tinklaraščio įrašas](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) kuriame aprašomas YOLO
 * [Oficiali svetainė](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras įgyvendinimas](https://github.com/experiencor/keras-yolo2), [nuosekli užrašinė](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras įgyvendinimas](https://github.com/experiencor/keras-yolo2), [nuosekli užrašinė](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Testas po paskaitos](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Apžvalga ir savarankiškas mokymasis

* [Objektų aptikimas](https://tjmachinelearning.com/lectures/1718/obj/) – Nikhil Sardana
* [Geras objektų aptikimo algoritmų palyginimas](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Objektų aptikimo giliojo mokymosi algoritmų apžvalga](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Nuoseklus įvadas į pagrindinius objektų aptikimo algoritmus](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Faster R-CNN įgyvendinimas Python kalba objektams aptikti](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Užduotis: objektų aptikimas](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->