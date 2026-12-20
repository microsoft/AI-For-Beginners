# Przykłady AI dla początkujących

Witamy! Ten katalog zawiera proste, samodzielne przykłady, które pomogą Ci rozpocząć naukę sztucznej inteligencji i uczenia maszynowego. Każdy przykład jest przygotowany z myślą o początkujących i zawiera szczegółowe komentarze oraz objaśnienia krok po kroku.

## 📚 Przegląd przykładów

| Przykład | Opis | Poziom trudności | Wymagania wstępne |
|---------|-------------|------------|---------------|
| [Witaj, świecie AI](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/01-hello-ai-world.py) | Twój pierwszy program AI — proste rozpoznawanie wzorców | ⭐ Początkujący | Podstawy Pythona |
| [Prosta sieć neuronowa](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/02-simple-neural-network.py) | Zbuduj sieć neuronową od podstaw | ⭐⭐ Początkujący+ | Python, podstawy matematyki |
| [Klasyfikator obrazów](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/03-image-classifier.ipynb) | Klasyfikuj obrazy za pomocą wstępnie wytrenowanego modelu | ⭐⭐ Początkujący+ | Python, numpy |
| [Analiza sentymentu tekstu](https://github.com/microsoft/AI-For-Beginners/blob/main/examples/04-text-sentiment.py) | Analizuj sentyment tekstu (pozytywny/negatywny) | ⭐⭐ Początkujący+ | Python |

## 🚀 Pierwsze kroki

### Wymagania wstępne

Upewnij się, że masz zainstalowanego Pythona (Zalecana wersja 3.8 lub nowsza). Zainstaluj wymagane pakiety:

```bash
# For Python scripts
pip install numpy

# For Jupyter notebooks (image classifier)
pip install jupyter numpy pillow tensorflow
```

Możesz też użyć środowiska conda z głównego programu nauczania:

```bash
conda env create --name ai4beg --file ../environment.yml
conda activate ai4beg
```

### Uruchamianie przykładów

**W przypadku skryptów Pythona (pliki .py):**
```bash
python 01-hello-ai-world.py
```

**W przypadku notatników Jupyter (pliki .ipynb):**
```bash
jupyter notebook 03-image-classifier.ipynb
```

## 📖 Ścieżka nauki

Zalecamy przerabianie przykładów w podanej kolejności:

1. **Zacznij od „Hello AI World"** - Poznaj podstawy rozpoznawania wzorców
2. **Zbuduj prostą sieć neuronową** - Dowiedz się, jak działają sieci neuronowe
3. **Wypróbuj klasyfikator obrazów** - Zobacz AI w działaniu na prawdziwych obrazach
4. **Przeanalizuj sentyment tekstu** - Poznaj przetwarzanie języka naturalnego

## 💡 Wskazówki dla początkujących

- **Uważnie czytaj komentarze w kodzie** - Wyjaśniają działanie każdej linijki
- **Eksperymentuj!** - Spróbuj zmieniać wartości i obserwuj, co się stanie
- **Nie przejmuj się, jeśli nie rozumiesz wszystkiego** - Nauka wymaga czasu
- **Zadawaj pytania** - Skorzystaj z [forum dyskusyjnego](https://github.com/microsoft/AI-For-Beginners/discussions)

## 🔗 Kolejne kroki

Po ukończeniu tych przykładów zapoznaj się z pełnym programem nauczania:
- [Wprowadzenie do AI](../lessons/1-Intro/README.md)
- [Sieci neuronowe](../lessons/3-NeuralNetworks/README.md)
- [Widzenie komputerowe](../lessons/4-ComputerVision/README.md)
- [Przetwarzanie języka naturalnego](../lessons/5-NLP/README.md)

## 🤝 Współtworzenie

Przydały Ci się te przykłady? Pomóż nam je ulepszyć:
- Zgłaszaj problemy lub proponuj ulepszenia
- Dodawaj kolejne przykłady dla początkujących
- Ulepszaj dokumentację i komentarze

---

*Pamiętaj: każdy ekspert był kiedyś początkujący. Przyjemnej nauki!! 🎓*

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->