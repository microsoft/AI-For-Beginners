# Objekterkennung

Die Bildklassifikationsmodelle, mit denen wir uns bisher beschäftigt haben, nahmen ein Bild entgegen und gaben ein kategorisches Ergebnis aus, etwa die Klasse „Ziffer“ bei einer MNIST-Aufgabe. In vielen Fällen möchten wir jedoch nicht nur wissen, dass ein Bild Objekte zeigt – wir möchten auch deren genaue Position bestimmen können. Genau darum geht es bei der **Objekterkennung**.

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Objekterkennung](../../../../../translated_images/de/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Bild von [der YOLO-v2-Website](https://pjreddie.com/darknet/yolov2/)

## Ein naiver Ansatz zur Objekterkennung

Wenn wir eine Katze auf einem Bild finden wollten, wäre ein sehr naiver Ansatz zur Objekterkennung der folgende:

1. Das Bild in mehrere Kacheln aufteilen
2. Auf jeder Kachel eine Bildklassifikation ausführen.
3. Kacheln, bei denen die Aktivierung hoch genug ist, können als Bereiche betrachtet werden, die das gesuchte Objekt enthalten.

![Naive Objekterkennung](../../../../../translated_images/de/naive-detection.e7f1ba220ccd08c6.webp)

> *Bild aus [dem Übungsnotizbuch](ObjectDetection.ipynb)*

Dieser Ansatz ist jedoch alles andere als ideal, da der Algorithmus damit den Begrenzungsrahmen des Objekts nur sehr ungenau lokalisieren kann. Für eine genauere Lokalisierung müssen wir eine Art **Regression** ausführen, um die Koordinaten der Begrenzungsrahmen vorherzusagen – dafür benötigen wir spezielle Datensätze.

## Regression für die Objekterkennung

[Dieser Blogbeitrag](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) bietet eine sehr gute, leicht verständliche Einführung in die Formerkennung.

## Datensätze für die Objekterkennung

Für diese Aufgabe können Ihnen die folgenden Datensätze begegnen:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 Klassen
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 Klassen, Begrenzungsrahmen und Segmentierungsmasken

![COCO](../../../../../translated_images/de/coco-examples.71bc60380fa6cceb.webp)

## Metriken für die Objekterkennung

### Intersection over Union

Bei der Bildklassifikation lässt sich die Leistung des Algorithmus leicht messen. Für die Objekterkennung müssen wir dagegen sowohl die Richtigkeit der Klasse als auch die Genauigkeit der vorhergesagten Position des Begrenzungsrahmens messen. Für Letzteres verwenden wir die sogenannte **Intersection over Union** (IoU), die misst, wie stark sich zwei Begrenzungsrahmen (oder zwei beliebige Flächen) überlappen.

![IoU](../../../../../translated_images/de/iou_equation.9a4751d40fff4e11.webp)

> *Abbildung 2 aus [diesem hervorragenden Blogbeitrag zur IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Die Idee ist einfach: Wir teilen die Schnittfläche zweier Formen durch ihre Vereinigungsfläche. Bei zwei identischen Flächen wäre die IoU 1, bei vollständig getrennten Flächen 0. Andernfalls liegt sie zwischen 0 und 1. Üblicherweise berücksichtigen wir nur Begrenzungsrahmen, deren IoU über einem bestimmten Wert liegt.

### Average Precision

Angenommen, wir möchten messen, wie gut eine bestimmte Objektklasse $C$ erkannt wird. Dazu verwenden wir Metriken für die **Average Precision** , die wie folgt berechnet wird:

1. Betrachten Sie die Precision-Recall-Kurve, die die Genauigkeit in Abhängigkeit vom Schwellenwert für die Erkennung zeigt (zwischen 0 und 1).
2. Je nach Schwellenwert werden mehr oder weniger Objekte im Bild erkannt, und die Werte für Precision und Recall unterscheiden sich.
3. Die Kurve sieht folgendermaßen aus:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Bild aus [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Die durchschnittliche Precision für eine bestimmte Klasse $C$ entspricht der Fläche unter dieser Kurve. Genauer gesagt wird die Recall-Achse üblicherweise in 10 Abschnitte unterteilt, und die Precision wird über alle diese Punkte gemittelt:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP und IoU

Wir berücksichtigen nur Erkennungen, deren IoU über einem bestimmten Wert liegt. Im PASCAL-VOC-Datensatz wird beispielsweise üblicherweise ein $\mbox{IoU-Schwellenwert} = 0.5$ angenommen, während bei COCO die AP für verschiedene Werte des $\mbox{IoU-Schwellenwerts}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Bild aus [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Mean Average Precision – mAP

Die wichtigste Metrik für die Objekterkennung heißt **Mean Average Precision**, oder **mAP**. Sie entspricht der Average Precision, gemittelt über alle Objektklassen und manchmal auch über $\mbox{IoU-Schwellenwerte}$. Ausführlicher wird die Berechnung der **mAP** in diesem Blogbeitrag beschrieben
[in diesem Blogbeitrag](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)sowie [hier anhand von Codebeispielen](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Non-Maximum Suppression

Detektoren sagen für dasselbe Objekt normalerweise mehrere überlappende Begrenzungsrahmen voraus. Um nur einen Rahmen pro Objekt beizubehalten, schließen fast alle Detektoren mit der **Non-Maximum Suppression** (NMS):

1. Sortieren Sie die Rahmen nach ihrem Konfidenzwert und behalten Sie den besten bei.
2. Verwerfen Sie alle übrigen Rahmen, die den beibehaltenen Rahmen mit einer IoU oberhalb eines Schwellenwerts überlappen (z. B. 0,5) – wahrscheinlich beschreiben sie dasselbe Objekt.
3. Wiederholen Sie den Vorgang mit den verbleibenden Rahmen.

Ein separater **Konfidenzschwellenwert** entfernt Rahmen mit geringer Konfidenz. Zusammen steuern diese beiden Parameter den Kompromiss zwischen übersehenen Objekten und Fehlalarmen. IoU, NMS und AP können Sie selbst im [PyTorch-Notizbuch](ObjectDetectionPyTorch.ipynb).

## Verschiedene Ansätze zur Objekterkennung

Es gibt zwei große Klassen von Objekterkennungsalgorithmen:

* **Region Proposal Networks** (R-CNN, Fast R-CNN, Faster R-CNN). Die Grundidee besteht darin, **Interessengebiete** (ROI) zu erzeugen und ein CNN darauf auszuführen, um nach maximaler Aktivierung zu suchen. Das ähnelt ein wenig dem naiven Ansatz, nur dass die ROIs auf intelligentere Weise erzeugt werden. Einer der größten Nachteile solcher Methoden ist ihre Langsamkeit, da viele Durchläufe des CNN-Klassifikators über das Bild erforderlich sind.
* **Ein-Pass-** (YOLO, SSD, RetinaNet) Verfahren. Bei diesen Architekturen wird das Netzwerk so entworfen, dass es Klassen und ROIs in einem einzigen Durchlauf vorhersagt.

### R-CNN: Region-Based CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) verwendet [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) zum Erzeugen einer hierarchischen Struktur von ROI-Bereichen. Diese werden anschließend durch CNN-Merkmalsextraktoren und SVM-Klassifikatoren geleitet, um die Objektklasse zu bestimmen, sowie durch eine lineare Regression, um die Koordinaten des *Begrenzungsrahmens* zu bestimmen. [Offizielle Arbeit](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/de/rcnn1.cae407020dfb1d1f.webp)

> *Bild aus van de Sande et al., ICCV’11*

![RCNN-1](../../../../../translated_images/de/rcnn2.2d9530bb83516484.webp)

> *Bilder aus [diesem Blogbeitrag](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Dieser Ansatz ähnelt R-CNN, aber die Bereiche werden erst definiert, nachdem die Faltungsschichten angewendet wurden.

![FRCNN](../../../../../translated_images/de/f-rcnn.3cda6d9bb4188875.webp)

> Bild aus [der offiziellen Arbeit](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Die Grundidee dieses Ansatzes besteht darin, ein neuronales Netzwerk zur Vorhersage von ROIs zu verwenden – das sogenannte *Region Proposal Network*. [Arbeit](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/de/faster-rcnn.8d46c099b87ef30a.webp)

> Bild aus [der offiziellen Arbeit](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Region-Based Fully Convolutional Network

Dieser Algorithmus ist sogar schneller als Faster R-CNN. Die Grundidee lautet wie folgt:

1. Wir extrahieren Merkmale mithilfe von ResNet-101
1. Die Merkmale werden verarbeitet durch **Position-Sensitive Score Map**. Jedes Objekt aus den $C$ Klassen wird in $k\mal k$ Bereiche unterteilt, und wir trainieren das Modell darauf, Objektteile vorherzusagen.
1. Für jeden Teil aus den $k\mal k$ Bereichen stimmen alle Netzwerke für Objektklassen, und die Objektklasse mit den meisten Stimmen wird ausgewählt.

![r-fcn-Bild](../../../../../translated_images/de/r-fcn.13eb88158b99a3da.webp)

> Bild aus der [offiziellen Arbeit](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO ist ein Echtzeit-Algorithmus mit nur einem Durchlauf. Die Grundidee lautet wie folgt:

 * Das Bild wird in $S\mal S$ Bereiche unterteilt
 * Für jeden Bereich **CNN** sagt voraus: $n$ mögliche Objekte, *Koordinaten des Begrenzungsrahmens und* sowie *Konfidenz-*=*wahrscheinlichkeit* * IoU.

 ![YOLO](../../../../../translated_images/de/yolo.a2648ec82ee8bb4e.webp)

> Bild aus der [offiziellen Arbeit](https://arxiv.org/abs/1506.02640)

### Weitere Algorithmen

* RetinaNet: [offizielle Arbeit](https://arxiv.org/abs/1708.02002)
   - [PyTorch-Implementierung in Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras-Implementierung](https://github.com/fizyr/keras-retinanet)
   - [Objekterkennung mit RetinaNet](https://keras.io/examples/vision/retinanet/) in den Keras-Beispielen
* SSD (Single Shot Detector): [offizielle Arbeit](https://arxiv.org/abs/1512.02325)

### Moderne Detektoren

Die Objekterkennung entwickelt sich rasant weiter, und die oben genannten Architekturen bilden die Grundlage für die heute verwendeten Verfahren:

* Die **YOLO** Familie hat sich weit über die ursprüngliche Version hinaus weiterentwickelt (YOLOv2, v3, ... sowie die gepflegten [Ultralytics-YOLO](https://docs.ultralytics.com/) Modelle). Diese Modelle sind für Echtzeitanwendungen beliebt und lassen sich mit nur wenigen Zeilen Python leicht verwenden.
* **DETR** ([Arbeit](https://arxiv.org/abs/2005.12872)) verwendet einen Transformer, um eine Menge fester Größe vorherzusagen *Menge* von Begrenzungsrahmen direkt vorherzusagen. Daher benötigt das Verfahren weder NMS noch von Hand entworfene Regionsvorschläge. Vortrainierte DETR-Modelle sind in der [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) Bibliothek verfügbar.
* Vortrainierte Faster-R-CNN-, RetinaNet-, SSD- und andere auf COCO trainierte Detektoren sind direkt in [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)verfügbar. In der Praxis beginnt man oft mit einem solchen Modell und stimmt es mithilfe eigener Daten fein ab.

## ✍️ Übungen: Objekterkennung

Setzen Sie Ihr Lernen mit den folgenden Notizbüchern fort:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – der naive kachelbasierte Ansatz und ein einfaches Regressionsmodell für Begrenzungsrahmen in Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – Implementieren Sie IoU, Non-Maximum Suppression und Average Precision von Grund auf und führen Sie einen vortrainierten Objektdetektor aus `torchvision` auf einem echten Bild.

## Fazit

In dieser Lektion haben Sie einen Schnelldurchlauf durch die verschiedenen Möglichkeiten zur Umsetzung der Objekterkennung gemacht!

## 🚀 Herausforderung

Lesen Sie diese Artikel und Notizbücher über YOLO durch und probieren Sie sie selbst aus

* [Guter Blogbeitrag](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) mit einer Beschreibung von YOLO
 * [Offizielle Website](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras-Implementierung](https://github.com/experiencor/keras-yolo2), [Schritt-für-Schritt-Notizbuch](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras-Implementierung](https://github.com/experiencor/keras-yolo2), [Schritt-für-Schritt-Notizbuch](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Wiederholung & Selbststudium

* [Objekterkennung](https://tjmachinelearning.com/lectures/1718/obj/) von Nikhil Sardana
* [Ein guter Vergleich von Objekterkennungsalgorithmen](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Überblick über Deep-Learning-Algorithmen zur Objekterkennung](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Eine schrittweise Einführung in die grundlegenden Algorithmen zur Objekterkennung](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementierung von Faster R-CNN in Python zur Objekterkennung](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Aufgabe: Objekterkennung](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->