# Wstępnie wytrenowane sieci i uczenie transferowe

Trenowanie sieci CNN może zająć dużo czasu i wymaga dużej ilości danych. Znaczną część tego czasu pochłania jednak uczenie się najlepszych filtrów niskiego poziomu, których sieć może używać do wykrywania wzorców na obrazach. Pojawia się naturalne pytanie: czy możemy wykorzystać sieć neuronową wytrenowaną na jednym zbiorze danych i dostosować ją do klasyfikowania innych obrazów bez konieczności przeprowadzania pełnego procesu trenowania?

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ai/quiz/15)

To podejście nazywa się **uczeniem transferowym**, ponieważ przenosimy część wiedzy z jednego modelu sieci neuronowej do innego. W uczeniu transferowym zwykle zaczynamy od wstępnie wytrenowanego modelu, który wytrenowano na dużym zbiorze obrazów, takim jak **ImageNet**. Takie modele potrafią już dobrze wyodrębniać różne cechy z ogólnych obrazów, a w wielu przypadkach samo zbudowanie klasyfikatora na podstawie wyodrębnionych cech pozwala uzyskać dobry wynik.

> ✅ Uczenie transferowe to termin spotykany także w innych dziedzinach akademickich, takich jak edukacja. Oznacza proces wykorzystywania wiedzy z jednej dziedziny w innej.

## Wstępnie wytrenowane modele jako ekstraktory cech

Sieci konwolucyjne, o których mówiliśmy w poprzedniej sekcji, składały się z wielu warstw, z których każda miała wyodrębniać z obrazu pewne cechy — począwszy od niskopoziomowych kombinacji pikseli, (takich jak pozioma/pionowa linia lub kreska), aż po wyższego poziomu kombinacje cech odpowiadające takim elementom jak oko lub płomień. Jeśli wytrenujemy CNN na dostatecznie dużym zbiorze zróżnicowanych, ogólnych obrazów, sieć powinna nauczyć się wyodrębniać te wspólne cechy.

Zarówno Keras, jak i PyTorch zawierają funkcje pozwalające łatwo wczytać wagi wstępnie wytrenowanych sieci neuronowych dla popularnych architektur. Większość z nich wytrenowano na obrazach ze zbioru ImageNet. Najczęściej używane opisano na stronie [Architektury CNN](../07-ConvNets/CNN_Architectures.md) z poprzedniej lekcji. W szczególności warto rozważyć użycie jednego z następujących modeli:

* **VGG-16/VGG-19** to stosunkowo proste modele, które zapewniają dobrą dokładność, więc warto od nich zacząć, aby sprawdzić, jak działa uczenie transferowe. Są jednak duże (wagi VGG-16 zajmują około 500 MB), dlatego w rzeczywistych projektach nowsze modele, takie jak ResNet, często zapewniają lepszą dokładność w przeliczeniu na rozmiar.
* **ResNet** to rodzina modeli zaproponowana przez Microsoft Research w 2015 roku. Mają więcej warstw niż VGG, ale zwykle są dokładniejsze i wymagają mniejszej liczby parametrów.
* **MobileNet** to rodzina modeli o zmniejszonym rozmiarze, odpowiednich dla urządzeń mobilnych. Używaj ich, gdy masz ograniczone zasoby i możesz poświęcić nieco dokładności.

Oto przykładowe cechy wyodrębnione ze zdjęcia kota przez sieć VGG-16:

![Cechy wyodrębnione przez VGG-16](../../../../../translated_images/pl/features.6291f9c7ba3a0b95.webp)

## Zbiór danych Cats vs. Dogs

W tym przykładzie użyjemy zbioru danych [Cats and Dogs](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), który bardzo przypomina rzeczywisty scenariusz klasyfikowania obrazów.

## ✍️ Ćwiczenie: uczenie transferowe

Zobaczmy, jak działa uczenie transferowe, korzystając z odpowiednich notatników:

* [Uczenie transferowe — PyTorch](TransferLearningPyTorch.ipynb)
* [Uczenie transferowe — TensorFlow](TransferLearningTF.ipynb)

## Wizualizacja kota adwersarialnego

