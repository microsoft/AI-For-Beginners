# Uruchom mały model językowy na własnym komputerze za pomocą Foundry Local

Wprowadzenie! Ten opcjonalny dodatek pokazuje, jak uruchomić **model językowy** (program, który odczytuje i generuje tekst) całkowicie **na własnym komputerze**. Wymagana ścieżka nie wymaga konta, klucza ani opłat, a model nie zostanie pobrany, dopóki nie wyrazisz na to zgody.

Zlecisz modelowi dwa niewielkie zadania. Najpierw przyporządkuje 20 wymyślonych pytań dotyczących pomocy w nauce do pięciu etykiet, a następnie **ocenisz** jego odpowiedzi za pomocą prostych reguł w Pythonie. Potem odpowie na pytanie, korzystając z niewielkiej funkcji wyszukiwania tylko do odczytu (czyli **narzędzia**) która wskazuje lekcję omawiającą dany temat. Bardzo mały model popełnia sporo błędów — i właśnie o to chodzi w tej lekcji: zmierzysz ich liczbę, ręcznie przeanalizujesz kilka z nich i zdecydujesz, na ile możesz zaufać modelowi.

Pozostałe lekcje nie zależą od tej, więc możesz ją teraz pominąć i wrócić do niej, kiedy zechcesz.

## Czego się nauczysz

* Czym jest Foundry Local i jak uruchomić model za pomocą jego pakietu SDK dla Pythona
* Jak sprawdzić informacje o modelu (rozmiar, licencję, urządzenie) *zanim* zgodzisz się go pobrać
* Jak wysłać pojedynczą wiadomość na czacie i odczytać odpowiedź, liczbę tokenów oraz czas wykonania
* Jak ocenić model na podstawie 20 oznaczonych pytań i dlaczego wynik wymaga podania *mianownika* („6 z 20”, a nie tylko wartości procentowej)
* Jak ręcznie przeanalizować jedną błędną odpowiedź i rozstrzygnąć, czy to błąd modelu, dyskusyjna etykieta, czy problem z ocenianiem
* Jak bezpiecznie umożliwić modelowi wywołanie narzędzia: sprawdzić argumenty, uruchomić funkcję tylko do odczytu i odesłać wynik

## Czym jest Foundry Local?

**Foundry Local** to środowisko uruchomieniowe firmy Microsoft, które pozwala uruchamiać modele AI na własnym urządzeniu. Udostępnia pakiet SDK dla języka Python **SDK** (zestaw narzędzi programistycznych: pakiet umożliwiający korzystanie z niego w kodzie), katalog modeli przygotowanych z myślą o zwykłych komputerach oraz automatyczne wykorzystanie sprzętu, z procesorem CPU jako rozwiązaniem awaryjnym. Każdy model może być dostępny w kilku *wariantach*. Wariant to kompilacja modelu dla określonego rodzaju sprzętu: procesora (CPU), karty graficznej (GPU) lub jednostki przetwarzania neuronowego (NPU). W tej lekcji zawsze wybieramy wariant CPU, aby każdy uczestnik uzyskał taki sam przebieg.

Dzięki SDK model działa **wewnątrz własnego programu w Pythonie**, więc nie trzeba uruchamiać osobnego serwera. Foundry Local ma też narzędzie wiersza poleceń (które jest nadal w wersji zapoznawczej) oraz opcjonalny lokalny serwer WWW. W tej lekcji nie używamy żadnego z nich.

Czy to rozwiązanie jest prywatne? Dokumentacja firmy Microsoft informuje, że polecenia i odpowiedzi są przetwarzane na urządzeniu, a Foundry Local może korzystać z sieci do pobierania modeli i składników oraz na potrzeby opcjonalnej diagnostyki. Nie wymaga subskrypcji platformy Azure. Uruchamianie modelu lokalnie sprawia, że tekst pozostaje na komputerze, ale nie gwarantuje, że model jest poprawny ani nieszkodliwy, dlatego przed użyciem modelu do czegokolwiek rzeczywistego przeczytaj sekcję „Odpowiedzialne korzystanie”.

Kilka pojęć używanych w tej lekcji:

| Pojęcie | Znaczenie w tym kontekście |
|---|---|
| model | duży plik zawierający liczby, które przekształcają tekst w odpowiedź |
| alias | krótka nazwa modelu w katalogu, na przykład `qwen2.5-0.5b` (oznacza `0.5b` zawiera około pół miliarda parametrów, które można dostosowywać — to niewiele w porównaniu z modelami używanymi przez hostowane usługi czatu) |
| token | niewielki fragment tekstu, mniej więcej krótkie słowo lub jego część |
| etykieta referencyjna | odpowiedź, którą uznaliśmy za prawidłową *zanim* jakikolwiek model zobaczył pytanie |
| mianownik | łączna liczba, względem której podaje się wynik: w zapisie „6 z 20” mianownikiem jest 20 |
| narzędzie | zwykła funkcja, której uruchomienia model może *zażądać* od twojego kodu |

## Zanim zaczniesz

