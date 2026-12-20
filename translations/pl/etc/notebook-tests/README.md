# Odtwarzalne uruchamianie notebooków

To narzędzie pomaga współtwórcom pokazać, które komórki notebooka rzeczywiście zostały uruchomione, z użyciem
której wersji źródeł i środowiska Python. Zapisuje kopie uruchomionych notebooków
oraz raport JSON, nie zastępując notebooków źródłowych.

Pomyślne uruchomienie nie dowodzi jakości modelu. Oprócz raportu z uruchomienia
sprawdź cele nauczania, metodę oceny i zmierzone wyniki.
Foldery z tłumaczeniami są zawsze wykluczane.

## Przygotuj odizolowane środowisko

Użyj wersji Pythona obsługiwanej przez sprawdzaną lekcję. Środowisko
wirtualne oddziela jej pakiety od pakietów innych lekcji i systemowego
Pythona. Najpierw zainstaluj zgodne zależności lekcji, a następnie narzędzia
testowe z tego folderu.

Na przykład, z katalogu głównego repozytorium w PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Do instalacji używaj zatwierdzonego w organizacji źródła pakietów lub narzędzia pośredniczącego.
Nie umieszczaj adresów URL wewnętrznych źródeł pakietów ani danych uwierzytelniających w plikach requirements.
Narzędzie uruchamiające nie instaluje pakietów ani nie pobiera za Ciebie kodu z PR.

Narzędzia testowe nie zawierają PyTorch, TensorFlow, zbiorów danych ani wag modeli.
Używaj osobnego środowiska dla każdego niezgodnego zestawu zależności. Nie łącz
środowisk lekcji TensorFlow i PyTorch tylko po to, by uruchomić wszystkie zestawy
jednym poleceniem.

## Uruchom cały notebook

Najpierw sprawdź kod notebooka: jego wykonanie może pobierać dane, tworzyć pliki w
katalogu lekcji i uzyskiwać dostęp do Twojego środowiska. Narzędzie uruchamiające nie jest piaskownicą.
Każdy notebook otrzymuje świeże jądro korzystające z tego samego pliku wykonywalnego Pythona, który uruchamia
narzędzie, niezależnie od zapisanej nazwy jądra notebooka.

Katalog źródłowy może być tym checkoutem albo osobnym checkoutem dokładnej wersji
PR. Wybierz nowy katalog na wyniki **poza** tym checkoutem:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Użyj `--notebook` więcej niż raz, aby uruchomić kilka notebooków. Możesz też wybrać
jeden zdefiniowany zestaw:

