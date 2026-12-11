# Detekcia objektov

Klasifikačné modely obrázkov, ktorými sme sa doteraz zaoberali, prijali obrázok a vytvorili kategorický výsledok, napríklad triedu „číslo“ v úlohe MNIST. V mnohých prípadoch však nechceme iba vedieť, že obrázok zobrazuje objekty – chceme vedieť určiť ich presnú polohu. Presne o to ide pri **detekcii objektov**.

## [Kvíz pred prednáškou](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Detekcia objektov](../../../../../translated_images/sk/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Obrázok zo stránky [webovej stránky YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Naivný prístup k detekcii objektov

Ak by sme chceli na obrázku nájsť mačku, veľmi naivný prístup k detekcii objektov by vyzeral takto:

1. Rozdeľte obrázok na niekoľko dlaždíc
2. Na každej dlaždici spustite klasifikáciu obrázka.
3. Dlaždice, pri ktorých je aktivácia dostatočne vysoká, možno považovať za tie, ktoré obsahujú hľadaný objekt.

![Naivná detekcia objektov](../../../../../translated_images/sk/naive-detection.e7f1ba220ccd08c6.webp)

> *Obrázok z [cvičebného zápisníka](ObjectDetection.ipynb)*

Tento prístup však nie je ani zďaleka ideálny, pretože algoritmus dokáže určiť ohraničujúci rámček objektu len veľmi nepresne. Na presnejšie určenie polohy potrebujeme použiť nejaký druh **regresie** na predpovedanie súradníc ohraničujúcich rámčekov – a na to potrebujeme špecifické dátové súbory.

## Regresia pri detekcii objektov

[Tento blogový príspevok](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) obsahuje skvelý úvod do detekcie tvarov.

## Dátové súbory na detekciu objektov

Pri tejto úlohe môžete naraziť na tieto dátové súbory:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 tried
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 tried, ohraničujúce rámčeky a masky segmentácie

![COCO](../../../../../translated_images/sk/coco-examples.71bc60380fa6cceb.webp)

## Metriky detekcie objektov

### Prienik cez zjednotenie

Pri klasifikácii obrázkov sa výkonnosť algoritmu meria jednoducho. Pri detekcii objektov však musíme merať správnosť triedy aj presnosť určenej polohy ohraničujúceho rámčeka. Na meranie druhej z týchto vlastností používame takzvaný ukazovateľ **prienik cez zjednotenie** (IoU), ktorý meria, do akej miery sa prekrývajú dva rámčeky (alebo dve ľubovoľné oblasti) .

![IoU](../../../../../translated_images/sk/iou_equation.9a4751d40fff4e11.webp)

