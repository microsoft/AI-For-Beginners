# Objectdetectie

De beeldclassificatiemodellen die we tot nu toe hebben behandeld, namen een afbeelding als invoer en produceerden een categorisch resultaat, zoals de klasse 'cijfer' bij een MNIST-probleem. In veel gevallen willen we echter niet alleen weten dat een afbeelding objecten bevat: we willen ook hun exacte locatie kunnen bepalen. Dat is precies waar **objectdetectie**.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Objectdetectie](../../../../../translated_images/nl/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Afbeelding afkomstig van [de YOLO v2-website](https://pjreddie.com/darknet/yolov2/)

## Een naïeve benadering van objectdetectie

Stel dat we een kat in een afbeelding willen vinden. Een zeer naïeve benadering van objectdetectie zou er als volgt uitzien:

1. Verdeel de afbeelding in een aantal tegels
2. Voer beeldclassificatie uit op elke tegel.
3. De tegels met een voldoende hoge activatie kunnen worden beschouwd als tegels die het betreffende object bevatten.

![Naïeve objectdetectie](../../../../../translated_images/nl/naive-detection.e7f1ba220ccd08c6.webp)

> *Afbeelding afkomstig uit [het oefennotitieboek](ObjectDetection.ipynb)*

Deze aanpak is echter verre van ideaal, omdat het algoritme hiermee de begrenzingskader van het object slechts zeer onnauwkeurig kan bepalen. Voor een nauwkeurigere locatie moeten we een vorm van **regressie** uitvoeren om de coördinaten van begrenzingskaders te voorspellen. Daarvoor hebben we specifieke datasets nodig.

## Regressie voor objectdetectie

[Deze blogpost](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) biedt een uitstekende, laagdrempelige inleiding tot het detecteren van vormen.

## Datasets voor objectdetectie

Voor deze taak kun je de volgende datasets tegenkomen:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 klassen
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 klassen, begrenzingskaders en segmentatiemaskers

![COCO](../../../../../translated_images/nl/coco-examples.71bc60380fa6cceb.webp)

## Metrieken voor objectdetectie

### Intersection over Union

Bij beeldclassificatie is het eenvoudig om te meten hoe goed het algoritme presteert. Voor objectdetectie moeten we zowel de juistheid van de klasse als de nauwkeurigheid van de voorspelde locatie van het begrenzingskader meten. Voor dat laatste gebruiken we de zogeheten **Intersection over Union** (IoU), die meet in hoeverre twee kaders (of twee willekeurige gebieden) elkaar overlappen.

![IoU](../../../../../translated_images/nl/iou_equation.9a4751d40fff4e11.webp)

> *Figuur 2 uit [deze uitstekende blogpost over IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Het idee is eenvoudig: we delen het snijgebied van twee figuren door de oppervlakte van hun vereniging. Voor twee identieke gebieden is IoU gelijk aan 1, terwijl IoU voor volledig gescheiden gebieden 0 is. In andere gevallen ligt de waarde tussen 0 en 1. Gewoonlijk houden we alleen rekening met begrenzingskaders waarvan de IoU boven een bepaalde waarde ligt.

### Gemiddelde precisie

Stel dat we willen meten hoe goed een bepaalde klasse objecten $C$ wordt herkend. Daarvoor gebruiken we de metrieken voor **gemiddelde precisie** , die als volgt wordt berekend:

1. Bekijk de precisie-recallcurve, die de nauwkeurigheid weergeeft afhankelijk van de detectiedrempel (van 0 tot 1).
2. Afhankelijk van de drempelwaarde worden er meer of minder objecten in de afbeelding gedetecteerd, en krijgen we verschillende waarden voor precisie en recall.
3. De curve ziet er als volgt uit:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Afbeelding afkomstig van [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

De gemiddelde precisie voor een bepaalde klasse $C$ is het gebied onder deze curve. Om precies te zijn wordt de recall-as doorgaans in 10 delen verdeeld en wordt de precisie over al die punten gemiddeld:

$$
AP = {1\over11}\som_{i=0}^{10}\mbox{Precisie}(\mbox{Recall}={i\over10})
$$

### AP en IoU

We houden alleen rekening met detecties waarvan de IoU boven een bepaalde waarde ligt. In de PASCAL VOC-dataset wordt bijvoorbeeld doorgaans $\mbox{IoU-drempel} = 0.5$ aangenomen, terwijl bij COCO de AP wordt gemeten voor verschillende waarden van de $\mbox{IoU-drempel}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Afbeelding afkomstig van [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Gemiddelde gemiddelde precisie - mAP

De belangrijkste metriek voor objectdetectie heet **gemiddelde gemiddelde precisie**, of **mAP**. Dit is de gemiddelde precisie, gemiddeld over alle objectklassen en soms ook over $\mbox{IoU-drempel}$. Meer informatie over de berekening van **mAP** vind je
[in deze blogpost](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), en ook [hier met codevoorbeelden](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Non-maximumonderdrukking

Detectiemodellen voorspellen doorgaans meerdere overlappende kaders voor hetzelfde object. Om per object slechts één kader te behouden, sluit vrijwel elk detectiemodel af met **non-maximumonderdrukking** (NMS):

1. Sorteer de kaders op betrouwbaarheidsscore en behoud het beste kader.
2. Verwijder alle overige kaders die het behouden kader overlappen met een IoU boven een drempelwaarde (bijvoorbeeld 0,5) - waarschijnlijk beschrijven ze hetzelfde object.
3. Herhaal dit met de overgebleven kaders.

Een afzonderlijke **scoredrempel** verwijdert de kaders met een lage betrouwbaarheidsscore. Samen bepalen deze twee parameters de afweging tussen gemiste objecten en vals alarm. Je kunt IoU, NMS en AP zelf implementeren in het [PyTorch-notitieboek](ObjectDetectionPyTorch.ipynb).

## Verschillende benaderingen van objectdetectie

Er zijn twee brede categorieën algoritmen voor objectdetectie:

* **Region Proposal Networks** (R-CNN, Fast R-CNN, Faster R-CNN). Het belangrijkste idee is om **interessante gebieden** (ROI's) te genereren en daar een CNN op uit te voeren, op zoek naar de maximale activatie. Dit lijkt enigszins op de naïeve benadering, behalve dat de ROI's op een slimmere manier worden gegenereerd. Een van de grootste nadelen van zulke methoden is dat ze traag zijn, omdat we de CNN-classifier vele keren op de afbeelding moeten uitvoeren.
* **Eén doorgang** (YOLO, SSD, RetinaNet) methoden. Bij deze architecturen ontwerpen we het netwerk zo dat het in één doorgang zowel klassen als ROI's voorspelt.

### R-CNN: CNN op basis van regio's

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) gebruikt [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) om een hiërarchische structuur van ROI-regio's te genereren. Deze worden vervolgens door CNN-feature-extractors en SVM-classifiers verwerkt om de objectklasse te bepalen, en door lineaire regressie om de coördinaten van het *begrenzingskader* te bepalen. [Officieel artikel](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/nl/rcnn1.cae407020dfb1d1f.webp)

> *Afbeelding afkomstig uit van de Sande et al., ICCV’11*

![RCNN-1](../../../../../translated_images/nl/rcnn2.2d9530bb83516484.webp)

> *Afbeeldingen afkomstig uit [deze blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Deze benadering lijkt op R-CNN, maar de regio's worden bepaald nadat de convolutielagen zijn toegepast.

![FRCNN](../../../../../translated_images/nl/f-rcnn.3cda6d9bb4188875.webp)

> Afbeelding afkomstig uit [het officiële artikel](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Het belangrijkste idee van deze benadering is om een neuraal netwerk te gebruiken om ROI's te voorspellen: een zogenoemd *Region Proposal Network*. [Artikel](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/nl/faster-rcnn.8d46c099b87ef30a.webp)

> Afbeelding afkomstig uit [het officiële artikel](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: volledig convolutioneel netwerk op basis van regio's

Dit algoritme is nog sneller dan Faster R-CNN. Het belangrijkste idee is als volgt:

1. We extraheren kenmerken met ResNet-101
1. De kenmerken worden verwerkt door een **positiesensitieve scorekaart**. Elk object uit de $C$ klassen wordt verdeeld over $k\maal k$ regio's, en we trainen het model om objectonderdelen te voorspellen.
1. Voor elk onderdeel uit de $k\maal k$ regio's stemmen alle netwerken op objectklassen, waarna de objectklasse met de meeste stemmen wordt geselecteerd.

![afbeelding van r-fcn](../../../../../translated_images/nl/r-fcn.13eb88158b99a3da.webp)

> Afbeelding afkomstig uit het [officiële artikel](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO is een algoritme dat in realtime één doorgang gebruikt. Het belangrijkste idee is als volgt:

 * De afbeelding wordt verdeeld in $S\maal S$ regio's
 * Voor elke regio **voorspelt het CNN** voorspelt $n$ mogelijke objecten, *de coördinaten van het* begrenzingskader en de *betrouwbaarheids-*=*waarschijnlijkheid* * IoU.

 ![YOLO](../../../../../translated_images/nl/yolo.a2648ec82ee8bb4e.webp)

> Afbeelding afkomstig uit het [officiële artikel](https://arxiv.org/abs/1506.02640)

### Andere algoritmen

* RetinaNet: [officieel artikel](https://arxiv.org/abs/1708.02002)
   - [PyTorch-implementatie in Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras-implementatie](https://github.com/fizyr/keras-retinanet)
   - [Objectdetectie met RetinaNet](https://keras.io/examples/vision/retinanet/) in Keras Samples
* SSD (Single Shot Detector): [officieel artikel](https://arxiv.org/abs/1512.02325)

### Moderne detectiemodellen

Objectdetectie is een snel evoluerend vakgebied, en de bovenstaande architecturen vormen de basis voor de methoden die tegenwoordig worden gebruikt:

* De **YOLO-** familie is zich blijven ontwikkelen, ver voorbij de oorspronkelijke versie (YOLOv2, v3, ... en de onderhouden [Ultralytics YOLO](https://docs.ultralytics.com/) modellen). Deze modellen zijn populair voor realtime toepassingen en zijn met slechts enkele regels Python eenvoudig te gebruiken.
* **DETR** ([artikel](https://arxiv.org/abs/2005.12872)) gebruikt een transformer om een vaste grootte van *verzameling* kaders rechtstreeks te voorspellen, zodat NMS of handmatig ontworpen regio-voorstellen niet nodig zijn. Voorgetrainde DETR-modellen zijn beschikbaar in de [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) bibliotheek.
* Voorgetrainde Faster R-CNN-, RetinaNet-, SSD- en andere detectiemodellen die op COCO zijn getraind, zijn direct beschikbaar in [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). In de praktijk begin je vaak met zo'n model en verfijn je het met je eigen gegevens.

## ✍️ Oefeningen: objectdetectie

Ga verder met je leertraject in de volgende notitieboeken:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - de naïeve aanpak op basis van tegels en een eenvoudig regressiemodel voor begrenzingskaders in Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - implementeer IoU, non-maximumonderdrukking en gemiddelde precisie helemaal zelf, en voer een voorgetraind objectdetectiemodel uit `torchvision` op een echte afbeelding.

## Conclusie

In deze les heb je een snelle rondleiding gekregen langs de verschillende manieren waarop objectdetectie kan worden uitgevoerd!

## 🚀 Uitdaging

Lees deze artikelen en notitieboeken over YOLO en probeer ze zelf uit

* [Goede blogpost](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) waarin YOLO wordt beschreven
 * [Officiële website](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras-implementatie](https://github.com/experiencor/keras-yolo2), [stapsgewijs notitieboek](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras-implementatie](https://github.com/experiencor/keras-yolo2), [stapsgewijs notitieboek](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz na afloop van de les](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Herhaling en zelfstudie

* [Objectdetectie](https://tjmachinelearning.com/lectures/1718/obj/) door Nikhil Sardana
* [Een goede vergelijking van algoritmen voor objectdetectie](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Overzicht van deep-learningalgoritmen voor objectdetectie](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Een stapsgewijze inleiding tot de basisalgoritmen voor objectdetectie](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementatie van Faster R-CNN in Python voor objectdetectie](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Opdracht: objectdetectie](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->