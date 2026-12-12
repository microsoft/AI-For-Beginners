# Sztuczki treningowe w deep learningu

Wraz ze wzrostem głębokości sieci neuronowych ich trenowanie staje się coraz większym wyzwaniem. Jednym z głównych problemów są tak zwane [zanikające gradienty](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) lub [eksplodujące gradienty](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Ten wpis](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) dobrze wprowadza w te problemy.

Aby efektywniej trenować głębokie sieci, można zastosować kilka technik.

## Utrzymywanie wartości w rozsądnym zakresie

Aby obliczenia numeryczne były stabilniejsze, chcemy się upewnić, że wszystkie wartości w naszej sieci neuronowej mieszczą się w rozsądnym zakresie, zwykle [-1..1] lub [0..1]. Nie jest to bardzo ścisły wymóg, ale natura obliczeń zmiennoprzecinkowych sprawia, że wartości o różnych rzędach wielkości nie mogą być dokładnie przetwarzane razem. Na przykład, jeśli dodamy 10<sup>-10</sup> i 10<sup>10</sup>, prawdopodobnie otrzymamy 10<sup>10</sup>, ponieważ mniejsza wartość zostanie „przekształcona” do tego samego rzędu wielkości co większa, przez co mantysa zostanie utracona.

Większość funkcji aktywacji ma nieliniowości w pobliżu [-1..1], dlatego warto przeskalować wszystkie dane wejściowe do zakresu [-1..1] lub [0..1] .

## Początkowa inicjalizacja wag

W idealnym przypadku chcemy, aby wartości pozostawały w tym samym zakresie po przejściu przez warstwy sieci. Dlatego ważne jest, by inicjalizować wagi w taki sposób, aby zachować rozkład wartości.

Rozkład normalny **N(0,1)** nie jest dobrym pomysłem, ponieważ jeśli mamy *n* wejść, odchylenie standardowe wartości wyjściowej wyniesie *&radic;n*, , a wartości prawdopodobnie wyjdą poza zakres [0..1] .

Często stosuje się następujące metody inicjalizacji:

 * Rozkład jednostajny -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** gwarantuje, że dla wejść o średniej równej 0 i odchyleniu standardowym równym 1 ta sama średnia/i odchylenie standardowe zostaną zachowane
 * **N(0,&radic;2/(n_in+n_out))** -- tak zwana **inicjalizacja Xaviera** (`glorot`), która pomaga utrzymać sygnały w odpowiednim zakresie podczas propagacji w przód i wstecz

## Normalizacja wsadowa

Nawet przy prawidłowej inicjalizacji wag mogą one podczas treningu stać się dowolnie duże lub małe, przez co sygnały wyjdą poza odpowiedni zakres. Możemy przywrócić sygnały do właściwego zakresu, stosując jedną z metod **normalizacji** . Istnieje ich kilka (normalizacja wag, normalizacja warstwy), ale najczęściej stosowana jest normalizacja wsadowa.

Pomysł **normalizacji wsadowej** polega na uwzględnieniu wszystkich wartości z minibatcha i przeprowadzeniu normalizacji (czyli odjęciu średniej i podzieleniu przez odchylenie standardowe) obliczonych na podstawie tych wartości. Jest ona zaimplementowana jako warstwa sieci, która wykonuje tę normalizację po zastosowaniu wag, ale przed funkcją aktywacji. Dzięki temu możemy uzyskać wyższą końcową dokładność i szybszy trening.

