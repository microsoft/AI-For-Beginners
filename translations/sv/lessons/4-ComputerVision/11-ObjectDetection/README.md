# Objektdetektering

De bildklassificeringsmodeller vi hittills har behandlat tog en bild och gav ett kategoriskt resultat, till exempel klassen ”siffra” i ett MNIST-problem. I många fall vill vi dock inte bara veta att en bild föreställer objekt – vi vill kunna fastställa deras exakta position. Det är precis vad **objektdetektering**.

## [Quiz före föreläsningen](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Objektdetektering](../../../../../translated_images/sv/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Bild från [YOLO v2-webbplatsen](https://pjreddie.com/darknet/yolov2/)

## Ett naivt tillvägagångssätt för objektdetektering

Om vi ville hitta en katt i en bild skulle ett mycket naivt tillvägagångssätt för objektdetektering vara följande:

1. Dela upp bilden i ett antal rutor
2. Kör bildklassificering på varje ruta.
3. De rutor som ger tillräckligt hög aktivering kan anses innehålla objektet i fråga.

![Naiv objektdetektering](../../../../../translated_images/sv/naive-detection.e7f1ba220ccd08c6.webp)

> *Bild från [övningsanteckningsboken](ObjectDetection.ipynb)*

Det här tillvägagångssättet är dock långt ifrån idealiskt, eftersom det bara låter algoritmen lokalisera objektets begränsningsruta med mycket låg precision. För att lokalisera det mer exakt behöver vi använda någon form av **regression** för att förutsäga koordinaterna för begränsningsrutorna – och då behöver vi särskilda datauppsättningar.

## Regression för objektdetektering

[Det här blogginlägget](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) ger en utmärkt och lättillgänglig introduktion till att detektera former.

## Datauppsättningar för objektdetektering

Du kan stöta på följande datauppsättningar för den här uppgiften:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 klasser
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 klasser, begränsningsrutor och segmenteringsmasker

![COCO](../../../../../translated_images/sv/coco-examples.71bc60380fa6cceb.webp)

## Mått för objektdetektering

### Skärning över union

För bildklassificering är det enkelt att mäta hur väl algoritmen presterar, men för objektdetektering behöver vi mäta både klassens korrekthet och precisionen i den förutsagda platsen för begränsningsrutan. För det senare använder vi det så kallade **Skärning över union** (IoU), som mäter hur väl två rutor (eller två godtyckliga områden) överlappar.

![IoU](../../../../../translated_images/sv/iou_equation.9a4751d40fff4e11.webp)

