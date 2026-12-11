# Objektumfelismerés

Az eddig tárgyalt képosztályozási modellek egy képet kaptak bemenetként, és kategóriás eredményt adtak vissza, például az „egy számjegy” osztályt egy MNIST-feladatban. Sok esetben azonban nemcsak azt szeretnénk tudni, hogy egy képen objektumok láthatók, hanem a pontos helyüket is meg akarjuk határozni. Pontosan ez az **objektumfelismerés**.

## [Előzetes kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Objektumfelismerés](../../../../../translated_images/hu/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Kép innen: [YOLO v2 weboldal](https://pjreddie.com/darknet/yolov2/)

## Az objektumfelismerés naiv megközelítése

Tegyük fel, hogy egy macskát szeretnénk megtalálni a képen. Az objektumfelismerés nagyon naiv megközelítése a következő lenne:

1. Osszuk fel a képet több csempére
2. Végezzünk képosztályozást az egyes csempéken.
3. Azok a csempék, amelyek kellően magas aktivációt eredményeznek, úgy tekinthetők, hogy tartalmazzák a keresett objektumot.

![Naiv objektumfelismerés](../../../../../translated_images/hu/naive-detection.e7f1ba220ccd08c6.webp)

> *Kép innen: [Gyakorlófüzet](ObjectDetection.ipynb)*

Ez a megközelítés azonban messze nem ideális, mert csak nagyon pontatlanul teszi lehetővé, hogy az algoritmus meghatározza az objektum befoglalókeretét. A pontosabb helymeghatározáshoz valamilyen **regressziót** kell végeznünk a befoglalókeretek koordinátáinak előrejelzésére, ehhez pedig külön erre a célra készült adatkészletekre van szükség.

## Regresszió az objektumfelismeréshez

[Ez a blogbejegyzés](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) kiváló, közérthető bevezetést nyújt az alakzatok felismerésébe.

## Objektumfelismerési adatkészletek

Ehhez a feladathoz a következő adatkészletekkel találkozhatsz:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 osztály
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 osztály, befoglalókeretek és szegmentációs maszkok

![COCO](../../../../../translated_images/hu/coco-examples.71bc60380fa6cceb.webp)

## Objektumfelismerési mérőszámok

### Metszet és unió aránya

Képosztályozás esetén könnyű megmérni, milyen jól teljesít az algoritmus, objektumfelismerésnél viszont az osztály helyességét és a becsült befoglalókeret helyének pontosságát is mérnünk kell. Az utóbbihoz az úgynevezett **metszet és unió arányát** (IoU)használjuk, amely azt méri, hogy két keret (vagy két tetszőleges terület) milyen mértékben fedi át egymást.

![IoU](../../../../../translated_images/hu/iou_equation.9a4751d40fff4e11.webp)

