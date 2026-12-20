# Klasyfikacja zwierząt domowych z Oksfordu z wykorzystaniem uczenia transferowego

Zadanie laboratoryjne z programu nauczania [AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Zadanie

Wyobraź sobie, że musisz opracować aplikację dla żłobka dla zwierząt, która będzie katalogować wszystkie zwierzęta. Jedną z jej wspaniałych funkcji byłoby automatyczne rozpoznawanie rasy na podstawie zdjęcia. W tym zadaniu wykorzystamy uczenie transferowe do klasyfikowania zdjęć prawdziwych zwierząt z [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) zbioru danych pets.

## Zbiór danych

Wykorzystamy oryginalny [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) zbiór danych pets, który zawiera 37 różnych ras psów i kotów.

Aby pobrać zbiór danych, użyj tego fragmentu kodu:

```python
!wget https://www.robots.ox.ac.uk/~vgg/data/pets/data/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

## Rozpoczęcie pracy z notebookiem

Rozpocznij laboratorium, otwierając [OxfordPets.ipynb](OxfordPets.ipynb)

## Wnioski

Uczenie transferowe i wstępnie wytrenowane sieci pozwalają stosunkowo łatwo rozwiązywać rzeczywiste problemy klasyfikacji obrazów. Jednak wstępnie wytrenowane sieci dobrze działają na obrazach podobnego rodzaju, a jeśli zaczniemy klasyfikować bardzo różne obrazy (np. obrazy medyczne), prawdopodobnie uzyskamy znacznie gorsze wyniki.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->