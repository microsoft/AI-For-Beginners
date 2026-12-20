# Kontrole wstępne modeli

Dwie krótkie kontrole, które pomagają współtwórcy wykazać na podstawie opatrzonych datą dowodów, że
model może być używany na lekcji. Uruchom jedną z nich przed scaleniem lub opublikowaniem przykładu korzystającego z modelu
i dołącz jej wynik do pull requesta.

| Narzędzie | Na jakie pytanie odpowiada | Plik |
|---|---|---|
| Kontrola wstępna cyklu życia | Czy ten model w chmurze, w tej dokładnej wersji, regionie i typie wdrożenia, będzie nadal udostępniany sześć miesięcy kalendarzowych po dacie przeglądu? | `lifecycle_preflight.py` |
| Kontrola wstępna Foundry Local | Czy tego aliasu Foundry Local można użyć na lekcji na maszynie z przypiętą wersją SDK? | `foundry_local_preflight.py` |

Oba narzędzia korzystają wyłącznie ze standardowej biblioteki Pythona. Każde składa się ze zwykłych
funkcji, które przyjmują datę odniesienia i dane, a następnie zwracają decyzję wraz z
uzasadnieniem, oraz z cienkiej warstwy wiersza poleceń. Kontrola cyklu życia odczytuje dwa pliki JSON
przekazane jej przez Ciebie i nie nawiązuje połączeń sieciowych. Kontrola wstępna Foundry Local odczytuje
zapisane pliki katalogu; tylko opcjonalna `--live` sonda korzysta z zainstalowanego SDK.
Żadne z tych narzędzi nie pobiera modelu ani nie uruchamia usługi Foundry Local.

| Kod zakończenia | Decyzja | Znaczenie |
|---|---|---|
| 0 | ACCEPTED | Każdy element przeszedł wszystkie reguły. |
| 1 | REJECTED | Co najmniej jedna reguła odrzuciła element. |
| 2 | NOT EXECUTED | Nic nie zostało potwierdzone: brakowało danych, narzędzi lub logowania. To nie jest ani błąd, ani zatwierdzenie. Wiersz poleceń, którego nie można przeanalizować, również kończy działanie kodem 2. |

Każde narzędzie wyświetla wynik JSON na stdout, a krótkie podsumowanie na stderr. W
PowerShell odczytaj kod zakończenia za pomocą `$LASTEXITCODE`. `--output PATH` zapisuje również
JSON do pliku UTF-8.

Zaakceptowany wynik to zapis z datą, a nie gwarancja. Dostawcy mogą zmienić
harmonogram, również w przypadku nagłego wycofania. Uruchom kontrolę ponownie
przed scaleniem i publikacją, a później co miesiąc oraz niezwłocznie
po powiadomieniu dotyczącym cyklu życia. Celowo nie ma tu listy „bezpiecznych” modeli:
dowodem jest decyzja. Kontrole wstępne nie sprawdzają uprawnień, limitów,
połączeń ani obsługi narzędzi w przypadku wdrożenia w chmurze.

## Uruchamianie testów

Z katalogu głównego repozytorium:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Testy nie wymagają sieci, subskrypcji Azure ani Foundry Local. Korzystają z
plików w `fixtures/` oraz atrap testowych i kończą się niepowodzeniem, jeśli kontrola wstępna otworzy
połączenie sieciowe. Działają w Pythonie 3.10, 3.11, 3.12, 3.13, 3.14 i 3.15.2
(uruchamiane wyłącznie w systemie Windows, 2026-12-12). Niektóre testy tworzą tymczasowe `scratch-*`
foldery obok plików testowych i usuwają je; usuń wszystkie, które pozostały po
przerwanym uruchomieniu.

## Kontrola wstępna cyklu życia

### Co rozstrzyga

Dla każdego opublikowanego przykładu kontrola wstępna pobiera krotkę obejmującą model, dokładną wersję,
lokalizację, typ wdrożenia i zasady aktualizacji, a następnie sprawdza ją na podstawie wpisu dotyczącego cyklu życia.
Ukryte zależności (—oceniający, model narzędzia, definicja agenta lub
router—) podlegają tym samym regułom, a zależność, która ich nie spełnia, powoduje odrzucenie przykładu. Nazwa
wdrożenia ani zmienna środowiskowa nie określa tożsamości modelu: zanotuj,
na co wskazuje.

