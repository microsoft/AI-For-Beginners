# Detectarea obiectelor

Modelele de clasificare a imaginilor pe care le-am abordat până acum primeau o imagine și produceau un rezultat categorial, precum clasa „cifră” într-o problemă MNIST. Totuși, în multe cazuri nu vrem doar să știm că o imagine înfățișează obiecte, ci vrem să le putem determina locația exactă. Acesta este tocmai scopul **detectării obiectelor**.

## [Chestionar înainte de lecție](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Detectarea obiectelor](../../../../../translated_images/ro/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Imagine de pe [site-ul YOLO v2](https://pjreddie.com/darknet/yolov2/)

## O abordare naivă a detectării obiectelor

Să presupunem că vrem să găsim o pisică într-o imagine. O abordare foarte naivă a detectării obiectelor ar fi următoarea:

1. Împărțiți imaginea în mai multe dale
2. Rulați clasificarea imaginilor pentru fiecare dală.
3. Dalele care au o activare suficient de mare pot fi considerate ca incluzând obiectul respectiv.

![Detectarea naivă a obiectelor](../../../../../translated_images/ro/naive-detection.e7f1ba220ccd08c6.webp)

> *Imagine de pe [Caietul de exerciții](ObjectDetection.ipynb)*

Totuși, această abordare este departe de a fi ideală, deoarece permite algoritmului să localizeze caseta de încadrare a obiectului doar cu imprecizie. Pentru o localizare mai precisă, trebuie să folosim un anumit tip de **regresie** pentru a prezice coordonatele casetelor de încadrare — iar pentru aceasta avem nevoie de seturi de date specifice.

## Regresia pentru detectarea obiectelor

[Această postare de blog](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) oferă o introducere excelentă și accesibilă în detectarea formelor.

## Seturi de date pentru detectarea obiectelor

Pentru această sarcină, este posibil să întâlniți următoarele seturi de date:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 de clase
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 de clase, casete de încadrare și măști de segmentare

![COCO](../../../../../translated_images/ro/coco-examples.71bc60380fa6cceb.webp)

## Metrici pentru detectarea obiectelor

### Intersecția peste reuniune

În timp ce pentru clasificarea imaginilor este ușor să măsurăm cât de bine funcționează algoritmul, pentru detectarea obiectelor trebuie să măsurăm atât corectitudinea clasei, cât și precizia locației deduse pentru caseta de încadrare. Pentru aceasta din urmă, folosim așa-numita **intersecție peste reuniune** (IoU), care măsoară cât de bine se suprapun două casete (sau două regiuni oarecare) .

![IoU](../../../../../translated_images/ro/iou_equation.9a4751d40fff4e11.webp)

