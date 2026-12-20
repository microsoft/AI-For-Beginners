# Rozpoznawanie nazwanych encji

Do tej pory skupialiśmy się głównie na jednym zadaniu NLP — klasyfikacji. Istnieją jednak również inne zadania NLP, które można realizować za pomocą sieci neuronowych. Jednym z nich jest **[rozpoznawanie nazwanych encji](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), które polega na rozpoznawaniu w tekście określonych encji, takich jak miejsca, imiona i nazwiska, przedziały dat i godzin, wzory chemiczne i tak dalej.

## [Quiz przed wykładem](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Przykład zastosowania NER

Załóżmy, że chcesz stworzyć chatbota konwersacyjnego, podobnego do asystenta głosowego, takiego jak Amazon Alexa. Inteligentne chatboty działają w taki sposób, że *rozumieją* czego chce użytkownik, klasyfikując tekst zdania wejściowego. Wynik tej klasyfikacji to tak zwana **intencja**, , która określa, co powinien zrobić chatbot.

<img alt="Bot NER" src="../../../../../translated_images/pl/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Obraz autorstwa autora

Użytkownik może jednak podać w wypowiedzi pewne parametry. Na przykład, prosząc o prognozę pogody, może wskazać lokalizację lub datę. Bot powinien umieć rozpoznać te encje i odpowiednio wypełnić pola parametrów przed wykonaniem działania. Właśnie tutaj przydaje się NER.

> ✅ Innym przykładem jest [analizowanie naukowych artykułów medycznych](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). Jedną z głównych rzeczy, których musimy szukać, są określone terminy medyczne, takie jak choroby i substancje lecznicze. Niewielką liczbę chorób można prawdopodobnie wykryć za pomocą wyszukiwania podciągów, ale bardziej złożone encje, takie jak związki chemiczne i nazwy leków, wymagają bardziej zaawansowanego podejścia.

## NER jako klasyfikacja tokenów

Modele NER to w istocie **modele klasyfikacji tokenów**, , ponieważ dla każdego tokenu wejściowego musimy zdecydować, czy należy on do encji, a jeśli tak — do której klasy encji.

Rozważmy następujący tytuł artykułu:

**Niedomykalność zastawki trójdzielnej** i **węglan litu** **toksyczność** u noworodka.

Występują tu następujące encje:

* Niedomykalność zastawki trójdzielnej to choroba (`DIS`)
* Węglan litu to substancja chemiczna (`CHEM`)
* Toksyczność również jest chorobą (`DIS`)