| Czego potrzebujesz | Szczegóły |
|---|---|
| Python | od 3.11 do 3.14 — zakres zadeklarowany przez przypiętą wersję SDK. Lekcję sprawdziliśmy z rzeczywistym modelem w Pythonie 3.13.14, a testy jednostkowe uruchomiliśmy w każdej wersji z tego zakresu (zobacz [Co sprawdziliśmy, a czego nie](#what-we-tested-and-what-we-did-not)) |
| Miejsce na dysku | około 300 MB na pakiety Pythona oraz 822 MB na przetestowany model po wyrażeniu zgody na jego pobranie |
| Pamięć | w naszych testach skrypt zużywał maksymalnie około 1,6 GB |
| Czas | zarezerwuj kilka minut. W naszych testach uruchomienie SDK trwało od 20 do 36 sekund, a cała lekcja zajęła 97 sekund (najszybsze uruchomienie skryptu) do 213 sekund (uruchomienie notatnika) na obciążonym komputerze |
| Konto, klucz lub opłata | żadne z nich |
| Testowano na | laptopie z systemem Windows 11 x64, na którym model działał na procesorze CPU (zobacz Różnice między platformami) |

Jeśli nie skonfigurowano jeszcze Pythona na potrzeby kursu, zacznij od [Jak uruchamiać kod](../../0-course-setup/how-to-run.md).

## Instalacja

Otwórz terminal w tym folderze (`lessons/X-Extras/X2-FoundryLocal`) i utwórz **środowisko wirtualne**. To osobny folder na pakiety, dzięki czemu ta lekcja nie zmieni pozostałych środowisk Pythona.

W systemie Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

W systemie macOS lub Linux (sprawdziliśmy tylko polecenia dla systemu Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` musi wyświetlić wersję od 3.11 do 3.14. Jeśli zamiast tego używasz środowiska conda z kursu, uruchom `python --version` najpierw w tym środowisku, ponieważ to SDK nie instaluje się w starszych ani nowszych wersjach. `pip install -r requirements.txt` następnie zainstaluje SDK i jego zależności — to jedyny krok instalacji. Nie musisz instalować narzędzia wiersza poleceń Foundry Local.

Skrypt nie wymaga niczego więcej. Aby uruchomić **notatnik** z nowego środowiska wirtualnego, trzeba zainstalować w nim również jądro notatnika: uruchom `pip install ipykernel` w tym środowisku (notatnik uruchomiliśmy za pomocą `ipykernel` 7.4.0)albo użyj środowiska conda z kursu, które już je zawiera.

### Dlaczego używamy dokładnie tej wersji SDK?

`requirements.txt` zawiera jeden wiersz: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** celowo przypina jedną wersję. Wybraliśmy najnowszą wersję, która przeszła nasze testy, a nie najnowszą dostępną: 2026-12-11 najnowszą wersją w użytym przez nas indeksie pakietów była 2.5.0. W niewielkim teście narzędzia, który nie znajduje się w tym folderze (jedno narzędzie pogodowe, a następnie drugie żądanie odsyłające wynik działania narzędzia), wersja 2.4.1 wykorzystała wynik w swojej odpowiedzi, natomiast 2.5.0 wykonała to samo wywołanie narzędzia, a potem odpowiedziała: „Przykro mi, ale nie mogę pomóc w tej sprawie”. Test przeprowadziliśmy 2026-12-11 w wersjach 2.4.1 i 2.5.0. Wcześniejsze testy wersji 2.2.1, 2.3.0, 2.3.1 i 2.4.0 również dały prawidłową odpowiedź, ale ich nie powtarzaliśmy. Zwykły czat działał w wersji 2.5.0. Test wykorzystał jeden bardzo mały model, więc nie możemy stwierdzić, czy dotyczy to większych modeli; nie uruchomiliśmy też własnego skryptu z tej lekcji w wersji 2.5.0. Przypinamy wersję 2.4.1. Jeśli później zechcesz użyć nowszego SDK, uruchom ponownie testy jednostkowe i etap z narzędziem, zanim mu zaufasz.
* **`; python_version < "3.15"`** to *znacznik*. Informuje pip, by używał tego wiersza tylko w Pythonie starszym niż 3.15, ponieważ metadane SDK deklarują obsługę Pythona w wersjach od 3.11 do 3.14. W Pythonie 3.15 pip wyświetla `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` i niczego nie instaluje, po czym skrypt kończy działanie z czytelnym komunikatem (zobacz Rozwiązywanie problemów).
* Pakiet nazywa się **`foundry-local-sdk`**. Pakiet o nazwie `foundry-local` (bez `-sdk`) to nie to SDK, więc go nie instaluj.

### Sprawdź instalację (Nie pobieramy żadnego modelu)

```powershell
python foundry_local_labeller.py --list
```

To uruchamia Foundry Local, wyświetla modele dostępne w tej lekcji i nie pobiera żadnego z nich. W naszych testach pierwsze uruchomienie trwało od 20 do 36 sekund. Lista jest celowo ograniczona: licencja modelu musi być określona jako `apache-2.0` lub `mit`, model musi mieć wariant CPU i być modelem tekstowym do czatu lub programowania.

*Przykładowe uruchomienie z 2026-12-11: laptop z systemem Windows 11 x64, Python 3.13.14, SDK 2.4.1 (fragment: trzy wiersze rzeczywistego wyniku `--list` polecenia; pozostałe wiersze pominięto):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Każdy wiersz pokazuje alias, rozmiar pliku do pobrania, informację, czy SDK znalazło model w przeszukiwanym folderze (`downloaded`), a także informację, czy według katalogu model obsługuje wywoływanie narzędzi. Ta ostatnia informacja jest deklaracją wydawcy, a nie dowodem, dlatego w sekcji „Pozwól modelowi wywołać narzędzie” sprawdzamy to w rzeczywistym przebiegu tam i z powrotem. Przetestowaliśmy tylko `qwen2.5-0.5b`. Pozostałe wiersze pokazują, jakie modele są dostępne w twoim katalogu.

Tutaj `downloaded=no` został wyświetlony, mimo że model był już na tym komputerze, ponieważ nie wskazaliśmy skryptowi lokalizacji modeli. Wyjaśniają to sekcje „Sprawdź przed pobraniem” i „Rozwiązywanie problemów”.

## Sprawdź przed pobraniem

Model to duży plik, więc lekcja nigdy nie powinna pobierać go bez twojej wiedzy. Ta lekcja nigdy tego nie robi. Jeśli brakuje modelu, skrypt najpierw wyświetla informacje i zatrzymuje się; pobieranie rozpocznie się tylko wtedy, gdy dodasz `--consent-download` (w notatniku, jeśli zmienisz `I_CONSENT_TO_DOWNLOAD` na `True`).

| Sytuacja | Co się stanie |
|---|---|
| Model znajduje się już na komputerze | Nie ma nic do pobrania i lekcja jest kontynuowana |
| Brakuje modelu i nie wyrażono zgody | Skrypt wyświetla informacje, informuje, że niczego nie pobrano, i kończy działanie z kodem wyjścia 2 |
| Brakuje modelu i dodano `--consent-download` | Skrypt pobiera model, wyświetlając jeden wiersz co 10 procent postępu, a następnie kontynuuje |

Wyświetlane informacje obejmują alias, dokładny wariant, urządzenie, rozmiar pliku do pobrania, licencję i folder, w którym zostałyby zapisane pliki. Oto wynik uzyskany na komputerze, na którym domyślny folder modeli SDK był pusty:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Przykładowe uruchomienie z 2026-12-11: laptop z systemem Windows 11 x64, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (rzeczywisty wynik, kod wyjścia 2, niczego nie pobrano):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Przed wyrażeniem zgody zapoznaj się z tymi informacjami. Sprawdź, czy masz wystarczająco dużo miejsca na dysku i czy akceptujesz używane połączenie internetowe, oraz przeczytaj licencję modelu. Wskazana licencja to deklaracja wydawcy, dlatego przed zbudowaniem czegokolwiek na podstawie modelu zapoznaj się z oryginalną licencją. Aby wyrazić zgodę:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Nie uruchomiliśmy samego pobierania, ponieważ model był już na używanym przez nas komputerze, więc nie możemy pokazać rzeczywistego wyniku pobierania. Logikę podejmowania decyzji obejmują testy jednostkowe wykorzystujące atrapę modelu.

Jeśli pobrano już modele za pomocą narzędzia wiersza poleceń Foundry Local, SDK może szukać ich w innym folderze niż to narzędzie. Tak było na naszym komputerze: SDK wyświetlało `cached: False` do czasu dodania `--cache-dir <folder with your downloaded models>`. Polecenie narzędzia wiersza poleceń `foundry cache location` wyświetla lokalizację swojego folderu.

## ✍️ Przykład: [Oznaczanie pytań i wywoływanie narzędzia za pomocą Foundry Local](X2-FoundryLocal.ipynb)

Otwórz [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) notatnik i uruchamiaj go komórka po komórce. Wybierz jądro (środowisko Pythona) w którym uruchomiono `pip install -r requirements.txt`. Notatnik objaśnia kolejne etapy i zawiera zapis wyników jednego rzeczywistego uruchomienia, dzięki czemu możesz porównać z nimi swoje wyniki. Model nie zostanie pobrany, chyba że zmienisz `I_CONSENT_TO_DOWNLOAD`.

Wolisz terminal? Uruchom tę samą lekcję jako skrypt z tego folderu:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Opcja | Działanie |
|---|---|
| `--alias` | Alias modelu, którego należy użyć. Jest wymagany i nie ma wartości domyślnej. `qwen2.5-0.5b` to alias, który *przetestowaliśmy*, a nie rekomendacja |
| `--list` | Wyświetla modele dostępne w tej lekcji, a następnie kończy działanie |
| `--cache-dir` | Folder zawierający pobrane modele. Jeśli go nie podasz, zostanie użyty domyślny folder SDK |
| `--consent-download` | Wyraża zgodę na pobranie modelu, jeśli go brakuje |
| `--system-prompt-file` | Zamiast wbudowanego używa własnego promptu systemowego z pliku tekstowego |
| `--limit N` | Używa tylko pierwszych N pytań. Wtedy N jest mianownikiem wyniku |
| `--skip-tool` | Pomija przebieg wywołania narzędzia tam i z powrotem |
| `--results-json` | Zapisuje surowe odpowiedzi, czasy i wynik w pliku JSON |
| `--questions` | Używa innego pliku pytań z etykietami |

Skrypt kończy działanie kodem 0, jeśli zakończył pracę, 1, jeśli coś się nie powiodło, i 2, jeśli pominął działanie (na przykład aliasu, którego nie ma w katalogu, albo modelu, który nie został pobrany, gdy nie wyrażono zgody).

`qwen2.5-0.5b` to bardzo mały model ze starszej rodziny. Nowszy mały model może działać lepiej, ale nie testowaliśmy żadnego innego modelu, a pobranie każdego nowego modelu wymagałoby osobnej decyzji i osobnych testów.

Poniższe wyniki pochodzą z naszych uruchomień skryptu i notatnika. Wszystkie są prawdziwe i nie zostały zmienione, z wyjątkiem bloków oznaczonych jako „fragment”.

> **Przykładowe uruchomienie z 2026-12-11, laptop z systemem Windows 11 x64 (Intel Core Ultra 9 285H, 63 GB pamięci; model działał na procesorze; komputer był współdzielony z innymi programami i w tym czasie obciążony), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** Model był już na tym komputerze i wskazaliśmy `--cache-dir` na niego. Twoje czasy będą inne.

## Jedno uzupełnienie czatu

Uzupełnienie **czatu** to jedno pytanie i jedna odpowiedź. Skrypt wczytuje model do pamięci (9,2 sekundy w uruchomieniu notatnika) i prosi go o wyjaśnienie perceptronu w jednym zdaniu, ograniczając odpowiedź do 80 tokenów, aby wolniejszy komputer nie musiał czekać na długi esej.

*Przykładowe uruchomienie z 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (uruchomienie skryptu, fragment):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Na co zwrócić uwagę:

* Odpowiedź urywa się w środku zdania. `finish: length` wskazuje, że zakończył ją nasz limit 80 tokenów, a nie model. `finish: stop` oznaczałoby, że model sam zakończył odpowiedź.
* Poprosiliśmy o *jedno* zdanie, a otrzymaliśmy kilka. Małe modele często ignorują instrukcje dotyczące długości.
* Płynność nie oznacza poprawności. „Klasyfikacja binarna” oznacza dwie klasy, a jednak odpowiedź mówi o „dwóch lub więcej grupach”. Gładki tekst może ukrywać błąd, dlatego w dalszej części lekcji oceniamy odpowiedzi, zamiast ufać temu, jak brzmią.
* Temperatura wynosi 0, co oznacza, że model zawsze wybiera najbardziej prawdopodobny następny token, więc to samo pytanie powinno dać tę samą odpowiedź. Dzięki temu wyniki są *powtarzalne*. Nie oznacza to, że są poprawne.

## Oznaczanie pytań i ocenianie odpowiedzi

`support_questions.json` zawiera 20 **wymyślonych** pytań, które uczestnik kursu mógłby zadać, bez wykorzystywania danych prawdziwych uczestników. Każde pytanie ma etykietę wzorcową. Jest pięć etykiet (`setup`, `notebook`, `concept`, `ethics` i `other`) po cztery pytania dla każdej etykiety. Program, który zawsze zgadywałby tę *samą* etykietę, uzyskałby 4 poprawne odpowiedzi na 20, podobnie jak losowe zgadywanie — średnio (jedną na pięć). To wynik, który model musi przekroczyć, by wykazać, że robi coś użytecznego.

Polecenie **systemowe** to instrukcja, którą model odczytuje przed każdym pytaniem. Oto wbudowana instrukcja:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Każde pytanie trafia do modelu jako `Question: <the question>` po którym następuje `Label:`, w nowej sesji czatu, więc żadne pytanie nie widzi pozostałych. Każda odpowiedź jest ograniczona do 16 tokenów.

Modele nie zawsze odpowiadają jednym czystym słowem, dlatego mechanizm oceniania jest prosty i rygorystyczny. `normalise_answer` usuwa spacje z obu końców odpowiedzi, zamienia litery na małe i zachowuje jej **pierwszy ciąg liter**. Zatem `Setup.` i `**Setup**` stają się `setup`, a `I think this is about ethics` staje się `i`, co nie jest etykietą. Pusta odpowiedź lub odpowiedź, która nie jest jedną z pięciu etykiet, jest liczona jako **nieprawidłowa**. Jest błędna i nadal wlicza się do łącznej liczby 20. Możesz się z tą zasadą nie zgadzać. To zasada, którą *my* ustaliliśmy, a inna zasada dałaby inny wynik.

`score_labels` porównuje znormalizowane odpowiedzi z etykietami wzorcowymi. Zwraca liczbę poprawnych odpowiedzi, łączną liczbę (mianownik), liczbę nieprawidłowych odpowiedzi oraz **macierz pomyłek**: po jednym wierszu dla każdej etykiety wzorcowej i jednej kolumnie dla każdej odpowiedzi, tak aby poprawne odpowiedzi znalazły się na przekątnej. Nie wyświetla procentów, bo odsetek obliczony na podstawie 20 pytań sprawia wrażenie dokładniejszego, niż jest w rzeczywistości.

*Przykładowe uruchomienie z 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (uruchomienie skryptu z wbudowanym poleceniem, fragment):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Jak to odczytać:

* Model uzyskał **6 poprawnych odpowiedzi na 20** , podczas gdy zawsze zgadując jedną etykietę, uzyskałby 4 na 20. Dwie odpowiedzi więcej to **nie** dowód na to, że klasyfikator działa dobrze, a przy zaledwie 20 pytaniach jedna lub dwie odpowiedzi mogą zmienić wynik.
* Model **nigdy** nie odpowiedział `concept` ani `other`. Odpowiedział `notebook` 8 razy i `ethics` 7 razy, więc 15 z 20 odpowiedzi składało się tylko z tych dwóch słów.
* 3 z 20 odpowiedzi było **nieprawidłowych**: `activation`, `convolutions` , a `language` to słowa skopiowane z pytania, a nie etykiety.
* Odpowiedzi są krótkie (37 tokenów wygenerowanych łącznie we wszystkich 20 odpowiedziach), ale instrukcje i pytanie są przesyłane ponownie przy każdym wywołaniu. Stąd bierze się 2636 tokenów wejściowych.
* Czasy zmierzono na obciążonym, współdzielonym komputerze. Te same 20 pytań zajęło 70,21 sekundy w tym uruchomieniu skryptu i 84,74 sekundy w uruchomieniu notatnika, które dało również te same 20 surowych odpowiedzi.

### Uczciwe omówienie jednej zmiany polecenia

Po pierwszym uruchomieniu wypróbowaliśmy **jedną** zmianę w poleceniu: ostatni wiersz, `Reply with the label only: one lowercase word and nothing else.`, zmieniono na `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Oto wszystkie przeprowadzone przez nas uruchomienia:

| Uruchomienie (skrypt lub notatnik) | Polecenie | Poprawne | Nieprawidłowe | Czas 20 wywołań |
|---|---|---|---|---|
| Skrypt | Wbudowane | 6 na 20 | 3 na 20 | 70,21 s |
| Notatnik | Wbudowane | 6 na 20 | 3 na 20 | 84,74 s |
| Skrypt | Zmieniony ostatni wiersz | 7 na 20 | 4 na 20 | 47,83 s |

* Zmieniony wiersz zmienił **15 z 20 odpowiedzi** (tylko 5 pozostało takich samych po normalizacji), a jednak wynik zmienił się o jedno pytanie (z 6 na 7 na 20) a liczba nieprawidłowych odpowiedzi wzrosła z 3 do 4. Zmiana wyniku o jedno pytanie na 20 to szum, a nie postęp.
* Martwy punkt modelu się przesunął. Przy wbudowanym poleceniu nigdy nie odpowiedział `concept` ani `other`. Przy zmienionym wierszu nigdy nie odpowiedział `setup` ani `notebook`.
* Zmieniliśmy polecenie *po* zapoznaniu się z błędami modelu w tych samych 20 pytaniach, więc wynik 7 na 20 nie jest **rzetelnym oszacowaniem** tego, jak zmienione polecenie sprawdziłoby się w przypadku nowych pytań. Pytania i polecenie mają też tych samych autorów. Traktuj wszystkie te liczby jako ćwiczenie na zajęcia, a nie test porównawczy.

## Ręczna analiza jednego błędu

Wynik nie pokazuje, *dlaczego* odpowiedź była błędna, dlatego skrypt kończy etykietowanie listą wszystkich pytań, których nie zaliczył jako poprawnych (14 z 20 w powyższym uruchomieniu), wraz z surową odpowiedzią. Twoim zadaniem jest samodzielnie przeanalizować kilka z nich. Oto jeden przykład omówiony krok po kroku.

*Przykładowe uruchomienie z 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (uruchomienie skryptu, fragment: 2 z 14 wpisów):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Analiza przykładowa pytania q17**

1. **Przeczytaj pytanie.** Wymienia ono konkretny notatnik lekcji i komórkę w tym notatniku. Polecenie mówi, że `notebook` oznacza „problem lub pytanie dotyczące uruchomienia konkretnego notatnika lekcji”, więc etykieta wzorcowa jest zgodna z poleceniem.
2. **Przeczytaj pozostałe definicje w poleceniu.** `setup` to „instalowanie lub konfigurowanie oprogramowania, środowisk, jąder, sprzętu lub chmurowych przestrzeni roboczych”. Wymieniono tu *jądra*, a jądro, które ciągle uruchamia się ponownie podczas wczytywania obrazów, może wskazywać na problem z pamięcią, czyli sprzętem. Polecenie przemawia za obiema odpowiedziami.
3. **Wydaj werdykt.** To **dyskusyjna etykieta wzorcowa** przy nakładających się definicjach etykiet. Nie jest to jednoznaczny błąd modelu: inny czytelnik mógłby rozsądnie wybrać `setup`.
4. **Zdecyduj, co zrobić.** Pozostaw etykietę wzorcową bez zmian. Zmiana etykiety po zobaczeniu odpowiedzi modelu zawyżyłaby wynik z niewłaściwego powodu. Jeśli chcesz zmienić etykietę lub definicję, zrób to *przed* uruchomieniem, a następnie ponownie oceń wszystkie 20 pytań.

**Nie każdy błąd wygląda tak jak ten.** Przeczytaj q03: „Jaka jest różnica między przeuczeniem a niedouczeniem?”, na które model odpowiedział `ethics`. Żadna interpretacja tego pytania nie uzasadnia odpowiedzi `ethics` więc to zwykły błąd modelu. Klasyfikacja błędów według rodzaju mówi więcej niż sam wynik. A gdyby etykietą wzorcową dla q17 była `setup`, pierwsze uruchomienie uzyskałoby 7 na 20 zamiast 6: jedna dyskusyjna etykieta może zmienić wynik o całe pytanie, co pokazuje, jak niewiele można wywnioskować z 20 pytań.

## Pozwól modelowi wywołać narzędzie

Wywołanie **narzędzia** (nazywane również *wywołaniem funkcji*) to zwykła funkcja Pythona, której uruchomienia może zażądać model. Model sam niczego nie uruchamia: podaje nazwę narzędzia i argumenty, a **Twój kod decyduje** czy je uruchomić. Narzędziem w tej lekcji jest `lookup_lesson(topic)`. Jest celowo małe i bezpieczne: odczytuje wyłącznie tabelę zapisaną wewnątrz `foundry_local_labeller.py`, nie otwiera plików, nie korzysta z sieci i zwraca tytuł oraz ścieżkę do lekcji lub `error`.

Cała wymiana składa się z czterech kroków:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Nigdy nie ufaj argumentom pochodzącym od modelu.** Są przekazywane jako tekst, który może być pusty, zbyt długi, mieć niewłaściwy typ albo wcale nie być danymi JSON. `run_tool_call` sprawdza nazwę narzędzia i argumenty *zanim* zostanie wykonane wyszukiwanie: dokładnie jeden klucz, `topic`, zawierający ciąg znaków o długości od 1 do 60 znaków. Te wywołania wymyśliliśmy sami (nie pochodzą z wyjścia modelu):

*Przykładowe uruchomienie z 2026-12-11, SDK 2.4.1 (uruchomienie notatnika; w tym bloku nie bierze udziału żaden model):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Teraz prawdziwa wymiana z modelem. Wymuszamy *wymuszenie* pierwszego kroku za pomocą `ToolChoice.REQUIRED`, aby demonstracja zawsze pokazywała wywołanie narzędzia.

*Przykładowe uruchomienie z 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (uruchomienie skryptu):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

Na co zwrócić uwagę:

* **Wymiana zadziałała.** Model podał `{"topic":"perceptron"}`, nasz kod to sprawdził, wykonał wyszukiwanie i odesłał wynik. Ponieważ wymusiliśmy pierwszy krok, to uruchomienie nie mówi nam, czy model sam zdecydowałby się użyć narzędzia. Nie testowaliśmy tego.
* **Porównaj tekst końcowy z wynikiem narzędzia.** Pierwsze zdanie jest zgodne z tytułem `Perceptron` i folderem `lessons/3-NeuralNetworks/03-Perceptron/` (model pominął nazwę pliku `README.md`). Drugie zdanie **nie** pochodziło z narzędzia, które zwróciło tylko tytuł i ścieżkę. Dodał je model, a niewiele z niego wynika. Wynik narzędzia może uzasadniać część odpowiedzi, ale niekoniecznie całą odpowiedź.
* **`True` w ostatnim wierszu to słaba kontrola.** Sprawdza jedynie, czy odpowiedź wspomina folder lub ścieżkę do lekcji. Nie mówi, czy każde zawarte w niej stwierdzenie jest uzasadnione.

## Ćwiczenia

Każde ćwiczenie korzysta wyłącznie z notatnika, skryptu i tego folderu, bez potrzeby pobierania czegokolwiek więcej.

1. **Ręcznie przeanalizuj jeden błąd.** Wybierz z listy błędów jedno pytanie, które *nie jest* q17. Zapisz pytanie, etykietę wzorcową, surową odpowiedź i swoją ocenę: *błąd modelu*, *dyskusyjna etykieta wzorcowa*, *zbyt rygorystyczny mechanizm oceniania* czy *niejasne polecenie*. Jeśli wybierzesz „dyskusyjna etykieta wzorcowa”, podaj, jaką etykietę byś nadał i dlaczego. Szablon:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Pokonaj wynik bazowy?** Porównaj wynik modelu z wynikiem „zawsze zgaduj jedną etykietę” wynoszącym 4 na 20. Czy przy zaledwie 20 pytaniach ta różnica jest wystarczająco duża, by coś oznaczać? Co musiałbyś ustalić?
3. **Zmień prompt, a następnie przeprowadź uczciwą ocenę.** Skopiuj prompt systemowy do własnego pliku tekstowego, zmień jego brzmienie i uruchom skrypt z `--system-prompt-file`. Zapisuj każdą wypróbowaną wersję. Jeśli dostosujesz brzmienie promptu, analizując te 20 pytań, nowy wynik nie będzie już uczciwą oceną. Przygotuj od 5 do 10 **nowych** pytań z etykietami wzorcowymi *zanim* je uruchomisz, i podaj oba wyniki wraz z ich mianownikami.
4. **Naucz narzędzie nowego słowa.** Narzędzie nie zna jeszcze słowa „neuron”, więc `lookup_lesson("neuron")` zwraca błąd. W `foundry_local_labeller.py`dodaj `"neuron"` do słów kluczowych wpisu Perceptron w `LESSONS` tabeli wywołaj `lookup_lesson("neuron")` i sprawdź, czy teraz zwraca lekcję o Perceptronie. Następnie uruchom testy jednostkowe z tego folderu: `python -m unittest discover -s tests`. Nie wymagają SDK ani modelu. Na koniec zmień słowo kluczowe na `"Neuron"` z wielką literą i ponownie uruchom testy. Który test kończy się niepowodzeniem i dlaczego wyszukiwanie również nie działa? (Wskazówka: przed porównaniem wyszukiwanie zamienia temat na małe litery.)

## Odpowiedzialne korzystanie

* **Model z pół miliarda parametrów nie jest dobrym klasyfikatorem.** Powyższy wynik jest na to dowodem. To również wynik uzyskany na podstawie 20 wymyślonych pytań, napisanych przez tych samych autorów co prompt, więc potraktuj go jako ćwiczenie szkoleniowe, a nie test porównawczy. Nie używaj takiego modelu do podejmowania decyzji dotyczących prawdziwych osób, w tym do oceny wiadomości prawdziwych uczniów.
* **Sprawdzaj odpowiedzi modelu, nawet po wywołaniu narzędzia.** Tekst końcowy w sekcji „Pozwól modelowi wywołać narzędzie” zawiera twierdzenie, którego narzędzie nigdy nie zwróciło. Zanim powtórzysz odpowiedź, porównaj ją z wynikiem narzędzia.
* **Używaj wymyślonych danych lub danych, na których użycie uzyskano zgodę.** Nie wklejaj prawdziwych wiadomości uczniów, danych osobowych ani żadnych poufnych informacji do modelu, chyba że masz do tego prawo i wiesz, dokąd trafia tekst. Uruchomienie lokalne utrzymuje *model* na twoim komputerze. W lekcji SDK jest skonfigurowane tak, by nie wysyłać nieistotnych danych telemetrycznych, ale nie sprawdziliśmy ruchu sieciowego, więc nie możemy zagwarantować, że nic nie opuszcza twojego komputera. Pobieranie modelu wymaga połączenia z siecią.
* **Zabezpieczaj narzędzia.** Sprawdzaj dane wysyłane przez model, udostępniaj tylko to, co niezbędne, pozostawiaj narzędzia tylko do odczytu, chyba że ktoś zatwierdzi ich użycie, i rejestruj wykonane operacje. `lookup_lesson` odczytuje stałą tabelę i nic więcej.
* **Sprawdź licencję.** Lekcja akceptuje tylko modele, których metadane określają licencję jako `apache-2.0` lub `mit`. Metadane zawierają deklarację wydawcy, więc zanim wykorzystasz model, zapoznaj się z jego licencją.
* **Informuj o tym, co zmierzono.** Zawsze podawaj wynik wraz z mianownikiem, nazwą modelu, wersją SDK i promptem oraz informuj, czy zmieniono prompt po zapoznaniu się z błędami.

## Rozwiązywanie problemów

Wszystkie opisane poniżej sytuacje są normalne podczas prób czegoś nowego i żadna z nich nie wynika z twojego błędu.

| Co widzisz | Dlaczego tak się dzieje | Co zrobić |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Albo pip wyświetla `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Używana wersja Pythona jest nowsza niż zakres obsługiwany przez SDK | Utwórz nowe środowisko wirtualne z Pythonem w wersji od 3.11 do 3.14 i ponownie zainstaluj pakiet |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | Brakuje SDK w środowisku, w którym uruchamiany jest kod. W notatniku jest to środowisko jądra, a nie terminala | Zainstaluj wymagania w tym środowisku i uruchom ponownie jądro |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Alias jest błędnie zapisany albo nie ma go w katalogu | Uruchom `--list` i skopiuj z niego alias. Nie pobrano żadnego modelu |
| `This model is not downloaded yet ... Nothing has been downloaded.` | To etap uzyskiwania zgody, a nie błąd | Zaakceptuj `--consent-download`, albo przeczytaj następny wiersz |
| `cached: False` lub `downloaded=no`, ale model został już pobrany | SDK szukało w innym folderze niż ten, w którym znajduje się model | Dodaj `--cache-dir <folder with your downloaded models>` (w notatniku ustaw `CACHE_DIR`) |
| Zmieniono `CACHE_DIR` w notatniku, ale nic się nie zmieniło | SDK już działa w tym jądrze i zachowuje pierwsze ustawienie | Uruchom ponownie jądro i ponownie wykonaj komórki, zaczynając od początku |
| Pierwsze uruchomienie trwa długo albo cały przebieg zajmuje kilka minut | W naszych testach uruchomienie SDK trwało od 20 do 36 sekund, a na obciążonym komputerze trwa dłużej | Poczekaj i zamknij niepotrzebne programy. W naszych testach skrypt zużywał w szczytowym momencie około 1,6 GB pamięci |
| Odpowiedź urywa się w środku zdania i wyświetla `finish: length` | Osiągnięto limit tokenów | Zwiększ `max_output_tokens`, albo zaakceptuj odpowiedź, tak jak celowo robi to etap etykietowania |
| Twoje wyniki różnią się od podanych tutaj przykładów | Inna wersja SDK, pliki modelu, sprzęt lub prompt mogą dawać inne odpowiedzi | Porównuj liczby *wraz z ich mianownikami*, i porównuj rodzaje błędów, a nie dokładny wynik |
| Po samodzielnym uaktualnieniu SDK etap narzędzia odpowiada: „Przepraszam, ale nie mogę pomóc w tej sprawie”. | Taką odpowiedź uzyskaliśmy w SDK 2.5.0 podczas niewielkiego testu narzędzia (zobacz „Dlaczego właśnie ta wersja SDK?”) | Wróć do przypiętej wersji albo ponownie uruchom etap narzędzia i testy jednostkowe, zanim zaufasz nowej wersji |
| Etap narzędzia kończy się błędem zawierającym `multi-call assistant turn` (skrypt wyświetla `FAILED: FoundryLocalException: ...`) | Model poprosił o dwa wywołania narzędzia w jednej odpowiedzi, ale `ask_with_tool` zwraca wynik tylko dla pierwszego wywołania, a SDK wymaga wyniku dla każdego wywołania. Nie zaobserwowaliśmy tego w trzech przebiegach tej lekcji (dwóch uruchomieniach skryptu i jednym uruchomieniu notatnika) | Pomiń ten etap za pomocą `--skip-tool`albo zmień `ask_with_tool` tak, aby odpowiadać na każde wywołanie: jeden `ToolResultItem` dla każdego identyfikatora wywołania, wszystkie w tym samym żądaniu uzupełniającym |

## Różnice między platformami

Foundry Local obsługuje systemy Windows, macOS (Apple silicon) i Linux, zgodnie z dokumentacją firmy Microsoft. **Przeprowadziliśmy tę lekcję na laptopie z systemem Windows 11 x64, na którym model działał na procesorze CPU.** Laptop ma również procesory graficzne (GPU) i jednostkę przetwarzania neuronowego (NPU), ale z nich nie korzystaliśmy. Nie uruchamialiśmy programu w systemie macOS ani Linux, więc nie możemy stwierdzić, czy przypięte SDK można tam zainstalować ani czy w twoim katalogu są dostępne ten sam alias i wariant CPU. Uruchom `--list` aby sprawdzić, jakie opcje oferuje twój komputer. Jeśli brakuje aliasu, skrypt wyświetli jasny komunikat i niczego nie pobierze.

Lekcja wymaga **wariantu CPU** modelu, aby każdy uczeń uzyskał ten sam rodzaj przebiegu. Katalog może również zawierać warianty GPU i NPU. Nie testowaliśmy ich; mogą działać szybciej lub zachowywać się inaczej. Polecenia tworzenia i aktywowania środowiska wirtualnego różnią się w systemach Windows oraz macOS lub Linux (zobacz sekcję Instalacja), a domyślny folder pobieranych modeli zależy od systemu, więc dodaj `--cache-dir` jeśli skrypt nie może znaleźć pobranego już modelu.

## Co przetestowaliśmy, a czego nie

| Co | Jak | Stan |
|---|---|---|
| Moduł oceniający, narzędzie wyszukiwania, sprawdzanie argumentów, normalizacja odpowiedzi, decyzje dotyczące zgody | 62 testy jednostkowe z atrapą modelu, bez SDK i modelu: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Wykonano |
| Te same 62 testy jednostkowe w pozostałych wersjach z tego zakresu | To samo polecenie w systemie Windows 11 x64 z Pythonem 3.11.18, 3.12.16, 3.14.10 i 3.15.2, w środowiskach bez SDK (testy go nie wymagają) | Wykonano |
| Instalowanie SDK w Pythonie 3.14 | W nowym środowisku wirtualnym z Pythonem 3.14.10 zainstalowano `pip install -r requirements.txt` zainstalowano `foundry-local-sdk` 2.4.1 i `onnxruntime` 1.31.0; oba pakiety dały się zaimportować. Wykonano tam również 62 testy. Nie załadowano żadnego modelu | Wykonano (test dymny) |
| Uzupełnianie czatu, etykietowanie 20 pytań i obieg narzędzia w obie strony z użyciem rzeczywistego modelu | Skrypt, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (dwa uruchomienia, w tym jedno ze zmienionym promptem) | Wykonano |
| Notatnik | Jedno uruchomienie od początku do końca w nowym jądrze, z modelem znajdującym się już na komputerze | Wykonano |
| Ścieżka uzyskiwania zgody | Skrypt na komputerze, na którym w domyślnym folderze SDK nie było modelu | Wykonano |
| Komunikaty pomijania | Nieistniejący alias (Python 3.13.14) i Python 3.15.2 (Próbne uruchomienie pip i skrypt bez SDK) | Wykonano |
| Samo pobieranie | | **Nie wykonano** (model znajdował się już na komputerze) |
| Skrypt z rzeczywistym modelem w Pythonie 3.11, 3.12 i 3.14 oraz instalowanie SDK w wersjach 3.11 i 3.12 | | **Nie wykonano** |
| macOS, Linux oraz warianty GPU i NPU | | **Nie wykonano** |
| Dowolny model inny niż `qwen2.5-0.5b`; samodzielne wybieranie narzędzia przez model | | **Nie wykonano** |
| Niewielki test narzędzia w SDK 2.4.1 i 2.5.0, niezwiązany z tym folderem | Jedno narzędzie pogodowe, a następnie drugie żądanie odsyłające wynik: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Wykonano |
| SDK 2.5.0 z użyciem skryptu z tej lekcji | | **Nie wykonano** (zobacz „Dlaczego właśnie ta wersja SDK?”) |

## Co dalej

Jeśli chcesz wypróbować model hostowany, zobacz [dodatek Microsoft Foundry](../X3-Foundry/README.md). Ta opcja wymaga subskrypcji Azure i może wiązać się z kosztami, ale ta lekcja od niej nie zależy. Aby zobaczyć, jak lokalny model przekształca zdania w wektory, wypróbuj [dodatek dotyczący osadzeń](../X4-Embeddings/README.md).

## Pliki w tym folderze

| Plik | Opis |
|---|---|
| `README.md` | Ta lekcja |
| `X2-FoundryLocal.ipynb` | Notatnik z zapisanym wynikiem jednego rzeczywistego uruchomienia |
| `foundry_local_labeller.py` | Kod pomocniczy i skrypt wiersza poleceń: moduł oceniający, narzędzie wyszukiwania i adapter Foundry Local |
| `support_questions.json` | 20 wymyślonych pytań wraz z etykietami wzorcowymi |
| `requirements.txt` | Przypięta wersja SDK |
| `tests/test_scorer.py` | Testy jednostkowe działające offline |

## Materiały źródłowe

* [Czym jest Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Pierwsze kroki z Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Dokumentacja SDK Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Dokumentacja interfejsu CLI Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (narzędzie wiersza poleceń jest dostępne w wersji zapoznawczej)
* [Foundry Local w serwisie GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->