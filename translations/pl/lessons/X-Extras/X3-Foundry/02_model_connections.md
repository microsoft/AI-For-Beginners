# Połączenia modeli: wdrożenie natywne czy połączenie z innym modelem?

> **Zweryfikowano na żywo w projekcie Foundry z wdrożeniem GlobalStandard gpt-5.4-mini, 2026-12-11**, tylko dla części B: skrypt wyświetlający listę uruchomiono raz w rzeczywistym środowisku. **Nie zweryfikowano na żywo:** Część A (poradnik instruktora i instrukcje w portalu), rzeczywiste połączenie z projektem i Foundry User jako jedyna rola. Zobacz [README.md](README.md) — tam znajdziesz cały dodatek, a na końcu tego poradnika informacje o tym, co pozostaje niezweryfikowane.

Witamy! Każde laboratorium w tym folderze wysyła tekst do **modelu** działającego w chmurze. Twój kod nigdy nie mówi „użyj tego pliku modelu”. Wskazuje coś, co istnieje w Twoim projekcie Foundry, a projekt zajmuje się resztą. Ten poradnik wyjaśnia dwa rodzaje nazw, których możesz użyć, i pomaga zdecydować, który z nich jest bezpieczny na zajęciach.

Poradnik składa się z dwóch części:

* **Część A** jest przeznaczona dla *instruktora*: osoby, która przygotowuje projekt Foundry i decyduje, z których modeli mogą korzystać uczestnicy zajęć.
* **Część B** jest przeznaczona dla *uczestnika*: krótkiego, **tylko do odczytu** ćwiczenia. Zawiera listę elementów projektu, dzięki czemu możesz rozróżnić dwa rodzaje nazw. Niczego nie zmienia.

Możesz przeczytać część B bez wykonywania części A i nie musisz uruchamiać żadnego skryptu, aby skorzystać z tej strony.

## Dwa sposoby, w jakie model trafia do Twojego kodu

Kilka pojęć używanych w tym poradniku:

| Pojęcie | Znaczenie w tym poradniku |
|---|---|
| **wdrożenie** | nazwana, gotowa do użycia kopia modelu w zasobie Foundry Twojego projektu. Kod korzysta z *nazwy*, wdrożenia, wybranej przez kogoś, a nie z własnej nazwy modelu |
| **połączenie** | odnośnik zapisany w projekcie do czegoś zewnętrznego, na przykład modelu już wdrożonego w innym zasobie Foundry, w zasobie Azure OpenAI lub za bramą. Projekt przechowuje adres i dane logowania, więc Twój kod nie |
| **zakres** | określa, kto może korzystać z połączenia: tylko jeden projekt (*zakres projektu*)albo każdy projekt w tym samym zasobie (*zakres zasobu*) |
| **zaplecze** | usługa, która faktycznie uruchamia model wskazany daną nazwą |
| **brama** | usługa stojąca przed jednym lub kilkoma zapleczami i udostępniająca im jeden adres. Jednym z przykładów jest Azure API Management |
| **alias** | nazwa nadawana modelowi przez bramę, która kieruje do niego żądania. W przypadku aliasu to brama decyduje, które zaplecze odpowie |
| **tożsamość zarządzana** | tożsamość przydzielana projektowi przez platformę Azure, dzięki której może on wywoływać inne usługi platformy Azure bez hasła ani klucza |
| **tylko do odczytu** | odczytuje informacje i niczego nie zmienia |

Ten dodatek omawia dwie ścieżki obok siebie:

