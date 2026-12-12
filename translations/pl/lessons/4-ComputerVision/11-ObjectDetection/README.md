# Wykrywanie obiektów

Omawiane dotąd modele klasyfikacji obrazów przyjmowały obraz i zwracały wynik kategorialny, na przykład klasę „cyfra” w zadaniu MNIST. W wielu przypadkach nie chcemy jednak tylko wiedzieć, że na zdjęciu są obiekty — chcemy móc określić ich dokładne położenie. Właśnie tym zajmuje się **wykrywanie obiektów**.

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Wykrywanie obiektów](../../../../../translated_images/pl/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Obraz z [witryny YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Proste podejście do wykrywania obiektów

Załóżmy, że chcemy znaleźć kota na zdjęciu. Bardzo proste podejście do wykrywania obiektów wyglądałoby następująco:

1. Podziel zdjęcie na kilka kafelków
2. Uruchom klasyfikację obrazu dla każdego kafelka.
3. Można uznać, że kafelki, dla których uzyskano dostatecznie wysoką aktywację, zawierają poszukiwany obiekt.

![Proste wykrywanie obiektów](../../../../../translated_images/pl/naive-detection.e7f1ba220ccd08c6.webp)

> *Obraz z [zeszytu ćwiczeń](ObjectDetection.ipynb)*

Takie podejście jest jednak dalekie od ideału, ponieważ pozwala algorytmowi jedynie bardzo niedokładnie określić ramkę ograniczającą obiekt. Aby precyzyjniej określić jego położenie, musimy użyć pewnego rodzaju **regresji** do przewidywania współrzędnych ramek ograniczających — a do tego potrzebujemy specjalnych zbiorów danych.

## Regresja w wykrywaniu obiektów

[Ten wpis na blogu](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) zawiera świetne, przystępne wprowadzenie do wykrywania kształtów.

## Zbiory danych do wykrywania obiektów

W tym zadaniu możesz natknąć się na następujące zbiory danych:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) — 20 klas
* [COCO](http://cocodataset.org/#home) — Common Objects in Context. 80 klas, ramki ograniczające i maski segmentacji

![COCO](../../../../../translated_images/pl/coco-examples.71bc60380fa6cceb.webp)

## Metryki wykrywania obiektów

### Intersection over Union

W przypadku klasyfikacji obrazów łatwo zmierzyć skuteczność algorytmu. Przy wykrywaniu obiektów musimy natomiast ocenić zarówno poprawność klasy, jak i precyzję przewidywanego położenia ramki ograniczającej. W tym drugim przypadku używamy tak zwanej miary **Intersection over Union** (IoU), która mierzy, jak bardzo dwie ramki (lub dwa dowolne obszary) nakładają się na siebie.

![IoU](../../../../../translated_images/pl/iou_equation.9a4751d40fff4e11.webp)

> *Rysunek 2 z [tego świetnego wpisu na blogu o IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Pomysł jest prosty — dzielimy pole części wspólnej dwóch figur przez pole ich sumy. Dla dwóch identycznych obszarów IoU wynosi 1, a dla obszarów całkowicie rozłącznych — 0. W pozostałych przypadkach przyjmuje wartości od 0 do 1. Zazwyczaj uwzględniamy tylko te ramki ograniczające, dla których IoU przekracza określoną wartość.

### Średnia precyzja

Załóżmy, że chcemy zmierzyć, jak dobrze rozpoznawana jest dana klasa obiektów $C$ . Do pomiaru używamy metryki **Average Precision** , którą oblicza się następująco:

1. Rozważmy krzywą precyzji i czułości, która pokazuje dokładność w zależności od wartości progu wykrywania (od 0 do 1).
2. W zależności od progu wykryjemy na obrazie mniej lub więcej obiektów, a wartości precyzji i czułości będą różne.
3. Krzywa będzie wyglądać następująco:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Obraz z [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Średnia precyzja dla danej klasy $C$ to pole pod tą krzywą. Dokładniej, oś czułości jest zazwyczaj podzielona na 10 części, a precyzję uśrednia się dla wszystkich tych punktów:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP i IoU

Uwzględniamy tylko te detekcje, dla których IoU przekracza określoną wartość. Na przykład w zbiorze danych PASCAL VOC zazwyczaj przyjmuje się $\mbox{próg IoU} = 0.5$ , natomiast w COCO AP mierzy się dla różnych wartości $\mbox{progu IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Obraz z [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Mean Average Precision — mAP

Główna metryka wykrywania obiektów nosi nazwę **Mean Average Precision**, lub **mAP**. Jest to wartość Average Precision uśredniona dla wszystkich klas obiektów, a czasem również dla $\mbox{progu IoU}$. Szczegółowy opis obliczania **mAP** znajduje się
[w tym wpisie na blogu](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), a także [tutaj, wraz z przykładami kodu](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Tłumienie niemaksymalnych wartości

Detektory zazwyczaj przewidują kilka nakładających się ramek dla tego samego obiektu. Aby pozostawić tylko jedną ramkę na obiekt, prawie każdy detektor kończy działanie etapem **tłumienia niemaksymalnych wartości** (NMS):

1. Posortuj ramki według współczynnika pewności i zachowaj najlepszą.
2. Odrzuć pozostałe ramki, które nakładają się na zachowaną ramkę przy IoU powyżej ustalonego progu (np. 0.5) — najprawdopodobniej opisują ten sam obiekt.
3. Powtórz dla pozostałych ramek.

Osobny **próg wyniku** usuwa ramki o niskim poziomie pewności. Te dwa parametry pozwalają kontrolować kompromis między pominiętymi obiektami a fałszywymi alarmami. Możesz samodzielnie zaimplementować IoU, NMS i AP w [zeszycie PyTorch](ObjectDetectionPyTorch.ipynb).

## Różne podejścia do wykrywania obiektów

Algorytmy wykrywania obiektów można ogólnie podzielić na dwie grupy:

* **sieci propozycji regionów** (R-CNN, Fast R-CNN, Faster R-CNN). Ich główną ideą jest generowanie **obszarów zainteresowania** (ROI) i uruchamianie na nich CNN w poszukiwaniu maksymalnej aktywacji. Przypomina to nieco proste podejście, z tą różnicą, że obszary ROI są generowane w bardziej przemyślany sposób. Jedną z głównych wad tych metod jest ich powolność, ponieważ klasyfikator CNN musi wielokrotnie przetwarzać obraz.
* **jednoprzebiegowe** (YOLO, SSD, RetinaNet) . W tych architekturach projektujemy sieć tak, aby w jednym przebiegu przewidywała zarówno klasy, jak i obszary ROI.

### R-CNN: konwolucyjna sieć neuronowa oparta na regionach

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) wykorzystuje [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) do generowania hierarchicznej struktury obszarów ROI, które następnie są przetwarzane przez ekstraktory cech CNN i klasyfikatory SVM w celu określenia klasy obiektu, a także przez regresję liniową w celu wyznaczenia współrzędnych *ramki ograniczającej* . [Oficjalna publikacja](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/pl/rcnn1.cae407020dfb1d1f.webp)

> *Obraz z pracy van de Sande i in., ICCV’11*

![RCNN-1](../../../../../translated_images/pl/rcnn2.2d9530bb83516484.webp)

> *Obrazy z [tego wpisu na blogu](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN — Fast R-CNN

To podejście jest podobne do R-CNN, ale obszary są wyznaczane po zastosowaniu warstw konwolucyjnych.

![FRCNN](../../../../../translated_images/pl/f-rcnn.3cda6d9bb4188875.webp)

> Obraz z [oficjalnej publikacji](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Główną ideą tego podejścia jest użycie sieci neuronowej do przewidywania obszarów ROI — tak zwanej *sieci propozycji regionów*. [Publikacja](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/pl/faster-rcnn.8d46c099b87ef30a.webp)

> Obraz z [oficjalnej publikacji](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: w pełni konwolucyjna sieć oparta na regionach

Ten algorytm jest jeszcze szybszy niż Faster R-CNN. Jego główna idea jest następująca:

1. Wyodrębniamy cechy za pomocą ResNet-101
1. Cechy są przetwarzane przez **mapę wyników wrażliwą na położenie**. Każdy obiekt spośród $C$ klas jest dzielony na $k\razy k$ obszarów, a my uczymy sieć przewidywania części obiektów.
1. Dla każdej części z $k\razy k$ obszarów wszystkie sieci głosują na klasy obiektów, a wybierana jest klasa z największą liczbą głosów.

![obraz r-fcn](../../../../../translated_images/pl/r-fcn.13eb88158b99a3da.webp)

> Obraz z [oficjalnej publikacji](https://arxiv.org/abs/1605.06409)

### YOLO — You Only Look Once

YOLO to jednoprzebiegowy algorytm działający w czasie rzeczywistym. Jego główna idea jest następująca:

 * Obraz jest dzielony na $S\razy S$ obszarów
 * Dla każdego obszaru **CNN** przewiduje $n$ potencjalnych obiektów, *współrzędne* ramki ograniczającej oraz *prawdopodobieństwo*=*pewności* * IoU.

 ![YOLO](../../../../../translated_images/pl/yolo.a2648ec82ee8bb4e.webp)

> Obraz z [oficjalnej publikacji](https://arxiv.org/abs/1506.02640)

### Inne algorytmy

* RetinaNet: [oficjalna publikacja](https://arxiv.org/abs/1708.02002)
   - [Implementacja PyTorch w Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementacja Keras](https://github.com/fizyr/keras-retinanet)
   - [Wykrywanie obiektów za pomocą RetinaNet](https://keras.io/examples/vision/retinanet/) w przykładach Keras
* SSD (Single Shot Detector): [oficjalna publikacja](https://arxiv.org/abs/1512.02325)

### Nowoczesne detektory

Wykrywanie obiektów to szybko rozwijająca się dziedzina, a powyższe architektury stanowią podstawę stosowanych obecnie rozwiązań:

* Rodzina **YOLO** rozwijała się, znacznie wykraczając poza pierwotną wersję (YOLOv2, v3, ... oraz rozwijane [Ultralytics YOLO](https://docs.ultralytics.com/) modele). Modele te są popularne w zastosowaniach czasu rzeczywistego i łatwe w użyciu — wystarczy kilka linijek kodu w Pythonie.
* **DETR** ([publikacja](https://arxiv.org/abs/2005.12872)) wykorzystuje transformator do bezpośredniego przewidywania zbioru ramek o stałym rozmiarze *zbioru* , dzięki czemu nie wymaga NMS ani ręcznie projektowanych propozycji regionów. Wstępnie wytrenowane modele DETR są dostępne w bibliotece [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Wstępnie wytrenowane detektory Faster R-CNN, RetinaNet, SSD i inne, uczone na zbiorze COCO, są od razu dostępne w [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). W praktyce często zaczyna się od takiego modelu, a następnie dostraja go do własnych danych.

## ✍️ Ćwiczenia: wykrywanie obiektów

Kontynuuj naukę, korzystając z następujących zeszytów:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) — proste podejście oparte na kafelkach oraz podstawowy model regresji ramek ograniczających w Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) — zaimplementuj od podstaw IoU, tłumienie niemaksymalnych wartości i Average Precision, a następnie uruchom wstępnie wytrenowany detektor obiektów `torchvision` na rzeczywistym obrazie.

## Podsumowanie

W tej lekcji poznano w skrócie różne sposoby wykrywania obiektów!

## 🚀 Wyzwanie

Przeczytaj te artykuły i zeszyty dotyczące YOLO, a następnie wypróbuj je samodzielnie

* [Dobry wpis na blogu](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) opisujący YOLO
 * [Oficjalna witryna](https://pjreddie.com/darknet/yolo/)
 * Yolo: [implementacja Keras](https://github.com/experiencor/keras-yolo2), [zeszyt z instrukcją krok po kroku](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [implementacja Keras](https://github.com/experiencor/keras-yolo2), [zeszyt z instrukcją krok po kroku](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Powtórka i samodzielna nauka

* [Wykrywanie obiektów](https://tjmachinelearning.com/lectures/1718/obj/) autorstwa Nikhila Sardany
* [Dobre porównanie algorytmów wykrywania obiektów](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Przegląd algorytmów głębokiego uczenia do wykrywania obiektów](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Wprowadzenie krok po kroku do podstawowych algorytmów wykrywania obiektów](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementacja Faster R-CNN w Pythonie do wykrywania obiektów](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Zadanie: wykrywanie obiektów](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->