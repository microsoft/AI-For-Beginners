# Wprowadzenie do sieci neuronowych. Perceptron wielowarstwowy

W poprzedniej sekcji poznaliśmy najprostszy model sieci neuronowej — perceptron jednowarstwowy, czyli liniowy model klasyfikacji dwóch klas.

W tej sekcji rozszerzymy ten model, tworząc bardziej elastyczne rozwiązanie, które pozwoli nam:

* przeprowadzać **klasyfikację wieloklasową** oprócz klasyfikacji dwuklasowej
* rozwiązywać **problemy regresji** oprócz problemów klasyfikacji
* oddzielać klasy, które nie są liniowo separowalne

Opracujemy również własny, modułowy framework w Pythonie, który pozwoli nam tworzyć różne architektury sieci neuronowych.

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalizacja uczenia maszynowego

Zacznijmy od sformalizowania problemu uczenia maszynowego. Załóżmy, że mamy zbiór danych treningowych **X** z etykietami **Y**, i musimy zbudować model *f* który będzie dokonywał jak najdokładniejszych predykcji. Jakość predykcji mierzy **funkcja straty** &lagran;. Często stosuje się następujące funkcje straty:

* W przypadku problemu regresji, gdy musimy przewidzieć liczbę, możemy użyć **błąd bezwzględny** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, albo **błąd kwadratowy** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* W przypadku klasyfikacji możemy mierzyć **stratę 0-1**, odsetek błędnych predykcji. W zwykłej klasyfikacji z jedną etykietą jest on równy 1 minus dokładność. Do trenowania za pomocą spadku gradientowego często zamiast tego stosuje się różniczkowalną funkcję straty, taką jak **strata logistyczna** jest powszechnie stosowana zamiast niej.

W przypadku perceptronu jednowarstwowego funkcja *f* była zdefiniowana jako funkcja liniowa *f(x)=wx+b* (gdzie *w* to macierz wag, *x* to wektor cech wejściowych, a *b* to wektor wyrazów wolnych). W różnych architekturach sieci neuronowych funkcja ta może przyjmować bardziej złożoną postać.

> W przypadku klasyfikacji często chcemy, aby wyjściem sieci były prawdopodobieństwa przypisane poszczególnym klasom. Aby przekształcić dowolne liczby w prawdopodobieństwa (na przykład znormalizować wyjście), często używamy funkcji **softmax** funkcji &sigma;, a funkcja *f* przyjmuje postać *f(x)=&sigma;(wx+b)*

W definicji funkcji *f* powyżej *w* i *b* nazywamy **parametrami** &theta;=⟨*w,b*⟩. Dla zbioru danych ⟨**X**,**Y**⟩, możemy obliczyć łączny błąd dla całego zbioru danych jako funkcję parametrów &theta;.

> ✅ **Celem trenowania sieci neuronowej jest minimalizacja błędu przez zmianę parametrów &theta;**

## Optymalizacja metodą spadku gradientowego

Istnieje dobrze znana metoda optymalizacji funkcji nazywana **spadkiem gradientowym**. Pomysł polega na tym, że możemy obliczyć pochodną (zwaną w przypadku wielu wymiarów **gradientem**) funkcji straty względem parametrów, a następnie zmieniać parametry tak, aby błąd malał. Można to sformalizować następująco:

* Zainicjuj parametry losowymi wartościami w<sup>(0)</sup>, b<sup>(0)</sup>
* Wielokrotnie powtarzaj następujący krok:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Podczas trenowania kroki optymalizacji powinny być obliczane z uwzględnieniem całego zbioru danych (pamiętaj, że strata jest obliczana jako suma dla wszystkich próbek treningowych). W praktyce jednak pobieramy małe fragmenty zbioru danych, nazywane **minipaczkami**, i obliczamy gradienty na podstawie podzbioru danych. Ponieważ za każdym razem podzbiór jest wybierany losowo, metodę tę nazywamy **stochastycznym spadkiem gradientowym** (SGD).

## Perceptrony wielowarstwowe i propagacja wsteczna

Jak widzieliśmy powyżej, sieć jednowarstwowa potrafi klasyfikować klasy liniowo separowalne. Aby zbudować bogatszy model, możemy połączyć kilka warstw sieci. Matematycznie oznaczałoby to, że funkcja *f* miałaby bardziej złożoną postać i byłaby obliczana w kilku krokach:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Tutaj &alpha; jest **nieliniową funkcją aktywacji**, &sigma; jest funkcją softmax, a parametry to &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algorytm spadku gradientowego pozostaje taki sam, ale obliczanie gradientów jest trudniejsze. Korzystając z reguły różniczkowania funkcji złożonej, możemy obliczyć pochodne w następujący sposób:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Reguła różniczkowania funkcji złożonej służy do obliczania pochodnych funkcji straty względem parametrów.

Zauważ, że lewa część wszystkich tych wyrażeń jest taka sama, możemy więc efektywnie obliczać pochodne, zaczynając od funkcji straty i przechodząc „wstecz” przez graf obliczeniowy. Takie obliczanie gradientu nazywa się **propagacją wsteczną**, lub „backprop”; optymalizator, taki jak spadek gradientowy, wykorzystuje następnie gradienty do aktualizacji parametrów.

<img alt="compute graph" src="../../../../../translated_images/pl/ComputeGraphGrad.4626252c0de03507.webp"/>

> Ilustracja: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Omówimy propagację wsteczną znacznie dokładniej w przykładzie w naszym notatniku.  

## Podsumowanie

Podczas tej lekcji zbudowaliśmy własną bibliotekę sieci neuronowych i wykorzystaliśmy ją do prostego zadania klasyfikacji dwuwymiarowej.

## 🚀 Wyzwanie

W dołączonym notatniku zaimplementujesz własny framework do tworzenia i trenowania perceptronów wielowarstwowych. Zobaczysz szczegółowo, jak działają współczesne sieci neuronowe.

Przejdź do notatnika [OwnFramework](OwnFramework.ipynb) i wykonaj zawarte w nim ćwiczenia.

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Powtórka i samodzielna nauka

Propagacja wsteczna to powszechnie stosowany algorytm w AI i ML, któremu warto poświęcić uwagę [i poznać go dokładniej](https://wikipedia.org/wiki/Backpropagation)

## [Zadanie](lab/README.md)

W tym laboratorium użyjesz frameworka utworzonego podczas tej lekcji, aby rozwiązać zadanie klasyfikacji odręcznych cyfr MNIST.

* [Instrukcje](lab/README.md)
* [Notatnik](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->