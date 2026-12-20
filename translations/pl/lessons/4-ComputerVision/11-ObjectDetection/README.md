# Wykrywanie obiektów

Modele klasyfikacji obrazów, którymi zajmowaliśmy się do tej pory, przyjmowały obraz i zwracały wynik kategoryczny, na przykład klasę „cyfra” w problemie MNIST. W wielu przypadkach nie chcemy jednak tylko wiedzieć, że obraz przedstawia jakieś obiekty — chcemy móc określić ich dokładne położenie. Na tym właśnie polega **wykrywanie obiektów**.

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Wykrywanie obiektów](../../../../../translated_images/pl/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Obraz z [witryny internetowej YOLO v2](https://pjreddie.com/darknet/yolov2/)

## Naiwne podejście do wykrywania obiektów

Załóżmy, że chcemy znaleźć kota na obrazie. Bardzo naiwne podejście do wykrywania obiektów wyglądałoby następująco:

1. Podziel obraz na kilka kafelków
2. Przeprowadź klasyfikację obrazu na każdym kafelku.
3. Można uznać, że kafelki, dla których uzyskano wystarczająco wysoką aktywację, zawierają szukany obiekt.

![Naiwne wykrywanie obiektów](../../../../../translated_images/pl/naive-detection.e7f1ba220ccd08c6.webp)

> *Obraz z [zeszytu ćwiczeń](ObjectDetection.ipynb)*

Takie podejście jest jednak dalekie od ideału, ponieważ pozwala algorytmowi określić ramkę ograniczającą obiekt tylko w bardzo przybliżeniu. Aby precyzyjniej określić położenie, musimy zastosować pewien rodzaj **regresji** do przewidywania współrzędnych ramek ograniczających — a do tego potrzebujemy odpowiednich zbiorów danych.

## Regresja w wykrywaniu obiektów

[Ten wpis na blogu](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) zawiera świetne, przystępne wprowadzenie do wykrywania kształtów.

## Zbiory danych do wykrywania obiektów

Do tego zadania możesz natknąć się na następujące zbiory danych:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) – 20 klas
* [COCO](http://cocodataset.org/#home) – Common Objects in Context. 80 klas, ramki ograniczające i maski segmentacji

![COCO](../../../../../translated_images/pl/coco-examples.71bc60380fa6cceb.webp)

## Metryki wykrywania obiektów

### Intersection over Union

W przypadku klasyfikacji obrazów łatwo zmierzyć skuteczność algorytmu, ale przy wykrywaniu obiektów musimy ocenić zarówno poprawność klasy, jak i dokładność wyznaczonego położenia ramki ograniczającej. Do oceny tej drugiej cechy używamy tak zwanej miary **Intersection over Union** (IoU), która mierzy, jak dobrze na siebie zachodzą dwa obszary (lub dwa dowolne obszary) .

![IoU](../../../../../translated_images/pl/iou_equation.9a4751d40fff4e11.webp)

> *Rysunek 2 z [tego świetnego wpisu na blogu o IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Pomysł jest prosty — dzielimy pole części wspólnej dwóch figur przez pole ich sumy. Dla dwóch identycznych obszarów IoU wynosi 1, a dla całkowicie rozłącznych — 0. W pozostałych przypadkach przyjmuje wartości od 0 do 1. Zazwyczaj uwzględniamy tylko te ramki ograniczające, dla których IoU przekracza określoną wartość.

### Średnia precyzja

Załóżmy, że chcemy zmierzyć, jak dobrze rozpoznawana jest dana klasa obiektów $C$ . Do pomiaru używamy metryki **Average Precision** , którą oblicza się w następujący sposób:

1. Rozważmy krzywą precyzji i czułości, która pokazuje dokładność w zależności od wartości progu detekcji (od 0 do 1).
2. W zależności od progu wykryjemy na obrazie więcej lub mniej obiektów, a wartości precyzji i czułości będą różne.
3. Krzywa będzie wyglądać następująco:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Obraz z [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Średnia precyzja dla danej klasy $C$ to pole pod tą krzywą. Dokładniej: oś czułości jest zazwyczaj dzielona na 10 części, a precyzję uśrednia się dla wszystkich tych punktów:

$$
AP = {1\nad11}\suma_{i=0}^{10}\mbox{Precyzja}(\mbox{Czułość}={i\nad10})
$$

### AP i IoU

Uwzględnimy tylko te detekcje, dla których IoU przekracza określoną wartość. Na przykład w zbiorze danych PASCAL VOC zazwyczaj przyjmuje się $\mbox{Próg IoU} = 0.5$ , natomiast w COCO AP mierzy się dla różnych wartości $\mbox{Progu IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Obraz z [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Średnia z Average Precision — mAP

Główna metryka wykrywania obiektów to **Mean Average Precision**, czyli **mAP**. Jest to wartość Average Precision uśredniona dla wszystkich klas obiektów, a czasem także dla $\mbox{Progu IoU}$. Bardziej szczegółowy opis obliczania **mAP** znajdziesz
[w tym wpisie na blogu](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), a także [tutaj, w przykładach kodu](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Tłumienie niemaksymalnych wyników

Detektory zwykle przewidują kilka nakładających się ramek dla tego samego obiektu. Aby pozostawić tylko jedną ramkę dla każdego obiektu, prawie każdy detektor kończy działanie etapem **tłumienia niemaksymalnych wyników** (NMS):

1. Posortuj ramki według poziomu pewności i zachowaj tę z najwyższym wynikiem.
2. Odrzuć wszystkie pozostałe ramki, które nakładają się na zachowaną ramkę przy IoU powyżej ustalonego progu (np. 0,5) — najprawdopodobniej opisują ten sam obiekt.
3. Powtórz czynność dla pozostałych ramek.

Osobny **próg wyniku** usuwa ramki o niskim poziomie pewności. Te dwa parametry kontrolują łącznie kompromis między pominiętymi obiektami a fałszywymi alarmami. Możesz samodzielnie zaimplementować IoU, NMS i AP w [zeszycie PyTorch](ObjectDetectionPyTorch.ipynb).

## Różne podejścia do wykrywania obiektów

Istnieją dwie główne grupy algorytmów wykrywania obiektów:

* **sieci propozycji regionów** (R-CNN, Fast R-CNN, Faster R-CNN). Głównym pomysłem jest generowanie **obszarów zainteresowania** (ROI) i uruchamianie CNN na każdym z nich w poszukiwaniu maksymalnej aktywacji. Przypomina to nieco naiwne podejście, z tą różnicą, że ROI są generowane w bardziej przemyślany sposób. Jedną z głównych wad tych metod jest ich powolność, ponieważ klasyfikator CNN musi wielokrotnie przetwarzać obraz.
* **jednoprzebiegowe** (YOLO, SSD, RetinaNet) metody. W tych architekturach projektujemy sieć tak, aby w jednym przebiegu przewidywała zarówno klasy, jak i ROI.

### R-CNN: konwolucyjna sieć neuronowa oparta na regionach

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) wykorzystuje [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) do wygenerowania hierarchicznej struktury regionów ROI, które następnie przechodzą przez ekstraktory cech CNN i klasyfikatory SVM w celu określenia klasy obiektu, a także przez regresję liniową w celu wyznaczenia *współrzędnych ramki ograniczającej* . [Oficjalna praca naukowa](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/pl/rcnn1.cae407020dfb1d1f.webp)

> *Obraz z pracy van de Sande i in., ICCV’11*

![RCNN-1](../../../../../translated_images/pl/rcnn2.2d9530bb83516484.webp)

> *Obrazy z [tego bloga](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN — Fast R-CNN

To podejście jest podobne do R-CNN, ale regiony są wyznaczane po zastosowaniu warstw konwolucyjnych.

![FRCNN](../../../../../translated_images/pl/f-rcnn.3cda6d9bb4188875.webp)

> Obraz z [oficjalnej pracy naukowej](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Głównym pomysłem tego podejścia jest wykorzystanie sieci neuronowej do przewidywania ROI, czyli tak zwanej *sieci propozycji regionów*. [Praca naukowa](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/pl/faster-rcnn.8d46c099b87ef30a.webp)

> Obraz z [oficjalnej pracy naukowej](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: w pełni konwolucyjna sieć oparta na regionach

Ten algorytm jest jeszcze szybszy niż Faster R-CNN. Główny pomysł jest następujący:

1. Ekstrahujemy cechy za pomocą ResNet-101
1. Cechy są przetwarzane przez **mapę wyników uwzględniającą położenie**. Każdy obiekt z $C$ klas jest dzielony na $k\razy k$ regionów, a sieć jest trenowana do przewidywania części obiektów.
1. Dla każdej części z $k\razy k$ regionów wszystkie sieci głosują na klasy obiektów, a wybierana jest klasa z największą liczbą głosów.

![Obraz r-fcn](../../../../../translated_images/pl/r-fcn.13eb88158b99a3da.webp)

> Obraz z [oficjalnej pracy naukowej](https://arxiv.org/abs/1605.06409)

### YOLO — You Only Look Once

YOLO to jednoprzebiegowy algorytm działający w czasie rzeczywistym. Główny pomysł jest następujący:

 * Obraz jest dzielony na $S\razy S$ regionów
 * Dla każdego regionu **CNN** przewiduje $n$ możliwych obiektów, *współrzędne ramek ograniczających oraz* współrzędne ramek ograniczających i *prawdopodobieństwo*=*pewności* * IoU.

 ![YOLO](../../../../../translated_images/pl/yolo.a2648ec82ee8bb4e.webp)

> Obraz z [oficjalnej pracy naukowej](https://arxiv.org/abs/1506.02640)

### Inne algorytmy

* RetinaNet: [oficjalna praca naukowa](https://arxiv.org/abs/1708.02002)
   - [Implementacja PyTorch w Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Implementacja Keras](https://github.com/fizyr/keras-retinanet) (historyczna, nieaktualizowana od marca 2023 r.)
   - [Wykrywanie obiektów za pomocą RetinaNet](https://keras.io/examples/vision/retinanet/) w przykładach Keras
* SSD (detektor Single Shot): [oficjalna praca naukowa](https://arxiv.org/abs/1512.02325)

### Nowoczesne detektory

Wykrywanie obiektów to szybko rozwijająca się dziedzina, a opisane wyżej architektury stanowią podstawę współczesnych rozwiązań:

* Rodzina **YOLO** była stale rozwijana i znacznie wykracza już poza pierwotną wersję (YOLOv2, v3, ... oraz rozwijane modele [Ultralytics YOLO](https://docs.ultralytics.com/) modele). Są popularne w zastosowaniach działających w czasie rzeczywistym i łatwe w użyciu — wystarczy kilka linijek kodu Python.
* **DETR** ([praca naukowa](https://arxiv.org/abs/2005.12872)) wykorzystuje transformator do bezpośredniego przewidywania zestawu ramek o stałym rozmiarze *zestawu* , dzięki czemu nie wymaga NMS ani ręcznie projektowanych propozycji regionów. Wstępnie wytrenowane modele DETR są dostępne w bibliotece [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* Wstępnie wytrenowane detektory Faster R-CNN, RetinaNet, SSD i inne, trenowane na zbiorze COCO, są dostępne od razu w [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). W praktyce często zaczyna się od takiego modelu i dostraja go do własnych danych.

## ✍️ Ćwiczenia: wykrywanie obiektów

Kontynuuj naukę, korzystając z poniższych zeszytów:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) — naiwne podejście oparte na kafelkach i prosty model regresji ramek ograniczających w Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) — zaimplementuj od podstaw IoU, tłumienie niemaksymalnych wyników i Average Precision, a następnie uruchom wstępnie wytrenowany detektor obiektów `torchvision` na rzeczywistym obrazie.

## Podsumowanie

W tej lekcji zapoznałeś się w ekspresowym tempie z różnymi sposobami wykrywania obiektów!

## 🚀 Wyzwanie

Przeczytaj te artykuły i zeszyty dotyczące YOLO. Mają one charakter historyczny: omawiają pierwotne YOLO i YOLOv2 oraz wykorzystują kod z czasów Keras 2 i TensorFlow 1, który nie był aktualizowany od 2023 r. Czytaj je, aby zrozumieć koncepcje, a nie po to, by uruchamiać kod. Jeśli chcesz samodzielnie wypróbować detektor, użyj wstępnie wytrenowanych modeli torchvision w zeszycie [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) lub aktualizowanych [modeli Ultralytics YOLO](https://docs.ultralytics.com/models/) .

* [Dobry wpis na blogu](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) opisujący YOLO (2018)
 * [Oficjalna witryna](https://pjreddie.com/darknet/yolo/)
 * Yolo: [implementacja Keras](https://github.com/experiencor/keras-yolo2) (historyczna, ostatnia aktualizacja w marcu 2023 r.), [zeszyt z instrukcją krok po kroku](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [implementacja Keras](https://github.com/experiencor/keras-yolo2) (historyczna), [zeszyt z instrukcją krok po kroku](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Powtórka i samodzielna nauka

* [Wykrywanie obiektów](https://tjmachinelearning.com/lectures/1718/obj/) autorstwa Nikhila Sardany
* [Dobre porównanie algorytmów wykrywania obiektów](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Przegląd algorytmów głębokiego uczenia do wykrywania obiektów](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Wprowadzenie krok po kroku do podstawowych algorytmów wykrywania obiektów](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementacja Faster R-CNN w Pythonie do wykrywania obiektów](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Zadanie: Wykrywanie obiektów](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->