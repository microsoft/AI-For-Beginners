# Sztuczki w trenowaniu sieci głębokich

W miarę jak sieci neuronowe stają się coraz głębsze, ich trenowanie staje się coraz większym wyzwaniem. Jednym z głównych problemów są tak zwane [zanikające gradienty](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) lub [eksplodujące gradienty](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Ten wpis](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) dobrze wprowadza w te problemy.

Aby usprawnić trenowanie głębokich sieci, można zastosować kilka technik.

## Utrzymywanie wartości w rozsądnym przedziale

Aby zwiększyć stabilność obliczeń numerycznych, chcemy mieć pewność, że wszystkie wartości w naszej sieci neuronowej mieszczą się w rozsądnym zakresie, zazwyczaj [-1..1] lub [0..1]. Nie jest to bardzo rygorystyczny wymóg, ale obliczenia zmiennoprzecinkowe mają taką właściwość, że nie da się dokładnie wykonywać na nich wspólnych operacji, gdy ich wartości mają różne rzędy wielkości. Na przykład, jeśli dodamy 10<sup>-10</sup> i 10<sup>10</sup>, prawdopodobnie otrzymamy 10<sup>10</sup>, ponieważ mniejsza wartość zostanie „przekształcona” do tego samego rzędu wielkości co większa, a tym samym utracona zostanie mantysa.

Większość funkcji aktywacji ma nieliniowości w okolicach [-1..1], dlatego warto przeskalować wszystkie dane wejściowe do przedziału [-1..1] lub [0..1] .

## Początkowa inicjalizacja wag

Najlepiej, aby wartości mieściły się w tym samym zakresie po przejściu przez kolejne warstwy sieci. Dlatego ważne jest takie zainicjalizowanie wag, aby zachować rozkład wartości.

Rozkład normalny **N(0,1)** nie jest dobrym pomysłem, ponieważ jeśli mamy *n* wejść, odchylenie standardowe wartości wyjściowej wyniesie *&radic;n*, , a wartości prawdopodobnie wyjdą poza przedział [0..1] .

Często stosuje się następujące metody inicjalizacji:

 * Rozkład jednostajny -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** gwarantuje, że dla wejść o średniej równej 0 i odchyleniu standardowym równym 1 ta sama średnia/i odchylenie standardowe zostaną zachowane
 * **N(0,&radic;2/(n_in+n_out))** -- tak zwana **inicjalizacja Xavier** (`glorot`), która pomaga utrzymać sygnały w odpowiednim zakresie zarówno podczas propagacji w przód, jak i wstecznej

## Normalizacja wsadowa

Nawet przy prawidłowej inicjalizacji wag mogą one podczas trenowania stać się dowolnie duże lub małe, przez co sygnały wyjdą poza właściwy zakres. Możemy przywrócić właściwy zakres sygnałów, stosując jedną z technik **normalizacji** . Istnieje kilka takich technik (normalizacja wag, normalizacja warstw), ale najczęściej stosuje się normalizację wsadową.

Pomysł **normalizacji wsadowej** polega na uwzględnieniu wszystkich wartości w minigrupie i przeprowadzeniu normalizacji (czyli odjęciu średniej i podzieleniu przez odchylenie standardowe) obliczone na podstawie tych wartości. Jest ona zaimplementowana jako warstwa sieci, która przeprowadza normalizację po zastosowaniu wag, ale przed funkcją aktywacji. W rezultacie możemy uzyskać większą końcową dokładność i szybsze trenowanie.

