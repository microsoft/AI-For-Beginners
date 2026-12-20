# Kontroler zgodności z Pythonem

Użyj tego folderu, aby odpowiedzieć na jedno pytanie, zanim zmienisz wersję Pythona w
kursie: **czy każdy plik wymagań w danym torze można zainstalować z wheelów na
tym Pythonie?**

Kontroler pyta o to mechanizm rozwiązywania zależności pip. Nigdy nie instaluje pakietów, nie buduje
niczego ze źródeł ani nie uruchamia kodu notebooków. Laptop z jedną wersją Pythona
może więc sprawdzić Pythona 3.11, 3.12, 3.13, 3.14 i 3.15 w systemach Windows i
Linux. Docelowa wersja Pythona to tylko liczba przekazywana do pip.

> **Projekt do weryfikacji przez opiekuna.** Nic w tym folderze nie jest uruchamiane w CI. Przepływ pracy
> z `ci-draft/` znajduje się celowo poza `.github/` .

## Zawartość folderu

| Ścieżka | Przeznaczenie |
|---|---|
| `check_lane.py` | Kontroler. Korzysta wyłącznie ze standardowej biblioteki Pythona. |
| `lanes.json` | Definicje torów, zestawy wymagań, platformy i lista oczekiwanych niepowodzeń. |
| `fixtures/` | Zapisane wyniki uruchomień mechanizmu rozwiązywania zależności, dzięki którym testy i `--from-fixtures` działają offline. |
| `tests/` | Testy jednostkowe offline. Nigdy nie uruchamiają pip. |
| `ci-draft/lane-checks.yml` | Projekt przepływu pracy GitHub Actions, nieaktywny. |

## Uruchamianie toru

1. W katalogu głównym repozytorium utwórz małe środowisko dla kontrolera. Użyj
   Pythona 3.10 lub nowszego: testy jednostkowe działają w wersjach 3.10, 3.11, 3.12, 3.13, 3.14
   i 3.15; starsze wersje nie były testowane. Python używany w torze nie musi
   być zainstalowany.

   ```powershell
   python -m venv .venv-compat
   ```

   W systemie Linux lub macOS użyj `python3 -m venv .venv-compat`, a polecenia uruchamiaj
   `./.venv-compat/bin/python` w miejscu wskazanym poniżej przez
   `.\.venv-compat\Scripts\python.exe`. Kontroler wymaga opcji `--report`
   i był testowany tylko z pip 26.1 i 26.3, więc użyj pip 26 lub nowszego.

2. Sprawdź jeden tor lub wszystkie:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Odczytaj wiersz stanu dla każdego pliku wymagań (zob. tabelę poniżej).
   Kod wyjścia to `0` jeśli rozwiązywanie zależności powiodło się dla każdego pliku lub wystąpiło oczekiwane niepowodzenie, `1`
   jeśli sprawdzanie toru nie powiodło się, a `2` jeśli wystąpił problem z narzędziem,
   indeksem lub `lanes.json`. Wynik `2` nie świadczy o stanie toru: uruchom sprawdzanie ponownie.

pip odczytuje indeks pakietów z **własnej konfiguracji pip**. Kontroler
nie przyjmuje opcji indeksu, nigdy nie wyświetla adresu indeksu i nigdy
nie zapisuje go do pliku. Nie dodawaj adresu indeksu, tokenu ani danych uwierzytelniających do żadnego
pliku w tym folderze.

## Odczytywanie wyników

| Stan | Znaczenie |
|---|---|
| `RESOLVES` | pip znalazł wheel dla każdego pakietu na tej wersji Pythona i tej platformie. |
| `NO WHEEL FOR <platform>` | Co najmniej jedno wymaganie nie ma instalowalnego wheela. W wierszach z blokadami podano pakiet, wersję i przyczynę (na przykład `Requires-Python`, brak wheela dla tego tagu albo dostępność wyłącznie kandydata do wydania). |
| `CONFLICT` | Każdy pakiet ma wheel, ale nie da się spełnić wszystkich przypiętych wersji jednocześnie. Podano nazwy pakietów powodujących konflikt. |
| `EXPECTED-FAIL` | Zestaw kończy się niepowodzeniem, zgodnie z tym, co `lanes.json` przewiduje, a przyczyna jest wyświetlana. |
| `UNEXPECTED-PASS` | Zestaw wymieniony jako oczekiwane niepowodzenie można teraz rozwiązać. Usuń go z `expected_fail` i świętuj. |
| `ERROR` | Wystąpił problem z narzędziem lub indeksem (przekroczenie limitu czasu, błąd HTTP). Uruchom ponownie. |

