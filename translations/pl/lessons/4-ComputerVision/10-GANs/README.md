# Generatywne sieci przeciwstawne

W poprzedniej sekcji dowiedzieliśmy się o **modelach generatywnych**: czyli modelach, które mogą generować nowe obrazy podobne do tych ze zbioru treningowego. VAE był dobrym przykładem modelu generatywnego.

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Jeśli jednak spróbujemy wygenerować coś naprawdę znaczącego, na przykład obraz o rozsądnej rozdzielczości, za pomocą VAE, okaże się, że uczenie nie zbiega się dobrze. W tym zastosowaniu warto poznać inną architekturę, zaprojektowaną specjalnie z myślą o modelach generatywnych — **generatywne sieci przeciwstawne**, czyli GAN-y.

Główna idea GAN-a polega na trenowaniu dwóch sieci neuronowych, które rywalizują ze sobą:

<img src="../../../../../translated_images/pl/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Ilustracja: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Krótki słowniczek:
> * **Generator** to sieć, która przyjmuje losowy wektor i na tej podstawie tworzy obraz
> * **Dyskryminator** to sieć, która przyjmuje obraz i ma określić, czy jest to prawdziwy obraz (ze zbioru treningowego)czy też został wygenerowany przez generator. W istocie jest to klasyfikator obrazów.

### Dyskryminator

Architektura dyskryminatora nie różni się od zwykłej sieci do klasyfikacji obrazów. W najprostszym przypadku może to być w pełni połączony klasyfikator, ale najprawdopodobniej będzie to [sieć konwolucyjna](../07-ConvNets/README.md).

