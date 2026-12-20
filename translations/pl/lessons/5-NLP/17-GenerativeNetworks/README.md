# Sieci generatywne

## [Quiz przed zajęciami](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Rekurencyjne sieci neuronowe (RNN) i ich warianty z komórkami wyposażonymi w bramki, takie jak komórki pamięci długookresowej (LSTM) i jednostki z bramkami (GRU) zapewniały mechanizm modelowania języka, ponieważ potrafią uczyć się kolejności słów i przewidywać następne słowo w sekwencji. Dzięki temu możemy używać RNN do **zadań generatywnych**, takich jak zwykłe generowanie tekstu, tłumaczenie maszynowe, a nawet tworzenie podpisów do obrazów.

> ✅ Pomyśl o wszystkich sytuacjach, w których korzystasz z zadań generatywnych, takich jak uzupełnianie tekstu podczas pisania. Poszukaj informacji o swoich ulubionych aplikacjach, aby sprawdzić, czy wykorzystują RNN.

W architekturze RNN omawianej w poprzednim module każda jednostka RNN generowała następny stan ukryty jako wynik. Możemy jednak dodać kolejne wyjście do każdej jednostki rekurencyjnej, co pozwoliłoby nam wygenerować **sekwencję** (o długości równej długości oryginalnej sekwencji). Ponadto możemy używać jednostek RNN, które nie przyjmują danych wejściowych na każdym kroku, lecz otrzymują tylko początkowy wektor stanu, a następnie generują sekwencję wyników.

Pozwala to tworzyć różne architektury sieci neuronowych, które przedstawiono na poniższym rysunku:

![Ilustracja przedstawiająca popularne wzorce rekurencyjnych sieci neuronowych.](../../../../../translated_images/pl/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Obraz z wpisu na blogu [Nieprawdopodobna skuteczność rekurencyjnych sieci neuronowych](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) autorstwa [Andrej Karpaty](http://karpathy.github.io/)

* **Jeden do jednego** to tradycyjna sieć neuronowa z jednym wejściem i jednym wyjściem
* **Jeden do wielu** to architektura generatywna, która przyjmuje jedną wartość wejściową i generuje sekwencję wartości wyjściowych. Na przykład, jeśli chcemy wytrenować **sieć do tworzenia podpisów do obrazów** generującą tekstowy opis obrazu, możemy podać obraz jako dane wejściowe, przepuścić go przez CNN, aby uzyskać stan ukryty, a następnie użyć łańcucha jednostek rekurencyjnych do generowania podpisu słowo po słowie
* **Wiele do jednego** odpowiada architekturom RNN opisanym w poprzednim module, takim jak klasyfikacja tekstu
* **Wiele do wielu**, lub **sekwencja do sekwencji** odpowiada zadaniom takim jak **tłumaczenie maszynowe**, w którym pierwsza sieć RNN zbiera wszystkie informacje z sekwencji wejściowej w stanie ukrytym, a drugi łańcuch RNN rozwija ten stan w sekwencję wyjściową.

W tym module skupimy się na prostych modelach generatywnych, które pomagają generować tekst. Dla uproszczenia użyjemy tokenizacji na poziomie znaków.

Wytrenujemy tę sieć RNN do generowania tekstu krok po kroku. Na każdym kroku podamy sekwencję znaków o długości `nchars`, a następnie poprosimy sieć o wygenerowanie następnego znaku wyjściowego dla każdego znaku wejściowego:

![Ilustracja przedstawiająca przykład generowania przez RNN słowa „HELLO”.](../../../../../translated_images/pl/rnn-generate.56c54afb52f9781d.webp)

Podczas generowania tekstu (w czasie wnioskowania), zaczynamy od pewnego **tekstu początkowego**, który jest przetwarzany przez komórki RNN w celu wygenerowania stanu pośredniego, a następnie na jego podstawie rozpoczyna się generowanie. Generujemy po jednym znaku i przekazujemy stan oraz wygenerowany znak do kolejnej komórki RNN, aby wygenerować następny znak, aż otrzymamy wystarczająco długi tekst.

<img src="../../../../../translated_images/pl/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Obraz autorstwa autora

## ✍️ Ćwiczenia: Sieci generatywne

Kontynuuj naukę, korzystając z następujących notatników:

* [Sieci generatywne w PyTorch](GenerativePyTorch.ipynb)
* [Sieci generatywne w TensorFlow](GenerativeTF.ipynb)

## Miękkie generowanie tekstu i temperatura

Wyjście każdej komórki RNN to rozkład prawdopodobieństwa znaków. Jeśli jako następny znak generowanego tekstu zawsze wybieramy znak o najwyższym prawdopodobieństwie, tekst często może zapętlać się, wciąż powtarzając te same sekwencje znaków, jak w tym przykładzie:

```
today of the second the company and a second the company ...
```

Jeśli jednak przyjrzymy się rozkładowi prawdopodobieństwa następnego znaku, może się okazać, że różnica między kilkoma znakami o najwyższych prawdopodobieństwach nie jest duża, np. prawdopodobieństwo jednego znaku może wynosić 0,2, a innego — 0,19 itd. Na przykład, gdy szukamy następnego znaku w sekwencji '*play*', następnym znakiem może być równie dobrze spacja lub **e** (jak w słowie *player*).

Prowadzi to do wniosku, że wybieranie znaku o wyższym prawdopodobieństwie nie zawsze jest „sprawiedliwe”, ponieważ wybór znaku o drugim najwyższym prawdopodobieństwie również może prowadzić do sensownego tekstu. Rozsądniej jest **losować** znaki z rozkładu prawdopodobieństwa wyznaczonego przez wyjście sieci. Możemy też użyć parametru **temperatury**, który spłaszczy rozkład prawdopodobieństwa, jeśli chcemy zwiększyć losowość, albo go wyostrzy, jeśli chcemy częściej wybierać znaki o najwyższym prawdopodobieństwie.

Sprawdź, jak zaimplementowano to miękkie generowanie tekstu w podlinkowanych wyżej notatnikach.

## Wnioski

Generowanie tekstu może być przydatne samo w sobie, ale największe korzyści daje możliwość generowania tekstu przez RNN na podstawie początkowego wektora cech. Generowanie tekstu jest na przykład wykorzystywane w tłumaczeniu maszynowym (sekwencja do sekwencji; w tym przypadku wektor stanu z *enkodera* służy do generowania lub *dekodowania* przetłumaczonej wiadomości), a także do generowania tekstowego opisu obrazu (— w takim przypadku wektor cech pochodziłby z ekstraktora CNN).

## 🚀 Wyzwanie

Przejdź kilka lekcji w Microsoft Learn na ten temat

* Generowanie tekstu za pomocą [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Quiz po zajęciach](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Powtórka i samodzielna nauka

Oto kilka artykułów, które poszerzą Twoją wiedzę

* Różne podejścia do generowania tekstu z wykorzystaniem łańcuchów Markowa, LSTM i GPT-2: [wpis na blogu](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Przykład generowania tekstu w [dokumentacji Keras](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Zadanie](lab/README.md)

Widzieliśmy, jak generować tekst znak po znaku. W laboratorium poznasz generowanie tekstu na poziomie słów.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->