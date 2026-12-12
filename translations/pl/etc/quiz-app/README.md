# Quizy

Te quizy to testy przed wykładem i po wykładzie w programie nauczania AI dostępnym pod https://aka.ms/ai-beginners

## Dodawanie przetłumaczonego zestawu quizów

Dodaj tłumaczenie quizu, tworząc odpowiadające mu struktury quizów w `assets/translations` folderach. Kanoniczne quizy znajdują się w `assets/translations/en`. Quizy podzielono na kilka grup według lekcji. Pamiętaj, aby dopasować numerację do właściwej sekcji quizów. W tym programie nauczania jest łącznie 40 quizów, a numeracja zaczyna się od 0.

Po edycji tłumaczeń zmodyfikuj plik index.js w folderze tłumaczenia, aby zaimportować wszystkie pliki zgodnie z konwencjami opisanymi w `en`.

Edytuj plik `index.js` w `assets/translations` , aby zaimportować nowe przetłumaczone pliki.

Następnie edytuj listę rozwijaną w `App.vue` w tej aplikacji, aby dodać swój język. Dopasuj zlokalizowany skrót do nazwy folderu danego języka.

Na koniec edytuj wszystkie linki do quizów w przetłumaczonych lekcjach, jeśli takie istnieją, i dodaj do nich tę lokalizację jako parametr zapytania: `?loc=fr` na przykład.

## Konfiguracja projektu

Użyj Node.js 24 LTS. Aplikacja korzysta z Vue 3 i Vite. Teksty quizów pozostają w
istniejących plikach tłumaczeń; Vue I18n nie jest potrzebne do wyboru tych plików.

```
npm ci
```

### Kompiluje i automatycznie przeładowuje aplikację w środowisku programistycznym

```
npm run serve
```

### Kompiluje i minimalizuje aplikację na potrzeby produkcji

```
npm run build
```

### Sprawdza kod

```
npm run lint
```

Aby zastosować dostępne poprawki, uruchom `npm run lint -- --fix`.

### Testuje aplikację produkcyjną

```
npx playwright install chromium
npm run build
npm test
```

Testy przeglądarkowe obejmują nawigację po quizach, punktację, wybór języka oraz
nieobsługiwane parametry języka. Uruchom `npm audit --audit-level=low` , aby sprawdzić
znane luki w zabezpieczeniach zarówno zależności produkcyjnych, jak i programistycznych.

### Dostosowywanie konfiguracji

Zobacz [dokumentację konfiguracji Vite](https://vite.dev/config/).

Podziękowania: dziękujemy autorom pierwotnej wersji tej aplikacji do quizów: https://github.com/arpan45/simple-quiz-vue

## Wdrażanie w Azure

Oto instrukcja krok po kroku, która pomoże Ci rozpocząć:

1. Utwórz fork repozytorium GitHub
Upewnij się, że kod aplikacji internetowej w modelu statycznym znajduje się w Twoim repozytorium GitHub. Utwórz fork tego repozytorium.

2. Utwórz statyczną aplikację internetową Azure
- Utwórz [konto Azure](http://azure.microsoft.com)
- Przejdź do [portalu Azure](https://portal.azure.com) 
- Kliknij „Utwórz zasób” i wyszukaj „Static Web App”.
- Kliknij „Utwórz”.

3. Skonfiguruj statyczną aplikację internetową
- Podstawowe informacje: Subskrypcja: wybierz swoją subskrypcję Azure.
- Grupa zasobów: utwórz nową grupę zasobów lub użyj istniejącej.
- Nazwa: podaj nazwę statycznej aplikacji internetowej.
- Region: wybierz region położony najbliżej użytkowników.

- #### Szczegóły wdrożenia:
- Źródło: wybierz „GitHub”.
- Konto GitHub: udziel usłudze Azure dostępu do swojego konta GitHub.
- Organizacja: wybierz swoją organizację GitHub.
- Repozytorium: wybierz repozytorium zawierające statyczną aplikację internetową.
- Gałąź: wybierz gałąź, z której chcesz wdrażać aplikację.

- #### Szczegóły kompilacji:
- Ustawienia wstępne kompilacji: wybierz platformę, na której zbudowano aplikację (np. React, Angular, Vue itp.).
- Lokalizacja aplikacji: podaj folder zawierający kod aplikacji (np. / jeśli znajduje się w katalogu głównym).
- Lokalizacja API: jeśli masz API, podaj jego lokalizację (opcjonalnie).
- Lokalizacja danych wyjściowych: podaj folder, w którym generowane są wyniki kompilacji (np. build lub dist).

4. Sprawdź i utwórz
Sprawdź ustawienia i kliknij „Utwórz”. Azure skonfiguruje niezbędne zasoby i utworzy w repozytorium przepływ pracy GitHub Actions.

5. Przepływ pracy GitHub Actions
Azure automatycznie utworzy w repozytorium plik przepływu pracy GitHub Actions o nazwie (.github/workflows/azure-static-web-apps-<name>.yml). Ten przepływ pracy będzie obsługiwać proces kompilacji i wdrażania.

6. Monitorowanie wdrożenia
Przejdź do karty „Actions” w swoim repozytorium GitHub.
Powinien być widoczny uruchomiony przepływ pracy. Skompiluje on i wdroży statyczną aplikację internetową w Azure.
Po zakończeniu przepływu pracy aplikacja będzie dostępna pod podanym adresem URL Azure.

### Przykładowy plik przepływu pracy

Oto przykład tego, jak może wyglądać plik przepływu pracy GitHub Actions:
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "etc/quiz-app # App source code path"
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Dodatkowe zasoby
- [Dokumentacja Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentacja GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->