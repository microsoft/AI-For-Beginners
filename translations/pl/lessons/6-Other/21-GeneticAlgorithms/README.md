# Algorytmy genetyczne

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Algorytmy genetyczne** (AG) opierają się na **podejściu ewolucyjnym** do AI, w którym populacja potencjalnych rozwiązań ewoluuje w poszukiwaniu dobrego rozwiązania. Algorytmy genetyczne nie gwarantują optymalnego wyniku. Metoda została zaproponowana w 1975 roku przez [Johna Henry’ego Hollanda](https://wikipedia.org/wiki/John_Henry_Holland).

Algorytmy genetyczne opierają się na następujących założeniach:

* Poprawne rozwiązania problemu można przedstawić jako **geny**
* **Krzyżowanie** pozwala łączyć dwa rozwiązania, aby uzyskać nowe poprawne rozwiązanie
* **Selekcja** służy do wybierania bardziej optymalnych rozwiązań za pomocą pewnej **funkcji przystosowania**
* **Mutacje** są wprowadzane, aby zaburzyć optymalizację i pomóc nam wydostać się z minimum lokalnego

Aby zaimplementować algorytm genetyczny, potrzebujesz:

 * Znaleźć sposób kodowania rozwiązań naszego problemu za pomocą **genów** g&in;&Gamma;
 * Dla zbioru genów &Gamma; należy zdefiniować **funkcję przystosowania** fit: &Gamma;&rightarrow;**R**. Mniejsze wartości funkcji odpowiadają lepszym rozwiązaniom.
 * Zdefiniować **krzyżowanie** mechanizm łączenia dwóch genów w celu uzyskania nowego poprawnego rozwiązania; krzyżowanie: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Zdefiniować **mutację** mechanizm mutacji: &Gamma;&rightarrow;&Gamma;.

W wielu przypadkach krzyżowanie i mutacja to dość proste algorytmy przekształcające geny w sekwencje liczbowe lub wektory bitowe.

Konkretna implementacja algorytmu genetycznego może się różnić w zależności od przypadku, ale ogólna struktura jest następująca:

1. Wybierz początkową populację G&subset;&Gamma;
2. Losowo wybierz jedną z operacji, które zostaną wykonane na tym etapie: krzyżowanie lub mutację
3. **Krzyżowanie**:
  * Losowo wybierz dwa geny g<sub>1</sub>, g<sub>2</sub> &in; G
  * Oblicz krzyżowanie g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Jeśli fit(g)<fit(g<sub>1</sub>) lub fit(g)<fit(g<sub>2</sub>) - zastąp odpowiedni gen w populacji przez g.
4. **Mutacja** - wybierz losowy gen g&in;G i zastąp go przez mutate(g)
5. Powtarzaj od kroku 2, aż uzyskamy dostatecznie małą wartość fit lub osiągniemy limit liczby kroków.

## Typowe zadania

Do zadań zwykle rozwiązywanych za pomocą algorytmów genetycznych należą:

1. Optymalizacja harmonogramów
1. Optymalne pakowanie
1. Optymalne cięcie
1. Przyspieszanie przeszukiwania wyczerpującego

## ✍️ Ćwiczenia: algorytmy genetyczne

Kontynuuj naukę w następujących notatnikach:

Przejdź do [tego notatnika](Genetic.ipynb) aby zobaczyć dwa przykłady zastosowania algorytmów genetycznych:

1. Sprawiedliwy podział skarbu
1. Problem ośmiu hetmanów

## Podsumowanie

Algorytmy genetyczne służą do rozwiązywania wielu problemów, w tym problemów logistycznych i problemów przeszukiwania. Dziedzina ta czerpie inspirację z badań łączących psychologię i informatykę. 

## 🚀 Wyzwanie

„Algorytmy genetyczne są proste w implementacji, ale trudno zrozumieć ich działanie.” [źródło](https://wikipedia.org/wiki/Genetic_algorithm) Poszukaj implementacji algorytmu genetycznego, na przykład rozwiązującego łamigłówkę Sudoku, i wyjaśnij, jak działa, za pomocą szkicu lub schematu blokowego.

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Powtórka i samodzielna nauka

Obejrzyj [ten świetny film](https://www.youtube.com/watch?v=qv6UVOQ0F44) o tym, jak komputer może nauczyć się grać w Super Mario przy użyciu sieci neuronowych trenowanych algorytmami genetycznymi. Więcej o tym, jak komputer uczy się grać w takie gry, dowiemy się [w następnej sekcji](../22-DeepRL/README.md).

## [Zadanie: równanie diofantyczne](Diophantine.ipynb)

Twoim celem jest rozwiązanie tak zwanego **równania diofantycznego** - równania o całkowitych pierwiastkach. Rozważmy na przykład równanie a+2b+3c+4d=30. Musisz znaleźć całkowite pierwiastki spełniające to równanie.

*To zadanie jest inspirowane [tym wpisem](https://habr.com/post/128704/).*

Wskazówki:

1. Możesz przyjąć, że pierwiastki należą do przedziału [0;30]
1. Jako gen rozważ użycie listy wartości pierwiastków

Użyj [Diophantine.ipynb](Diophantine.ipynb) jako punktu wyjścia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->