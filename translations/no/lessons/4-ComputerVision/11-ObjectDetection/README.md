# Objektdeteksjon

Klassifiseringsmodellene vi har sett på så langt, tok et bilde og produserte et kategorisk resultat, for eksempel klassen «tall» i et MNIST-problem. I mange tilfeller ønsker vi imidlertid ikke bare å vite at et bilde viser objekter – vi vil også kunne fastslå den nøyaktige plasseringen deres. Det er nettopp dette **objektdeteksjon**.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Objektdeteksjon](../../../../../translated_images/no/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Bilde fra [YOLO v2-nettstedet](https://pjreddie.com/darknet/yolov2/)

## En naiv tilnærming til objektdeteksjon

Hvis vi ville finne en katt på et bilde, kunne en svært naiv tilnærming til objektdeteksjon være følgende:

1. Del bildet opp i flere ruter
2. Kjør bildegjenkjenning på hver rute.
3. Rutene som gir en tilstrekkelig høy aktivering, kan antas å inneholde det aktuelle objektet.

![Naiv objektdeteksjon](../../../../../translated_images/no/naive-detection.e7f1ba220ccd08c6.webp)

> *Bilde fra [Øvingsnotatbok](ObjectDetection.ipynb)*

Denne tilnærmingen er imidlertid langt fra ideell, fordi den bare lar algoritmen finne objektets avgrensningsboks med svært liten presisjon. For å finne plasseringen mer presist må vi kjøre en form for **regresjon** for å forutsi koordinatene til avgrensningsboksene – og til det trenger vi bestemte datasett.

## Regresjon for objektdeteksjon

[Dette blogginnlegget](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) gir en god og lettfattelig introduksjon til formgjenkjenning.

## Datasett for objektdeteksjon

Du kan komme over følgende datasett for denne oppgaven:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 klasser
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 klasser, avgrensningsbokser og segmenteringsmasker

![COCO](../../../../../translated_images/no/coco-examples.71bc60380fa6cceb.webp)

## Målemetrikker for objektdeteksjon

### Skjæringssnitt over union

For bildegjenkjenning er det enkelt å måle hvor godt algoritmen fungerer, men for objektdeteksjon må vi måle både hvor riktig klassen er, og hvor presist plasseringen av den beregnede avgrensningsboksen er. For sistnevnte bruker vi den såkalte **skjæringssnitt over union** (IoU), som måler hvor godt to bokser (eller to vilkårlige områder) overlapper.

![IoU](../../../../../translated_images/no/iou_equation.9a4751d40fff4e11.webp)

> *Figur 2 fra [dette utmerkede blogginnlegget om IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Ideen er enkel – vi deler skjæringsarealet mellom to figurer på arealet av unionen deres. For to identiske områder er IoU 1, mens den er 0 for områder som ikke overlapper i det hele tatt. Ellers vil verdien ligge mellom 0 og 1. Vanligvis tar vi bare med avgrensningsbokser der IoU er over en viss verdi.

### Gjennomsnittlig presisjon

Anta at vi vil måle hvor godt en gitt objektklasse $C$ gjenkjennes. For å måle dette bruker vi metrikken **Gjennomsnittlig presisjon** , som beregnes slik:

1. Se på presisjon-gjenkalling-kurven, som viser nøyaktigheten avhengig av deteksjonsterskelen (fra 0 til 1).
2. Avhengig av terskelen vil vi få flere eller færre detekterte objekter i bildet, og ulike verdier for presisjon og gjenkalling.
3. Kurven vil se slik ut:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Bilde fra [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Gjennomsnittlig presisjon for en gitt klasse $C$ er arealet under denne kurven. Mer presist deles gjenkallingsaksen vanligvis inn i 10 deler, og presisjonen beregnes som gjennomsnittet over alle disse punktene:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Presisjon}(\mbox{Gjenkalling}={i\over10})
$$

### AP og IoU

Vi tar bare med deteksjoner der IoU er over en viss verdi. I datasettet PASCAL VOC antar man for eksempel vanligvis at $\mbox{IoU-terskel} = 0.5$ gjelder, mens AP i COCO måles for ulike verdier av $\mbox{IoU-terskel}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Bilde fra [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Gjennomsnittlig presisjon – mAP

Hovedmetrikk for objektdeteksjon kalles **gjennomsnittlig presisjon**, eller **mAP**. Det er gjennomsnittet av gjennomsnittlig presisjon på tvers av alle objektklassene, og noen ganger også på tvers av $\mbox{IoU-terskel}$. Mer detaljert er prosessen for å beregne **mAP** beskrevet
[i dette blogginnlegget](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), og også [her med kodeeksempler](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Ikke-maksimal undertrykking

Detektorer forutsier vanligvis flere overlappende bokser for samme objekt. For å beholde bare én boks per objekt avslutter nesten alle detektorer med **ikke-maksimal undertrykking** (NMS):

1. Sorter boksene etter konfidensskår, og behold den beste.
2. Forkast alle gjenværende bokser som overlapper med den beholdte boksen med en IoU over en terskel (f.eks. 0,5) – de beskriver sannsynligvis samme objekt.
3. Gjenta med boksene som er igjen.

En egen **skårterskel** fjerner boksene med lav konfidens. Sammen styrer disse to parameterne avveiningen mellom objekter som ikke oppdages, og falske alarmer. Du kan selv implementere IoU, NMS og AP i [PyTorch-notatboken](ObjectDetectionPyTorch.ipynb).

## Ulike tilnærminger til objektdeteksjon

Det finnes to hovedtyper algoritmer for objektdeteksjon:

* **Regionforslagsnettverk** (R-CNN, Fast R-CNN, Faster R-CNN). Hovedideen er å generere **interesseområder** (ROI) og kjøre et CNN på dem for å finne maksimal aktivering. Dette ligner litt på den naive tilnærmingen, bortsett fra at ROI-områdene genereres på en smartere måte. En av de største ulempene med slike metoder er at de er langsomme, fordi vi må kjøre CNN-klassifikatoren over bildet mange ganger.
* **Ett gjennomløp** (YOLO, SSD, RetinaNet) metoder. I disse arkitekturene utformer vi nettverket slik at det forutsier både klasser og ROI-er i ett gjennomløp.

### R-CNN: områdebasert CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) bruker [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) til å generere en hierarkisk struktur av ROI-områder, som deretter kjøres gjennom CNN-funksjonsekstraktorer og SVM-klassifikatorer for å bestemme objektklassen, og lineær regresjon for å bestemme koordinatene til *avgrensningsboksen* . [Offisiell artikkel](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/no/rcnn1.cae407020dfb1d1f.webp)

> *Bilde fra van de Sande mfl. ICCV’11*

![RCNN-1](../../../../../translated_images/no/rcnn2.2d9530bb83516484.webp)

> *Bilder fra [dette blogginnlegget](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Denne tilnærmingen ligner på R-CNN, men områdene defineres etter at konvolusjonslagene er brukt.

![FRCNN](../../../../../translated_images/no/f-rcnn.3cda6d9bb4188875.webp)

> Bilde fra [den offisielle artikkelen](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Hovedideen med denne tilnærmingen er å bruke et nevralt nettverk til å forutsi ROI-er – et såkalt *regionforslagsnettverk*. [Artikkel](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/no/faster-rcnn.8d46c099b87ef30a.webp)

> Bilde fra [den offisielle artikkelen](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: fullt konvolusjonelt, områdebasert nettverk

Denne algoritmen er enda raskere enn Faster R-CNN. Hovedideen er følgende:

1. Vi trekker ut egenskaper ved hjelp av ResNet-101
1. Egenskapene behandles av et **posisjonsfølsomt skårkart**. Hvert objekt fra $C$ klasser deles inn i $k\ganger k$ områder, og vi trener modellen til å forutsi deler av objekter.
1. For hver del fra $k\ganger k$ områder stemmer alle nettverkene på objektklasser, og objektklassen med flest stemmer velges.

![r-fcn-bilde](../../../../../translated_images/no/r-fcn.13eb88158b99a3da.webp)

> Bilde fra [den offisielle artikkelen](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO er en sanntidsalgoritme med ett gjennomløp. Hovedideen er følgende:

 * Bildet deles inn i $S\ganger S$ områder
 * For hvert område **CNN** forutsier $n$ mulige objekter, *koordinatene til* avgrensningsboksen og *konfidens*=*sannsynligheten* * IoU.

 ![YOLO](../../../../../translated_images/no/yolo.a2648ec82ee8bb4e.webp)

> Bilde fra [den offisielle artikkelen](https://arxiv.org/abs/1506.02640)

### Andre algoritmer

* RetinaNet: [offisiell artikkel](https://arxiv.org/abs/1708.02002)
   - [PyTorch-implementering i Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras-implementering](https://github.com/fizyr/keras-retinanet)
   - [Objektdeteksjon med RetinaNet](https://keras.io/examples/vision/retinanet/) i Keras-eksempler
* SSD (Single Shot Detector): [offisiell artikkel](https://arxiv.org/abs/1512.02325)

### Moderne detektorer

Objektdeteksjon er et felt i rask utvikling, og arkitekturene ovenfor danner grunnlaget for det som brukes i dag:

* YOLO- **familien** har fortsatt å utvikle seg langt forbi den opprinnelige versjonen (YOLOv2, v3, ... og de vedlikeholdte [Ultralytics YOLO](https://docs.ultralytics.com/) modellene). Disse modellene er populære for sanntidsapplikasjoner og er enkle å bruke med bare noen få linjer Python-kode.
* **DETR** ([artikkelen](https://arxiv.org/abs/2005.12872)) bruker en transformer til å forutsi et sett med bokser med fast størrelse *sett* direkte, så den trenger verken NMS eller håndutformede regionforslag. Forhåndstrente DETR-modeller er tilgjengelige i [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) biblioteket.
* Forhåndstrente Faster R-CNN-, RetinaNet-, SSD- og andre detektorer som er trent på COCO, er tilgjengelige direkte i [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). I praksis begynner du ofte med en slik modell og finjusterer den på dine egne data.

## ✍️ Øvelser: Objektdeteksjon

Fortsett læringen i følgende notatbøker:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – den naive ruteinndelte tilnærmingen og en enkel modell for regresjon av avgrensningsbokser i Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – implementer IoU, ikke-maksimal undertrykking og gjennomsnittlig presisjon fra grunnen av, og kjør en forhåndstrent objektdetektor `torchvision` på et ekte bilde.

## Konklusjon

I denne leksjonen fikk du en rask gjennomgang av de ulike måtene objektdeteksjon kan utføres på!

## 🚀 Utfordring

Les gjennom disse artiklene og notatbøkene om YOLO, og prøv dem selv

* [Godt blogginnlegg](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) som beskriver YOLO
 * [Offisielt nettsted](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras-implementering](https://github.com/experiencor/keras-yolo2), [trinnvis notatbok](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras-implementering](https://github.com/experiencor/keras-yolo2), [trinnvis notatbok](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Repetisjon og selvstudium

* [Objektdeteksjon](https://tjmachinelearning.com/lectures/1718/obj/) av Nikhil Sardana
* [En god sammenligning av algoritmer for objektdeteksjon](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Gjennomgang av algoritmer for dyp læring til objektdeteksjon](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [En trinnvis introduksjon til de grunnleggende algoritmene for objektdeteksjon](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementering av Faster R-CNN i Python for objektdeteksjon](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Oppgave: Objektdeteksjon](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->