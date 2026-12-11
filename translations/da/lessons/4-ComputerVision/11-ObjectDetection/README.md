# Objektdetektion

De billedklassifikationsmodeller, vi har beskæftiget os med indtil nu, tog et billede som input og gav et kategorisk resultat, f.eks. klassen »tal« i et MNIST-problem. I mange tilfælde ønsker vi dog ikke blot at vide, at et billede forestiller objekter – vi vil også kunne bestemme deres præcise placering. Det er netop formålet med **objektdetektion**.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Objektdetektion](../../../../../translated_images/da/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Billede fra [YOLO v2-webstedet](https://pjreddie.com/darknet/yolov2/)

## En naiv tilgang til objektdetektion

Hvis vi ville finde en kat på et billede, kunne en meget naiv tilgang til objektdetektion være følgende:

1. Opdel billedet i et antal felter
2. Kør billedklassifikation på hvert felt.
3. De felter, der giver en tilstrækkelig høj aktivering, kan betragtes som indeholdende det pågældende objekt.

![Naiv objektdetektion](../../../../../translated_images/da/naive-detection.e7f1ba220ccd08c6.webp)

> *Billede fra [Øvelsesnotesbog](ObjectDetection.ipynb)*

Denne tilgang er dog langt fra ideel, fordi den kun gør det muligt for algoritmen at lokalisere objektets afgrænsningsboks meget upræcist. For at få en mere præcis placering skal vi bruge en form for **regression** til at forudsige koordinaterne for afgrænsningsboksene – og det kræver specifikke datasæt.

## Regression til objektdetektion

[Dette blogindlæg](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) giver en god, letforståelig introduktion til detektion af former.

## Datasæt til objektdetektion

Du kan støde på følgende datasæt til denne opgave:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 klasser
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 klasser, afgrænsningsbokse og segmenteringsmasker

![COCO](../../../../../translated_images/da/coco-examples.71bc60380fa6cceb.webp)

## Målinger for objektdetektion

### Intersection over Union

Det er let at måle, hvor godt algoritmen klarer sig ved billedklassifikation, men ved objektdetektion skal vi måle både klassens korrekthed og præcisionen af den forudsagte placering af afgrænsningsboksen. Til det sidste bruger vi det såkaldte **Intersection over Union** (IoU), som måler, hvor godt to bokse (eller to vilkårlige områder) overlapper.

![IoU](../../../../../translated_images/da/iou_equation.9a4751d40fff4e11.webp)

> *Figur 2 fra [dette fremragende blogindlæg om IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Idéen er enkel – vi dividerer skæringsarealet mellem to figurer med arealet af deres forening. For to identiske områder er IoU 1, mens den er 0 for områder, der slet ikke overlapper. Ellers ligger værdien mellem 0 og 1. Vi betragter typisk kun de afgrænsningsbokse, hvor IoU er over en bestemt værdi.

### Gennemsnitlig præcision

Antag, at vi vil måle, hvor godt en given klasse af objekter $C$ genkendes. Til målingen bruger vi målingen **Gennemsnitlig præcision** , som beregnes på følgende måde:

1. Se på præcision-tilbagekaldelses-kurven, der viser nøjagtigheden afhængigt af detektionstærsklen (fra 0 til 1).
2. Afhængigt af tærsklen får vi flere eller færre detekterede objekter i billedet samt forskellige værdier for præcision og tilbagekaldelse.
3. Kurven ser sådan ud:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Billede fra [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Den gennemsnitlige præcision for en given klasse $C$ er arealet under denne kurve. Mere præcist opdeles tilbagekaldelsesaksen typisk i 10 dele, og præcisionen beregnes som gennemsnittet på tværs af alle disse punkter:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP og IoU

Vi betragter kun de detektioner, hvor IoU ligger over en bestemt værdi. I PASCAL VOC-datasættet antages værdien typisk at være $\mbox{IoU-tærskel} = 0.5$ , mens AP i COCO måles for forskellige værdier af $\mbox{IoU-tærskel}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Billede fra [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Gennemsnitlig gennemsnitspræcision – mAP

Den vigtigste måling for objektdetektion kaldes **Gennemsnitlig gennemsnitspræcision**, eller **mAP**. Det er den gennemsnitlige præcision beregnet som et gennemsnit på tværs af alle objektklasser og nogle gange også på tværs af $\mbox{IoU-tærskel}$. Processen til beregning af **mAP** er beskrevet
[i dette blogindlæg](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), og også [her med kodeeksempler](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Ikke-maksimal undertrykkelse

Detektorer forudsiger normalt flere overlappende bokse for det samme objekt. For kun at beholde én boks pr. objekt afslutter næsten alle detektorer med **ikke-maksimal undertrykkelse** (NMS):

1. Sortér boksene efter konfidensscore, og behold den bedste.
2. Kassér alle resterende bokse, der overlapper den beholdte boks med en IoU over en tærskel (f.eks. 0,5) – de beskriver højst sandsynligt det samme objekt.
3. Gentag med de resterende bokse.

En separat **scoretærskel** fjerner boksene med lav konfidens. Tilsammen styrer disse to parametre afvejningen mellem oversete objekter og falske positiver. Du kan selv implementere IoU, NMS og AP i [PyTorch-notesbogen](ObjectDetectionPyTorch.ipynb).

## Forskellige tilgange til objektdetektion

Der findes to overordnede klasser af algoritmer til objektdetektion:

* **Region Proposal Networks** (R-CNN, Fast R-CNN, Faster R-CNN). Hovedidéen er at generere **interesseområder** (ROI) og køre et CNN på dem for at finde den maksimale aktivering. Det minder lidt om den naive tilgang, bortset fra at ROI'er genereres på en mere intelligent måde. En af de største ulemper ved sådanne metoder er, at de er langsomme, fordi vi skal køre CNN-klassifikatoren mange gange på billedet.
* **Et-trins** (YOLO, SSD, RetinaNet) metoder. I disse arkitekturer designer vi netværket til at forudsige både klasser og ROI'er i ét trin.

### R-CNN: områderegionsbaseret CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) bruger [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) til at generere en hierarkisk struktur af ROI-områder, som derefter sendes gennem CNN-featureekstraktorer og SVM-klassifikatorer for at bestemme objektklassen og gennem lineær regression for at bestemme *afgrænsningsboksens* koordinater. [Officiel artikel](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/da/rcnn1.cae407020dfb1d1f.webp)

> *Billede fra van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/da/rcnn2.2d9530bb83516484.webp)

> *Billeder fra [dette blogindlæg](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Denne tilgang minder om R-CNN, men områderne defineres, efter at de konvolutionelle lag er anvendt.

![FRCNN](../../../../../translated_images/da/f-rcnn.3cda6d9bb4188875.webp)

> Billede fra [den officielle artikel](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Hovedidéen i denne tilgang er at bruge et neuralt netværk til at forudsige ROI'er – et såkaldt *Region Proposal Network*. [Artikel](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/da/faster-rcnn.8d46c099b87ef30a.webp)

> Billede fra [den officielle artikel](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: fuldt konvolutionelt netværk baseret på områder

Denne algoritme er endnu hurtigere end Faster R-CNN. Hovedidéen er følgende:

1. Vi udtrækker features ved hjælp af ResNet-101
1. Features behandles af **positionsfølsomt scorekort**. Hvert objekt fra $C$ klasser opdeles i $k\gange k$ områder, og vi træner modellen til at forudsige dele af objekter.
1. For hver del fra $k\gange k$ områder stemmer alle netværk på objektklasser, og objektklassen med flest stemmer vælges.

![r-fcn-billede](../../../../../translated_images/da/r-fcn.13eb88158b99a3da.webp)

> Billede fra [den officielle artikel](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO er en realtidsalgoritme med ét gennemløb. Hovedidéen er følgende:

 * Billedet opdeles i $S\gange S$ områder
 * For hvert område **CNN** forudsiger $n$ mulige objekter, *afgrænsningsboksens* koordinater og *konfidens*=*sandsynlighed* * IoU.

 ![YOLO](../../../../../translated_images/da/yolo.a2648ec82ee8bb4e.webp)

> Billede fra [den officielle artikel](https://arxiv.org/abs/1506.02640)

### Andre algoritmer

* RetinaNet: [officiel artikel](https://arxiv.org/abs/1708.02002)
   - [PyTorch-implementering i Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras-implementering](https://github.com/fizyr/keras-retinanet)
   - [Objektdetektion med RetinaNet](https://keras.io/examples/vision/retinanet/) i Keras-eksempler
* SSD (Single Shot Detector): [officiel artikel](https://arxiv.org/abs/1512.02325)

### Moderne detektorer

Objektdetektion er et felt i rivende udvikling, og arkitekturerne ovenfor danner grundlaget for de metoder, der bruges i dag:

* YOLO- **familien** er fortsat med at udvikle sig langt ud over den oprindelige version (YOLOv2, v3, ... og de vedligeholdte [Ultralytics YOLO](https://docs.ultralytics.com/) modeller). Disse modeller er populære til realtidsprogrammer og er nemme at bruge med blot nogle få linjer Python.
* **DETR** ([artiklen](https://arxiv.org/abs/2005.12872)) bruger en transformer til direkte at forudsige et sæt bokse med fast størrelse, så den ikke har brug for NMS eller hånddesignede regionsforslag. Forudtrænede DETR-modeller findes i *sæt* af bokse direkte, så den ikke har brug for NMS eller hånddesignede regionsforslag. Forudtrænede DETR-modeller findes i [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) biblioteket.
* Forudtrænede Faster R-CNN-, RetinaNet-, SSD- og andre detektorer, der er trænet på COCO, er tilgængelige direkte i [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). I praksis begynder man ofte med en sådan model og finjusterer den på sine egne data.

## ✍️ Øvelser: Objektdetektion

Fortsæt din læring i følgende notesbøger:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – den naive tilgang med felter og en simpel model til regression af afgrænsningsbokse i Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – implementér IoU, ikke-maksimal undertrykkelse og gennemsnitlig præcision fra bunden, og kør en forudtrænet objektdetektor `torchvision` på et rigtigt billede.

## Konklusion

I denne lektion fik du en hurtig gennemgang af alle de forskellige metoder til objektdetektion!

## 🚀 Udfordring

Læs disse artikler og notesbøger om YOLO, og prøv dem selv

* [Godt blogindlæg](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) der beskriver YOLO
 * [Officielt websted](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras-implementering](https://github.com/experiencor/keras-yolo2), [trinvis notesbog](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras-implementering](https://github.com/experiencor/keras-yolo2), [trinvis notesbog](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Gennemgang og selvstudium

* [Objektdetektion](https://tjmachinelearning.com/lectures/1718/obj/) af Nikhil Sardana
* [En god sammenligning af algoritmer til objektdetektion](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Gennemgang af deep learning-algoritmer til objektdetektion](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [En trinvis introduktion til de grundlæggende algoritmer til objektdetektion](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementering af Faster R-CNN i Python til objektdetektion](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Opgave: Objektdetektion](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->