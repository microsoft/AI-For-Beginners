# Detectarea obiectelor

Modelele de clasificare a imaginilor pe care le-am abordat până acum primeau o imagine și produceau un rezultat categorial, cum ar fi clasa „număr” într-o problemă MNIST. Totuși, în multe cazuri nu vrem doar să știm că o imagine înfățișează obiecte — vrem să le putem determina poziția exactă. Acesta este scopul **detectării obiectelor**.

## [Test înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Detectarea obiectelor](../../../../../translated_images/ro/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Imagine de pe [site-ul YOLO v2](https://pjreddie.com/darknet/yolov2/)

## O abordare naivă pentru detectarea obiectelor

Să presupunem că am vrea să găsim o pisică într-o imagine. O abordare foarte naivă pentru detectarea obiectelor ar fi următoarea:

1. Împărțim imaginea în mai multe dale
2. Aplicăm clasificarea imaginilor fiecărei dale.
3. Dalele care au o activare suficient de mare pot fi considerate ca incluzând obiectul căutat.

![Detectarea naivă a obiectelor](../../../../../translated_images/ro/naive-detection.e7f1ba220ccd08c6.webp)

> *Imagine de pe [Caietul de exerciții](ObjectDetection.ipynb)*

Totuși, această abordare este departe de a fi ideală, deoarece permite algoritmului să localizeze caseta de încadrare a obiectului doar cu o precizie foarte redusă. Pentru o localizare mai precisă, trebuie să folosim un anumit tip de **regresie** pentru a prezice coordonatele casetelor de încadrare — iar pentru asta avem nevoie de seturi de date specifice.

## Regresie pentru detectarea obiectelor

[Această postare de pe blog](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) oferă o introducere clară și accesibilă în detectarea formelor.

## Seturi de date pentru detectarea obiectelor