Tabela pakietów zawiera każdy rozwiązany pakiet wraz z wersją i tagiem wheela.
Znak `*` oznacza pakiet wymieniony w pliku wymagań. Pozostałe pakiety zostały
pobrane jako zależności.

Blokada oznaczona jako `(needed by <package>)` dotyczy zależności, którą pip napotkał za pośrednictwem
innego pakietu. Uwaga pip o pominiętych wydaniach nie podaje nazwy projektu, do którego
należy każde wydanie, dlatego kontroler nie wykorzystuje tej uwagi przy takiej blokadzie
ani przy żadnej blokadzie wykrytej podczas sprawdzania kilku wymagań. Zgłasza
`no-wheel` chyba że sam pip informuje, że pakiet wymaga innej
wersji Pythona. Kontroler korzysta z tej uwagi tylko wtedy, gdy pyta pip o jedno wymaganie
samodzielnie. Dlatego `--no-diagnose`, które pomija te uruchomienia dla pojedynczych wymagań,
wyświetla pakiet, którego najnowsze wydanie wymaga innej wersji Pythona, jako `no-wheel`.

Aby uzyskać pełny obraz dla jednej wersji Pythona, sprawdź bezpośrednio plik wymagań:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Aby wypełnić macierz dla kilku wersji Pythona i platform (zajmie to trochę czasu;
`--record` zapisuje każdą komórkę, a `--reuse` pomija komórki, które zostały już zapisane):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Użyj `--list` aby wyświetlić każdy zestaw wymagań, platformę i tor.

## Jak to działa

Dla każdej komórki (jednego zestawu wymagań, jednej wersji Pythona i jednej platformy) kontroler uruchamia

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

i odczytuje raport JSON z wyjścia pip. Nic nie jest instalowane, a
raport (zawierający adresy pobierania) jest przycinany w pamięci, więc te
adresy nigdy nie trafiają do pliku.

- **Dlaczego to jest tanie:** indeks udostępnia metadane pakietów, więc pip nie
  pobiera dużych wheelów, aby rozwiązać zależności.
- **Dlaczego `--only-binary=:all:`:** kurs nie powinien kompilować pakietów na
  laptopie osoby uczącej się. Pakiet dostępny wyłącznie w postaci źródłowej jest traktowany jako „brak wheela”.
- **Znaczniki środowiskowe:** kontroler informuje pip, które wartości `sys_platform`,
  `os_name` i podobne mają zastosowanie na docelowej platformie. Można zastąpić tylko znaczniki
  wymienione w `allowed_marker_overrides` .
- **Pominięte wiersze:** jeśli własny znacznik wiersza ma wartość fałszywą dla docelowej wersji Pythona (na przykład
  przykład `foundry-local-sdk>=2.5.0; python_version < "3.15"` sprawdzany na wersji 3.15),
  pip pomija wiersz bez żadnego błędu. Kontroler wyświetla `note:` dla każdego
  pominiętego wiersza, więc znacznik nie może przypadkowo ukryć braku wheela. Aby
  pip zgłaszał błędy, ustaw dolną granicę wersji bez warunku i nie dodawaj znacznika.
- **Znajdowanie przyczyny:** gdy cały plik nie przechodzi sprawdzania, kontroler testuje każde
  wymaganie osobno, usuwa te, które nie przechodzą, a pozostałe rozwiązuje ponownie.
  Dzięki temu jedno uruchomienie toru może wskazać kilka blokad (i odróżnić rzeczywisty konflikt
  od braku wheela).
- **Kandydaci do wydania:** jeśli można zainstalować tylko wersję przedpremierową, stan
  to `NO WHEEL` chyba że zestaw wymaga `pre` w `lanes.json`.

### Platformy

