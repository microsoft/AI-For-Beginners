# NER

Laboratórna úloha z [Učebných osnov AI pre začiatočníkov](https://github.com/microsoft/ai-for-beginners).

## Úloha

V tomto laboratórnom cvičení musíte natrénovať model na rozpoznávanie pomenovaných entít v medicínskych termínoch.

## Dataset

Na trénovanie modelu NER potrebujeme správne označený dataset s medicínskymi entitami. [Dataset BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) obsahuje označené entity chorôb a chemických látok z viac než 1 500 článkov. Dataset si môžete stiahnuť po registrácii na ich webovej stránke.

Dataset BC5CDR vyzerá takto:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

V tomto datasete sa v prvých dvoch riadkoch nachádza názov a abstrakt článku a potom jednotlivé entity s počiatočnými a koncovými pozíciami v bloku názov+abstrakt. Okrem typu entity získate aj ID tejto entity v rámci určitej medicínskej ontológie.

Budete musieť napísať kód v jazyku Python, ktorý to prevedie na kódovanie BIO.

## Sieť

Prvý pokus o rozpoznávanie pomenovaných entít možno uskutočniť pomocou siete LSTM, ako v príklade, ktorý ste videli počas lekcie. V úlohách NLP však [architektúra transformerov](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), a konkrétne [jazykové modely BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) dosahujú oveľa lepšie výsledky. Vopred natrénované modely BERT rozumejú všeobecnej štruktúre jazyka a možno ich doladiť na konkrétne úlohy s pomerne malými datasetmi a nízkymi výpočtovými nákladmi.

Keďže plánujeme použiť NER v medicínskom prostredí, dáva zmysel použiť model BERT natrénovaný na medicínskych textoch. Microsoft Research vydala vopred natrénovaný model s názvom [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (predtým sa nazýval *PubMedBERT*; pozrite si [publikáciu](https://arxiv.org/abs/2007.15779)). Bol natrénovaný od základu na abstraktoch z repozitára [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

Za *de facto* štandard na trénovanie modelov transformerov sa považuje knižnica [Hugging Face Transformers](https://huggingface.co/) . Obsahuje aj repozitár vopred natrénovaných modelov spravovaných komunitou vrátane BiomedBERT. Na načítanie a použitie tohto modelu nám stačí pár riadkov kódu:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Získame tak `model` samotný model, vytvorený na úlohu klasifikácie tokenov pomocou `classes` počtu tried, ako aj `tokenizer` objekt, ktorý dokáže rozdeliť vstupný text na tokeny. Budete musieť previesť dataset do formátu BIO a zohľadniť pritom tokenizáciu BiomedBERT. Ako inšpiráciu môžete použiť [tento úryvok kódu v jazyku Python](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) ako východisko.

## Zhrnutie

Táto úloha sa veľmi podobá skutočnej úlohe, s ktorou sa pravdepodobne stretnete, ak chcete získať hlbší prehľad o veľkých objemoch textov v prirodzenom jazyku. V našom prípade môžeme použiť natrénovaný model na [datasete článkov súvisiacich s ochorením COVID](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) a zistiť, aké poznatky z toho dokážeme získať. [Tento blogový príspevok](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) a [táto štúdia](https://www.mdpi.com/2504-2289/6/1/4) opisujú výskum, ktorý možno vykonať pomocou NER na tomto korpuse článkov.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->