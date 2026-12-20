# Reprezentowanie tekstu jako tensorów

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Klasyfikacja tekstu

W pierwszej części tej sekcji skupimy się na **zadaniu klasyfikacji tekstu** . Użyjemy zbioru danych [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) , który zawiera artykuły prasowe, takie jak poniższy:

* Kategoria: Nauki/ścisłe/Technologia
* Tytuł: Firma z Kentucky otrzymuje grant na badania nad peptydami (AP)
* Treść: AP — Firma założona przez badacza chemii na University of Louisville otrzymała grant na opracowanie...

Naszym celem będzie sklasyfikowanie wiadomości w jednej z kategorii na podstawie jej tekstu.

## Reprezentowanie tekstu

Jeśli chcemy rozwiązywać zadania z przetwarzania języka naturalnego ((NLP)) za pomocą sieci neuronowych, potrzebujemy sposobu na reprezentowanie tekstu jako tensorów. Komputery już teraz przedstawiają znaki tekstowe jako liczby, które za pomocą kodowań takich jak ASCII lub UTF-8 są mapowane na czcionki wyświetlane na ekranie.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/pl/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Źródło obrazu](https://www.seobility.net/en/wiki/ASCII)

Jako ludzie rozumiemy, co reprezentuje każda litera **i co oznacza**, oraz jak wszystkie znaki łączą się, tworząc słowa zdania. Komputery same z siebie nie mają jednak takiego rozumienia, więc sieć neuronowa musi nauczyć się znaczenia podczas treningu.

Dlatego do reprezentowania tekstu możemy zastosować różne podejścia:

* **Reprezentacja na poziomie znaków**, — reprezentujemy tekst, traktując każdy znak jako liczbę. Jeśli w naszym korpusie tekstowym mamy *C* różnych znaków, słowo *Hello* zostałoby przedstawione jako tensor 5x*C* . Każda litera odpowiadałaby kolumnie tensora w kodowaniu one-hot.
* **Reprezentacja na poziomie słów**, — tworzymy **słownik** wszystkich słów w tekście, a następnie przedstawiamy je za pomocą kodowania one-hot. To podejście jest nieco lepsze, ponieważ każda litera z osobna nie ma większego znaczenia, a użycie pojęć semantycznych wyższego poziomu — słów — upraszcza zadanie sieci neuronowej. Jednak ze względu na duży rozmiar słownika musimy radzić sobie z rzadkimi tensorami o wysokim wymiarze.

Niezależnie od sposobu reprezentacji najpierw musimy przekształcić tekst w sekwencję **tokenów**, , z których każdy może być znakiem, słowem, a czasem nawet częścią słowa. Następnie przekształcamy token w liczbę, zazwyczaj korzystając ze **słownika**, , a tę liczbę można podać na wejście sieci neuronowej za pomocą kodowania one-hot.

## N-gramy

W języku naturalnym dokładne znaczenie słów można określić tylko na podstawie kontekstu. Na przykład znaczenia wyrażeń *sieć neuronowa* i *sieć rybacka* są zupełnie różne. Jednym ze sposobów uwzględnienia tego jest zbudowanie modelu na parach słów i potraktowanie ich jako oddzielnych tokenów słownika. W ten sposób zdanie *I like to go fishing* zostanie przedstawione jako następująca sekwencja tokenów: *I like*, *like to*, *to go*, *go fishing*. Problem z tym podejściem polega na tym, że rozmiar słownika znacznie rośnie, a kombinacje takie jak *go fishing* i *go shopping* są reprezentowane przez różne tokeny, które nie mają ze sobą żadnego podobieństwa semantycznego, mimo że zawierają ten sam czasownik.  

W niektórych przypadkach możemy również użyć tri-gramów — kombinacji trzech słów. Takie podejście często nazywa się **n-gramami**. . Warto też stosować n-gramy w reprezentacji na poziomie znaków; w takim przypadku będą one w przybliżeniu odpowiadać różnym sylabom.

## Model worka słów i TF/IDF

Rozwiązując zadania takie jak klasyfikacja tekstu, musimy umieć przedstawić tekst za pomocą wektora o stałym rozmiarze, który wykorzystamy jako dane wejściowe dla końcowego klasyfikatora gęstego. Jednym z najprostszych sposobów jest połączenie reprezentacji poszczególnych słów, na przykład przez ich dodanie. Jeśli dodamy kodowania one-hot każdego słowa, otrzymamy wektor częstości określający, ile razy każde słowo występuje w tekście. Taką reprezentację tekstu nazywamy **modelem worka słów** ((BoW)).

<img src="../../../../../translated_images/pl/bow.3811869cff59368d.webp" width="90%"/>

> Obraz autora

Model BoW zasadniczo pokazuje, które słowa występują w tekście i jak często, co może być dobrą wskazówką dotyczącą jego tematyki. Na przykład w artykule o polityce prawdopodobnie pojawią się takie słowa jak *prezydent* i *kraj*, , podczas gdy w publikacji naukowej znajdziemy raczej słowa takie jak *zderzacz*, *odkryty*, itp. Częstości słów mogą więc być dobrą wskazówką dotyczącą treści tekstu.

Problem z modelem BoW polega na tym, że niektóre często występujące słowa, takie jak *i*, *jest*, itp., pojawiają się w większości tekstów i mają najwyższą częstość, przez co przesłaniają słowa naprawdę istotne. Możemy zmniejszyć wagę tych słów, uwzględniając częstość ich występowania w całym zbiorze dokumentów. To główna idea podejścia TF/IDF, które omówiono dokładniej w notatnikach dołączonych do tej lekcji.

Żadne z tych podejść nie pozwala jednak w pełni uwzględnić **semantyki** tekstu. Potrzebujemy do tego bardziej zaawansowanych modeli sieci neuronowych, które omówimy w dalszej części tej sekcji.

## ✍️ Ćwiczenia: reprezentacja tekstu

Kontynuuj naukę, korzystając z następujących notatników:

* [Reprezentacja tekstu w PyTorch](TextRepresentationPyTorch.ipynb)
* [Reprezentacja tekstu w TensorFlow](TextRepresentationTF.ipynb)

## Podsumowanie

Dotychczas poznaliśmy techniki, które mogą przypisywać różne wagi słowom na podstawie ich częstości. Nie potrafią one jednak reprezentować znaczenia ani kolejności. Jak powiedział słynny lingwista J. R. Firth w 1935 roku: „Pełne znaczenie słowa zawsze zależy od kontekstu, a żadnego badania znaczenia poza kontekstem nie można traktować poważnie”. W dalszej części kursu dowiemy się, jak uchwycić informacje kontekstowe w tekście za pomocą modelowania języka.

## 🚀 Wyzwanie

Wypróbuj inne ćwiczenia wykorzystujące model worka słów i różne modele danych. Inspiracją może być ta [konkurencja na Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Powtórka i samodzielna nauka

Ćwicz umiejętności korzystania z wektorów osadzeń tekstu i technik worka słów na [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Zadanie: notatniki](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->