Oto [oryginalny artykuł](https://arxiv.org/pdf/1502.03167.pdf) na temat normalizacji wsadowej, [wyjaśnienie w Wikipedii](https://en.wikipedia.org/wiki/Batch_normalization), a także [dobry wpis na blogu dla początkujących](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (oraz [jego rosyjska wersja](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** to interesująca technika, która podczas trenowania losowo wyłącza określony odsetek neuronów. Jest również zaimplementowana jako warstwa z jednym parametrem (określającym odsetek neuronów do wyłączenia, zazwyczaj 10%-50%), a podczas trenowania zeruje losowe elementy wektora wejściowego przed przekazaniem go do następnej warstwy.

Choć może się to wydawać dziwnym pomysłem, efekt dropout podczas trenowania klasyfikatora cyfr MNIST można zobaczyć w [`Dropout.ipynb`](Dropout.ipynb) notatniku. Przyspiesza to trenowanie i pozwala nam osiągnąć większą dokładność w mniejszej liczbie epok.

Efekt ten można wyjaśnić na kilka sposobów:

 * Można uznać, że jest to czynnik losowo zaburzający model, który wytrąca optymalizację z lokalnego minimum
 * Można też uznać to za *niejawne uśrednianie modeli*, , ponieważ podczas dropout trenujemy nieco inny model

> *Niektórzy twierdzą, że gdy pijana osoba próbuje się czegoś nauczyć, następnego ranka zapamięta to lepiej niż osoba trzeźwa, ponieważ mózg z częściowo niesprawnymi neuronami lepiej przystosowuje się do uchwycenia sensu. Nie sprawdzaliśmy, czy to prawda*

## Zapobieganie przeuczeniu

Jednym z bardzo ważnych aspektów uczenia głębokiego jest umiejętność zapobiegania [przeuczeniu](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Choć użycie bardzo zaawansowanego modelu sieci neuronowej może być kuszące, zawsze należy odpowiednio dobrać liczbę parametrów modelu do liczby próbek uczących.

> Upewnij się, że rozumiesz pojęcie [przeuczenia](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) które wprowadziliśmy wcześniej!

Istnieje kilka sposobów zapobiegania przeuczeniu:

 * Wczesne zatrzymanie -- ciągłe monitorowanie błędu na zbiorze walidacyjnym i przerwanie trenowania, gdy błąd walidacyjny zaczyna rosnąć.
 * Jawna regularyzacja wag / Regularyzacja -- dodanie do funkcji straty dodatkowej kary za duże wartości bezwzględne wag, co zapobiega uzyskiwaniu przez model bardzo niestabilnych wyników
 * Uśrednianie modeli -- trenowanie kilku modeli, a następnie uśrednienie wyników. Pomaga to zminimalizować wariancję.
 * Dropout (Niejawne uśrednianie modeli)

## Optymalizatory / Algorytmy trenowania

Kolejnym ważnym aspektem trenowania jest wybór odpowiedniego algorytmu. Klasyczny **spadek gradientowy** jest rozsądnym wyborem, ale czasami może działać zbyt wolno lub powodować inne problemy.

W uczeniu głębokim stosujemy **stochastyczny spadek gradientowy** (SGD), czyli spadek gradientowy stosowany do minigrup losowo wybieranych ze zbioru uczącego. Wagi są aktualizowane według wzoru:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Pęd

W metodzie **SGD z pędem**, zachowujemy część gradientu z poprzednich kroków. Przypomina to poruszanie się z bezwładnością: gdy otrzymujemy cios w innym kierunku, nasza trajektoria nie zmienia się natychmiast, lecz zachowuje część pierwotnego ruchu. Wprowadzamy tu dodatkowy wektor v, który reprezentuje *prędkość*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Parametr &gamma; określa, w jakim stopniu uwzględniamy bezwładność: &gamma;=0 odpowiada klasycznemu SGD; &gamma;=1 oznacza równanie czystego ruchu.

### Adam, Adagrad itp.

Ponieważ w każdej warstwie mnożymy sygnały przez pewną macierz W<sub>i</sub>, zależnie od ||W<sub>i</sub>||, gradient może zanikać i być bliski 0 albo rosnąć bez ograniczeń. Na tym polega problem eksplodujących i zanikających gradientów./Problem zanikających gradientów.

Jednym z rozwiązań tego problemu jest używanie w równaniu jedynie kierunku gradientu i pominięcie jego wartości bezwzględnej, czyli

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), gdzie ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Ten algorytm nazywa się **Adagrad**. Inne algorytmy wykorzystujące ten sam pomysł to: **RMSProp**, **Adam**

> **Adam** jest uznawany za bardzo wydajny algorytm w wielu zastosowaniach, więc jeśli nie masz pewności, którego użyć, wybierz Adam.

### Obcinanie gradientu

Obcinanie gradientu to rozszerzenie powyższego pomysłu. Gdy ||&nabla;&lagran;|| &le; &theta;, uwzględniamy oryginalny gradient przy optymalizacji wag, a gdy ||&nabla;&lagran;|| > &theta; -- dzielimy gradient przez jego normę. Tutaj &theta; to parametr; w większości przypadków możemy przyjąć &theta;=1 lub &theta;=10.

### Zmniejszanie współczynnika uczenia

Powodzenie trenowania często zależy od parametru współczynnika uczenia &eta;. Logiczne jest założenie, że większe wartości &eta; przyspieszają trenowanie, czego zwykle chcemy na jego początku, natomiast mniejsza wartość &eta; pozwala nam dostroić sieć. Dlatego w większości przypadków chcemy zmniejszać &eta; w trakcie trenowania.

Można to zrobić, mnożąc &eta; przez pewną liczbę (np. 0.98) po każdej epoce trenowania albo stosując bardziej złożony **harmonogram współczynnika uczenia**.

## Różne architektury sieci

Wybór odpowiedniej architektury sieci do danego problemu może być trudny. Zazwyczaj wybieramy architekturę, która sprawdziła się w konkretnym zadaniu (lub podobnym). Oto [dobry przegląd](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) architektur sieci neuronowych stosowanych w widzeniu komputerowym.

> Ważne jest, aby wybrać architekturę o wystarczającej mocy dla dostępnej liczby próbek uczących. Wybór zbyt zaawansowanego modelu może prowadzić do [przeuczenia](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Innym dobrym rozwiązaniem jest zastosowanie architektury, która automatycznie dostosowuje się do wymaganej złożoności. Do pewnego stopnia **ResNet** oraz architektura **Inception** dostosowują się samoczynnie. [Więcej informacji o architekturach stosowanych w widzeniu komputerowym](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->