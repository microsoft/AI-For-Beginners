# NER

Laborfeladat az [MI kezdőknek szóló tantervéből](https://github.com/microsoft/ai-for-beginners).

## Feladat

Ebben a laborfeladatban orvosi kifejezésekre vonatkozó névfelismerő modellt kell betanítania.

## Az adatkészlet

A NER-modell betanításához megfelelően címkézett, orvosi entitásokat tartalmazó adatkészletre van szükségünk. [A BC5CDR adatkészlet](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) több mint 1500 tanulmányból származó, címkézett betegségeket és kémiai entitásokat tartalmaz. Az adatkészlet a webhelyükön való regisztráció után tölthető le.

A BC5CDR adatkészlet például így néz ki:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

Ebben az adatkészletben az első két sor a tanulmány címét és absztraktját tartalmazza, utánuk pedig az egyes entitások következnek, a cím+absztrakt blokkon belüli kezdő- és végpozíciójukkal. Az entitás típusán kívül az adott entitás ontológiaazonosítóját is megkapjuk valamely orvosi ontológiában.

Ehhez Python-kódot kell írnia, amely ezt BIO-kódolásra alakítja.

## A hálózat

A NER első megközelítéseként LSTM-hálózatot használhatunk, ahogyan azt az órán látott példában is tettük. Az NLP-feladatokban azonban [a transzformer-architektúra](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), különösen a [BERT nyelvi modellek](https://en.wikipedia.org/wiki/BERT_(language_model)) sokkal jobb eredményeket mutatnak. Az előre betanított BERT-modellek értik egy nyelv általános szerkezetét, és viszonylag kis adatkészletekkel és számítási költséggel finomhangolhatók konkrét feladatokra.

Mivel a NER-t orvosi környezetben kívánjuk alkalmazni, érdemes orvosi szövegeken betanított BERT-modellt használni. A Microsoft Research kiadott egy előre betanított modellt, amelynek neve [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (korábbi neve *PubMedBERT*; lásd a [publikációt](https://arxiv.org/abs/2007.15779)). A [PubMed](https://pubmed.ncbi.nlm.nih.gov/) adattárából származó absztraktokon tanították be a semmiből.

A *de facto* szabványa a transzformermodellek betanításához a [Hugging Face Transformers](https://huggingface.co/) könyvtár. Ez egy, a közösség által karbantartott előre betanított modelleket tartalmazó adattárat is kínál, benne a BiomedBERT-tel. A modell betöltéséhez és használatához mindössze néhány sornyi kódra van szükség:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Ezzel megkapjuk a `model` modellt, amelyet tokenosztályozási feladatra alakítottak ki, és amely a következő számú osztállyal dolgozik: `classes` osztály, valamint a `tokenizer` objektumot, amely a bemeneti szöveget tokenekre tudja bontani. Az adatkészletet BIO-formátumra kell alakítania, figyelembe véve a BiomedBERT tokenizálását. Inspirációként használhatja [ezt a Python-kódrészletet](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) példaként.

## Összefoglalás

Ez a feladat nagyon hasonlít ahhoz, amellyel valószínűleg ténylegesen találkozik, ha mélyebb betekintést szeretne nyerni nagy mennyiségű természetes nyelvű szövegbe. Esetünkben a betanított modellünket alkalmazhatjuk a [COVID-dal kapcsolatos tanulmányok adatkészletére](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) , és megnézhetjük, milyen felismerésekre juthatunk. [Ez a blogbejegyzés](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) és [ez a tanulmány](https://www.mdpi.com/2504-2289/6/1/4) ismerteti azokat a kutatásokat, amelyeket ezen a tanulmánykorpuszon NER segítségével el lehet végezni.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->