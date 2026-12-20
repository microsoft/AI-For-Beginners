# Objektdetektion

De billedklassificeringsmodeller, vi indtil nu har beskæftiget os med, tog et billede og producerede et kategorisk resultat, f.eks. klassen »tal« i et MNIST-problem. Men i mange tilfælde ønsker vi ikke blot at vide, at et billede forestiller objekter – vi vil kunne bestemme deres præcise placering. Det er netop formålet med **objektdetektion**.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Objektdetektion](../../../../../translated_images/da/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Billede fra [YOLO v2-webstedet](https://pjreddie.com/darknet/yolov2/)

## En naiv tilgang til objektdetektion

Hvis vi ville finde en kat på et billede, kunne en meget naiv tilgang til objektdetektion være følgende:

1. Opdel billedet i et antal felter
2. Kør billedklassifikation på hvert felt.
3. De felter, der giver en tilstrækkelig høj aktivering, kan anses for at indeholde det pågældende objekt.

![Naiv objektdetektion](../../../../../translated_images/da/naive-detection.e7f1ba220ccd08c6.webp)

> *Billede fra [Øvelsesnotebook](ObjectDetection.ipynb)*

Denne tilgang er dog langt fra ideel, fordi algoritmen kun kan lokalisere objektets afgrænsningsboks meget upræcist. For at finde placeringen mere præcist skal vi bruge en form for **regression** til at forudsige koordinaterne for afgrænsningsboksene – og til det har vi brug for specifikke datasæt.

## Regression til objektdetektion

[Dette blogindlæg](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) giver en god og letforståelig introduktion til detektion af former.

## Datasæt til objektdetektion

Du kan støde på følgende datasæt til denne opgave:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 klasser
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 klasser, afgrænsningsbokse og segmenteringsmasker

![COCO](../../../../../translated_images/da/coco-examples.71bc60380fa6cceb.webp)

## Målinger for objektdetektion

### Intersection over Union

Ved billedklassifikation er det let at måle, hvor godt algoritmen klarer sig, men ved objektdetektion skal vi måle både klassens korrekthed og præcisionen af den udledte placering af afgrænsningsboksen. Til sidstnævnte bruger vi det såkaldte **Intersection over Union** (IoU), som måler, hvor godt to bokse (eller to vilkårlige områder) overlapper.

![IoU](../../../../../translated_images/da/iou_equation.9a4751d40fff4e11.webp)

> *Figur 2 fra [dette fremragende blogindlæg om IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Idéen er enkel – vi dividerer skæringsarealet mellem to figurer med arealet af deres union. For to identiske områder er IoU 1, mens den er 0 for helt adskilte områder. Ellers ligger den mellem 0 og 1. Vi medregner typisk kun de afgrænsningsbokse, hvor IoU er over en bestemt værdi.

### Gennemsnitlig præcision

Antag, at vi vil måle, hvor godt en given klasse af objekter $C$ genkendes. Til målingen bruger vi målet **Average Precision** , som beregnes på følgende måde:

1. Betragt præcision-genkaldelseskurven, der viser nøjagtigheden som funktion af detektionsgrænsen (fra 0 til 1).
2. Afhængigt af grænsen får vi detekteret flere eller færre objekter i billedet og forskellige værdier for præcision og genkaldelse.
3. Kurven ser sådan ud:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Billede fra [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Den gennemsnitlige præcision for en given klasse $C$ er arealet under denne kurve. Mere præcist inddeles genkaldelsesaksen typisk i 10 dele, og præcisionen beregnes som gennemsnittet af alle disse punkter:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP og IoU

Vi medregner kun de detektioner, hvor IoU ligger over en bestemt værdi. For eksempel antages det typisk i PASCAL VOC-datasættet, at $\mbox{IoU-grænse} = 0.5$ mens AP i COCO måles for forskellige værdier af $\mbox{IoU-grænse}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Billede fra [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Gennemsnitlig gennemsnitspræcision – mAP

Det vigtigste mål for objektdetektion kaldes **Mean Average Precision**, eller **mAP**. Det er den gennemsnitlige præcision beregnet som gennemsnittet over alle objektklasser og nogle gange også over $\mbox{IoU-grænse}$. Beregningen af **mAP** er beskrevet
[i dette blogindlæg](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), og også [her med kodeeksempler](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Ikke-maksimal undertrykkelse

Detektorer forudsiger normalt flere overlappende bokse for det samme objekt. For kun at beholde én boks pr. objekt afslutter næsten alle detektorer med **ikke-maksimal undertrykkelse** (NMS):

1. Sortér boksene efter konfidensscore, og behold den bedste.
2. Kassér alle resterende bokse, der overlapper den beholdte boks med en IoU over en grænse (f.eks. 0,5) – de beskriver sandsynligvis det samme objekt.
3. Gentag med de resterende bokse.

En separat **scoregrænse** fjerner boksene med lav konfidens. Tilsammen styrer disse to parametre afvejningen mellem oversete objekter og falske alarmer. Du kan selv implementere IoU, NMS og AP i [PyTorch-notebooken](ObjectDetectionPyTorch.ipynb).

## Forskellige tilgange til objektdetektion

Der findes to overordnede klasser af algoritmer til objektdetektion:

* **Regionsforslagsnetværk** (R-CNN, Fast R-CNN, Faster R-CNN). Hovedidéen er at generere **interesseområder** (ROI) og køre et CNN på dem for at finde den maksimale aktivering. Det minder lidt om den naive tilgang, bortset fra at ROI'erne genereres på en mere intelligent måde. En af de største ulemper ved sådanne metoder er, at de er langsomme, fordi vi skal køre CNN-klassifikatoren over billedet mange gange.
* **Et-pas-** (YOLO, SSD, RetinaNet) metoder. I disse arkitekturer udformer vi netværket, så det forudsiger både klasser og ROI'er i ét pas.

### R-CNN: regionsbaseret CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) bruger [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) til at generere en hierarkisk struktur af ROI-områder, som derefter sendes gennem CNN-funktionsudtrækkere og SVM-klassifikatorer for at bestemme objektklassen samt lineær regression for at bestemme *afgrænsningsboksens* koordinater. [Officiel artikel](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/da/rcnn1.cae407020dfb1d1f.webp)

> *Billede fra van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/da/rcnn2.2d9530bb83516484.webp)

> *Billeder fra [dette blogindlæg](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Denne tilgang minder om R-CNN, men områderne defineres, efter at konvolutionslagene er anvendt.

![FRCNN](../../../../../translated_images/da/f-rcnn.3cda6d9bb4188875.webp)

> Billede fra [den officielle artikel](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Hovedidéen med denne tilgang er at bruge et neuralt netværk til at forudsige ROI'er – det såkaldte *Regionsforslagsnetværk*. [Artikel](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/da/faster-rcnn.8d46c099b87ef30a.webp)

> Billede fra [den officielle artikel](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: fuldt konvolutionelt, regionsbaseret netværk

Denne algoritme er endnu hurtigere end Faster R-CNN. Hovedidéen er følgende:

1. Vi udtrækker egenskaber ved hjælp af ResNet-101
1. Egenskaberne behandles af **positionsfølsomt scorekort**. Hvert objekt fra $C$ klasser opdeles i $k\gange k$ områder, og vi træner modellen til at forudsige dele af objekterne.
1. For hver del fra $k\gange k$ områder stemmer alle netværk for objektklasser, og objektklassen med flest stemmer vælges.

![billede af r-fcn](../../../../../translated_images/da/r-fcn.13eb88158b99a3da.webp)

> Billede fra [den officielle artikel](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO er en realtidsalgoritme, der behandler billedet i ét pas. Hovedidéen er følgende:

 * Billedet opdeles i $S\gange S$ områder
 * For hvert område **CNN'et** forudsiger $n$ mulige objekter, *afgrænsningsboksens* koordinater og *konfidens*=*sandsynlighed* * IoU.

 ![YOLO](../../../../../translated_images/da/yolo.a2648ec82ee8bb4e.webp)

> Billede fra [den officielle artikel](https://arxiv.org/abs/1506.02640)

### Andre algoritmer

* RetinaNet: [officiel artikel](https://arxiv.org/abs/1708.02002)
   - [PyTorch-implementering i Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras-implementering](https://github.com/fizyr/keras-retinanet) (historisk, ikke opdateret siden marts 2023)
   - [Objektdetektion med RetinaNet](https://keras.io/examples/vision/retinanet/) i Keras Samples
* SSD (Single Shot Detector): [officiel artikel](https://arxiv.org/abs/1512.02325)

### Moderne detektorer

Objektdetektion er et felt i rivende udvikling, og arkitekturerne ovenfor danner grundlaget for det, der bruges i dag:

* YOLO- **familien** er fortsat med at udvikle sig langt videre end den oprindelige version (YOLOv2, v3, ... og de vedligeholdte [Ultralytics YOLO](https://docs.ultralytics.com/) modeller). Disse modeller er populære til realtidsapplikationer og er nemme at bruge med blot nogle få linjer Python.
* **DETR** ([artiklen](https://arxiv.org/abs/2005.12872)) bruger en transformer til direkte at forudsige et sæt *med fast størrelse* af bokse, så den ikke har brug for NMS eller hånddesignede regionsforslag. Forudtrænede DETR-modeller findes i [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) biblioteket.
* Forudtrænede Faster R-CNN-, RetinaNet-, SSD- og andre detektorer, der er trænet på COCO, er tilgængelige direkte i [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). I praksis vil du ofte begynde med en sådan model og finjustere den på dine egne data.

## ✍️ Øvelser: Objektdetektion

Fortsæt din læring i følgende notebooks:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – den naive, feltbaserede tilgang og en enkel model til regression af afgrænsningsbokse i Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – implementér IoU, ikke-maksimal undertrykkelse og Average Precision fra bunden, og kør en forudtrænet objektdetektor `torchvision` på et rigtigt billede.

## Konklusion

I denne lektion fik du en lynhurtig gennemgang af alle de forskellige måder, man kan udføre objektdetektion på!

## 🚀 Udfordring

Læs disse artikler og notebooks om YOLO. De er historiske: De gennemgår den oprindelige YOLO og YOLOv2 og bruger kode fra Keras 2- og TensorFlow 1-æraen, som ikke er blevet opdateret siden 2023. Læs dem derfor for at forstå idéerne frem for at køre dem. Hvis du selv vil prøve en detektor, kan du bruge de forudtrænede torchvision-modeller i [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) eller de vedligeholdte [Ultralytics YOLO](https://docs.ultralytics.com/models/) modeller.

* [Godt blogindlæg](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) med en beskrivelse af YOLO (2018)
 * [Officielt websted](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras-implementering](https://github.com/experiencor/keras-yolo2) (historisk, sidst opdateret marts 2023), [trinvis notebook](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras-implementering](https://github.com/experiencor/keras-yolo2) (historisk), [trinvis notebook](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Gennemgang og selvstudium

* [Objektdetektion](https://tjmachinelearning.com/lectures/1718/obj/) af Nikhil Sardana
* [En god sammenligning af algoritmer til objektdetektion](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Gennemgang af deep learning-algoritmer til objektdetektion](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [En trinvis introduktion til de grundlæggende algoritmer til objektdetektion](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementering af Faster R-CNN i Python til objektdetektion](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Opgave: objektdetektion](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->