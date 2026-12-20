# Rekurencyjne sieci neuronowe

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ai/quiz/31)

W poprzednich sekcjach używaliśmy bogatych reprezentacji semantycznych tekstu oraz prostego klasyfikatora liniowego działającego na osadzeniach. Ta architektura pozwala uchwycić zagregowane znaczenie słów w zdaniu, ale nie uwzględnia **kolejności** słów, ponieważ operacja agregacji wykonywana na osadzeniach usuwa tę informację z oryginalnego tekstu. Ponieważ modele te nie potrafią modelować kolejności słów, nie mogą rozwiązywać bardziej złożonych lub niejednoznacznych zadań, takich jak generowanie tekstu czy odpowiadanie na pytania.

Aby uchwycić znaczenie sekwencji tekstu, musimy użyć innej architektury sieci neuronowej, nazywanej **rekurencyjną siecią neuronową**, lub RNN. W RNN przekazujemy zdanie przez sieć po jednym symbolu naraz, a sieć tworzy pewien **stan**, który następnie ponownie przekazujemy do sieci wraz z kolejnym symbolem.

![RNN](../../../../../translated_images/pl/rnn.27f5c29c53d727b5.webp)

> Ilustracja autora

Dla wejściowej sekwencji tokenów X<sub>0</sub>,...,X<sub>n</sub>, RNN tworzy sekwencję bloków sieci neuronowej i trenuje ją kompleksowo za pomocą propagacji wstecznej. Każdy blok sieci przyjmuje parę (X<sub>i</sub>,S<sub>i</sub>) jako dane wejściowe i zwraca S<sub>i+1</sub> w wyniku. Stan końcowy S<sub>n</sub> lub (wyjście Y<sub>n</sub>) jest przekazywane do klasyfikatora liniowego, który generuje wynik. Wszystkie bloki sieci współdzielą te same wagi i są trenowane kompleksowo podczas jednego przebiegu propagacji wstecznej.

Ponieważ wektory stanu S<sub>0</sub>,...,S<sub>n</sub> są przekazywane przez sieć, może ona uczyć się zależności sekwencyjnych między słowami. Na przykład, gdy słowo *nie* pojawi się w dowolnym miejscu sekwencji, sieć może nauczyć się negować pewne elementy wektora stanu, co prowadzi do negacji.

> ✅ Ponieważ wagi wszystkich bloków RNN na powyższym rysunku są współdzielone, tę samą sieć można przedstawić jako jeden blok (po prawej stronie) ze sprzężeniem zwrotnym, które przekazuje wyjściowy stan sieci z powrotem na wejście.

## Budowa komórki RNN

Zobaczmy, jak zorganizowana jest prosta komórka RNN. Przyjmuje poprzedni stan S<sub>i-1</sub> i bieżący symbol X<sub>i</sub> jako dane wejściowe i ma wygenerować wyjściowy stan S<sub>i</sub> (a czasami interesuje nas również inne wyjście Y<sub>i</sub>, jak w przypadku sieci generatywnych).

Prosta komórka RNN zawiera wewnątrz dwie macierze wag: jedna przekształca symbol wejściowy (nazwijmy ją W), a druga przekształca wejściowy stan (H). W takim przypadku wyjście sieci oblicza się jako &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), gdzie &sigma; jest funkcją aktywacji, a b dodatkowym wyrazem wolnym.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/pl/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Ilustracja autora

W wielu przypadkach tokeny wejściowe przed przekazaniem do RNN przechodzą przez warstwę osadzeń, która zmniejsza ich wymiarowość. W takim przypadku, jeśli wymiar wektorów wejściowych wynosi *emb_size*, a wymiar wektora stanu to *hid_size* — rozmiar W wynosi *emb_size*&times;*hid_size*, a rozmiar H wynosi *hid_size*&times;*hid_size*.

## Długa pamięć krótkotrwała (LSTM)

Jednym z głównych problemów klasycznych RNN jest tak zwany problem **zanikających gradientów** . Ponieważ RNN są trenowane kompleksowo podczas jednego przebiegu propagacji wstecznej, trudno im propagować błąd do pierwszych warstw sieci, przez co sieć nie może nauczyć się zależności między odległymi tokenami. Jednym ze sposobów uniknięcia tego problemu jest wprowadzenie **jawnego zarządzania stanem** za pomocą tak zwanych **bramek**. Istnieją dwie dobrze znane architektury tego rodzaju: **długa pamięć krótkotrwała** (LSTM) oraz **jednostka bramkowanego przekaźnika** (GRU).

