# Konwolucyjne sieci neuronowe

Widzieliśmy już, że sieci neuronowe całkiem dobrze radzą sobie z obrazami, a nawet perceptron jednowarstwowy potrafi rozpoznawać odręcznie zapisane cyfry ze zbioru MNIST z zadowalającą dokładnością. Zbiór MNIST jest jednak bardzo specyficzny: wszystkie cyfry są wyśrodkowane na obrazie, co upraszcza zadanie.

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ai/quiz/13)

W prawdziwym życiu chcemy rozpoznawać obiekty na zdjęciu niezależnie od ich dokładnego położenia na obrazie. Widzenie komputerowe różni się od ogólnej klasyfikacji, ponieważ gdy próbujemy znaleźć określony obiekt na zdjęciu, przeszukujemy obraz w poszukiwaniu konkretnych **wzorców** i ich kombinacji. Na przykład, szukając kota, możemy najpierw szukać poziomych linii, które mogą tworzyć wąsy, a następnie określona kombinacja wąsów może nam powiedzieć, że faktycznie jest to zdjęcie kota. Ważne jest względne położenie i występowanie określonych wzorców, a nie ich dokładna pozycja na obrazie.

Do wyodrębniania wzorców wykorzystamy pojęcie **filtrów konwolucyjnych**. Jak wiadomo, obraz jest reprezentowany przez macierz 2D lub tensor 3D zawierający informacje o kolorach. Zastosowanie filtra oznacza, że bierzemy stosunkowo niewielką **macierz jądra filtra** i dla każdego piksela oryginalnego obrazu obliczamy średnią ważoną z sąsiednimi punktami. Możemy to sobie wyobrazić jako małe okienko przesuwające się po całym obrazie i uśredniające wszystkie piksele zgodnie z wagami w macierzy jądra filtra.

![Filtr krawędzi pionowych](../../../../../translated_images/pl/filter-vert.b7148390ca0bc356.webp) | ![Filtr krawędzi poziomych](../../../../../translated_images/pl/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Obraz: Dmitry Soshnikov

Na przykład, stosując do cyfr MNIST filtry krawędzi pionowych i poziomych o rozmiarze 3x3, możemy uzyskać uwydatnienie (np. wysokie wartości) w miejscach, w których na oryginalnym obrazie występują krawędzie pionowe i poziome. Tych dwóch filtrów można więc użyć do „wyszukiwania” krawędzi. Podobnie możemy zaprojektować różne filtry do wyszukiwania innych wzorców niskiego poziomu:

<img src="../../../../../translated_images/pl/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Obraz przedstawiający [bank filtrów Leunga-Malika](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Zamiast ręcznie projektować filtry do wyodrębniania pewnych wzorców, możemy jednak zaprojektować sieć tak, aby sama nauczyła się tych wzorców. To jedna z głównych idei stojących za CNN.

## Główne idee stojące za CNN

Działanie CNN opiera się na następujących ważnych założeniach:

* Filtry konwolucyjne mogą wyodrębniać wzorce
* Możemy zaprojektować sieć tak, aby filtry były automatycznie trenowane
* Tę samą metodę możemy wykorzystać do znajdowania wzorców w cechach wysokiego poziomu, a nie tylko na oryginalnym obrazie. Dzięki temu wyodrębnianie cech przez CNN odbywa się hierarchicznie: od kombinacji pikseli niskiego poziomu po kombinacje części obrazu wyższego poziomu.

![Hierarchiczne wyodrębnianie cech](../../../../../translated_images/pl/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Obraz z [artykułu autorstwa Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), opartego na [ich badaniach](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Ćwiczenia: Konwolucyjne sieci neuronowe

Przyjrzyjmy się dalej działaniu konwolucyjnych sieci neuronowych oraz temu, jak uzyskać filtry, które można trenować, wykonując zadania z odpowiednich notebooków:

* [Konwolucyjne sieci neuronowe — PyTorch](ConvNetsPyTorch.ipynb)
* [Konwolucyjne sieci neuronowe — TensorFlow](ConvNetsTF.ipynb)

## Architektura piramidalna

Większość CNN wykorzystywanych do przetwarzania obrazów ma tak zwaną architekturę piramidalną. Pierwsza warstwa konwolucyjna zastosowana do oryginalnych obrazów ma zazwyczaj stosunkowo niewielką liczbę filtrów (8-16), które odpowiadają różnym kombinacjom pikseli, takim jak poziome/i pionowe linie kresek. Na kolejnym poziomie zmniejszamy przestrzenny wymiar sieci i zwiększamy liczbę filtrów, co odpowiada większej liczbie możliwych kombinacji prostych cech. Wraz z każdą warstwą, w miarę zbliżania się do końcowego klasyfikatora, wymiary przestrzenne obrazu maleją, a liczba filtrów rośnie.

Jako przykład przyjrzyjmy się architekturze VGG-16, sieci, która w 2014 roku osiągnęła dokładność 92.7% w klasyfikacji ImageNet top-5:

![Warstwy ImageNet](../../../../../translated_images/pl/vgg-16-arch1.d901a5583b3a51ba.webp)

![Piramida ImageNet](../../../../../translated_images/pl/vgg-16-arch.64ff2137f50dd49f.webp)

> Obraz z [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Najbardziej znane architektury CNN

[Kontynuuj naukę o najbardziej znanych architekturach CNN](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->