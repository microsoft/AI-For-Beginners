# Trenowanie modelu Skip-Gram

Zadanie laboratoryjne z programu nauczania [AI dla początkujących](https://github.com/microsoft/ai-for-beginners).

## Zadanie

W tym ćwiczeniu podejmiesz wyzwanie wytrenowania modelu Word2Vec z użyciem techniki Skip-Gram. Wytrenuj sieć z warstwą osadzeń, aby przewidywała sąsiednie słowa w oknie Skip-Gram o szerokości $N$tokenów. Możesz użyć [kodu z tej lekcji](../CBoW-TF.ipynb)i nieco go zmodyfikować.

## Zbiór danych

Możesz użyć dowolnej książki. Wiele bezpłatnych tekstów znajdziesz na [Project Gutenberg](https://www.gutenberg.org/), na przykład tutaj znajdziesz bezpośredni link do [Alicji w Krainie Czarów](https://www.gutenberg.org/files/11/11-0.txt)) autorstwa Lewisa Carrolla. Możesz też skorzystać ze sztuk Szekspira, które możesz pobrać za pomocą poniższego kodu:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## Odkrywaj!

Jeśli masz czas i chcesz zgłębić temat, spróbuj zbadać kilka kwestii:

* Jak rozmiar osadzeń wpływa na wyniki?
* Jak różne style tekstu wpływają na wynik?
* Wybierz kilka bardzo różnych typów słów i ich synonimy, uzyskaj ich reprezentacje wektorowe, zastosuj PCA, aby zredukować liczbę wymiarów do 2, i przedstaw je na wykresie 2D. Czy dostrzegasz jakieś wzorce?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->