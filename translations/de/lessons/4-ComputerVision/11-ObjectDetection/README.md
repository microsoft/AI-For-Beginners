# Objekterkennung

Die bisher behandelten Bildklassifizierungsmodelle nahmen ein Bild entgegen und gaben ein kategoriales Ergebnis aus, etwa die Klasse „Zahl“ bei einem MNIST-Problem. In vielen Fällen möchten wir jedoch nicht nur wissen, dass ein Bild Objekte zeigt – wir möchten auch deren genaue Position bestimmen können. Genau darum geht es bei der **Objekterkennung**.

## [Quiz vor der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Objekterkennung](../../../../../translated_images/de/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Bild von [YOLO-v2-Website](https://pjreddie.com/darknet/yolov2/)

## Ein naiver Ansatz zur Objekterkennung

Angenommen, wir wollten eine Katze in einem Bild finden. Ein sehr naiver Ansatz zur Objekterkennung wäre folgender:

1. Das Bild in mehrere Kacheln aufteilen
2. Auf jeder Kachel eine Bildklassifizierung durchführen.
3. Kacheln, die eine ausreichend hohe Aktivierung ergeben, können als solche betrachtet werden, die das betreffende Objekt enthalten.

![Naive Objekterkennung](../../../../../translated_images/de/naive-detection.e7f1ba220ccd08c6.webp)

> *Bild aus [Übungsnotizbuch](ObjectDetection.ipynb)*

Dieser Ansatz ist jedoch alles andere als ideal, da der Algorithmus damit die Begrenzungsbox des Objekts nur sehr ungenau bestimmen kann. Für eine genauere Position müssen wir eine Art **Regression** verwenden, um die Koordinaten der Begrenzungsboxen vorherzusagen – und dafür benötigen wir spezielle Datensätze.

## Regression für die Objekterkennung

[Dieser Blogbeitrag](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) bietet eine anschauliche Einführung in die Erkennung von Formen.

## Datensätze für die Objekterkennung

Für diese Aufgabe könnten Ihnen die folgenden Datensätze begegnen:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 Klassen
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 Klassen, Begrenzungsboxen und Segmentierungsmasken

![COCO](../../../../../translated_images/de/coco-examples.71bc60380fa6cceb.webp)

## Metriken für die Objekterkennung

### Intersection over Union

Bei der Bildklassifizierung lässt sich die Leistung des Algorithmus leicht messen. Bei der Objekterkennung müssen wir sowohl die Korrektheit der Klasse als auch die Genauigkeit der vorhergesagten Position der Begrenzungsbox messen. Für Letzteres verwenden wir das sogenannte **Intersection over Union** (IoU), das misst, wie stark sich zwei Boxen (oder zwei beliebige Flächen) überlappen.

![IoU](../../../../../translated_images/de/iou_equation.9a4751d40fff4e11.webp)

> *Abbildung 2 aus [diesem ausgezeichneten Blogbeitrag über IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Die Idee ist einfach: Wir teilen die Schnittfläche zweier Figuren durch ihre Vereinigungsfläche. Bei zwei identischen Flächen beträgt die IoU 1, bei vollständig disjunkten Flächen 0. Andernfalls liegt sie zwischen 0 und 1. In der Regel berücksichtigen wir nur Begrenzungsboxen, deren IoU über einem bestimmten Wert liegt.

### Average Precision

Angenommen, wir möchten messen, wie gut eine bestimmte Objektklasse $C$ erkannt wird. Dazu verwenden wir die Metrik **Average Precision** , die wie folgt berechnet wird:

1. Betrachten Sie die Precision-Recall-Kurve, die die Genauigkeit in Abhängigkeit von einem Schwellenwert für die Erkennung zeigt (zwischen 0 und 1).
2. Je nach Schwellenwert werden mehr oder weniger Objekte im Bild erkannt und es ergeben sich unterschiedliche Werte für Precision und Recall.
3. Die Kurve sieht folgendermaßen aus:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Bild aus [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Die durchschnittliche Precision für eine bestimmte Klasse $C$ ist die Fläche unter dieser Kurve. Genauer gesagt wird die Recall-Achse üblicherweise in 10 Abschnitte unterteilt und die Precision über alle diese Punkte gemittelt:

$$
AP = {1\über11}\Summe_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\über10})
$$

### AP und IoU

