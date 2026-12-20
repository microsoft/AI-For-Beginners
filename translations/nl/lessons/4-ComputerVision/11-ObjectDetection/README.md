# Objectdetectie

De beeldclassificatiemodellen die we tot nu toe hebben behandeld, namen een afbeelding als invoer en produceerden een categorisch resultaat, zoals de klasse 'cijfer' bij een MNIST-probleem. In veel gevallen willen we echter niet alleen weten dat een afbeelding objecten bevat: we willen ook hun exacte locatie kunnen bepalen. Dat is precies waar **objectdetectie**.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Objectdetectie](../../../../../translated_images/nl/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Afbeelding van [de YOLO v2-website](https://pjreddie.com/darknet/yolov2/)

## Een naïeve benadering van objectdetectie

Stel dat we een kat op een afbeelding willen vinden. Een heel naïeve benadering van objectdetectie zou er als volgt uitzien:

1. Verdeel de afbeelding in een aantal tegels
2. Voer beeldclassificatie uit op elke tegel.
3. De tegels met een voldoende hoge activatie kunnen worden beschouwd als tegels die het betreffende object bevatten.

![Naïeve objectdetectie](../../../../../translated_images/nl/naive-detection.e7f1ba220ccd08c6.webp)

> *Afbeelding van [Oefennotitieboek](ObjectDetection.ipynb)*

Deze aanpak is echter verre van ideaal, omdat het algoritme hiermee de begrenzingsbox van het object slechts zeer onnauwkeurig kan bepalen. Voor een nauwkeurigere lokalisatie moeten we een vorm van **regressie** uitvoeren om de coördinaten van begrenzingsboxen te voorspellen. Daarvoor hebben we specifieke datasets nodig.

## Regressie voor objectdetectie

[Deze blogpost](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) biedt een uitstekende, laagdrempelige introductie tot vormherkenning.

## Datasets voor objectdetectie

Voor deze taak kun je de volgende datasets tegenkomen:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 klassen
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 klassen, begrenzingsboxen en segmentatiemaskers

![COCO](../../../../../translated_images/nl/coco-examples.71bc60380fa6cceb.webp)

## Metrieken voor objectdetectie

### Intersection over Union

Bij beeldclassificatie is het eenvoudig om te meten hoe goed het algoritme presteert. Voor objectdetectie moeten we zowel de juistheid van de klasse als de nauwkeurigheid van de voorspelde locatie van de begrenzingsbox meten. Voor dat laatste gebruiken we de zogenaamde **Intersection over Union** (IoU), die meet hoeveel twee boxen (of twee willekeurige gebieden) overlappen.

![IoU](../../../../../translated_images/nl/iou_equation.9a4751d40fff4e11.webp)

> *Afbeelding 2 uit [deze uitstekende blogpost over IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Het idee is eenvoudig: we delen het snijvlak van twee figuren door de oppervlakte van hun vereniging. Voor twee identieke gebieden is de IoU 1, terwijl deze voor volledig gescheiden gebieden 0 is. In alle andere gevallen ligt de waarde tussen 0 en 1. Meestal nemen we alleen begrenzingsboxen mee waarvoor de IoU boven een bepaalde waarde ligt.

### Gemiddelde precisie

Stel dat we willen meten hoe goed een bepaalde klasse objecten $C$ wordt herkend. Daarvoor gebruiken we de metrieken voor **gemiddelde precisie** , die als volgt wordt berekend:

1. Bekijk de precisie-recallcurve, die de nauwkeurigheid weergeeft afhankelijk van de detectiedrempelwaarde (van 0 tot 1).
2. Afhankelijk van de drempel worden er meer of minder objecten in de afbeelding gedetecteerd en krijgen we verschillende waarden voor precisie en recall.
3. De curve ziet er dan als volgt uit:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Afbeelding van [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

De gemiddelde precisie voor een bepaalde klasse $C$ is het oppervlak onder deze curve. Om preciezer te zijn: de recall-as wordt meestal in 10 delen verdeeld en de precisie wordt over al die punten gemiddeld:

$$
AP = {1\over11}\som_{i=0}^{10}\mbox{Precisie}(\mbox{Recall}={i\over10})
$$

### AP en IoU

We nemen alleen de detecties mee waarvoor de IoU boven een bepaalde waarde ligt. In de PASCAL VOC-dataset wordt doorgaans $\mbox{IoU-drempel} = 0.5$ gehanteerd, terwijl bij COCO de AP wordt gemeten voor verschillende waarden van de $\mbox{IoU-drempel}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Afbeelding van [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Gemiddelde gemiddelde precisie - mAP

De belangrijkste metriek voor objectdetectie heet **gemiddelde gemiddelde precisie**, of **mAP**. Dit is de gemiddelde waarde van de gemiddelde precisie over alle objectklassen, en soms ook over verschillende waarden van de $\mbox{IoU-drempel}$. Meer informatie over het berekenen van **mAP** vind je beschreven
[in deze blogpost](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), en ook [hier, met codevoorbeelden](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Niet-maximale onderdrukking

Detectors voorspellen meestal meerdere overlappende boxen voor hetzelfde object. Om slechts één box per object te behouden, sluit bijna elke detector af met **niet-maximale onderdrukking** (NMS):

1. Sorteer de boxen op betrouwbaarheidswaarde en behoud de beste.
2. Verwijder alle overige boxen die met een IoU boven een drempel overlappen met de behouden box (bijvoorbeeld 0,5) - waarschijnlijk beschrijven ze hetzelfde object.
3. Herhaal dit met de overgebleven boxen.

Een aparte **score-drempel** verwijdert boxen met een lage betrouwbaarheid. Samen bepalen deze twee parameters de afweging tussen gemiste objecten en valse alarmen. Je kunt IoU, NMS en AP zelf implementeren in het [PyTorch-notitieboek](ObjectDetectionPyTorch.ipynb).

## Verschillende benaderingen voor objectdetectie

Er zijn twee grote categorieën algoritmen voor objectdetectie:

* **Region Proposal Networks** (R-CNN, Fast R-CNN, Faster R-CNN). Het belangrijkste idee is om **interessante gebieden** (ROI) te genereren en er een CNN op uit te voeren om de maximale activatie te zoeken. Dit lijkt enigszins op de naïeve aanpak, met als verschil dat de ROI's slimmer worden gegenereerd. Een van de grootste nadelen van zulke methoden is dat ze traag zijn, omdat we de CNN-classificator meerdere keren op de afbeelding moeten uitvoeren.
* **Eén doorgang** (YOLO, SSD, RetinaNet) methoden. Bij deze architecturen ontwerpen we het netwerk zo dat het zowel klassen als ROI's in één doorgang voorspelt.

### R-CNN: CNN op basis van regio's

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) gebruikt [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) om een hiërarchische structuur van ROI-regio's te genereren. Die worden vervolgens door CNN-feature-extractors en SVM-classificatoren verwerkt om de objectklasse te bepalen, en door lineaire regressie om de coördinaten van de *begrenzingsbox* te bepalen. [Officieel artikel](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/nl/rcnn1.cae407020dfb1d1f.webp)

> *Afbeelding van Van de Sande et al., ICCV’11*

![RCNN-1](../../../../../translated_images/nl/rcnn2.2d9530bb83516484.webp)

> *Afbeeldingen uit [deze blogpost](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Deze aanpak lijkt op R-CNN, maar de regio's worden bepaald nadat de convolutielagen zijn toegepast.

![FRCNN](../../../../../translated_images/nl/f-rcnn.3cda6d9bb4188875.webp)

> Afbeelding uit [het officiële artikel](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Het belangrijkste idee van deze aanpak is om een neuraal netwerk te gebruiken om ROI's te voorspellen: het zogenaamde *Region Proposal Network*. [Artikel](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/nl/faster-rcnn.8d46c099b87ef30a.webp)

> Afbeelding uit [het officiële artikel](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: volledig convolutioneel netwerk op basis van regio's

Dit algoritme is zelfs sneller dan Faster R-CNN. Het belangrijkste idee is als volgt:

1. We extraheren kenmerken met ResNet-101
1. De kenmerken worden verwerkt door een **positiesensitieve scorekaart**. Elk object uit de $C$ klassen wordt opgedeeld in $k\bij k$ regio's, en we trainen het model om delen van objecten te voorspellen.
1. Voor elk deel uit $k\bij k$ regio's stemmen alle netwerken op objectklassen, waarna de objectklasse met de meeste stemmen wordt gekozen.

![Afbeelding van R-FCN](../../../../../translated_images/nl/r-fcn.13eb88158b99a3da.webp)

> Afbeelding uit het [officiële artikel](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO is een realtime-algoritme dat in één doorgang werkt. Het belangrijkste idee is als volgt:

 * De afbeelding wordt opgedeeld in $S\bij S$ regio's
 * Voor elke regio **voorspelt het CNN** voorspelt $n$ mogelijke objecten, *de coördinaten van de begrenzingsbox* en de *betrouwbaarheids-*=*waarschijnlijkheid* * IoU.

 ![YOLO](../../../../../translated_images/nl/yolo.a2648ec82ee8bb4e.webp)

> Afbeelding uit het [officiële artikel](https://arxiv.org/abs/1506.02640)

### Andere algoritmen

* RetinaNet: [officieel artikel](https://arxiv.org/abs/1708.02002)
   - [PyTorch-implementatie in Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras-implementatie](https://github.com/fizyr/keras-retinanet) (historisch, niet bijgewerkt sinds maart 2023)
   - [Objectdetectie met RetinaNet](https://keras.io/examples/vision/retinanet/) in Keras Samples
* SSD (Single Shot Detector): [officieel artikel](https://arxiv.org/abs/1512.02325)

### Moderne detectors

Objectdetectie is een snel veranderend vakgebied. De architecturen hierboven vormen de basis voor wat tegenwoordig wordt gebruikt:

* De **YOLO-** familie is na de oorspronkelijke versie blijven doorontwikkelen (YOLOv2, v3, ... en de onderhouden [Ultralytics YOLO](https://docs.ultralytics.com/) modellen). Deze modellen zijn populair voor realtime toepassingen en eenvoudig te gebruiken met slechts een paar regels Python.
* **DETR** ([artikel](https://arxiv.org/abs/2005.12872)) gebruikt een transformer om rechtstreeks een vaste *set* boxen te voorspellen, zodat NMS of handmatig ontworpen regiovoorstellen niet nodig zijn. Voorgetrainde DETR-modellen zijn beschikbaar in de bibliotheek [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Voorgetrainde Faster R-CNN-, RetinaNet-, SSD- en andere op COCO getrainde detectors zijn direct beschikbaar in [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). In de praktijk begin je vaak met zo'n model en stem je het verder af op je eigen gegevens.

## ✍️ Oefeningen: objectdetectie

Ga verder met leren in de volgende notitieboeken:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - de naïeve aanpak met tegels en een eenvoudig model voor regressie van begrenzingsboxen in Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - implementeer IoU, niet-maximale onderdrukking en gemiddelde precisie vanaf nul, en voer een voorgetrainde objectdetector uit `torchvision` op een echte afbeelding.

## Conclusie

In deze les heb je een snelle rondleiding gekregen langs de verschillende manieren waarop objectdetectie kan worden uitgevoerd!

## 🚀 Uitdaging

Lees deze artikelen en notitieboeken over YOLO. Ze zijn historisch: ze behandelen de oorspronkelijke YOLO en YOLOv2 en gebruiken code uit het Keras 2- en TensorFlow 1-tijdperk die sinds 2023 niet is bijgewerkt. Lees ze daarom om de ideeën te begrijpen, niet om de code uit te voeren. Wil je zelf een detector uitproberen, gebruik dan de voorgetrainde torchvision-modellen in [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) of de onderhouden [Ultralytics YOLO](https://docs.ultralytics.com/models/) modellen.

* [Goede blogpost](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) waarin YOLO wordt beschreven (2018)
 * [Officiële website](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras-implementatie](https://github.com/experiencor/keras-yolo2) (historisch, voor het laatst bijgewerkt in maart 2023), [stapsgewijs notitieboek](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras-implementatie](https://github.com/experiencor/keras-yolo2) (historisch), [stapsgewijs notitieboek](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz na afloop van de les](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Herhalen en zelfstudie

* [Objectdetectie](https://tjmachinelearning.com/lectures/1718/obj/) door Nikhil Sardana
* [Een goede vergelijking van algoritmen voor objectdetectie](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Overzicht van deep learning-algoritmen voor objectdetectie](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Een stapsgewijze introductie tot de basisalgoritmen voor objectdetectie](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementatie van Faster R-CNN in Python voor objectdetectie](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Opdracht: objectdetectie](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->