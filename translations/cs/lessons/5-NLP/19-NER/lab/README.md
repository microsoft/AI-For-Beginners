# NER

Laboratorní úloha z kurzu [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Úkol

V této laboratorní úloze máte natrénovat model pro rozpoznávání pojmenovaných entit pro lékařské termíny.

## Datová sada

K natrénování modelu NER potřebujeme správně označenou datovou sadu s lékařskými entitami. [datová sada BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) obsahuje označené entity nemocí a chemických látek z více než 1 500 článků. Datovou sadu si můžete stáhnout po registraci na jejich webu.

Datová sada BC5CDR vypadá takto:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

V této datové sadě jsou na prvních dvou řádcích název a abstrakt článku a za nimi jednotlivé entity s pozicemi začátku a konce v bloku tvořeném názvem a abstraktem. Kromě typu entity získáte také její ID v rámci některé lékařské ontologie.

Budete muset napsat kód v Pythonu, který data převede do kódování BIO.

## Síť

První pokus o NER lze provést pomocí sítě LSTM, jako v příkladu, který jste viděli během lekce. V úlohách NLP však [architektura transformerů](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), a konkrétně [jazykové modely BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) vykazují mnohem lepší výsledky. Předtrénované modely BERT rozumějí obecné struktuře jazyka a lze je doladit pro konkrétní úlohy s relativně malými datovými sadami a výpočetními náklady.

Protože plánujeme použít NER v lékařské oblasti, dává smysl využít model BERT natrénovaný na lékařských textech. Microsoft Research vydal předtrénovaný model s názvem [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (dříve nazývaný *PubMedBERT*; viz [publikaci](https://arxiv.org/abs/2007.15779)). Byl předtrénován od začátku na abstraktech z repozitáře [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

Za *de facto* standard pro trénování modelů transformerů se považuje [knihovna Hugging Face Transformers](https://huggingface.co/) . Obsahuje také repozitář předtrénovaných modelů spravovaných komunitou, včetně modelu BiomedBERT. K načtení a použití tohoto modelu nám stačí několik řádků kódu:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Tím získáme samotný `model` , vytvořený pro úlohu klasifikace tokenů pomocí `classes` počtu tříd a také `tokenizer` objekt, který dokáže rozdělit vstupní text na tokeny. Budete muset převést datovou sadu do formátu BIO a zohlednit přitom tokenizaci BiomedBERT. Jako inspiraci můžete použít [tento kousek kódu v Pythonu](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) jako inspiraci.

## Shrnutí

Tato úloha se velmi blíží úloze, se kterou se pravděpodobně setkáte, pokud budete chtít získat další poznatky z rozsáhlých souborů textů v přirozeném jazyce. V našem případě můžeme natrénovaný model použít na [datovou sadu článků souvisejících s COVID-19](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) a zjistit, jaké poznatky z ní dokážeme získat. [Tento blogový příspěvek](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) a [tento článek](https://www.mdpi.com/2504-2289/6/1/4) popisují výzkum, který lze provést nad tímto korpusem článků pomocí NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->