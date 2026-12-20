# NER

Zadanie laboratoryjne z [programu nauczania AI dla początkujących](https://github.com/microsoft/ai-for-beginners).

## Zadanie

W tym laboratorium należy wytrenować model rozpoznawania jednostek nazewniczych dla terminów medycznych.

## Zbiór danych

Aby wytrenować model NER, potrzebujemy odpowiednio oznaczonego zbioru danych zawierającego jednostki medyczne. [zbiór danych BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) zawiera oznaczone jednostki chorobowe i chemiczne z ponad 1500 artykułów. Zbiór danych można pobrać po zarejestrowaniu się na stronie internetowej.

Zbiór danych BC5CDR wygląda następująco:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

W tym zbiorze danych pierwsze dwa wiersze zawierają tytuł i streszczenie artykułu, a następnie wymienione są poszczególne jednostki wraz z pozycjami ich początku i końca w bloku tytułu i streszczenia. Oprócz typu jednostki otrzymujemy identyfikator ontologiczny tej jednostki w ramach wybranej ontologii medycznej.

Trzeba napisać kod w Pythonie, aby przekształcić te dane do kodowania BIO.

## Sieć

Pierwszą próbę rozpoznawania jednostek nazewniczych można podjąć, używając sieci LSTM, jak w przykładzie z lekcji. Jednak w zadaniach NLP [architektura transformerowa](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), a konkretnie [modele językowe BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) dają znacznie lepsze wyniki. Wstępnie wytrenowane modele BERT rozumieją ogólną strukturę języka i można je dostroić do konkretnych zadań przy użyciu stosunkowo niewielkich zbiorów danych i niewielkich zasobów obliczeniowych.

Ponieważ planujemy zastosować NER w medycynie, warto użyć modelu BERT wytrenowanego na tekstach medycznych. Microsoft Research udostępnił wstępnie wytrenowany model o nazwie [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (wcześniej nosił nazwę *PubMedBERT*; zobacz [publikację](https://arxiv.org/abs/2007.15779)). Został wstępnie wytrenowany od podstaw na streszczeniach z repozytorium [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

De *facto* standardem trenowania modeli transformerowych jest biblioteka [Hugging Face Transformers](https://huggingface.co/) . Zawiera ona również repozytorium wstępnie wytrenowanych modeli utrzymywanych przez społeczność, w tym BiomedBERT. Aby załadować i używać tego modelu, wystarczy kilka linijek kodu:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Daje nam to `model` sam model, zbudowany do zadania klasyfikacji tokenów z użyciem `classes` liczbę klas, a także `tokenizer` obiekt, który może dzielić tekst wejściowy na tokeny. Należy przekształcić zbiór danych do formatu BIO, uwzględniając tokenizację BiomedBERT. Możesz wykorzystać [ten fragment kodu w Pythonie](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) jako inspirację.

## Wnioski

To zadanie jest bardzo zbliżone do rzeczywistego zadania, które prawdopodobnie będziesz realizować, jeśli chcesz uzyskać więcej informacji z dużych zbiorów tekstów w języku naturalnym. W naszym przypadku możemy zastosować wytrenowany model do [zbioru danych obejmującego artykuły związane z COVID-19](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) i sprawdzić, jakie wnioski uda nam się wyciągnąć. [Ten wpis na blogu](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) i [ten artykuł naukowy](https://www.mdpi.com/2504-2289/6/1/4) opisują badania, które można przeprowadzić na tym korpusie artykułów z wykorzystaniem NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Zastrzeżenie**:
Niniejszy dokument został przetłumaczony za pomocą usługi tłumaczenia AI [Co-op Translator](https://github.com/Azure/co-op-translator). Choć dążymy do dokładności, prosimy pamiętać, że automatyczne tłumaczenia mogą zawierać błędy lub niedokładności. Oryginalny dokument w jego języku źródłowym należy uznawać za autorytatywne źródło. W przypadku informacji krytycznych zalecane jest skorzystanie z profesjonalnego tłumaczenia wykonanego przez człowieka. Nie ponosimy odpowiedzialności za jakiekolwiek nieporozumienia lub błędne interpretacje wynikające z użycia tego tłumaczenia.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->