# Przewodnik rozwiązywania problemów z AI-For-Beginners

Ten przewodnik pomoże Ci rozwiązać typowe problemy napotykane podczas korzystania z repozytorium [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) lub wnoszenia do niego wkładu. Każdy problem opisano, przedstawiając jego kontekst, objawy, wyjaśnienia i rozwiązania krok po kroku.

---

## Spis treści

- [Problemy ogólne](#general-issues)
- [Problemy z instalacją](#installation-issues)
- [Problemy z konfiguracją](#configuration-issues)
- [Uruchamianie notatników](#running-notebooks)
- [Problemy z wydajnością](#performance-problems)
- [Problemy ze stroną podręcznika](#textbook-website-problems)
- [Problemy z wnoszeniem wkładu](#contributing-issues)
- [Często zadawane pytania](#faq)
- [Uzyskiwanie pomocy](#getting-help)

---

## Problemy ogólne

### 1. Problemy z klonowaniem repozytorium

**Kontekst:** Klonowanie umożliwia skopiowanie repozytorium na komputer.

**Objawy:**
- Błąd: `fatal: repository not found`
- Błąd: `Permission denied (publickey)`

**Możliwe przyczyny:**
- Nieprawidłowy adres URL repozytorium
- Niewystarczające uprawnienia
- Nie skonfigurowano kluczy SSH

**Rozwiązania:**
1. **Sprawdź adres URL repozytorium.**  
   Użyj adresu URL HTTPS:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Jeśli SSH nie działa, przełącz się na HTTPS.**  
   Jeśli pojawi się komunikat `Permission denied (publickey)`, użyj powyższego linku HTTPS zamiast SSH.
3. **Skonfiguruj klucze SSH (opcjonalnie).**  
   Jeśli chcesz używać SSH, skorzystaj z [przewodnika GitHub dotyczącego SSH](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Problemy z instalacją

### 2. Problemy ze środowiskiem Pythona

**Kontekst:** Repozytorium korzysta z Pythona i różnych bibliotek.

**Objawy:**
- Błąd: `ModuleNotFoundError: No module named '<package>'`
- Błędy importu podczas uruchamiania skryptów lub notatników

**Możliwe przyczyny:**
- Nie zainstalowano zależności
- Nieprawidłowa wersja Pythona

**Rozwiązania:**
1. **Skonfiguruj środowisko wirtualne.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Zainstaluj zależności.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Sprawdź wersję Pythona.**  
   Użyj Pythona 3.11 lub 3.12. Keras 3.15 i Transformers 5.27 wymagają Pythona 3.11 lub nowszego. Pakiety przypięte w kursie: NumPy 1.26, SciPy 1.13 i pandas 2.2.2, nie są dostępne w postaci gotowych pakietów dla Pythona 3.13 ani nowszego, mimo że nowsze wydania TensorFlow je obsługują.
   ```bash
   python --version
   ```

### 3. Jupyter nie jest zainstalowany

**Kontekst:** Notatniki to podstawowe materiały do nauki.

**Objawy:**
- Błąd: `jupyter: command not found`
- Nie można uruchomić notatników

**Możliwe przyczyny:**
- Jupyter nie jest zainstalowany

**Rozwiązania:**
1. **Zainstaluj Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   lub, jeśli używasz Anacondy:
   ```bash
   conda install notebook
   ```
2. **Uruchom Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Konflikty wersji zależności

**Kontekst:** Projekty mogą przestać działać, jeśli wersje pakietów są niezgodne.

**Objawy:**
- Błędy lub ostrzeżenia dotyczące niezgodnych wersji

**Możliwe przyczyny:**
- Nieaktualne lub powodujące konflikty pakiety Pythona

**Rozwiązania:**
1. **Zainstaluj pakiety w czystym środowisku.**  
   Usuń stare środowisko venv/środowisko conda i utwórz nowe.
2. **Używaj dokładnie określonych wersji.**  
   Zawsze uruchamiaj:
   ```bash
   pip install -r requirements.txt
   ```
   Jeśli to nie zadziała, zainstaluj ręcznie brakujące pakiety zgodnie z opisem w pliku README.
3. **`No module named 'importlib_resources'` gdy notatnik wywołuje `tfds.load`.**
   `tensorflow-datasets` importuje ten pakiet, ale deklaruje go wyłącznie dla Pythona w wersji niższej niż 3.9. Zaktualizowane wymagania kursu i TensorFlow dla NLP zawierają ten pakiet. Zainstaluj ponownie te wymagania lub uruchom:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` podczas importowania `tensorflow_datasets`.**
   Starsze środowiska kursu korzystały z TensorFlow 2.17, który wymagał protobuf w wersji niższej niż 5, co powodowało konflikt z metadanymi nowszego TensorFlow Datasets. Utwórz czyste środowisko z zaktualizowanymi `requirements.txt`, zamiast aktualizować sam protobuf. TensorFlow pozostaje teraz w wersji 2.21, aby zachować zgodność z wersją Binder `tensorflow-text==2.21.1`; osobne wymagania dla NLP również pozostawiają `tf-keras` w wersji 2.21. Nie aktualizuj żadnego z tych pakietów osobno do wersji 2.22.
5. **`ValueError: NoneType copy mode not allowed` podczas zapisywania modelu Keras.**
   Keras 3.16 przekazuje `copy=None` do NumPy podczas zapisywania wag, ale NumPy 1.26 wymagany przez kurs nie obsługuje tej wartości argumentu. W wymaganiach przypięto Keras 3.15, który zapisuje i ponownie wczytuje modele z NumPy 1.26. Zainstaluj ponownie zaktualizowane wymagania zamiast zmieniać NumPy w istniejącym środowisku kursu.

---

## Problemy z konfiguracją

### 5. Nie ustawiono zmiennych środowiskowych

**Kontekst:** Niektóre moduły mogą wymagać kluczy, tokenów lub ustawień konfiguracyjnych.

**Objawy:**
- Błąd: `KeyError` lub ostrzeżenia o brakującej konfiguracji

**Możliwe przyczyny:**
- Nie ustawiono wymaganych zmiennych środowiskowych

**Rozwiązania:**
1. **Sprawdź, czy istnieją `.env.example` lub podobne pliki.**
2. **Utwórz plik `.env` i uzupełnij wymagane wartości.**
3. **Po ustawieniu zmiennych środowiskowych uruchom ponownie terminal lub środowisko IDE.**

---

## Uruchamianie notatników

### 6. Nie można otworzyć ani uruchomić notatnika

**Kontekst:** Notatniki Jupyter wymagają odpowiedniej konfiguracji.

**Objawy:**
- Nie można uruchomić notatnika
- Przeglądarka nie otwiera się automatycznie

**Możliwe przyczyny:**
- Jupyter nie jest zainstalowany
- Problemy z konfiguracją przeglądarki

**Rozwiązania:**
1. **Zainstaluj Jupyter (zobacz powyżej sekcję „Problemy z instalacją”).**
2. **Otwórz notatniki ręcznie.**
   - Skopiuj adres URL z terminala (np. `http://localhost:8888/?token=...`) i wklej go do przeglądarki.

### 7. Awaria lub zawieszanie się jądra

**Kontekst:** Jądra notatników mogą ulegać awarii z powodu ograniczeń zasobów lub błędów w kodzie.

**Objawy:**
- Jądro kończy działanie lub wielokrotnie uruchamia się ponownie
- Błędy braku pamięci

**Możliwe przyczyny:**
- Duże zbiory danych
- Niezgodny kod lub pakiety

**Rozwiązania:**
1. **Uruchom ponownie jądro.**  
   Użyj przycisku „Uruchom ponownie jądro” w Jupyterze.
2. **Sprawdź użycie pamięci.**  
   Zamknij nieużywane aplikacje.
3. **Uruchamiaj notatniki na platformach chmurowych.**  
   Użyj [Google Colab](https://colab.research.google.com/) lub [notatników w Azure Machine Learning](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Problemy z wydajnością

### 8. Powolne działanie notatników

**Kontekst:** Niektóre zadania związane ze sztuczną inteligencją wymagają znacznej ilości pamięci i mocy procesora.

**Objawy:**
- Powolne wykonywanie
- Głośna praca wentylatora laptopa

**Możliwe przyczyny:**
- Duże zbiory danych lub modele
- Ograniczone zasoby systemowe

**Rozwiązania:**
1. **Skorzystaj z platformy chmurowej.**
   - Prześlij notatnik do Colab lub uruchom go w notatnikach Azure Machine Learning.
2. **Zmniejsz rozmiar zbioru danych.**
   - Do ćwiczeń używaj przykładowych danych.
3. **Zamknij niepotrzebne programy.**
   - Zwolnij pamięć RAM.

### 9. Wygląda na to, że notatnik TensorFlow zawiesza się podczas operacji splotu

**Kontekst:** TensorFlow może korzystać z biblioteki Intel oneDNN, aby przyspieszać niektóre operacje wykonywane przez procesor. Jest ona domyślnie włączona, a TensorFlow wyświetla wiersz zaczynający się od `oneDNN custom operations are on` podczas uruchamiania.

**Objawy:**
- Komórka wykonująca sieć konwolucyjną na procesorze, na przykład pierwsza predykcja VGG16 w `AdversarialCat_TF` notatniku z lekcji o uczeniu transferowym, działa przez wiele minut przy dużym obciążeniu jednego lub dwóch rdzeni procesora
- Ta sama komórka kończy działanie w kilka sekund na innym komputerze

**Możliwe przyczyny:**
- Na jednym komputerze z systemem Windows, na którym przeprowadziliśmy pomiary, TensorFlow 2.22.0 potrzebował 281 sekund na pierwszą predykcję VGG16 przy ustawieniach domyślnych i 0,5 sekundy po wyłączeniu oneDNN. Nie wiemy, których procesorów i wersji TensorFlow dotyczy ten problem, więc potraktuj to jako coś, co warto wypróbować, a nie jako ogólną zasadę.
- Powolne pierwsze importowanie lub model, który nadal się pobiera. To inny problem: najpierw poczekaj na zakończenie pobierania.

**Rozwiązania:**
1. **Zatrzymaj notatnik i uruchom ponownie jądro.**
2. **Wyłącz oneDNN przed zaimportowaniem TensorFlow.** Umieść te wiersze w pierwszej komórce, przed pierwszym `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Jeśli TensorFlow został już zaimportowany w tym jądrze, najpierw uruchom je ponownie, ponieważ ustawienie jest odczytywane tylko raz.
3. **Jeśli notatniki działają z normalną szybkością, nie zmieniaj ustawień.** Oba ustawienia wykonują obliczenia w innej kolejności, więc wyświetlane wyniki mogą się nieznacznie różnić.

---

## Problemy ze stroną podręcznika

### 10. Nie można wczytać rozdziału

**Kontekst:** Podręcznik online zawiera lekcje i rozdziały.

**Objawy:**
- Brakuje rozdziału (np. Transformers/BERT) lub nie można go otworzyć

**Znany problem:**  
- [Problem #303](https://github.com/microsoft/AI-For-Beginners/issues/303): „Nie można otworzyć rozdziału 18 Transformers. BERT. na stronie podręcznika”. Przyczyną jest błąd w nazwie pliku (`READMEtransformers.md` zamiast `README.md`).

**Rozwiązania:**
1. **Sprawdź, czy nie wystąpił błąd zmiany nazwy pliku.**  
   Jeśli wnosisz wkład w projekt, upewnij się, że pliki rozdziałów mają nazwy `README.md`.
2. **Zgłoś brakujące pliki.**  
   Otwórz zgłoszenie w GitHub, podając nazwę rozdziału i szczegóły błędu.

---

## Problemy z wnoszeniem wkładu

### 11. Pull request nie został zaakceptowany lub kompilacja kończy się niepowodzeniem

**Kontekst:** Wkład musi przejść testy i spełniać wytyczne.

**Objawy:**
- Odrzucony pull request
- Błędy potoku/CI/CD

**Możliwe przyczyny:**
- Niepowodzenie testów
- Nieprzestrzeganie standardów kodowania

**Rozwiązania:**
1. **Przeczytaj wytyczne dotyczące wnoszenia wkładu.**
   - Postępuj zgodnie z wytycznymi repozytorium zawartymi w pliku [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **Uruchom testy lokalnie przed wysłaniem zmian.**
3. **Sprawdź zasady lintowania i wymagania dotyczące formatowania.**

---

## Często zadawane pytania

### Gdzie mogę znaleźć pomoc dotyczącą konkretnych modułów?
- Zwykle każdy moduł ma własny plik README. Zacznij od niego, aby zapoznać się ze wskazówkami dotyczącymi konfiguracji i użytkowania.

### Jak zgłosić błąd lub zaproponować nową funkcję?
- [Otwórz zgłoszenie w GitHub](https://github.com/microsoft/AI-For-Beginners/issues/new) z jasnym opisem i instrukcjami odtworzenia problemu.

### Czy mogę poprosić o pomoc, jeśli mojego problemu nie ma na liście?
- Tak! Najpierw wyszukaj istniejące zgłoszenia. Jeśli nie znajdziesz swojego problemu, utwórz nowe zgłoszenie.

---

## Uzyskiwanie pomocy

- **Sprawdź zgłoszenia:** [Zgłoszenia w GitHub](https://github.com/microsoft/AI-For-Beginners/issues)
- **Zadaj pytanie:** Skorzystaj z dyskusji w GitHub lub otwórz zgłoszenie.
- **Społeczność:** Linki do czatu znajdziesz w repozytorium/oraz opcje forum.

---

_Ostatnia aktualizacja: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->