> *A 2. ábra innen: [ez a kiváló IoU-ról szóló blogbejegyzés](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Az ötlet egyszerű: elosztjuk két alakzat metszetének területét az uniójuk területével. Két azonos terület esetén az IoU értéke 1, míg teljesen különálló területeknél 0. Egyébként 0 és 1 közötti értéket vesz fel. Általában csak azokat a befoglalókereteket vesszük figyelembe, amelyek IoU-értéke meghalad egy bizonyos küszöbértéket.

### Átlagos pontosság

Tegyük fel, hogy azt szeretnénk mérni, mennyire jól ismeri fel a rendszer az adott objektumosztályt: $C$ . Ennek mérésére az **átlagos pontosság** mérőszámát használjuk, amelyet a következőképpen számítunk ki:

1. Vegyük a Precision–Recall görbét, amely az észlelési küszöbérték függvényében mutatja a pontosságot (0 és 1 között).
2. A küszöbértéktől függően több vagy kevesebb objektumot észlelünk a képen, és a pontosság, valamint a visszahívás értéke is eltérő lesz.
3. A görbe a következőképpen néz ki:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Kép innen: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Egy adott osztály átlagos pontossága $C$ a görbe alatti terület. Pontosabban: a visszahívás tengelyét általában 10 részre osztjuk, és a pontosságot ezen pontok értékei alapján átlagoljuk:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP és IoU

Csak azokat az észleléseket vesszük figyelembe, amelyek IoU-értéke meghalad egy bizonyos küszöbértéket. Például a PASCAL VOC adatkészletben általában $\mbox{IoU küszöbérték} = 0.5$ értéket feltételezünk, míg a COCO esetén az AP-t különböző $\mbox{IoU küszöbértékek}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Kép innen: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Átlagos átlagos pontosság – mAP

Az objektumfelismerés legfontosabb mérőszáma a **átlagos átlagos pontosság**, vagyis a **mAP**. Ez az átlagos pontosság értéke az összes objektumosztályra átlagolva, és néha a különböző $\mbox{IoU küszöbértékekre}$is átlagolva. A **mAP** kiszámításának részletes leírása
[ebben a blogbejegyzésben](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)és [itt, kódpéldákkal](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Nem maximális elnyomás

Az észlelők rendszerint több, egymást átfedő keretet jeleznek előre ugyanahhoz az objektumhoz. Ahhoz, hogy objektumonként csak egy keret maradjon, szinte minden észlelő a **nem maximális elnyomással** (NMS):

1. rendezzük a kereteket a megbízhatósági pontszám szerint, és tartsuk meg a legjobbat.
2. Dobjuk el az összes többi keretet, amely a megtartott kerettel a küszöbértéknél nagyobb IoU-val fedi át egymást (például 0,5) – ezek nagy valószínűséggel ugyanazt az objektumot írják le.
3. Ismételjük meg a megmaradt keretekkel.

Egy külön **pontszámküszöb** eltávolítja az alacsony megbízhatóságú kereteket. Ez a két paraméter együtt szabályozza az elmulasztott objektumok és a téves riasztások közötti kompromisszumot. Az IoU-t, az NMS-t és az AP-t magad is megvalósíthatod a [PyTorch-jegyzetfüzetben](ObjectDetectionPyTorch.ipynb).

## Különböző objektumfelismerési megközelítések

Az objektumfelismerési algoritmusok két nagy csoportba sorolhatók:

* **Régiójavasló hálózatok** (R-CNN, Fast R-CNN, Faster R-CNN). A fő ötlet az, hogy **érdeklődési régiókat** (ROI-kat) hozzunk létre, és CNN-t futtassunk rajtuk a maximális aktiváció megkereséséhez. Ez némileg hasonlít a naiv megközelítésre, azzal a különbséggel, hogy a ROI-kat okosabb módon állítjuk elő. Az ilyen módszerek egyik fő hátránya a lassúságuk, mivel a CNN-osztályozót sokszor kell lefuttatnunk a képen.
* **Egymenetes** (YOLO, SSD, RetinaNet) módszerek. Ezekben az architektúrákban úgy alakítjuk ki a hálózatot, hogy egyetlen menetben jelezze előre az osztályokat és a ROI-kat.

### R-CNN: régióalapú CNN

[Az R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) a [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) eljárással hoz létre hierarchikus ROI-régiókat, amelyeket ezután CNN-alapú jellemzőkinyerőkön és SVM-osztályozókon futtatunk át az objektumosztály meghatározásához, lineáris regresszióval pedig meghatározzuk a *befoglalókeret* koordinátáit. [Hivatalos tanulmány](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/hu/rcnn1.cae407020dfb1d1f.webp)

> *Kép van de Sande és munkatársai ICCV’11-es tanulmányából*

![RCNN-1](../../../../../translated_images/hu/rcnn2.2d9530bb83516484.webp)

> *Képek innen: [ez a blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Ez a megközelítés hasonló az R-CNN-hez, de a régiókat a konvolúciós rétegek alkalmazása után határozzuk meg.

![FRCNN](../../../../../translated_images/hu/f-rcnn.3cda6d9bb4188875.webp)

> Kép innen: [a hivatalos tanulmány](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

A megközelítés fő ötlete, hogy neurális hálózattal jelezzük előre a ROI-kat – ezt nevezzük *régiójavasló hálózatnak*. [Tanulmány](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/hu/faster-rcnn.8d46c099b87ef30a.webp)

> Kép innen: [a hivatalos tanulmány](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: régióalapú, teljesen konvolúciós hálózat

Ez az algoritmus még a Faster R-CNN-nél is gyorsabb. A fő ötlet a következő:

1. A jellemzőket ResNet-101 használatával nyerjük ki
1. A jellemzőket a **pozícióérzékeny pontszámtérkép**. dolgozza fel. A $C$ osztály mindegyik objektumát $k\szer k$ régióra osztjuk, és az objektumok részeinek előrejelzésére tanítjuk a hálózatot.
1. A $k\szer k$ régió mindegyik részére az összes hálózat szavaz az objektumosztályokra, majd a legtöbb szavazatot kapó osztályt választjuk ki.

![r-fcn kép](../../../../../translated_images/hu/r-fcn.13eb88158b99a3da.webp)

> Kép innen: [hivatalos tanulmány](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

A YOLO valós idejű, egymenetes algoritmus. A fő ötlet a következő:

 * A képet $S\szer S$ régióra osztjuk
 * Minden régióra a **CNN** megjósol $n$ lehetséges objektumot, azok *befoglalókeret-* koordinátáit és *megbízhatósági*=*valószínűségét* * és IoU-ját.

 ![YOLO](../../../../../translated_images/hu/yolo.a2648ec82ee8bb4e.webp)

> Kép innen: [hivatalos tanulmány](https://arxiv.org/abs/1506.02640)

### Egyéb algoritmusok

* RetinaNet: [hivatalos tanulmány](https://arxiv.org/abs/1708.02002)
   - [PyTorch-megvalósítás a Torchvisionban](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras-megvalósítás](https://github.com/fizyr/keras-retinanet)
   - [Objektumfelismerés RetinaNettel](https://keras.io/examples/vision/retinanet/) a Keras Samples gyűjteményben
* SSD (Egylépéses észlelő): [hivatalos tanulmány](https://arxiv.org/abs/1512.02325)

### Modern észlelők

Az objektumfelismerés gyorsan fejlődő terület, és a fenti architektúrák képezik az alapját a ma használt megoldásoknak:

* A **YOLO** család az eredeti változaton túl is folyamatosan fejlődött (YOLOv2, v3, ... valamint a karbantartott [Ultralytics YOLO](https://docs.ultralytics.com/) modellek). Ezek a modellek népszerűek a valós idejű alkalmazásokban, és néhány sor Python-kóddal könnyen használhatók.
* **DETR** ([tanulmánya](https://arxiv.org/abs/2005.12872)) transzformert használ, amely közvetlenül egy rögzített méretű *halmaznyi* keretet jelez előre, így nincs szüksége NMS-re vagy kézzel megtervezett régiójavaslatokra. Előre betanított DETR-modellek érhetők el a [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) könyvtárban.
* A COCO adatkészleten betanított, előre betanított Faster R-CNN, RetinaNet, SSD és más észlelők azonnal használhatók a [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)csomagban. A gyakorlatban gyakran egy ilyen modellel kezdünk, majd a saját adatainkon finomhangoljuk.

## ✍️ Gyakorlatok: objektumfelismerés

A tanulást a következő jegyzetfüzetekkel folytathatod:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – naiv, csempékre épülő megközelítés és egy egyszerű befoglalókeret-regressziós modell Kerasban.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – az IoU, a nem maximális elnyomás és az átlagos pontosság megvalósítása az alapoktól, valamint egy előre betanított objektumészlelő futtatása `torchvision` egy valódi képen.

## Összefoglalás

Ebben a leckében gyors áttekintést kaptál az objektumfelismerés különféle megvalósítási módjairól!

## 🚀 Kihívás

Olvasd el ezeket a YOLO-ról szóló cikkeket és jegyzetfüzeteket, és próbáld ki őket magad is

* [Jó blogbejegyzés](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) a YOLO bemutatásáról
 * [Hivatalos weboldal](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras-megvalósítás](https://github.com/experiencor/keras-yolo2), [lépésről lépésre bemutató jegyzetfüzet](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras-megvalósítás](https://github.com/experiencor/keras-yolo2), [lépésről lépésre bemutató jegyzetfüzet](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Lecke utáni kvíz](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Áttekintés és önálló tanulás

* [Objektumfelismerés](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardana tollából
* [Az objektumfelismerési algoritmusok jó összehasonlítása](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Az objektumfelismerés mélytanulási algoritmusainak áttekintése](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Bevezetés az alapvető objektumfelismerési algoritmusokba lépésről lépésre](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [A Faster R-CNN megvalósítása Pythonban objektumfelismeréshez](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Feladat: objektumfelismerés](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->