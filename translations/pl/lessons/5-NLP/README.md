# Przetwarzanie języka naturalnego

![Podsumowanie zadań związanych z NLP na rysunku](../../../../translated_images/pl/ai-nlp.b22dcb8ca4707cea.webp)

W tej sekcji skupimy się na używaniu sieci neuronowych do wykonywania zadań związanych z **przetwarzaniem języka naturalnego (NLP)**. Istnieje wiele problemów z zakresu NLP, które chcemy rozwiązywać za pomocą komputerów:

* **Klasyfikacja tekstu** to typowe zadanie klasyfikacyjne dotyczące sekwencji tekstowych. Przykłady obejmują klasyfikowanie wiadomości e-mail jako spamu lub wiadomości niespamowych, a także kategoryzowanie artykułów jako sportowych, biznesowych, politycznych itp. Ponadto podczas tworzenia chatbotów często musimy rozumieć, co użytkownik chciał powiedzieć — w tym przypadku mamy do czynienia z **klasyfikacją intencji**. W przypadku klasyfikacji intencji często musimy obsługiwać wiele kategorii.
* **Analiza sentymentu** określa wydźwięk tekstu. Może być zadaniem klasyfikacyjnym (na przykład pozytywnym lub negatywnym) albo zadaniem regresyjnym (polegającym na przewidywaniu ciągłej wartości). W **analizie sentymentu opartej na aspektach** (ABSA)przypisujemy sentyment do różnych aspektów, na przykład: *W tej restauracji podobała mi się kuchnia, ale atmosfera była okropna*.
* **Rozpoznawanie nazwanych jednostek** (NER) to zadanie polegające na wyodrębnianiu z tekstu określonych jednostek. Na przykład możemy chcieć rozpoznać, że w zdaniu *Muszę jutro polecieć do Paryża* słowo *jutro* odnosi się do daty, a *Paryż* to lokalizacja.  
* **Wyodrębnianie słów kluczowych** przypomina NER, ale polega na automatycznym wyodrębnianiu słów istotnych dla znaczenia zdania, bez wcześniejszego trenowania pod kątem określonych typów jednostek.
* **Grupowanie tekstu** może być przydatne, gdy chcemy połączyć podobne zdania, na przykład podobne zgłoszenia w rozmowach z pomocą techniczną.
* **Odpowiadanie na pytania** oznacza zdolność modelu do odpowiadania na konkretne pytania. Model otrzymuje fragment tekstu i pytanie, a następnie musi wskazać miejsce w tekście, w którym zawarta jest odpowiedź na pytanie (lub czasami wygenerować tekst odpowiedzi).
* **Generowanie tekstu** to zdolność modelu do tworzenia nowego tekstu. Można je uznać za zadanie klasyfikacyjne polegające na przewidywaniu kolejnej litery/lub słowa na podstawie pewnego *tekstu wejściowego*. Zaawansowane modele generowania tekstu, znane jako duże modele językowe (rodzina GPT to jeden z przykładów — zobacz [lekcję 20](./20-LangModels/README.md)), potrafią rozwiązywać inne zadania NLP, takie jak klasyfikacja, za pomocą techniki zwanej [programowaniem promptów](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) lub [projektowaniem promptów](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Podsumowywanie tekstu** to technika, którą stosujemy, gdy chcemy, aby komputer „przeczytał” długi tekst i streścił go w kilku zdaniach.
* **Tłumaczenie maszynowe** można postrzegać jako połączenie rozumienia tekstu w jednym języku i generowania tekstu w innym.

Początkowo większość zadań NLP rozwiązywano tradycyjnymi metodami, takimi jak gramatyki. Na przykład w tłumaczeniu maszynowym używano parserów do przekształcania zdania wejściowego w drzewo składniowe, a następnie wyodrębniano struktury semantyczne wyższego poziomu, aby przedstawić znaczenie zdania. Na podstawie tego znaczenia i gramatyki języka docelowego generowano wynik. Obecnie wiele zadań NLP skuteczniej rozwiązuje się za pomocą sieci neuronowych.

> Wiele klasycznych metod NLP zaimplementowano w [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) bibliotece Pythona. W internecie dostępna jest świetna książka [NLTK Book](https://www.nltk.org/book/) , która wyjaśnia, jak można rozwiązywać różne zadania NLP za pomocą NLTK.

W naszym kursie skupimy się głównie na używaniu sieci neuronowych w NLP, a NLTK będziemy stosować w razie potrzeby.

Poznaliśmy już zastosowanie sieci neuronowych do pracy z danymi tabelarycznymi i obrazami. Główna różnica między tymi typami danych a tekstem polega na tym, że tekst jest sekwencją o zmiennej długości, natomiast rozmiar danych wejściowych w przypadku obrazów jest znany z góry. Sieci konwolucyjne potrafią wyodrębniać wzorce z danych wejściowych, ale wzorce w tekście są bardziej złożone. Na przykład negacja może być oddzielona od podmiotu dowolną liczbą słów (np. *Nie lubię pomarańczy*, w porównaniu z *Nie lubię tych dużych, kolorowych, smacznych pomarańczy*), a mimo to całość powinna być interpretowana jako jeden wzorzec. Dlatego do przetwarzania języka musimy wprowadzić nowe typy sieci neuronowych, takie jak *sieci rekurencyjne* oraz *transformery*.

## Instalowanie bibliotek

Wymagania dla PyTorch (`requirements-pytorch.txt`) i wymagania dla TensorFlow (`requirements-tf.txt`) zostały zaktualizowane na potrzeby bieżących notatników. W szczególności:

* Notatniki PyTorch nie korzystają już z `torchtext`, którego [rozwój został zakończony](https://docs.pytorch.org/text/stable/). Wczytują dane i tworzą słowniki za pomocą niewielkiego `nlpdata.py` narzędzia w katalogu każdej lekcji, a wektory GloVe w notatniku poświęconym osadzeniom pochodzą z `gensim.downloader`.
* Notatniki TensorFlow używają Keras 3 z wersjami przypiętymi w pliku [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Plik nie zawiera biblioteki Hugging Face Transformers: [Transformers v5 usuwa obsługę TensorFlow](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), dlatego notatnik z transformerem dla TensorFlow tworzy własny blok transformera i nie dostraja modeli Hugging Face BERT; do tego celu użyj notatnika PyTorch.
* `tensorflow_text` nie ma pakietów wheel dla systemu Windows, więc jest instalowany tylko w systemach Linux i macOS. Żaden z notatników TensorFlow go nie potrzebuje.
* `tensorflow-datasets` importuje `importlib_resources` , ale deklaruje tę zależność tylko dla Pythona w wersji starszej niż 3.9, dlatego wymieniają ją zarówno ten plik, jak i plik wymagań kursu. Przypinają też PyArrow 25.0.0, aby zachować zgodność ze środowiskiem kursu opartym na NumPy 1.26. Główny plik wymagań korzysta teraz z tej samej rodziny TensorFlow 2.21; w starszych środowiskach TensorFlow 2.17 może wystąpić konflikt protobuf (zobacz [troubleshoot.md](../../troubleshoot.md)).
* Notatnik TensorFlow do rozpoznawania nazwanych jednostek wymaga pliku `ner_dataset.csv` z [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), który należy pobrać do katalogu notatnika.

Korzystaj z odizolowanego środowiska i sprawdź zależności notatnika, którego chcesz użyć. Oba frameworki mają osobne wymagania.

**PEŁNE WYKONANIE:** Bieżące wymagania TensorFlow zainstalowano razem z wymaganiami kursu i Bindera w systemie Linux Docker z Pythonem 3.11.18 i 3.12.16, NumPy 1.26.4 oraz SciPy 1.13.1. Z katalogu głównego repozytorium `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` pomyślnie przeszło wszystkie osiem testów offline, w tym przygotowanie zbioru danych, tokenizację, trenowanie i zapisywanie modelu.

**TEST PODSTAWOWY:** Wcześniejsze wersje tych wymagań zainstalowano w Pythonie 3.13; sześć notatników TensorFlow Datasets i siedem notatników PyTorch wykonało pierwszych sześć komórek kodu.

**NIE WYKONANO:** Nie uruchamiano ponownie notatników NLP w całości na zaktualizowanym stosie. Niektóre pobierają zbiory danych lub wstępnie wytrenowane modele (notatnik poświęcony osadzeniom pobiera około 1,7 GB), co może wymagać znacznej ilości miejsca na dysku i dostępu do sieci.

> Możesz wypróbować NLP z TensorFlow w [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Uwagi dotyczące kodu pomocniczego PyTorch

Narzędzia pomocnicze PyTorch rezerwują indeks 0 na dopełnienie, a indeks 1 na nieznane słowa w słowniku zbioru danych. W przypadku korzystania z zewnętrznego słownika bez `<unk>`, podaj `unk` indeks dla `encode` i upewnij się, że model ma odpowiadający mu wiersz osadzenia. Raportowana strata epoki to średnia skalarnej straty z partii ważona liczbą próbek; straty sumowane są dzielone przez liczbę przykładów.

## Ostrzeżenie dotyczące GPU

W tej sekcji będziemy w niektórych przykładach trenować dość duże modele.
* **Używaj komputera z obsługą GPU**: Warto uruchamiać notatniki na komputerze z obsługą GPU, aby skrócić czas oczekiwania podczas pracy z dużymi modelami.
* **Ograniczenia pamięci GPU**: Uruchamianie na GPU może prowadzić do wyczerpania pamięci GPU, zwłaszcza podczas trenowania dużych modeli.
* **Zużycie pamięci GPU**: Ilość pamięci GPU zużywanej podczas trenowania zależy od różnych czynników, w tym od rozmiaru minipartii.
* **Zmniejsz rozmiar minipartii**: Jeśli napotkasz problemy z pamięcią GPU, rozważ zmniejszenie rozmiaru minipartii w kodzie.
* **Zwalnianie pamięci GPU przez TensorFlow**: Starsze wersje TensorFlow mogą nie zwalniać poprawnie pamięci GPU podczas trenowania wielu modeli w jednym jądrze Pythona. Aby skutecznie zarządzać użyciem pamięci GPU, możesz skonfigurować TensorFlow tak, by przydzielał ją tylko w razie potrzeby.
* **Dołączanie kodu**: Aby skonfigurować TensorFlow tak, by zwiększał przydział pamięci GPU tylko wtedy, gdy jest to potrzebne, dołącz do notatników następujący kod:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Jeśli chcesz poznać NLP z perspektywy klasycznego uczenia maszynowego, odwiedź [ten zestaw lekcji](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## W tej sekcji
W tej sekcji poznamy:

* [Przedstawianie tekstu jako tensorów](13-TextRep/README.md)
* [Osadzenia słów](14-Embeddings/README.md)
* [Modelowanie języka](15-LanguageModeling/README.md)
* [Rekurencyjne sieci neuronowe](16-RNN/README.md)
* [Sieci generatywne](17-GenerativeNetworks/README.md)
* [Transformery](18-Transformers/README.md)
* [Rozpoznawanie nazwanych jednostek](19-NER/README.md)
* [Wstępnie wytrenowane duże modele językowe](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->