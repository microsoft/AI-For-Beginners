# Wprowadzenie do sieci neuronowych

![Podsumowanie treści dotyczących sieci neuronowych na rysunku](../../../../translated_images/pl/ai-neuralnetworks.1c687ae40bc86e83.webp)

Jak omówiliśmy we wprowadzeniu, jednym ze sposobów osiągnięcia inteligencji jest wytrenowanie **modelu komputerowego** lub **sztucznego mózgu**. Od połowy XX wieku badacze próbowali różnych modeli matematycznych, aż w ostatnich latach to podejście okazało się niezwykle skuteczne. Takie matematyczne modele mózgu nazywamy **sieciami neuronowymi**.

> Sieci neuronowe są czasami nazywane *sztucznymi sieciami neuronowymi*, ANN, aby zaznaczyć, że mówimy o modelach, a nie rzeczywistych sieciach neuronów.

## Uczenie maszynowe

Sieci neuronowe są częścią większej dziedziny zwanej **uczeniem maszynowym**, którego celem jest wykorzystywanie danych do trenowania modeli komputerowych zdolnych do rozwiązywania problemów. Uczenie maszynowe stanowi dużą część sztucznej inteligencji, jednak w tym programie nauczania nie omawiamy klasycznego uczenia maszynowego.

> Odwiedź nasz osobny **[Kurs uczenia maszynowego dla początkujących](http://github.com/microsoft/ml-for-beginners)** aby dowiedzieć się więcej o klasycznym uczeniu maszynowym.

W uczeniu maszynowym zakładamy, że mamy pewien zbiór danych z przykładami **X**, i odpowiadającymi im wartościami wyjściowymi **Y**. Przykłady są często wektorami N-wymiarowymi, składającymi się z **cech**, a wartości wyjściowe nazywamy **etykietami**.

Rozważymy dwa najczęstsze problemy uczenia maszynowego:

* **Klasyfikacja**, w której musimy przypisać obiekt wejściowy do jednej z dwóch lub większej liczby klas.
* **Regresja**, w której musimy przewidzieć wartość liczbową dla każdej próbki wejściowej.

> Reprezentując dane wejściowe i wyjściowe jako tensory, zbiór danych wejściowych jest macierzą o wymiarach M&times;×N, gdzie M oznacza liczbę próbek, a N — liczbę cech. Etykiety wyjściowe Y są wektorem o wymiarach M.

W tym programie nauczania skupimy się wyłącznie na modelach sieci neuronowych.

## Model neuronu

Z biologii wiemy, że nasz mózg składa się z komórek nerwowych (neuronów), z których każda ma wiele „wejść” (dendrytów) i jedno „wyjście” (aksonu). Zarówno dendryty, jak i aksony mogą przewodzić sygnały elektryczne, a połączenia między nimi — znane jako synapsy — mogą wykazywać różny stopień przewodności, regulowany przez neuroprzekaźniki.

![Model neuronu](../../../../translated_images/pl/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Model neuronu](../../../../translated_images/pl/artneuron.1a5daa88d20ebe6f.webp)
----|----
Prawdziwy neuron *([Ilustracja](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) z Wikipedii)* | Sztuczny neuron *(Ilustracja autora)*

Zatem najprostszy matematyczny model neuronu zawiera kilka wejść X<sub>1</sub>, ..., X<sub>N</sub> i wyjście Y oraz szereg wag W<sub>1</sub>, ..., W<sub>N</sub>. Wyjście oblicza się następująco:

<img src="../../../../translated_images/pl/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

gdzie f jest pewną nieliniową **funkcją aktywacji**.

> Wczesne modele neuronu opisano w klasycznej pracy [A logical calculus of the ideas immanent in nervous activity](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) autorstwa Warrena McCullocha i Waltera Pittsa z 1943 roku. Donald Hebb w swojej książce „[The Organization of Behavior: A Neuropsychological Theory](https://books.google.com/books?id=VNetYrB8EBoC)” zaproponował sposób trenowania tych sieci.

## W tej sekcji

W tej sekcji dowiemy się o:
* [Perceptronie](03-Perceptron/README.md), jednym z najwcześniejszych modeli sieci neuronowych do klasyfikacji dwuklasowej
* [Sieciach wielowarstwowych](04-OwnFramework/README.md) z towarzyszącym im notatnikiem [jak zbudować własny framework](04-OwnFramework/OwnFramework.ipynb)
* [Frameworkach sieci neuronowych](05-Frameworks/README.md), wraz z następującymi notatnikami: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) i [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Przeuczenie](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->