Wir berücksichtigen nur Erkennungen, deren IoU über einem bestimmten Wert liegt. Im PASCAL-VOC-Datensatz wird beispielsweise üblicherweise $\mbox{IoU-Schwellenwert} = 0.5$ angenommen, während bei COCO die AP für verschiedene Werte des $\mbox{IoU-Schwellenwerts}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Bild aus [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Mean Average Precision – mAP

Die wichtigste Metrik für die Objekterkennung heißt **Mean Average Precision**, oder **mAP**. Sie ist der Durchschnitt der Average Precision über alle Objektklassen und manchmal auch über verschiedene $\mbox{IoU-Schwellenwerte}$. Die Berechnung der **mAP** wird ausführlicher beschrieben
[in diesem Blogbeitrag](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)und auch [hier mit Codebeispielen](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Non-Maximum Suppression

Detektoren sagen für dasselbe Objekt üblicherweise mehrere überlappende Boxen voraus. Um nur eine Box pro Objekt beizubehalten, wenden fast alle Detektoren abschließend **Non-Maximum Suppression** (NMS):

1. Sortieren Sie die Boxen nach dem Konfidenzwert und behalten Sie die beste bei.
2. Verwerfen Sie alle übrigen Boxen, die sich mit der beibehaltenen Box mit einer IoU oberhalb eines Schwellenwerts überlappen (z. B. 0,5) – sie beschreiben höchstwahrscheinlich dasselbe Objekt.
3. Wiederholen Sie den Vorgang mit den verbleibenden Boxen.

Ein separater **Konfidenzschwellenwert** entfernt Boxen mit geringer Konfidenz. Zusammen steuern diese beiden Parameter den Kompromiss zwischen übersehenen Objekten und Fehlalarmen. IoU, NMS und AP können Sie im [PyTorch-Notizbuch](ObjectDetectionPyTorch.ipynb).

## Verschiedene Ansätze zur Objekterkennung

Es gibt zwei große Klassen von Algorithmen zur Objekterkennung:

* **Region Proposal Networks** (R-CNN, Fast R-CNN, Faster R-CNN). Die Grundidee besteht darin, **Interessensregionen** (ROI) zu erzeugen und ein CNN darauf anzuwenden, um nach maximaler Aktivierung zu suchen. Das ähnelt ein wenig dem naiven Ansatz, mit dem Unterschied, dass die ROIs auf intelligentere Weise erzeugt werden. Einer der größten Nachteile solcher Methoden ist ihre Langsamkeit, da das CNN-Klassifizierungsmodell viele Durchläufe über das Bild machen muss.
* **Einstufige** (YOLO, SSD, RetinaNet) Verfahren. Bei diesen Architekturen wird das Netzwerk so konzipiert, dass es Klassen und ROIs in einem einzigen Durchlauf vorhersagt.

### R-CNN: Region-Based CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) verwendet [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) zur Erzeugung einer hierarchischen Struktur von ROI-Bereichen. Diese werden anschließend durch CNN-Merkmalsextraktoren und SVM-Klassifizierer geleitet, um die Objektklasse zu bestimmen, und durch lineare Regression, um die Koordinaten der *Begrenzungsbox* zu ermitteln. [Offizielle Veröffentlichung](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/de/rcnn1.cae407020dfb1d1f.webp)

> *Bild aus van de Sande et al., ICCV’11*

![RCNN-1](../../../../../translated_images/de/rcnn2.2d9530bb83516484.webp)

> *Bilder aus [diesem Blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Dieser Ansatz ähnelt R-CNN, aber die Bereiche werden erst nach der Anwendung der Faltungsschichten definiert.

![FRCNN](../../../../../translated_images/de/f-rcnn.3cda6d9bb4188875.webp)

> Bild aus [der offiziellen Veröffentlichung](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Die Grundidee dieses Ansatzes besteht darin, ein neuronales Netzwerk zur Vorhersage von ROIs zu verwenden – das sogenannte *Region Proposal Network*. [Veröffentlichung](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/de/faster-rcnn.8d46c099b87ef30a.webp)

> Bild aus [der offiziellen Veröffentlichung](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Region-Based Fully Convolutional Network

Dieser Algorithmus ist noch schneller als Faster R-CNN. Die Grundidee ist folgende:

1. Wir extrahieren Merkmale mit ResNet-101
1. Die Merkmale werden durch **Positionssensitive Score-Maps**. Jedes Objekt aus den $C$ Klassen wird in $k\mal k$ Bereiche unterteilt, und wir trainieren das Modell darauf, Objektteile vorherzusagen.
1. Für jeden Teil aus den $k\mal k$ Bereichen stimmen alle Netzwerke für Objektklassen ab, und die Objektklasse mit den meisten Stimmen wird ausgewählt.

![R-FCN-Abbildung](../../../../../translated_images/de/r-fcn.13eb88158b99a3da.webp)

> Bild aus der [offiziellen Veröffentlichung](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO ist ein Echtzeitalgorithmus mit einem einzigen Durchlauf. Die Grundidee ist folgende:

 * Das Bild wird in $S\mal S$ Bereiche unterteilt
 * Für jeden Bereich **sagt das CNN** voraus: $n$ mögliche Objekte, *die Koordinaten der Begrenzungsbox* und die *Konfidenz*=*wahrscheinlichkeit* * IoU.

 ![YOLO](../../../../../translated_images/de/yolo.a2648ec82ee8bb4e.webp)

> Bild aus der [offiziellen Veröffentlichung](https://arxiv.org/abs/1506.02640)

### Weitere Algorithmen

* RetinaNet: [offizielle Veröffentlichung](https://arxiv.org/abs/1708.02002)
   - [PyTorch-Implementierung in Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras-Implementierung](https://github.com/fizyr/keras-retinanet) (historisch, seit März 2023 nicht mehr aktualisiert)
   - [Objekterkennung mit RetinaNet](https://keras.io/examples/vision/retinanet/) in den Keras-Beispielen
* SSD (Single Shot Detector): [offizielle Veröffentlichung](https://arxiv.org/abs/1512.02325)

### Moderne Detektoren

Die Objekterkennung ist ein sich schnell entwickelndes Gebiet, und die oben genannten Architekturen bilden die Grundlage für die heute verwendeten Verfahren:

* Die **YOLO-** Familie hat sich weit über die ursprüngliche Version hinaus weiterentwickelt (YOLOv2, v3 usw. sowie die gepflegten [Ultralytics-YOLO-](https://docs.ultralytics.com/) Modelle). Diese Modelle sind bei Echtzeitanwendungen beliebt und lassen sich mit nur wenigen Zeilen Python-Code einfach verwenden.
* **DETR** ([Veröffentlichung](https://arxiv.org/abs/2005.12872)) verwendet einen Transformer, um eine Menge fester Größe *Menge* von Boxen direkt vorherzusagen. Daher benötigt es weder NMS noch von Hand entworfene Regionsvorschläge. Vortrainierte DETR-Modelle sind in der Bibliothek [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) verfügbar.
* Vortrainierte Faster-R-CNN-, RetinaNet-, SSD- und andere auf COCO trainierte Detektoren sind sofort einsatzbereit in [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)verfügbar. In der Praxis beginnt man häufig mit einem solchen Modell und passt es an die eigenen Daten an.

## ✍️ Übungen: Objekterkennung

Setzen Sie Ihr Lernen in den folgenden Notizbüchern fort:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – der naive kachelbasierte Ansatz und ein einfaches Modell für die Regression von Begrenzungsboxen in Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – IoU, Non-Maximum Suppression und Average Precision von Grund auf implementieren und einen vortrainierten Objektdetektor `torchvision` auf einem echten Bild ausführen.

## Fazit

In dieser Lektion haben Sie einen rasanten Überblick über die verschiedenen Möglichkeiten zur Objekterkennung erhalten!

## 🚀 Herausforderung

Lesen Sie diese Artikel und Notizbücher über YOLO. Sie sind historisch: Sie behandeln das ursprüngliche YOLO und YOLOv2 und verwenden Code aus der Ära von Keras 2 und TensorFlow 1, der seit 2023 nicht mehr aktualisiert wurde. Lesen Sie sie daher, um die Ideen zu verstehen, und nicht, um den Code auszuführen. Wenn Sie selbst einen Detektor ausprobieren möchten, verwenden Sie die vortrainierten torchvision-Modelle in [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) oder die gepflegten [Ultralytics-YOLO-](https://docs.ultralytics.com/models/) Modelle.

* [Guter Blogbeitrag](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) mit einer Beschreibung von YOLO (2018)
 * [Offizielle Website](https://pjreddie.com/darknet/yolo/)
 * YOLO: [Keras-Implementierung](https://github.com/experiencor/keras-yolo2) (historisch, zuletzt im März 2023 aktualisiert), [Schritt-für-Schritt-Notizbuch](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * YOLO v2: [Keras-Implementierung](https://github.com/experiencor/keras-yolo2) (historisch), [Schritt-für-Schritt-Notizbuch](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz nach der Lektion](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Wiederholung und Selbststudium

* [Objekterkennung](https://tjmachinelearning.com/lectures/1718/obj/) von Nikhil Sardana
* [Ein guter Vergleich von Algorithmen zur Objekterkennung](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Überblick über Deep-Learning-Algorithmen zur Objekterkennung](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Eine schrittweise Einführung in die grundlegenden Algorithmen zur Objekterkennung](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementierung von Faster R-CNN in Python zur Objekterkennung](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Aufgabe: Objekterkennung](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->