Pentru această sarcină, puteți întâlni următoarele seturi de date:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) — 20 de clase
* [COCO](http://cocodataset.org/#home) — Common Objects in Context. 80 de clase, casete de încadrare și măști de segmentare

![COCO](../../../../../translated_images/ro/coco-examples.71bc60380fa6cceb.webp)

## Metrici pentru detectarea obiectelor

### Intersecție peste reuniune

În cazul clasificării imaginilor, este ușor să măsurăm cât de bine funcționează algoritmul. Pentru detectarea obiectelor, trebuie să măsurăm atât corectitudinea clasei, cât și precizia poziției estimate a casetei de încadrare. Pentru aceasta din urmă, folosim metrica numită **Intersecție peste reuniune** (IoU), care măsoară cât de bine se suprapun două casete (sau două regiuni arbitrare) .

![IoU](../../../../../translated_images/ro/iou_equation.9a4751d40fff4e11.webp)

> *Figura 2 din [această excelentă postare de blog despre IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Ideea este simplă: împărțim aria intersecției dintre două forme la aria reuniunii lor. Pentru două regiuni identice, IoU ar fi 1, iar pentru regiuni complet disjuncte ar fi 0. În celelalte cazuri, valoarea variază între 0 și 1. De obicei, luăm în considerare doar casetele de încadrare pentru care IoU depășește o anumită valoare.

### Precizia medie

Să presupunem că vrem să măsurăm cât de bine este recunoscută o anumită clasă de obiecte $C$ . Pentru a măsura acest lucru, folosim metricile de **Precizie medie** , calculate după cum urmează:

1. Curba Precizie-Reamintire arată acuratețea în funcție de valoarea pragului de detecție (de la 0 la 1).
2. În funcție de prag, vom detecta mai multe sau mai puține obiecte în imagine și vom obține valori diferite pentru precizie și reamintire.
3. Curba va arăta astfel:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Imagine de pe [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Precizia medie pentru o anumită clasă $C$ este aria de sub această curbă. Mai exact, axa Reamintire este de obicei împărțită în 10 părți, iar Precizia se calculează ca medie pentru toate aceste puncte:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP și IoU

Vom lua în considerare doar detecțiile pentru care IoU depășește o anumită valoare. De exemplu, în setul de date PASCAL VOC, de obicei se presupune că $\mbox{IoU Threshold} = 0.5$ , în timp ce în COCO, AP se măsoară pentru diferite valori ale $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Imagine de pe [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Precizia medie calculată ca medie — mAP

Principala metrică pentru detectarea obiectelor se numește **Precizie medie calculată ca medie**, sau **mAP**. Aceasta este valoarea Preciziei medii, calculată ca medie pentru toate clasele de obiecte și, uneori, și pentru $\mbox{IoU Threshold}$. Mai detaliat, procesul de calculare a valorii **mAP** este descris
[în această postare de pe blog](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), precum și [aici, cu exemple de cod](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Suprimarea non-maximelor

De obicei, detectoarele prezic mai multe casete suprapuse pentru același obiect. Pentru a păstra o singură casetă pentru fiecare obiect, aproape toate detectoarele încheie procesul cu **suprimarea non-maximelor** (NMS):

1. Sortăm casetele după scorul de încredere și o păstrăm pe cea mai bună.
2. Eliminăm toate casetele rămase care se suprapun cu caseta păstrată, având un IoU peste un prag (de exemplu, 0.5) — cel mai probabil descriu același obiect.
3. Repetăm procesul pentru casetele rămase.

Un **prag al scorului** separat elimină casetele cu încredere scăzută. Împreună, acești doi parametri controlează compromisul dintre obiectele nedetectate și alarmele false. Puteți implementa pe cont propriu IoU, NMS și AP în [caietul PyTorch](ObjectDetectionPyTorch.ipynb).

## Diferite abordări pentru detectarea obiectelor

Există două categorii generale de algoritmi pentru detectarea obiectelor:

* **Rețele de propuneri de regiuni** (R-CNN, Fast R-CNN, Faster R-CNN). Ideea principală este să generăm **regiuni de interes** (ROI) și să aplicăm CNN asupra lor, căutând activarea maximă. Este oarecum similar cu abordarea naivă, cu excepția faptului că ROI-urile sunt generate într-un mod mai inteligent. Unul dintre principalele dezavantaje ale acestor metode este viteza redusă, deoarece trebuie să aplicăm clasificatorul CNN asupra imaginii de multe ori.
* **Metode într-o singură trecere** (YOLO, SSD, RetinaNet) . În aceste arhitecturi, proiectăm rețeaua astfel încât să prezică atât clasele, cât și ROI-urile într-o singură trecere.

### R-CNN: CNN bazat pe regiuni

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) folosește [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) pentru a genera o structură ierarhică de regiuni ROI, care sunt apoi trecute prin extractoare de caracteristici CNN și clasificatoare SVM pentru a determina clasa obiectului, precum și prin regresie liniară pentru a determina coordonatele *casetei de încadrare* . [Lucrarea oficială](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/ro/rcnn1.cae407020dfb1d1f.webp)

> *Imagine din van de Sande et al., ICCV’11*

![RCNN-1](../../../../../translated_images/ro/rcnn2.2d9530bb83516484.webp)

> *Imagini de pe [acest blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN — Fast R-CNN

Această abordare este similară cu R-CNN, dar regiunile sunt definite după aplicarea straturilor convoluționale.

![FRCNN](../../../../../translated_images/ro/f-rcnn.3cda6d9bb4188875.webp)

> Imagine din [lucrarea oficială](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Ideea principală a acestei abordări este să folosim o rețea neuronală pentru a prezice ROI-urile — așa-numita *Rețea de propuneri de regiuni*. [Lucrare](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/ro/faster-rcnn.8d46c099b87ef30a.webp)

> Imagine din [lucrarea oficială](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Rețea complet convoluțională bazată pe regiuni

Acest algoritm este chiar mai rapid decât Faster R-CNN. Ideea principală este următoarea:

1. Extragem caracteristici folosind ResNet-101
1. Caracteristicile sunt procesate de **Harta scorurilor sensibilă la poziție**. Fiecare obiect din $C$ clase este împărțit în $k\ori k$ regiuni și antrenăm rețeaua să prezică părți ale obiectelor.
1. Pentru fiecare parte din $k\ori k$ regiuni, toate rețelele votează pentru clasele obiectelor, iar clasa obiectului cu cele mai multe voturi este selectată.

![imagine R-FCN](../../../../../translated_images/ro/r-fcn.13eb88158b99a3da.webp)

> Imagine din [lucrarea oficială](https://arxiv.org/abs/1605.06409)

### YOLO — You Only Look Once

YOLO este un algoritm în timp real, cu o singură trecere. Ideea principală este următoarea:

 * Imaginea este împărțită în $S\ori S$ regiuni
 * Pentru fiecare regiune, **CNN** prezice $n$ obiecte posibile, *coordonatele casetei de încadrare și* probabilitatea de *încredere*=*a* * IoU.

 ![YOLO](../../../../../translated_images/ro/yolo.a2648ec82ee8bb4e.webp)

> Imagine din [lucrarea oficială](https://arxiv.org/abs/1506.02640)

### Alți algoritmi

* RetinaNet: [lucrarea oficială](https://arxiv.org/abs/1708.02002)
   - [Implementare PyTorch în Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementare Keras](https://github.com/fizyr/keras-retinanet) (istorică, neactualizată din martie 2023)
   - [Detectarea obiectelor cu RetinaNet](https://keras.io/examples/vision/retinanet/) în Keras Samples
* SSD (detector cu o singură trecere): [lucrarea oficială](https://arxiv.org/abs/1512.02325)

### Detectoare moderne

Detectarea obiectelor este un domeniu în continuă evoluție, iar arhitecturile de mai sus stau la baza metodelor folosite în prezent:

* Familia **YOLO** a continuat să evolueze mult dincolo de versiunea originală (YOLOv2, v3, ... și modelele întreținute [Ultralytics YOLO](https://docs.ultralytics.com/) modele). Aceste modele sunt populare pentru aplicațiile în timp real și sunt ușor de folosit, necesitând doar câteva linii de cod Python.
* **DETR** ([lucrare](https://arxiv.org/abs/2005.12872)) folosește un transformer pentru a prezice direct un *set* de casete cu dimensiune fixă, așa că nu are nevoie de NMS sau de propuneri de regiuni proiectate manual. Modelele DETR preantrenate sunt disponibile în biblioteca [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Modelele Faster R-CNN, RetinaNet, SSD și alte detectoare preantrenate pe COCO sunt disponibile imediat în [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). În practică, veți începe adesea cu un astfel de model și îl veți ajusta fin folosind propriile date.

## ✍️ Exerciții: Detectarea obiectelor

Continuați să învățați folosind următoarele caiete:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) — abordarea naivă bazată pe dale și un model simplu de regresie a casetelor de încadrare în Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) — implementarea de la zero a IoU, a suprimării non-maximelor și a Preciziei medii și rularea unui detector de obiecte preantrenat `torchvision` pe o imagine reală.

## Concluzie

În această lecție ați parcurs în mare viteză diferitele moduri în care se poate realiza detectarea obiectelor!

## 🚀 Provocare

Citiți aceste articole și caiete despre YOLO. Sunt materiale istorice: prezintă YOLO original și YOLOv2 și folosesc cod din perioada Keras 2 și TensorFlow 1, care nu a mai fost actualizat din 2023. Citiți-le pentru a înțelege ideile, nu pentru a le rula. Pentru a încerca un detector, folosiți modelele torchvision preantrenate din [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) sau modelele întreținute [Ultralytics YOLO](https://docs.ultralytics.com/models/) .

* [O postare bună pe blog](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) care descrie YOLO (2018)
 * [Site-ul oficial](https://pjreddie.com/darknet/yolo/)
 * Yolo: [implementare Keras](https://github.com/experiencor/keras-yolo2) (istorică, actualizată ultima dată în martie 2023), [caiet explicativ, pas cu pas](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [implementare Keras](https://github.com/experiencor/keras-yolo2) (istorică), [caiet explicativ, pas cu pas](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Test după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Recapitulare și studiu individual

* [Detectarea obiectelor](https://tjmachinelearning.com/lectures/1718/obj/) de Nikhil Sardana
* [O comparație bună între algoritmii de detectare a obiectelor](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Recenzia algoritmilor de Deep Learning pentru detectarea obiectelor](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [O introducere pas cu pas în algoritmii de bază pentru detectarea obiectelor](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementarea Faster R-CNN în Python pentru detectarea obiectelor](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Temă: Detectarea obiectelor](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->