Datą graniczną jest data odniesienia plus sześć miesięcy kalendarzowych, z ograniczeniem do ostatniego
dnia miesiąca: 2026-12-11 daje 2027-06-11, a 2026-08-31 daje 2027-02-28. Przykład
zostaje zaakceptowany tylko wtedy, gdy zarówno wycofanie z użycia, jak i
wycofanie z eksploatacji przypadają ściśle po dacie granicznej. Kamień milowy przypadający na datę graniczną powoduje odrzucenie. Po
wycofaniu z eksploatacji żądania dotyczące modelu zwracają `410 Gone`.

Narzędzie domyślnie odmawia. Odrzucenie ma jeden z dwóch rodzajów:

| Rodzaj | Kiedy | Co może zrobić współtwórca |
|---|---|---|
| wykluczony | Dowody wskazują, że model się nie nadaje: jest w wersji zapoznawczej lub starszej, w fazie wycofywania z użycia, wycofany z użycia lub z eksploatacji, ma kamień milowy przypadający w okresie kontrolnym albo zasady aktualizacji lub wdrożenie mogą doprowadzić do użycia innej wersji. | Wybierz inny model. |
| niezweryfikowany | Brakuje dowodów, są nieaktualne lub sprzeczne, dotyczą innego regionu, typu wdrożenia albo wersji, albo podana data jest jedynie dolną granicą, która nie przypada po dacie granicznej. | Uzupełnij dowody albo udostępnij wyłącznie lokalne ćwiczenie. |

### Dolne granice i etapy

Wpis może oznaczać datę jako dolną granicę, czyli „nie wcześniej niż”. Dolna
granica przypadająca po dacie granicznej spełnia warunek; data równa tej granicy lub wcześniejsza oznacza status niezweryfikowany, ponieważ
nie wiadomo, czy rzeczywista data przypada później. Dolne granice są dozwolone tylko wtedy, gdy
wpis wskazuje, że `cloud` ma wartość `public` oraz `fine_tuned` ma wartość `false`. To, czy
wydawca przestrzega wyjątkowego cyklu życia, ocenia recenzent, a nie
narzędzie.

Nie wyprowadzaj dolnej granicy wyłącznie z obliczeń opartych na zasadach. Opublikowana data
wycofania z eksploatacji `gpt-5.2` wersji `2025-12-11` to 2027-06-08, czyli trzy dni przed datą
wersji plus 18 miesięcy (2027-06-11), zatem data obliczona na podstawie
zasad może przypadać później niż rzeczywista data. Zapisuj dolną granicę tylko wtedy, gdy
gwarantuje ją dokument, i podaj ten dokument w dowodach.

Tylko `GenerallyAvailable` (lub `GA`) spełnia warunek. Interfejs Models API może też zwrócić
`Stable`, co kontrola wstępna traktuje jako status niezweryfikowany: potwierdź etap w harmonogramie wycofywania z eksploatacji i zapisz
wraz z dowodami. `GenerallyAvailable` wraz z dowodami.

### Dane wejściowe

Dwa pliki JSON. Przykładowe pliki w `fixtures/lifecycle/` pokazują wszystkie pola.

Zasoby to obiekt zawierający listę `samples` elementów (może to być również zwykła lista), z jednym
wpisem dla każdego opublikowanego przykładu:

| Pole | Znaczenie |
|---|---|
| `sample_path` | Notatnik, skrypt lub plik lekcji korzystający z modelu. |
| `publisher` | Opcjonalnie. Wydawca modelu. |
| `model` | Nazwa modelu podawana przez jego dostawcę. |
| `version` | Dokładna sprawdzona wersja. `latest`, `default`, `auto` oraz pustą wartość odrzuca się. |
| `location` | Region Azure wdrożenia. |
| `deployment_type` | Jednostka SKU wdrożenia, na przykład `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` jest również akceptowane). Zasady umożliwiające przeniesienie wdrożenia na inną wersję powodują odrzucenie. |
| `resolved_version` | Opcjonalnie. Wersja aktualnie udostępniana przez wdrożenie. Wartość inna niż `version` powoduje odrzucenie jako zmieniony alias. |
| `dependencies` | Opcjonalnie. Ukryte zależności; każda z nich ma `role` oraz te same pola krotki, na przykład model oceniającego. |

Dane dotyczące cyklu życia to obiekt zawierający listę `records` elementów (może to być również zwykła lista)
oraz `authenticated`:

