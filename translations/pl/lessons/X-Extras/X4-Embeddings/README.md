# Porównywanie osadzeń za pomocą modelu lokalnego

Witaj! Ten opcjonalny dodatek uzupełnia [lekcję 14, Osadzenia](../../5-NLP/14-Embeddings/README.md). Pozwala wypróbować **model osadzający** (model, który zamienia zdanie na listę liczb) na własnym komputerze za pomocą Foundry Local. Wymagana ścieżka nie wymaga konta, klucza ani płatności, a model nie zostanie pobrany, dopóki nie wyrazisz zgody.

Porównasz dwa sposoby mierzenia podobieństwa dwóch zdań. Pierwszy to zwykły **worek słów** , który zlicza jedynie wspólne słowa. Drugi to prawdziwy model osadzający. Oba są oceniane na tych samych 20 fikcyjnych pytaniach dotyczących pomocy w kursie, dzięki czemu możesz samodzielnie sprawdzić, gdzie każdy z nich zawodzi.

Żadna z pozostałych lekcji nie zależy od tej, więc możesz ją teraz pominąć i wrócić do niej, kiedy zechcesz.

## Czego się nauczysz

* Jak zamieniać tekst na wektory za pomocą lokalnego modelu osadzającego i jak wygląda wektor składający się z 1024 liczb
* Jak mierzyć podobieństwo dwóch tekstów za pomocą **podobieństwa cosinusowego**
* Jak napisać w kilku linijkach Pythona model bazowy oparty na worku słów, z którym można porównać model osadzający
* Jak oceniać metodę za pomocą **najbliższego sąsiada, pomijając jeden element**, i dlaczego wynik musi mieć *mianownik* („15 z 20”, a nie sam procent)
* Jak ręcznie przeanalizować jedną błędną odpowiedź i ustalić, kto popełnił błąd: metoda, etykieta czy dane

## Kilka pojęć

| Słowo | Znaczenie w tym kontekście |
|---|---|
| osadzenie | lista liczb reprezentująca znaczenie tekstu, utworzona przez model |
| wektor | dowolna lista liczb; tutaj 1024 liczby dla osadzenia i 232 zliczenia słów dla worka słów |
| podobieństwo cosinusowe | liczba od -1 do 1 określająca, jak bardzo dwa wektory wskazują w tym samym kierunku; im wyższa, tym większe podobieństwo |
| worek słów | zliczanie, jak często występuje każde słowo, z pominięciem kolejności |
| najbliższy sąsiad | najbardziej podobny *inny* element |
| pomijanie jednego elementu | każde pytanie jest porównywane z pozostałymi 19, nigdy z samym sobą |
| etykieta wzorcowa | odpowiedź, którą uznaliśmy za prawidłową, zanim jakakolwiek metoda zobaczyła pytanie |
| mianownik | łączna liczba, względem której podaje się wynik: w „15 z 20” mianownikiem jest 20 |
| alias | krótka nazwa modelu w katalogu Foundry Local |

## Zanim zaczniesz

| Co jest potrzebne | Szczegóły |
|---|---|
| Python | od 3.11 do 3.14 — zakres deklarowany przez przypięty SDK |
| Miejsce na dysku | około 300 MB na pakiety Pythona oraz 495 MB na pobranie modelu (podczas naszego testu zajmował na dysku 511 MB) |
| Pamięć | podczas naszego testu skrypt zużywał w szczytowym momencie około 1,6 GB (1556 MB) |
| Czas | zarezerwuj kilka minut. W naszych testach osadzenie 36 zdań na CPU trwało od 32 do 53 sekund, a cały skrypt od 37 do 58 sekund, gdy model był już pobrany |
| Konto, klucz lub płatność | żadne z powyższych |
| Testowano na | laptopie z Windows 11 x64, z modelem uruchomionym na CPU (zobacz sekcję Różnice między platformami) |

Jeśli nie skonfigurowałeś jeszcze Pythona na potrzeby kursu, zacznij od [Jak uruchamiać kod](../../0-course-setup/how-to-run.md).

## Instalacja

