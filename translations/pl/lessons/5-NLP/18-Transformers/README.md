# Mechanizmy uwagi i transformatory

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Jednym z najważniejszych problemów w dziedzinie NLP jest **tłumaczenie maszynowe**, , podstawowe zadanie leżące u podstaw narzędzi takich jak Google Translate. W tej sekcji skupimy się na tłumaczeniu maszynowym lub, bardziej ogólnie, na dowolnym *zadaniu typu sekwencja-do-sekwencji* zadaniu (nazywanym również **transdukcją zdań**).

W przypadku RNN zadanie sekwencja-do-sekwencji realizuje się za pomocą dwóch sieci rekurencyjnych. Jedna z nich, **enkoder**, , sprowadza sekwencję wejściową do stanu ukrytego, a druga, **dekoder**, , rozwija ten stan ukryty do postaci przetłumaczonego wyniku. Takie podejście ma kilka wad:

* Końcowy stan sieci enkodera nie potrafi dobrze zachować informacji z początku zdania, co obniża jakość modelu dla długich zdań
* Wszystkie słowa w sekwencji mają taki sam wpływ na wynik. W rzeczywistości jednak niektóre słowa w sekwencji wejściowej często mają większy wpływ na kolejne wyniki niż pozostałe.

**Mechanizmy uwagi** umożliwiają określenie wagi wpływu kontekstowego każdego wektora wejściowego na każdą predykcję wyjściową sieci RNN. Realizuje się to przez tworzenie połączeń skrótowych między stanami pośrednimi wejściowej i wyjściowej sieci RNN. Dzięki temu podczas generowania symbolu wyjściowego y<sub>t</sub>uwzględnimy wszystkie wejściowe stany ukryte h<sub>i</sub>, przypisując im różne współczynniki wagowe &alpha;<sub>t,i</sub>.

![Obraz przedstawiający model enkoder/dekoder z warstwą uwagi addytywnej](../../../../../translated_images/pl/encoder-decoder-attention.7a726296894fb567.webp)