| Pole | Znaczenie |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Krotka opisywana przez wpis. Wpis dotyczący innego regionu lub typu wdrożenia nie stanowi dowodu dla tego przypadku. |
| `cloud`, `fine_tuned` | Aby dopuścić dolną granicę, potrzebne są oba pola: `public` oraz `false`. |
| `stage` | `GenerallyAvailable` lub `GA` spełnia warunek. `Preview` oraz `Legacy` są wykluczone, podobnie jak `Deprecating`, `Deprecated` i `Retired`. |
| `deprecation_date`, `retirement_date` | Data taka jak `2027-06-08` lub data i godzina. Brakująca lub nieprawidłowa wartość oznacza status niezweryfikowany. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` gdy data jest tylko dolną granicą. |
| `deprecation_evidence`, `retirement_evidence` | Tekst wskazujący źródło każdej daty. Wymagany. |
| `sources` | Co najmniej jedno źródło: link do dokumentacji lub uruchomione polecenie. |
| `checked_utc` | Data UTC odczytania danych. Kontrola, której data jest starsza od daty odniesienia o ponad jeden miesiąc kalendarzowy, oznacza dane nieaktualne. |
| `authenticated` | Zadeklarowane samodzielnie: kontrola wstępna nie może tego sprawdzić. `false` oznacza, że dane wyeksportowano bez logowania; nie są dowodem, a wynik uruchomienia to NOT EXECUTED. |

### Uruchomienie

Przekaż `--reference-date` aby wynik był taki sam każdego dnia; pomiń
aby użyć bieżącej daty w UTC.

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

Zestaw regresyjny zawiera wersję `gpt-5.2` wersja `2025-12-11`, `gpt-4o-mini`
wersja `2024-07-18` oraz model Mistral, którego wycofanie z użycia podano wyłącznie w przypisie do
harmonogramu. Wszystkie trzy modele zostają odrzucone w tej dacie:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

Dane wyeksportowane bez logowania nie są dowodem. Wynik uruchomienia to NOT
EXECUTED; nie nawiązuje ono połączeń sieciowych:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Aby sprawdzić własne przykłady, skieruj to samo polecenie do własnych plików:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Pusty wykaz zasobów, brakujący lub nieczytelny plik oraz plik cyklu życia bez
wpisów również skutkują wynikiem NOT EXECUTED, ponieważ niczego nie sprawdzono.

### Odczytywanie wyniku

Każdy przykład otrzymuje jeden rekord przeglądu na liście JSON `review_records` listę. Wklej
rekord do pull requesta.

| Pole rekordu przeglądu | Klucz JSON |
|---|---|
| Ścieżka przykładu | `sample_path` |
| Model i wersja | `model`, `version` oraz `resolved_version` |
| Lokalizacja | `location` oraz `deployment_type` |
| Etap | `stage` |
| Dowody dotyczące obu kamieni milowych | `deprecation.evidence` oraz `retirement.evidence`, każde wraz z `date` i `basis` (`exact` lub `lower_bound`) |
| Źródła | `sources` |
| Data kontroli UTC | `checked_utc` |
| Osoba recenzująca | `reviewer` |
| Data graniczna | `cutoff` |
| Decyzja | `decision`, `rejection_kind` oraz `reasons` |
| Następna kontrola | `next_review`: miesiąc po dacie odniesienia lub wcześniej, jeśli kamień milowy wkrótce znajdzie się w okresie kontrolnym. Tylko zaakceptowany przykład ma taką datę. |

Klucz najwyższego poziomu `network_calls` ma zawsze wartość `0`. To stała, a nie
pomiar: testy ochronne sprawdzają, czy żadne z narzędzi nie importuje modułu sieciowego
i czy podczas uruchomienia nie jest otwierane żadne gniazdo.

### Zbieranie danych w trybie tylko do odczytu

Korzystaj ze źródeł tylko do odczytu i podawaj je w `sources`:

- harmonogram wycofywania modeli z eksploatacji oraz zasady wycofywania z eksploatacji w Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  oraz
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- regionalną listę modeli (Models - List, API 2024-10-01), które podaje
  `lifecycleStatus` oraz `deprecation.inference`, datę wycofania z eksploatacji:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Zapytanie Azure CLI `az cognitiveservices model list --location <region>`
  odczytuje metadane modeli w regionie. Struktura jego wyniku nie została zweryfikowana na potrzeby tego
  narzędzia, więc ręcznie skopiuj wartości do pliku JSON i podaj polecenie jako
  źródło.

Zgodnie z dokumentacją uprawnień Learn, wyświetlanie listy modeli wymaga
`Microsoft.CognitiveServices/locations/models/read` a wyświetlanie listy wdrożeń
wymaga `Microsoft.CognitiveServices/accounts/deployments/read`. Wbudowana rola
Reader ma uprawnienie `*/read` w płaszczyźnie sterowania, więc obejmuje oba działania. Informacje te pochodzą
z dokumentacji; nie sprawdzono ich w ramach subskrypcji.

Nigdy nie umieszczaj w tych plikach kluczy, tokenów, identyfikatorów dzierżawy lub subskrypcji ani punktów końcowych.
Testy skanują pliki w tym folderze w poszukiwaniu identyfikatorów GUID, ścieżek zasobów Azure i
nazw hostów punktów końcowych, tokenów bearer, ciągów przypominających klucze oraz ścieżek profili użytkowników,
ale nie skanują Twoich własnych plików.

### Weryfikowanie wdrożenia współdzielonego (prowadzący)

Wdrożenie współdzielone to takie, z którego klasa korzysta za pośrednictwem połączenia projektowego lub
bramy. Poniższe kroki odczytują wyłącznie metadane:

1. Odczytaj nazwę modelu, wersję i wydawcę wdrożenia (`properties.model`),
   jego SKU (`sku.name`) i opcję aktualizacji (`properties.versionUpgradeOption`).
   Dokumentacja referencyjna Deployments - List (API 2024-10-01) opisuje je:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Nie zweryfikowano tutaj polecenia Azure CLI służącego do wyświetlania wdrożeń.
2. Zapisz jeden wpis inwentarza. `deployment_type` to nazwa SKU. Umieść
   przejrzaną wersję w `version` a wersję, którą wdrożenie obecnie udostępnia,
   w `resolved_version`; różnica powoduje odrzucenie. Zasady aktualizacji muszą być ustawione na
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` i
   `OnceCurrentVersionExpired` może przenieść wdrożenie do innej wersji, a
   wdrożenie bez jawnie określonej wersji otrzymuje wartość domyślną, która może ulec zmianie.
