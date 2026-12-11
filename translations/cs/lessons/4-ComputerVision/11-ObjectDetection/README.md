# Detekce objektů

Modely klasifikace obrázků, kterými jsme se dosud zabývali, přijaly obrázek a vytvořily kategorický výsledek, například třídu „číslo“ v úloze MNIST. V mnoha případech však nechceme jen vědět, že obrázek zachycuje objekty – chceme být schopni určit jejich přesnou polohu. Právě o to jde při **detekci objektů**.

## [Kvíz před lekcí](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Detekce objektů](../../../../../translated_images/cs/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Obrázek z [webu YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Naivní přístup k detekci objektů

Představme si, že chceme na obrázku najít kočku. Velmi naivní přístup k detekci objektů by vypadal takto:

1. Rozdělíme obrázek na několik dlaždic
2. Na každé dlaždici provedeme klasifikaci obrázku.
3. Dlaždice, u nichž je aktivace dostatečně vysoká, lze považovat za místa obsahující hledaný objekt.

![Naivní detekce objektů](../../../../../translated_images/cs/naive-detection.e7f1ba220ccd08c6.webp)

> *Obrázek z [cvičebního notebooku](ObjectDetection.ipynb)*

Tento přístup však není zdaleka ideální, protože algoritmus díky němu dokáže umístění ohraničujícího rámečku objektu určit jen velmi nepřesně. Abychom polohu určili přesněji, potřebujeme použít nějaký druh **regrese** k předpovědi souřadnic ohraničujících rámečků – a k tomu potřebujeme specifické datové sady.

## Regrese pro detekci objektů

[Tento blogový příspěvek](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) obsahuje skvělý a srozumitelný úvod do detekce tvarů.

## Datové sady pro detekci objektů

Při řešení této úlohy můžete narazit na následující datové sady:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 tříd
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 tříd, ohraničující rámečky a masky segmentace

![COCO](../../../../../translated_images/cs/coco-examples.71bc60380fa6cceb.webp)

## Metriky detekce objektů

### Průnik přes sjednocení

U klasifikace obrázků lze snadno změřit, jak dobře algoritmus funguje. U detekce objektů však musíme měřit jak správnost třídy, tak přesnost odhadnuté polohy ohraničujícího rámečku. Pro druhý případ používáme takzvaný **průnik přes sjednocení** (IoU), který měří, jak moc se dva rámečky (nebo dvě libovolné oblasti) překrývají.

![IoU](../../../../../translated_images/cs/iou_equation.9a4751d40fff4e11.webp)

