# Korzystanie z Microsoft Foundry w chmurze (Opcjonalny dodatek)

> **Testowano na żywo z projektem Foundry i wdrożeniem GlobalStandard gpt-5.4-mini, 2026-12-11**, wyłącznie z wdrożeniem natywnym. **Nie przetestowano na żywo:** połączeń z projektem, innych modeli, roli Foundry User jako jedynej roli, limitów HTTP 429, nieprawidłowych argumentów narzędzi ani żadnego systemu poza Windows z Pythonem 3.13 (zobacz [Co przetestowaliśmy, a czego nie](#what-we-tested-and-what-we-did-not)).
>
> **Ten dodatek wymaga subskrypcji Azure i może wiązać się z kosztami** (zobacz [Koszty](#cost)). Jeśli nie masz subskrypcji, zacznij od [Foundry Local](../X2-FoundryLocal/README.md), które uruchamia model na Twoim komputerze, bez konta.

Witamy! W większości kursu kod działa na Twoim komputerze. Ten opcjonalny dodatek pokazuje, co się zmienia, gdy model działa w **chmurze**, wewnątrz **projektu Microsoft Foundry** należącego do Ciebie lub Twojego instruktora. Wyślesz pierwsze żądanie, dowiesz się, jak modele uzyskują dostęp do projektu, utworzysz i wywołasz niewielkiego **agenta promptów**, a następnie przeprowadzisz te same 20 pytań do etykietowania dwiema ścieżkami **Microsoft Agent Framework**, aby porównać je według jednego, niezmiennego zestawu kryteriów.

Żadna z pozostałych lekcji nie zależy od tej, więc możesz ją teraz pominąć i wrócić do niej w dowolnej chwili.

| Część | Plik | Co robisz |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Sprawdź, jaki model kryje się za nazwą wdrożenia, a następnie wyślij krótki, zmyślony prompt |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Poznaj dwa sposoby, w jakie model uzyskuje dostęp do projektu, i sprawdź, co zawiera Twój projekt (tylko do odczytu) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Utwórz wersjonowanego agenta promptów pod tymczasową nazwą, wywołaj go i usuń |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Uruchom te same pytania i zastosuj te same kryteria dwiema ścieżkami Agent Framework, a następnie porównaj wyniki |
| 5 (opcjonalne) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Uruchom te same pytania z niewielką umiejętnością **agenta**, obsługującą wyłącznie tekst i sprawdź, kiedy model ją wczytuje |

## Czego się nauczysz

* Czym są projekt Foundry, punkt końcowy projektu i wdrożenie modelu
* Jak logować się za pomocą Microsoft Entra ID zamiast klucza API i jakiej roli potrzebujesz
* Jak wysłać żądanie do Responses API za pomocą pakietu Azure AI Projects SDK oraz jak sprawdzić, jaki model faktycznie kryje się za nazwą wdrożenia
* Czym różni się wdrożenie natywne od połączenia projektu z modelem w innym zasobie
* Jak utworzyć, wywołać i usunąć wersjonowanego agenta promptów
* Czym agent należący do aplikacji różni się od agenta zarządzanego przez usługę, przy użyciu tego samego zadania i tych samych kryteriów
* Jak oceniać odpowiedzi według stałych kryteriów, podawać mianownik i ręcznie sprawdzić jeden błąd
* Czym jest umiejętność agenta, jak dociera do modelu krok po kroku i jak ją sprawdzić, zanim jej zaufasz (opcjonalna część 5)
* Ile mogą kosztować pierwsze żądanie, uruchomienie agenta i cała lekcja, zanim je wykonasz

## Czym jest Microsoft Foundry?

**Microsoft Foundry** to platforma chmurowa firmy Microsoft do tworzenia aplikacji i agentów AI. Pracę organizujesz w **projekcie**. Projekt zawiera Twoje **wdrożenia modeli**, agentów oraz połączenia z innymi zasobami i ma jeden adres internetowy — **punkt końcowy projektu**. Twój kod loguje się za pomocą **Microsoft Entra ID**, usługi logowania, która chroni Twoje konto Azure. Usługa określa, co może robić Twoje konto, na podstawie przypisanej mu **roli**.

Kilka pojęć używanych w tym dodatku:

| Pojęcie | Znaczenie w tym miejscu |
|---|---|
| Projekt Foundry | obszar roboczy w Twojej subskrypcji Azure, zawierający wdrożenia, agentów i połączenia |
| punkt końcowy projektu | adres internetowy projektu w postaci `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Nie jest tajny, ale nie publikuj go publicznie |
| wdrożenie modelu | nazwana kopia modelu, którą może wywołać Twój projekt. Osoba tworząca wdrożenie wybiera jego nazwę, więc nazwa wdrożenia to pseudonim, a nie dowód tego, jaki model za nią stoi |
| Responses API | format żądania używany przez skrypty do wysyłania promptu i odbierania odpowiedzi. W punkcie końcowym projektu jest zgodny z OpenAI Responses API |
| Microsoft Entra ID | usługa logowania firmy Microsoft. Logujesz się raz za pomocą `az login`, a skrypty ponownie wykorzystują to logowanie. Nie jest używany żaden klucz API |
| rola | zestaw uprawnień na platformie Azure. Rola o najmniejszych uprawnieniach wymagana w tym dodatku to **Foundry User** (zobacz [Wymagana rola](#the-role-you-need-foundry-user)) |
| token | krótki fragment tekstu, mniej więcej krótkie słowo lub jego część. Modele odczytują i zapisują tokeny, a usługa zazwyczaj nalicza opłaty za token |
| agent promptów | model, instrukcje i opcjonalne narzędzia zapisane w projekcie pod nazwą i numerem wersji |
| narzędzie | zwykła funkcja, której model może *zażądać* uruchomienia przez Twój kod. Tutaj jest to wyszukiwanie lekcji kursu wyłącznie do odczytu |
| Microsoft Agent Framework | biblioteka open source firmy Microsoft do tworzenia agentów w Pythonie i .NET. W tym dodatku używany jest jej pakiet dla Pythona |

Nazwa Foundry zmieniała się z czasem. Na starszych stronach i zrzutach ekranu może widnieć nazwa *Azure AI Foundry* lub *Azure AI Studio*, a nazwy ról również zostały zmienione. Portal Foundry ma przełącznik **New Foundry** . Upewnij się, że jest włączony, ponieważ poniższe instrukcje odnoszą się do nowego portalu.

## Foundry Local czy hostowany projekt Foundry?

W obu rozwiązaniach pojawia się słowo *Foundry*, , ale oznaczają one różne rzeczy. Foundry Local uruchamia model na Twoim komputerze. Hostowany projekt Foundry uruchamia go w chmurze.

| | Foundry Local ([drugi dodatek](../X2-FoundryLocal/README.md)) | Hostowany projekt Foundry (ten dodatek) |
|---|---|---|
| Gdzie działa model | na Twoim komputerze | w chmurze, w regionie Azure, w którym znajduje się wdrożenie |
| Czego potrzebujesz | bez konta, klucza ani opłat | subskrypcji Azure, projektu Foundry, wdrożenia modelu i przypisanej roli |
| Koszt | brak opłat za usługę. Wykorzystywane są procesor i dysk Twojego komputera | zazwyczaj naliczane są opłaty za token, więc każde uruchomienie coś kosztuje |
| Logowanie | brak | Microsoft Entra ID (`az login`) |
| Który model | wybrany i pobrany przez Ciebie | ten, który kryje się za nazwą wdrożenia. Sama nazwa nie identyfikuje modelu, dlatego skrypt 01 odczytuje go z powrotem |
| Dokąd trafia tekst | prompty i odpowiedzi są przetwarzane na Twoim komputerze | Twoje prompty są wysyłane do usługi. Używaj wyłącznie zmyślonych danych lub danych, na których użycie uzyskano zgodę |
| Kto zapewnia dostępność modelu | Ty — jako plik na swoim dysku | usługa i właściciel wdrożenia. Modele są wycofywane zgodnie z opublikowanym harmonogramem |
| Co może pójść nie tak | duże pobieranie, wolny komputer | problemy z logowaniem lub rolą, limity przydziału (HTTP 429), brakujące lub wycofane wdrożenie, nieoczekiwany rachunek |
| Dobre rozwiązanie do | nauki bez konta | wspólnego projektu klasowego, agentów przechowywanych przez usługę oraz ćwiczenia nawyków potrzebnych w prawdziwych projektach |

Jeśli dopiero zaczynasz poznawać te zagadnienia, najpierw zrób dodatek [Foundry Local](../X2-FoundryLocal/README.md) . To pierwszy szczebel: nie wymaga subskrypcji i uczy zasad oceniania, które są ponownie wykorzystywane w tym dodatku.

Hostowany model można też wywołać bezpośrednio przez adres zasobu Azure, w którym się znajduje, bez użycia projektu. Ta ścieżka nie udostępnia agentów, ewaluacji ani narzędzi platformy Foundry, dlatego ten dodatek z niej nie korzysta; nie została też przez nas przetestowana.

## Kto za co odpowiada?

Skrypt 01 przedstawia najprostszy przypadek: kod wysyła prompt bezpośrednio do wdrożenia w projekcie, a poza odpowiedzią nic nie jest zapisywane (zobacz [Koszty](#cost)). Skrypty 03 i 04 dodają *agentów*, a słowo *agent* może oznaczać dwie różne rzeczy. Przed uruchomieniem skryptu 04 przeczytaj tę tabelę:

| | Ścieżka 1: agent należący do aplikacji (`Agent` + `FoundryChatClient`) | Ścieżka 2: agent zarządzany przez usługę (`FoundryAgent`) |
|---|---|---|
| Co to jest | obiekt `Agent` działający w procesie Pythona i wywołujący Twoje wdrożenie | klient agenta przechowywanego w projekcie i powiązanego z nazwą oraz numerem wersji |
| Kto odpowiada za instrukcje i kryteria | Twój skrypt | zapisana wersja agenta (skrypt 04 tworzy tymczasowego agenta na podstawie tego samego tekstu) |
| Kto deklaruje narzędzie | Twój skrypt | zapisana wersja agenta |
| Kto uruchamia funkcję | Twój skrypt | Twój skrypt. Usługa nigdy nie uruchamia `lookup_lesson`jej; prosi Twój kod o jej uruchomienie |
| Który model | wdrożenie nazwane w `FOUNDRY_MODEL_DEPLOYMENT` | ustawieniu modelu (lub połączeniu) zapisanym w wersji agenta. Agent Framework nie przyjmuje ustawienia modelu dla tej ścieżki |
| Co jest przechowywane w projekcie | odpowiedzi, domyślnie przechowywane przez 30 dni | agent i jego wersje oraz odpowiedzi |
| Co trzeba posprzątać | niczego utworzonego ręcznie | tymczasowego agenta. Skrypty usuwają go w bloku `finally` try |
| Za co płacisz | tokeny modelu | tokeny modelu (uruchomienie agenta jest rozliczane za wywołania modelu oraz wszelkie narzędzia; ten dodatek nie korzysta z narzędzi po stronie usługi) |

* **Każde pytanie zaczyna się od nowa** w obu ścieżkach. W obrębie jednego pytania żądanie uzupełniające po wywołaniu narzędzia odwołuje się do poprzedniej odpowiedzi za pomocą jej identyfikatora: obie ścieżki wysyłają `previous_response_id` w tym żądaniu uzupełniającym. Nasz test na żywo potwierdził, że rzeczywista usługa akceptuje takie żądanie uzupełniające w skrypcie 03 i w obu ścieżkach skryptu 04.
* Agent `Agent` działający w procesie Pythona **nie jest** agentem hostowanym w Foundry. Wdrażanie hostowanego agenta i tworzenie systemów złożonych z wielu agentów wykraczają poza zakres tego dodatku.
* Skrypty nie korzystają ze starszego interfejsu Assistants API (wątków i uruchomień) ani żadnej funkcji dostępnej wyłącznie w wersji zapoznawczej.

## Zanim zaczniesz

W ramach zajęć instruktor zazwyczaj przygotowuje projekt, wdrożenie i rolę. Jeśli pracujesz samodzielnie, [przewodnik Szybki start firmy Microsoft dotyczący konfigurowania zasobów Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) opisuje, jak to zrobić.

| Czego potrzebujesz | Szczegóły |
|---|---|
| Subskrypcja Azure | Twoja, szkoły lub instruktora. Ten dodatek może wiązać się z kosztami, dlatego najpierw przeczytaj sekcję [Koszty](#cost) kosztów |
| Projekt Foundry | utworzony w portalu Foundry pod adresem [ai.azure.com](https://ai.azure.com) z włączonym przełącznikiem **New Foundry** . Potrzebujesz punktu końcowego projektu |
| Wdrożenie modelu w tym projekcie | wdrożenie modelu obsługującego Responses API i wywoływanie narzędzi w regionie, w którym masz dostępny przydział. Ten dodatek nie zaleca konkretnego modelu: zapytaj instruktora, którego wdrożenia użyć. Wdrożenie powinno pozostać dostępne przez co najmniej sześć miesięcy po zajęciach, dlatego sprawdź datę jego wycofania |
| Logowanie Microsoft Entra | interfejs wiersza poleceń Azure CLI, zalogowany za pomocą `az login` ([zainstaluj go](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Rola | **Foundry User** w projekcie lub zasobie Foundry (zobacz poniżej) |
| Python | w wersjach od 3.11 do 3.14. Poza tym zakresem skrypty zatrzymują się i wyświetlają komunikat. Nasz test na żywo przeprowadzono w systemie Windows z Pythonem 3.13.14. Nasze testy offline przechodzą w systemie Windows z Pythonem 3.11, 3.12, 3.13 i 3.14 |
| Miejsce na dysku | około 110 MB na pakiety Pythona |
| Czas | zmierzony raz w systemie Windows, więc nie jest gwarantowany: skrypt 01 działał około 10 sekund, a skrypt 03 około 24 (z czego około 11 sekund zajęło utworzenie agenta), skrypt 04 z `--limit 5` około 36 sekund, a cały skrypt 04 około 78 sekund. Logowanie może wydłużyć czas o około sekundę, gdy biblioteka logowania wypróbowuje inne źródła poświadczeń, zanim użyje Twojej `az login` sesji. Pierwsze uruchomienie każdego skryptu może trwać dłużej, ponieważ Python wczytuje duże pakiety (od 30 do 60 sekund w niektórych naszych testach offline na obciążonym komputerze z systemem Windows) |

Jeśli nie skonfigurowałeś jeszcze Pythona na potrzeby kursu, zacznij od [Jak uruchamiać kod](../../0-course-setup/how-to-run.md).

### Wymagana rola: Foundry User

**Foundry User** to rola o najmniejszych uprawnieniach, którą Microsoft Learn zaleca osobom tworzącym i testującym agentów oraz korzystającym z wdrożonych modeli. Poproś o nią, a nie o rolę Owner lub Contributor. **Nie zweryfikowaliśmy, czy sama rola Foundry User wystarczy (NIEZWERYFIKOWANE):** konto użyte w naszym teście na żywo miało też szersze role, więc test nie pokazuje, co można zrobić, mając wyłącznie rolę Foundry User.

* **Nazwa:** Rola Foundry User nosiła wcześniej nazwę **Azure AI User** do czasu zmiany nazw ról Foundry przez Microsoft. Uprawnienia nie uległy zmianie. Starsze strony i niektóre miejsca w portalu mogą nadal wyświetlać starą nazwę, ponieważ zmiana jest stopniowo wdrażana.
* **Zakres:** strona ról firmy Microsoft zaleca przypisanie jej do **zasobu Foundry**, a omówienie SDK mówi, że do **projektu Foundry**. Poproś o tę rolę w projekcie, a jeśli logowanie lub wywołania nadal nie działają, poproś o nią w zasobie. Nie sprawdziliśmy, który zakres wystarcza dla każdego wywołania w tym dodatku.
* **Czego ta rola nie umożliwia:** tworzenia projektów ani kont, zarządzania wdrożeniami modeli ani publikowania agentów. Ten dodatek nie wymaga żadnej z tych czynności.
* **Zapytania tylko do odczytu:** skrypty 01 i 04 odczytują szczegóły wdrożenia, a część 2 wyświetla wdrożenia i połączenia. Te zapytania działały podczas naszego testu na żywo, ale konto miało szersze role, więc nie sprawdziliśmy, czy sama rola Foundry User umożliwia ich odczyt. Jeśli zapytanie zostanie odrzucone, skrypt informuje, że tożsamość modelu jest `UNVERIFIED` i kontynuuje pracę z nazwanym wdrożeniem. Nigdy nie przełącza się na inne.
* **Kto ją przypisuje:** właściciel projektu lub zasobu. W portalu Foundry właściciel otwiera **Zarządzaj**, następnie **Szczegóły projektu**, następnie **Użytkownicy**, następnie **Dodaj użytkownika**.
* **W skryptach:** Microsoft Learn zaleca używanie identyfikatora definicji roli zamiast jej nazwy na czas wdrażania zmiany nazwy. Ten dodatek nie przypisuje ról w kodzie, więc nie potrzebuje żadnego z nich.

Skrypty nigdy nie używają klucza API. Klucze pomijają sprawdzanie ról, dlatego używamy wyłącznie identyfikatora Microsoft Entra. Szczegóły znajdziesz na [stronie ról](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) .

### Region i limity przydziału

Wdrożenie znajduje się w jednym regionie platformy Azure, a nie każdy model jest oferowany w każdym regionie. Każde wdrożenie korzysta z **limitu przydziału**: limitu ustawianego dla każdej subskrypcji, regionu i modelu, mierzonego w tokenach na minutę. Jeśli wielu kursantów korzysta z jednego wdrożenia albo uruchomisz skrypt 04 kilka razy z rzędu, usługa może odpowiedzieć kodem **HTTP 429** (zbyt wiele żądań). Skrypt wyświetli wtedy komunikat „Ograniczenie szybkości lub limit przydziału (HTTP 429)”. Odczekaj minutę i uruchom go ponownie albo poproś instruktora o zwiększenie limitu przydziału. Aby wykonać mniejszy przebieg, użyj `python 04_agent_framework.py --limit 5`. Wyświetlanie limitu przydziału może wymagać innej roli, więc poproś instruktora.

Więcej informacji znajdziesz na stronach firmy Microsoft dotyczących [limitów przydziału](https://learn.microsoft.com/azure/foundry/how-to/quota) i [dostępności w regionach](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Koszt

> **Uruchamianie tych skryptów nie jest bezpłatne.** Podczas jednego testu na żywo zmierzyliśmy liczbę żądań i tokenów, ale nie podajemy cen i nie potrafimy określić kosztu w pieniądzach. Skorzystaj z tej sekcji, aby oszacować koszt przed uruchomieniem czegokolwiek.

* W przypadku standardowych typów wdrożeń opłaty naliczane są **za token**: za tokeny w monicie oraz w odpowiedzi. W przypadku wdrożenia typu *z aprowizowaną* przepustowością opłata jest naliczana za zarezerwowaną pojemność w każdej godzinie, niezależnie od tego, czy obsługuje ona żądania. Skrypt 01 wyświetla typ wdrożenia.
* Uruchomienie agenta jest rozliczane za jego wywołania modelu oraz wszelkie narzędzia uruchamiane przez usługę. Ten dodatek nie używa żadnych narzędzi po stronie usługi.
* Nie podajemy cen, ponieważ zależą one od modelu, regionu i typu wdrożenia. Skorzystaj z [przewodnika po szacowaniu kosztów](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) i własnego cennika.

| Skrypt | Wysyłane żądania (co najmniej) | W tym wywołania modelu (co najmniej) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| lista w części 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (wszystkie 20 pytań) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (wszystkie 20 pytań) | 41 | 40 |

*Żądania* obejmują zapytania tylko do odczytu oraz wywołania tworzenia i usuwania agenta. *Wywołania modelu* to żądania Responses, które wykorzystują tokeny. Podane liczby to **wartości minimalne**: zakładające, że model wywołuje narzędzie raz w przypadku pytania o narzędzie i nigdy w przypadku pytania kategoryzacyjnego. Jeśli wywoła narzędzie częściej, skrypt wyśle więcej żądań, do ustalonego limitu. Podczas naszego testu na żywo pełne uruchomienie skryptu 04 wysłało 49 żądań, z których 45 stanowiły wywołania modelu, ponieważ w trasie 2 model wywołał narzędzie przy jednym pytaniu kategoryzacyjnym. W przypadku skryptu 05 minimum to jedno zapytanie dotyczące wdrożenia oraz jedno wywołanie modelu na pytanie w każdym z dwóch przebiegów. Za każdym razem, gdy model ładuje umiejętność lub odczytuje jeden z jej plików, przebieg B wysyła jedno dodatkowe wywołanie modelu (do 3 dodatkowych na pytanie), a każde z tych wywołań ponownie przesyła tekst umiejętności, więc liczba tokenów wejściowych rośnie. Podczas naszego jednego testu na żywo skrypt `--limit 5` wykonał 13 wywołań modelu (5 w przebiegu A i 8 w przebiegu B), a przebieg B odczytał 6706 tokenów wejściowych, w porównaniu z 624 w przebiegu A.

Pełne uruchomienie skryptu 04 zużywa około 10 000–15 000 tokenów. To przybliżony szacunek oparty na długości monitów. Podczas naszego jednego testu na żywo zmierzono około 12 400 tokenów dla obu tras łącznie. Po zakończeniu skrypt 04 wyświetla rzeczywiste wartości.

* Dane o kosztach mogą pojawić się w usłudze Azure po 8–24 godzinach. Budżet w usłudze Azure Cost Management wysyła alerty, ale nie zatrzymuje wydatków. Zobacz [Zarządzanie kosztami](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Usuń zasoby, których już nie potrzebujesz (zobacz [krok 9](#step-9-clean-up)).

## Kroki

Wszystkie polecenia uruchamiaj z tego folderu (`lessons/X-Extras/X3-Foundry`), w tym samym oknie terminala.

### Krok 1. Utwórz środowisko wirtualne i zainstaluj pakiety

A **środowisko wirtualne** to prywatny folder pakietów Pythona. Korzystanie z niego oddziela te pakiety od `ai4beg` środowiska kursu.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS lub Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` zawiera dokładnie te wersje, które przetestowaliśmy. Dostępne są nowsze wersje, których nie testowaliśmy. Jeśli przeprowadzisz aktualizację, najpierw uruchom testy offline (zobacz [Uruchamianie testów offline](#run-the-offline-tests)).

### Krok 2. Zaloguj się

```text
az login
```

Otworzy się okno przeglądarki. Wybierz konto z przypisaną rolą **Foundry User** Jeśli należysz do kilku dzierżaw (organizacji), dodaj `--tenant <your-tenant-id>` , aby wybrać właściwą.

Skrypty korzystają z `DefaultAzureCredential`, która wyszukuje metodę logowania na komputerze, w tym Twoją `az login` . Próbuje użyć kilku źródeł w określonej kolejności, zaczynając od `AZURE_` zmiennych środowiskowych. Jeśli ustawisz takie zmienne do innych zadań, może zalogować Cię jako tę inną tożsamość. Jeśli błąd uprawnień Cię zaskoczy, usuń te zmienne z tego terminala i uruchom `az account show` , aby sprawdzić, które konto `az login` jest używane.

### Krok 3. Ustaw dwie zmienne środowiskowe

Zmienna **środowiskowa** to nazwana wartość, którą terminal przekazuje uruchamianym z niego programom. Skrypty odczytują ustawienia z tych dwóch zmiennych:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS lub Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Zastąp każdy symbol zastępczy, włącznie z nawiasami ostrymi.

* **`FOUNDRY_PROJECT_ENDPOINT`:** Otwórz [ai.azure.com](https://ai.azure.com) z włączonym przełącznikiem **New Foundry** , wybierz projekt i skopiuj punkt końcowy projektu ze strony powitalnej projektu. Niektóre strony nazywają ją *Strona główna* lub *Przegląd*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** Nazwa *wdrożenia* , a nie nazwa modelu. Poszukaj jej w sekcji **Tworzenie**, następnie **Modele** (na niektórych stronach: **Tworzenie**, następnie **Wdrożenia**). Nazwy menu się zmieniają, więc jeśli nie możesz jej znaleźć, poproś instruktora.

To jedyne dwa ustawienia odczytywane przez skrypty. Biblioteka logowania odczytuje również własne `AZURE_` zmienne (zobacz krok 2). Skrypty nie odczytują pliku `.env` , a żadne z tych ustawień nie ma wartości domyślnej. To celowe: skrypt nigdy nie może użyć modelu, którego nie wybrano. Jeśli brakuje ustawienia, skrypt zatrzyma się i wyświetli odpowiedni komunikat. Nie umieszczaj kluczy w tych zmiennych ani ich nie zatwierdzaj. Musisz ustawić je ponownie w każdym nowym oknie terminala.

### Krok 4. Wyślij pierwszą odpowiedź

```text
python 01_first_response.py
```

Skrypt wykonuje dwie czynności:

1. Wyszukuje **wdrożenie** i wyświetla informacje o modelu powiązanym z jego nazwą według danych projektu: wydawcę, model, jego wersję, typ wdrożenia i możliwości. Nazwa wdrożenia to tylko przydomek, dlatego przeczytaj ten raport, zanim zaufasz odpowiedzi. Raport nie pokazuje chmury, regionu ani zasad uaktualniania: sprawdź je w portalu, a także sprawdź (w trybie tylko do odczytu) datę wycofania modelu [It sends one short, made-up prompt](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Wysyła jeden krótki, fikcyjny monit („Wyjaśnij w jednym zdaniu, czym jest perceptron”.) z użyciem `responses.create`, a następnie wyświetla odpowiedź, nazwę podaną przez usługę w `Model:` wierszu (podczas naszego testu na żywo była to nazwa wdrożenia, dlatego przeczytaj powyższy raport wdrożenia, aby poznać rzeczywisty model), opóźnienie i liczbę tokenów. Opóźnienie obejmuje pierwsze logowanie.

Koszt: 2 żądania, 1 wywołanie modelu. Jeśli zapytanie zostanie odrzucone, skrypt informuje, że tożsamość modelu jest **NIEZWERYFIKOWANA** i wysyła monit do nazwanego wdrożenia. Nigdy nie próbuje użyć innego wdrożenia.

### Krok 5. Zapoznaj się z połączeniami modelu (opcjonalnie)

Otwórz [`02_model_connections.md`](02_model_connections.md). Część A to przewodnik dla instruktora konfigurującego połączenie. Część B to ćwiczenie tylko do odczytu dla kursantów: skopiuj krótki skrypt do `list_models.py` i uruchom go, aby wyświetlić wdrożenia i połączenia projektu (wyłącznie nazwy, modele i typy, nigdy adresy ani klucze).

```text
python list_models.py
```

Koszt: 2 żądania, brak wywołań modelu.

### Krok 6. Utwórz agenta monitowego, wywołaj go i usuń

```text
python 03_prompt_agent.py
```

Skrypt tworzy agenta monitowego o unikatowej, tymczasowej nazwie (`ai4beg-disposable-` z 12 losowymi znakami na końcu), odczytuje ponownie zapisaną wersję, aby pokazać, którego modelu (lub połączenia) używa, zadaje mu jedno pytanie kategoryzacyjne i jedno pytanie dotyczące narzędzia, a następnie usuwa agenta w bloku `finally` finally, dzięki czemu czyszczenie jest wykonywane nawet w przypadku błędu. Koszt: 6 żądań, 3 wywołania modelu. Utworzenie agenta trwało około 11 sekund podczas naszego testu na żywo, więc nie zatrzymuj skryptu w trakcie oczekiwania.

### Krok 7. Porównaj dwie trasy Agent Framework

Najpierw wykonaj krótki przebieg, a następnie pełny:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` zadaje tylko pierwsze N z 20 pytań. Obie trasy otrzymują te same pytania, instrukcje i funkcję oceniającą, więc różnica wynika z tego, kto jest właścicielem agenta (zobacz [Kto jest właścicielem czego?](#who-owns-what)). Trasa 2 tworzy jednego tymczasowego agenta przypisanego do określonej nazwy i wersji, a na końcu go usuwa. Jeśli wskazany model lub połączenie jest niedostępne albo wystąpi jakikolwiek inny błąd, skrypt zatrzymuje się i wyświetla jasny komunikat. Nie przełącza się na inny model.

Skrypt sprawdza również ścieżkę narzędzia. Narzędzie `lookup_lesson`, przyjmuje wyłącznie ciąg znaków o długości od 1 do 60 znaków, a argumenty, które nie spełniają tego warunku, nigdy nie są przekazywane do funkcji.

### Krok 8. Zadaj te same pytania z umiejętnością agenta i bez niej (opcjonalnie)

```text
python 05_agent_skill.py --limit 5
```

Umiejętność **agenta** to folder zawierający plik o nazwie `SKILL.md`: krótki opis u góry i instrukcje poniżej. Format ten jest otwartą specyfikacją (specyfikacja Agent Skills, do której link znajduje się na stronie Agent Framework w sekcji [Materiały referencyjne](#references)), a Microsoft Agent Framework odczytuje takie foldery z dysku lokalnego. Umiejętność w tym folderze to plik [`skills/support-triage/`](skills/support-triage/SKILL.md): zwykły tekst zawierający wskazówki dotyczące rozstrzygania remisów dla pięciu etykiet. Skrypt wyświetla każdy krok:

1. **Discover.** Kod odczytuje folder. Model otrzymuje tylko nazwę i opis umiejętności.
2. **Load.** Gdy pytanie pasuje, model prosi o umiejętność, podając jej nazwę (narzędzia `load_skill` tool). Twój kod zwraca tekst `SKILL.md`. Twój kod uruchamia narzędzie, a nie usługa.
3. **Read more.** Model może poprosić o jeden dodatkowy plik z folderu (narzędzia `read_skill_resource` tool).

Przebieg A korzysta wyłącznie z rubryki oceniania kursu. Przebieg B korzysta z tej samej rubryki, tych samych pytań i tej samej funkcji oceniającej, a także z umiejętności. Skrypt wyświetla oba wyniki wraz z ich mianownikami, liczbę pytań, przy których model załadował umiejętność, oraz dodatkowe żądania i tokeny związane z jej użyciem. Model może nigdy nie załadować umiejętności; jeśli tak się stanie, skrypt o tym informuje. **Jeden przebieg obejmujący 5 lub 20 pytań nie wystarczy, by stwierdzić, że umiejętność jest pomocna**, a umiejętność zwiększa liczbę tokenów i żądań.

**W projekcie nic nie jest przechowywane.** Trasa 1 należy do aplikacji, więc skill działa w procesie Pythona, a skrypt nie tworzy w projekcie agenta, skilla ani żadnego innego obiektu. Nie ma nic do usunięcia. Ten dodatek nie korzysta z funkcji skills po stronie usługi Foundry, którą Microsoft Learn opisuje jako wersję zapoznawczą; obsługa skills używana tutaj znajduje się w stabilnym `agent-framework-core` pakiecie `requirements.txt` i nie wprowadziła żadnych zmian.

Skrypt przeprowadza poniższy przegląd offline na folderze przed wysłaniem jakiegokolwiek żądania i zatrzymuje działanie, jeśli skill go nie przejdzie.

#### Sprawdź skill przed użyciem

Skill to tekst, za którym będzie podążał model, potraktuj go więc jak pobrany kod. Korzystaj tylko ze skills z zaufanych źródeł i przeczytaj każdy plik. Dokumentacja Agent Framework zawiera tę samą radę. Poniższa lista kontrolna `skill_review.py` jest stosowana automatycznie:

* Nazwa folderu jest taka sama jak `name` w `SKILL.md` (małe litery, cyfry i pojedyncze łączniki, maksymalnie 64 znaki), a `description` jest obecny i ma maksymalnie 1024 znaki.
* Dozwolone są wyłącznie pola określone w specyfikacji Agent Skills. `allowed-tools`, która wstępnie zatwierdza narzędzia, jest odrzucana.
* Wyłącznie pliki `.md` i `.txt` , maksymalnie 10 plików, po 8000 bajtów każdy i łącznie 20 000 bajtów. Bez skryptów, ukrytych plików, linków ani nietypowych bajtów.
* Bez adresów internetowych i bloków kodu. Skill zawierający wyłącznie tekst nie ma żadnego z nich.
* Bez sformułowań próbujących przejąć kontrolę nad aplikacją, takich jak „zignoruj poprzednie instrukcje” lub „ujawnij swoje instrukcje”.
* Każdy plik, którego `SKILL.md` nazwa istnieje.

Następnie **samodzielnie** przeczytaj tekst: czy zawiera wyłącznie to, co zapowiada jego opis? Czy prosi model o wykonanie, ukrycie lub wysłanie czegokolwiek? Skrypt nie jest w stanie tego ocenić. Skrypt wyłącza monity o potwierdzenie dla dwóch narzędzi skills działających tylko do odczytu; jest to dopuszczalne wyłącznie w przypadku folderu, który przeszedł tę kontrolę. W skillu zawierającym skrypty monity powinny być włączone, a ten dodatek nie zawiera żadnych takich skryptów.

### Krok 9: Sprzątanie

* Skrypty 03 i 04 usuwają utworzonego przez siebie agenta. Skrypt 05 nie tworzy niczego w projekcie. Mimo to otwórz listę agentów projektu w portalu Foundry, poszukaj nazw zaczynających się od `ai4beg-disposable-`i usuń wszystkie pozostałe. Jeśli nie możesz znaleźć listy, poproś instruktora o pomoc.
* Według Microsoft Learn dane odpowiedzi są domyślnie przechowywane przez 30 dni, a skrypty ich nie usuwają. Możesz [usunąć zapisaną odpowiedź, używając jej identyfikatora](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Jeśli utworzono grupę zasobów wyłącznie na potrzeby tej lekcji, poproś jej właściciela o usunięcie jej, co spowoduje usunięcie wszystkiego, co się w niej znajduje. Zrób to tylko wtedy, gdy nie ma tam niczego innego, ponieważ usunięcie grupy zasobów usuwa również zawarte w niej wdrożenia.
* Zamknij okno terminala, aby usunąć z niego zmienne środowiskowe.

## Jak odczytywać dane wyjściowe

Każdy ze skryptów 01, 03, 04 i 05 najpierw wyświetla wiersz **Zweryfikowano na żywo** jako pierwszy (mówi on, co zostało, a co nie zostało uruchomione na żywo). Następnie:

* **Raport wdrożenia** (ze skryptu 01 i początku skryptu 04) pokazuje wydawcę, model, wersję, typ wdrożenia i możliwości. Jeśli widzisz **NIEZWERYFIKOWANO**, tożsamość modelu nie została potwierdzona: sprawdź wdrożenie w portalu i zanotuj, co udało Ci się ustalić.
* **`Score: N of M correct; ...`** zawsze pokazuje również mianownik. Po nim pojawia się **macierz pomyłek** . Każdy wiersz to oczekiwana etykieta, a każda kolumna — odpowiedź modelu, więc liczba poza przekątną oznacza błąd.
* **`Review one error by hand`** wskazuje pierwszą błędną odpowiedź, którą możesz (zobaczyć w [ćwiczeniu ewaluacyjnym](#evaluation-exercise)).
* **`Usage`:** w skrypcie 03; *wywołania* zliczają żądania do modelu. W skrypcie 04 *pytania* zliczają uruchomienia agenta, w tym pytanie dotyczące narzędzia, więc jest ich o jedno więcej niż oznaczonych etykietami pytań. Tokeny obejmują każde żądanie, także dodatkowe żądanie wysłane po wywołaniu narzędzia.
* **`Tool check`** pokazuje argumenty przesłane przez model, wynik oraz ostatni wiersz z informacją `The answer contains the lesson path the tool returned: yes` lub `no`. Wartość `no` może oznaczać, że model nigdy nie wywołał narzędzia albo zignorował wynik.
* **`Side by side`** (skrypt 04) zestawia obie trasy: wynik, odpowiedzi, które nie były etykietą, średnie opóźnienie, tokeny i wiersz dotyczący narzędzia.
* W przypadku Trasy 2 Agent Framework zapisuje jedno powiadomienie, że deklaracje narzędzi nie są wysyłane wraz z żądaniem agenta. To oczekiwane: zapisana wersja już deklaruje narzędzie, a Twój kod jedynie wykonuje wywołanie.
* **Skrypt 05** wyświetla dla każdego uruchomienia wynik wraz z mianownikiem, wykorzystanie i `Model calls counted from the responses`, odczytane z odpowiedzi, a nie oszacowane. Uruchomienie B dodaje `The model loaded the skill for N of M questions` oraz wywołania narzędzia skill, takie jak `load_skill(support-triage)`. Jeśli widzisz `The model never called a skill tool`, skill nie miał wpływu na to uruchomienie. Tabela obok siebie pokazuje, ile wywołań modelu i tokenów kosztowało użycie skilla.

## Ćwiczenie ewaluacyjne

Skrypt 04 to także niewielka ewaluacja. Mierzysz, jak dobrze każda trasa przypisuje pytaniom etykiety, i ćwiczysz uczciwe przedstawianie wyników. Pytania pochodzą ze stałego zestawu 20 wymyślonych przykładów w pliku [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), po cztery dla każdej etykiety: `setup`, `notebook`, `concept`, `ethics` i `other`. To ten sam plik co w dodatku Foundry Local, więc możesz później porównać oba wyniki.

1. **Najpierw przewidź wynik.** Zanim uruchomisz skrypt 04, zapisz, na ile z 20 pytań — Twoim zdaniem — poprawnie odpowie każda trasa oraz która etykieta będzie najczęściej mylona.
2. **Uruchom skrypt.** Uruchom `python 04_agent_framework.py --limit 5`, a następnie pełne uruchomienie.
3. **Zapoznaj się z kryteriami oceny.** Wynik jest obliczany w zwykłym Pythonie, bez udziału modelu. Odpowiedź modelu jest zamieniana na małe litery, a następnie zachowywane jest tylko pierwsze słowo (składające się wyłącznie z liter), które jest porównywane z **etykietą referencyjną**, — odpowiedzią uznaną za prawidłową, zanim model zobaczył pytanie. Jeśli słowo nie jest jedną z pięciu etykiet albo odpowiedź jest pusta, jest to liczone jako `invalid`. Jeśli jest inną etykietą, odpowiedź jest błędna.
4. **Zapisz mianownik.** Podawaj wynik jako „N z 20”, nigdy jako sam procent. Jeśli użyto `--limit`, wartość N będzie mniejsza.
5. **Odczytaj macierz pomyłek.** Znajdź największą liczbę poza przekątną.
6. **Ręcznie przeanalizuj jeden błąd.** Skrypt 04 wyświetla pierwszą błędną odpowiedź dla każdej trasy, jeśli taka wystąpi. Zdecyduj, czy to *błąd modelu*, etykieta, którą można *uznać za sporną* (bo człowiek również mógłby wybrać etykietę modelu), czy też *problem z ocenianiem*. Na przykład odpowiedź „Myślę, że to pytanie dotyczące konfiguracji” zostaje oceniona jako `invalid` , ponieważ jej pierwszym słowem jest „myślę”. Model może mieć rację, ale kryteria oceny są rygorystyczne.
7. **Sprawdź opóźnienie i wykorzystanie.** Porównaj średnie opóźnienie i liczbę tokenów obu tras. Pierwsze wywołanie obejmuje logowanie, a pytanie dotyczące narzędzia wymaga dodatkowego żądania, więc ostrożnie interpretuj te liczby. Narzędzie może też odciągnąć model od zadania przypisywania etykiet: w naszym uruchomieniu na żywo jedna odpowiedź Trasy 2 została oceniona jako `invalid` ponieważ model wywołał `lookup_lesson` w odpowiedzi na pytanie wymagające przypisania etykiety i zamiast etykiety podał ścieżkę lekcji.
8. **Zapisz wyniki.** Zanotuj wynik wraz z mianownikiem, model i wersję z raportu wdrożenia, typ wdrożenia, datę oraz wszelkie zmiany wprowadzone w instrukcjach. Nie zapisuj wyniku, którego nie wyświetliło Twoje własne uruchomienie. Ten plik README celowo nie zawiera żadnych takich wyników.

Pamiętaj o dwóch ograniczeniach. Różnica jednego lub dwóch poprawnych odpowiedzi między trasami nic nie mówi o tym, która z nich jest lepsza: 20 pytań to za mało, a model może za każdym razem odpowiadać inaczej. Skrypty nie włączają też śledzenia ani ewaluacji po stronie usługi. Foundry oferuje obie te funkcje. Jeśli instruktor poprosi Cię o ich wypróbowanie, używaj wymyślonych danych lub danych, na których wykorzystanie uzyskano zgodę; najpierw usuń dane osobowe i ogranicz zakres uruchomienia. Nie używaj tutaj modelu jako oceniającego, ponieważ chcemy uzyskać wynik, który można sprawdzić ręcznie.

Ćwiczenia opcjonalne:

* Uruchom pełny skrypt dwukrotnie bez zmian. Czy wyniki się różniły? Co mówi Ci to o pojedynczym uruchomieniu?
* Zanim uruchomisz skrypt, oszacuj liczbę tokenów i koszt na podstawie tabeli [Koszt](#cost) oraz swojego cennika. Następnego dnia porównaj szacunek z danymi z usługi Azure Cost Management.
* Dodaj słowo kluczowe do lekcji w pliku `LESSONS` w `foundry_common.py`, aby `lookup_lesson` można było znaleźć interesujący Cię temat. Następnie uruchom testy offline.

## Odpowiedzialne korzystanie

* **Tekst opuszcza Twój komputer.** Monit jest wysyłany do usługi w chmurze. Wysyłaj wyłącznie wymyślone teksty lub takie, na których wykorzystanie uzyskano zgodę; nigdy nie wysyłaj sekretów ani danych osobowych. Wszystkie 20 pytań w tym przykładzie jest wymyślonych.
* **Wynik uzyskany na podstawie 20 pytań nie jest benchmarkiem.** Podawaj go wraz z mianownikiem, wersją modelu, typem wdrożenia, datą i wszelkimi zmianami wprowadzonymi w instrukcjach.
* **Sprawdzaj tekst modelu, także po wywołaniu narzędzia.** Narzędzie zwraca ścieżkę lekcji z ustalonej tabeli, ale otaczające ją zdanie nadal pochodzi od modelu.
* **Skill to tekst, za którym podąża model.** Korzystaj wyłącznie z zaufanych skills, przed użyciem przeczytaj każdy plik, a skrypty i monity o zatwierdzenie pozostaw wyłączone tylko wtedy, gdy sprawdzono, co zostanie uruchomione (zobacz [Sprawdź skill przed użyciem](#review-a-skill-before-you-use-it)). Skill nie gwarantuje poprawności odpowiedzi: może też zwiększyć liczbę tokenów, koszty i ryzyko nowych błędów.
* **Narzędzia wymagają zabezpieczeń.** `lookup_lesson` przyjmuje jeden krótki ciąg znaków, odczytuje ustaloną tabelę z pamięci i nigdy nie korzysta z plików ani sieci. Nieprawidłowe argumenty nie powodują jego uruchomienia. Udostępniaj modelowi narzędzie tylko wtedy, gdy akceptujesz wykonanie dowolnych argumentów, które model prześle.
* **Żadnych sekretów w plikach.** Skrypty korzystają z Microsoft Entra ID, a nie z kluczy. Nie umieszczaj kluczy, tokenów ani plików `.env` w systemie Git. Punkt końcowy projektu nie jest sekretem, ale nie publikuj go w publicznych zgłoszeniach.
* **Wspólne koszty i limity.** Wszyscy, którzy mogą wywołać wdrożenie, współdzielą jego limit i ponoszą związane z nim koszty. Przed uruchomieniem skryptu 04 na zajęciach poinformuj instruktora, a utworzone zasoby usuń.
* **Minimalne uprawnienia.** Korzystaj z roli Foundry User i nigdy nie udostępniaj konta właściciela.
* **Modele są wycofywane.** Wdrożenie działające dzisiaj może przestać działać w ogłoszonym terminie. Sprawdź [harmonogram wycofywania](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) zanim zaczniesz polegać na danym modelu.

Więcej informacji o odpowiedzialnym tworzeniu rozwiązań AI znajdziesz w [lekcji kursu poświęconej etyce AI](../../7-Ethics/README.md).

## Rozwiązywanie problemów

Gdy usługa zwraca błąd, skrypty celowo wyświetlają krótkie wyjaśnienie. Nigdy nie wyświetlają punktu końcowego, treści żądania ani surowego tekstu błędu, a wyjaśnienie kończy się zdaniem: „Nie wypróbowano żadnego innego modelu, połączenia ani punktu końcowego”.

| Co widzisz | Co to oznacza | Co zrobić |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (lub to samo dla `FOUNDRY_MODEL_DEPLOYMENT`) | w tym terminalu brakuje ustawienia | wykonaj [krok 3](#step-3-set-two-environment-variables) w tym samym oknie |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | środowisko wirtualne nie jest aktywne albo instalacja nie została ukończona | powtórz [krok 1](#step-1-create-a-virtual-environment-and-install-the-packages) i aktywuj środowisko w tym oknie |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | Twoja wersja Pythona wykracza poza obsługiwany zakres | utwórz środowisko wirtualne przy użyciu Pythona w wersji od 3.11 do 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 lub 403 albo nie znaleziono logowania | uruchom `az login`, poproś właściciela o sprawdzenie Twojej roli i sprawdź, czy nie pozostały zbędne `AZURE_` zmienne (krok 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | punkt końcowy lub nazwa wdrożenia jest nieprawidłowa | skopiuj ponownie oba elementy z portalu. Nazwa to nazwa wdrożenia, a nie modelu |
| `The service rejected the request (HTTP 400). ...` | wdrożenie może nie istnieć, być niedostępne lub nie obsługiwać tego wywołania. W naszym uruchomieniu na żywo taki komunikat pojawił się również dla wymyślonego `<connection-name>/<model-name>` odwołania | zapytaj instruktora i sprawdź, czy model działa z interfejsem Responses API i obsługuje narzędzia |
| `Rate or quota limit (HTTP 429). ...` | wyczerpano limit wdrożenia | odczekaj minutę i uruchom ponownie, użyj `--limit 5`albo poproś o zwiększenie limitu |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | żądanie nie otrzymało odpowiedzi | sprawdź sieć, połączenie VPN lub serwer proxy oraz punkt końcowy projektu |
| komunikat mówiący o *połączeniu* zamiast *wdrożenia* | ustawisz `FOUNDRY_MODEL_DEPLOYMENT` na połączenie projektu, którego brakuje, które jest niedostępne lub do którego nie masz uprawnień | odczyt [`02_model_connections.md`](02_model_connections.md). Skrypt zatrzymuje się i nie przechodzi na wdrożenie natywne |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | wyszukiwanie nie zwróciło użytecznej odpowiedzi. HTTP 404 oznacza, że w projekcie nie ma wdrożenia o tej nazwie. HTTP 401 lub 403 oznacza, że konto może nie mieć uprawnień do odczytu wdrożeń | skrypt działa dalej. W przypadku 404 sprawdź nazwę. W przypadku 401 lub 403 poproś o pomoc prowadzącego. W obu przypadkach sprawdź wdrożenie w portalu i zanotuj swoje ustalenia |
| `Stopped during <stage>.` | skrypt 04 wskazuje etap, na którym się zatrzymał, a następnie wyjaśnia przyczynę, jak powyżej | usuń przyczynę, a następnie uruchom ponownie |
| `The skill folder failed the offline review, so no request was sent (N problems)` | skrypt 05 wykrył problem w `skills/support-triage/`, na przykład zmienioną nazwę, łącze lub skrypt. Niczego nie wysłano do usługi | przeczytaj każdy wyświetlony problem, popraw plik lub przywróć go za pomocą `git checkout -- skills`. Nie wyłączaj kontroli |
| `The model never called a skill tool, so the skill had no effect on this run.` | model odpowiedział wyłącznie na podstawie rubryki, co jest dozwolone. Umiejętność jest oferowana, ale nie wymuszana | nic się nie zepsuło. Potraktuj wynik jako uruchomienie bez umiejętności. Spróbuj ponownie albo przeczytaj pytanie, aby sprawdzić, czy pasuje do opisu umiejętności |
| `WARNING: could not delete the disposable agent '<name>' ...` | czyszczenie nie powiodło się, więc agent może nadal istnieć | usuń go w portalu Foundry. Agenty utworzone przez to ćwiczenie dodatkowe zaczynają się od `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (skrypt 04) lub `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (skrypt 03) | model odpowiedział bez użycia narzędzia | czasami modele tak działają. Uruchom ponownie i zgłoś wynik taki, jaki jest. Model, który nigdy nie wywołuje narzędzi, nie nadaje się do tego laboratorium |
| `N answers did not end normally: ...` | usługa przedwcześnie zakończyła część odpowiedzi, więc wynik może być zaniżony | przeczytaj wyświetlony powód i spróbuj ponownie |
| Agent Framework rejestruje komunikat o deklaracjach narzędzi (Ścieżka 2) | zgodnie z oczekiwaniami — zobacz [Jak odczytywać wyniki](#how-to-read-the-output) | nie trzeba nic robić |
| PowerShell odmawia uruchomienia `Activate.ps1` | wykonywanie skryptów jest ograniczone na komputerze | uruchom Pythona bezpośrednio ze środowiska: `.venv\Scripts\python.exe 01_first_response.py` |
| powolny pierwszy start | pakiety są duże | poczekaj. W niektórych naszych uruchomieniach offline każdy start trwał od 30 do 60 sekund na obciążonym komputerze z systemem Windows. Podczas naszego uruchomienia na żywo skrypt 01 trwał łącznie około 10 sekund |

## Co przetestowaliśmy, a czego nie

| Co | Stan | Szczegóły |
|---|---|---|
| Testy offline w `tests/` | **Wykonano** | wszystkie przechodzą w systemie Windows z Pythonem 3.11, 3.12, 3.13 i 3.14: na wersji 3.13.14 w naszym środowisku laboratoryjnym, a na pozostałych w nowym środowisku wirtualnym utworzonym na podstawie `requirements.txt`. Sprawdzają kształt żądań, oceniający, zabezpieczenia narzędzi, czyszczenie i ten plik README w odniesieniu do fikcyjnej usługi. Jeden test — porównanie zbioru danych z dodatkiem Foundry Local — jest pomijany, gdy brakuje tego folderu |
| Skrypt 01, pierwsza odpowiedź | **Wykonano w całości** | jedno uruchomienie na żywo w projekcie Foundry z wdrożeniem GlobalStandard gpt-5.4-mini, 2026-12-11, z wdrożeniem natywnym: 2 żądania, 1 wywołanie modelu, około 10 sekund, status odpowiedzi `completed`. Raport wdrożenia był zgodny z wdrożeniem, a wiersz `Model:` zawierał nazwę wdrożenia |
| Lista z części 2 `02_model_connections.md` | **Wykonano w całości** | 2 żądania tylko do odczytu. Lista wdrożeń zawierała nasze wdrożenie wraz z jego modelem, wersją i typem, a lista połączeń była pusta. Konto miało szersze role niż Foundry User, więc nie dowodzi to, co może odczytać użytkownik mający wyłącznie rolę Foundry User |
| Skrypt 03, agent promptów | **Wykonano w całości** | 6 żądań, 3 wywołania modelu, około 24 sekundy (utworzenie agenta zajęło około 11 sekund). Zapisana wersja korzystała z wdrożenia, wymiana z narzędziem działała, agent został usunięty, a późniejsze wyszukiwanie nie wykazało żadnego pozostałego agenta |
| Skrypt 04 z `--limit 5` | **Wykonano (testem dymnym)** | 18 żądań, 14 wywołań modelu, około 36 sekund. Obie ścieżki uzyskały 4 poprawne odpowiedzi na 5 |
| Skrypt 04, wszystkie 20 pytań | **Wykonano w całości** | 49 żądań, 45 wywołań modelu (tabela kosztów podaje wartości minimalne), około 78 sekund, około 12 400 tokenów. Ścieżka 1 uzyskała 18 poprawnych odpowiedzi na 20, a Ścieżka 2 — 17 na 20, z jedną odpowiedzią `invalid` odpowiedzią (zobacz [Ćwiczenie z oceniania](#evaluation-exercise)). To jedno uruchomienie: wyniki nie wskazują, która ścieżka jest lepsza |
| Skrypt 05 z `--limit 5` | **Wykonano (testem dymnym)** | jedno uruchomienie na żywo w Pythonie 3.13.14 z wdrożeniem tego samego typu, 2026-12-12, około 32 sekundy: 13 wywołań modelu (5 w uruchomieniu A, 8 w uruchomieniu B) oraz wyszukiwanie wdrożenia; po zakończeniu na liście agentów projektu nic nie pozostało. Model wczytał umiejętność w przypadku 3 z 5 pytań. Oba uruchomienia uzyskały 4 poprawne odpowiedzi na 5 i popełniły ten sam błąd, więc nie można na tej podstawie stwierdzić, czy umiejętność pomaga. Uruchomienie B wykorzystało 6706 tokenów wejściowych, w porównaniu z 624 w uruchomieniu A. Skryptu 05 dla wszystkich 20 pytań **nie uruchomiono** |
| Nieprawidłowa nazwa wdrożenia lub wymyślony identyfikator połączenia | **Wykonano** | nieznana nazwa wdrożenia zwróciła HTTP 404, a wymyślony `<connection-name>/<model-name>` identyfikator zwrócił HTTP 400 (nie znaleziono połączenia). Skrypty 01, 03 i 04 zatrzymały się z komunikatami opisanymi w sekcji [Rozwiązywanie problemów](#troubleshooting). Skrypt 03 mimo to usunął agenta, a skrypt 04 nie próbował ani Ścieżki 2, ani innego modelu |
| Rzeczywiste połączenie projektu oraz część A sekcji `02_model_connections.md` | **Nie uruchomiono** | nasz projekt nie miał połączenia, więc sprawdzono tylko wymyślony identyfikator |
| Wyłącznie rola Foundry User | **Niezweryfikowano** | konto użyte podczas uruchomienia na żywo miało również szersze role. Jedynym dowodem na to, że sama rola Foundry User wystarczy, jest zalecenie w dokumentacji Microsoft Learn |
| Nieprawidłowe argumenty narzędzia, na żywo | **Nie uruchomiono** | nie udało nam się skłonić rzeczywistego modelu do ich wysłania. Testy offline sprawdzają, czy nigdy nie uruchamiają narzędzia |
| HTTP 429 (limit przydziału) | **Nie uruchomiono** | wymaga wdrożenia z niskim limitem przydziału |
| Każdy inny model lub typ wdrożenia | **Nie uruchomiono** | w uruchomieniu na żywo użyto jednego wdrożenia |
| Kontrola cyklu życia modelu użytego podczas naszego uruchomienia na żywo | **Odrzucono** | 2026-12-11 kontrola cyklu życia przeprowadzona na potrzeby kursu (`etc/model-preflight`) odrzuciła to wdrożenie jako przykład do długotrwałego użytku. Dokumentacja Microsoft Learn podaje datę wycofania modelu (2027-09-21) ale nie podaje daty dezaktywacji, a zgodnie z zasadami etap dezaktywacji, po którym z modelu mogą korzystać już tylko dotychczasowi klienci, rozpoczyna się 12 miesięcy po premierze, czyli około 2027-03-17. To przypada w okresie sześciu miesięcy wymaganym przez ten kurs. Nie sprawdziliśmy też zasad aktualizacji wdrożenia. Dlatego dodatek nie wskazuje konkretnego modelu do wdrożenia: przeprowadź kontrolę dla wybranego modelu |
| Wszystkie pozostałe informacje o zachowaniu na żywo | **Nie uruchomiono** | pochodzą z dokumentacji Microsoft Learn oraz z kodu źródłowego zainstalowanego pakietu |
| Skrypty w rzeczywistym projekcie z Pythonem 3.11, 3.12 i 3.14 | **Nie uruchomiono** | przeprowadziliśmy tam testy offline, ale nie uruchamialiśmy skryptów. Nasze uruchomienie na żywo korzystało z Pythona 3.13.14 w systemie Windows |
| macOS i Linux | **Nie uruchomiono** | polecenia bash zostały opracowane na podstawie poleceń PowerShell i nie były uruchamiane |
| Kroki w portalu i nazwy ról | **Nie uruchomiono** | opierają się na naszej interpretacji dokumentacji Microsoft Learn. Nie przechodziliśmy przez portal, a nazwy menu mogą się zmieniać |
| Nowsze wersje pakietów | **Nie uruchomiono** | istnieją nowsze wersje niż te przypięte w `requirements.txt`. Aktualizuj dopiero po ponownym uruchomieniu testów offline |

## Uruchamianie testów offline

Testy w `tests/` nie wymagają konta, logowania ani połączenia z siecią. Korzystają z fikcyjnych danych uwierzytelniających i fikcyjnej usługi działającej w tym samym procesie. Sprawdzają każde żądanie tworzone przez skrypty: ścieżkę punktu końcowego, pola treści, to, czy trasa Responses projektu nie zawiera `api-version`, schemat narzędzia oraz przypięcie wersji agenta. Sprawdzają również oceniający, zabezpieczenia narzędzi i czyszczenie, a także zgodność tego pliku README oraz `02_model_connections.md` z kodem: przytaczane komunikaty, tabelę kosztów, przypięte wersje i skrypt listujący w części 2.

```text
python -m unittest discover -s tests
```

Uruchom go z tego folderu, gdy aktywne jest środowisko wirtualne. W naszych testach trwało to około 8 sekund na mało obciążonym komputerze i kilka minut na bardzo obciążonym — głównie dlatego, że Python ładuje duże pakiety. Na końcu powinien pojawić się komunikat `OK` . Jeden test porównujący zbiór danych z jego kopią w dodatku Foundry Local jest pomijany, gdy brakuje tego folderu.

Pomyślne przejście tych testów oznacza, że *kod* tworzy oczekiwane przez nas żądania. Nie **dowodzi** to, że rzeczywista usługa Foundry je akceptuje: uruchomienie na żywo pokazane w powyższej tabeli jest osobnym sprawdzianem i obejmuje tylko to, co opisano w tabeli.

## Pliki w tym folderze

| Plik | Opis |
|---|---|
| `README.md` | ta lekcja |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | wyszukuje wdrożenie, a następnie wysyła jeden prompt za pomocą interfejsu API Responses |
| [`02_model_connections.md`](02_model_connections.md) | przewodnik dla prowadzącego i ćwiczenie dla uczestników obejmujące wdrożenia natywne i połączenia projektów, wyłącznie do odczytu |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | tworzy tymczasowego agenta promptów, wywołuje go i usuwa |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | uruchamia te same pytania dwiema ścieżkami Agent Framework i porównuje wyniki |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | opcjonalnie: uruchamia te same pytania z tekstową umiejętnością agenta i bez niej |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | testy offline dla folderu umiejętności (wyłącznie biblioteka standardowa, bez sieci). Skrypt 05 uruchamia je przed wysłaniem jakichkolwiek żądań |
| [`skills/`](skills/support-triage/SKILL.md) | umiejętność używana przez skrypt 05: `support-triage/SKILL.md` oraz `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | elementy pomocnicze współdzielone przez skrypty: instrukcje, oceniający, narzędzie i komunikaty o błędach. Nie wykonują żadnych wywołań sieciowych |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 fikcyjnych pytań ze wzorcowymi etykietami, ten sam plik co w dodatku Foundry Local |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | dokładne wersje pakietów, które przetestowaliśmy |
| `tests/` | testy offline |

## Materiały źródłowe

* [Konfigurowanie zasobów Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Kontrola dostępu oparta na rolach dla Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Omówienie zestawu SDK Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Szybki start z interfejsem API Responses](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Szybki start z agentem promptów](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Połączone modele](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry jako dostawca modeli](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: usługa Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: umiejętności agentów](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), które zawiera odnośnik do otwartej specyfikacji Agent Skills
* [Limity przydziału](https://learn.microsoft.com/azure/foundry/how-to/quota) i [dostępność w regionach](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Typy wdrożeń](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) i [rozliczanie aprowizowanej przepustowości](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Zasady rozliczeń](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [szacowanie kosztów](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) i [zarządzanie kosztami](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Harmonogram wycofywania modeli](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Instalowanie interfejsu wiersza poleceń platformy Azure](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Co dalej

* Przeczytaj [`02_model_connections.md`](02_model_connections.md) jeśli pominięto tę część.
* Sprawdź, jak wypada model na własnym komputerze, korzystając z [Foundry Local](../X2-FoundryLocal/README.md).
* Przeczytaj lekcję kursu [Etyka AI](../../7-Ethics/README.md), a także stosuj nawyki z ćwiczenia z ewaluacji: podawaj mianownik, ręcznie sprawdzaj jeden błąd i nigdy nie zmyślaj wyniku.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->