> *Figura 2 din [această postare excelentă de blog despre IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Ideea este simplă: împărțim aria intersecției dintre două forme la aria reuniunii lor. Pentru două regiuni identice, IoU ar fi 1, în timp ce pentru regiuni complet disjuncte ar fi 0. În celelalte cazuri, valoarea variază între 0 și 1. De obicei, luăm în considerare doar casetele de încadrare pentru care IoU depășește o anumită valoare.

### Precizia medie

Să presupunem că vrem să măsurăm cât de bine este recunoscută o anumită clasă de obiecte $C$ . Pentru a o măsura, folosim metrici de **precizie medie** , care se calculează astfel:

1. Luați în considerare curba precizie-revocare, care arată precizia în funcție de valoarea pragului de detecție (de la 0 la 1).
2. În funcție de prag, vor fi detectate mai multe sau mai puține obiecte în imagine și vom obține valori diferite pentru precizie și revocare.
3. Curba va arăta astfel:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Imagine de pe [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Precizia medie pentru o anumită clasă $C$ este aria de sub această curbă. Mai exact, axa revocării este de obicei împărțită în 10 segmente, iar precizia este calculată ca medie în toate aceste puncte:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precizie}(\mbox{Revocare}={i\over10})
$$

### AP și IoU

Vom lua în considerare doar detecțiile pentru care IoU depășește o anumită valoare. De exemplu, în setul de date PASCAL VOC se presupune de obicei că $\mbox{Pragul IoU} = 0.5$ în timp ce în COCO, AP se măsoară pentru diferite valori ale $\mbox{Pragul IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Imagine de pe [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Precizia medie mean - mAP

Principala metrică pentru detectarea obiectelor se numește **precizie medie mean**, sau **mAP**. Aceasta este valoarea Preciziei medii calculată ca medie pentru toate clasele de obiecte și, uneori, și pentru $\mbox{Pragul IoU}$. Mai detaliat, procesul de calculare a **mAP** este descris
[în această postare de blog](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), precum și [aici, cu exemple de cod](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Suprimarea non-maximelor

De obicei, detectoarele prezic mai multe casete suprapuse pentru același obiect. Pentru a păstra o singură casetă pentru fiecare obiect, aproape toate detectoarele încheie procesarea cu **suprimarea non-maximelor** (NMS):

1. Sortați casetele după scorul de încredere și păstrați-o pe cea mai bună.
2. Eliminați toate casetele rămase care se suprapun cu caseta păstrată având un IoU peste un prag (de exemplu, 0.5) - cel mai probabil, ele descriu același obiect.
3. Repetați pentru casetele rămase.

Un prag separat de **scor** elimină casetele cu încredere scăzută. Împreună, acești doi parametri controlează compromisul dintre obiectele omise și alarmele false. Puteți implementa singuri IoU, NMS și AP în [caietul PyTorch](ObjectDetectionPyTorch.ipynb).

## Diferite abordări pentru detectarea obiectelor

Există două clase generale de algoritmi pentru detectarea obiectelor:

* **Rețele de propuneri de regiuni** (R-CNN, Fast R-CNN, Faster R-CNN). Ideea principală este să generăm **regiuni de interes** (ROI) și să rulăm CNN pe acestea, căutând activarea maximă. Abordarea este oarecum similară celei naive, cu excepția faptului că ROI-urile sunt generate mai inteligent. Unul dintre principalele dezavantaje ale acestor metode este viteza redusă, deoarece trebuie să facem multe treceri ale clasificatorului CNN peste imagine.
* **Metodele cu o singură trecere** (YOLO, SSD, RetinaNet) . În aceste arhitecturi, proiectăm rețeaua astfel încât să prezică atât clasele, cât și ROI-urile într-o singură trecere.

### R-CNN: CNN bazat pe regiuni

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) folosește [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) pentru a genera o structură ierarhică de regiuni ROI, care sunt apoi trecute prin extractoare de caracteristici CNN și clasificatoare SVM pentru a determina clasa obiectului, precum și prin regresie liniară pentru a determina coordonatele *casetei de încadrare* . [Lucrarea oficială](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/ro/rcnn1.cae407020dfb1d1f.webp)

> *Imagine din van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/ro/rcnn2.2d9530bb83516484.webp)

> *Imagini de pe [acest blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Această abordare este similară cu R-CNN, dar regiunile sunt definite după aplicarea straturilor convoluționale.

![FRCNN](../../../../../translated_images/ro/f-rcnn.3cda6d9bb4188875.webp)

> Imagine din [lucrarea oficială](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Ideea principală a acestei abordări este folosirea unei rețele neuronale pentru a prezice ROI-uri — așa-numita *rețea de propuneri de regiuni*. [Lucrare](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/ro/faster-rcnn.8d46c099b87ef30a.webp)

> Imagine din [lucrarea oficială](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Rețea complet convoluțională bazată pe regiuni

Acest algoritm este chiar mai rapid decât Faster R-CNN. Ideea principală este următoarea:

1. Extrag caracteristici folosind ResNet-101
1. Caracteristicile sunt procesate de **harta de scoruri sensibilă la poziție**. Fiecare obiect din cele $C$ clase este împărțit în $k\pe k$ regiuni și antrenăm rețeaua să prezică părți ale obiectelor.
1. Pentru fiecare parte din cele $k\pe k$ regiuni, toate rețelele votează pentru clasele de obiecte, iar clasa cu cele mai multe voturi este selectată.

![imagine R-FCN](../../../../../translated_images/ro/r-fcn.13eb88158b99a3da.webp)

> Imagine din [lucrarea oficială](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO este un algoritm în timp real, cu o singură trecere. Ideea principală este următoarea:

 * Imaginea este împărțită în $S\pe S$ regiuni
 * Pentru fiecare regiune, **CNN** prezice $n$ obiecte posibile, *coordonatele casetei de încadrare și* coordonatele casetei de încadrare și *probabilitatea de*=*încredere* * IoU.

 ![YOLO](../../../../../translated_images/ro/yolo.a2648ec82ee8bb4e.webp)

> Imagine din [lucrarea oficială](https://arxiv.org/abs/1506.02640)

### Alți algoritmi

* RetinaNet: [lucrarea oficială](https://arxiv.org/abs/1708.02002)
   - [Implementare PyTorch în Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementare Keras](https://github.com/fizyr/keras-retinanet)
   - [Detectarea obiectelor cu RetinaNet](https://keras.io/examples/vision/retinanet/) în exemplele Keras
* SSD (Single Shot Detector): [lucrarea oficială](https://arxiv.org/abs/1512.02325)

### Detectoare moderne

Detectarea obiectelor este un domeniu în continuă evoluție, iar arhitecturile de mai sus stau la baza metodelor folosite în prezent:

* Familia **YOLO** a continuat să evolueze mult dincolo de versiunea originală (YOLOv2, v3, ... și modelele întreținute [Ultralytics YOLO](https://docs.ultralytics.com/) modele). Aceste modele sunt populare pentru aplicațiile în timp real și sunt ușor de utilizat, necesitând doar câteva linii de Python.
* **DETR** ([lucrarea](https://arxiv.org/abs/2005.12872)) folosește un transformer pentru a prezice direct un *set* cu un număr fix de casete, așa că nu are nevoie de NMS sau de propuneri de regiuni proiectate manual. Modelele DETR preantrenate sunt disponibile în biblioteca [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Faster R-CNN, RetinaNet, SSD și alte detectoare preantrenate pe COCO sunt disponibile direct în [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). În practică, veți începe adesea cu un astfel de model și îl veți ajusta fin folosind propriile date.

## ✍️ Exerciții: detectarea obiectelor

Continuați să învățați folosind următoarele caiete:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - abordarea naivă bazată pe dale și un model simplu de regresie a casetelor de încadrare în Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - implementați de la zero IoU, suprimarea non-maximelor și Precizia medie și rulați un detector de obiecte preantrenat `torchvision` pe o imagine reală.

## Concluzie

În această lecție ați făcut un tur rapid al diferitelor moduri în care poate fi realizată detectarea obiectelor!

## 🚀 Provocare

Citiți aceste articole și caiete despre YOLO și încercați-le pe cont propriu

* [Postare bună pe blog](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) care descrie YOLO
 * [Site oficial](https://pjreddie.com/darknet/yolo/)
 * Yolo: [implementare Keras](https://github.com/experiencor/keras-yolo2), [caiet explicativ, pas cu pas](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [implementare Keras](https://github.com/experiencor/keras-yolo2), [caiet explicativ, pas cu pas](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Chestionar după lecție](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Recapitulare și studiu individual

* [Detectarea obiectelor](https://tjmachinelearning.com/lectures/1718/obj/) de Nikhil Sardana
* [O comparație bună între algoritmii de detectare a obiectelor](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Prezentare generală a algoritmilor de deep learning pentru detectarea obiectelor](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [O introducere pas cu pas în algoritmii de bază pentru detectarea obiectelor](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementarea Faster R-CNN în Python pentru detectarea obiectelor](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Temă: detectarea obiectelor](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->