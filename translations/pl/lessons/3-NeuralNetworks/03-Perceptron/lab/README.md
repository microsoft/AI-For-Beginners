# Klasyfikacja wieloklasowa za pomocą perceptronu

Zadanie laboratoryjne z [Programu nauczania AI dla początkujących](https://github.com/microsoft/ai-for-beginners).

## Zadanie

Korzystając z kodu opracowanego w tej lekcji do binarnej klasyfikacji odręcznie napisanych cyfr ze zbioru MNIST, utwórz klasyfikator wieloklasowy, który będzie rozpoznawał dowolną cyfrę. Oblicz dokładność klasyfikacji na zbiorze treningowym i testowym oraz wyświetl macierz pomyłek.

## Wskazówki

1. Dla każdej cyfry utwórz zbiór danych dla klasyfikatora binarnego „ta cyfra kontra wszystkie pozostałe cyfry”
1. Wytrenuj 10 różnych perceptronów do klasyfikacji binarnej (po jednym dla każdej cyfry)
1. Zdefiniuj funkcję, która będzie klasyfikować cyfrę wejściową

> **Wskazówka**: Jeśli połączymy wagi wszystkich 10 perceptronów w jedną macierz, powinniśmy móc zastosować wszystkie 10 perceptronów do cyfr wejściowych za pomocą jednego mnożenia macierzy. Najbardziej prawdopodobną cyfrę można wtedy znaleźć, po prostu stosując operację `argmax` na wyjściu.

## Uruchamianie notatnika

Rozpocznij laboratorium, otwierając [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->