![Ilustracja przykładowej komórki długiej pamięci krótkotrwałej](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Źródło ilustracji do uzupełnienia

Sieć LSTM jest zorganizowana podobnie do RNN, ale między warstwami przekazywane są dwa stany: właściwy stan C oraz wektor ukryty H. W każdej jednostce wektor ukryty H<sub>i</sub> jest łączony z wejściem X<sub>i</sub>, a oba te elementy sterują tym, co dzieje się ze stanem C, za pomocą **bramek**. Każda bramka jest siecią neuronową z aktywacją sigmoidalną, której (wyjście mieści się w zakresie [0,1]), co można uznać za maskę bitową mnożoną przez wektor stanu. Na powyższym rysunku, od lewej do prawej, znajdują się następujące bramki (od lewej do prawej na powyższym rysunku):

* Bramka **zapominania** przyjmuje wektor ukryty i określa, które składowe wektora C należy zapomnieć, a które zachować.
* Bramka **wejściowa** pobiera pewne informacje z wektorów wejściowego i ukrytego, a następnie dodaje je do stanu.
* Bramka **wyjściowa** przekształca stan za pomocą warstwy liniowej z aktywacją *tanh* , a następnie wybiera niektóre jego składowe przy użyciu wektora ukrytego H<sub>i</sub> , aby utworzyć nowy stan C<sub>i+1</sub>.

Składowe stanu C można traktować jak flagi, które można włączać i wyłączać. Na przykład, gdy napotkamy w sekwencji imię *Alice* , możemy założyć, że odnosi się ono do postaci żeńskiej, i ustawić flagę w stanie informującą, że w zdaniu występuje rzeczownik rodzaju żeńskiego. Gdy następnie napotkamy wyrażenia *i Tom*, , ustawimy flagę informującą o rzeczowniku w liczbie mnogiej. Dzięki manipulowaniu stanem możemy więc rzekomo śledzić właściwości gramatyczne poszczególnych części zdania.

> ✅ Doskonałym źródłem pomagającym zrozumieć działanie LSTM od wewnątrz jest ten świetny artykuł [Zrozumieć sieci LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) autorstwa Christophera Olaha.

## Dwukierunkowe i wielowarstwowe RNN

Omówiliśmy sieci rekurencyjne działające w jednym kierunku, od początku sekwencji do jej końca. Wydaje się to naturalne, ponieważ przypomina sposób, w jaki czytamy i słuchamy mowy. Jednak w wielu praktycznych zastosowaniach mamy swobodny dostęp do sekwencji wejściowej, więc uruchomienie obliczeń rekurencyjnych w obu kierunkach może mieć sens. Takie sieci nazywa się **dwukierunkowymi** RNN. W przypadku sieci dwukierunkowej potrzebowalibyśmy dwóch wektorów stanu ukrytego, po jednym dla każdego kierunku.

Sieć rekurencyjna, jedno- lub dwukierunkowa, wychwytuje określone wzorce w sekwencji i może przechowywać je w wektorze stanu lub przekazywać na wyjście. Podobnie jak w przypadku sieci konwolucyjnych, możemy zbudować kolejną warstwę rekurencyjną na pierwszej, aby wychwytywać wzorce wyższego poziomu i budować na wzorcach niższego poziomu wyodrębnionych przez pierwszą warstwę. Prowadzi nas to do koncepcji **wielowarstwowej RNN** , która składa się z co najmniej dwóch sieci rekurencyjnych, przy czym wyjście poprzedniej warstwy jest przekazywane jako wejście do następnej.

![Ilustracja wielowarstwowej rekurencyjnej sieci neuronowej LSTM](../../../../../translated_images/pl/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Ilustracja pochodzi z [tego wspaniałego wpisu](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) autorstwa Fernando Lópeza*

## ✍️ Ćwiczenia: osadzenia

Kontynuuj naukę w następujących notatnikach:

* [RNN w PyTorch](RNNPyTorch.ipynb)
* [RNN w TensorFlow](RNNTF.ipynb)

## Podsumowanie

W tym module zobaczyliśmy, że RNN można wykorzystywać do klasyfikacji sekwencji, ale w rzeczywistości potrafią one obsługiwać wiele innych zadań, takich jak generowanie tekstu, tłumaczenie maszynowe i nie tylko. Zajmiemy się tymi zadaniami w następnym module.

## 🚀 Wyzwanie

Zapoznaj się z literaturą na temat LSTM i zastanów się nad ich zastosowaniami:

- [Kratkowa długa pamięć krótkotrwała](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Pokaż, skup uwagę i opisz: generowanie podpisów do obrazów z
wykorzystaniem uwagi wzrokowej](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Powtórka i samodzielna nauka

- [Zrozumieć sieci LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) autorstwa Christophera Olaha.

## [Zadanie: notatniki](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->