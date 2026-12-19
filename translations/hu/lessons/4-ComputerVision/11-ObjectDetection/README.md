# Objektumdetektálás

Az eddig tárgyalt képosztályozó modellek egy képet kaptak bemenetként, és kategorikus eredményt adtak, például az „szám” osztályt egy MNIST-feladatban. Sok esetben azonban nem csupán azt szeretnénk tudni, hogy egy kép objektumokat ábrázol-e, hanem azok pontos helyét is meg akarjuk határozni. Pontosan erről szól az **objektumdetektálás**.

## [Előadás előtti kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Objektumdetektálás](../../../../../translated_images/hu/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Kép innen: [YOLO v2 weboldala](https://pjreddie.com/darknet/yolov2/)

## Az objektumdetektálás naiv megközelítése

Tegyük fel, hogy egy képen egy macskát szeretnénk megtalálni. Az objektumdetektálás egy nagyon naiv megközelítése a következő lenne:

1. Osszuk fel a képet több csempére
2. Végezzünk képosztályozást minden egyes csempén.
3. Azok a csempék, amelyek kellően magas aktivációt eredményeznek, úgy tekinthetők, hogy tartalmazzák a keresett objektumot.

![Naiv objektumdetektálás](../../../../../translated_images/hu/naive-detection.e7f1ba220ccd08c6.webp)

> *Kép innen: [Gyakorlófüzet](ObjectDetection.ipynb)*

Ez a megközelítés azonban messze nem ideális, mivel az algoritmus csak nagyon pontatlanul tudja meghatározni az objektum határolókeretét. A pontosabb helymeghatározáshoz valamilyen **regressziót** kell alkalmaznunk a határolókeretek koordinátáinak előrejelzésére – ehhez pedig speciális adatkészletekre van szükségünk.

## Regresszió objektumdetektáláshoz

[Ez a blogbejegyzés](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) nagyszerű, közérthető bevezetőt nyújt az alakzatok felismeréséhez.

## Objektumdetektálási adatkészletek

Ehhez a feladathoz a következő adatkészletekkel találkozhatsz:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 osztály
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 osztály, határolókeretek és szegmentációs maszkok

![COCO](../../../../../translated_images/hu/coco-examples.71bc60380fa6cceb.webp)

## Objektumdetektálási metrikák

### Metszet és unió hányadosa

Képosztályozás esetén könnyű megmérni, milyen jól teljesít az algoritmus, objektumdetektálásnál viszont az osztály helyességét és a becsült határolókeret helyének pontosságát is mérnünk kell. Az utóbbihoz az úgynevezett **metszet és unió hányadosát** (IoU)használjuk, amely azt méri, hogy két keret (vagy két tetszőleges terület) mekkora átfedésben van.

![IoU](../../../../../translated_images/hu/iou_equation.9a4751d40fff4e11.webp)