Otwórz terminal w tym folderze (`lessons/X-Extras/X4-Embeddings`) i utwórz **środowisko wirtualne**, prywatny folder z pakietami.

W systemie Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

W systemie macOS lub Linux (testowaliśmy tylko polecenia dla systemu Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` zawiera jedną linię: `foundry-local-sdk==2.4.1; python_version < "3.15"`. `==` celowo przypina jedną wersję: to wersja, którą przetestowaliśmy, a [lekcja X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) wyjaśnia, dlaczego nowsza wersja nie jest automatycznie lepsza. Nie testowaliśmy tego ćwiczenia laboratoryjnego z SDK 2.5.0. Oznaczenie `python_version < "3.15"` zatrzymuje pip w wersji Pythona nieobsługiwanej przez SDK, a skrypt kończy działanie z jasnym komunikatem. Pakiet to `foundry-local-sdk`; pakiet o nazwie `foundry-local` to coś innego.

## Zanim pobierzesz

Model to duży plik, dlatego to ćwiczenie nigdy nie pobiera go bez Twojej wiedzy. Najpierw sprawdź, co oferuje Twój katalog (to niczego nie pobiera):

```powershell
python 01_compare_embeddings.py --list
```

*Przykładowe uruchomienie z 2026-12-12, laptop z Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Wybierz mniejszy model. Model 8b jest ponad dziesięć razy większy i nie uruchamialiśmy go. Celowo nie ustawiono domyślnego aliasu: wybierasz model samodzielnie.

Następnie uruchom skrypt z aliasem. Jeśli modelu brakuje i nie wyraziłeś zgody, skrypt wyświetli informacje, poinformuje, że niczego nie pobrano, i zakończy działanie kodem wyjścia 2:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Aby wyrazić zgodę, dodaj flagę. Pobieranie odbywa się tylko raz:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Uwaga dotycząca weryfikacji modelu w kursie

Kurs zawiera [wstępną weryfikację modelu](../../../etc/model-preflight/README.md) która sprawdza model przed użyciem go w lekcji. W przypadku `qwen3-embedding-0.6b` zaakceptowała ona informacje z katalogu (wariant CPU, 495 MB, `apache-2.0`, publiczne źródło), ale jej aktywne testy potrafią sprawdzić tylko model czatowy lub model obsługujący wywoływanie narzędzi. Nie mogła przetestować modelu osadzającego i nigdy nie pobiera plików. Dlatego w tym ćwiczeniu rolę aktywnego testu pełni samo ćwiczenie: ten skrypt odrzuca model, którego zadanie nie jest `embeddings` lub którego licencja nie jest `apache-2.0` lub `mit`, a my uruchomiliśmy go raz z prawdziwym modelem (zobacz sekcję Co przetestowaliśmy).

## Krok 1: Najpierw przewidź

Otwórz `support_questions.json`. Zawiera 20 fikcyjnych pytań, każde z etykietą wzorcową: `setup`, `notebook`, `concept`, `ethics` lub `other`. Na przykład pytanie „Czym różni się przeuczenie od niedouczenia?” ma etykietę `concept`.

Zanim cokolwiek uruchomisz, zapisz swoje przewidywanie: ile z 20 pytań będzie miało najbliższego sąsiada z *tą samą* etykietą w przypadku worka słów i modelu osadzającego? Następnie uruchom ćwiczenie i porównaj wyniki.

## Krok 2: Uruchom

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Skrypt wykonuje kolejno pięć czynności:

1. wyświetla informacje o modelu i sprawdza je;
2. osadza 20 pytań i 16 zdań z `pairs.json` w jednym żądaniu oraz wyświetla rozmiar i czas;
3. tworzy wektor worka słów dla tych samych tekstów (słownik 232 słów);
4. dla każdego pytania znajduje jego najbardziej podobne *inne* pytanie każdą metodą i sprawdza etykiety wzorcowe;
5. wyświetla wynik każdej metody, tabelę par i pytania wymagające przejrzenia.

Przydatne opcje: `--limit 10` używa tylko pierwszych 10 pytań (wtedy wynik jest podawany z 10), a `--results-json out.json` zapisuje wyniki i czasy, bez wektorów.

*Przykładowe uruchomienie (fragment), laptop z Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

W czterech uruchomieniach na tym samym komputerze oba wyniki były takie same (7 z 20 i 15 z 20); zmieniały się tylko czasy. To **jeden** niewielki eksperyment: zobacz sekcję Uczciwe ograniczenia.

## Krok 3: To samo znaczenie czy te same słowa?

`pairs.json` zawiera 8 fikcyjnych par zdań. Cztery mają podobne znaczenie, ale niewiele wspólnych słów (`same_meaning`), a cztery zawierają wspólne słowa, lecz mają różne znaczenie (`shared_words`). Skrypt wyświetla podobieństwo cosinusowe każdej pary dla obu metod:

| Para | Rodzaj | Worek słów | Osadzenie |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

W przypadku czterech `same_meaning` par osadzenie za każdym razem dało wyższą wartość niż worek słów. Dla p05 i p06 worek słów dał wyższą wartość, mimo że znaczenia się różnią. Przyjrzyj się uważnie p07 i p08: osadzenie oceniło p07 na 0.964, co jest wysokim wynikiem dla pary oznaczonej jako *nie* mająca wspólne znaczenie. To wynik wart przeanalizowania, a nie ukrywania: otwórz `pairs.json` i zdecyduj, czy winna jest para, nasza etykieta czy model. Zwróć też uwagę, że wartości cosinusowe różnych modeli mają różne skale, więc 0.6 uzyskane przez jeden model nie oznacza tego samego co 0.6 uzyskane przez inny.

## Krok 4: Ręcznie przeanalizuj jeden błąd

W naszym uruchomieniu metoda osadzająca popełniła 5 błędów: q03↔q04, q06, q08 i q10. Na przykład q03 („Czym różni się przeuczenie od niedouczenia?”, etykieta wzorcowa `concept`) miało q04 („Jak zbiór treningowy, który niedostatecznie reprezentuje niektóre grupy, może prowadzić do niesprawiedliwych wyników?”, etykieta wzorcowa `ethics`) jako najbliższego sąsiada, z podobieństwem cosinusowym 0.581, a q04 wskazało z powrotem q03. Oba pytania dotyczą tego, jak model uczy się na danych, więc czytelnik może zakwestionować etykiety.

Wybierz jeden własny błąd i zadaj sobie trzy pytania: czy *model* się myli, czy *etykieta* może budzić wątpliwości, czy *dane* są zbyt skąpe, by metoda mogła znaleźć lepszego sąsiada? Napisz po jednym zdaniu na każde pytanie. Tylko pierwszy przypadek jest błędem modelu.

## Jak czytać wyniki

* **Wynik to liczba poprawnych odpowiedzi względem mianownika.** „15 z 20” oznacza, że w przypadku 15 z 20 pytań najbliższy sąsiad miał tę samą etykietę.
* **Każdy `ERR` wiersz** zawiera pytanie, jego najbliższego sąsiada i podobieństwo cosinusowe. Sprawdź etykietę wzorcową sąsiada.
* **Skrypt celowo kończy się ostrzeżeniem:** to jeden test na małym zbiorze i nie pokazuje, która metoda jest lepsza.

## Ćwiczenia

1. **Zmień słownik.** W pliku `embedding_tools.py`znajdź `tokenize` i spraw, by pomijał słowa `the`, `a`, `is`, `how` oraz `i`. Uruchom testy offline, a potem ćwiczenie. Czy wynik worka słów się zmienił? Podaj go wraz z mianownikiem.
2. **Napisz nową parę.** Dodaj dziewiątą parę do `pairs.json` , w przypadku której worek słów powinien, Twoim zdaniem, zawieść, a osadzenie zadziałać. Uruchom ćwiczenie. Czy Twoje przewidywanie było słuszne?
3. **Zmień etykietę.** Skopiuj `support_questions.json` do nowego pliku, zmień jedną etykietę wzorcową, którą uważasz za dyskusyjną, i uruchom z `--questions your-file.json`. Jak zmienił się wynik i co mówi to o wyniku uzyskanym na 20 elementach?
4. **Użyj `--limit`.** Uruchom z `--limit 10`. Dlaczego wyniku podanego z 10 nie można porównywać z wynikiem podanym z 20?
5. **Wypróbuj drugi model.** Jeśli masz 5773 MB wolnego miejsca na dysku, uruchom `--list` a następnie alias 8b z `--consent-download`. Porównaj *rodzaje* błędów. Nigdy nie porównuj wektora z jednego modelu z wektorem z innego.

## Uczciwe ograniczenia

* **20 pytań to zdecydowanie za mało, by przeprowadzić test porównawczy.** Jedna odpowiedź więcej lub mniej zmienia wynik o 5 punktów procentowych. Pytania i etykiety zostały opracowane przez tych samych autorów.
* **Jedno uruchomienie niczego nie dowodzi na temat tego, która metoda jest lepsza.** Wynik dotyczy tego modelu, tych danych i tego komputera.
* **Zastosowany tu worek słów to najprostszy możliwy model bazowy.** Lepszy model bazowy (na przykład taki, który nadaje większą wagę rzadkim słowom) mógłby osiągnąć lepszy wynik, ale nie testowaliśmy takiego rozwiązania.
* **Wektorów z różnych modeli nie można porównywać** ze sobą, ponieważ liczby oznaczają różne rzeczy.
* **Wyłącznie fikcyjne dane.** Nie wklejaj do modelu prawdziwych wiadomości uczniów ani żadnych poufnych informacji, jeśli nie masz do tego uprawnień. Prompty pozostają na Twoim komputerze, ponieważ skrypt nie korzysta z sieci do osadzania tekstu. Pobieranie modelu wymaga połączenia z siecią, a SDK może nadal łączyć się z siecią w celu pobrania własnych komponentów. Nie sprawdzaliśmy ruchu sieciowego.
* **Sprawdź licencję.** Laboratorium akceptuje tylko modele, których metadane wskazują `apache-2.0` lub `mit`. Metadane są deklaracją wydawcy.

## Koszty i bezpieczeństwo

| Element | Czego się spodziewać |
|---|---|
| Koszt | brak. Bez konta, klucza i usługi hostowanej |
| Pobieranie | raz, około 495 MB dla `qwen3-embedding-0.6b` (około 511 MB na dysku w naszym teście) |
| Pamięć | około 1,6 GB w szczytowym momencie w naszym teście |
| Czas CPU | 32–53 sekundy na osadzenie 36 zdań w czterech naszych przebiegach |
| Miejsce przechowywania modelu | w folderze pamięci podręcznej o nazwie laboratorium: `.ai-for-beginners-x4` w folderze użytkownika, jeśli nie podasz `--cache-dir` |
| Jak go usunąć | zamknij wszystkie programy, które go używają, a następnie usuń ten folder. W systemie Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. W systemie macOS lub Linux: `rm -rf ~/.ai-for-beginners-x4`. Najpierw sprawdź ścieżkę, ponieważ usunięcia nie można cofnąć |

## Rozwiązywanie problemów

| Co widzisz | Dlaczego tak się dzieje | Co zrobić |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Lub pip wyświetla `Ignoring foundry-local-sdk: markers ...` | Używasz nowszej wersji Pythona, niż obsługuje SDK | Utwórz środowisko wirtualne z Pythonem 3.11–3.14 i zainstaluj ponownie |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | W środowisku, w którym uruchamiasz skrypt, brakuje SDK | Zainstaluj wymagania w tym środowisku |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Alias jest błędnie napisany lub nie ma go w katalogu | Uruchom `--list` i skopiuj z niego alias. Nic nie zostało pobrane |
| `This model is not downloaded yet ... Nothing has been downloaded.` | To etap wyrażenia zgody, a nie błąd | Zaakceptuj za pomocą `--consent-download` |
| `cached: False` mimo że model został już pobrany | SDK szukało w innym folderze | Dodaj `--cache-dir <folder with your downloaded models>` |
| Uruchomienie trwa minutę lub dłużej | Osadzanie na CPU jest powolne, a na obciążonym komputerze trwa jeszcze dłużej | Poczekaj i zamknij niepotrzebne programy |
| Wyniki różnią się od przykładów | Inna wersja SDK, pliki modelu lub sprzęt | Porównaj liczby *z ich mianownikami* oraz rodzaje błędów |

## Różnice między platformami

Foundry Local obsługuje Windows, macOS (układy Apple silicon) i Linux, zgodnie z dokumentacją Microsoftu. **Uruchomiliśmy to laboratorium na laptopie z systemem Windows 11 x64, używając modelu na CPU.** Nie uruchamialiśmy go w systemie macOS ani Linux i nie używaliśmy wariantów GPU ani NPU. Laboratorium celowo wymaga wariantu CPU, aby każdy uczeń uzyskał ten sam rodzaj przebiegu.

Strona Microsoft Learn „Generate text embeddings with Foundry Local” pokazuje nowszy sposób odczytywania (pewnej `embedding.dimensions` właściwości). Ta właściwość nie istnieje w przypiętej wersji SDK 2.4.1, dlatego to laboratorium samodzielnie dekoduje surowe liczby w `01_compare_embeddings.py`. Jeśli przejdziesz na nowszą wersję SDK, ponownie uruchom testy offline i laboratorium.

## Co przetestowaliśmy, a czego nie

| Co | Jak | Status |
|---|---|---|
| Matematykę, model worka słów, najbliższego sąsiada, punktację, formatowanie, adapter SDK z atrapą SDK, proces wyrażania zgody oraz dokumenty | Testy offline, bez SDK i modelu: `python -W error -m unittest discover -s tests`, w systemie Windows 11 x64 | Wykonano: 70 testów zakończonych powodzeniem w Pythonie 3.11.18, 3.12.16, 3.13.14 i 3.14.10 |
| Rzeczywisty model | Skrypt, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: cztery przebiegi, pierwszy z pobraniem | Wykonano |
| `--list`, nieznany alias i gałąź wyrażania zgody (pusty folder pamięci podręcznej, nic nie pobrano) | Python 3.13.14 | Wykonano |
| Model 8b | | **Nie uruchomiono** |
| macOS, Linux, GPU i NPU | | **Nie uruchomiono** |
| SDK 2.5.0 | | **Nie uruchomiono** |
| Polecenia bash w tym README | | **Nie uruchomiono** |
| sondy wstępne kursu dotyczące tego modelu | Kontrole katalogu przeszły pomyślnie; sondy na żywo nie mają zastosowania do modelu osadzeń (patrz uwaga powyżej) | Uruchomiono częściowo |

## Uruchom testy offline

```powershell
python -W error -m unittest discover -s tests
```

Nie wymagają SDK ani modelu i trwają krócej niż sekundę.

## Co dalej

Jeśli zamiast tego chcesz wypróbować model hostowany, zobacz [dodatek Microsoft Foundry](../X3-Foundry/README.md). Ta opcja wymaga subskrypcji Azure i może wiązać się z kosztami, a to laboratorium od niej nie zależy. Aby uruchomić lokalnie mały model czatu, zobacz [dodatek Foundry Local](../X2-FoundryLocal/README.md).

## Pliki w tym folderze

| Plik | Co to jest |
|---|---|
| `README.md` | To laboratorium |
| `01_compare_embeddings.py` | Skrypt wiersza poleceń i adapter Foundry Local |
| `embedding_tools.py` | Kod pomocniczy: cosinus, model worka słów, najbliższy sąsiad, punktacja, formatowanie |
| `support_questions.json` | 20 fikcyjnych pytań wraz z etykietami wzorcowymi (ten sam plik co w X2) |
| `pairs.json` | 8 fikcyjnych par zdań |
| `requirements.txt` | Przypięta wersja SDK |
| `tests/test_tools.py` | Testy offline kodu pomocniczego i danych |
| `tests/test_lab.py` | Testy offline skryptu z atrapą SDK |
| `tests/test_docs.py` | Testy offline, które zapewniają zgodność tego README z kodem |

## Źródła

* [Generowanie osadzeń tekstu za pomocą Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Czym jest Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Dokumentacja referencyjna SDK Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lekcja 14: Osadzenia](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->