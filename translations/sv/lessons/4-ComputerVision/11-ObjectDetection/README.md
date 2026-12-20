# Objektdetektering

De bildklassificeringsmodeller vi hittills har behandlat tog en bild och gav ett kategoriskt resultat, till exempel klassen ”siffra” i ett MNIST-problem. Men i många fall vill vi inte bara veta att en bild föreställer objekt – vi vill kunna avgöra exakt var de finns. Det är precis vad **objektdetektering**.

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Objektdetektering](../../../../../translated_images/sv/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Bild från [YOLO:s webbplats](https://pjreddie.com/darknet/yolov2/)

## Ett naivt tillvägagångssätt för objektdetektering

Om vi ville hitta en katt på en bild skulle ett mycket naivt tillvägagångssätt för objektdetektering vara följande:

1. Dela upp bilden i ett antal rutor
2. Kör bildklassificering på varje ruta.
3. De rutor som ger tillräckligt hög aktivering kan anses innehålla objektet i fråga.

![Naiv objektdetektering](../../../../../translated_images/sv/naive-detection.e7f1ba220ccd08c6.webp)

> *Bild från [övningsanteckningsboken](ObjectDetection.ipynb)*

Det här tillvägagångssättet är dock långt ifrån idealiskt, eftersom det bara gör det möjligt för algoritmen att hitta objektets begränsningsruta med mycket låg precision. För en mer exakt lokalisering behöver vi använda någon form av **regression** för att förutsäga begränsningsrutornas koordinater – och för det behöver vi särskilda datamängder.

## Regression för objektdetektering

[Det här blogginlägget](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) ger en utmärkt och lättillgänglig introduktion till detektering av former.

## Datamängder för objektdetektering

Du kan stöta på följande datamängder för den här uppgiften:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 klasser
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 klasser, begränsningsrutor och segmenteringsmasker

![COCO](../../../../../translated_images/sv/coco-examples.71bc60380fa6cceb.webp)

## Mått för objektdetektering

### Intersection over Union

För bildklassificering är det enkelt att mäta hur bra algoritmen presterar, men för objektdetektering behöver vi mäta både hur korrekt klassen är och hur exakt den uppskattade positionen för begränsningsrutan är. För det senare använder vi det så kallade måttet **Intersection over Union** (IoU), som mäter hur väl två rutor (eller två godtyckliga områden) överlappar.

![IoU](../../../../../translated_images/sv/iou_equation.9a4751d40fff4e11.webp)

> *Figur 2 från [det här utmärkta blogginlägget om IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Idén är enkel – vi delar skärningsarean mellan två figurer med deras sammanlagda area. För två identiska områden blir IoU 1, medan det blir 0 för helt åtskilda områden. I övriga fall varierar värdet mellan 0 och 1. Vi tar vanligtvis bara hänsyn till begränsningsrutor där IoU överstiger ett visst värde.

### Genomsnittlig precision

Anta att vi vill mäta hur väl en viss klass av objekt $C$ känns igen. För att mäta det använder vi måttet **Average Precision** , som beräknas på följande sätt:

1. Titta på hur noggrannheten i precisions- och återkallningskurvan förändras beroende på detekteringströskelns värde (från 0 till 1).
2. Beroende på tröskeln detekteras fler eller färre objekt i bilden, och precision och återkallning får olika värden.
3. Kurvan ser ut så här:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Bild från [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Den genomsnittliga precisionen för en viss klass $C$ är arean under den här kurvan. Mer exakt delas återkallningsaxeln vanligtvis in i 10 delar och precisionen beräknas som medelvärdet över alla dessa punkter:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP och IoU

Vi tar bara hänsyn till detekteringar där IoU överstiger ett visst värde. I datamängden PASCAL VOC används till exempel vanligtvis $\mbox{IoU Threshold} = 0.5$ , medan AP i COCO mäts för olika värden på $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Bild från [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Mean Average Precision – mAP

Det viktigaste måttet för objektdetektering kallas **Mean Average Precision**, eller **mAP**. Det är det genomsnittliga värdet för Average Precision över alla objektklasser, och ibland även över $\mbox{IoU Threshold}$. Mer detaljerad information om hur man beräknar **mAP** finns beskriven
[i det här blogginlägget](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), och även [här med kodexempel](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Icke-maximal undertryckning

Detektorer förutsäger vanligtvis flera överlappande rutor för samma objekt. För att bara behålla en ruta per objekt avslutar nästan alla detektorer med **icke-maximal undertryckning** (NMS):

1. Sortera rutorna efter konfidensvärde och behåll den bästa.
2. Ta bort alla återstående rutor som överlappar den behållna rutan med ett IoU-värde över tröskeln (till exempel 0,5) – de beskriver troligen samma objekt.
3. Upprepa med rutorna som är kvar.

Ett separat **tröskelvärde för poäng** tar bort rutorna med låg konfidens. Tillsammans styr de här två parametrarna avvägningen mellan missade objekt och falska larm. Du kan själv implementera IoU, NMS och AP i [PyTorch-anteckningsboken](ObjectDetectionPyTorch.ipynb).

## Olika tillvägagångssätt för objektdetektering

Det finns två breda kategorier av algoritmer för objektdetektering:

* **Region Proposal Networks** (R-CNN, Fast R-CNN, Faster R-CNN). Grundidén är att skapa **intresseområden** (ROI) och köra CNN över dem för att hitta maximal aktivering. Det liknar det naiva tillvägagångssättet något, med undantaget att ROI:erna skapas på ett smartare sätt. En av de största nackdelarna med sådana metoder är att de är långsamma, eftersom vi behöver köra CNN-klassificeraren över bilden många gånger.
* **Enpassmetoder** (YOLO, SSD, RetinaNet) . I de här arkitekturerna utformar vi nätverket så att det förutsäger både klasser och ROI:er i ett enda pass.

### R-CNN: regionbaserat CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) använder [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) för att skapa en hierarkisk struktur av ROI-områden, som sedan skickas genom CNN-funktionsextraherare och SVM-klassificerare för att avgöra objektklassen, samt genom linjär regression för att avgöra koordinaterna för *begränsningsrutan* . [Officiell artikel](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/sv/rcnn1.cae407020dfb1d1f.webp)

> *Bild från van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/sv/rcnn2.2d9530bb83516484.webp)

> *Bilder från [det här blogginlägget](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Det här tillvägagångssättet liknar R-CNN, men områdena definieras efter att faltningslagren har tillämpats.

![FRCNN](../../../../../translated_images/sv/f-rcnn.3cda6d9bb4188875.webp)

> Bild från [den officiella artikeln](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Grundidén med det här tillvägagångssättet är att använda ett neuralt nätverk för att förutsäga ROI:er – det så kallade *Region Proposal Network*. [Artikel](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/sv/faster-rcnn.8d46c099b87ef30a.webp)

> Bild från [den officiella artikeln](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: regionbaserat helfaltningsnätverk

Den här algoritmen är ännu snabbare än Faster R-CNN. Grundidén är följande:

1. Vi extraherar egenskaper med ResNet-101
1. Egenskaperna behandlas av **positionskänslig poängkarta**. Varje objekt från $C$ klasser delas upp i $k\gånger k$ områden, och vi tränar modellen på att förutsäga objektdelar.
1. För varje del från $k\gånger k$ områden röstar alla nätverk på objektklasser, och objektklassen med flest röster väljs.

![bild av r-fcn](../../../../../translated_images/sv/r-fcn.13eb88158b99a3da.webp)

> Bild från [den officiella artikeln](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO är en enpassalgoritm i realtid. Grundidén är följande:

 * Bilden delas upp i $S\gånger S$ områden
 * För varje område **CNN** förutsäger $n$ möjliga objekt, *begränsningsrutans* koordinater och *konfidensens*=*sannolikhet* * IoU.

 ![YOLO](../../../../../translated_images/sv/yolo.a2648ec82ee8bb4e.webp)

> Bild från [den officiella artikeln](https://arxiv.org/abs/1506.02640)

### Andra algoritmer

* RetinaNet: [officiell artikel](https://arxiv.org/abs/1708.02002)
   - [PyTorch-implementering i Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras-implementering](https://github.com/fizyr/keras-retinanet) (historisk, inte uppdaterad sedan mars 2023)
   - [Objektdetektering med RetinaNet](https://keras.io/examples/vision/retinanet/) i Keras-exemplen
* SSD (Single Shot Detector): [officiell artikel](https://arxiv.org/abs/1512.02325)

### Moderna detektorer

Objektdetektering är ett snabbt föränderligt område, och arkitekturerna ovan utgör grunden för det som används i dag:

* YOLO- **familjen** har fortsatt att utvecklas långt bortom den ursprungliga versionen (YOLOv2, v3, ... och de underhållna [Ultralytics YOLO](https://docs.ultralytics.com/) modellerna). De här modellerna är populära för realtidsapplikationer och enkla att använda med bara några få rader Python.
* **DETR** ([artikeln](https://arxiv.org/abs/2005.12872)) använder en transformer för att förutsäga en mängd rutor med fast storlek *mängd* direkt, och behöver därför varken NMS eller handgjorda regionförslag. Förtränade DETR-modeller finns i [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) biblioteket.
* Förtränade Faster R-CNN-, RetinaNet-, SSD- och andra detektorer som tränats på COCO finns tillgängliga direkt i [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). I praktiken börjar du ofta med en sådan modell och finjusterar den på dina egna data.

## ✍️ Övningar: objektdetektering

Fortsätt lära dig i följande anteckningsböcker:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – det naiva rutnätsbaserade tillvägagångssättet och en enkel modell för regression av begränsningsrutor i Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – implementera IoU, icke-maximal undertryckning och Average Precision från grunden och kör en förtränad objektdetektor `torchvision` på en riktig bild.

## Sammanfattning

I den här lektionen fick du en snabb genomgång av de olika sätten att utföra objektdetektering!

## 🚀 Utmaning

Läs igenom de här artiklarna och anteckningsböckerna om YOLO. De är historiska: de behandlar den ursprungliga YOLO och YOLOv2 och använder kod från Keras 2- och TensorFlow 1-eran, som inte har uppdaterats sedan 2023. Läs dem därför för att förstå idéerna snarare än för att köra dem. Om du vill prova en detektor själv kan du använda de förtränade torchvision-modellerna i [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) eller de underhållna [Ultralytics YOLO](https://docs.ultralytics.com/models/) modellerna.

* [Bra blogginlägg](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) som beskriver YOLO (2018)
 * [Officiell webbplats](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras-implementering](https://github.com/experiencor/keras-yolo2) (historisk, senast uppdaterad mars 2023), [stegvis anteckningsbok](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras-implementering](https://github.com/experiencor/keras-yolo2) (historisk), [stegvis anteckningsbok](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Repetition och självstudier

* [Objektdetektering](https://tjmachinelearning.com/lectures/1718/obj/) av Nikhil Sardana
* [En bra jämförelse av algoritmer för objektdetektering](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Översikt över algoritmer för djupinlärning inom objektdetektering](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [En stegvis introduktion till de grundläggande algoritmerna för objektdetektering](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementering av Faster R-CNN i Python för objektdetektering](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Uppgift: objektdetektering](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->