> Model enkoder-dekoder z mechanizmem uwagi addytywnej w pracy [Bahdanau i in., 2015](https://arxiv.org/pdf/1409.0473.pdf), cytat za [tym wpisem na blogu](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Macierz uwagi {&alpha;<sub>i,j</sub>} przedstawia stopień, w jakim poszczególne słowa wejściowe wpływają na generowanie danego słowa w sekwencji wyjściowej. Poniżej znajduje się przykład takiej macierzy:

![Obraz przykładowego wyrównania znalezionego przez RNNsearch-50, zaczerpnięty z pracy Bahdanau — arviz.org](../../../../../translated_images/pl/bahdanau-fig3.09ba2d37f202a6af.webp)

> Ilustracja z pracy [Bahdanau i in., 2015](https://arxiv.org/pdf/1409.0473.pdf) (rys. 3)

Mechanizmy uwagi odpowiadają za wiele obecnych lub niemal najnowocześniejszych rozwiązań w NLP. Zastosowanie uwagi znacznie zwiększa jednak liczbę parametrów modelu, co doprowadziło do problemów ze skalowaniem sieci RNN. Kluczowym ograniczeniem skalowania sieci RNN jest to, że rekurencyjny charakter tych modeli utrudnia grupowanie danych i równoległe trenowanie. W sieci RNN każdy element sekwencji musi być przetwarzany w określonej kolejności, co utrudnia równoległe przetwarzanie.

![Enkoder odczytuje chińskie znaki, a dekoder generuje angielską frazę „Knowledge is power”.](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Ilustracja z [bloga Google](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Połączenie mechanizmów uwagi z tym ograniczeniem doprowadziło do powstania znanych nam i używanych dziś modeli Transformer — od BERT (2018) po rodzinę dużych modeli językowych GPT.

## Modele Transformer

Jednym z głównych założeń transformerów jest odejście od sekwencyjnego charakteru sieci RNN i stworzenie modelu, który można równolegle trenować. Osiąga się to dzięki dwóm rozwiązaniom:

* kodowaniu pozycyjnemu
* zastosowaniu mechanizmu samo-uwagi do wychwytywania wzorców zamiast sieci RNN (lub CNN) (dlatego artykuł wprowadzający transformatory nosi tytuł *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Kodowanie pozycyjne/Osadzenia

Idea kodowania pozycyjnego jest następująca. 
1. W przypadku sieci RNN względne położenie tokenów jest reprezentowane przez liczbę kroków, więc nie trzeba go jawnie określać. 
2. Gdy jednak przechodzimy na mechanizm uwagi, musimy znać względne położenie tokenów w sekwencji. 
3. Aby uzyskać kodowanie pozycyjne, uzupełniamy sekwencję tokenów o sekwencję ich pozycji w sekwencji (czyli sekwencję liczb 0, 1, 2, ...; na poniższym rysunku liczenie zaczyna się od 1, co działa tak samo).
4. Następnie łączymy pozycję tokenu z wektorem osadzenia tokenu. Aby przekształcić pozycję (całkowitą) w wektor, możemy zastosować różne podejścia:

* Uczone osadzenie, podobne do osadzenia tokenu. To podejście omówimy tutaj. Stosujemy warstwy osadzające zarówno do tokenów, jak i ich pozycji, uzyskując wektory osadzeń o tych samych wymiarach, które następnie dodajemy do siebie.
* Stała funkcja kodowania pozycji, zaproponowana w oryginalnym artykule.

<img src="../../../../../translated_images/pl/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Ilustracja autora

Wynik uzyskany dzięki osadzeniom pozycyjnym uwzględnia zarówno pierwotny token, jak i jego położenie w sekwencji.

### Wielogłowicowa samo-uwaga

Następnie musimy wychwycić wzorce w sekwencji. W tym celu transformatory wykorzystują mechanizm **samo-uwagi** , czyli w zasadzie uwagę zastosowaną do tej samej sekwencji na wejściu i wyjściu. Zastosowanie samo-uwagi pozwala uwzględnić **kontekst** w obrębie zdania i sprawdzić, które słowa są ze sobą powiązane. Możemy na przykład ustalić, do których słów odnoszą się zaimki, takie jak *ono*, a także uwzględnić kontekst:

![W zdaniu „Zwierzę nie przeszło przez ulicę, bo było zbyt zmęczone” uwaga od słowa „było” jest najsilniejsza w odniesieniu do słowa „zwierzę”. Gdy „zmęczone” zastąpimy słowem „szeroka”, najsilniejsza będzie w odniesieniu do słowa „ulica”.](../../../../../translated_images/pl/CoreferenceResolution.861924d6d384a7d6.webp)

> Ilustracja z [bloga Google](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

W transformerach stosujemy **uwagę wielogłowicową** , aby umożliwić sieci wychwytywanie kilku różnych typów zależności, np. między słowami w bliskim i odległym kontekście, koreferencji i innych.

[Notatnik TensorFlow](TransformersTF.ipynb) zawiera więcej szczegółów na temat implementacji warstw transformerów.

### Uwaga enkoder-dekoder

W transformerach uwaga jest stosowana w dwóch miejscach:

* Do wychwytywania wzorców w tekście wejściowym za pomocą samo-uwagi
* Do tłumaczenia sekwencji — jest to warstwa uwagi między enkoderem a dekoderem.

Uwaga enkoder-dekoder jest bardzo podobna do mechanizmu uwagi stosowanego w sieciach RNN, opisanego na początku tej sekcji. Ta animacja przedstawia rolę uwagi enkoder-dekoder.

![Animowany GIF pokazujący sposób wykonywania obliczeń w modelach Transformer.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Ponieważ każda pozycja wejściowa jest niezależnie mapowana na każdą pozycję wyjściową, transformatory lepiej wykorzystują przetwarzanie równoległe niż sieci RNN, co umożliwia tworzenie znacznie większych i bardziej ekspresywnych modeli językowych. Każda głowica uwagi może uczyć się różnych relacji między słowami, co usprawnia dalsze zadania przetwarzania języka naturalnego.

## BERT

**BERT** (dwukierunkowe reprezentacje enkodera z transformerów) to bardzo duża, wielowarstwowa sieć Transformer mająca 12 warstw w wersji *BERT-base*, i 24 w wersji *BERT-large*. Model jest najpierw wstępnie trenowany na dużym zbiorze tekstów (Wikipedia + książki) z wykorzystaniem uczenia nienadzorowanego (polegającego na przewidywaniu zamaskowanych słów w zdaniu). Podczas wstępnego trenowania model przyswaja znaczną wiedzę o języku, którą można następnie wykorzystać na innych zbiorach danych za pomocą dostrajania. Ten proces nazywa się **uczeniem transferowym**.

![BERT otrzymuje zdanie z zamaskowanym słowem i przewiduje to słowo na podstawie wyniku uzyskanego w zamaskowanej pozycji.](../../../../../translated_images/pl/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Obraz [źródło](http://jalammar.github.io/illustrated-bert/)

## ✍️ Ćwiczenia: transformatory

Kontynuuj naukę, korzystając z poniższych notatników:

* [Transformatory w PyTorch](TransformersPyTorch.ipynb)
* [Transformatory w TensorFlow](TransformersTF.ipynb)

## Podsumowanie

W tej lekcji poznano transformatory i mechanizmy uwagi, czyli niezbędne narzędzia w zestawie metod NLP. Istnieje wiele wariantów architektur Transformer, które można dostrajać, m.in. BERT, DistilBERT, BigBird i GPT. Pakiet [HuggingFace](https://github.com/huggingface/) udostępnia repozytorium umożliwiające trenowanie wielu z tych architektur za pomocą PyTorch. Transformers v5 nie obsługuje już TensorFlow, dlatego [notatnik TensorFlow](TransformersTF.ipynb) implementuje blok transformera za pomocą Keras i nie korzysta z modeli Hugging Face.

## 🚀 Wyzwanie

## [Quiz po wykładzie](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Powtórka i samodzielna nauka

* [Wpis na blogu](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), wyjaśniający klasyczny artykuł [Attention is all you need](https://arxiv.org/abs/1706.03762) na temat transformerów.
* [Seria wpisów na blogu](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) szczegółowo wyjaśniających architekturę transformerów.

## [Zadanie](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->