> ✅ GAN oparty na sieciach konwolucyjnych nazywa się [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Dyskryminator CNN składa się z następujących warstw: kilku warstw konwolucyjnych i poolingowych (o malejącym rozmiarze przestrzennym) oraz jednej lub kilku warstw w pełni połączonych, które tworzą „wektor cech”, i końcowego klasyfikatora binarnego.

> ✅ „Pooling” w tym kontekście to technika zmniejszania rozmiaru obrazu. „Warstwy poolingowe zmniejszają wymiary danych, łącząc wyjścia grup neuronów w jednej warstwie w jeden neuron w następnej warstwie”. — [źródło](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generator

Generator jest nieco bardziej złożony. Można uznać go za odwrócony dyskryminator. Zaczynając od wektora ukrytego (zamiast wektora cech), ma warstwę w pełni połączoną, która przekształca go do wymaganego rozmiaru/i kształtu, po czym następują warstwy dekonwolucji i skalowania w górę. Jest to podobne do *dekodującej* części [autokodera](../09-Autoencoders/README.md).

> ✅ Ponieważ warstwa konwolucyjna jest zaimplementowana jako filtr liniowy przesuwający się po obrazie, dekonwolucja jest w istocie podobna do konwolucji i można ją zaimplementować przy użyciu tej samej logiki warstwy.

<img src="../../../../../translated_images/pl/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Ilustracja: [Dmitry Soshnikov](http://soshnikov.com)

### Trenowanie GAN-a

GAN-y nazywa się **adwersyjnymi** ponieważ między generatorem a dyskryminatorem trwa nieustanna rywalizacja. W jej trakcie zarówno generator, jak i dyskryminator ulegają poprawie, dzięki czemu sieć uczy się tworzyć coraz lepsze obrazy.

Trenowanie przebiega w dwóch etapach:

* **Trenowanie dyskryminatora**. To dość proste zadanie: generujemy za pomocą generatora partię obrazów i oznaczamy je etykietą 0, która oznacza obraz fałszywy, a następnie pobieramy partię obrazów ze zbioru wejściowego (z etykietą 1, oznaczającą obraz prawdziwy). Otrzymujemy pewną wartość *funkcji straty dyskryminatora*, i wykonujemy propagację wsteczną.
* **Trenowanie generatora**. To nieco trudniejsze, ponieważ nie znamy bezpośrednio oczekiwanego wyniku generatora. Bierzemy całą sieć GAN, składającą się z generatora, po którym następuje dyskryminator, podajemy jej losowe wektory i oczekujemy wyniku równego 1 (co odpowiada prawdziwym obrazom). Następnie zamrażamy parametry dyskryminatora (— nie chcemy go trenować na tym etapie)— i wykonujemy propagację wsteczną.

W trakcie tego procesu wartości funkcji straty generatora i dyskryminatora nie maleją znacząco. W idealnej sytuacji powinny oscylować, odzwierciedlając poprawę działania obu sieci.

## ✍️ Ćwiczenia: GAN-y

* [Notatnik GAN w TensorFlow/Keras](GANTF.ipynb)
* [Notatnik GAN w PyTorch](GANPyTorch.ipynb)

### Problemy z trenowaniem GAN-ów

Wiadomo, że trenowanie GAN-ów jest szczególnie trudne. Oto kilka problemów:

* **Zapadanie się modów**. Generator tworzy niewielką różnorodność obrazów, które potrafią oszukać dyskryminator, zamiast odzwierciedlać różnorodność danych treningowych.
* **Wrażliwość na hiperparametry**. Często zdarza się, że GAN w ogóle nie zbiega się, a potem nagłe zmniejszenie współczynnika uczenia prowadzi do zbieżności.
* Utrzymywanie **równowagi** między generatorem a dyskryminatorem. W wielu przypadkach wartość funkcji straty dyskryminatora może szybko spaść do zera, co uniemożliwia dalsze trenowanie generatora. Aby temu zaradzić, możemy ustawić różne współczynniki uczenia dla generatora i dyskryminatora albo pomijać trenowanie dyskryminatora, jeśli wartość jego funkcji straty jest już bardzo niska.
* Trenowanie w **wysokiej rozdzielczości**. Podobnie jak w przypadku autokoderów, problem ten wynika z tego, że odtwarzanie zbyt wielu warstw sieci konwolucyjnej prowadzi do powstawania artefaktów. Zwykle rozwiązuje się go za pomocą tak zwanego **progresywnego zwiększania rozdzielczości**, polegającego na trenowaniu najpierw kilku warstw na obrazach o niskiej rozdzielczości, a następnie „odblokowywaniu” lub dodawaniu kolejnych warstw. Innym rozwiązaniem jest dodanie dodatkowych połączeń między warstwami i jednoczesne trenowanie na kilku rozdzielczościach — szczegóły opisano w tym artykule: [Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) .

## Transfer stylu

GAN-y świetnie nadają się do generowania obrazów artystycznych. Inną interesującą techniką jest tak zwany **transfer stylu**, , który bierze jeden **obraz treści**, i przerysowuje go w innym stylu, stosując filtry z **obrazu stylu**. 

Działa to w następujący sposób:
* Zaczynamy od obrazu z losowym szumem (lub od obrazu treści, ale dla łatwiejszego zrozumienia lepiej zacząć od losowego szumu)
* Naszym celem jest utworzenie obrazu podobnego zarówno do obrazu treści, jak i obrazu stylu. Określają to dwie funkcje straty:
   - **Strata treści** jest obliczana na podstawie cech wyodrębnionych przez CNN w wybranych warstwach z bieżącego obrazu i obrazu treści
   - **Strata stylu** jest obliczana między bieżącym obrazem a obrazem stylu w sprytny sposób z wykorzystaniem macierzy Grama (więcej szczegółów w [przykładowym notatniku](StyleTransfer.ipynb))
* Aby wygładzić obraz i usunąć szum, wprowadzamy także **stratę wariacji**, , która oblicza średnią odległość między sąsiednimi pikselami
* Główna pętla optymalizacyjna dostosowuje bieżący obraz za pomocą spadku gradientowego (lub innego algorytmu optymalizacyjnego) w celu zminimalizowania całkowitej straty, będącej ważoną sumą wszystkich trzech strat. 

## ✍️ Przykład: [Transfer stylu](StyleTransfer.ipynb)

## Nowoczesne podejście: hostowane modele obrazów

Obecnie wiele generatorów i edytorów obrazów opiera się na modelach dyfuzyjnych zamiast na GAN-ach. Model dyfuzyjny zaczyna od losowego szumu i usuwa go krok po kroku, korzystając ze wskazówek tekstowych. Jeśli chcesz wypróbować hostowany model tego rodzaju, opcjonalne laboratorium [MAI image models](../X1-MAIVision/README.md) pokazuje, jak generować i edytować obrazy. Wymaga konta Azure, generowanie każdego obrazu jest płatne, a działanie laboratorium przetestowano na żywo z użyciem jednego modelu 2026-12-11. Nie zastępuje ono tej lekcji: tutaj dowiesz się, jak generator i dyskryminator trenują, rywalizując ze sobą.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Podsumowanie

W tej lekcji poznaliśmy GAN-y i dowiedzieliśmy się, jak je trenować. Poznaliśmy też szczególne wyzwania, z jakimi mogą się mierzyć tego rodzaju sieci neuronowe, oraz kilka strategii pozwalających sobie z nimi radzić.

## 🚀 Wyzwanie

Wykonaj [notatnik dotyczący transferu stylu](StyleTransfer.ipynb) z użyciem własnych obrazów.

## Powtórka i samodzielna nauka

Więcej informacji o GAN-ach znajdziesz w następujących materiałach:

* Marco Pasini, [10 Lessons I Learned Training GANs for one Year](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), czyli *de facto* architektura GAN, którą warto poznać
* [Tworzenie sztuki generatywnej z użyciem GAN-ów w Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Zadanie

Wróć do jednego z dwóch notatników powiązanych z tą lekcją i ponownie wytrenuj GAN na własnych obrazach. Co uda Ci się stworzyć?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->