# AGENTS.md

## Przegląd projektu

AI for Beginners to kompleksowy, 12-tygodniowy program nauczania obejmujący 24 lekcje, poświęcony podstawom sztucznej inteligencji. To repozytorium edukacyjne zawiera praktyczne lekcje z wykorzystaniem notatników Jupyter, quizów i ćwiczeń praktycznych. Program obejmuje:

- Symboliczną sztuczną inteligencję, reprezentację wiedzy i systemy ekspertowe
- Sieci neuronowe i głębokie uczenie z TensorFlow i PyTorch
- Techniki i architektury widzenia komputerowego
- Przetwarzanie języka naturalnego (NLP) w tym transformatory i BERT
- Tematy specjalistyczne: algorytmy genetyczne, uczenie ze wzmocnieniem, systemy wieloagentowe
- Etykę AI i zasady odpowiedzialnej sztucznej inteligencji

**Kluczowe technologie:** Python 3, notatniki Jupyter, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (dla aplikacji quizowej)

**Architektura:** Repozytorium z treściami edukacyjnymi, w którym notatniki Jupyter są uporządkowane według obszarów tematycznych; uzupełnia je aplikacja quizowa oparta na Vue.js oraz rozbudowana obsługa wielu języków.

## Polecenia konfiguracyjne

### Podstawowe środowisko programistyczne (Python/Jupyter)

Program nauczania jest przeznaczony do pracy z Pythonem i notatnikami Jupyter. Zalecamy użycie minicondy:

```bash
# Clone the repository
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners

# Create and activate conda environment
conda env create --name ai4beg --file environment.yml
conda activate ai4beg

# Start Jupyter Notebook
jupyter notebook
# OR
jupyter lab
```

### Alternatywa: użycie devcontainera

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Konfiguracja aplikacji quizowej

Aplikacja quizowa to osobna aplikacja Vue.js znajdująca się w `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Przebieg pracy programistycznej

### Praca z notatnikami Jupyter

1. **Praca lokalna:**
   - Aktywuj środowisko conda: `conda activate ai4beg`
   - Uruchom Jupyter: `jupyter notebook` lub `jupyter lab`
   - Przejdź do folderów z lekcjami i otwórz `.ipynb` pliki
   - Uruchamiaj komórki interaktywnie, aby przerabiać lekcje

2. **VS Code z rozszerzeniem Python:**
   - Otwórz repozytorium w VS Code
   - Zainstaluj rozszerzenie Python
   - VS Code automatycznie wykrywa i używa środowiska conda
   - Otwórz `.ipynb` pliki bezpośrednio w VS Code

3. **Praca w chmurze:**
   - **GitHub Codespaces:** Kliknij „Code” → „Codespaces” → „Create codespace on main”
   - **Binder:** Użyj plakietki Binder w pliku README, aby uruchomić środowisko w przeglądarce
   - Uwaga: Binder ma ograniczone zasoby i pewne ograniczenia dostępu do sieci

### Obsługa GPU w zaawansowanych lekcjach

W późniejszych lekcjach akceleracja GPU przynosi znaczne korzyści:

- **Azure Data Science VM:** Użyj maszyn wirtualnych serii NC z obsługą GPU
- **Azure Machine Learning:** Korzystaj z funkcji notatników z obliczeniami GPU
- **Google Colab:** Prześlij notatniki pojedynczo (oferuje bezpłatną obsługę GPU)

### Programowanie aplikacji quizowej

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Instrukcje dotyczące testowania

To repozytorium edukacyjne skupia się na treściach dydaktycznych, a nie na testowaniu oprogramowania. Nie ma w nim tradycyjnego zestawu testów.

### Metody weryfikacji:

1. **Notatniki Jupyter:** Uruchamiaj komórki kolejno, aby sprawdzić, czy przykładowy kod działa
2. **Testowanie aplikacji quizowej:** Testowanie ręczne za pomocą serwera programistycznego
3. **Weryfikacja tłumaczeń:** Sprawdź przetłumaczone treści w folderze `translations/` folderze
4. **Lintowanie aplikacji quizowej:** `npm run lint` w `etc/quiz-app/`

### Uruchamianie przykładów kodu:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Styl kodu

### Styl kodu Python

- Standardowe konwencje Pythona stosowane w kodzie edukacyjnym
- Przejrzysty, czytelny kod, w którym nauka ma priorytet nad optymalizacją
- Komentarze wyjaśniające kluczowe zagadnienia
- Przystosowanie do notatników Jupyter: komórki powinny być, w miarę możliwości, samodzielne
- Brak ścisłych wymagań dotyczących lintowania treści lekcji

### JavaScript/Vue.js (aplikacji quizowej)

- Konfiguracja ESLint w `etc/quiz-app/eslint.config.js`
- Uruchom `npm run lint` aby sprawdzić problemy, lub `npm run lint -- --fix` aby je naprawić
- Konwencje Options API Vue 3 z Vite i Node.js 24 LTS
- Architektura oparta na komponentach

### Organizacja plików

```
lessons/
  ├── 0-course-setup/          # Setup instructions
  ├── 1-Intro/                 # Introduction to AI
  ├── 2-Symbolic/              # Symbolic AI
  ├── 3-NeuralNetworks/        # Neural Networks basics
  ├── 4-ComputerVision/        # Computer Vision
  ├── 5-NLP/                   # Natural Language Processing
  ├── 6-Other/                 # Other AI techniques
  ├── 7-Ethics/                # AI Ethics
  └── X-Extras/                # Additional content