> *A 2. ábra innen: [ez a kiváló IoU-ról szóló blogbejegyzés](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Az ötlet egyszerű: elosztjuk a két alakzat metszetének területét az uniójuk területével. Két azonos terület esetén az IoU értéke 1, teljesen különálló területeknél pedig 0. Egyéb esetben 0 és 1 közötti értéket vesz fel. Általában csak azokat a határolókereteket vesszük figyelembe, amelyek IoU-értéke meghalad egy bizonyos küszöbértéket.

### Átlagos pontosság

Tegyük fel, hogy azt szeretnénk megmérni, milyen jól ismeri fel a rendszer egy adott objektumosztály $C$ objektumait. Ennek mérésére az **átlagos pontosság** metrikát használjuk, amelyet a következőképpen számítunk ki:

1. Tekintsük a Precision–Recall görbét, amely a pontosságot ábrázolja a detektálási küszöbérték függvényében (0-tól 1-ig).
2. A küszöbértéktől függően több vagy kevesebb objektumot detektálunk a képen, és a pontosság, illetve a visszahívás értékei is eltérőek lesznek.
3. A görbe így fog kinézni:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Kép innen: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Egy adott osztály $C$ átlagos pontossága a görbe alatti terület. Pontosabban: a visszahívás tengelyét általában 10 részre osztjuk, és a pontosságot ezeken a pontokon átlagoljuk:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP és IoU

Csak azokat a detektálásokat vesszük figyelembe, amelyek IoU-értéke meghalad egy bizonyos értéket. Például a PASCAL VOC adatkészletben általában $\mbox{IoU Threshold} = 0.5$ értéket feltételezünk, míg a COCO esetén az AP értékét az $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Kép innen: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Átlagos pontosság átlaga – mAP

Az objektumdetektálás fő metrikájának neve **átlagos pontosság átlaga**, vagy **mAP**. Ez az összes objektumosztályra számított átlagos pontosság átlaga, amelyet néha a $\mbox{IoU Threshold}$különböző értékei szerint is átlagolnak. Részletesebben az **mAP** számításának módját
[ez a blogbejegyzés](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)és [ez a kódmintákat tartalmazó oldal](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Nem maximális elnyomás

A detektorok általában több, egymást átfedő keretet jeleznek előre ugyanahhoz az objektumhoz. Ahhoz, hogy objektumonként csak egy keret maradjon, szinte minden detektor a **nem maximális elnyomás** (NMS):

1. Rendezzük a kereteket a megbízhatósági pontszám szerint, és tartsuk meg a legjobbat.
2. Dobjuk el az összes olyan fennmaradó keretet, amely a megtartott kerettel a küszöbértéknél nagyobb IoU-val fed át (például 0,5) – ezek valószínűleg ugyanazt az objektumot írják le.
3. Ismételjük meg az eljárást a megmaradt keretekkel.

Egy külön **pontszámküszöb** eltávolítja az alacsony megbízhatóságú kereteket. Ez a két paraméter együtt szabályozza a kihagyott objektumok és a téves riasztások közötti kompromisszumot. Az IoU-t, az NMS-t és az AP-t magad is megvalósíthatod a [PyTorch-jegyzetfüzetben](ObjectDetectionPyTorch.ipynb).

## Különböző objektumdetektálási megközelítések

Az objektumdetektáló algoritmusoknak két nagy csoportja van:

* **Régiójavasló hálózatok** (R-CNN, Fast R-CNN, Faster R-CNN). A fő ötlet az, hogy **érdeklődési régiókat** (ROI) állítanak elő, majd CNN-t futtatnak rajtuk a maximális aktiváció kereséséhez. Ez némileg hasonlít a naiv megközelítéshez, azzal a különbséggel, hogy a ROI-kat okosabb módon állítják elő. Az ilyen módszerek egyik fő hátránya, hogy lassúak, mivel a CNN-osztályozót többször kell lefuttatni a képen.
* **Egymenetes** (YOLO, SSD, RetinaNet) módszerek. Ezekben az architektúrákban úgy tervezzük meg a hálózatot, hogy egyetlen menetben jelezze előre az osztályokat és a ROI-kat.

### R-CNN: régióalapú CNN

[Az R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) a [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) eljárást használja a ROI-régiók hierarchikus struktúrájának előállításához. Ezeket ezután CNN-es jellemzőkinyerőkön és SVM-osztályozókon futtatja át az objektumosztály meghatározásához, lineáris regresszióval pedig kiszámítja a *határolókeret* koordinátáit. [Hivatalos tanulmány](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/hu/rcnn1.cae407020dfb1d1f.webp)

> *Kép van de Sande és munkatársai, ICCV’11 tanulmányából*

![RCNN-1](../../../../../translated_images/hu/rcnn2.2d9530bb83516484.webp)

> *Képek innen: [ez a blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Ez a megközelítés hasonló az R-CNN-hez, de a régiókat a konvolúciós rétegek alkalmazása után határozzuk meg.

![FRCNN](../../../../../translated_images/hu/f-rcnn.3cda6d9bb4188875.webp)

> Kép innen: [a hivatalos tanulmány](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Ennek a megközelítésnek a fő ötlete, hogy neurális hálózattal jelezzük előre a ROI-kat – ezt nevezzük *régiójavasló hálózatnak*. [Tanulmány](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/hu/faster-rcnn.8d46c099b87ef30a.webp)

> Kép innen: [a hivatalos tanulmány](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: régióalapú, teljesen konvolúciós hálózat

Ez az algoritmus még a Faster R-CNN-nél is gyorsabb. A fő ötlet a következő:

1. Jellemzőket nyerünk ki ResNet-101 használatával
1. A jellemzőket a **pozícióérzékeny pontszámtérkép**. segítségével dolgozzuk fel. Minden objektumot a $C$ osztályból $k\szer k$ régióra osztunk, és az objektumok részeinek előrejelzésére tanítjuk a modellt.
1. Minden egyes rész esetén a $k\szer k$ régióból az összes hálózat szavaz az objektumosztályokra, majd a legtöbb szavazatot kapó osztályt választjuk ki.

![r-fcn kép](../../../../../translated_images/hu/r-fcn.13eb88158b99a3da.webp)

> Kép innen: [a hivatalos tanulmány](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

A YOLO valós idejű, egymenetes algoritmus. A fő ötlet a következő:

 * A képet $S\szer S$ régióra osztjuk
 * Minden régióra a **CNN** előrejelzi a következőket: $n$ lehetséges objektum, *határolókeret-* koordináták és *megbízhatósági*=*valószínűség, valamint* * IoU.

 ![YOLO](../../../../../translated_images/hu/yolo.a2648ec82ee8bb4e.webp)

> Kép innen: [a hivatalos tanulmány](https://arxiv.org/abs/1506.02640)

### Egyéb algoritmusok

* RetinaNet: [hivatalos tanulmány](https://arxiv.org/abs/1708.02002)
   - [PyTorch-megvalósítás a Torchvisionban](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras-megvalósítás](https://github.com/fizyr/keras-retinanet) (elavult, 2023 márciusa óta nem frissítették)
   - [Objektumdetektálás RetinaNettel](https://keras.io/examples/vision/retinanet/) a Keras Samples gyűjteményben
* SSD (Single Shot Detector): [hivatalos tanulmány](https://arxiv.org/abs/1512.02325)

### Modern detektorok

Az objektumdetektálás gyorsan fejlődő terület, és a fenti architektúrák képezik a ma használatos módszerek alapját:

* A **YOLO** család az eredeti változat óta folyamatosan fejlődött (YOLOv2, v3, ... és a karbantartott [Ultralytics YOLO](https://docs.ultralytics.com/) modellek). Ezek a modellek népszerűek a valós idejű alkalmazásokban, és néhány sor Python-kóddal könnyen használhatók.
* **A DETR** ([tanulmánya](https://arxiv.org/abs/2005.12872)) transzformert használ, hogy rögzített méretű *halmazt* jelezzen előre közvetlenül a keretekből, így nincs szüksége NMS-re vagy kézzel tervezett régiójavaslatokra. Előtanított DETR-modellek érhetők el a [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) könyvtárban.
* A COCO-adatkészleten tanított, előtanított Faster R-CNN, RetinaNet, SSD és más detektorok azonnal használhatók a [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)csomagban. A gyakorlatban gyakran egy ilyen modellel érdemes kezdeni, majd a saját adatokon finomhangolni.

## ✍️ Gyakorlatok: Objektumdetektálás

Folytasd a tanulást a következő jegyzetfüzetekkel:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – a naiv, csempékre épülő megközelítés és egy egyszerű, Kerasban megvalósított határolókeret-regressziós modell.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – valósítsd meg az IoU-t, a nem maximális elnyomást és az átlagos pontosságot az alapoktól, majd futtass egy előtanított objektumdetektort `torchvision` egy valódi képen.

## Összefoglalás

Ebben a leckében rövid áttekintést kaptál az objektumdetektálás különféle megvalósítási módjairól!

## 🚀 Kihívás

Olvasd el ezeket a YOLO-ról szóló cikkeket és jegyzetfüzeteket. Történeti anyagok: az eredeti YOLO-t és a YOLOv2-t mutatják be, valamint Keras 2- és TensorFlow 1-korszakbeli kódot használnak, amelyet 2023 óta nem frissítettek. Ezért inkább az ötletek megértéséhez olvasd őket, ne a kód futtatásához. Ha magad is ki szeretnél próbálni egy detektort, használd az előtanított torchvision-modelleket az [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) vagy a karbantartott [Ultralytics YOLO](https://docs.ultralytics.com/models/) modelleket.

* [Jó blogbejegyzés](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) a YOLO bemutatásáról (2018)
 * [Hivatalos webhely](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras-megvalósítás](https://github.com/experiencor/keras-yolo2) (elavult, utoljára 2023 márciusában frissítették), [lépésről lépésre haladó jegyzetfüzet](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras-megvalósítás](https://github.com/experiencor/keras-yolo2) (elavult), [lépésről lépésre haladó jegyzetfüzet](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Előadás utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Ismétlés és önálló tanulás

* [Objektumdetektálás](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardana tollából
* [Az objektumdetektáló algoritmusok jó összehasonlítása](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Az objektumdetektálási mélytanulási algoritmusok áttekintése](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Lépésről lépésre haladó bevezetés az alapvető objektumdetektálási algoritmusokba](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [A Faster R-CNN Python-megvalósítása objektumdetektáláshoz](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Feladat: Objektumdetektálás](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->