| Nazwa w `lanes.json` | Opis |
|---|---|
| `win_amd64` | System Windows na architekturze x86-64. |
| `manylinux2014_x86_64` | Linux ze starszym, powszechnie używanym tagiem wheela. |
| `manylinux_2_28_x86_64` | Linux z aktualną wersją glibc. Używaj tej opcji dla torów linuksowych: NumPy 2.3 i nowsze wersje publikują wyłącznie `manylinux_2_27` wheels i `manylinux_2_28` dlatego `manylinux2014_x86_64` daje dla nich fałszywe wyniki „brak wheela”. |
| `macosx_14_0_arm64` | macOS na komputerach z układem Apple silicon. |

## Zmiana toru

Wszystko znajduje się w `lanes.json`.

1. Aby dodać zestaw wymagań, dodaj wpis pod `requirement_sets`. Wskaż
   plik (`"file": "requirements.txt"`), `pip:` listę z pliku conda
   (`"file": "environment.yml", "section": "pip"`)lub podaj wiersze bezpośrednio
   (`"inline": ["numpy>=2"]`).
2. Aby użyć zestawu w torze, dodaj jego nazwę do `sets`toru. Te zestawy muszą przejść rozwiązywanie zależności.
3. Aby zarejestrować znany problem, przenieś zestaw do `expected_fail` wraz z
   pakietami i uzasadnieniem liczącym co najmniej jedno zdanie:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Uruchom ponownie tor. Gdy blokada zniknie, zobaczysz `UNEXPECTED-PASS`,
   co sygnalizuje konieczność aktualizacji `lanes.json` i planu.

## Zapisywanie wyników uruchomień na potrzeby testów

Pliki fixture zawierają odpowiedzi mechanizmu rozwiązywania zależności, z których usunięto wszystkie adresy. Dla każdego uruchomienia pip
fixture przechowuje wiersze wymagań, kod wyjścia, tekst błędu pip oraz
przycięty raport: nazwę pakietu, wersję, nazwę pliku wheela i informację, czy pakiet został
bezpośrednio zażądany, wycofany lub ograniczony przez `Requires-Python`. Nigdy nie przechowuje adresu
pobierania, skrótu pliku, adresu indeksu ani lokalnej ścieżki. Zapisz je ponownie
po zmianie `lanes.json` lub pliku wymagań:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Odtwarzanie bez pip i dostępu do sieci:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Plik fixture jest „nieaktualny”, gdy zmieniły się wiersze wymagań, wersja
Pythona, platforma lub nadpisane znaczniki. Kontroler zgłasza ten fakt zamiast
zgadywać.

## Uruchamianie testów

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Testy działają offline. Sprawdzają też, czy żaden dostarczany plik nie zawiera adresu URL,
łącza do pobrania, skrótu pliku ani lokalnej ścieżki.

## Czego kontroler nie może stwierdzić

- **Pakiety Conda.** `pytorch`, `torchvision` i `opencv` w plikach conda
  nie są pakietami pip i nie są sprawdzane. Zestaw
  `conda-pins-proxy` sprawdza w pip tylko te same przypięte wersje
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` i tak dalej). Kompilacje conda
  są osobne, więc traktuj ten zestaw jako wskazówkę, a nie dowód.
- **Czy kod działa.** Zestaw, którego zależności udało się rozwiązać, nadal może nie działać podczas importowania lub
  uruchamiania. Użyj `etc/notebook-tests` do uruchamiania notebooków.
- **Rzeczywisty stan u źródła.** Wynik opisuje indeks pakietów, z którego korzysta skonfigurowany
  pip. Nowszy wheel może być dostępny w innym indeksie, a indeks może
  nie nadążać za publicznym rejestrem.
- **Publiczne CI.** Maszyny GitHub-hosted runners korzystają z publicznego rejestru. Pomyślne uruchomienie
  pokazuje, co udostępnia publiczny rejestr. Nie dowodzi, że indeks
  na twoim komputerze udostępnia te same pliki.
- **Pakiety instalowane z Git.** Wiersze wymagań zawierające adresy URL lub ścieżki są
  celowo odrzucane, aby plik wymagań nie mógł skierować kontrolera do innego indeksu.

Jeśli przerwiesz uruchomienie przed końcem, usuń pozostawiony przez nie folder `.compat-check-work` lub wybierz inne miejsce za pomocą
. `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->