3. Wymień ukryte zależności (oceniających, modeli narzędzi, definicji agentów,
   routerów) jako `dependencies`.
4. Gdy przed modelem znajduje się połączenie projektu lub brama, sprawdź
   oba końce i rzeczywistą wersję zaplecza. Działające połączenie nie oznacza akceptacji
   modelu.
5. Ponownie przeprowadź kontrolę wstępną po każdej zmianie wersji, regionu lub SKU, po otrzymaniu
   powiadomienia od dostawcy oraz co miesiąc.

## Kontrola wstępna Foundry Local

### Co sprawdza

Kontrole są wykonywane w tej kolejności. Python i SDK pochodzą ze środowiska,
kontrole katalogu — z dwóch zapisanych plików katalogu, a test — z uruchomienia na żywo:

1. Python ma wersję od 3.11 do 3.14, czyli mieści się w zakresie przypiętego SDK.
2. Zainstalowana wersja `foundry-local-sdk` jest dokładnie przypiętym wydaniem.
3. Alias znajduje się w katalogu. Nie podstawia się żadnego innego modelu.
4. Alias i jego wariant CPU pochodzą ze źródła `Public` z licencją
   `apache-2.0` lub `MIT` i wariant CPU zawiera rozmiar pobierania. Raportowany jest
   rozmiar, aby uczestnik szkolenia mógł go poznać przed pobraniem.
5. Lekcja dotycząca agentów wymaga, aby flaga katalogu wskazująca obsługę wywoływania narzędzi miała wartość true. Flaga o wartości false
   i brak informacji o fladze w katalogu oznaczają, że model się nie kwalifikuje.
6. Test przechodzi pomyślnie. Model dopuszcza się na podstawie jego działania, a nie flagi: model
   może zgłaszać wartość true dla flagi, a mimo to nie przejść pełnego cyklu wywołania narzędzia. Lekcja czatu
   wymaga krótkiej odpowiedzi, a lekcja agentów — pełnego cyklu wywołania narzędzia.

