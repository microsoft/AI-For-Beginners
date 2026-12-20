# Przewodnik do nauki

Ten przewodnik pomoże Ci zaplanować naukę w kursie AI dla początkujących. Pokazuje, od czego zacząć, co robić na każdej lekcji, ile czasu zaplanować i skąd wiedzieć, że możesz przejść do kolejnego etapu. Nie zastępuje lekcji. Strony lekcji i notatniki pozostają źródłem prawdy.

Sprawdzenie linków: linki w tym przewodniku sprawdzono 11 grudnia 2026 r.

Powiązane strony: [README kursu](./README.md), [przewodnik rozwiązywania problemów](./troubleshoot.md)i [przewodnik konfiguracji](./lessons/0-course-setup/setup.md).

## Spis treści

- [Wybierz swoją ścieżkę](#choose-your-path)
- [Zanim zaczniesz](#before-you-begin)
- [Ścieżka nauki](#learning-path)
- [Wskazówki dotyczące nauki](#study-tips)
- [Ucz się dalej](#keep-learning)
- [Częste problemy](#common-problems)

## Wybierz swoją ścieżkę

Wybierz wiersz, który najlepiej do Ciebie pasuje. W każdej chwili możesz zmienić ścieżkę.

| Jeśli... | Zacznij tutaj | Następnie |
| -- | -- | -- |
| Dopiero poznajesz AI | [Lekcja 1](./lessons/1-Intro/README.md), a potem podążaj [ścieżką nauki](#learning-path) po kolei | Przerabiaj jedną lekcję naraz. Rozwiązuj quizy i wykonaj jeden notatnik na lekcję. |
| Masz mało czasu | Poniższa [szybka ścieżka](#fast-track) poniżej | Wróć później do pominiętych lekcji. |
| Dobrze znasz już uczenie maszynowe | [Znasz już ML?](#already-know-ml) poniżej | Przejrzyj pobieżnie znane Ci lekcje. Zatrzymaj się, aby wykonać nowe dla Ciebie notatniki. |
| Nie masz GPU ani konta w chmurze | [Bez GPU i konta w chmurze](#no-gpu-no-cloud-account) poniżej | Zacznij lokalnie. Nie potrzebujesz konta, aby rozpocząć. |
| Wybór między TensorFlow a PyTorch | [TensorFlow czy PyTorch?](#tensorflow-or-pytorch) poniżej | Wybierz jeden framework i trzymaj się go. |
| Interesują Cię hostowane modele językowe | [Modele lokalne lub hostowane](#local-or-hosted-ai-models) poniżej | Najpierw ukończ podstawowe lekcje. Hostowane modele są opcjonalne. |

### Dopiero poznajesz AI

1. Przeczytaj sekcję [Zanim zaczniesz](#before-you-begin) w tym przewodniku.
2. Opcjonalna rozgrzewka: [przykłady dla początkujących](./examples/README.md) to krótkie, samodzielne programy. Sprawdź na tej stronie, której wersji Pythona wymagają. Notatniki kursu wymagają Pythona 3.11 lub 3.12.
3. Podążaj [ścieżką nauki](#learning-path) od lekcji 1. Kurs zaplanowano na 12 tygodni, po około dwie lekcje tygodniowo, ale możesz uczyć się wolniej.

### Szybka ścieżka

Ta sekwencja prowadzi przez cały kurs jednym wątkiem: podstawy sieci neuronowych, wizję komputerową, tekst, modele językowe i etykę. Pomija lekcję o metodach symbolicznych, lekcję o tworzeniu własnego frameworka oraz późniejsze lekcje dotyczące wizji komputerowej.

| Kolejność | Lekcja | Dlaczego znalazła się na szybkiej ścieżce |
| -- | -- | -- |
| 1 | [Lekcja 1: Wprowadzenie do AI i jej historia](./lessons/1-Intro/README.md) | Wprowadza terminologię potrzebną do zrozumienia dalszej części kursu. |
| 2 | [Lekcja 3: Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Twój pierwszy model, który można trenować. |
| 3 | [Lekcja 5: Wprowadzenie do frameworków i przeuczenia](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Przedstawia wybrany framework i zjawisko przeuczenia. |
| 4 | [Lekcja 7: Konwolucyjne sieci neuronowe](./lessons/4-ComputerVision/07-ConvNets/README.md) | Podstawowa idea współczesnych modeli obrazu. |
| 5 | [Lekcja 8: Wstępnie wytrenowane sieci i uczenie transferowe](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Większość projektów zaczyna się od wykorzystania istniejących modeli. |
| 6 | [Lekcja 13: Reprezentacja tekstu](./lessons/5-NLP/13-TextRep/README.md) | Jak tekst zamienia się w liczby. |
| 7 | [Lekcja 14: Osadzenia](./lessons/5-NLP/14-Embeddings/README.md) | Słowa jako wektory. |
| 8 | [Lekcja 16: Rekurencyjne sieci neuronowe](./lessons/5-NLP/16-RNN/README.md) | Modele do przetwarzania sekwencji. |
| 9 | [Lekcja 18: Transformery](./lessons/5-NLP/18-Transformers/README.md) | Architektura leżąca u podstaw współczesnych modeli językowych. |
| 10 | [Lekcja 20: Wstępnie wytrenowane duże modele językowe](./lessons/5-NLP/20-LangModels/README.md) | Korzystanie ze wstępnie wytrenowanego modelu językowego. |
| 11 | [Lekcja 24: Etyka AI i odpowiedzialna AI](./lessons/7-Ethics/README.md) | Nie pomijaj tej lekcji. |

Szacunkowy czas na całą sekwencję: około 12–21 godzin, bez laboratoriów. Szacunki wyjaśniono w sekcji [Zanim zaczniesz](#before-you-begin).

### Znasz już ML?

Możesz rozpocząć kurs w jego środkowej części. Lekcje opierają się na zagadnieniach z sekcji III (sieci neuronowe), więc najpierw przejrzyj pobieżnie lekcje 3–5. Lekcja 5 przedstawia notatniki dla frameworków, dzięki czemu szybko poznasz konwencje TensorFlow lub PyTorch stosowane w kursie.

| Twój cel | Zacznij od | Uwagi |
| -- | -- | -- |
| Wizja komputerowa | [Lekcja 7: Konwolucyjne sieci neuronowe](./lessons/4-ComputerVision/07-ConvNets/README.md) | Lekcja 6 omawia przetwarzanie obrazów w OpenCV. Przerób ją, jeśli nie korzystałeś(-aś) z OpenCV. |
| Przetwarzanie języka naturalnego | [Lekcja 13: Reprezentacja tekstu](./lessons/5-NLP/13-TextRep/README.md) | Najpierw przeczytaj [README sekcji NLP](./lessons/5-NLP/README.md) . Zawiera informacje o ograniczeniach bibliotek. |
| Modele językowe | [Lekcja 18: Transformery](./lessons/5-NLP/18-Transformers/README.md), a następnie [lekcję 20](./lessons/5-NLP/20-LangModels/README.md) | Lekcje 14 i 16 stanowią przydatne wprowadzenie. |
| Uczenie ze wzmocnieniem, algorytmy genetyczne lub agenci | [Sekcja VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Te lekcje są w dużej mierze niezależne od pozostałych. |

### Bez GPU i konta w chmurze

Możesz przerobić cały kurs na własnym komputerze. Strona [Jak uruchamiać kod](./lessons/0-course-setup/how-to-run.md) informuje, że możesz z niej skorzystać bez konta, subskrypcji Azure ani klucza API modelu.

- Zacznij od pierwszych lekcji. Korzystają z niewielkich przykładów.
- W późniejszych lekcjach dotyczących wizji komputerowej i NLP trenuje się większe modele. W opisie lekcji zaznaczono, że niektórych zadań „nie da się łatwo rozwiązać na procesorze” (lekcja 8), a README sekcji NLP zaleca GPU do dużych modeli. Jeśli trenowanie trwa zbyt długo, wybierz mniejszą opcję (zobacz [wskazówki dotyczące nauki](#study-tips)) albo przejrzyj zapisane wyniki w notatniku zamiast uruchamiać go ponownie.
- W natywnym systemie Windows TensorFlow 2.11 i nowsze wersje nie obsługują GPU CUDA. Strona z instrukcjami uruchamiania sugeruje WSL2, Linux lub używanie procesora.
- Binder ogranicza niektóre połączenia internetowe, więc notatniki pobierające zestawy danych lub modele mogą tam nie działać.
- Dostępne są bezpłatne opcje GPU, takie jak Google Colab, ale nie potrzebujesz ich, aby zacząć.

### TensorFlow czy PyTorch?

Większość lekcji udostępnia obie wersje notatnika. W lekcji 5 napisano, że możesz wybrać preferowany framework i przerobić tylko odpowiadające mu notatniki. Przeczytaj jednak w całości przynajmniej jedną wersję, ponieważ notatniki zawierają również teorię.

| Lekcja | Dostępne wersje |
| -- | -- |
| 2, 3, 4, 6, 21 | Bez podziału na PyTorch i TensorFlow. Te notatniki nie importują żadnego z tych frameworków. |
| 5 | PyTorch, TensorFlow z Keras (niskopoziomowy)oraz Keras (wysokopoziomowy). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Notatnik dla PyTorch i notatnik dla TensorFlow. |
| 8 | Uczenie transferowe w PyTorch i TensorFlow. Notatnik „Adversarial Cat” jest dostępny tylko w TensorFlow. |
| 11 | Dwa notatniki uczące różnych rzeczy. Wersja dla TensorFlow omawia naiwną metodę kafelkowania i regresję ramek ograniczających w Keras. Wersja dla PyTorch implementuje IoU, tłumienie niemaksymalne i Average Precision oraz uruchamia wstępnie wytrenowany detektor. Przeczytaj oba. |
| 19 | Tylko TensorFlow. |
| 20 | Tylko PyTorch. |
| 23, 24 | Bez frameworka. Lekcja 23 korzysta z NetLogo. Lekcja 24 to lektura. |

Zanim cokolwiek zainstalujesz, sprawdź stronę lekcji. Na przykład lekcje NLP mają osobny plik wymagań dla notatników PyTorch i TensorFlow, a notatnik rozpoznawania encji nazwanych w TensorFlow wymaga zestawu danych, który najpierw trzeba pobrać z Kaggle.

### Lokalne lub hostowane modele AI

Odpowiada to sekcji „Wybierz swoją ścieżkę” w [README kursu](./README.md).

| | Ścieżka lokalna (zacznij tutaj) | Ścieżka hostowana (opcjonalna) |
| -- | -- | -- |
| Gdzie działa model | Na Twoim komputerze | W Twoim projekcie Microsoft Foundry |
| Czego potrzebujesz | Bez konta Azure, subskrypcji ani klucza API | Subskrypcji Azure i logowania za pomocą Microsoft Entra ID |
| Koszt | Twój własny sprzęt | Korzystanie może wiązać się z opłatami |
| Kto zarządza modelem | Ty | Usługa. Wycofuje modele zgodnie z opublikowanym harmonogramem. |

Podstawowe lekcje nie wymagają korzystania ze ścieżki hostowanej. Przykładowy notatnik z lekcji 20 uruchamia model lokalnie. Lekcje o modelach hostowanych są opcjonalne: [laboratorium z modelem obrazowym MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) wymaga konta Azure, wiąże się z opłatą za każdy obraz i nie zostało przetestowane z działającą usługą. Jeśli wypróbujesz model hostowany, najpierw sprawdź [harmonogram wycofywania](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) oraz zapoznaj się z lekcją, aby sprawdzić, z którego modelu aktualnie korzystać.

## Zanim zaczniesz

### Co warto wiedzieć

- **Podstawy Pythona.** Powinieneś/powinnaś umieć czytać krótkie skrypty: zmienne, pętle, funkcje i listy. Nie musisz być ekspertem.
- **Matematyka na poziomie szkolnym.** Na początek wystarczą średnie, proste prawdopodobieństwo i pojęcie wykresu. W miarę postępów lekcje wyjaśniają pozostałe zagadnienia, w tym spadek gradientowy.
- **Ciekawość.** Będziesz zmieniać kod i sprawdzać, co się stanie.

Kurs nie uczy zaawansowanej matematyki. README poleca podręcznik, który ją omawia.

### Skonfiguruj komputer

1. Przeczytaj [Pierwsze kroki z tym programem nauczania](./lessons/0-course-setup/setup.md).
2. Postępuj zgodnie z instrukcjami na stronie [Jak uruchamiać kod](./lessons/0-course-setup/how-to-run.md). Ścieżka lokalna wykorzystuje minicondę i środowisko o nazwie `ai4beg`.
3. Używaj Pythona 3.11 lub 3.12. W [przewodniku rozwiązywania problemów](./troubleshoot.md) podano, że przypięte wersje Keras, TensorFlow i Gensim nie instalują się w starszych ani nowszych wydaniach Pythona.
4. Niezgodne zależności lekcji instaluj w osobnych środowiskach, zgodnie z zaleceniami na stronie z instrukcjami uruchamiania.

Jeśli na razie nie chcesz niczego instalować, możesz czytać lekcje w serwisie GitHub i przeglądać zapisane wyniki w notatnikach.

### Co oznaczają poziomy w tym przewodniku

Lekcje nie mają przypisanych poziomów. Ten przewodnik używa trzech etykiet, które ułatwiają planowanie:

| Etykieta | Znaczenie |
| -- | -- |
| Początkujący | Głównie czytanie i niewielkie zmiany kodu. Szybkie uruchamianie na laptopie. |
| Średnio zaawansowany | Trenujesz model lub pracujesz z większym zestawem danych. Przygotuj się na czekanie. |
| Zaawansowany | Dodatkowe biblioteki, duże pliki do pobrania; GPU bardzo pomaga. |

### Informacje o szacunkowym czasie

Podane w tym przewodniku czasy to szacunki pomocne w planowaniu, a nie gwarancje. Ich zakres zależy od ilości materiału do przeczytania i liczby notatników w lekcji. Zakładają, że:

- przeczytanie strony lekcji i rozwiązanie quizów zajmie 20–40 minut;
- praca z jednym notatnikiem zajmie 45–90 minut;
- laboratoria zajmą dodatkowo 1–3 godziny.

Nie obejmują konfiguracji, pobierania zestawów danych i modeli ani długiego trenowania. Potrzebny czas zależy od sprzętu.

### Quizy

Każda lekcja ma quiz przed wykładem i po nim. Nie mają one dużej wagi. Pierwszy quiz przygotowuje do tematu, a drugi pomaga go zapamiętać. Wszystkie quizy znajdują się w [internetowej aplikacji quizowej](https://ff-quizzes.netlify.app/), a do każdej lekcji prowadzi osobny link. Aplikację quizową można też uruchomić lokalnie z `etc/quiz-app` folderu, jak wyjaśniono w [README kursu](./README.md#quizzes) .

### Co może wiązać się z kosztami

- Podstawowy kurs można przerobić na własnym komputerze bez korzystania z płatnych usług.
- Korzystanie z hostowanych modeli jest opcjonalne i może wiązać się z opłatami na koncie Azure. Laboratorium z modelem obrazowym MAI jest płatne za każdy obraz.
- Maszyny w chmurze z GPU (na przykład maszyny wirtualne Azure) również mogą generować opłaty. Sprawdź ceny i zatrzymaj maszynę po zakończeniu pracy.

## Ścieżka nauki

Ścieżka odpowiada sekcjom kursu. W każdej tabeli pozycja „Wykonaj” wymienia zadania z folderu lekcji. Elementy oznaczone jako **Opcjonalne** lub **Dodatkowe** można pominąć.

W przypadku każdej lekcji dobrze sprawdza się sposób opisany w [krokach samodzielnej nauki](./lessons/0-course-setup/setup.md) :

1. Rozwiąż quiz przed wykładem.
2. Przeczytaj stronę lekcji.
3. Uruchom notatnik i spróbuj wykonać zawarte w nim zadanie.
4. Rozwiąż quiz po wykładzie.
5. Wykonaj laboratorium lub zadanie, jeśli jest dostępne.

### Etap 1: Podstawy (Lekcje 1 i 2)

**Cel:** Zrozum, czym jest AI, jak się rozwijała i jak symboliczna AI reprezentuje wiedzę.

**Wymagania wstępne:** Do czytania Lekcji 1 nie jest wymagana żadna konfiguracja. Lekcja 2 zawiera notatniki, więc najpierw wykonaj [konfigurację](#set-up-your-computer) .

| Kolejność | Lekcja | Do wykonania | Frameworki | Szacowany czas |
| -- | -- | -- | -- | -- |
| 1 | [Wprowadzenie do AI i jej historia](./lessons/1-Intro/README.md) | Quizy, lektura, zadanie. Zadanie (opcjonalne): [Game Jam](./lessons/1-Intro/assignment.md), krótki esej. | Brak | 20–40 min, plus około 1 godz. na esej |
| 2 | [Reprezentacja wiedzy i systemy ekspertowe](./lessons/2-Symbolic/README.md) | Quizy, lektura. Notatniki: [Zwierzęta](./lessons/2-Symbolic/Animals.ipynb) (system ekspertowy), [Ontologia rodziny](./lessons/2-Symbolic/FamilyOntology.ipynb), [Graf pojęć](./lessons/2-Symbolic/MSConceptGraph.ipynb). Zadanie (opcjonalne): [Zbuduj ontologię](./lessons/2-Symbolic/assignment.md). | Brak | 2–4 godz. na wszystkie trzy notatniki |

**Punkt kontrolny.** Możesz przejść dalej, gdy potrafisz:

- Wyjaśnić różnicę między słabą i silną AI oraz opisać test Turinga.
- Odróżnić podejście odgórne od oddolnego w AI.
- Wyjaśnić różnicę między wnioskowaniem w przód i wstecz w systemie ekspertowym.
- Opisać, czym jest ontologia, i podać prosty przykład.

### Etap 2: Sieci neuronowe (Lekcje 3–5)

**Cel:** Zbuduj sieć neuronową ręcznie, a następnie zobacz, jak frameworki to ułatwiają. Naucz się rozpoznawać przeuczenie.

**Wymagania wstępne:** Python i Jupyter działają na Twoim komputerze. Wybierz teraz TensorFlow albo PyTorch.

| Kolejność | Lekcja | Do wykonania | Frameworki | Szacowany czas |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Quizy, lektura, [notatnik Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Laboratorium: [klasyfikacja wieloklasowa](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Jeden notatnik | 1–2 godz., laboratorium dodatkowo 1–3 godz. |
| 4 | [Perceptron wielowarstwowy i tworzenie własnego frameworka](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Quizy, lektura, [notatnik OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Laboratorium: [MNIST z własnym frameworkiem](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Jeden notatnik | 1–2 godz., laboratorium dodatkowo 1–3 godz. |
| 5 | [Wprowadzenie do frameworków i przeuczenia](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Quizy, lektura. Jeden z: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow z Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb)lub [Keras (wysokiego poziomu)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Laboratorium: [klasyfikacja z PyTorch lub TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5–3 godz., laboratorium dodatkowo 1–3 godz. |

Przegląd [sekcji](./lessons/3-NeuralNetworks/README.md) wprowadza model neuronu. Jeśli chcesz szybko przejść dalej, Lekcja 5 wspomina, że możesz pominąć notatniki niskiego poziomu i przejść od razu do notatnika wysokiego poziomu.

**Punkt kontrolny.** Możesz przejść dalej, gdy potrafisz:

- Opisać sztuczny neuron jako wejścia, wagi i funkcję aktywacji.
- Wyjaśnić własnymi słowami, na czym polegają spadek gradientowy i propagacja wsteczna.
- Wytrenować model na cyfrach MNIST i podać jego dokładność.
- Powiedzieć, jak wykryć przeuczenie, i wymienić jeden sposób na jego ograniczenie.

### Etap 3: Widzenie komputerowe (Lekcje 6–12 oraz materiały dodatkowe)

**Cel:** Pracuj z obrazami: przetwarzaj je, klasyfikuj, generuj, wykrywaj w nich obiekty i oznaczaj piksele.

**Wymagania wstępne:** Swobodnie opanowany punkt kontrolny Etapu 2. Kilka notatników pobiera zbiory danych lub wstępnie wytrenowane modele.

| Kolejność | Lekcja | Do wykonania | Frameworki | Szacowany czas |
| -- | -- | -- | -- | -- |
| 6 | [Wprowadzenie do widzenia komputerowego. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [Notatnik OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Laboratorium: [wykrywanie ruchu za pomocą przepływu optycznego](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1–2 godz., laboratorium dodatkowo 1–3 godz. |
| 7 | [Konwolucyjne sieci neuronowe](./lessons/4-ComputerVision/07-ConvNets/README.md) | Jeden notatnik: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) lub [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Lektura: [architektury CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Laboratorium: [pyszczki zwierząt](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1–2 godz., laboratorium dodatkowo 1–3 godz. |
| 8 | [Wstępnie wytrenowane sieci i uczenie transferowe](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Jeden notatnik: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) lub [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Lektura: [Sztuczki treningowe](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Materiał dodatkowy: [Adversarial Cat](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Laboratorium: [Oxford pets](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5–3 godz., laboratorium dodatkowo 1–3 godz. |
| 9 | [Autoenkodery i VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Jeden notatnik: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) lub [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Zadanie to ćwiczenie na końcu notatnika TensorFlow. | PyTorch, TensorFlow | 1–2 godz. |
| 10 | [Generatywne sieci przeciwstawne i transfer stylu](./lessons/4-ComputerVision/10-GANs/README.md) | Jeden notatnik: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) lub [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Opcjonalnie: [Transfer stylu](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5–3 godz. |
| 11 | [Wykrywanie obiektów](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Oba notatniki uczą różnych rzeczy: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) i [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Laboratorium: [wykrywanie głowy](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1–2 godz. na notatnik, laboratorium dodatkowo 1–3 godz. |
| 12 | [Segmentacja semantyczna. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Jeden notatnik: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) lub [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Laboratorium: [segmentacja ciała](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), do której potrzebne jest ręczne pobranie zbioru danych z Kaggle. | PyTorch, TensorFlow | 1–2 godz., laboratorium dodatkowo 1–3 godz. |
| Opcjonalnie | [Generowanie i edytowanie obrazów za pomocą modelu obrazowego MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [Notatnik MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Hostowany, wymaga konta Azure, kosztuje za każdy obraz i nie został zweryfikowany na żywo. Aktualny model znajdziesz w lekcji. | Model hostowany | 1–2 godz. plus konfiguracja Azure |
| Dodatkowo | [Sieci multimodalne, CLIP i VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [Notatnik CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Zobacz lekcję | 1–2 godz. |

Uwagi dotyczące tego etapu:

- Lekcja 15 oferuje również [trenowanie Word2Vec i FastText za pomocą Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Trenuje własne wektory i porównuje je w klasyfikatorze wiadomości. Użyj jego [osobnego pliku requirements](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) z Pythonem 3.11 lub 3.12.
- Plik [README Lekcji 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) informuje, że sekcja VAE w notatniku TensorFlow korzysta ze starszych interfejsów API, których Keras 3 nie obsługuje, i wskazuje zamiast tego przykład dla Keras.
- Plik [README Lekcji 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) oznacza artykuły o YOLO jako historyczne. Przeczytaj je, aby poznać przedstawione w nich koncepcje.
- Laboratorium MAI służy do tworzenia i edytowania obrazów. Nie klasyfikuje ani nie wykrywa obiektów, więc nie zastępuje Lekcji 7–12.

**Punkt kontrolny.** Możesz przejść dalej, gdy potrafisz:

- Wczytać obraz za pomocą OpenCV i zastosować prosty filtr lub operację.
- Wyjaśnić, jak działają filtry sieci konwolucyjnej i czym jest architektura piramidalna.
- Opisać uczenie transferowe i użyć wstępnie wytrenowanej sieci jako ekstraktora cech.
- Wyjaśnić, jak generator i dyskryminator uczą się, rywalizując ze sobą.
- Zdefiniować IoU i tłumienie niemaksymalne oraz powiedzieć, co segmentacja wnosi do wykrywania obiektów.

### Etap 4: Przetwarzanie języka naturalnego (Lekcje 13–20)

**Cel:** Przekształcaj tekst w liczby, poznaj osadzenia słów, a następnie przejdź od sieci rekurencyjnych do transformerów i modeli językowych.

**Wymagania wstępne:** Przeczytaj [plik README sekcji NLP](./lessons/5-NLP/README.md) zanim cokolwiek zainstalujesz. Wyjaśnia on ograniczenia bibliotek i podpowiada, jak oszczędzać pamięć GPU. Informuje, że pliki wymagań z lekcji są nieaktualne i nie należy instalować ich bez zmian.

| Kolejność | Lekcja | Do wykonania | Frameworki | Szacowany czas |
| -- | -- | -- | -- | -- |
| 13 | [Reprezentacja tekstu. BoW i TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Jeden notatnik: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) lub [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Zadanie: [notatniki](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1–2 godz. |
| 14 | [Osadzenia. Word2Vec i GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Jeden notatnik: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) lub [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Zadanie: [notatniki](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1–2 godz. |
| 15 | [Modelowanie języka](./lessons/5-NLP/15-LanguageModeling/README.md) | Jeden notatnik CBoW: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) lub [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Laboratorium: [wytrenuj model skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1–2 godz., laboratorium dodatkowo 1–3 godz. |
| 16 | [Rekurencyjne sieci neuronowe](./lessons/5-NLP/16-RNN/README.md) | Jeden notatnik: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) lub [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Zadanie: [notatniki](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1–2 godz. |
| 17 | [Generatywne sieci rekurencyjne](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Jeden notatnik: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) lub [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Laboratorium: [generowanie tekstu na poziomie słów](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1–2 godz., laboratorium dodatkowo 1–3 godz. |
| 18 | [Transformery i BERT](./lessons/5-NLP/18-Transformers/README.md) | Jeden notatnik: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) lub [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Zadanie: [zobacz lekcję](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1–2 godz. |
| 19 | [Rozpoznawanie nazwanych jednostek](./lessons/5-NLP/19-NER/README.md) | [Notatnik NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). Laboratorium: [jednostki medyczne](./lessons/5-NLP/19-NER/lab/README.md), do którego potrzebny jest zbiór danych pobierany po rejestracji. | Tylko TensorFlow | 1–2 godz., laboratorium dodatkowo 1–3 godz. |
| 20 | [Wstępnie wytrenowane duże modele językowe](./lessons/5-NLP/20-LangModels/README.md) | [Notatnik GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Uruchamia model lokalnie. Opcjonalnie można skorzystać z hostowanej wersji opisanej w lekcji. | Tylko PyTorch | 1–2 godz. |

Uwagi dotyczące tego etapu:

- Lekcja 20 wymienia kilka modeli jako przykłady historyczne. Pokazują one rozwój tej dziedziny. Informacje o aktualnym hostowanym modelu znajdziesz w lekcji oraz w podanym w niej harmonogramie wycofywania.
- README sekcji NLP zaleca użycie GPU w przypadku dużych modeli i podaje wskazówki dotyczące problemów z pamięcią GPU.

**Punkt kontrolny.** Możesz przejść dalej, gdy potrafisz:

- Przekształcić zdanie w wektor worków słów lub TF-IDF i wyjaśnić, dlaczego TF-IDF zmniejsza wagę często występujących słów.
- Wyjaśnić, czym jest embedding słowa, i używać wstępnie wytrenowanych embeddingów.
- Opisać, jak komórka rekurencyjna i LSTM zapamiętują wcześniejsze słowa.
- Ogólnie wyjaśnić mechanizm self-attention i powiedzieć, czym BERT różni się od sieci rekurencyjnej.
- Powiedzieć, co mierzy perplexity oraz czym różni się model lokalny od hostowanego.

### Etap 5: Inne techniki (Lekcje 21–23)

**Cel:** Poznaj podejścia spoza głównego nurtu sieci neuronowych: ewolucję, uczenie przez nagrody i grupy agentów.

**Wymagania wstępne:** Lekcje 21 i 23 wymagają niewielkiej wiedzy z wcześniejszych etapów. Lekcja 22 opiera się na lekcjach o sieciach neuronowych.

| Kolejność | Lekcja | Co zrobić | Frameworki | Szacowany czas |
| -- | -- | -- | -- | -- |
| 21 | [Algorytmy genetyczne](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Notatnik o algorytmach genetycznych](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Zadanie: [Równanie diofantyczne](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Jeden notatnik | 1–2 godz. |
| 22 | [Głębokie uczenie ze wzmocnieniem](./lessons/6-Other/22-DeepRL/README.md) | Jeden notatnik z CartPole: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) lub [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Laboratorium: [wytrenuj Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5–3 godz., laboratorium dodatkowo 1–3 godz. |
| 23 | [Systemy wieloagentowe](./lessons/6-Other/23-MultiagentSystems/README.md) | Czytanie i modele NetLogo. Zadanie: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Brak | 1–2 godz. |

W lekcji 22 używany jest Gymnasium. Po wypróbowaniu notatnika z metodą gradientu polityki lub aktorem-krytykiem porównaj go z [Deep Q-Networks w PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), które uczy się wartości każdej akcji. Zarezerwuj dodatkowy czas na 400 epizodów treningowych. Wyświetlenie środowiska na ekranie wymaga dodatkowych bibliotek i wyświetlacza. Wyniki z jednego uruchomienia z ustalonym ziarnem losowości nie potwierdzają powtarzalności w kolejnych uruchomieniach.

**Punkt kontrolny.** Możesz przejść dalej, gdy potrafisz:

- Opisać etapy algorytmu genetycznego: populację, selekcję, krzyżowanie i mutację.
- Wyjaśnić własnymi słowami, czym są polityka i nagroda w uczeniu ze wzmocnieniem.
- Uruchomić środowisko Gymnasium i opisać, co agent obserwuje i robi.
- Opisać, co symuluje model NetLogo i jakie są jego ograniczenia.

### Etap 6: Etyka (Lekcja 24)

**Cel:** Poznaj zasady odpowiedzialnej AI i dowiedz się, dlaczego mają znaczenie dla tworzonych przez Ciebie rozwiązań.

**Wymagania wstępne:** Tekst lekcji mówi, że na tym etapie kurs jest już prawie ukończony, dlatego najlepiej przerobić ją jako ostatnią. Możesz przeczytać ją wcześniej, jeśli chcesz.

| Kolejność | Lekcja | Co zrobić | Frameworki | Szacowany czas |
| -- | -- | -- | -- | -- |
| 24 | [Etyka AI i odpowiedzialna AI](./lessons/7-Ethics/README.md) | Quizy, lektura i powiązana ścieżka Microsoft Learn do samodzielnej nauki. | Brak | 20–40 min |

**Punkt kontrolny.** Możesz ukończyć kurs, gdy potrafisz:

- Wymienić sześć zasad odpowiedzialnej AI omówionych w lekcji i podać przykład każdej z nich.
- Wyjaśnić, dlaczego samo zrównoważenie danych nie gwarantuje sprawiedliwości.
- Wymienić dwa narzędzia z Responsible AI Toolbox.

## Wskazówki dotyczące nauki

1. **Uruchom ponownie i wykonaj wszystko.** Zanim zaufasz notatnikowi, uruchom ponownie jądro i wykonaj każdą komórkę od początku. Strona z instrukcjami uruchamiania to zaleca, ponieważ stare wyniki nie pokazują, czy aktualny kod działa.
2. **Zmieniaj tylko jedną rzecz naraz.** Wiele notatników zawiera ćwiczenia wymagające modyfikacji kodu. Zmień jedno ustawienie, uruchom kod i zapisz, co się zmieniło.
3. **Prowadź dziennik nauki.** Po każdej lekcji zapisz trzy rzeczy: czego się nauczyłeś, co było niejasne i czego chcesz spróbować dalej.
4. **Rozwiązuj quizy.** Pierwszy quiz podpowiada, na co zwrócić uwagę. Drugi pokazuje, co zostało w pamięci.
5. **Wybierz jeden framework.** W lekcjach zaznaczono, że możesz korzystać z jednego frameworka. Zmiana w trakcie utrudnia porównania.
6. **Jeśli trening trwa zbyt długo, użyj mniejszej opcji.** Przewodnik rozwiązywania problemów sugeruje użycie przykładowych danych, a README NLP zaleca zmniejszenie rozmiaru minibatcha, gdy zabraknie pamięci. Jeśli nie możesz czekać, odczytaj zapisane wyniki w notatniku.
7. **Przeczytaj, zanim uruchomisz.** Przejrzyj kod przed jego uruchomieniem i nie wczytuj notatników ani plików modeli z niezaufanych źródeł.
8. **Oddzielaj środowiska.** Jeśli lekcja wymaga innej wersji biblioteki, utwórz nowe środowisko. Nie aktualizuj wszystkiego w środowisku kursu.

## Kontynuuj naukę

### Microsoft Learn

README kursu zawiera odnośniki do tych modułów i kolekcji:

- [Kolekcja Microsoft Learn dla tego kursu](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Wprowadzenie do wizji komputerowej z TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Wprowadzenie do przetwarzania języka naturalnego z TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Stosuj zasady i praktyki odpowiedzialnej AI](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Rozpocznij pracę z aplikacjami AI i agentami na platformie Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Twórz aplikacje generatywnej AI w Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Inne programy nauczania

README kursu zawiera listę powiązanych kursów tego samego zespołu. To dobre kolejne kroki:

| Jeśli chcesz poznać... | Wypróbuj |
| -- | -- |
| Klasyczne uczenie maszynowe | [ML dla początkujących](https://aka.ms/ml-beginners) |
| Pracę z danymi | [Nauka o danych dla początkujących](https://aka.ms/datascience-beginners) |
| Aplikacje generatywnej AI | [Generatywna AI dla początkujących](https://github.com/microsoft/generative-ai-for-beginners) |
| Agentów | [Agenci AI dla początkujących](https://github.com/microsoft/ai-agents-for-beginners) |
| Protokół Model Context | [MCP dla początkujących](https://github.com/microsoft/mcp-for-beginners) |

Pełną listę znajdziesz w sekcji „Other Curricula” w [README kursu](./README.md) .

### Społeczność

- Dołącz do [serwera Microsoft Foundry na Discordzie](https://discord.gg/nTYy5BXMWG) , aby poznać innych uczestników.
- Pytania dotyczące produktów zadawaj na [forum Microsoft Foundry Developer](https://aka.ms/foundry/forum).
- Dołącz do [dyskusji o kursie](https://github.com/microsoft/AI-For-Beginners/discussions) lub [zgłoś problem](https://github.com/microsoft/AI-For-Beginners/issues) , jeśli znajdziesz błąd.

## Częste problemy

Te wpisy znajdują się w [przewodniku rozwiązywania problemów](./troubleshoot.md). Zacznij od niego, aby poznać kolejne kroki.

| Jeśli pojawia się... | Przeczytaj |
| -- | -- |
| `ModuleNotFoundError` błąd importu lub inny błąd albo używana jest niewłaściwa wersja Pythona | Problemy ze środowiskiem Pythona (punkt 2) |
| `jupyter: command not found` | Jupyter nie jest zainstalowany (punkt 3) |
| konflikty wersji lub ostrzeżenia o niezgodnych pakietach | Konflikty wersji zależności (punkt 4) |
| brak konfiguracji lub `KeyError` ustawienia | Nie ustawiono zmiennych środowiskowych (punkt 5) |
| notatnik, którego nie można otworzyć | Nie można otworzyć ani uruchomić notatnika (punkt 6) |
| jądro ulega awarii lub uruchamia się ponownie albo kończy się pamięć | Awaria lub zawieszanie się jądra (punkt 7) |
| wolno działające notatniki | Wolno działające notatniki (punkt 8) |
| nieudane klonowanie | Nie można prawidłowo sklonować repozytorium (punkt 1) |

Nadal nie możesz rozwiązać problemu? Najpierw przeszukaj [istniejące zgłoszenia](https://github.com/microsoft/AI-For-Beginners/issues) , a następnie otwórz nowe zgłoszenie, podając nazwę lekcji i pełny komunikat o błędzie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->