etc/
  ├── quiz-app/                # Vue.js quiz application
  └── quiz-src/                # Quiz source files

translations/                  # Multi-language translations
```

## Kompilacja i wdrażanie

### Treści Jupyter

Nie jest wymagany proces kompilacji — notatniki Jupyter są uruchamiane bezpośrednio.

### Aplikacja quizowa

```bash
cd etc/quiz-app

# Development
npm run serve

# Production build
npm run build  # Outputs to etc/quiz-app/dist/

# Deploy to Azure Static Web Apps
# Azure automatically creates GitHub Actions workflow
# See etc/quiz-app/README.md for detailed deployment instructions
```

### Witryna dokumentacji

Repozytorium używa Docsify do obsługi dokumentacji:
- `index.html` pełni funkcję strony startowej
- Kompilacja nie jest wymagana — witryna jest udostępniana bezpośrednio za pośrednictwem GitHub Pages
- Dostęp pod adresem: https://microsoft.github.io/AI-For-Beginners/

## Zasady współtworzenia

### Proces zgłaszania pull requestów

1. **Format tytułu:** Jasne, opisowe tytuły wyjaśniające wprowadzaną zmianę
2. **Wymóg CLA:** Należy podpisać Microsoft CLA (automatyczne sprawdzenie)
3. **Wytyczne dotyczące treści:**
   - Dbaj o edukacyjny charakter treści i podejście przyjazne początkującym
   - Testuj wszystkie przykłady kodu w notatnikach
   - Upewnij się, że notatniki działają od początku do końca
   - Aktualizuj tłumaczenia, jeśli modyfikujesz treści w języku angielskim
4. **Zmiany w aplikacji quizowej:** Uruchom `npm run lint` przed zatwierdzeniem zmian

### Współtworzenie tłumaczeń

- Tłumaczenia są automatyzowane za pomocą GitHub Actions i co-op-translator
- Tłumaczenia ręczne umieszczaj w `translations/<language-code>/`
- Tłumaczenia quizu w `etc/quiz-app/src/assets/translations/`
- Obsługiwane języki: ponad 40 (pełną listę znajdziesz w pliku README)

### Obszary aktywnego współtworzenia

Zobacz `etc/CONTRIBUTING.md` aby sprawdzić aktualne potrzeby:
- Sekcje dotyczące głębokiego uczenia ze wzmocnieniem
- Ulepszenia w zakresie wykrywania obiektów
- Przykłady rozpoznawania nazwanych jednostek
- Przykłady trenowania własnych osadzeń

## Konfiguracja środowiska

### Wymagane zależności

```bash
# Core Python packages (from requirements.txt)
tensorflow==2.17.0
torch (via conda)
torchvision (via conda)
keras==3.5.0
opencv (via conda)
scikit-learn
numpy==1.26
pandas==2.2.2
matplotlib==3.9
jupyter
```

### Zmienne środowiskowe

Do podstawowego użycia nie są wymagane żadne specjalne zmienne środowiskowe.

W przypadku wdrożeń na platformie Azure (aplikacji quizowej):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (ustawiane automatycznie przez Azure)

## Debugowanie i rozwiązywanie problemów

### Częste problemy

**Problem:** Nie można utworzyć środowiska conda
- **Rozwiązanie:** Najpierw zaktualizuj conda: `conda update conda -y`
- Upewnij się, że masz wystarczająco dużo miejsca na dysku (zalecane 50 GB)

**Problem:** Nie znaleziono jądra Jupyter
- **Rozwiązanie:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problem:** GPU nie jest wykrywane w notatnikach
- **Rozwiązanie:** 
  - Sprawdź instalację CUDA: `nvidia-smi`
  - Sprawdź obsługę GPU w PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Sprawdź obsługę GPU w TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problem:** Aplikacja quizowa nie uruchamia się
- **Rozwiązanie:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problem:** Binder przekracza limit czasu lub blokuje pobieranie
- **Rozwiązanie:** Aby uzyskać lepszy dostęp do zasobów, użyj GitHub Codespaces lub konfiguracji lokalnej

### Problemy z pamięcią

Niektóre lekcje wymagają dużej ilości pamięci RAM (zalecane co najmniej 8 GB):
- Do lekcji wymagających dużych zasobów używaj maszyn wirtualnych w chmurze
- Zamknij inne aplikacje podczas trenowania modeli
- Zmniejsz rozmiar partii w notatnikach, jeśli zabraknie pamięci

## Dodatkowe uwagi

### Dla prowadzących kurs

- Zobacz `lessons/0-course-setup/for-teachers.md` wskazówki dotyczące nauczania
- Lekcje są samodzielne i można je realizować po kolei lub wybierać pojedynczo
- Szacowany czas: 12 tygodni po 2 lekcje tygodniowo

### Zasoby chmurowe

- **Azure for Students:** Darmowe środki dostępne dla studentów
- **Microsoft Learn:** Uzupełniające ścieżki nauki, do których linki znajdują się w różnych miejscach
- **Binder:** Bezpłatny, ale oferuje ograniczone zasoby i ma pewne ograniczenia sieciowe

### Opcje uruchamiania kodu

1. **Lokalnie (Zalecane):** Pełna kontrola, najlepsza wydajność, obsługa GPU
2. **GitHub Codespaces:** VS Code w chmurze, dobry do szybkiego dostępu
3. **Binder:** Jupyter w przeglądarce, bezpłatny, ale z ograniczeniami
4. **Azure ML Notebooks:** Rozwiązanie dla przedsiębiorstw z obsługą GPU
5. **Google Colab:** Możliwość bezpłatnego korzystania z GPU; notatniki należy przesyłać pojedynczo

### Praca z notatnikami

- Notatniki są przeznaczone do uruchamiania komórka po komórce w celach edukacyjnych
- Wiele notatników pobiera zbiory danych przy pierwszym uruchomieniu (może to zająć trochę czasu)
- Niektóre modele wymagają GPU, aby czas trenowania był rozsądny
- W miarę możliwości używane są wstępnie wytrenowane modele, aby ograniczyć wymagane zasoby obliczeniowe

### Uwagi dotyczące wydajności

- Późniejsze lekcje z widzenia komputerowego (CNN-y, GAN-y) korzystają z GPU
- Lekcje NLP dotyczące transformatorów mogą wymagać dużej ilości pamięci RAM
- Trenowanie od podstaw jest pouczające, ale czasochłonne
- Przykłady uczenia transferowego skracają czas trenowania

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->