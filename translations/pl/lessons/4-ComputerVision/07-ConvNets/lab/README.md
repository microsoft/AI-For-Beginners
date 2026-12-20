# Klasyfikacja ras zwierząt domowych

Zadanie laboratoryjne z [programu nauczania AI dla początkujących](https://github.com/microsoft/ai-for-beginners).

## Zadanie

Wyobraź sobie, że musisz opracować aplikację dla hotelu dla zwierząt, która będzie katalogować wszystkie zwierzęta. Jedną z jej przydatnych funkcji byłoby automatyczne rozpoznawanie rasy na podstawie zdjęcia. Można to skutecznie zrobić za pomocą sieci neuronowych.

Musisz wytrenować konwolucyjną sieć neuronową, aby klasyfikowała różne rasy kotów i psów, korzystając z zestawu **Pet Faces** — zbioru danych

## Zbiór danych

Użyjemy zestawu [Oxford-IIIT Pet Dataset](https://www.robots.ox.ac.uk/~vgg/data/pets/), który zawiera obrazy 37 różnych ras psów i kotów.

![Zbiór danych, z którym będziemy pracować](../../../../../../translated_images/pl/data.50b2a9d5484bdbf0.webp)

Aby pobrać zbiór danych, użyj tego fragmentu kodu:

```python
!wget https://thor.robots.ox.ac.uk/~vgg/data/pets/images.tar.gz
!tar xfz images.tar.gz
!rm images.tar.gz
```

**Uwaga:** Obrazy w zbiorze danych Oxford-IIIT Pet Dataset są uporządkowane według nazw plików (np. `Abyssinian_1.jpg`, `Bengal_2.jpg`). Notatnik zawiera kod, który porządkuje te obrazy w podkatalogach odpowiadających poszczególnym rasom, co ułatwia klasyfikację.

## Rozpoczęcie pracy z notatnikiem

Rozpocznij laboratorium, otwierając [PetFaces.ipynb](PetFaces.ipynb)

## Podsumowanie

Udało Ci się rozwiązać stosunkowo złożony problem klasyfikacji obrazów od podstaw! Było całkiem sporo klas, a mimo to udało Ci się uzyskać zadowalającą dokładność! Warto też mierzyć dokładność top-k, ponieważ niektóre klasy łatwo pomylić, nawet jeśli ludziom wydają się wyraźnie różne.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->