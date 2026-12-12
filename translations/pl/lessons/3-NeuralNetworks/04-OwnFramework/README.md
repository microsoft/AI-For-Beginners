# Wprowadzenie do sieci neuronowych. Perceptron wielowarstwowy

W poprzedniej sekcji poznaliśmy najprostszy model sieci neuronowej — perceptron jednowarstwowy, liniowy model klasyfikacji dwuklasowej.

W tej sekcji rozszerzymy ten model do bardziej elastycznych ram, które pozwolą nam:

* wykonywać **klasyfikację wieloklasową** oprócz klasyfikacji dwuklasowej
* rozwiązywać **problemy regresji** oprócz problemów klasyfikacji
* rozdzielać klasy, których nie da się rozdzielić liniowo

Opracujemy także własne modułowe środowisko programistyczne w Pythonie, które pozwoli nam tworzyć różne architektury sieci neuronowych.

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalizacja problemu uczenia maszynowego

Zacznijmy od sformalizowania problemu uczenia maszynowego. Załóżmy, że mamy zbiór danych treningowych **X** z etykietami **Y**, i musimy zbudować model *f* który będzie generować jak najdokładniejsze predykcje. Jakość predykcji mierzy **funkcja straty** &lagran;. Często stosuje się następujące funkcje straty:

* W przypadku problemu regresji, w którym musimy przewidzieć liczbę, możemy użyć **błędu bezwzględnego** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, albo **błędu kwadratowego** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Do klasyfikacji używamy **straty 0-1** (która jest zasadniczo tym samym co **dokładność** modelu), albo **straty logistycznej**.

W przypadku perceptronu jednowarstwowego funkcję *f* zdefiniowano jako funkcję liniową *f(x)=wx+b* (gdzie *w* jest macierzą wag, *x* jest wektorem cech wejściowych, a *b* jest wektorem przesunięć). W przypadku różnych architektur sieci neuronowych funkcja ta może mieć bardziej złożoną postać.

> W przypadku klasyfikacji często chcemy, aby sieć zwracała jako wynik prawdopodobieństwa przynależności do poszczególnych klas. Aby przekształcić dowolne liczby w prawdopodobieństwa (na przykład znormalizować wynik), często używamy funkcji **softmax** a &sigma;, funkcja *f* przyjmuje postać *f(x)=&sigma;(wx+b)*

W powyższej definicji funkcji *f* , *w* i *b* nazywamy **parametrami** &theta;=⟨*w,b*⟩. Mając zbiór danych ⟨**X**,**Y**⟩, możemy obliczyć łączny błąd dla całego zbioru jako funkcję parametrów &theta;.

> ✅ **Celem trenowania sieci neuronowej jest minimalizacja błędu poprzez zmianę parametrów &theta;**

## Optymalizacja metodą spadku gradientowego

Istnieje dobrze znana metoda optymalizacji funkcji, nazywana **spadkiem gradientowym**. Jej idea polega na obliczeniu pochodnej (nazywanej w przypadku wielowymiarowym **gradientem**) funkcji straty względem parametrów, a następnie zmianie parametrów w taki sposób, aby błąd malał. Można to sformalizować w następujący sposób:

* Zainicjuj parametry pewnymi losowymi wartościami w<sup>(0)</sup>, b<sup>(0)</sup>
* Wielokrotnie powtarzaj następujący krok:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Podczas trenowania kroki optymalizacji należy obliczać z uwzględnieniem całego zbioru danych (pamiętaj, że stratę oblicza się jako sumę dla wszystkich próbek treningowych). W praktyce jednak pobieramy małe części zbioru danych, nazywane **minipartiami**, i obliczamy gradienty na podstawie podzbioru danych. Ponieważ za każdym razem podzbiór jest wybierany losowo, metodę tę nazywamy **stochastycznym spadkiem gradientowym** (SGD).

## Perceptrony wielowarstwowe i propagacja wsteczna

Jak widzieliśmy wcześniej, sieć jednowarstwowa potrafi klasyfikować klasy rozdzielne liniowo. Aby zbudować bogatszy model, możemy połączyć kilka warstw sieci. Z matematycznego punktu widzenia oznaczałoby to, że funkcja *f* miałaby bardziej złożoną postać i byłaby obliczana w kilku krokach:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Tutaj, &alpha; jest **nieliniową funkcją aktywacji**, &sigma; jest funkcją softmax, a parametrami są &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algorytm spadku gradientowego pozostanie taki sam, ale obliczanie gradientów będzie trudniejsze. Korzystając z reguły różniczkowania funkcji złożonej, możemy obliczyć pochodne w następujący sposób:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Reguła różniczkowania funkcji złożonej służy do obliczania pochodnych funkcji straty względem parametrów.

Zwróć uwagę, że najbardziej lewa część wszystkich tych wyrażeń jest taka sama, dzięki czemu możemy efektywnie obliczać pochodne, zaczynając od funkcji straty i przechodząc „wstecz” przez graf obliczeniowy. Dlatego metodę trenowania perceptronu wielowarstwowego nazywa się **propagacją wsteczną**, lub „backprop”.

<img alt="compute graph" src="../../../../../translated_images/pl/ComputeGraphGrad.4626252c0de03507.webp"/>

> Ilustracja autorstwa [Dmitrija Soshnikova](http://soshnikov.com)

> ✅ Propagację wsteczną omówimy znacznie dokładniej w przykładzie w notatniku.  

## Podsumowanie

W tej lekcji zbudowaliśmy własną bibliotekę sieci neuronowych i wykorzystaliśmy ją do prostego zadania klasyfikacji dwuwymiarowej.

## 🚀 Wyzwanie

W dołączonym notatniku zaimplementujesz własne środowisko do tworzenia i trenowania perceptronów wielowarstwowych. Będziesz mieć okazję szczegółowo zobaczyć, jak działają współczesne sieci neuronowe.

Przejdź do [OwnFramework](OwnFramework.ipynb) notatnika i wykonaj zawarte w nim ćwiczenia.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Powtórka i samodzielna nauka

Propagacja wsteczna to powszechnie stosowany algorytm w dziedzinach AI i ML, któremu warto się przyjrzeć [dokładniej](https://wikipedia.org/wiki/Backpropagation)

## [Zadanie](lab/README.md)

W tym laboratorium wykorzystasz środowisko utworzone w tej lekcji do rozwiązania zadania klasyfikacji odręcznie zapisanych cyfr MNIST.

* [Instrukcje](lab/README.md)
* [Notatnik](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->