Wstępnie wytrenowana sieć neuronowa zawiera różne wzorce w swoim *mózgu*, w tym pojęcia **idealnego kota** (a także idealnego psa, idealnej zebry itp.). Ciekawie byłoby jakoś **zwizualizować ten obraz**. Nie jest to jednak proste, ponieważ wzorce są rozproszone w wagach całej sieci, a ponadto tworzą hierarchiczną strukturę.

Możemy zacząć od losowego obrazu, a następnie spróbować użyć techniki **optymalizacji metodą spadku gradientu** , aby dostosować ten obraz tak, by sieć zaczęła rozpoznawać w nim kota. 

![Pętla optymalizacji obrazu](../../../../../translated_images/pl/ideal-cat-loop.999fbb8ff306e044.webp)

Jeśli jednak tak zrobimy, otrzymamy coś bardzo podobnego do losowego szumu. Dzieje się tak, ponieważ *istnieje wiele sposobów, by skłonić sieć do uznania obrazu wejściowego za kota*, w tym takie, które nie mają sensu wizualnego. Obrazy te zawierają wiele wzorców typowych dla kota, ale nic nie wymusza na nich charakterystycznego wyglądu.

Aby poprawić wynik, możemy dodać do funkcji straty dodatkowy składnik, nazywany **stratą zmienności**. Jest to miara pokazująca, jak podobne są sąsiadujące piksele obrazu. Minimalizacja straty zmienności wygładza obraz i usuwa szum, dzięki czemu ujawniają się bardziej atrakcyjne wizualnie wzorce. Oto przykłady takich „idealnych” obrazów, które z dużym prawdopodobieństwem są klasyfikowane jako kot i zebra:

![Idealny kot](../../../../../translated_images/pl/ideal-cat.203dd4597643d6b0.webp) | ![Idealna zebra](../../../../../translated_images/pl/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Idealny kot* | *Idealna zebra*

Podobne podejście można zastosować do przeprowadzania tak zwanych **ataków adwersarialnych** na sieć neuronową. Załóżmy, że chcemy oszukać sieć neuronową i sprawić, by pies wyglądał jak kot. Jeśli weźmiemy obraz psa, który sieć rozpoznaje jako psa, możemy nieco go zmodyfikować za pomocą optymalizacji metodą spadku gradientu, aż sieć zacznie klasyfikować go jako kota:

![Zdjęcie psa](../../../../../translated_images/pl/original-dog.8f68a67d2fe0911f.webp) | ![Zdjęcie psa sklasyfikowanego jako kot](../../../../../translated_images/pl/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Oryginalne zdjęcie psa* | *Zdjęcie psa sklasyfikowanego jako kot*

Kod pozwalający odtworzyć powyższe wyniki znajdziesz w tym notatniku:

* [Idealny i adwersarialny kot — TensorFlow](AdversarialCat_TF.ipynb)
## Podsumowanie

Dzięki uczeniu transferowemu możesz szybko zbudować klasyfikator do własnego zadania klasyfikacji obiektów i uzyskać wysoką dokładność. Widać, że rozwiązywane przez nas coraz bardziej złożone zadania wymagają większej mocy obliczeniowej i nie dają się łatwo rozwiązać na CPU. W następnej jednostce spróbujemy użyć lżejszej implementacji, aby wytrenować ten sam model przy mniejszych zasobach obliczeniowych, uzyskując tylko nieznacznie niższą dokładność.

## 🚀 Wyzwanie

W dołączonych notatnikach na dole znajdziesz uwagi o tym, że uczenie transferowe działa najlepiej, gdy dane treningowe są w pewnym stopniu podobne do danych docelowych (na przykład przedstawiają nowy typ zwierzęcia). Poeksperymentuj z obrazami zupełnie nowych typów, aby sprawdzić, jak dobrze lub słabo działają modele wykorzystujące uczenie transferowe.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Powtórka i samodzielna nauka

Przeczytaj [TrainingTricks.md](TrainingTricks.md) , aby poszerzyć wiedzę o innych sposobach trenowania modeli.

## [Zadanie](lab/README.md)

W tym laboratorium użyjemy rzeczywistego zbioru danych [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) pets, zawierającego 37 ras kotów i psów, i zbudujemy klasyfikator wykorzystujący uczenie transferowe.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->