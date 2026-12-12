# Detekcija objekata

Modeli za klasifikaciju slika kojima smo se dosad bavili uzimali su sliku i davali kategorički rezultat, kao što je klasa „broj” u problemu MNIST. Međutim, u mnogim slučajevima ne želimo samo znati da slika prikazuje objekte – želimo moći odrediti njihovu točnu lokaciju. Upravo je to svrha **detekcije objekata**.

## [Kviz prije predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Detekcija objekata](../../../../../translated_images/hr/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Slika s [web-stranice YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Naivan pristup detekciji objekata

Pretpostavimo da na slici želimo pronaći mačku. Vrlo naivan pristup detekciji objekata bio bi sljedeći:

1. Podijeliti sliku na više pločica
2. Pokrenuti klasifikaciju slika na svakoj pločici.
3. Za pločice čija je aktivacija dovoljno velika može se smatrati da sadrže traženi objekt.

![Naivna detekcija objekata](../../../../../translated_images/hr/naive-detection.e7f1ba220ccd08c6.webp)

> *Slika s [bilježnice za vježbu](ObjectDetection.ipynb)*

Međutim, ovaj pristup nije ni približno idealan jer algoritmu omogućuje samo vrlo neprecizno lociranje graničnog okvira objekta. Za preciznije određivanje lokacije potrebno je pokrenuti neku vrstu **regresije** za predviđanje koordinata graničnih okvira – a za to su nam potrebni posebni skupovi podataka.

## Regresija za detekciju objekata

[Ovaj članak na blogu](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) sadrži izvrstan i pristupačan uvod u detekciju oblika.

## Skupovi podataka za detekciju objekata

Za ovaj zadatak mogli biste naići na sljedeće skupove podataka:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 klasa
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 klasa, granični okviri i maske segmentacije

![COCO](../../../../../translated_images/hr/coco-examples.71bc60380fa6cceb.webp)

## Metričke vrijednosti za detekciju objekata

### Omjer presjeka i unije

Dok je za klasifikaciju slika lako izmjeriti koliko algoritam dobro radi, za detekciju objekata potrebno je izmjeriti i ispravnost klase i preciznost predviđene lokacije graničnog okvira. Za ovo potonje koristimo takozvani **omjer presjeka i unije** (IoU), koji mjeri koliko se dobro preklapaju dva okvira (ili dva proizvoljna područja) .

![IoU](../../../../../translated_images/hr/iou_equation.9a4751d40fff4e11.webp)

