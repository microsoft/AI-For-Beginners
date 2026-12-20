# Współtworzenie kursu AI dla początkujących

Dziękujemy za pomoc osobom rozpoczynającym naukę. Możesz ulepszyć lekcję, poprawić notatnik, naprawić link lub wyjaśnić coś jaśniej. Ten przewodnik opisuje, jak zaproponować zmianę i na co zwracają uwagę osoby sprawdzające. Agenci kodujący AI powinni również przestrzegać [AGENTS.md](./AGENTS.md).

## Zanim zaczniesz

**Umowa licencyjna współtwórcy (CLA).** Większość zmian wymaga podpisania umowy CLA, która potwierdza, że masz prawo przekazać nam prawa do wykorzystania swojego wkładu i że je nam przekazujesz. Szczegóły znajdziesz na stronie <https://cla.opensource.microsoft.com>. Gdy otworzysz pull request, bot sprawdzi, czy musisz ją podpisać, i poinformuje Cię, co zrobić. Umowę podpisujesz raz dla wszystkich repozytoriów objętych umową CLA firmy Microsoft.

**Kodeks postępowania.** Ten projekt stosuje się do [Kodeksu postępowania w projektach open source firmy Microsoft](./CODE_OF_CONDUCT.md). Pytania lub wątpliwości kieruj na adres [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Pytania i pomoc.** Zobacz [SUPPORT.md](./SUPPORT.md). Zgłoś lukę w zabezpieczeniach prywatnie, zgodnie z opisem w pliku [SECURITY.md](./SECURITY.md) . Nie zgłaszaj jej publicznie.

## Tłumaczenia są generowane automatycznie

> **Nie edytuj przetłumaczonych plików.** Wszystkie tłumaczenia są wykonywane automatycznie przez [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) na podstawie angielskiego tekstu źródłowego. Ręczne zmiany w tłumaczeniach nie są akceptowane, a tłumacz je nadpisuje.

- Nie dodawaj, nie edytuj, nie zmieniaj nazw ani nie usuwaj żadnych plików w `translations/`, `translated_images/` ani w żadnym innym folderze o nazwie `translations`.
- Aby poprawić błąd występujący we wszystkich językach, popraw angielski plik w tym repozytorium. Tłumaczenia zostaną zaktualizowane automatycznie.
- Aby zgłosić problem dotyczący jednego języka, na przykład nieprawidłowe sformułowanie, błędne formatowanie lub nieprzetłumaczony tekst, albo poprosić o dodanie nowego języka, otwórz zgłoszenie w [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Pull request zmieniający przetłumaczone pliki zostanie zamknięty, a w odpowiedzi pojawi się odnośnik do tej sekcji.

Więcej szczegółów znajdziesz w [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Co warto wnieść

Warto między innymi:

- Poprawiać literówki, gramatykę oraz niedziałające lub przeniesione linki.
- Naprawiać kod, który przestał działać z powodu zmian w bibliotece, wycofania modelu lub przeniesienia zbioru danych.
- Jasniej wyjaśniać pojęcia albo dodawać tekst alternatywny, opisowe teksty linków i podpisy.
- Podjąć temat z listy „Looking for Contributions” w pliku [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Zanim zaczniesz pracę nad nową lekcją lub projektem, nową zależnością albo narzędziem, zmianą witryny, procesu kompilacji lub CI, bądź przepisaniem kilku lekcji, otwórz zgłoszenie i poczekaj na odpowiedź opiekuna projektu.

## Wytyczne

### Wprowadzaj niewielkie zmiany i wyjaśniaj ich cel

W każdym pull requeście wprowadzaj jedną logiczną zmianę. Opisz, co i dlaczego zmieniono („link zwracał błąd 404”, „notatnik nie działał w aktualnej wersji Keras”). Osoby sprawdzające najpierw czytają opis. Dodaj link do powiązanego zgłoszenia.

### Sprawdź, czy kod działa

Uruchom każdy zmieniany notatnik lub skrypt od początku do końca w nowym środowisku i napisz w pull requeście, co zostało uruchomione. Używaj Pythona 3.11 lub 3.12 (zobacz [troubleshoot.md](./troubleshoot.md)). Oznacz każdą kontrolę `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` lub `NOT RUN`, podaj polecenie i środowisko, a testu wstępnego nie przedstawiaj jako pełnego uruchomienia. [AGENTS.md](./AGENTS.md) określa etykiety, a [etc/notebook-tests](./etc/notebook-tests/README.md) może uruchomić notatnik i zapisać dowody.

### Używaj aktualnych, obsługiwanych modeli

Żaden model, którego użycia wymaga przykład, ćwiczenie lub laboratorium, nie może być przestarzały, wycofany, starszego typu ani w wersji zapoznawczej. Najlepiej, jeśli jego dostępność została potwierdzona na co najmniej sześć kolejnych miesięcy.

Jeśli znajdziesz przestarzały model, zastąp go. Następnie ponownie uruchom i popraw każdy przykład kodu oraz ćwiczenie, w których go użyto, a także zaktualizuj tekst, wyniki, zrzuty ekranu i pytania quizowe, w których jest wspomniany. Uruchom [kontrolę wstępną modelu](./etc/model-preflight/README.md) i wklej jej zapis do pull requestu. Wzmianki o charakterze historycznym, na przykład „GPT-3 pojawił się w 2020 roku”, pozostawiają oryginalne nazwy. Pełne zasady opisano w pliku [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Przypinaj i synchronizuj zależności

Przypinaj pakiety do dokładnych wersji w publicznych rejestrach (PyPI i npm). Dopilnuj, aby `requirements.txt` i `.devcontainer/requirements.txt` były identyczne. Binder ma własny plik `binder/requirements.txt`. Wyjaśnij w pull requeście każdą nową zależność i nigdy nie zatwierdzaj danych logowania ani prywatnych adresów źródeł pakietów.

### Quizy

Edytuj angielskie źródło quizu, `etc/quiz-src/questions-en.txt`. Nie edytuj wygenerowanego pliku JSON w `etc/quiz-app/src/assets/translations/`. Napisz w pull requeście, że zmieniono źródło quizu, aby opiekun projektu mógł ponownie wygenerować plik JSON. Zanim zmienisz aplikację quizową, uruchom `npm run lint` w `etc/quiz-app`.

### Linki, obrazy i dostępność

W repozytorium używaj linków względnych i opisowych tekstów linków. Sprawdź, czy każdy dodany lub zachowany link nadal działa. Dodaj do każdego obrazu tekst alternatywny opisujący jego zawartość.

### Bez sekretów i danych osobowych

Nie zatwierdzaj kluczy, tokenów, punktów końcowych, danych osobowych ani prywatnych adresów źródeł pakietów. Sprawdź również, czy nie znajdują się one w wynikach notatników.

## Lista kontrolna pull requestu

Ten sam wykaz znajduje się w [szablonie pull requestu](./.github/PULL_REQUEST_TEMPLATE.md) .

- [ ] Jedna logiczna zmiana, a jej opis wyjaśnia, dlaczego ją wprowadzono.
- [ ] Tylko pliki angielskie. Bez zmian w `translations/`, `translated_images/` ani w żadnym innym folderze o nazwie `translations`.
- [ ] Uruchomiłem(-am) każdy zmieniany notatnik lub skrypt i opisałem(-am), co zostało uruchomione, a co nie.
- [ ] Każdy model w zmienionym przykładzie jest aktualny. Jeśli któryś został zastąpiony, ponownie uruchomiłem(-am) wszystko, co go używało, i dołączyłem(-am) zapis kontroli wstępnej.
- [ ] Linki działają, a obrazy mają tekst alternatywny.
- [ ] Wersje zależności są przypięte, a oba pliki wymagań są zgodne.
- [ ] Brak sekretów, punktów końcowych i danych osobowych.
- [ ] Dodałem(-am) wpis do pliku [changelog.md](./changelog.md) jeśli osoby uczące się zauważą tę zmianę.

## Zakres redakcyjny i produkty innych firm

Ten kurs uczy koncepcji, a nie obsługi produktów. Lekcja wymienia narzędzie, bibliotekę, model lub usługę, gdy pomaga to osobom uczącym się zrozumieć pojęcie lub wykonać ćwiczenie, i zawiera link do oficjalnej dokumentacji. Pull requesty promujące produkt, usługę, kurs, newsletter lub osobisty projekt, który nie jest potrzebny w danej lekcji, wykraczają poza zakres kursu, chyba że opiekun projektu wcześniej zgodził się na nie w zgłoszeniu. Nie dodawaj linków partnerskich ani śledzących.

## Przegląd i kontrole automatyczne

Każdy pull request jest sprawdzany przez opiekuna projektu. Kontrole automatyczne obejmują CodeQL, skanowanie bezpieczeństwa notatników oraz testy bezpieczeństwa i przeglądarki aplikacji quizowej. Dependabot proponuje aktualizacje zależności. Zmiany w `.github/`, a także zmiany w `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` oraz `CODE_OF_CONDUCT.md`, zawsze wymagają sprawdzenia przez opiekuna projektu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->