Bez `--live` nie ma testu, więc najlepszym możliwym wynikiem jest NOT EXECUTED
(`probe_not_run`, lub `sdk_not_installed` gdy brakuje SDK). Tylko pomyślny
test oznacza ACCEPTED. Odrzucenie zawsze ma pierwszeństwo przed powodem NOT EXECUTED; wyświetlane są oba
powody.

Brak aliasu oznacza tutaj odrzucenie. W lekcji rozwiąż alias w kodzie
podczas działania i pomiń lekcję z czytelnym komunikatem; nigdy nie podstawiaj innego modelu.

### Zapisz katalog

Narzędzie odczytuje katalog z dwóch plików zapisanych za pomocą interfejsu wiersza poleceń Foundry Local:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Pierwsze uruchomienie tego interfejsu uruchamia usługę Foundry Local i może pobrać
dostawców wykonawczych. Kontrola wstępna nigdy nie uruchamia interfejsu CLI. Windows PowerShell 5.1
zapisuje dane w kodowaniu UTF-16 przy przekierowaniu za pomocą `>`; narzędzie odczytuje wyłącznie UTF-8 i zgłasza
`catalog_unreadable` zamiast zgadywać.

### Uruchom kontrolę

Lekcja agentów z aliasem, którego flaga katalogu ma wartość false:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

Podana data sprawdzenia to dzisiejsza data w UTC. Na tym komputerze nie ma Foundry Local, więc
odrzucenie jest wymienione obok powodu NOT EXECUTED. Alias, który przechodzi
wszystkie kontrole katalogu na komputerze bez Foundry Local, otrzymuje wynik NOT EXECUTED, co
nigdy nie oznacza błędu ani pobierania:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python i SDK

| Python | Zainstalowane SDK | Wynik |
|---|---|---|
| od 3.11 do 3.14 | `foundry-local-sdk` 2.4.1 | Kontynuuj kontrole katalogu. |
| od 3.11 do 3.14 | dowolna inna wersja | REJECTED, `sdk_outside_pin`. |
| od 3.11 do 3.14 | brak | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 lub nowsza albo starsza niż 3.11 | dowolna | REJECTED, `python_version_unsupported`. |

Przypnij SDK w pliku requirements lekcji, na przykład tak:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Pakiety wheel 2.4.1 i 2.5.0 deklarują `Requires-Python: <3.15,>=3.11`. Bez znacznika
pip w Pythonie 3.15 po cichu wybiera starą linię 1.2.x (zamiast tego zaobserwowano
wersję) 1.2.4. W przypadku znacznika pip jawnie zgłasza błąd. Nigdy nie uruchamiaj
`pip install foundry-local`: ta nazwa jest niezwiązanym z projektem symbolem zastępczym innej firmy.
Instaluj z zatwierdzonego źródła pakietów swojej organizacji. Kontrola wstępna jest
bardziej rygorystyczna niż sprawdzanie wersji przez pip `==`: wersja przedpremierowa, popremierowa lub lokalna, taka jak
`2.4.1+cpu` jest `sdk_outside_pin`.

Testy dymne zarejestrowane podczas wyboru przypiętej wersji wykazały, że oficjalny przepływ
narzędzia pogodowego odpowiadał poprawnie przy użyciu `qwen2.5-0.5b` w SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
i 2.4.1, natomiast SDK 2.5.0 odmawiało jego obsługi. Przed zmianą przypiętej wersji
uruchom test na żywo.

### Test na żywo

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

W przypadku `--live` i braku plików katalogu listy aliasów i wariantów pochodzą z
zainstalowanego SDK. Gdy dostępne są oba pliki katalogu, to one dostarczają katalog, a SDK
jest używane wyłącznie do testu. `--cache-dir` ustawia w SDK ścieżkę do pamięci podręcznej modeli.

- Wariant musi już znajdować się w lokalnej pamięci podręcznej. Niezbuforowany wariant zostaje
  pominięty (z wynikiem NOT EXECUTED, `probe_skipped`) i nigdy nie jest pobierany.
- Lekcja czatu zalicza test, jeśli odpowiedź ma od 1 do 40 słów.
- Lekcja agentów zalicza test, jeśli pełny cykl z narzędziem tylko do odczytu
  `lookup_course_topic`zakończy się pomyślnie: model musi wywołać narzędzie, użyć poprawnej nazwy i
  poprawnych argumentów, wyszukiwanie musi znaleźć temat, a odpowiedź końcowa musi
  wykorzystać wynik.