| | Wdrożenie natywne | Połączenie projektu |
|---|---|---|
| Co to jest | model wdrożony w zasobie Foundry Twojego projektu | odnośnik do modelu wdrożonego już gdzie indziej |
| Co ustawiasz w `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. W przypadku bramy `<model-name>` jest aliasem wybranym dla połączenia |
| `01_first_response.py` | wyszukuje wdrożenie (tylko do odczytu), wyświetla jego model, wersję i typ wdrożenia, a następnie zadaje jedno pytanie | wyświetla informację, pomija wyszukiwanie i nadal zadaje pytanie. Jeśli usługa odmówi, skrypt zatrzymuje się i wyświetla tę odpowiedź |
| `03_prompt_agent.py` oraz `04_agent_framework.py` | zapisz nazwę w agencie i odczytaj ją ponownie: „korzysta z wdrożenia modelu „...”” | zapisz odwołanie i odczytaj je ponownie: „korzysta z połączenia projektu „...”” (modelu „...”)" |
| Kto odpowiada za cały cykl życia modelu | właściciel Twojego zasobu Foundry | właściciel miejsca docelowego, którym może być inna osoba lub zespół |
| Co może się zmienić bez Twojego udziału | przydział limitu i data wycofania modelu | te dwa elementy, a także rotacja klucza, cofnięcie uprawnienia, usunięcie wdrożenia lub wskazanie przez alias innego modelu |

Learn nazywa drugą ścieżkę *połączonym modelem* (wcześniej używano określenia *model połączony przez administratora*). Istnieją inne rodzaje połączeń, na przykład z usługą wyszukiwania, ale nie mają one związku z tym poradnikiem.

## Część A: poradnik instruktora

Przeczytaj tę część, zanim poprosisz uczestników zajęć o korzystanie z połączenia. Jeśli interesuje Cię tylko ścieżka natywna, przejdź do części B.

### A1. Zacznij od wdrożenia natywnego

Korzystaj z wdrożenia natywnego, chyba że masz ku temu powód. Dodatkowy nakład pracy związany z połączeniem jest uzasadniony, gdy potrzebny model jest *już* wdrożony gdzie indziej, na przykład w zasobie Azure OpenAI, który już obsługuje Twoja organizacja, albo za bramą kontrolowaną przez organizację. Wdrożenie natywne jest prostsze, a Ty kontrolujesz cały cykl życia modelu.

### A2. Utwórz połączenie (Tylko dla instruktorów)

**Skrypt uczestnika zajęć nigdy nie może tworzyć ani zmieniać połączenia**, a notatnik używany na zajęciach nigdy nie może konfigurować współdzielonej infrastruktury. Połączenia należą do osób zarządzających projektem i miejscem docelowym. Utwórz połączenie w portalu Foundry (nazwy pozycji menu mogą się zmieniać, dlatego jeśli są inne, skorzystaj ze strony Learn podanej w sekcji Materiały):

1. Zaloguj się pod adresem <https://ai.azure.com> i upewnij się, że przełącznik **New Foundry** jest włączony.
2. Otwórz projekt i wybierz **Connections**. (**Models > Connections** wyświetla połączenia modeli.)
3. Wybierz **Add connection**, następnie **Model**.
4. Wybierz źródło. W przypadku zajęć **Microsoft Foundry**, **Azure OpenAI** i **AI Gateway** to źródła omawiane w tym poradniku. Źródło **OpenAI** — (adres zgodny z OpenAI i klucz) — oraz źródło **Serverless Model (w wersji zapoznawczej)** nie są tutaj ustawieniami domyślnymi.
5. Wybierz **najmniejszy wymagany zakres**. Użyj *zakresu projektu*, dzięki czemu z połączenia będzie mógł korzystać tylko projekt przeznaczony dla danej grupy. Połączenie o *zakresie zasobu* jest dostępne dla każdego projektu w tym zasobie, w tym także dla innych grup.
6. Wybierz **tylko modele lub aliasy potrzebne grupie.** Learn wymaga „co najmniej jednego modelu lub aliasu obsługującego protokół i narzędzia agenta”. W tym dodatku oznacza to protokół Responses i wywoływanie (funkcji) .
7. Przyznaj tożsamości zarządzanej projektu dostęp do miejsca docelowego. Poproś jego właściciela o **rolę o najniższych uprawnieniach, która pozwala jedynie wywoływać model**, nigdy Owner ani Contributor. Strona Learn nie podaje nazwy roli wymaganej na tym etapie, więc ten poradnik również jej nie wskazuje.

Jeśli możesz wybrać, preferuj Microsoft Entra ID (tożsamość zarządzaną projektu) zamiast klucza. Klucz omija kontrole ról i jest kolejnym tajnym elementem, który trzeba chronić. Jeśli połączenie zawiera klucz, pozostaw go tam, gdzie jest: nie kopiuj go do skryptu, notatnika ani `.env` pliku w tym repozytorium.

### A3. Zdecyduj, czy zaakceptować połączenie

Sprawdź każdy wiersz. Jeśli którykolwiek warunek nie jest spełniony, **odrzuć połączenie**.

| Kontrola | Odrzuć połączenie, gdy | Jak to sprawdzić |
|---|---|---|
| Zakres | jest szerszy niż potrzeby grupy (z połączenia o zakresie zasobu mogą korzystać inne projekty w tym zasobie), albo połączenie znajduje się w innym projekcie niż projekt uczestników zajęć | portal pokazuje zakres. Otwórz połączenie z projektu uczestników zajęć |
| Miejsce docelowe | projekt nie może dotrzeć do miejsca docelowego albo jego właściciel nie przyznał tożsamości zarządzanej dostępu | testowe polecenie z punktu A4 kończy się komunikatem o logowaniu, uprawnieniach lub nieznalezionym zasobie. Nie próbuj „naprawiać” tego kluczem, którego Ci nie przekazano |
| Protokół | wybrany model lub alias nie obsługuje protokołu **Responses** używanego w laboratoriach albo nie obsługuje wywoływania narzędzi | własny test Learn: wyślij proste polecenie, a następnie przetestuj wywoływanie narzędzi (A4). W przypadku bramy podstawowy adres URL kończy się na `/openai/v1`, bez nazwy wdrożenia w ścieżce i bez `api-version` |
| Zaplecze | nie potrafisz wskazać rzeczywistego modelu, jego wersji i regionu ani uzyskać od właściciela zapewnienia, że będzie dostępny przez co najmniej sześć miesięcy po zajęciach | zapytaj właściciela miejsca docelowego na piśmie. Alias lub klucz, który zostanie zmieniony, może zmienić model odpowiadający na żądania, mimo że w projekcie nic się nie zmieni |
| Kierowanie | brama sama wybiera zaplecze (nieprzejrzyste kierowanie) albo w razie awarii przełącza się na inny model | poproś o zasady kierowania. Jeśli możliwe jest użycie zaplecza, którego nie potrafisz zweryfikować, odrzuć połączenie |
| Ocenianie | dodany przez Ciebie **oceniający oparty na modelu** (model oceniający odpowiedzi innego modelu) w ćwiczeniu ewaluacyjnym jest sam osiągany przez połączenie niespełniające tych warunków | ocena w tym dodatku jest obliczana zwykłym kodem Python (i polega na dokładnym dopasowaniu) — oceniający nie jest potrzebny. Jeśli go dodasz, musi pozostać dostępny przez taki sam okres sześciu miesięcy jak oceniany model |
| Funkcje | krok laboratorium wymaga pamięci agenta, mechanizmów ochronnych, Foundry IQ, optymalizacji agentów, generowania danych syntetycznych, dźwięku w czasie rzeczywistym lub modelu wizyjnego podejmującego decyzje | Learn wymienia te funkcje jako nieobsługiwane w przypadku połączonych modeli. Nie uwzględniaj ich na zajęciach |

> **Samo udane połączenie nie oznacza zatwierdzenia modelu.** Połączenie pokazuje, że projekt może uzyskać dostęp do określonego zasobu. Nie informuje jednak, który model odpowie, czy nadal będzie istnieć za sześć miesięcy, kto za niego płaci ani jaki limit ma zastosowanie. W tym poradniku nie zweryfikowano sposobu naliczania opłat za połączony model, dlatego zapytaj właściciela miejsca docelowego.

### A4. Osobno przetestuj jedno polecenie i narzędzie

Ustaw dwie zmienne środowiskowe tak jak opisano w [README.md](README.md), w kroku 3, ale jako model podaj odwołanie do połączenia:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Przyjrzyj się wynikom w dwóch osobnych częściach:

1. **Jedno polecenie.** Wiersz `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` pokazuje, że agent zapisał Twoje odwołanie, a projekt zwrócił je z powrotem. Kolejne wiersze pokazują oznaczone pytanie, na przykład `The agent answered 'setup', which counts as: setup`. To odpowiedź na jedno polecenie uzyskana za pośrednictwem połączenia.
2. **Kontrakt narzędzia.** Wiersze `Tool call: lookup_lesson(...)` oraz `The answer contains the lesson path the tool returned: yes` pokazują, że model zażądał użycia funkcji, kod sprawdził argumenty i ją uruchomił, a następnie model wykorzystał wynik. Model może odpowiadać na zwykłe polecenia, a mimo to nie obsługiwać wywołań narzędzi, dlatego jest to osobny test.

Jeśli którykolwiek z tych elementów nie zadziała, połączenie nie jest gotowe do użycia na zajęciach. Skrypt wysyła około trzech żądań do modelu. Learn sugeruje też użycie Agent Playground w portalu, aby przeprowadzić te same dwa testy.

### A5. Jeśli coś nie działa, zatrzymaj się

Skrypty wyświetlają jeden krótki komunikat i kończą działanie. Komunikat kończy się zdaniem „Nie wypróbowano żadnego innego modelu, połączenia ani punktu końcowego”. Zrób tak samo: napraw połączenie albo wybierz inną zatwierdzoną ścieżkę i poinformuj uczestników zajęć. Nigdy nie:

* kieruj skryptu na własny adres zaplecza, ponieważ omija to bramę i wszystkie egzekwowane przez nią zasady;
* kopiuj klucza z miejsca docelowego do skryptu, notatnika ani zmiennej środowiskowej;
* przekazuj połączonemu modelowi ani bramie tokenu logowania uczestnika zajęć (Learn ostrzega przed tym w przypadku narzędzi działających w imieniu użytkownika; żaden ze skryptów tutaj tego nie robi);
* pozwalaj kodowi po cichu próbować użyć innego modelu, gdy jeden z nich nie działa.

Nie sprawdzono, co zwraca rzeczywista usługa w przypadku usuniętego lub nieosiągalnego połączenia. Skrypty odpowiadają konkretną wskazówką na kody 400, 401, 403, 404 i 429, a na każdy inny kod stanu HTTP odpowiadają komunikatem „Usługa zwróciła HTTP ...” i tym samym zdaniem końcowym.

### A6. Bramy i własne modele: rozszerzenia tylko dla instruktorów

Brama ani **własny model** (korzystający z modelu hostowanego przez kogoś innego)nie należą do ścieżki uczestnika zajęć. Jeśli dodasz takie rozwiązanie:

* **zweryfikuj każde zaplecze** z którego może korzystać brama: model, wersję i region, obsługę protokołu Responses oraz wywoływania narzędzi. Odrzuć nieprzejrzyste kierowanie, automatyczne przełączanie awaryjne oraz każdy alias, którego nie możesz powiązać z konkretnym zapleczem.
* Wysyłaj pełny adres środowiska uruchomieniowego bramy, nigdy zaplecza. W przypadku Responses Learn zaleca użycie podstawowego adresu URL zakończonego na `/openai/v1`, bez nazwy wdrożenia w ścieżce i bez `api-version`.
* Nie uwzględniaj na zajęciach połączeń **Serverless Model** , które są w wersji zapoznawczej, chyba że Twój zespół zaakceptował związane z tym ryzyko.
* Nie opieraj kroków laboratorium na funkcji nieobsługiwanej przez połączone modele (zobacz ostatni wiersz w punkcie A3).

### A7. Co zapisać

Prowadź krótką ewidencję **poza repozytorium**: datę, nazwę projektu (nie jego punkt końcowy), nazwę, źródło i zakres połączenia, właściciela miejsca docelowego, model zaplecza, jego wersję i region *zgodnie z informacjami od właściciela*, datę wycofania, przetestowany protokół, wynik `03_prompt_agent.py`oraz informacje o tym, czego nie sprawdzono. Nigdy nie zapisuj kluczy, tokenów, punktów końcowych, identyfikatorów dzierżawy ani subskrypcji, ani rzeczywistych wiadomości uczestników zajęć.

## Część B: ćwiczenie dla uczestnika (Tylko do odczytu)

W tym ćwiczeniu sprawdzisz zawartość projektu i ustalisz, które modele są *natywne* a które są dostępne przez *połączenie*. Potrzebujesz konfiguracji opisanej w [README.md](README.md), w krokach od 1 do 3 (pakietów, logowania i zmiennych środowiskowych). Ten skrypt tylko odczytuje dane `FOUNDRY_PROJECT_ENDPOINT`, więc działa nawet przed wyborem wdrożenia.

### B1. Zapisz skrypt

Zapisz jako `list_models.py` w tym folderze, obok `foundry_common.py`:

```python
from itertools import islice

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from foundry_common import ENDPOINT_VARIABLE, explain_failure, printable, require_env

