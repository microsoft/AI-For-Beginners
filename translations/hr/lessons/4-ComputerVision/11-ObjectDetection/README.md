# Detekcija objekata

Modeli klasifikacije slika kojima smo se dosad bavili primali su sliku i davali kategorijski rezultat, primjerice klasu „broj” u problemu MNIST. Međutim, u mnogim slučajevima ne želimo samo znati prikazuje li slika objekte – želimo moći odrediti njihov točan položaj. Upravo je to svrha **detekcije objekata**.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Detekcija objekata](../../../../../translated_images/hr/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Slika s [web-mjesta YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Naivan pristup detekciji objekata

Pretpostavimo da želimo pronaći mačku na slici. Vrlo naivan pristup detekciji objekata bio bi sljedeći:

1. Podijelite sliku na više pločica
2. Pokrenite klasifikaciju slike na svakoj pločici.
3. Pločice s dovoljno visokom aktivacijom možemo smatrati onima koje sadržavaju predmetni objekt.

![Naivna detekcija objekata](../../../../../translated_images/hr/naive-detection.e7f1ba220ccd08c6.webp)

> *Slika s [bilježnice s vježbama](ObjectDetection.ipynb)*

Međutim, ovaj pristup nije nimalo idealan jer algoritmu omogućuje samo vrlo neprecizno određivanje graničnog okvira objekta. Za preciznije određivanje položaja potrebno je provesti neku vrstu **regresije** kako bi se predvidjele koordinate graničnih okvira – a za to su nam potrebni posebni skupovi podataka.

## Regresija za detekciju objekata

[Ovaj blog-članak](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) sadrži izvrstan, pristupačan uvod u detekciju oblika.

## Skupovi podataka za detekciju objekata

Za ovaj zadatak mogli biste naići na sljedeće skupove podataka:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 klasa
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 klasa, granični okviri i maske segmentacije

![COCO](../../../../../translated_images/hr/coco-examples.71bc60380fa6cceb.webp)

## Metričke vrijednosti za detekciju objekata

### Presjek kroz uniju

Dok je u klasifikaciji slika jednostavno izmjeriti uspješnost algoritma, kod detekcije objekata moramo mjeriti i ispravnost klase i preciznost predviđenog položaja graničnog okvira. Za ovo drugo koristimo takozvani **presjek kroz uniju** (IoU), koji mjeri koliko se dobro dva okvira (ili dva proizvoljna područja) preklapaju.

![IoU](../../../../../translated_images/hr/iou_equation.9a4751d40fff4e11.webp)

> *Slika 2 iz [ovog izvrsnog blog-članka o IoU-u](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Ideja je jednostavna – površinu presjeka dvaju likova podijelimo površinom njihove unije. Za dva jednaka područja IoU bi iznosio 1, a za potpuno nepovezana područja 0. U ostalim slučajevima vrijednost će biti između 0 i 1. Obično uzimamo u obzir samo granične okvire čiji je IoU veći od određene vrijednosti.

### Prosječna preciznost

Pretpostavimo da želimo izmjeriti koliko se dobro prepoznaje određena klasa objekata $C$ . Za mjerenje koristimo metriku **prosječne preciznosti** , koja se izračunava na sljedeći način:

1. Promotrimo krivulju preciznosti i odziva koja prikazuje točnost ovisno o vrijednosti praga detekcije (od 0 do 1).
2. Ovisno o pragu, otkrit ćemo više ili manje objekata na slici, uz različite vrijednosti preciznosti i odziva.
3. Krivulja će izgledati ovako:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Slika s [NeuroWorkshopa](http://github.com/shwars/NeuroWorkshop)*

Prosječna preciznost za određenu klasu $C$ jednaka je površini ispod ove krivulje. Točnije, os odziva obično se dijeli na 10 dijelova, a preciznost se prosječuje u svim tim točkama:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Preciznost}(\mbox{Odziv}={i\over10})
$$

### AP i IoU

U obzir ćemo uzimati samo detekcije čiji je IoU veći od određene vrijednosti. Primjerice, u skupu podataka PASCAL VOC obično se pretpostavlja $\mbox{prag IoU-a} = 0.5$ , dok se u skupu COCO AP mjeri za različite vrijednosti $\mbox{praga IoU-a}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Slika s [NeuroWorkshopa](http://github.com/shwars/NeuroWorkshop)*

### Srednja prosječna preciznost – mAP

Glavna metrika za detekciju objekata naziva se **srednja prosječna preciznost**, ili **mAP**. To je vrijednost prosječne preciznosti, izračunata kao prosjek preko svih klasa objekata, a ponekad i preko različitih vrijednosti $\mbox{praga IoU-a}$. Postupak izračuna metrike **mAP** detaljnije je opisan
[u ovom blog-članku](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), kao i [ovdje, uz primjere koda](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Potiskivanje nemaksimalnih vrijednosti

Detektori obično predviđaju nekoliko preklapajućih okvira za isti objekt. Kako bi se zadržao samo jedan okvir po objektu, gotovo svi detektori na kraju primjenjuju **potiskivanje nemaksimalnih vrijednosti** (NMS):

1. Razvrstajte okvire prema pouzdanosti i zadržite najbolji.
2. Odbacite sve preostale okvire koji se preklapaju sa zadržanim okvirom uz IoU veći od zadanog praga (npr. 0,5) – najvjerojatnije opisuju isti objekt.
3. Ponovite postupak s preostalim okvirima.

Zaseban prag **pouzdanosti** uklanja okvire s niskom pouzdanošću. Zajedno ta dva parametra određuju kompromis između propuštenih objekata i lažnih uzbuna. IoU, NMS i AP možete sami implementirati u [bilježnici PyTorch](ObjectDetectionPyTorch.ipynb).

## Različiti pristupi detekciji objekata

Postoje dvije široke kategorije algoritama za detekciju objekata:

* **mreže za predlaganje područja** (R-CNN, Fast R-CNN, Faster R-CNN). Glavna je ideja generirati **područja interesa** (ROI) i pokrenuti CNN nad njima u potrazi za maksimalnom aktivacijom. To je donekle slično naivnom pristupu, osim što se ROI-jevi generiraju pametnije. Jedan od glavnih nedostataka takvih metoda jest njihova sporost jer klasifikatorom CNN-a moramo mnogo puta obraditi sliku.
* **Jednoprolazne** (YOLO, SSD, RetinaNet) metode. U tim arhitekturama osmišljavamo mrežu tako da u jednom prolazu predviđa i klase i ROI-jeve.

### R-CNN: konvolucijska neuronska mreža temeljena na područjima

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) koristi [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) za generiranje hijerarhijske strukture ROI-područja, koja se zatim prosljeđuju ekstraktorima značajki CNN-a i klasifikatorima SVM radi određivanja klase objekta, a linearnoj regresiji radi određivanja *koordinata graničnog okvira* . [Službeni rad](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/hr/rcnn1.cae407020dfb1d1f.webp)

> *Slika preuzeta iz rada van de Sande i sur., ICCV’11*

![RCNN-1](../../../../../translated_images/hr/rcnn2.2d9530bb83516484.webp)

> *Slike s [ovog bloga](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Ovaj je pristup sličan algoritmu R-CNN, ali se područja određuju nakon primjene konvolucijskih slojeva.

![FRCNN](../../../../../translated_images/hr/f-rcnn.3cda6d9bb4188875.webp)

> Slika preuzeta iz [službenog rada](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Glavna je ideja ovog pristupa upotrijebiti neuronsku mrežu za predviđanje ROI-jeva – takozvanu *mrežu za predlaganje područja*. [Rad](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/hr/faster-rcnn.8d46c099b87ef30a.webp)

> Slika preuzeta iz [službenog rada](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: potpuno konvolucijska mreža temeljena na područjima

Ovaj je algoritam čak brži od Faster R-CNN-a. Glavna je ideja sljedeća:

1. Izdvajamo značajke pomoću ResNet-101
1. Značajke obrađuje **karta rezultata osjetljiva na položaj**. Svaki se objekt iz klase $C$ dijeli na $k\puta k$ područja, a mrežu učimo predviđati dijelove objekata.
1. Za svaki dio iz $k\puta k$ područja sve mreže glasaju za klase objekata, a odabire se klasa objekta s najviše glasova.

![slika r-fcn](../../../../../translated_images/hr/r-fcn.13eb88158b99a3da.webp)

> Slika preuzeta iz [službenog rada](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO je algoritam za rad u stvarnom vremenu koji obrađuje sliku u jednom prolazu. Glavna je ideja sljedeća:

 * Slika se dijeli na $S\puta S$ područja
 * Za svako područje **CNN** predviđa $n$ mogućih objekata, *koordinate graničnog okvira i* vjerojatnost *pouzdanosti*=*IoU* * .

 ![YOLO](../../../../../translated_images/hr/yolo.a2648ec82ee8bb4e.webp)

> Slika preuzeta iz [službenog rada](https://arxiv.org/abs/1506.02640)

### Ostali algoritmi

* RetinaNet: [službeni rad](https://arxiv.org/abs/1708.02002)
   - [Implementacija za PyTorch u Torchvisionu](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementacija za Keras](https://github.com/fizyr/keras-retinanet) (povijesna, nije ažurirana od ožujka 2023.)
   - [Detekcija objekata pomoću RetinaNeta](https://keras.io/examples/vision/retinanet/) u primjerima za Keras
* SSD (Single Shot Detector): [službeni rad](https://arxiv.org/abs/1512.02325)

### Suvremeni detektori

Detekcija objekata brzo se razvija, a navedene su arhitekture temelj današnjih rješenja:

* Obitelj **YOLO** nastavila se razvijati daleko izvan izvorne inačice (YOLOv2, v3, ... i održavani modeli [Ultralytics YOLO](https://docs.ultralytics.com/) modeli). Ti su modeli popularni za aplikacije u stvarnom vremenu i jednostavni za upotrebu, uz svega nekoliko redaka Pythona.
* **DETR** ([rad](https://arxiv.org/abs/2005.12872)) koristi transformer za izravno predviđanje skupa *fiksne veličine* okvira, pa mu nisu potrebni NMS ni ručno osmišljeni prijedlozi područja. Unaprijed naučeni modeli DETR dostupni su u biblioteci [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Unaprijed naučeni modeli Faster R-CNN, RetinaNet, SSD i drugi detektori trenirani na skupu COCO odmah su dostupni u paketu [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). U praksi ćete često početi s takvim modelom i dodatno ga trenirati na vlastitim podacima.

## ✍️ Vježbe: Detekcija objekata

Nastavite učiti u sljedećim bilježnicama:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – naivan pristup temeljen na pločicama i jednostavan model regresije graničnih okvira u Kerasu.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – implementirajte IoU, potiskivanje nemaksimalnih vrijednosti i prosječnu preciznost od nule te pokrenite unaprijed naučeni detektor objekata `torchvision` na stvarnoj slici.

## Zaključak

U ovoj ste lekciji na brzinu upoznali različite načine provedbe detekcije objekata!

## 🚀 Izazov

Pročitajte ove članke i bilježnice o YOLO-u. Oni su povijesni: obrađuju izvorni YOLO i YOLOv2 te upotrebljavaju kod iz razdoblja Kerasa 2 i TensorFlowa 1, koji nije ažuriran od 2023. Zato ih čitajte kako biste razumjeli ideje, a ne da biste pokretali kod. Želite li sami isprobati detektor, upotrijebite unaprijed naučene modele torchvision u bilježnici [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) ili održavane modele [Ultralytics YOLO](https://docs.ultralytics.com/models/) .

* [Dobar blog-članak](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) s opisom algoritma YOLO (2018)
 * [Službeno web-mjesto](https://pjreddie.com/darknet/yolo/)
 * YOLO: [implementacija za Keras](https://github.com/experiencor/keras-yolo2) (povijesna, posljednje ažuriranje u ožujku 2023.), [bilježnica s postupnim uputama](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * YOLO v2: [implementacija za Keras](https://github.com/experiencor/keras-yolo2) (povijesna), [bilježnica s postupnim uputama](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Ponavljanje i samostalno učenje

* [Detekcija objekata](https://tjmachinelearning.com/lectures/1718/obj/) autora Nikhila Sardane
* [Dobra usporedba algoritama za detekciju objekata](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Pregled algoritama dubokog učenja za detekciju objekata](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Uvod u osnovne algoritme za detekciju objekata, korak po korak](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementacija modela Faster R-CNN u Pythonu za detekciju objekata](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Zadatak: detekcija objekata](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->