- Tekst błędu testu jest skracany do 500 znaków. Może zawierać lokalne ścieżki, dlatego
  przeczytaj go przed udostępnieniem.
- Kontrola wstępna nigdy nie wywołuje funkcji SDK pobierających model lub
  dostawców wykonawczych, rejestrujących model ani uruchamiających usługę sieciową. Test kończy się niepowodzeniem, jeśli
  w kodzie pojawi się jedna z tych nazw.
- Ścieżka na żywo nie została uruchomiona z rzeczywistym SDK. Zobacz koniec tego pliku.

### Cykl życia modeli lokalnych

Nie znaleziono zasad cyklu życia ani wycofywania Foundry Local. W zgłoszeniu pull request zapisz „nie znaleziono
powiadomienia” wraz z datą i sprawdzonymi źródłami, a następnie sprawdź ponownie przed publikacją i co miesiąc.
Kontrola wstępna nie może zrobić tego za Ciebie.
Może jedynie wykryć, że alias zniknął z katalogu (`alias_missing`).

Alias `phi-3` dodaje ostrzeżenie `older_family`: w nowych
przykładach preferuj nowszą rodzinę. To zalecenie dotyczące aktualności, a nie powiadomienie o wycofaniu, i ostrzeżenie
nigdy nie zmienia decyzji.

## Reguły i ich testy

Każda reguła, przyczyna NOT EXECUTED i ostrzeżenie ma nazwany test `test_` oraz swój
kod. Test kontrolny w `tests/test_guards.py` kończy się niepowodzeniem, gdy te tabele i
kod są ze sobą niezgodne.

### Reguły cyklu życia

