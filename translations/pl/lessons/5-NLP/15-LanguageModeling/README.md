# Modelowanie języka

Osadzenia semantyczne, takie jak Word2Vec i GloVe, są w rzeczywistości pierwszym krokiem w kierunku **modelowania języka** — tworzenia modeli, które w pewien sposób *rozumieją* (lub *reprezentują*) naturę języka.

## [Quiz przed lekcją](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Główna idea modelowania języka polega na trenowaniu modeli na nieoznaczonych zbiorach danych w sposób nienadzorowany. Jest to ważne, ponieważ mamy do dyspozycji ogromne ilości nieoznaczonego tekstu, podczas gdy ilość tekstu oznaczonego zawsze będzie ograniczona nakładem pracy, jaki możemy poświęcić na oznaczanie. Najczęściej możemy tworzyć modele językowe, które potrafią **przewidywać brakujące słowa** w tekście, ponieważ łatwo jest zamaskować losowe słowo w tekście i użyć go jako próbki treningowej.

## Trenowanie osadzeń

W poprzednich przykładach korzystaliśmy z wstępnie wytrenowanych osadzeń semantycznych, ale warto zobaczyć, jak można je trenować. Można zastosować kilka różnych podejść:

* **N-gramy** modelowanie języka z użyciem N-gramów, w którym przewidujemy token na podstawie N poprzednich tokenów (N-gramy)
* **Ciągły worek słów** (CBoW), gdy przewidujemy środkowy token $W_0$ w sekwencji tokenów $W_{-N}$, ..., $W_N$.
* **Skip-gram**, w którym przewidujemy zestaw sąsiednich tokenów {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} na podstawie środkowego tokenu $W_0$.

![ilustracja z artykułu o przekształcaniu słów w wektory](../../../../../translated_images/pl/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Ilustracja z [tego artykułu](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Przykładowe notatniki: trenowanie modelu CBoW

Kontynuuj naukę w następujących notatnikach:

* [Trenowanie CBoW Word2Vec za pomocą TensorFlow](CBoW-TF.ipynb)
* [Trenowanie CBoW Word2Vec za pomocą PyTorch](CBoW-PyTorch.ipynb)

## Trenowanie Word2Vec i FastText za pomocą Gensim

Po samodzielnym napisaniu pętli treningowej wypróbuj bibliotekę, która obsłuży ją za Ciebie. [Trenowanie Word2Vec i FastText za pomocą Gensim](Embeddings-Gensim.ipynb), pierwotnie udostępniony przez @pravin-python, trenuje osadzenia CBoW, skip-gram i FastText na zbiorze AG News. Pozwala badać podobne słowa, wizualizować wektory, zapisywać je i wczytywać ponownie oraz porównywać zamrożone osadzenia z osadzeniami dostrajanymi podczas uczenia klasyfikatora wiadomości.

Użyj Pythona 3.11 lub 3.12 z Gensim 4.4.0. Zainstaluj [wymagania](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) w osobnym środowisku; plik zapewnia zgodne wersje NumPy 1.26.4 i SciPy 1.17.1. Pełne uruchomienia na CPU w Linuksie w Dockerze 2026-12-12 trwały 143 sekundy w Pythonie 3.11.18 i 151 sekund w Pythonie 3.12.16, przy limicie czterech procesorów oraz domyślnych ustawieniach danych i trenowania. Są to wyniki pomiarów, a nie limity czasu; na innych maszynach może to potrwać dłużej. W notatniku wyjaśniono, jak obsługiwane są artykuły, w których nie znaleziono żadnych znanych słów.

## Podsumowanie

W poprzedniej lekcji widzieliśmy, że osadzenia słów działają jak magia! Teraz wiemy, że trenowanie osadzeń słów nie jest bardzo skomplikowanym zadaniem i w razie potrzeby powinniśmy móc trenować własne osadzenia słów dla tekstów z konkretnej dziedziny. 

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Powtórka i samodzielna nauka

* [Oficjalny samouczek PyTorch dotyczący modelowania języka](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Oficjalny samouczek TensorFlow dotyczący trenowania modelu Word2Vec](https://www.TensorFlow.org/tutorials/text/word2vec).
* Zobacz [dokumentację Gensim Word2Vec](https://radimrehurek.com/gensim/models/word2vec.html) zawierającą parametry trenowania tej biblioteki.

## 🚀 [Zadanie: trenowanie modelu Skip-Gram](lab/README.md)

W laboratorium zachęcamy do zmodyfikowania kodu z tej lekcji, aby zamiast CBoW trenować model skip-gram. [Szczegóły](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->