> *Obrázek 2 z [tohoto skvělého blogového příspěvku o IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Myšlenka je jednoduchá – plochu průniku dvou útvarů vydělíme plochou jejich sjednocení. U dvou totožných oblastí by IoU bylo 1, zatímco u oblastí, které se vůbec nepřekrývají, by bylo 0. V ostatních případech nabývá hodnot od 0 do 1. Obvykle bereme v úvahu pouze ohraničující rámečky, jejichž IoU překračuje určitou hodnotu.

### Průměrná přesnost

Předpokládejme, že chceme změřit, jak dobře je rozpoznána daná třída objektů $C$ . K jejímu měření používáme metriky **Average Precision** , které se vypočítají takto:

1. Uvažujme křivku Precision-Recall, která zobrazuje přesnost v závislosti na hodnotě prahu detekce (od 0 do 1).
2. V závislosti na prahu bude v obrázku detekováno více či méně objektů a budou se lišit hodnoty přesnosti a úplnosti.
3. Křivka bude vypadat takto:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Obrázek z [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Průměrná přesnost pro danou třídu $C$ je plocha pod touto křivkou. Přesněji řečeno, osa úplnosti se obvykle rozdělí na 10 částí a přesnost se vypočítá jako průměr hodnot ve všech těchto bodech:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP a IoU

Budeme uvažovat pouze ty detekce, u nichž je IoU vyšší než určitá hodnota. Například u datové sady PASCAL VOC se obvykle předpokládá hodnota $\mbox{IoU Threshold} = 0.5$ , zatímco u COCO se AP měří pro různé hodnoty $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Obrázek z [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Průměrná střední přesnost – mAP

Hlavní metrika pro detekci objektů se nazývá **Mean Average Precision**, neboli **mAP**. Jde o hodnotu průměrné přesnosti zprůměrovanou přes všechny třídy objektů a někdy také přes $\mbox{IoU Threshold}$. Podrobněji je postup výpočtu **mAP** popsán
[v tomto blogovém příspěvku](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)a také [zde s ukázkami kódu](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Potlačení překrývajících se detekcí

Detektory obvykle předpovídají pro tentýž objekt několik překrývajících se rámečků. Aby se pro každý objekt zachoval jen jeden rámeček, téměř každý detektor končí krokem **potlačení překrývajících se detekcí** (NMS):

1. Seřaďte rámečky podle skóre spolehlivosti a ponechte ten nejlepší.
2. Vyřaďte všechny zbývající rámečky, které se s ponechaným rámečkem překrývají natolik, že jejich IoU překračuje zvolený práh (např. 0,5) – pravděpodobně popisují tentýž objekt.
3. Postup opakujte se zbývajícími rámečky.

Samostatný **práh skóre** odstraní rámečky s nízkou mírou spolehlivosti. Tyto dva parametry společně určují kompromis mezi přehlédnutými objekty a falešnými poplachy. IoU, NMS a AP si můžete sami implementovat v [notebooku PyTorch](ObjectDetectionPyTorch.ipynb).

## Různé přístupy k detekci objektů

Algoritmy detekce objektů lze rozdělit do dvou hlavních skupin:

* **Sítě pro navrhování oblastí** (R-CNN, Fast R-CNN, Faster R-CNN). Hlavní myšlenkou je generovat **oblasti zájmu** (ROI) a spouštět nad nimi CNN, která hledá maximální aktivaci. Je to trochu podobné naivnímu přístupu, s tím rozdílem, že oblasti zájmu se generují chytřeji. Jednou z hlavních nevýhod těchto metod je jejich pomalost, protože klasifikátor CNN musíme nad obrázkem spustit mnohokrát.
* **Jednoprůchodové** (YOLO, SSD, RetinaNet) metody. U těchto architektur navrhujeme síť tak, aby v jednom průchodu předpověděla třídy i oblasti zájmu.

### R-CNN: konvoluční síť založená na oblastech

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) využívá [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) k vytvoření hierarchické struktury oblastí ROI. Ty pak procházejí extraktory příznaků CNN a klasifikátory SVM, které určí třídu objektu, a lineární regresí, která určí *souřadnice ohraničujícího rámečku* . [Oficiální článek](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/cs/rcnn1.cae407020dfb1d1f.webp)

> *Obrázek z článku van de Sande et al., ICCV’11*

![RCNN-1](../../../../../translated_images/cs/rcnn2.2d9530bb83516484.webp)

> *Obrázky z [tohoto blogu](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN – Fast R-CNN

Tento přístup se podobá R-CNN, ale oblasti se určují až po aplikaci konvolučních vrstev.

![FRCNN](../../../../../translated_images/cs/f-rcnn.3cda6d9bb4188875.webp)

> Obrázek z [oficiálního článku](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Hlavní myšlenkou tohoto přístupu je použít neuronovou síť k předpovídání oblastí zájmu – takzvanou *síť pro navrhování oblastí*. [Článek](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/cs/faster-rcnn.8d46c099b87ef30a.webp)

> Obrázek z [oficiálního článku](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: plně konvoluční síť založená na oblastech

Tento algoritmus je ještě rychlejší než Faster R-CNN. Jeho hlavní myšlenka je následující:

1. Příznaky extrahujeme pomocí ResNet-101
1. Příznaky zpracovává **Position-Sensitive Score Map**. Každý objekt z $C$ tříd rozdělíme na $k\krát$ k
1. oblastí a síť učíme předpovídat části objektů. $k\krát$ k

![obrázek r-fcn](../../../../../translated_images/cs/r-fcn.13eb88158b99a3da.webp)

> Obrázek z [oficiálního článku](https://arxiv.org/abs/1605.06409)

### YOLO – You Only Look Once

YOLO je jednofázový algoritmus pracující v reálném čase. Jeho hlavní myšlenka je následující:

 * Obrázek se rozdělí na $S\krát$ S
 * oblastí **Pro každou oblast** CNN $předpoví$ n *možných objektů,* souřadnice ohraničujícího rámečku a *pravděpodobnost*=*spolehlivosti* * IoU.

 ![YOLO](../../../../../translated_images/cs/yolo.a2648ec82ee8bb4e.webp)

> Obrázek z [oficiálního článku](https://arxiv.org/abs/1506.02640)

### Další algoritmy

* RetinaNet: [oficiální článek](https://arxiv.org/abs/1708.02002)
   - [Implementace PyTorch v Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementace v Keras](https://github.com/fizyr/keras-retinanet)
   - [Detekce objektů pomocí RetinaNet](https://keras.io/examples/vision/retinanet/) v ukázkách Keras
* SSD (Single Shot Detector): [oficiální článek](https://arxiv.org/abs/1512.02325)

### Moderní detektory

Detekce objektů je rychle se rozvíjející obor a výše uvedené architektury tvoří základ metod používaných dnes:

* Rodina **YOLO** se od původní verze dále vyvíjela (YOLOv2, v3, ... a aktivně udržované modely [Ultralytics YOLO](https://docs.ultralytics.com/) modely). Tyto modely jsou oblíbené pro aplikace pracující v reálném čase a snadno se používají – stačí jen několik řádků Pythonu.
* **DETR** ([článek](https://arxiv.org/abs/2005.12872)) využívá transformátor k přímému předpovídání pevně velké *množiny* rámečků, takže nepotřebuje NMS ani ručně navržené návrhy oblastí. Předtrénované modely DETR jsou dostupné v knihovně [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Předtrénované detektory Faster R-CNN, RetinaNet, SSD a další, natrénované na COCO, jsou ihned k dispozici v [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). V praxi často začnete s takovým modelem a doladíte jej na vlastních datech.

## ✍️ Cvičení: Detekce objektů

Pokračujte v učení v následujících noteboocích:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) – naivní přístup založený na dlaždicích a jednoduchý model regrese ohraničujících rámečků v Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) – implementace IoU, potlačení překrývajících se detekcí a Average Precision od základu a spuštění předtrénovaného detektoru objektů `torchvision` na skutečném obrázku.

## Závěr

V této lekci jste si v rychlosti prošli různé způsoby, jak lze provádět detekci objektů!

## 🚀 Výzva

Projděte si tyto články a notebooky o YOLO a vyzkoušejte si je

* [Dobrý blogový příspěvek](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) popisující YOLO
 * [Oficiální web](https://pjreddie.com/darknet/yolo/)
 * Yolo: [implementace v Keras](https://github.com/experiencor/keras-yolo2), [podrobný notebook](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [implementace v Keras](https://github.com/experiencor/keras-yolo2), [podrobný notebook](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Kvíz po lekci](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Opakování a samostudium

* [Detekce objektů](https://tjmachinelearning.com/lectures/1718/obj/) od Nikhila Sardany
* [Dobré srovnání algoritmů detekce objektů](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Přehled algoritmů hlubokého učení pro detekci objektů](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Úvod do základních algoritmů detekce objektů krok za krokem](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementace Faster R-CNN v Pythonu pro detekci objektů](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Zadání: Detekce objektů](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->