> *Obrázok 2 z [tohto vynikajúceho blogového príspevku o IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Myšlienka je jednoduchá – plochu prieniku dvoch útvarov vydelíme plochou ich zjednotenia. Pri dvoch totožných oblastiach by IoU bolo 1, pri úplne oddelených oblastiach by bolo 0. V ostatných prípadoch sa pohybuje od 0 do 1. Zvyčajne berieme do úvahy len tie ohraničujúce rámčeky, ktorých IoU prekračuje určitú hodnotu.

### Priemerná presnosť

Predpokladajme, že chceme zmerať, ako dobre sa rozpoznáva daná trieda objektov $C$ . Na jej meranie používame metriku **priemernej presnosti** , ktorá sa vypočíta takto:

1. Uvažujme krivku presnosti a úplnosti, ktorá zobrazuje presnosť v závislosti od prahu detekcie (od 0 do 1).
2. V závislosti od prahu sa v obrázku zistí viac alebo menej objektov a získame rôzne hodnoty presnosti a úplnosti.
3. Krivka bude vyzerať takto:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Obrázok z [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Priemerná presnosť pre danú triedu $C$ je plocha pod touto krivkou. Presnejšie povedané, os úplnosti sa zvyčajne rozdelí na 10 častí a presnosť sa spriemeruje vo všetkých týchto bodoch:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP a IoU

Budeme uvažovať iba tie detekcie, pri ktorých IoU prekračuje určitú hodnotu. Napríklad pri dátovom súbore PASCAL VOC sa zvyčajne predpokladá hodnota $\mbox{IoU Threshold} = 0.5$ , zatiaľ čo pri COCO sa AP meria pre rôzne hodnoty $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Obrázok z [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Stredná priemerná presnosť – mAP

Hlavná metrika detekcie objektov sa nazýva **stredná priemerná presnosť**, alebo **mAP**. Je to priemerná hodnota priemernej presnosti vypočítaná zo všetkých tried objektov a niekedy aj pre rôzne hodnoty $\mbox{IoU Threshold}$. Podrobnejší opis výpočtu **mAP** nájdete
[v tomto blogovom príspevku](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)a tiež [tu, spolu s ukážkami kódu](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Potlačenie nemaximálnych hodnôt

Detektory zvyčajne predpovedajú niekoľko prekrývajúcich sa rámčekov pre ten istý objekt. Aby sa pre každý objekt ponechal iba jeden rámček, takmer každý detektor končí krokom **potlačenia nemaximálnych hodnôt** (NMS):

1. Usporiadajte rámčeky podľa miery istoty a ponechajte ten najlepší.
2. Zahodte všetky zostávajúce rámčeky, ktoré sa s ponechaným rámčekom prekrývajú tak, že ich IoU prekračuje prahovú hodnotu (napr. 0,5) – s najväčšou pravdepodobnosťou opisujú ten istý objekt.
3. Postup zopakujte so zostávajúcimi rámčekmi.

Samostatný prah **skóre** odstráni rámčeky s nízkou mierou istoty. Tieto dva parametre spolu určujú kompromis medzi prehliadnutými objektmi a falošnými poplachmi. IoU, NMS a AP si môžete implementovať sami v [zápisníku PyTorch](ObjectDetectionPyTorch.ipynb).

## Rôzne prístupy k detekcii objektov

Algoritmy na detekciu objektov možno rozdeliť do dvoch veľkých skupín:

* **siete na navrhovanie oblastí** (R-CNN, Fast R-CNN, Faster R-CNN). Hlavnou myšlienkou je generovať **oblasti záujmu** (ROI) a spúšťať nad nimi CNN, pričom sa hľadá maximálna aktivácia. Je to trochu podobné naivnému prístupu, s tým rozdielom, že oblasti záujmu sa generujú inteligentnejším spôsobom. Jednou z hlavných nevýhod týchto metód je ich pomalosť, pretože klasifikátor CNN musíme nad obrázkom spúšťať mnohokrát.
* **Jednoprechodové metódy** (YOLO, SSD, RetinaNet) . V týchto architektúrach navrhujeme sieť tak, aby v jednom prechode predpovedala triedy aj oblasti záujmu.

### R-CNN: konvolučná sieť založená na oblastiach

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) používa [selektívne vyhľadávanie](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) na vytvorenie hierarchickej štruktúry oblastí ROI, ktoré sa potom prevedú cez extraktory príznakov CNN a klasifikátory SVM na určenie triedy objektu a cez lineárnu regresiu na určenie súradníc *ohraničujúceho rámčeka* . [Oficiálny článok](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/sk/rcnn1.cae407020dfb1d1f.webp)

> *Obrázok z článku van de Sandeho a kol., ICCV’11*

![RCNN-1](../../../../../translated_images/sk/rcnn2.2d9530bb83516484.webp)

> *Obrázky z [tohto blogu](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Tento prístup je podobný ako R-CNN, ale oblasti sa určujú po aplikovaní konvolučných vrstiev.

![FRCNN](../../../../../translated_images/sk/f-rcnn.3cda6d9bb4188875.webp)

> Obrázok z [oficiálneho článku](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Hlavnou myšlienkou tohto prístupu je použiť neurónovú sieť na predpovedanie oblastí záujmu – takzvanú *sieť na navrhovanie oblastí*. [Článok](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/sk/faster-rcnn.8d46c099b87ef30a.webp)

> Obrázok z [oficiálneho článku](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: plne konvolučná sieť založená na oblastiach

Tento algoritmus je ešte rýchlejší než Faster R-CNN. Jeho hlavná myšlienka je takáto:

1. Príznaky extrahujeme pomocou siete ResNet-101
1. Príznaky spracuje **mapa skóre citlivá na polohu**. Každý objekt z $C$ tried sa rozdelí na $k\krát$ k
1. Pri predpovedaní častí objektov trénujeme $k\krát$ k

![obrázok r-fcn](../../../../../translated_images/sk/r-fcn.13eb88158b99a3da.webp)

> Obrázok z [oficiálneho článku](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO je jednopriechodový algoritmus pracujúci v reálnom čase. Jeho hlavná myšlienka je takáto:

 * Obrázok sa rozdelí na $S\krát$ S
 * Pre každú oblasť **CNN** predpovedá $n$ možných objektov, *súradnice ohraničujúceho rámčeka a* pravdepodobnosť *miery istoty*=*IoU* * .

 ![YOLO](../../../../../translated_images/sk/yolo.a2648ec82ee8bb4e.webp)

> Obrázok z [oficiálneho článku](https://arxiv.org/abs/1506.02640)

### Ďalšie algoritmy

* RetinaNet: [oficiálny článok](https://arxiv.org/abs/1708.02002)
   - [Implementácia v PyTorch v Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementácia v Keras](https://github.com/fizyr/keras-retinanet)
   - [Detekcia objektov pomocou RetinaNet](https://keras.io/examples/vision/retinanet/) v ukážkach Keras
* SSD (detektor s jediným záberom): [oficiálny článok](https://arxiv.org/abs/1512.02325)

### Moderné detektory

Detekcia objektov je rýchlo sa rozvíjajúca oblasť a uvedené architektúry tvoria základ dnešných používaných metód:

* Rodina **YOLO** sa naďalej vyvíjala a výrazne prekročila rámec pôvodnej verzie (YOLOv2, v3, ... a aktívne udržiavané modely [Ultralytics YOLO](https://docs.ultralytics.com/) modely). Tieto modely sú obľúbené pre aplikácie v reálnom čase a ľahko sa používajú – stačí niekoľko riadkov kódu v Pythone.
* **DETR** ([článok](https://arxiv.org/abs/2005.12872)) využíva transformátor na priamu predpoveď pevne veľkej *množiny* rámčekov, takže nepotrebuje NMS ani ručne navrhnuté návrhy oblastí. Predtrénované modely DETR sú dostupné v knižnici [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Predtrénované detektory Faster R-CNN, RetinaNet, SSD a ďalšie detektory natrénované na COCO sú okamžite dostupné v [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). V praxi často začnete s takýmto modelom a doladíte ho na vlastných dátach.

## ✍️ Cvičenia: detekcia objektov

Pokračujte v štúdiu v nasledujúcich zápisníkoch:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – naivný prístup založený na dlaždiciach a jednoduchý model regresie ohraničujúcich rámčekov v Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – implementujte IoU, potlačenie nemaximálnych hodnôt a priemernú presnosť od základov a spustite predtrénovaný detektor objektov `torchvision` na skutočnom obrázku.

## Záver

V tejto lekcii ste v rýchlosti spoznali rôzne spôsoby realizácie detekcie objektov!

## 🚀 Výzva

Prečítajte si tieto články a zápisníky o YOLO a vyskúšajte si ich

* [Dobrý blogový príspevok](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) s opisom YOLO
 * [Oficiálna stránka](https://pjreddie.com/darknet/yolo/)
 * YOLO: [implementácia v Keras](https://github.com/experiencor/keras-yolo2), [zápisník s postupom krok za krokom](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * YOLO v2: [implementácia v Keras](https://github.com/experiencor/keras-yolo2), [zápisník s postupom krok za krokom](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Kvíz po prednáške](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Opakovanie a samoštúdium

* [Detekcia objektov](https://tjmachinelearning.com/lectures/1718/obj/) od Nikhila Sardanu
* [Dobré porovnanie algoritmov detekcie objektov](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Prehľad algoritmov hlbokého učenia na detekciu objektov](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Úvod do základných algoritmov detekcie objektov krok za krokom](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementácia Faster R-CNN v Pythone na detekciu objektov](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Zadanie: detekcia objektov](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->