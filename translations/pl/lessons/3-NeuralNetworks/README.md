# Wprowadzenie do sieci neuronowych

![Podsumowanie treści wprowadzenia do sieci neuronowych w formie bazgrołu](../../../../translated_images/pl/ai-neuralnetworks.1c687ae40bc86e83.webp)

Jak omówiliśmy we wprowadzeniu, jednym ze sposobów osiągnięcia inteligencji jest wytrenowanie **modelu komputerowego** lub **sztucznego mózgu**. Od połowy XX wieku badacze próbowali różnych modeli matematycznych, aż w ostatnich latach to podejście okazało się niezwykle skuteczne. Takie matematyczne modele mózgu nazywa się **sieciami neuronowymi**.

> Czasami sieci neuronowe nazywa się *sztucznymi sieciami neuronowymi*, ANN, aby zaznaczyć, że mówimy o modelach, a nie o rzeczywistych sieciach neuronów.

## Uczenie maszynowe

Sieci neuronowe są częścią większej dziedziny zwanej **uczeniem maszynowym**, którego celem jest wykorzystywanie danych do trenowania modeli komputerowych zdolnych do rozwiązywania problemów. Uczenie maszynowe stanowi dużą część sztucznej inteligencji, jednak w tym programie nauczania nie omawiamy klasycznego uczenia maszynowego.

> Odwiedź nasz osobny program nauczania: **[Uczenie maszynowe dla początkujących](http://github.com/microsoft/ml-for-beginners)** aby dowiedzieć się więcej o klasycznym uczeniu maszynowym.

W uczeniu maszynowym zakładamy, że mamy zbiór danych zawierający przykłady **X**, i odpowiadające im wartości wyjściowe **Y**. Przykłady to często wektory N-wymiarowe składające się z **cech**, a wartości wyjściowe nazywa się **etykietami**.

Omówimy dwa najczęstsze problemy uczenia maszynowego:

* **Klasyfikacja**, w której należy przypisać obiekt wejściowy do jednej z co najmniej dwóch klas.
* **Regresja**, w której należy przewidzieć wartość liczbową dla każdej próbki wejściowej.

> Jeśli przedstawimy wejścia i wyjścia jako tensory, zbiór danych wejściowych będzie macierzą o wymiarach M&times;N, gdzie M to liczba próbek, a N to liczba cech. Etykiety wyjściowe Y tworzą wektor o rozmiarze M.

W tym programie nauczania skupimy się wyłącznie na modelach sieci neuronowych.

## Model neuronu

Z biologii wiemy, że nasz mózg składa się z komórek nerwowych (neuronów), z których każda ma wiele „wejść” (dendrytów) i pojedyncze „wyjście” (akson). Zarówno dendryty, jak i aksony przewodzą sygnały elektryczne, a połączenia między nimi — zwane synapsami — mogą mieć różny stopień przewodnictwa, regulowany przez neuroprzekaźniki.

![Model neuronu](../../../../translated_images/pl/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Model neuronu](../../../../translated_images/pl/artneuron.1a5daa88d20ebe6f.webp)
----|----
Prawdziwy neuron *([Obraz](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) z Wikipedii)* | Sztuczny neuron *(Obraz autorstwa autora)*

Najprostszy matematyczny model neuronu zawiera więc kilka wejść X<sub>1</sub>, ..., X<sub>N</sub> oraz wyjście Y, a także zestaw wag W<sub>1</sub>, ..., W<sub>N</sub>. Wartość wyjściową oblicza się następująco:

<img src="../../../../translated_images/pl/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

gdzie f jest pewną nieliniową **funkcją aktywacji**.

> Wczesne modele neuronu opisano w klasycznej pracy [A logical calculus of the ideas immanent in nervous activity](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) Warrena McCullocka i Waltera Pittsa z 1943 roku. Donald Hebb w swojej książce „[The Organization of Behavior: A Neuropsychological Theory](https://books.google.com/books?id=VNetYrB8EBoC)” zaproponował sposób trenowania tych sieci.

## W tej sekcji

W tej sekcji dowiemy się o:
* [Perceptronie](03-Perceptron/README.md), jednym z najwcześniejszych modeli sieci neuronowych służących do klasyfikacji dwuklasowej
* [Sieciach wielowarstwowych](04-OwnFramework/README.md) z towarzyszącym notatnikiem [tym, jak zbudować własny framework](04-OwnFramework/OwnFramework.ipynb)
* [Frameworkach sieci neuronowych](05-Frameworks/README.md), z następującymi notatnikami: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) i [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Przeuczenie](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->