| Reguła | Rodzaj | Znaczenie | Test |
|---|---|---|---|
| `inventory_incomplete` | niezweryfikowane | Brakuje ścieżki przykładu, modelu, lokalizacji lub typu wdrożenia. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | niezweryfikowane | Wersja jest pusta albo ma wartość latest, default lub auto zamiast dokładnej, sprawdzonej wersji. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | wykluczone | Wdrożenie wskazuje inną wersję niż ta, która została sprawdzona. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | wykluczone | Zasady aktualizacji mogą przenieść wdrożenie do innej wersji. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | niezweryfikowane | Nie zapisano zasad aktualizacji. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | niezweryfikowane | Brak danych cyklu życia dla modelu i wersji. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | niezweryfikowane | Dane dotyczą innej lokalizacji, więc dla tej lokalizacji nie ma potwierdzonych informacji. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | niezweryfikowane | Dane dotyczą innego typu wdrożenia, więc dla tego typu nie ma potwierdzonych informacji. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | niezweryfikowane | Dwa wpisy dotyczące tej samej krotki są sprzeczne pod względem etapu lub dat. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | wykluczone | Etap to wersja zapoznawcza. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | wykluczone | Etap to wersja starsza. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | wykluczone | Etap oznaczono jako wycofywany, przestarzały lub wycofany. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | niezweryfikowane | Etap nie oznacza ogólnej dostępności i nie jest jednym z etapów rozpoznawanych przez kontrolę wstępną (na przykład Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | niezweryfikowane | Brak daty wycofania z użycia albo podana wartość nie jest datą. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | niezweryfikowane | Brak daty wycofania albo podana wartość nie jest datą. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | wykluczone | Wycofanie z użycia następuje w dniu granicznym lub wcześniej (niezweryfikowane, gdy data jest dolną granicą). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | wykluczone | Wycofanie następuje w dniu granicznym lub wcześniej (niezweryfikowane, gdy data jest dolną granicą). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | niezweryfikowane | Dolna granica jest prawidłowa wyłącznie dla chmury publicznej i modelu, który nie został dostrojony. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | niezweryfikowane | Dla kamienia milowego brakuje tekstu potwierdzającego źródło jego daty. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | niezweryfikowane | Wpis nie zawiera żadnego źródła. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | niezweryfikowane | Brakuje daty kontroli UTC, nie jest ona datą lub przypada po dacie odniesienia. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | niezweryfikowane | Kontrola jest starsza od daty odniesienia o więcej niż jeden miesiąc kalendarzowy. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | wykluczone lub niezweryfikowane, gdy zależność | Ukryta zależność (oceniający, model narzędzia, definicja agenta, router) nie spełniła tych samych reguł. | `LifecycleRuleTests.test_ineligible_dependency` |

### Cykl życia: NOT EXECUTED

| Powód | Rodzaj | Znaczenie | Test |
|---|---|---|---|
| `no_inventory` | nie wykonano | Inwentarz nie wymienia żadnego opublikowanego przykładu, więc niczego nie sprawdzono. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | nie wykonano | Brak danych cyklu życia, więc nie można niczego potwierdzić. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | nie wykonano | Dane cyklu życia wyeksportowano bez logowania; nie stanowią dowodu. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | nie wykonano | Brakuje pliku danych, nie jest on plikiem JSON w kodowaniu UTF-8 lub ma nieprawidłową strukturę. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Reguły Foundry Local

| Reguła | Rodzaj | Znaczenie | Test |
|---|---|---|---|
| `python_version_unsupported` | odrzucono | Wersja Pythona nie mieści się w zakresie od 3.11 do 3.14 wymaganym przez przypięte SDK. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | odrzucono | Zainstalowany foundry-local-sdk nie jest dokładnie przypiętym wydaniem. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | odrzucono | Aliasu nie ma w katalogu. Nie podstawia się żadnego innego modelu. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | odrzucono | Wpis aliasu lub jego wariant CPU nie pochodzi ze źródła Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | odrzucono | Brakuje licencji albo nie jest to apache-2.0 ani MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | odrzucono | Alias nie ma wariantu CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | odrzucono | Wariant CPU nie zawiera rozmiaru pobierania. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | odrzucono | Lekcja agenta wymaga wywoływania narzędzi, a flaga katalogu ma wartość false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | odrzucono | Lekcja agenta wymaga wywoływania narzędzi, a katalog nie zawiera flagi. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | odrzucono | Sonda została uruchomiona, ale model jej nie zaliczył, niezależnie od wartości flagi. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: NIE WYKONANO

| Powód | Rodzaj | Znaczenie | Test |
|---|---|---|---|
| `sdk_not_installed` | nie wykonano | Pakiet foundry-local-sdk nie jest zainstalowany, więc Foundry Local nie jest dostępne. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | nie wykonano | Nie podano danych katalogu. Przekaż oba pliki katalogu albo użyj --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | nie wykonano | Brakuje pliku katalogu, plik nie jest kodowany jako UTF-8 JSON lub ma nieprawidłową strukturę. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | nie wykonano | Nie zażądano sondy na żywo. Przekaż --live z wariantem znajdującym się w pamięci podręcznej. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | nie wykonano | Wariantu nie ma w lokalnej pamięci podręcznej modeli; ta kontrola wstępna niczego nie pobiera. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | nie wykonano | Nie udało się otworzyć środowiska wykonawczego na żywo. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: ostrzeżenia

| Ostrzeżenie | Rodzaj | Znaczenie | Test |
|---|---|---|---|
| `older_family` | ostrzeżenie | Rodzina phi-3 jest starsza; w nowych przykładach należy preferować nowszą rodzinę. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | ostrzeżenie | Sonda zakończyła działanie, ale zamknięcie SDK nie powiodło się. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Pozostałe przypadki i ich testy

| Przypadek | Test |
|---|---|
| Zaakceptowano popartą dowodami kwalifikującą się krotkę, w której oba kamienie milowe przypadają później | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Odrzucono kamień milowy przypadający dokładnie na datę graniczną | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Zaakceptowano dolną granicę przypadającą dzień po dacie granicznej | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Próbka zostaje odrzucona, jeśli którykolwiek kamień milowy przypada w tym przedziale | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Data graniczna zostaje ograniczona do końca miesiąca | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` wersja 2025-12-11, wycofanie 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` wersja 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Wycofanie, o którym informuje tylko przypis | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Każdy przypadek testowy odrzucenia uruchamia własną regułę | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Próbka zostaje odrzucona, jeśli moduł oceniający jest już wycofany | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Eksport bez uwierzytelnienia: NIE WYKONANO | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Każdy wynik cyklu życia zgłasza zero wywołań sieciowych | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Lekcja czatu zostaje zaakceptowana dopiero po pomyślnym przejściu sondy | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Lekcja agenta zostaje zaakceptowana dopiero po pomyślnym cyklu wywołania narzędzia | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Na maszynie bez Foundry Local nie wykonuje się żadnych działań ani niczego nie otwiera | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Uruchomienie na żywo nie pobiera wariantu spoza pamięci podręcznej | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Przypadki testowe

Wszystkie przypadki testowe to lokalne pliki JSON z `description`. Żaden z nich nie zawiera identyfikatora dzierżawcy,
subskrypcji, nazwy wdrożenia, klucza ani punktu końcowego.

| Przypadek testowy | Zawartość |
|---|---|
| `lifecycle/records.json` | Rekordy cyklu życia. Pliki `gpt-5.2`, `gpt-4o-mini` i `mistral-document-ai-2512` zawierają wartości odczytane z regionalnej listy modeli i harmonogramu wycofywania z dnia 2026-12-11 (przy czym `gpt-5.2` data wycofania jest dolną granicą). Każdy `example-*` rekord jest SYNTETYCZNY. |
| `lifecycle/records_unauthenticated.json` | Próba eksportu bez zalogowania. |
| `lifecycle/inventory_eligible.json` | SYNTETYCZNE próbki zaakceptowane 2026-12-11. |
| `lifecycle/inventory_regression.json` | Trzy próbki regresyjne, wszystkie odrzucone 2026-12-11. |
| `lifecycle/inventory_rejections.json` | SYNTETYCZNE próbki, z których każda uruchamia jedną regułę. |
| `lifecycle/inventory_empty.json` | Brak próbek: NIE WYKONANO. |
| `foundry_local/aliases.json` | Struktura `foundry model list -o json`: dziewięć rekordów skopiowanych z rzeczywistego eksportu i trzy SYNTETYCZNE `example-*` rekordy dotyczące reguł źródła, licencji i rozmiaru. |
| `foundry_local/variants.json` | Struktura `foundry model list --variants -o json`, z takim samym podziałem na rzeczywiste i SYNTETYCZNE. |
| `foundry_local/environments.json` | Nazwane kombinacje Pythona i SDK, w tym Python 3.15 oraz SDK w wersjach 2.5.0 i 1.2.4. Są to opisy, a nie rzeczywiste interpretery. |
| `foundry_local/probe_results.json` | Wyniki sondy użyte jako atrapy testowe. Dwie porażki pochodzą z SDK 2.5.0; kształty wyniku dla zaliczenia i braku w pamięci podręcznej zostały skonstruowane. |

Ścieżki w wykazach są symboliczne i nie wskazują plików w tym repozytorium.
Daty w rzeczywistych rekordach odczytano 2026-12-11 i z czasem się zdezaktualizują: odśwież
je na podstawie źródeł, zanim wykorzystasz je przy podejmowaniu nowej decyzji.

## Czego nie zweryfikowano

- Nie uruchomiono sondy Foundry Local na żywo z rzeczywistym SDK. Testy
  sprawdzają ją wyłącznie z użyciem atrapy SDK (`tests/_fake_sdk.py`).
- Nie zweryfikowano, czy inicjalizacja SDK lub wyświetlenie jego katalogu powoduje
  żądania sieciowe. Załóż, że `--live` może korzystać z sieci.
- Nie zweryfikowano mapowania katalogu SDK na `Public` źródło. W jednym
  zarejestrowanym uruchomieniu SDK wyświetliło 52 aliasy, a CLI 53, bez
  `deepseek-r1-1.5b`. Katalog odczytany na żywo zgłasza ten alias jako `alias_missing` a eksport
  CLI jako `no_cpu_variant`. Oba są odrzucane.
- Nie zweryfikowano formatów wyjściowych `az cognitiveservices model list` ani polecenia, które
  wyświetla wdrożenia.
- Zarejestrowane błędy dotyczą SDK 2.5.0, a nie przypiętej wersji 2.4.1. Sondy
  `lookup_course_topic` nie uruchomiono w wersji 2.4.1.
- Przyjęto jeden wariant procesora dla każdego aliasu: pierwszy na liście.
- Datę i godzinę bez przesunięcia strefy czasowej odczytuje się jako UTC.
- Testy ochronne są wskaźnikami alarmowymi, a nie dowodami. Sprawdzają importy i nazwy, ale
  nie mogą wykazać, że żadna ścieżka kodu nie prowadzi do sieci.
- Testy przeprowadzono wyłącznie w systemie Windows, na Pythonie od 3.10 do 3.15.2. Przypadek Pythona 3.15
  dla kontroli wstępnej Foundry Local sprawdzono w opisanym środowisku,
  a nie z SDK działającym w rzeczywistym interpreterze 3.15, ponieważ przypięte SDK nie
  obsługuje wersji 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->