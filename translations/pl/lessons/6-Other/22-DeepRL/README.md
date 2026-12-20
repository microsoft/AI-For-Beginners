# Uczenie ze wzmocnieniem głębokim

Uczenie ze wzmocnieniem (RL) jest uznawane za jeden z podstawowych paradygmatów uczenia maszynowego, obok uczenia nadzorowanego i nienadzorowanego. W uczeniu nadzorowanym korzystamy ze zbioru danych z już znanymi wynikami, natomiast RL opiera się na **uczeniu się przez działanie**. Na przykład gdy po raz pierwszy widzimy grę komputerową, zaczynamy grać, nawet nie znając jej zasad. Wkrótce potrafimy poprawiać swoje umiejętności, po prostu grając i dostosowując swoje zachowanie.

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ai/quiz/43)

Do przeprowadzenia RL potrzebujemy:

* „ **środowiska** lub **symulatora** określającego zasady gry. Powinniśmy móc przeprowadzać eksperymenty w symulatorze i obserwować ich wyniki.
* pewnej **funkcji nagrody**, wskazującej, jak pomyślny był nasz eksperyment. Jeśli uczymy się grać w grę komputerową, nagrodą będzie nasz wynik końcowy.

Agent wykorzystuje nagrody do dostosowywania swojego zachowania w kolejnych epizodach, choć poszczególne epizody nie muszą przynosić poprawy. Niektóre środowiska przekazują informację zwrotną po każdej akcji, inne zaś zapewniają rzadkie lub opóźnione nagrody. Pojedyncza nagroda nie zawsze wskazuje, w jakim stopniu wcześniejsza akcja przyczyniła się do wyniku końcowego.