| Zestaw | Zakres źródeł | Powiązany PR |
|---|---|---|
| `nlp` | Siedem notebooków NLP w PyTorch, w tym GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | DQN dla CartPole | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | NER w PyTorch | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Wprowadzenie do Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Osadzenia Gensim | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Te zestawy wskazują ścieżki, a nie zatwierdzone ani scalone implementacje. Notebook
nieobecny w wybranym checkoucie spowoduje jawny błąd, zamiast zostać pominięty.
Wskaż `--root` odpowiedni checkout sprawdzanego PR podczas testowania dodatku.
Pozostaw skrypt testowy na tej gałęzi i uruchom go na tym osobnym źródle:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` to limit w sekundach **na komórkę**, łącznie z komórkami/pobierającymi dane
i trenującymi. Błąd lub przekroczenie limitu czasu powoduje zakończenie polecenia kodem różnym od zera i zachowuje
częściowo wykonany notebook. Istniejące katalogi z wynikami nigdy nie są nadpisywane.
Znaczniki notebooka, takie jak `skip-execution` lub `raises-exception` nie ukrywają błędów.

## Uczciwie przedstawiaj wyniki testów dymnych

Uruchomienie testu dymnego wykonuje tylko kilka pierwszych niepustych komórek kodu. Może szybko ujawnić
błąd importu lub konfiguracji, ale nie dowodzi, że trening,
ocena ani późniejsze ćwiczenia działają.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Raport podaje `smoke_passed`— nigdy `passed`— nawet jeśli notebook jest krótszy
niż limit testu dymnego. Pełne uruchomienie nigdy nie akceptuje `--max-cells`. Żaden z trybów
nie modyfikuje po cichu modeli, nie zmniejsza liczby epok ani nie zastępuje niedostępnych zasobów.

## Interpretuj wyniki

Przeczytaj `report.json` razem z uruchomionymi notebookami w katalogu `notebooks/`.
Raporty zawierają rewizję Git i znacznik niezapisanych zmian, skróty SHA-256 źródeł, wersję
pliku wykonywalnego/Pythona, zainstalowane wersje pakietów, żądane ziarno losowości/urządzenie, liczbę komórek
czas wykonania, spójność zależności i błędy wykonania.

Narzędzie uruchamiające czyści zapisane wyniki przed wykonaniem, wymaga pomyślnego przejścia `pip check` i domyślnie
korzysta z ustawień CUDA widocznych dla procesora oraz inicjuje ziarna generatorów Pythona i wszystkich zainstalowanych
pakietów NumPy/i PyTorch przed każdym notebookiem. Użyj `--device auto` aby zachować widoczność GPU w
środowisku, a `--seed` aby zmienić początkowe ziarno losowości. Kod notebooka
może nadpisać te ustawienia; opisz jego działanie. Same ziarna losowości nie
gwarantują identycznych wyników na różnym sprzęcie, przy różnych wersjach pakietów ani zbiorach danych.

Aby zapewnić odtwarzalność, użyj czystego checkoutu i zachowaj specyfikację
zgodnego środowiska oraz wykaz wersji. Znacznik niezapisanych zmian ostrzega, że
sama rewizja nie wystarczy do odtworzenia źródeł: zachowaj również sprawdzoną poprawkę.
W wykazach pakietów znajdują się nazwy/i wersje, a nie adresy URL prywatnych rejestrów.
Uruchomione wyniki i komunikaty o błędach mogą nadal zawierać poufne informacje;
przed udostępnieniem sprawdź artefakty.

W przypadku sprawdzanych zmian zastosuj również następujące kontrole:

| Obszar | Dowody do sprawdzenia poza pomyślnym uruchomieniem |
|---|---|
| Zależności NLP | Obsługiwana wersja Pythona, czyste rozwiązywanie zależności, faktycznie użyte modele oraz ewentualne pominięte pobieranie wstępnie wytrenowanych wektorów. Zmodyfikowane lub częściowe uruchomienie nie jest pełnym uruchomieniem bez zmian. |
| DQN | Nagrody z treningu/i oceny, liczba epizodów, ziarno losowości oraz zmierzony czas działania na CPU. Brak wyjątków nie dowodzi zbieżności. |
| NER | Spójna obsługa nieprawidłowych/lub osieroconych tagów BIO w dekoderze encji i podczas oceny; mały jawny przykład oraz wyniki na poziomie encji dla zbioru wstrzymanego. |
| Lightning | Rzeczywiste wywołania pętli treningowej, walidacyjnej i testowej; logger/oraz wyniki wizualizacji. `trainer.fit(...)` nie wykonuje pętli testowej. |
| Gensim | Artykuły zawierające wyłącznie nieznane słowa, tworzenie pustych partii danych oraz niezależne początkowe osadzenia dla każdego porównania. |

Narzędzie uruchamiające zapisuje, co się wydarzyło; nie poświadcza automatycznie tych
kontroli naukowych ani nie stwierdza, że nieobsługiwane kombinacje pakietów są bezpieczne.

## Testowanie narzędzia

Testy narzędzia uruchamiającego wykonują niewielkie, wygenerowane notebooki w tymczasowych repozytoriach Git.
Dodatkowe testy logiki lekcji wczytują rzeczywiste definicje z notebooków wprowadzających do PyTorch
i algorytmów genetycznych, w razie potrzeby korzystając z lekkich atrap tensorów.
Wymagają zależności narzędzia testowego, ale nie pakietów ML,
zbiorów danych ani pobierania modeli.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Testy obejmują zachowanie źródeł oraz wybór katalogu roboczego/interpretera,
świeże jądra, widoczne błędy i przekroczenia limitu czasu w komórkach, brakujące notebooki, jawne
raportowanie testów dymnych, konflikty zależności i wykluczone ścieżki.
Testy lekcji obejmują aktualizacje gradientów/parametrów, cofanie kroków w problemie N hetmanów oraz
wyniki modeli segmentacji PyTorch. W przypadku tych ostatnich analizują kod
źródłowy notebooka i sprawdzają, czy modele zwracają surowe wyniki, zgodnie z oczekiwaniami funkcji straty i
progu maski. Nie potwierdzają rzeczywistego wykonania PyTorch ani
zbieżności treningu.

Testy regresyjne pomocnika NLP i NER wymagają ponadto NumPy z zależności lekcji,
ale nie PyTorch, TensorFlow, zbiorów danych ani pobierania modeli:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Wczytują rzeczywiste funkcje pomocnicze oraz komórki przygotowania/i oceny
notebooka. Lekkie atrapy frameworków sprawdzają straty ważone liczbą próbek, nieznane
tokeny, podział zdań na zbiór wstrzymany i maski dopełnienia; wykonanie w pełnym frameworku
pozostaje osobnym etapem walidacji.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->