Zauważ, że jedna encja może obejmować kilka tokenów. W tym przypadku musimy też rozróżnić dwie następujące po sobie encje. Dlatego często stosuje się dwie klasy dla każdej encji — jedną określającą pierwszy token encji (często używa się `B-` przedrostka, na przykład **P**oczątek), a drugą — kontynuację encji (`I-`, oznaczaną **I**dla tokenu wewnętrznego). Używamy też `O` jako klasy reprezentującej wszystkie **O**pozostałe tokeny. Takie oznaczanie tokenów nazywa się [tagowaniem BIO](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (lub IOB). Po oznaczeniu nasz tytuł będzie wyglądał tak:

Token | Tag
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### Odczytywanie i zapisywanie tagów BIO

Przedrostek `B-` pozwala rozdzielić dwie sąsiadujące ze sobą encje tego samego typu, ponieważ nowy `B-` tag zawsze rozpoczyna nową encję. Przyjrzyjmy się przykładowi ogólnego zastosowania, w którym występują encje typu osoba (`PER`), organizacja (`ORG`) i lokalizacja (`LOC`) :

Token | Tag | Komentarz
------|-----|--------
Angela | B-PER | w tym miejscu zaczyna się nowa encja osoby
Merkel | I-PER | ...i jest kontynuowana
visited | O | nie należy do żadnej encji
the | O |
United | B-ORG | w tym miejscu zaczyna się nowa encja organizacji
Nations | I-ORG | ...i jest kontynuowana
in | O |
New | B-LOC | w tym miejscu zaczyna się nowa encja lokalizacji
York | I-LOC | ...i jest kontynuowana
. | O |

Przejście od tagów do encji to prosta pętla: rozpocznij nową encję przy każdym tagu `B-X`, rozszerzaj ją przy każdym tagu `I-X` tego samego typu, a zamknij ją przy tagu `O` (lub przy następnej encji). Model może zwrócić osierocony tag `I-X`: tag wewnętrzny, którego nie poprzedza encja tego typu. Podobnie jak w domyślnej ewaluacji biblioteki `seqeval`, traktujemy go jako początek nowej encji, również wtedy, gdy zmienia się typ encji:

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

Wywołanie tej funkcji dla powyższej tabeli zwraca `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Dla `["met", "Angela", "Merkel", "."]` tagów `O I-PER I-PER O`dekoder zwraca `[("PER", "Angela Merkel")]`. W porównaniu ze złotymi tagami `O B-PER I-PER O`, `seqeval` daje F1 = 1.0: zwrócona encja i oceniana encja są zgodne. Jeśli `I-ORG` występuje `I-PER`, rozpoczyna organizację zamiast rozszerzać encję osoby.

Opisana powyżej metoda jest czasami nazywana IOB2. Możesz też spotkać się z metodą *IOB1* (w której `B-` jest używany wyłącznie do rozdzielania dwóch sąsiadujących encji tego samego typu) oraz *BIOES* (dodającą tag `E-` dla **końca**encji oraz tag `S-` dla **jednotokenowych**encji). Zasady są takie same; pamiętaj tylko, aby konsekwentnie stosować jedną metodę podczas trenowania i ewaluacji.

Ponieważ musimy utworzyć wzajemnie jednoznaczne przyporządkowanie tokenów i klas, możemy wytrenować prawostronny model sieci neuronowej **wiele-do-wielu** na podstawie tego schematu:

![Ilustracja przedstawiająca popularne wzorce rekurencyjnych sieci neuronowych.](../../../../../translated_images/pl/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Ilustracja z [tego wpisu na blogu](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) autorstwa [Andreja Karpathy’ego](http://karpathy.github.io/). Modele NER do klasyfikacji tokenów odpowiadają architekturze sieci po prawej stronie ilustracji.*

## Trenowanie modeli NER

Ponieważ model NER jest w istocie modelem klasyfikacji tokenów, możemy wykorzystać do tego zadania znane nam już sieci RNN. W tym przypadku każdy blok sieci rekurencyjnej zwraca identyfikator tagu. Notatnik [TensorFlow](NER-TF.ipynb) pokazuje, jak wytrenować LSTM do klasyfikacji tokenów.

### Dostrajanie wstępnie wytrenowanego transformera

LSTM-y są dobrym punktem wyjścia, ale w praktyce większość nowoczesnych systemów NER dostraja wstępnie wytrenowany transformer, taki jak [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (zobacz [poprzednie lekcje](../18-Transformers/README.md)). Wstępnie wytrenowany model ma już dużą wiedzę o języku, więc wystarczy stosunkowo niewielki oznaczony zbiór danych i umiarkowany czas trenowania. Oto przepis:

1. Weź wstępnie wytrenowany model i dodaj niewielką warstwę klasyfikacyjną na wyjściu **każdego** tokenu (w bibliotece [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) jest to `AutoModelForTokenClassification`). Liczba klas wyjściowych wynosi `2 * (number of entity types) + 1`: jedną klasę `B-` oraz jedną `I-` klasę dla każdego typu encji, a także `O`.
2. Przekształć zbiór danych w słowa z tagami BIO i tokenizuj je za pomocą tokenizatora wstępnie wytrenowanego modelu (więcej na ten temat w następnej sekcji).
3. Trenuj model przy użyciu standardowej funkcji straty entropii krzyżowej obliczanej dla każdego tokenu i niewielkiej szybkości uczenia (około `2e-5` do `5e-5`) przez kilka epok.
4. Oceń model za pomocą metryk na poziomie encji (patrz niżej) na zbiorze testowym, a następnie uruchom go na własnych zdaniach.

### Tokeny podwyrazowe i dopasowanie etykiet

W praktyce pojawia się pewna komplikacja. Modele transformerów nie operują na całych słowach, lecz na **tokenach podwyrazowych**: : rzadkie słowo jest dzielone na kilka części, a do zdania dodawane są tokeny specjalne, takie jak `[CLS]` i `[SEP]` . W rezultacie liczba tokenów przestaje odpowiadać liczbie etykiet przypisanych słowom! Na przykład tokenizator ogólnego zastosowania dla BERT-a dzieli słowo `Tricuspid` na `Tri`, `##cus` oraz `##pid` (— przedrostek oznacza kontynuację słowa `##` , więc musimy zdecydować, co zrobić z pojedynczą etykietą)przypisaną do tego słowa. `B-DIS` Tokenizator nam w tym pomaga: potrafi wskazać, od którego oryginalnego słowa pochodzi każdy token

w tokenizatorach Hugging Face (`word_ids()` jest to najczęściej stosowana strategia:)przypisz etykietę słowa

* pierwszemu **tokenowi podwyrazowemu;** przypisz specjalną wartość
* wszystkim pozostałym tokenom `-100` (tokenom specjalnym i częściom kontynuującym słowo) (. Jest to wartość, którą funkcja straty entropii krzyżowej PyTorch domyślnie ignoruje, więc te pozycje nie wpływają na stratę podczas trenowania i są pomijane podczas ewaluacji.)Token

Słowo | Etykieta używana podczas trenowania | specjalny
------|------|------------------------
[CLS] | *(Tri)* | -100
Tricuspid | B-DIS | cus
##Tricuspid | pid | -100
##Tricuspid | valve | -100
valve | I-DIS | specjalny
[SEP] | *(Innym rozwiązaniem jest oznaczenie wszystkich części słowa, zmieniając)* | -100

na `B-DIS` dla części kontynuujących słowo. Niezależnie od wybranej metody, podczas predykcji odczytujesz tag pierwszego tokenu podwyrazowego jako tag całego słowa. Przykładowy `I-DIS` notatnik [pokazuje, jak w praktyce zaimplementować to dopasowanie.](NER-PyTorch.ipynb) Ewaluacja modeli NER

## Skąd wiemy, czy model NER jest dobry? Pierwszym pomysłem jest zmierzenie

dokładności tokenów **, czyli odsetka tokenów z poprawnym tagiem. Niestety, ta liczba jest bardzo myląca, ponieważ w większości tekstów zdecydowana większość tokenów to**: w popularnym zbiorze danych CoNLL-2003 stanowią one ponad 80% `O` (. „Model”, który zawsze zwraca), osiągnąłby wysoką dokładność, nie znajdując ani jednej encji `O` Tak naprawdę zależy nam na tym, czy udało nam się znaleźć całe!

encje **. W**. ewaluacji **na poziomie encji** przewidziana encja jest uznawana za poprawną tylko wtedy, gdy zarówno jej granice *jak* i typ dokładnie odpowiadają rzeczywistej (złotej) encji. Następnie możemy policzyć:

* **Prawdziwie pozytywne (TP)**: przewidziane encje, które dokładnie odpowiadają złotej encji;
* **Fałszywie pozytywne (FP)**: przewidziane encje, które nie odpowiadają żadnej złotej encji;
* **Fałszywie negatywne (FN)**: złote encje, których model nie wykrył.

Na tej podstawie obliczamy **precyzję** = TP / (TP + FP) (czyli ile spośród znalezionych encji jest poprawnych), **czułość** = TP / (TP + FN) (czyli ile rzeczywistych encji udało się znaleźć)oraz **F1**, , czyli ich średnią harmoniczną: 2 * precyzja * czułość / (precyzja + czułość).

Sprawdźmy, jak to działa na krótkim zdaniu:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Złota etykieta | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Przewidziana etykieta | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Model poprawnie oznaczył 7 z 9 tokenów (78% dokładności tokenów). Złote encje to `Barack Obama` (PER), `Honolulu` (LOC) oraz `Hawaii` (LOC). Model znalazł `Obama` (PER), `Honolulu` oraz `Hawaii`. Tylko dwie ostatnie encje są dokładnymi trafieniami, więc TP = 2, FP = 1 (`Obama`, błędna granica), FN = 1 (`Barack Obama`), a precyzja = czułość = F1 = 2/3 ≈ 0,67. Niewielki błąd w wyznaczeniu granicy liczy się jako całkowite pominięcie, dlatego wyniki na poziomie encji są zwykle niższe niż dokładność tokenów — i znacznie bardziej miarodajne.

Nie musisz implementować tego samodzielnie: biblioteka [`seqeval`](https://github.com/chakki-works/seqeval) oblicza precyzję, czułość i F1 na poziomie encji na podstawie list tagów BIO, zarówno dla poszczególnych typów encji, jak i łącznie:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Jeśli masz kilka typów encji, możesz uśrednić wyniki dla poszczególnych typów na różne sposoby (*średnia mikro* zlicza wszystkie encje łącznie; *średnia makro* przypisuje każdemu typowi taką samą wagę). Na którą z nich zwrócisz uwagę, jeśli jeden rzadki typ encji jest szczególnie ważny dla Twojej aplikacji?

## ✍️ Przykładowe notatniki: NER

Kontynuuj naukę, korzystając z następujących notatników:

* [NER z TensorFlow](NER-TF.ipynb)
* [NER z PyTorch i Transformers](NER-PyTorch.ipynb) — dostrajanie małego, wstępnie wytrenowanego transformera (DistilBERT) na podzbiorze CoNLL-2003

W notebooku PyTorch użyj Pythona 3.11 lub 3.12 w osobnym środowisku, niezależnym od środowisk używanych w lekcjach TensorFlow. W tym folderze utwórz środowisko za pomocą `python -m venv .venv` (sprawdź `python --version` najpierw). Zainstaluj pakiety wymagane w tej lekcji, używając polecenia odpowiedniego dla Twojego systemu operacyjnego:

| System operacyjny | Polecenie instalacji |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS lub Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Otwórz notebook w VS Code lub w używanej instalacji Jupyter i wybierz jądro tego `.venv` środowiska. Katalogiem roboczym notebooka powinien być folder tej lekcji. Pierwsza komórka notebooka uruchamia również `%pip install -r requirements.txt`; nie ma tu żadnych ukrytych instalacji pakietów bez przypiętych wersji. Przy pierwszym pobieraniu pakietów, zbioru danych i modelu wymagany jest dostęp do Internetu. Domyślny eksperyment wykorzystuje 2000 zdań treningowych przez 3 epoki oraz po 500 zdań do walidacji i testowania.

W tej lekcji przypięto NumPy 2 i PyArrow, ponieważ obecne pakiety PyArrow wymagają NumPy 2. Nie instaluj tego zestawu w środowisku Gensim używanym w kursie, które wymaga NumPy 1.

**W PEŁNI URUCHOMIONO, 2026-12-12:** wszystkie 17 komórek kodu uruchomiono z ustawieniami domyślnymi w systemie Linux Docker na procesorze CPU, przy użyciu Pythona 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 i PyArrow 26.0.1. Uruchomienie notebooka trwało 630.29 sekundy (około 10,5 minuty), przy użyciu dwóch wątków obliczeniowych i limicie kontenera wynoszącym cztery procesory. Precyzja rozpoznawania jednostek w walidacji/czułość/F1 wyniosły 0.860/0.868/0.864; wartość F1 dla jednostek w teście wyniosła 0.829. Dokładność tokenów w walidacji wyniosła 97.7%, w porównaniu z 83.6% przy zawsze przewidywanej etykiecie `O`. Są to wyniki jednego uruchomienia z ustalonym ziarnem, a nie gwarantowane wyniki ani test wydajności sprzętu. Przykład z własnym zdaniem nadal błędnie klasyfikował `Eiffel Tower` jako organizację.

Aby uruchomić testy regresyjne dekodera, przejdź do głównego folderu repozytorium i wykonaj polecenie `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **W PEŁNI URUCHOMIONO:** wszystkie cztery testy zakończyły się powodzeniem w tym samym środowisku; sprawdzają one zarówno fragment kodu z tej lekcji, jak i notebook w odniesieniu do `seqeval`. Aby ponownie uruchomić cały notebook i otrzymać jego wykonaną kopię oraz raport JSON, użyj [narzędzia do uruchamiania notebooków](../../../etc/notebook-tests/README.md); jego zależności potrzebne do uruchamiania są oddzielone od wymagań tej lekcji. Trening w natywnym systemie Windows, macOS i na GPU **NIE BYŁ URUCHAMIANY**: sprawdzenie przeprowadzono wyłącznie w systemie Linux Docker na CPU. Nie zmieniano notebooka TensorFlow ani opcjonalnych wariantów zadań dodatkowych, ani nie uruchamiano ich ponownie.

**Sprawdzenie modelu z otwartymi wagami, 2026-12-12.** Model i tokenizer ładują się `distilbert/distilbert-base-cased` w rewizji `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`, przy użyciu wag safetensors. Karta modelu [opublikowana przez wydawcę](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) oraz [aktualna dokumentacja Transformers](https://huggingface.co/docs/transformers/model_doc/distilbert) opisują obsługę klasyfikacji tokenów. Wydawca nie podaje dat wycofania ani zakończenia wsparcia, dlatego daty cyklu życia i dostępność przez sześć miesięcy są **NIEZWERYFIKOWANE**. To lokalne ćwiczenie, a nie zatwierdzenie cyklu życia modelu hostowanego. Zbiór danych również jest przypięty do rewizji `3a0c0677d3177b6122fceed3239dda7a5de6a514`; przed innym zastosowaniem zapoznaj się z jego [kartą zbioru danych i licencją](https://huggingface.co/datasets/tomaarsen/conll2003) .

> **Zbiór danych.** `NER-TF.ipynb` jest wykorzystywany do trenowania na zbiorze Kaggle [Annotated Corpus for Named Entity Recognition](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Pliku `ner_dataset.csv` nie ma w tym repozytorium: pobierz go z Kaggle i umieść obok notebooka przed jego uruchomieniem.

## Podsumowanie

Model NER jest modelem **klasyfikacji tokenów**, , co oznacza, że można go używać do klasyfikowania tokenów. To bardzo częste zadanie w przetwarzaniu języka naturalnego, polegające na rozpoznawaniu w tekście konkretnych jednostek, takich jak miejsca, nazwiska, daty i inne.

## 🚀 Zadanie dodatkowe

Wykonaj zadanie podlinkowane poniżej, aby wytrenować model rozpoznawania nazwanych jednostek dla terminów medycznych, a następnie przetestuj go na innym zbiorze danych.

## [Quiz po lekcji](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Powtórka i samodzielna nauka

Przeczytaj wpis na blogu [The Unreasonable Effectiveness of Recurrent Neural Networks](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) i zapoznaj się z sekcją Further Reading w tym artykule, aby poszerzyć swoją wiedzę.

## [Zadanie](lab/README.md)

W zadaniu do tej lekcji wytrenujesz model rozpoznający jednostki medyczne. Możesz zacząć od wytrenowania modelu LSTM opisanego w tej lekcji, a następnie przejść do modelu opartego na transformerze BERT. Przeczytaj [instrukcje](lab/README.md) zawierające wszystkie szczegóły.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->