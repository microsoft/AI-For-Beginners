# Quizy

Te quizy to quizy przed wykładem i po wykładzie dla programu nauczania AI dostępnego pod https://aka.ms/ai-beginners

## Dodawanie przetłumaczonego zestawu quizów

Dodaj tłumaczenie quizu, tworząc pasujące struktury quizów w folderach `assets/translations` Foldery `assets/translations/en`. Kanoniczne quizy znajdują się w. Quizy są podzielone na kilka grup według lekcji. Pamiętaj, aby dopasować numerację do właściwej sekcji quizów. W tym programie nauczania są 48 quizy: quiz przed wykładem i quiz po wykładzie dla każdej z 24 lekcji.

Po edycji tłumaczeń edytuj plik index.js w folderze tłumaczenia, aby zaimportować wszystkie pliki zgodnie z konwencjami opisanymi w `en`.

Edytuj plik `index.js` w `assets/translations` , aby zaimportować nowe przetłumaczone pliki.

Następnie edytuj listę rozwijaną w `App.vue` w tej aplikacji, aby dodać swój język. Dopasuj zlokalizowany skrót do nazwy folderu dla swojego języka.

Na koniec edytuj wszystkie linki do quizów w przetłumaczonych lekcjach, jeśli takie istnieją, aby dodać tę lokalizację jako parametr zapytania: `?loc=fr` na przykład.

## Konfiguracja projektu

Użyj Node.js 24 LTS. Aplikacja korzysta z Vue 3 i Vite. Teksty quizów pozostają w plikach
istniejących tłumaczeń; do wyboru tych plików nie jest potrzebny Vue I18n.

```
npm ci
```

### Kompiluje i ponownie ładuje na gorąco na potrzeby programowania

```
npm run serve
```

### Kompiluje i minimalizuje na potrzeby produkcji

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

Testy przeglądarkowe obejmują nawigację po quizie, punktację, wybór języka i
nieobsługiwane parametry języka. Uruchom `npm audit --audit-level=low` aby sprawdzić
znane luki w zabezpieczeniach zarówno w zależnościach uruchomieniowych, jak i deweloperskich.

### Dostosowywanie konfiguracji

Zobacz [dokumentację konfiguracji Vite](https://vite.dev/config/).

Podziękowania: dziękujemy twórcom pierwotnej wersji tej aplikacji quizowej: https://github.com/arpan45/simple-quiz-vue

## Wdrażanie na platformie Azure

Oto przewodnik krok po kroku, który pomoże Ci rozpocząć:

1. Sforkuj repozytorium GitHub
Upewnij się, że kod statycznej aplikacji internetowej znajduje się w Twoim repozytorium GitHub. Sforkuj to repozytorium.

2. Utwórz statyczną aplikację internetową Azure
- Utwórz i [konto Azure](http://azure.microsoft.com)
- Przejdź do [portalu Azure](https://portal.azure.com) 
- Kliknij „Utwórz zasób” i wyszukaj „Static Web App”.
- Kliknij „Utwórz”.

3. Skonfiguruj statyczną aplikację internetową
- Podstawowe: Subskrypcja: Wybierz subskrypcję Azure.
- Grupa zasobów: Utwórz nową grupę zasobów lub użyj istniejącej.
- Nazwa: Podaj nazwę statycznej aplikacji internetowej.
- Region: Wybierz region położony najbliżej użytkowników.

- #### Szczegóły wdrożenia:
- Źródło: Wybierz „GitHub”.
- Konto GitHub: Udziel platformie Azure dostępu do swojego konta GitHub.
- Organizacja: Wybierz swoją organizację GitHub.
- Repozytorium: Wybierz repozytorium zawierające statyczną aplikację internetową.
- Gałąź: Wybierz gałąź, z której chcesz wdrażać.

- #### Szczegóły kompilacji:
- Ustawienia wstępne kompilacji: Wybierz platformę, z której korzysta Twoja aplikacja (np. React, Angular, Vue itp.).
- Lokalizacja aplikacji: Określ folder zawierający kod aplikacji (np. / jeśli znajduje się w katalogu głównym).
- Lokalizacja interfejsu API: Jeśli masz interfejs API, określ jego lokalizację (opcjonalnie).
- Lokalizacja danych wyjściowych: Określ folder, w którym generowane są wyniki kompilacji (np. build lub dist).

4. Sprawdź i utwórz
Sprawdź ustawienia i kliknij „Utwórz”. Azure skonfiguruje wymagane zasoby i utworzy przepływ pracy GitHub Actions w Twoim repozytorium.

5. Przepływ pracy GitHub Actions
Azure automatycznie utworzy plik przepływu pracy GitHub Actions w Twoim repozytorium (.github/workflows/azure-static-web-apps-<name>.yml). Ten przepływ pracy będzie obsługiwać proces kompilacji i wdrażania.

6. Monitorowanie wdrożenia
Przejdź do karty „Actions” w swoim repozytorium GitHub.
Powinien być widoczny uruchomiony przepływ pracy. Skompiluje on i wdroży statyczną aplikację internetową na platformie Azure.
Po zakończeniu przepływu pracy aplikacja będzie dostępna pod podanym adresem URL platformy Azure.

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