> *Slika 2 iz [ovog izvrsnog članka na blogu o IoU-u](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Ideja je jednostavna – površinu presjeka dvaju likova podijelimo površinom njihove unije. Za dva jednaka područja IoU bi iznosio 1, dok bi za potpuno razdvojena područja iznosio 0. U ostalim slučajevima vrijednost bi bila između 0 i 1. Obično uzimamo u obzir samo one granične okvire čiji je IoU veći od zadane vrijednosti.

### Prosječna preciznost

Pretpostavimo da želimo izmjeriti koliko dobro prepoznajemo zadanu klasu objekata $C$ . Za mjerenje koristimo metriku **prosječne preciznosti** , koja se izračunava na sljedeći način:

1. Promotrimo krivulju preciznosti i odziva koja prikazuje točnost ovisno o vrijednosti praga detekcije (od 0 do 1).
2. Ovisno o pragu, detektirat ćemo veći ili manji broj objekata na slici, a vrijednosti preciznosti i odziva bit će različite.
3. Krivulja će izgledati ovako:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Slika s [NeuroWorkshopa](http://github.com/shwars/NeuroWorkshop)*

Prosječna preciznost za zadanu klasu $C$ jednaka je površini ispod ove krivulje. Točnije, os odziva obično se dijeli na 10 dijelova, a preciznost se izračunava kao prosjek za sve te točke:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP i IoU

Uzet ćemo u obzir samo one detekcije kod kojih je IoU veći od određene vrijednosti. Primjerice, za skup podataka PASCAL VOC obično se pretpostavlja da je $\mbox{Prag IoU-a} = 0.5$ , dok se za COCO AP mjeri za različite vrijednosti $\mbox{Prag IoU-a}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Slika s [NeuroWorkshopa](http://github.com/shwars/NeuroWorkshop)*

### Srednja prosječna preciznost – mAP

Glavna metrika za detekciju objekata naziva se **srednja prosječna preciznost**, ili **mAP**. To je prosječna vrijednost prosječne preciznosti za sve klase objekata, a ponekad i za različite vrijednosti $\mbox{Praga IoU-a}$. Detaljniji opis postupka izračuna vrijednosti **mAP-a** dostupan je
[u ovom članku na blogu](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), kao i [ovdje, uz primjere koda](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Potiskivanje ne-maksimalnih vrijednosti

Detektori obično predviđaju nekoliko preklapajućih okvira za isti objekt. Kako bi zadržali samo jedan okvir po objektu, gotovo svi detektori na kraju primjenjuju **potiskivanje ne-maksimalnih vrijednosti** (NMS):

1. Poredajte okvire prema pouzdanosti i zadržite onaj s najvećom vrijednošću.
2. Odbacite sve preostale okvire koji se preklapaju sa zadržanim okvirom tako da im je IoU veći od praga (npr. 0,5) – oni najvjerojatnije opisuju isti objekt.
3. Ponovite postupak s preostalim okvirima.

Zaseban **prag pouzdanosti** uklanja okvire s niskom pouzdanošću. Zajedno, ta dva parametra određuju kompromis između propuštenih objekata i lažno pozitivnih detekcija. IoU, NMS i AP možete sami implementirati u [bilježnici za PyTorch](ObjectDetectionPyTorch.ipynb).

## Različiti pristupi detekciji objekata

Algoritmi za detekciju objekata dijele se u dvije široke kategorije:

* **mreže za predlaganje regija** (R-CNN, Fast R-CNN, Faster R-CNN). Glavna je ideja generirati **područja interesa** (ROI) i pokrenuti CNN nad njima kako bi se pronašla najveća aktivacija. To je donekle slično naivnom pristupu, osim što se ROI-ji generiraju na promišljeniji način. Jedan od glavnih nedostataka takvih metoda jest njihova sporost jer klasifikator CNN moramo više puta pokretati nad slikom.
* **jednoprolazne** (YOLO, SSD, RetinaNet) metode. U tim arhitekturama osmišljavamo mrežu tako da u jednom prolazu predviđa i klase i ROI-je.

### R-CNN: konvolucijska neuronska mreža za prepoznavanje regija

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) koristi [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) za generiranje hijerarhijske strukture ROI regija, koje se zatim prosljeđuju CNN ekstraktorima značajki i SVM klasifikatorima radi određivanja klase objekta, a linearnoj regresiji radi određivanja koordinata *graničnog okvira* . [Službeni rad](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/hr/rcnn1.cae407020dfb1d1f.webp)

> *Slika preuzeta iz rada van de Sande i sur., ICCV’11*

![RCNN-1](../../../../../translated_images/hr/rcnn2.2d9530bb83516484.webp)

> *Slike iz [ovog članka na blogu](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Ovaj je pristup sličan R-CNN-u, ali se regije određuju nakon primjene konvolucijskih slojeva.

![FRCNN](../../../../../translated_images/hr/f-rcnn.3cda6d9bb4188875.webp)

> Slika preuzeta iz [službenog rada](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Glavna je ideja ovog pristupa upotrijebiti neuronsku mrežu za predviđanje ROI-ja – takozvanu *mrežu za predlaganje regija*. [rad](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/hr/faster-rcnn.8d46c099b87ef30a.webp)

> Slika preuzeta iz [službenog rada](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: potpuno konvolucijska mreža za prepoznavanje regija

Ovaj je algoritam još brži od Faster R-CNN-a. Glavna je ideja sljedeća:

1. Značajke izdvajamo pomoću ResNet-101
1. Značajke obrađuje **karta rezultata osjetljiva na položaj**. Svaki objekt iz $C$ klasa dijeli se na $k\puta k$ regija, a mrežu učimo predviđati dijelove objekata.
1. Za svaki dio iz $k\puta k$ regija sve mreže glasaju za klase objekata, a odabire se klasa objekta s najvećim brojem glasova.

![slika r-fcn](../../../../../translated_images/hr/r-fcn.13eb88158b99a3da.webp)

> Slika preuzeta iz [službenog rada](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO je jednoprolazni algoritam za rad u stvarnom vremenu. Glavna je ideja sljedeća:

 * Slika se dijeli na $S\puta S$ regija
 * Za svaku regiju **CNN** predviđa $n$ mogućih objekata, *koordinate graničnog okvira* i *vjerojatnost pouzdanosti*=*vjerojatnost* * IoU.

 ![YOLO](../../../../../translated_images/hr/yolo.a2648ec82ee8bb4e.webp)

> Slika preuzeta iz [službenog rada](https://arxiv.org/abs/1506.02640)

### Ostali algoritmi

* RetinaNet: [službeni rad](https://arxiv.org/abs/1708.02002)
   - [implementacija u PyTorchu u Torchvisionu](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [implementacija u Kerasu](https://github.com/fizyr/keras-retinanet)
   - [Detekcija objekata s pomoću RetinaNeta](https://keras.io/examples/vision/retinanet/) u primjerima za Keras
* SSD (detektor s jednim prolazom): [službeni rad](https://arxiv.org/abs/1512.02325)

### Moderni detektori

Detekcija objekata brzo se razvija, a gore opisane arhitekture čine temelj onoga što se danas upotrebljava:

* Obitelj **YOLO** nastavila se razvijati i znatno nadmašila izvornu verziju (YOLOv2, v3, ... te aktivno održavani modeli [Ultralytics YOLO](https://docs.ultralytics.com/) modeli). Ti su modeli popularni za aplikacije u stvarnom vremenu i jednostavni su za upotrebu uz svega nekoliko redaka Pythona.
* **DETR** ([rad](https://arxiv.org/abs/2005.12872)) upotrebljava transformer za izravno predviđanje skupa okvira fiksne veličine *skup* okvira, pa mu nisu potrebni NMS ni ručno osmišljeni prijedlozi regija. Unaprijed trenirani modeli DETR dostupni su u biblioteci [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Unaprijed trenirani Faster R-CNN, RetinaNet, SSD i drugi detektori trenirani na skupu COCO odmah su dostupni u [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). U praksi ćete često započeti s takvim modelom i dodatno ga trenirati na vlastitim podacima.

## ✍️ Vježbe: detekcija objekata

Nastavite učiti u sljedećim bilježnicama:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – naivni pristup temeljen na pločicama i jednostavan model regresije graničnih okvira u Kerasu.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – implementirajte IoU, potiskivanje ne-maksimalnih vrijednosti i prosječnu preciznost od nule te pokrenite unaprijed trenirani detektor objekata `torchvision` na stvarnoj slici.

## Zaključak

U ovoj ste lekciji u kratkim crtama upoznali razne načine na koje se može provesti detekcija objekata!

## 🚀 Izazov

Pročitajte ove članke i bilježnice o YOLO-u i isprobajte ih sami

* [Dobar članak na blogu](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) s opisom YOLO-a
 * [Službena stranica](https://pjreddie.com/darknet/yolo/)
 * YOLO: [implementacija u Kerasu](https://github.com/experiencor/keras-yolo2), [bilježnica s uputama korak po korak](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * YOLO v2: [implementacija u Kerasu](https://github.com/experiencor/keras-yolo2), [bilježnica s uputama korak po korak](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Kviz nakon predavanja](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Ponavljanje i samostalno učenje

* [Detekcija objekata](https://tjmachinelearning.com/lectures/1718/obj/) autora Nikhila Sardane
* [Dobra usporedba algoritama za detekciju objekata](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Pregled algoritama dubokog učenja za detekciju objekata](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Uvod u osnovne algoritme za detekciju objekata korak po korak](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementacija Faster R-CNN-a u Pythonu za detekciju objekata](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Zadatak: detekcija objekata](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->