MAX_ROWS = 25  # a project can hold many entries; this keeps the output short


def show(cells) -> str:
    return " | ".join(printable("not reported" if cell in (None, "") else cell, 60) for cell in cells)


def deployment_cells(item):
    return (
        item.name,
        getattr(item, "model_name", None),
        getattr(item, "model_version", None),
        getattr(getattr(item, "sku", None), "name", None),
        getattr(item, "connection_name", None) or "none (native)",
    )


def connection_cells(item):
    # Only the name and the type. Never print the address, the credentials or the metadata.
    return (item.name, getattr(item.type, "value", item.type))


with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=require_env(ENDPOINT_VARIABLE), credential=credential) as project,
):
    for title, listing, cells in (
        ("Deployments (name | model | version | deployment type | connection)", project.deployments.list, deployment_cells),
        ("Connections (name | type)", project.connections.list, connection_cells),
    ):
        print(title)
        try:
            rows = list(islice(listing(), MAX_ROWS + 1))
            for item in rows[:MAX_ROWS]:
                print("  " + show(cells(item)))
            if len(rows) > MAX_ROWS:
                print(f"  ... only the first {MAX_ROWS} are shown")
        except Exception as error:
            print("  could not list: " + explain_failure(error))
```

Co robi skrypt, mówiąc wprost: loguje się przy użyciu `DefaultAzureCredential` (Twojej `az login` sesji), otwiera projekt i wysyła dwa **odczytu** żądania, jedno dotyczące wdrożeń, a drugie połączeń. Każda lista znajduje się we własnym `try`, więc jeśli odczyt jednej listy jest niedozwolony, nadal zobaczysz drugą. Skrypt wyświetla nazwy i typy połączeń oraz *niczego więcej na ich temat*: adres, dane logowania i metadane połączenia mogą zawierać tajemnice, a skrypt nigdy nie prosi usługi o dane logowania.

Uruchomiliśmy ten skrypt raz w prawdziwym projekcie. Wysłał dwa `GET` żądania i wyświetlił obie listy. Testy offline uruchamiają go również wobec fałszywej usługi i sprawdzają, czy wysyła tylko `GET` żądania i nigdy nie wyświetla żadnej tajemnicy.

### B2. Uruchomienie

```powershell
python list_models.py
```

Poniższe dane wyjściowe pochodzą z testowej, offline'owej atrapowej usługi w `tests/`. Nazwy zostały wymyślone na potrzeby testu i nie pochodzą z prawdziwego projektu. Podczas naszego testu na żywo prawdziwa lista miała te same kolumny: jedno natywne wdrożenie wraz z jego modelem, wersją i `GlobalStandard` typem oraz pusta lista połączeń.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Interpretacja wyników

* **nazwa** to wartość, którą Twój kod umieszcza w `FOUNDRY_MODEL_DEPLOYMENT` w przypadku natywnego wdrożenia.
* **model** i **wersja** to wartości, które projekt przypisuje do tej nazwy. `not reported` oznacza, że projekt nie podał tej informacji, co nie oznacza tego samego, co „brak”.
* **typ wdrożenia** określa sposób hostowania i rozliczania wdrożenia. `Standard` i `GlobalStandard` to przykłady.
* **połączenie** ma wartość `none (native)` w przypadku natywnego wdrożenia. Nazwa oznacza, że wdrożenie jest dostępne za pośrednictwem tego połączenia.
* **Połączenia** zawierają tylko nazwę i typ. Lista nie pokazuje, jakie modele udostępnia dane połączenie. Zapytaj prowadzącego albo otwórz **Modele > Połączenia** w portalu.

Dwa wyniki są prawidłowe i nie oznaczają błędu:

* `could not list: Sign-in or permission problem ...` oznacza, że Twoja rola może nie mieć uprawnień do odczytu tej listy. Wpisz „brak uprawnień” w poniższej tabeli i przejdź dalej. (Podczas naszego testu na żywo obie listy działały, ale konto miało szersze uprawnienia niż Foundry User, dlatego NIE ZWERYFIKOWANO, które role mogą wyświetlać wdrożenia lub połączenia.)
* Pusta lista połączeń oznacza, że projekt nie ma żadnych połączeń.

Każdy błąd usługi objaśniany przez te skrypty kończy się zdaniem `No other model, connection or endpoint was tried.` Niektóre z tych komunikatów wspominają o `FOUNDRY_MODEL_DEPLOYMENT`, z którego ten skrypt nie korzysta. W tym przypadku zignoruj tę część.

### B4. Uzupełnij tabelę i odpowiedz na pytania

Skopiuj tę tabelę i wypełnij jeden wiersz dla każdego widocznego wdrożenia:

| Nazwa | Natywne czy połączone? | Co wpisałbym w `FOUNDRY_MODEL_DEPLOYMENT` | Kto jest właścicielem modelu? |
|---|---|---|---|
| | | | |

Następnie odpowiedz własnymi słowami:

1. Które wdrożenia są natywne i skąd to wiesz?
2. Czy nazwa któregokolwiek wdrożenia wskazuje połączenie? Co mówi to o miejscu uruchomienia jego modelu?
3. Jaki dokładnie ciąg znaków ustawiłbyś dla każdej z tych dwóch ścieżek w `FOUNDRY_MODEL_DEPLOYMENT`, i skąd wziąłbyś poszczególne części?
4. Kto jest właścicielem modelu dostępnego za pośrednictwem połączenia? Podaj dwie rzeczy, które ten właściciel mógłby zrobić, a których nie zauważyłbyś po swojej stronie.

### B5. Przewiduj, nie uruchamiaj

Ustawiasz `FOUNDRY_MODEL_DEPLOYMENT` na odwołanie do połączenia, a następnie uruchamiasz `01_first_response.py`. Co skrypt wyświetla *zanim* wyśle prompt? Którego żądania **nie** wysyła? Co się stanie, jeśli usługa odrzuci odwołanie? Zapisz swoją prognozę, a potem sprawdź ją z kluczem odpowiedzi.

### Klucz odpowiedzi dla prowadzących

| Pytanie | Odpowiedź |
|---|---|
| B4.1 | Wiersze, w których kolumna połączenia zawiera `none (native)` |
| B4.2 | Nazwa połączenia oznacza, że wdrożenie jest dostępne za jego pośrednictwem, a więc model działa w miejscu docelowym, a nie w Twoim zasobie. Pusty wynik niczego nie dowodzi: nie zweryfikowaliśmy, czy usługa wyświetla w ten sposób modele dostępne przez połączenia |
| B4.3 | Natywne: `<your-deployment-name>`. Połączenie: `<connection-name>/<model-name>`. Nazwa modelu lub alias bramy pochodzi od prowadzącego albo z sekcji **Modele > Połączenia** w portalu, ponieważ lista go nie pokazuje |
| B4.4 | Właściciel miejsca docelowego. Może usunąć wdrożenie, zmienić klucz, cofnąć dostęp projektu, przypisać alias do innego modelu albo wycofać model. Odrzucone żądanie powoduje wyświetlenie błędu, ale nie widać, że alias po cichu wskazuje inny model — dlatego punkt A3 wymaga uzyskania informacji o modelu zaplecza na piśmie |
| B5 | Wyświetla notatkę „`FOUNDRY_MODEL_DEPLOYMENT` wygląda na połączenie projektu ('<connection-name>/<model-name>'), a nie nazwę wdrożenia, więc ten skrypt go nie wyszukuje...”. Wysyła **żadnego** żądania wyszukania wdrożenia. Następnie wysyła prompt, używając odwołania jako modelu. Jeśli usługa je odrzuci, skrypt wyświetla objaśniony błąd, zatrzymuje się i informuje, że nie próbowano użyć żadnego innego modelu, połączenia ani punktu końcowego. Podczas naszego testu na żywo wymyślone odwołanie zostało odrzucone z kodem HTTP 400 (nie znaleziono połączenia), co pokazuje, że usługa odczytuje część przed ukośnikiem jako nazwę połączenia. Nie testowaliśmy prawdziwego połączenia |

## Czego nie zweryfikowano w tym przewodniku

| Niezweryfikowane | Dlaczego to ważne |
|---|---|
| Czy trasa Responses w punkcie końcowym projektu akceptuje prawdziwe `<connection-name>/<model-name>` przy bezpośrednim wywołaniu (`01_first_response.py`) | nasz projekt nie miał żadnego połączenia. Wymyślone odwołanie zostało odczytane jako nazwa połączenia i odrzucone (HTTP 400), zarówno na tej trasie bezpośredniej, jak i podczas wywołania agenta (`03_prompt_agent.py`). `03_prompt_agent.py` i `04_agent_framework.py` zapisuje odwołanie w agencie — jest to udokumentowany sposób użycia |
| Czy wdrożenie dostępne za pośrednictwem połączenia podaje nazwę tego połączenia na liście | zestaw SDK ma pole `connection_name` , ale na prawdziwej liście, którą widzieliśmy, nie było żadnego połączonego wdrożenia |
| Rzeczywisty kod stanu dla usuniętego lub niedostępnego połączenia | wymyślone połączenie zwróciło HTTP 400. Skrypty bezpiecznie obsługują prawdziwe połączenie, które zostało usunięte lub jest niedostępne, ale dokładny komunikat może się różnić |
| Które role mogą wyświetlać wdrożenia i połączenia | Część B może wyświetlić `could not list` |
| Sposób rozliczania użycia połączonego modelu i obowiązujący limit | zapytaj właściciela miejsca docelowego |
| Jaką rolę miejsce docelowe musi przyznać tożsamości zarządzanej projektu | strona Learn nie podaje żadnej |

## Materiały źródłowe

* [Połączone modele dla agentów (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Kontrola dostępu oparta na rolach dla Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Harmonogram wycofywania modeli (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Którego zestawu SDK i punktu końcowego użyć (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Wróć do pliku README dodatku](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->