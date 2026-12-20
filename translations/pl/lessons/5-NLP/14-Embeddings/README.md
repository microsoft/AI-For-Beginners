# Osadzenia

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Podczas trenowania klasyfikatorów opartych na BoW lub TF/IDF pracowaliśmy na wysokowymiarowych wektorach worka słów o długości `vocab_size`, jawnie przekształcając wektory reprezentacji pozycyjnej o niskim wymiarze w rzadką reprezentację jednokodową. Reprezentacja jednokodowa nie jest jednak oszczędna pod względem pamięci. Ponadto każde słowo jest traktowane niezależnie, tzn. wektory zakodowane jednokodowo nie wyrażają podobieństwa semantycznego między słowami.

Celem **osadzania** jest reprezentowanie słów za pomocą gęstych wektorów o niższym wymiarze, które w pewien sposób odzwierciedlają znaczenie semantyczne słowa. Później omówimy, jak tworzyć znaczące osadzenia słów, ale na razie potraktujmy osadzenia po prostu jako sposób na zmniejszenie wymiarowości wektora słowa.

Warstwa osadzająca przyjmuje więc słowo jako dane wejściowe i zwraca wektor wyjściowy o określonym `embedding_size`. Pod pewnym względem jest bardzo podobna do warstwy `Linear` , ale zamiast przyjmować wektor zakodowany jednokodowo, może przyjmować jako dane wejściowe numer słowa, dzięki czemu unikamy tworzenia dużych wektorów zakodowanych jednokodowo.

Używając warstwy osadzającej jako pierwszej warstwy w sieci klasyfikatora, możemy przejść od worka słów do modelu **worka osadzeń** , w którym najpierw przekształcamy każde słowo w tekście w odpowiadające mu osadzenie, a następnie obliczamy pewną funkcję agregującą dla wszystkich tych osadzeń, na przykład `sum`, `average` lub `max`.  

![Ilustracja przedstawia klasyfikator z warstwą osadzającą dla pięciu słów w sekwencji.](../../../../../translated_images/pl/embedding-classifier-example.b77f021a7ee67eee.webp)

> Ilustracja autorstwa autora

## ✍️ Ćwiczenia: osadzenia

Kontynuuj naukę, korzystając z następujących notatników:
* [Osadzenia w PyTorch](EmbeddingsPyTorch.ipynb)
* [Osadzenia w TensorFlow](EmbeddingsTF.ipynb)

## Osadzenia semantyczne: Word2Vec

Warstwa osadzająca uczyła się mapować słowa na reprezentacje wektorowe, jednak ta reprezentacja nie musiała mieć dużego znaczenia semantycznego. Warto byłoby nauczyć się takiej reprezentacji wektorowej, w której podobne słowa lub synonimy odpowiadają wektorom położonym blisko siebie pod względem pewnej odległości wektorowej (np. odległości euklidesowej).

Aby to osiągnąć, musimy w określony sposób wstępnie wytrenować model osadzania na dużym zbiorze tekstów. Jedna z metod trenowania osadzeń semantycznych nazywa się [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Opiera się ona na dwóch głównych architekturach służących do tworzenia rozproszonych reprezentacji słów:

 - **Ciągły worek słów** (CBoW) — w tej architekturze trenujemy model tak, aby przewidywał słowo na podstawie otaczającego je kontekstu. Dla n-gramu $(W_{-2},W_{-1},W_0,W_1,W_2)$celem modelu jest przewidzenie $W_0$ na podstawie $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** odwraca zadanie CBoW: wykorzystuje bieżące słowo do przewidywania słów w otaczającym je kontekście.

CBoW działa szybciej, natomiast skip-gram działa wolniej, ale lepiej reprezentuje rzadko występujące słowa.

![Ilustracja przedstawia algorytmy CBoW i Skip-Gram przekształcające słowa w wektory.](../../../../../translated_images/pl/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Ilustracja pochodzi z [tego artykułu](https://arxiv.org/pdf/1301.3781.pdf)

Wstępnie wytrenowane osadzenia Word2Vec (oraz inne podobne modele, takie jak GloVe,) mogą również zastąpić warstwę osadzającą w sieciach neuronowych. Musimy jednak uwzględnić słownictwo, ponieważ słownictwo użyte do wstępnego trenowania Word2Vec/GloVe prawdopodobnie różni się od słownictwa w naszym korpusie tekstowym. Zajrzyj do powyższych notatników, aby zobaczyć, jak rozwiązać ten problem.

## Osadzenia kontekstowe

Jednym z głównych ograniczeń tradycyjnych, wstępnie wytrenowanych reprezentacji osadzeń, takich jak Word2Vec, jest problem rozróżniania znaczeń słów. Wstępnie wytrenowane osadzenia mogą uchwycić część znaczenia słów w kontekście, ale każde możliwe znaczenie danego słowa jest zakodowane w tym samym osadzeniu. Może to powodować problemy w modelach wykorzystujących te osadzenia, ponieważ wiele słów, takich jak „play”, ma różne znaczenia w zależności od kontekstu, w którym są używane.

Na przykład słowo „play” ma zupełnie inne znaczenie w tych dwóch zdaniach:

- Poszedłem na **spektakl** do teatru.
- John chce **pobawić się** z przyjaciółmi.

Powyższe wstępnie wytrenowane osadzenia reprezentują oba te znaczenia słowa „play” za pomocą tego samego osadzenia. Aby przezwyciężyć to ograniczenie, musimy tworzyć osadzenia na podstawie **modelu językowego**, , który jest trenowany na dużym korpusie tekstów i *wie* , jak łączyć słowa w różnych kontekstach. Omówienie osadzeń kontekstowych wykracza poza zakres tego samouczka, ale wrócimy do nich, gdy później na kursie będziemy omawiać modele językowe.

## Podsumowanie

W tej lekcji dowiedziałeś się, jak tworzyć i wykorzystywać warstwy osadzające w TensorFlow i PyTorch, aby lepiej odzwierciedlać znaczenie semantyczne słów.

## 🚀 Wyzwanie

Word2Vec wykorzystano w ciekawych zastosowaniach, między innymi do generowania tekstów piosenek i poezji. Zajrzyj do [tego artykułu](https://www.politetype.com/blog/word2vec-color-poems) , w którym autor wyjaśnia, jak wykorzystał Word2Vec do generowania poezji. Obejrzyj też [ten film Dana Shiffmanna](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) , aby poznać inne wyjaśnienie tej techniki. Następnie spróbuj zastosować te techniki do własnego korpusu tekstowego, być może pobranego z Kaggle.

## Dodatkowe zadanie (opcjonalne): porównaj osadzenia na własnym komputerze

Jeśli chcesz zestawić nowoczesny model osadzania ze zwykłym workiem słów, wypróbuj opcjonalne laboratorium [Porównywanie osadzeń za pomocą modelu lokalnego](../../X-Extras/X4-Embeddings/README.md) . Uruchamia ono mały model Foundry Local na Twoim komputerze, nie wymaga konta ani klucza i pobiera około 495 MB danych tylko wtedy, gdy wyrazisz zgodę. Żadna inna część kursu od niego nie zależy.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Powtórka i samodzielna nauka

Przeczytaj ten artykuł o Word2Vec: [Efektywne szacowanie reprezentacji słów w przestrzeni wektorowej](https://arxiv.org/pdf/1301.3781.pdf)

## [Zadanie: notatniki](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->