> *Figur 2 från [det här utmärkta blogginlägget om IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Idén är enkel – vi dividerar skärningsytan mellan två figurer med ytan av deras union. För två identiska områden blir IoU 1, medan den blir 0 för områden som inte alls överlappar. I övriga fall varierar den mellan 0 och 1. Vanligtvis tar vi bara hänsyn till begränsningsrutor vars IoU överstiger ett visst värde.

### Genomsnittlig precision

Anta att vi vill mäta hur väl en viss objektklass $C$ känns igen. För att mäta det använder vi måttet **Genomsnittlig precision** , som beräknas på följande sätt:

1. Betrakta precisions- och återkallningskurvan, som visar noggrannheten beroende på detektionströskelns värde (från 0 till 1).
2. Beroende på tröskeln detekteras fler eller färre objekt i bilden, och vi får olika värden för precision och återkallning.
3. Kurvan ser ut så här:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Bild från [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Den genomsnittliga precisionen för en viss klass $C$ är arean under den här kurvan. Mer exakt delas återkallningsaxeln vanligtvis in i 10 delar, och precisionen beräknas som ett medelvärde över alla dessa punkter:

$$
AP = {1\över11}\summa_{i=0}^{10}\mbox{Precision}(\mbox{Återkallning}={i\över10})
$$

### AP och IoU

Vi tar bara hänsyn till detektioner där IoU överstiger ett visst värde. I datauppsättningen PASCAL VOC antas till exempel vanligtvis $\mbox{IoU-tröskel} = 0.5$ , medan AP i COCO mäts för olika värden på $\mbox{IoU-tröskel}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Bild från [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Medelvärde av genomsnittlig precision – mAP

Det viktigaste måttet för objektdetektering kallas **Medelvärde av genomsnittlig precision**, eller **mAP**. Det är det genomsnittliga värdet av genomsnittlig precision över alla objektklasser, och ibland även över $\mbox{IoU-tröskel}$. En mer detaljerad beskrivning av beräkningen av **mAP** finns
[i det här blogginlägget](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), och även [här med kodexempel](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Icke-maximal undertryckning

Detektorer förutsäger vanligtvis flera överlappande rutor för samma objekt. För att behålla bara en ruta per objekt avslutar nästan alla detektorer med **icke-maximal undertryckning** (NMS):

1. Sortera rutorna efter konfidenspoäng och behåll den bästa.
2. Ta bort alla återstående rutor som överlappar den behållna rutan med en IoU över en tröskel (till exempel 0,5) – de beskriver sannolikt samma objekt.
3. Upprepa med de rutor som är kvar.

Ett separat **poängtröskelvärde** tar bort rutorna med låg konfidens. Tillsammans styr dessa två parametrar avvägningen mellan objekt som missas och falska larm. Du kan själv implementera IoU, NMS och AP i [PyTorch-anteckningsboken](ObjectDetectionPyTorch.ipynb).

## Olika metoder för objektdetektering

Det finns två breda kategorier av algoritmer för objektdetektering:

* **Regionförslagsnätverk** (R-CNN, Fast R-CNN, Faster R-CNN). Huvudidén är att generera **intresseregioner** (ROI) och köra CNN över dem för att leta efter maximal aktivering. Det liknar det naiva tillvägagångssättet, med undantaget att ROI:erna genereras på ett smartare sätt. En av de största nackdelarna med sådana metoder är att de är långsamma, eftersom vi måste köra CNN-klassificeraren många gånger över bilden.
* **Enpass** (YOLO, SSD, RetinaNet) metoder. I dessa arkitekturer utformar vi nätverket så att det förutsäger både klasser och ROI:er i ett enda pass.

### R-CNN: regionsbaserat CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) använder [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) för att generera en hierarkisk struktur av ROI-regioner, som sedan skickas genom CNN-funktionsutdragare och SVM-klassificerare för att fastställa objektklassen, samt genom linjär regression för att fastställa koordinaterna för *begränsningsrutan* . [Officiell artikel](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/sv/rcnn1.cae407020dfb1d1f.webp)

> *Bild från van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/sv/rcnn2.2d9530bb83516484.webp)

> *Bilder från [den här bloggen](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Det här tillvägagångssättet liknar R-CNN, men regionerna definieras efter att faltningslagren har tillämpats.

![FRCNN](../../../../../translated_images/sv/f-rcnn.3cda6d9bb4188875.webp)

> Bild från [den officiella artikeln](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Huvudidén med det här tillvägagångssättet är att använda ett neuralt nätverk för att förutsäga ROI:er – ett så kallat *regionförslagsnätverk*. [Artikel](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/sv/faster-rcnn.8d46c099b87ef30a.webp)

> Bild från [den officiella artikeln](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: regionsbaserat helt faltningsbaserat nätverk

Den här algoritmen är ännu snabbare än Faster R-CNN. Huvudidén är följande:

1. Vi extraherar funktioner med ResNet-101
1. Funktionerna bearbetas av en **positionskänslig poängkarta**. Varje objekt från $C$ klasser delas in i $k\gånger k$ regioner, och vi tränar modellen att förutsäga delar av objekt.
1. För varje del från $k\gånger k$ regioner röstar alla nätverk på objektklasser, och objektklassen med flest röster väljs.

![bild av r-fcn](../../../../../translated_images/sv/r-fcn.13eb88158b99a3da.webp)

> Bild från [den officiella artikeln](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO är en realtidsalgoritm som körs i ett enda pass. Huvudidén är följande:

 * Bilden delas in i $S\gånger S$ regioner
 * För varje region **CNN** förutsäger $n$ möjliga objekt, *koordinater för begränsningsrutor och* koordinater för begränsningsrutor och *konfidens*=*sannolikhet* * IoU.

 ![YOLO](../../../../../translated_images/sv/yolo.a2648ec82ee8bb4e.webp)

> Bild från [den officiella artikeln](https://arxiv.org/abs/1506.02640)

### Andra algoritmer

* RetinaNet: [officiell artikel](https://arxiv.org/abs/1708.02002)
   - [PyTorch-implementering i Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras-implementering](https://github.com/fizyr/keras-retinanet)
   - [Objektdetektering med RetinaNet](https://keras.io/examples/vision/retinanet/) i Keras-exemplen
* SSD (Single Shot Detector): [officiell artikel](https://arxiv.org/abs/1512.02325)

### Moderna detektorer

Objektdetektering är ett snabbt föränderligt område, och arkitekturerna ovan utgör grunden för det som används i dag:

* YOLO- **YOLO** familjen har fortsatt att utvecklas långt bortom den ursprungliga versionen (YOLOv2, v3, ... och de underhållna [Ultralytics YOLO](https://docs.ultralytics.com/) modellerna). Dessa modeller är populära för realtidstillämpningar och enkla att använda med bara några få rader Python.
* **DETR** ([artikeln](https://arxiv.org/abs/2005.12872)) använder en transformator för att förutsäga en uppsättning begränsningsrutor med fast storlek *uppsättning* direkt, så den behöver inte NMS eller handutformade regionförslag. Förtränade DETR-modeller finns i [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) biblioteket.
* Förtränade Faster R-CNN-, RetinaNet-, SSD- och andra detektorer som tränats på COCO finns tillgängliga direkt i [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). I praktiken börjar du ofta med en sådan modell och finjusterar den på dina egna data.

## ✍️ Övningar: objektdetektering

Fortsätt lära dig i följande anteckningsböcker:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – det naiva rutbaserade tillvägagångssättet och en enkel modell för regression av begränsningsrutor i Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – implementera IoU, icke-maximal undertryckning och genomsnittlig precision från grunden, och kör en förtränad objektdetektor `torchvision` på en riktig bild.

## Sammanfattning

I den här lektionen har du fått en snabb överblick över alla olika sätt att utföra objektdetektering på!

## 🚀 Utmaning

Läs igenom de här artiklarna och anteckningsböckerna om YOLO och prova själv

* [Bra blogginlägg](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) som beskriver YOLO
 * [Officiell webbplats](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras-implementering](https://github.com/experiencor/keras-yolo2), [stegvis anteckningsbok](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras-implementering](https://github.com/experiencor/keras-yolo2), [stegvis anteckningsbok](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz efter föreläsningen](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Repetition och självstudier

* [Objektdetektering](https://tjmachinelearning.com/lectures/1718/obj/) av Nikhil Sardana
* [En bra jämförelse av algoritmer för objektdetektering](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Översikt över algoritmer för djupinlärning för objektdetektering](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [En stegvis introduktion till de grundläggande algoritmerna för objektdetektering](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementering av Faster R-CNN i Python för objektdetektering](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Uppgift: objektdetektering](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->