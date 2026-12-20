# Segmentacja

Wcześniej poznaliśmy wykrywanie obiektów, które pozwala lokalizować obiekty na obrazie poprzez przewidywanie ich *ramek ograniczających*. Jednak w niektórych zadaniach potrzebujemy nie tylko ramek ograniczających, lecz także dokładniejszej lokalizacji obiektów. To zadanie nazywa się  **segmentacją**.

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentację można postrzegać jako **klasyfikację pikseli**, podczas gdy dla **każdego** piksela obrazu musimy przewidzieć jego klasę (*tło* będące jedną z klas). Istnieją dwa główne algorytmy segmentacji:

* **Segmentacja semantyczna** określa jedynie klasę piksela i nie rozróżnia różnych obiektów należących do tej samej klasy
* **Segmentacja instancji** dzieli klasy na poszczególne instancje.

Na przykład na ilustracji owce są różnymi obiektami w przypadku segmentacji instancji, ale w segmentacji semantycznej wszystkie owce są reprezentowane przez jedną klasę.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/pl/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Obraz pochodzi z [tego wpisu na blogu](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Istnieją różne architektury sieci neuronowych do segmentacji, ale wszystkie mają tę samą strukturę. Pod pewnymi względami przypomina ona poznany wcześniej autoenkoder, jednak zamiast rekonstruować oryginalny obraz, chcemy odtworzyć **maskę**. Sieć do segmentacji składa się zatem z następujących części:

* **Koder** wyodrębnia cechy z obrazu wejściowego
* **Dekoder** przekształca te cechy w **obraz maski**, o takim samym rozmiarze i liczbie kanałów odpowiadającej liczbie klas.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/pl/segm.92442f2cb42ff4fa.webp" width="80%">

> Obraz pochodzi z [tej publikacji](https://arxiv.org/pdf/2001.05566.pdf)

Warto wspomnieć zwłaszcza o funkcji straty stosowanej w segmentacji. W przypadku klasycznych autoenkoderów musimy zmierzyć podobieństwo dwóch obrazów i możemy w tym celu użyć błędu średniokwadratowego (MSE) . W segmentacji każdy piksel docelowego obrazu maski reprezentuje numer klasy (zakodowany one-hot wzdłuż trzeciego wymiaru), dlatego musimy używać funkcji straty przeznaczonych do klasyfikacji — entropii krzyżowej uśrednionej po wszystkich pikselach. Jeśli maska jest binarna, stosuje się **binarną funkcję straty entropii krzyżowej** (BCE) .

> ✅ Kodowanie one-hot to sposób przedstawienia etykiety klasy za pomocą wektora o długości równej liczbie klas. Zobacz [ten artykuł](https://datagy.io/sklearn-one-hot-encode/) na temat tej techniki.

## Segmentacja w obrazowaniu medycznym

W tej lekcji zobaczymy segmentację w praktyce, trenując sieć do rozpoznawania znamion barwnikowych (znanych również jako pieprzyki) na obrazach medycznych. Obrazy pochodzą z bazy dermoskopowych obrazów PH², opisanej w [pracy Mendonçy i współpracowników z 2013 roku](https://doi.org/10.1109/EMBC.2013.6610779). Poprzedni odnośnik do archiwum jest niedostępny, a aktualny autoryzowany sposób pobrania danych i jego warunki nie zostały zweryfikowane. Przed kontynuowaniem zapoznaj się z informacją o konfiguracji zbioru danych w jednym z notatników. Zbiór zawiera 200 obrazów przedstawiających trzy klasy: typowe znamię, atypowe znamię i czerniaka. Wszystkie obrazy zawierają również odpowiadającą im **maskę** wyznaczającą obrys znamienia.

> ✅ Ta technika szczególnie dobrze sprawdza się w tego typu obrazowaniu medycznym. Jakie inne zastosowania w świecie rzeczywistym przychodzą Ci do głowy?

<img alt="navi" src="../../../../../translated_images/pl/navi.2f20b727910110ea.webp"/>

> Obraz z bazy PH<sup>2</sup> (baza danych)

Wytrenujemy model do segmentowania dowolnego znamienia na tle otoczenia.

## ✍️ Ćwiczenia: segmentacja semantyczna

Otwórz poniższe notatniki, aby poznać różne architektury segmentacji semantycznej, poćwiczyć ich użycie i zobaczyć je w praktyce.

* [Segmentacja semantyczna w PyTorch](SemanticSegmentationPytorch.ipynb)
* [Segmentacja semantyczna w TensorFlow](SemanticSegmentationTF.ipynb)

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Podsumowanie

Segmentacja to bardzo skuteczna technika klasyfikacji obrazów, która wykracza poza ramki ograniczające i umożliwia klasyfikację na poziomie pikseli. Jest stosowana między innymi w obrazowaniu medycznym.

## 🚀 Wyzwanie

Segmentacja ciała to tylko jedno z typowych zadań, które możemy wykonywać na obrazach ludzi. Do innych ważnych zadań należą **wykrywanie szkieletu** i **wykrywanie pozy**. Wypróbuj bibliotekę [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) i sprawdź, jak można wykorzystać wykrywanie pozy.

## Powtórka i samodzielna nauka

Ten [artykuł w Wikipedii](https://wikipedia.org/wiki/Image_segmentation) przedstawia dobry przegląd różnych zastosowań tej techniki. Dowiedz się samodzielnie więcej o poddziedzinach segmentacji instancji i segmentacji panoptycznej.

## [Zadanie](lab/README.md)

W tym laboratorium spróbuj wykonać **segmentację ludzkiego ciała** z użyciem [zbioru danych Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) z Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->