Oto [oryginalna praca](https://arxiv.org/pdf/1502.03167.pdf) na temat normalizacji wsadowej, [wyjaśnienie w Wikipedii](https://en.wikipedia.org/wiki/Batch_normalization)oraz [dobry wpis wprowadzający na blogu](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (oraz jego wersja [po rosyjsku](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** to interesująca technika, która podczas treningu losowo usuwa określony procent neuronów. Jest również zaimplementowana jako warstwa z jednym parametrem (określającym procent neuronów do usunięcia, zwykle 10–50%), a podczas treningu zeruje losowe elementy wektora wejściowego przed przekazaniem go do następnej warstwy.

Choć może się to wydawać dziwnym pomysłem, efekt dropout na treningu klasyfikatora cyfr MNIST można zobaczyć w [`Dropout.ipynb`](Dropout.ipynb) notatniku. Przyspiesza on trening i pozwala uzyskać większą dokładność przy mniejszej liczbie epok treningowych.

Efekt ten można wyjaśnić na kilka sposobów:

 * Można uznać go za losowy czynnik wstrząsający modelem, który wyprowadza optymalizację z minimum lokalnego
 * Można go uznać za *niejawną kombinację modeli*, , ponieważ podczas dropout trenujemy nieco inny model

> *Niektórzy mówią, że gdy pijana osoba próbuje się czegoś nauczyć, następnego ranka zapamięta to lepiej niż osoba trzeźwa, ponieważ mózg z nieprawidłowo działającymi neuronami lepiej przystosowuje się do uchwycenia sensu. Nigdy nie sprawdziliśmy na sobie, czy to prawda*

## Zapobieganie przeuczeniu

Jednym z bardzo ważnych aspektów deep learningu jest umiejętność zapobiegania [przeuczeniu](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Choć może kusić użycie bardzo rozbudowanego modelu sieci neuronowej, zawsze powinniśmy równoważyć liczbę parametrów modelu z liczbą próbek treningowych.

> Upewnij się, że rozumiesz pojęcie [przeuczenia](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) , które wprowadziliśmy wcześniej!

Istnieje kilka sposobów zapobiegania przeuczeniu:

 * Wczesne zatrzymanie -- ciągłe monitorowanie błędu na zbiorze walidacyjnym i przerwanie treningu, gdy błąd walidacyjny zaczyna rosnąć.
 * Jawna regularyzacja wag / Regularyzacja -- dodanie do funkcji straty dodatkowej kary za duże wartości bezwzględne wag, co zapobiega uzyskiwaniu przez model bardzo niestabilnych wyników
 * Uśrednianie modeli -- trenowanie kilku modeli, a następnie uśrednianie wyników. Pomaga to zmniejszyć wariancję.
 * Dropout (Niejawne uśrednianie modeli)

## Optymalizatory / Algorytmy treningowe

Kolejnym ważnym aspektem treningu jest wybór dobrego algorytmu treningowego. Chociaż klasyczny **spadek gradientowy** jest rozsądnym wyborem, czasami może być zbyt wolny lub powodować inne problemy.

W deep learningu stosujemy **stochastyczny spadek gradientowy** (SGD), czyli spadek gradientowy stosowany do minibatchy losowo wybranych ze zbioru treningowego. Wagi są aktualizowane według wzoru:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Pęd

W **SGD z pędem**, zachowujemy część gradientu z poprzednich kroków. Przypomina to poruszanie się z bezwładnością: gdy otrzymujemy uderzenie w innym kierunku, nasza trajektoria nie zmienia się od razu, lecz zachowuje część pierwotnego ruchu. Wprowadzamy tu kolejny wektor v, który reprezentuje *prędkość*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Parametr &gamma; określa, w jakim stopniu uwzględniamy bezwładność: &gamma;=0 odpowiada klasycznemu SGD; &gamma;=1 oznacza równanie czystego ruchu.

### Adam, Adagrad itd.

Ponieważ w każdej warstwie mnożymy sygnały przez pewną macierz W<sub>i</sub>, zależnie od ||W<sub>i</sub>||, gradient może zanikać i zbliżać się do 0 albo rosnąć bez ograniczeń. To istota problemu eksplodujących/i zanikających gradientów.

Jednym ze sposobów rozwiązania tego problemu jest uwzględnianie w równaniu jedynie kierunku gradientu i pominięcie jego wartości bezwzględnej, czyli

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), gdzie ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Ten algorytm nazywa się **Adagrad**. Inne algorytmy wykorzystujące ten sam pomysł to: **RMSProp**, **Adam**

> **Adam** jest uważany za bardzo wydajny algorytm w wielu zastosowaniach, więc jeśli nie masz pewności, którego użyć, wybierz Adam.

### Przycinanie gradientu

Przycinanie gradientu stanowi rozwinięcie powyższego pomysłu. Gdy ||&nabla;&lagran;|| &le; &theta;, w optymalizacji wag uwzględniamy oryginalny gradient, a gdy ||&nabla;&lagran;|| > &theta; — dzielimy gradient przez jego normę. Wartość &theta; to parametr; w większości przypadków możemy przyjąć &theta;=1 lub &theta;=10.

### Zmniejszanie współczynnika uczenia

Powodzenie treningu często zależy od parametru współczynnika uczenia &eta;. Logiczne jest założenie, że większe wartości &eta; przyspieszają trening, czego zwykle chcemy na początku, a mniejsza wartość &eta; pozwala dostroić sieć. Dlatego w większości przypadków chcemy zmniejszać &eta; w trakcie treningu.

Można to zrobić, mnożąc &eta; przez pewną liczbę (np. 0,98) po każdej epoce treningu albo stosując bardziej złożony **harmonogram współczynnika uczenia**.

## Różne architektury sieci

Wybór odpowiedniej architektury sieci do danego problemu może być trudny. Zwykle wybieramy architekturę, która sprawdziła się w konkretnym zadaniu (lub podobnym). Oto [dobry przegląd](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) architektur sieci neuronowych do widzenia komputerowego.

> Ważne jest, aby wybrać architekturę o wystarczającej mocy dla dostępnej liczby próbek treningowych. Wybór zbyt rozbudowanego modelu może prowadzić do [przeuczenia](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Innym dobrym rozwiązaniem jest użycie architektury, która automatycznie dostosowuje się do wymaganej złożoności. W pewnym stopniu **ResNet** oraz architektura **Inception** dostosowują się samodzielnie. [Więcej informacji o architekturach do widzenia komputerowego](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->