Podczas RL zazwyczaj przeprowadzamy wiele eksperymentów. W każdym z nich musimy znaleźć równowagę między stosowaniem najlepszej poznanej dotąd strategii (**wykorzystywaniem**) a odkrywaniem nowych możliwych stanów (**eksploracją**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) jest rozwijanym następcą OpenAI Gym. Udostępnia wspólny interfejs do środowisk takich jak CartPole i Mountain Car; niektóre środowiska wymagają dodatkowych pakietów. Informacje o konfiguracji znajdziesz w [przewodniku podstawowej obsługi](https://gymnasium.farama.org/introduction/basic_usage/) .

> Poniższe notatniki z CartPole korzystają z Gymnasium. Jeden używa TensorFlow, a dwa — PyTorch. Opcjonalna wizualizacja wymaga `classic-control` extra (`pip install "gymnasium[classic-control]"`) oraz wyświetlacza. Wyniki treningu różnią się między uruchomieniami; agent może potrzebować dłuższego treningu, zanim nauczy się utrzymywać drążek w równowadze.

## Utrzymywanie równowagi w CartPole

Prawdopodobnie wszyscy widzieliście nowoczesne urządzenia do utrzymywania równowagi, takie jak *Segway* lub *żyrodeskorolki*. Potrafią automatycznie utrzymywać równowagę, dostosowując ustawienie kół w reakcji na sygnał z akcelerometru lub żyroskopu. W tej sekcji nauczymy się rozwiązywać podobny problem — utrzymywać drążek w równowadze. Przypomina to sytuację, w której cyrkowiec utrzymuje drążek na dłoni, ale w tym przypadku równoważenie odbywa się tylko w jednym wymiarze.

Uproszczona wersja problemu utrzymywania równowagi jest znana jako problem **CartPole** . W środowisku CartPole mamy poziomy wózek, który może poruszać się w lewo lub w prawo, a naszym celem jest utrzymanie pionowego drążka na jego górze podczas ruchu wózka.

<img alt="a cartpole" src="../../../../../translated_images/pl/cartpole.f52a67f27e058170.webp" width="200"/>

Aby utworzyć to środowisko i z niego korzystać, potrzebujemy kilku wierszy kodu Python:

```python
import gymnasium as gym
env = gym.make("CartPole-v1")

# The seeds make this random run repeatable.
observation, info = env.reset(seed=42)
env.action_space.seed(42)
done = False
total_reward = 0
while not done:
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    done = terminated or truncated

print(f"Total reward: {total_reward}")
env.close()
```

Dostęp do każdego środowiska uzyskujemy w ten sam sposób:
* `env.reset()` rozpoczyna epizod. Zwraca pierwszą obserwację oraz `info` słownik z dodatkowymi informacjami.
* `env.step(action)` wykonuje akcję i zwraca pięć wartości: następną obserwację, nagrodę, `terminated`, `truncated` oraz `info`.
  * `terminated` ma wartość `True` gdy zadanie osiągnie stan końcowy. W CartPole dzieje się tak, gdy drążek przechyli się zbyt mocno albo wózek odjedzie zbyt daleko od środka.
  * `truncated` ma wartość `True` gdy epizod zostanie zatrzymany przez ograniczenie zewnętrzne, na przykład maksymalną liczbę kroków.
  * Każdy z tych warunków kończy epizod, więc wykonujemy pętlę, dopóki `terminated or truncated`.

Dlaczego są dwie flagi? Po upływie limitu czasu drążek mógłby nadal utrzymywać się w równowadze, dlatego algorytm uczący się może korzystać z własnego oszacowania przyszłej nagrody. Uczenie się na podstawie własnego oszacowania przyszłej nagrody, zamiast czekania na rzeczywiste nagrody, nazywa się **bootstrappingiem**. Po upadku nie można już nic zdobyć, więc nie ma czego szacować. Do tej koncepcji wrócisz w notatnikach poświęconych metodzie actor-critic.

Ten przykład działa bez wyświetlacza i używa losowej strategii, więc nie trenuje agenta. Aby wyświetlić okno wizualizacji, utwórz osobne środowisko z `render_mode="human"`; renderowanie wymaga zgodnego wyświetlacza i zależności classic-control.

> Wiele starszych samouczków przygotowano dla wcześniejszych wersji pakietu `gym` , w których `step()` zwraca cztery wartości. Jeśli widzisz `ValueError: too many values to unpack (expected 4)`, kod oczekuje czterech wartości; Gymnasium zwraca pięć, jak pokazano powyżej.

W powyższym przykładzie na każdym kroku wykonujemy losową akcję, dlatego epizod jest bardzo krótki:

![wózek CartPole bez utrzymywania równowagi](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

Celem algorytmu RL jest wytrenowanie modelu — tak zwanej **strategii** &pi; — który zwraca akcję w odpowiedzi na dany stan. Strategię możemy też uznać za probabilistyczną, np. dla każdego stanu *s* i akcji *a* zwraca ona prawdopodobieństwo &pi;(*a*|*s*) wykonania akcji *a* w stanie *s*.

## Algorytm gradientów strategii

Najbardziej oczywistym sposobem modelowania strategii jest utworzenie sieci neuronowej, która przyjmuje stany jako dane wejściowe i zwraca odpowiadające im akcje (a właściwie prawdopodobieństwa wszystkich akcji). W pewnym sensie przypominałoby to zwykłe zadanie klasyfikacji, z istotną różnicą — z góry nie wiemy, jakie akcje należy wykonywać na poszczególnych krokach.

Chodzi tu o oszacowanie tych prawdopodobieństw. Dla każdego kroku obliczamy **zdyskontowany zwrot**: czyli nagrodę na tym kroku oraz przyszłe nagrody ważone kolejnymi potęgami &gamma; (na przykład 0,99). Z perspektywy danego kroku nagrody odleglejsze w czasie mają więc mniejszą wagę. Aktualizacja strategii zwiększa prawdopodobieństwo akcji powiązanych z wyższymi zwrotami.

> Dowiedz się więcej o algorytmie gradientu strategii i zobacz go w działaniu w [przykładowym notatniku](CartPole-RL-TF.ipynb).

## Algorytm actor-critic

Ulepszona wersja podejścia opartego na gradientach strategii nosi nazwę **actor-critic**. Jego główna idea polega na trenowaniu sieci neuronowej tak, aby zwracała dwie rzeczy:

* Strategię, która określa wybieraną akcję. Ta część nazywa się **aktorem**
* Oszacowanie łącznej nagrody, jakiej możemy oczekiwać w danym stanie — tę część nazywamy **krytykiem**.

W przeciwieństwie do przeciwstawnych ról w [GAN](../../4-ComputerVision/10-GANs/README.md), aktor i krytyk współpracują: krytyk szacuje oczekiwany zwrot i pomaga trenować aktora. Mogą współdzielić niektóre warstwy sieci.

Ponieważ znamy zarówno rzeczywiste nagrody skumulowane, jak i wyniki zwracane przez krytyka podczas eksperymentu, stosunkowo łatwo jest zbudować funkcję straty minimalizującą różnicę między nimi. Otrzymujemy w ten sposób **stratę krytyka**. Możemy obliczyć **stratę aktora** stosując to samo podejście co w algorytmie gradientu strategii.

Po uruchomieniu jednego z tych algorytmów możemy oczekiwać, że nasz CartPole będzie zachowywał się następująco:

![wózek CartPole utrzymujący równowagę](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## RL oparte na wartościach: głębokie sieci Q (DQN)

Metody gradientów strategii, w tym actor-critic, uczą się bezpośrednio **strategii** . Inna rodzina algorytmów RL uczy się, jak **wartościowa** jest każda akcja, a następnie wyprowadza strategię na podstawie tych wartości.

Kluczowym elementem jest **funkcja Q** (Q oznacza *jakość*). *Q*(*s*, *a*) to łączna zdyskontowana nagroda, jakiej oczekujemy, jeśli wykonamy akcję *a* w stanie *s*, i będziemy dalej grać najlepiej, jak potrafimy. Gdybyśmy znali *Q*, , wyznaczenie strategii byłoby proste — w każdym stanie wybieralibyśmy akcję o najwyższej wartości:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ W sekcji Actor-Critic *krytyk* szacował wartość **stanu** *V*(*s*). Funkcja Q jest podobna, ale szacuje wartość pary **stan–akcja**, , co pozwala wybierać między akcjami bez osobnego aktora.

### Równanie Bellmana

Funkcja Q ma przydatną właściwość rekurencyjną. Wartość wykonania akcji *a* w stanie *s* to nagroda *r* otrzymana od razu, powiększona o zdyskontowaną wartość najlepszej akcji w następnym stanie *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Tutaj &gamma; to ten sam współczynnik dyskontowy, którego używaliśmy w metodach gradientów strategii. Klasyczny algorytm **Q-learning** przechowuje *Q* w tabeli (jeden wiersz dla każdego stanu i jedna kolumna dla każdej akcji) i wielokrotnie przesuwa każdą wartość w kierunku prawej strony tego równania. Współczynnik uczenia &alpha; określa wielkość każdej aktualizacji:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Tabela sprawdza się tylko wtedy, gdy liczba stanów jest niewielka. W CartPole stan składa się z 4 liczb ciągłych, więc możliwych stanów jest nieskończenie wiele. Pomysł stojący za **głęboką siecią Q (DQN)** polega na zastąpieniu tabeli siecią neuronową, która przyjmuje stan i zwraca jedną wartość Q dla każdej akcji (w przypadku CartPole są to dwie wartości: „pchnięcie w lewo” i „pchnięcie w prawo”). Trenujemy ją jak model regresyjny, którego wartość docelowa wynika z równania Bellmana:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Notatnik używa **straty Hubera** (`smooth_l1_loss` z domyślnym progiem równym 1): dla małych błędów jest kwadratowa, a dla dużych — liniowa, więc sporadyczne duże błędy mają mniejszy wpływ niż w przypadku błędu kwadratowego. Tylko `terminated` ucina przyszłą nagrodę. Zakończenie epizodu z powodu limitu czasu kończy pętlę epizodu, ale nadal pozwala na bootstrapping na podstawie końcowej obserwacji.

### Sztuczki, dzięki którym DQN działa

Trenowanie sieci na podstawie jej własnych przewidywań jest niestabilne, ponieważ cel zmienia się w trakcie uczenia, a kolejne kroki jednego epizodu są silnie ze sobą powiązane (w przeciwieństwie do potasowanych przykładów w zwykłym zbiorze danych). Algorytm DQN, rozsławiony przez [wyniki DeepMind w grach Atari](https://www.nature.com/articles/nature14236), wykorzystuje trzy elementy, aby sobie z tym poradzić:

* **Bufor powtórek**. Zapisujemy każde przejście (*s*, *a*, *r*, *s'*, *zakończone*) w dużej pamięci i trenujemy na małych, losowych partiach danych. Ogranicza to korelację między przykładami w partii i pozwala wielokrotnie wykorzystywać każde doświadczenie.
* **Sieć docelowa**. Utrzymujemy drugą kopię sieci, używaną wyłącznie do obliczania wartości docelowych, i aktualizujemy ją powoli (na przykład okresowo kopiujemy wagi albo nieznacznie je dostosowujemy na każdym kroku). Wartości docelowe przez pewien czas pozostają niezmienne, co znacznie stabilizuje problem regresji.
* **&epsilon;Eksploracja ε-zachłanna**. Z prawdopodobieństwem &epsilon; wykonujemy losową akcję, a w przeciwnym razie wybieramy akcję o najwyższej wartości Q. Zaczynamy od wartości &epsilon; bliskiej 1 (czyli głównie **eksploracji**) i stopniowo ją zmniejszamy (coraz bardziej **wykorzystując wiedzę**), co odpowiada równowadze omówionej na początku tej lekcji.

### Metody oparte na wartościach a metody oparte na strategii

| | **Oparte na wartościach** (Q-learning, DQN) | **Oparte na strategii** (Gradienty strategii, Actor-Critic) |
|---|---|---|
| Czego uczy się sieć | Wartości Q poszczególnych akcji | Prawdopodobieństwa poszczególnych akcji (a w przypadku actor-critic — także wartość stanu) |
| Jak wybieramy akcję | Najwyższa wartość Q (strategia jest *niejawna*) | Losowanie z sieci strategii (strategia jest *jawna*) |
| Przestrzeń akcji | Tylko akcje dyskretne (trzeba znaleźć maksimum spośród akcji) | Akcje dyskretne lub ciągłe |
| Eksploracja | &epsilon;ε-zachłanna, dodawana ręcznie | Wynika z losowości samej strategii |
| Ponowne wykorzystanie danych | Duże — wcześniejsze doświadczenia pozostają przydatne (bufor powtórek) | Małe — zazwyczaj każde doświadczenie służy do jednej aktualizacji |
| Typowa słabość | Może być niestabilny i wrażliwy na hiperparametry | Duża wariancja, potrzeba wielu epizodów |

**Którą metodę wybrać?** DQN sprawdza się w przypadku małego zbioru akcji dyskretnych, takich jak pchanie wózka CartPole w lewo lub w prawo. W przypadku akcji ciągłych, takich jak moment obrotowy przegubu robota, warto rozważyć metodę gradientu strategii lub actor-critic przeznaczoną dla akcji ciągłych. Tabela opisuje te wprowadzające implementacje, a nie wszystkie warianty poszczególnych metod.

## ✍️ Ćwiczenia: gradienty strategii, actor-critic i DQN

Kontynuuj naukę w następujących notatnikach:

* [RL w TensorFlow](CartPole-RL-TF.ipynb)
* [RL w PyTorch](CartPole-RL-PyTorch.ipynb)
* [Głęboka sieć Q (DQN) w PyTorch](CartPole-DQN-PyTorch.ipynb)

### Rejestr wykonania DQN

**WYKONANO W CAŁOŚCI, 12 grudnia 2026 r.:** Wszystkie 11 komórek kodu uruchomiono w nowym kontenerze Docker z systemem Linux, bez dostępu do sieci, z Pythonem 3.12.16 i PyTorch 2.15.0+cu132 (tylko CPU), Gymnasium 1.4.0, NumPy 1.26.4 i Matplotlib 3.9.4. Kontener miał limit dwóch procesorów; PyTorch korzystał z jednego wątku CPU. Trening z ziarnem 0 objął wszystkie 400 epizodów i 46 301 kroków środowiska. Czas treningu wyniósł 83,2 sekundy; cały notatnik wykonał się w 89,688 sekundy.

Najlepsza średnia z 20 epizodów treningowych dla wybranego punktu kontrolnego wyniosła 282,4. W 10 osobnych epizodach ewaluacyjnych (ziarna 10000–10009), polityka zachłanna uzyskała średnią nagrodę 277,6, odchylenie standardowe 60,3 i zakres 188–420. Losowy agent bazowy w 50 epizodach (ziarna 10000–10049) uzyskał średnią 20,2, odchylenie standardowe 8,0 i zakres 9–50. Notebook zawiera rzeczywiste wyniki i wykres treningu. Ten przebieg dał lepsze wyniki niż losowe działania, ale **nie** rozwiązał zadania CartPole przy limicie 500 kroków.

**NIE URUCHOMIONO:** Wykonania na GPU, interaktywnego renderowania, innych systemów operacyjnych ani opcjonalnych eksperymentów dodatkowych. Te wyniki opisują jeden ziarno treningowe, a nie niezawodność dla różnych ziaren ani gwarancję działania na innym komputerze.

## Inne zadania RL

Uczenie ze wzmocnieniem to obecnie szybko rozwijająca się dziedzina badań. Oto kilka interesujących przykładów uczenia ze wzmocnieniem:

* Nauczenie komputera gry w **gry Atari**. Agent może wykorzystywać obrazy ekranu jako obserwacje, a CNN do wyodrębniania cech; środowisko dostarcza nagrodę. Środowiska Atari wymagają osobnego `ale-py` pakietu; zobacz [przewodnik instalacji Arcade Learning Environment](https://ale.farama.org/getting-started/).
* Nauczenie komputera gry w planszówki, takie jak szachy i Go. W 2017 roku **AlphaZero** nauczył się od podstaw grać w szachy, shogi i Go, grając sam ze sobą i doskonaląc się z każdym krokiem.
* W przemyśle RL służy do tworzenia systemów sterowania na podstawie symulacji. Do tego celu stworzono Project Bonsai firmy Microsoft, ale usługa nie jest już dostępna (strona produktu została usunięta).

## Podsumowanie

Przedstawiliśmy trzy sposoby trenowania agentów na podstawie nagród: gradienty polityki, uczenie aktor-krytyk i głębokie sieci Q. Wyniki zależą od środowiska, algorytmu i losowych wyborów, więc trening nie zawsze kończy się sukcesem. To normalne w uczeniu ze wzmocnieniem, a ponowne próby z dłuższym treningiem lub innymi ustawieniami są częścią pracy.

Aby rzetelnie ocenić agenta:

* Zapisz użyte wersje bibliotek, hiperparametry, środowisko i ziarna losowe.
* Testuj wytrenowaną politykę w osobnych epizodach, używając ziaren, których nie użyto podczas treningu.
* Porównaj ją z agentem wybierającym losowe działania.
* Podaj średnią i rozrzut zwrotów z wielu epizodów i kilku przebiegów treningowych, a nie tylko najlepszy wynik.

Ziarna ułatwiają powtórzenie przebiegu, ale wyniki mogą się różnić na innym sprzęcie lub oprogramowaniu.

To dopiero początek Twojej przygody z RL. Poniższe wyzwanie i zadanie pozwolą Ci poćwiczyć, a najlepszym sposobem na zgłębienie tematu jest osobny kurs.

## 🚀 Wyzwanie

Poznaj zastosowania wymienione w sekcji „Inne zadania RL” i spróbuj zaimplementować jedno z nich!

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Powtórka i samodzielna nauka

Dowiedz się więcej o klasycznym uczeniu ze wzmocnieniem w naszym [programie nauczania „Uczenie maszynowe dla początkujących”](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Obejrzyj [ten świetny film](https://www.youtube.com/watch?v=qv6UVOQ0F44) o tym, jak komputer może nauczyć się grać w Super Mario.

## Zadanie: [Wytrenuj Mountain Car](lab/README.md)

Celem tego zadania jest wytrenowanie agenta w innym środowisku Gymnasium: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->