# Wprowadzenie do sieci neuronowych: perceptron

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ai/quiz/5)

Jedną z pierwszych prób implementacji czegoś przypominającego nowoczesną sieć neuronową podjął w 1957 roku Frank Rosenblatt z Cornell Aeronautical Laboratory. Była to sprzętowa implementacja o nazwie „Mark-1”, zaprojektowana do rozpoznawania prostych figur geometrycznych, takich jak trójkąty, kwadraty i koła.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/pl/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/pl/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Obrazy [z Wikipedii](https://en.wikipedia.org/wiki/Perceptron)

Obraz wejściowy był reprezentowany przez tablicę fotokomórek o wymiarach 20 × 20, więc sieć neuronowa miała 400 wejść i jedno wyjście binarne. Prosta sieć zawierała jeden neuron, nazywany również **progowa jednostka logiczna**. Wagi sieci neuronowej działały jak potencjometry, które wymagały ręcznej regulacji podczas fazy uczenia.

> ✅ Potencjometr to urządzenie, które umożliwia użytkownikowi regulowanie oporu obwodu.

> W tamtym czasie „The New York Times” pisał o perceptronie: *zarodek komputera elektronicznego, który [the Navy] ma być zdolny do chodzenia, mówienia, widzenia, pisania, samopowielania się i świadomości własnego istnienia.*

## Model perceptronu

Załóżmy, że nasz model ma N cech; w takim przypadku wektor wejściowy będzie wektorem o rozmiarze N. Perceptron jest modelem **klasyfikacji binarnej** czyli potrafi rozróżniać dwie klasy danych wejściowych. Założymy, że dla każdego wektora wejściowego x wyjściem naszego perceptronu będzie albo +1, albo -1, w zależności od klasy. Wyjście oblicza się według wzoru:

y(x) = f(w<sup>T</sup>x)

gdzie f jest skokową funkcją aktywacji

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/pl/activation-func.b4924007c7ce7764.webp"/>

## Trenowanie perceptronu

Aby wytrenować perceptron, musimy znaleźć wektor wag w, który poprawnie sklasyfikuje większość wartości, czyli da najmniejszy **błąd**. Błąd E jest zdefiniowany przez **kryterium perceptronowe** w następujący sposób:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

gdzie:

* suma jest obliczana dla tych punktów danych treningowych i, które zostały błędnie sklasyfikowane
* x<sub>i</sub> to dane wejściowe, a t<sub>i</sub> przyjmuje wartość -1 lub +1 odpowiednio dla przykładów negatywnych i pozytywnych.

To kryterium traktujemy jako funkcję wag w i musimy je minimalizować. Często stosuje się metodę zwaną **spadkiem gradientowym** w której zaczynamy od pewnych początkowych wag w<sup>(0)</sup>, a następnie w każdym kroku aktualizujemy wagi zgodnie ze wzorem:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Tutaj &eta; to tak zwany **współczynnik uczenia**, a &nabla;E(w) oznacza **gradient** E. Po obliczeniu gradientu otrzymujemy

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

Algorytm w Pythonie wygląda następująco:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Podsumowanie

W tej lekcji poznano perceptron, czyli model klasyfikacji binarnej, oraz sposób jego trenowania za pomocą wektora wag.

## 🚀 Wyzwanie

Jeśli chcesz spróbować zbudować własny perceptron, wypróbuj [dokumentację komponentu uśrednionego perceptronu dla dwóch klas](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) w [Azure ML designer](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Powtórka i samodzielna nauka

Aby zobaczyć, jak można wykorzystać perceptron do rozwiązywania prostego problemu, a także problemów z życia codziennego, oraz kontynuować naukę, przejdź do [perceptronu](Perceptron.ipynb) notatnika.

Oto interesujący [artykuł o perceptronach](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) również.

## [Zadanie](lab/README.md)

W tej lekcji zaimplementowaliśmy perceptron do zadania klasyfikacji binarnej i wykorzystaliśmy go do klasyfikowania dwóch odręcznie zapisanych cyfr. W tym laboratorium należy rozwiązać cały problem klasyfikacji cyfr, czyli określić, która cyfra najprawdopodobniej odpowiada danemu obrazowi.

* [Instrukcje](lab/README.md)
* [Notatnik](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->