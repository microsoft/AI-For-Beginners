# Znane architektury CNN

### VGG-16

VGG-16 to sieć, która w 2014 roku osiągnęła 92,7% dokładności w klasyfikacji ImageNet top-5. Ma następującą strukturę warstw:

![Warstwy ImageNet](../../../../../translated_images/pl/vgg-16-arch1.d901a5583b3a51ba.webp)

Jak widać, VGG ma tradycyjną architekturę piramidalną, czyli sekwencję warstw splotowych i warstw poolingowych.

![Piramida ImageNet](../../../../../translated_images/pl/vgg-16-arch.64ff2137f50dd49f.webp)

> Obraz z [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet to rodzina modeli zaproponowana przez Microsoft Research w 2015 roku. Główną ideą ResNet jest używanie **bloków rezydualnych**:

<img src="../../../../../translated_images/pl/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Obraz z [tego artykułu](https://arxiv.org/pdf/1512.03385.pdf)

Powodem zastosowania przejścia identycznościowego jest to, by nasza warstwa przewidywała **różnicę** między wynikiem poprzedniej warstwy a wyjściem bloku rezydualnego — stąd nazwa *rezydualny*. Te bloki są znacznie łatwiejsze w trenowaniu, a przez ułożenie wielu takich bloków można konstruować bardzo głębokie sieci (najczęstsze warianty to ResNet-50, ResNet-101 i ResNet-152, gdzie liczba oznacza liczbę warstw).

Można też myśleć o tej sieci jako o takiej, która potrafi dostosować swoją złożoność do zbioru danych. Początkowo, gdy zaczynasz trenować sieć, wartości wag są małe i większość sygnału przepływa przez warstwy przejścia identycznościowego. W miarę postępów treningu i wzrostu wartości wag rośnie znaczenie parametrów sieci, a sama sieć dostosowuje się, aby zapewnić moc reprezentacyjną potrzebną do poprawnej klasyfikacji obrazów treningowych.

### Google Inception

Architektura Google Inception rozwija tę ideę jeszcze dalej: każda warstwa sieci jest połączeniem kilku różnych ścieżek:

<img src="../../../../../translated_images/pl/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Obraz z [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Warto tu podkreślić rolę splotów 1x1, ponieważ na pierwszy rzut oka nie mają one sensu. Po co przesuwać po obrazie filtr 1x1? Trzeba jednak pamiętać, że filtry splotowe działają również na wielu kanałach głębi (pierwotnie — na kanałach kolorów RGB, a w kolejnych warstwach — na kanałach odpowiadających różnym filtrom), a splot 1x1 służy do mieszania tych kanałów wejściowych przy użyciu różnych trenowalnych wag. Można go również postrzegać jako zmniejszanie rozdzielczości (pooling) wzdłuż wymiaru kanałów.

Oto [dobry wpis na blogu](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) na ten temat oraz [oryginalny artykuł](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet to rodzina modeli o zmniejszonym rozmiarze, odpowiednich dla urządzeń mobilnych. Używaj ich, gdy masz ograniczone zasoby i możesz poświęcić nieco dokładności. Ich główną ideą jest tak zwany **splot separowalny głębiowo**, , który pozwala reprezentować filtry splotowe jako połączenie splotów przestrzennych i splotu 1x1 wzdłuż kanałów głębi. Znacznie zmniejsza to liczbę parametrów, dzięki czemu sieć jest mniejsza i łatwiej ją trenować na mniejszej ilości danych.

Oto [dobry wpis na blogu o MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Podsumowanie

W tym module poznano główną koncepcję stojącą za sieciami neuronowymi do widzenia komputerowego — sieci splotowe. Rzeczywiste architektury wykorzystywane do klasyfikacji obrazów, wykrywania obiektów, a nawet generowania obrazów, opierają się na CNN-ach, tyle że mają więcej warstw i stosują dodatkowe sztuczki treningowe.

## 🚀 Wyzwanie

W dołączonych notatnikach na końcu znajdują się wskazówki, jak uzyskać większą dokładność. Przeprowadź kilka eksperymentów i sprawdź, czy uda Ci się ją poprawić.

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Powtórka i samodzielna nauka

Chociaż CNN-y są najczęściej używane w zadaniach związanych z widzeniem komputerowym, dobrze sprawdzają się też przy wyodrębnianiu wzorców o stałym rozmiarze. Na przykład w przypadku dźwięków możemy używać CNN-ów do wyszukiwania określonych wzorców w sygnale audio — w takim przypadku filtry byłyby jednowymiarowe (i taka CNN byłaby nazywana 1D-CNN). Czasami do wyodrębniania cech w przestrzeni wielowymiarowej stosuje się również 3D-CNN, na przykład do wykrywania określonych zdarzeń w filmie — CNN może wychwytywać pewne wzorce zmian cech w czasie. Zapoznaj się z innymi zadaniami, które można wykonywać za pomocą CNN-ów, i pogłęb swoją wiedzę na ich temat.

## [Zadanie](lab/README.md)

W tym laboratorium masz sklasyfikować różne rasy kotów i psów. Obrazy te są bardziej złożone i mają większe wymiary niż zbiór danych MNIST, a liczba klas przekracza 10.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->