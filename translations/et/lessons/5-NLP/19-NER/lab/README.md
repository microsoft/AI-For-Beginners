# NER

Laboriülesanne kursusest [AI for Beginnersi õppekava](https://github.com/microsoft/ai-for-beginners).

## Ülesanne

Selles laboris tuleb treenida meditsiiniterminite jaoks nimetatud olemite tuvastamise mudel.

## Andmestik

NER-mudeli treenimiseks vajame meditsiinilisi olemeid sisaldavat nõuetekohaselt märgendatud andmestikku. [BC5CDR-andmestik](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) sisaldab enam kui 1500 artikli põhjal märgendatud haigusi ja keemilisi olemeid. Andmestiku saab alla laadida pärast veebisaidil registreerumist.

BC5CDR-andmestik näeb välja selline:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

Selles andmestikus on kahel esimesel real artikli pealkiri ja kokkuvõte ning seejärel üksikud olemid koos algus- ja lõppasukohtadega pealkirja ja kokkuvõtte tekstis. Lisaks olemi tüübile saate selle olemi ontoloogia ID mõnes meditsiini ontoloogias.

Peate kirjutama Pythoni koodi, mis teisendab selle BIO-kodeeringusse.

## Võrk

Esimese NER-i katse võib teha LSTM-võrgu abil, nagu meie näites, mida nägite õppetunni ajal. NLP-ülesannetes aga [transformer-arhitektuur](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), ja täpsemalt [BERTi keelemudelid](https://en.wikipedia.org/wiki/BERT_(language_model)) annavad palju paremaid tulemusi. Eeltreenitud BERTi mudelid mõistavad keele üldist struktuuri ning neid saab suhteliselt väikeste andmestike ja arvutusressursikuluga konkreetsete ülesannete jaoks peenhäälestada.

Kuna plaanime rakendada NER-i meditsiinivaldkonnas, on mõistlik kasutada meditsiinitekstidel treenitud BERTi mudelit. Microsoft Research on välja andnud eeltreenitud mudeli nimega [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (varem kandis see nime *PubMedBERT*; vt [publikatsiooni](https://arxiv.org/abs/2007.15779)). See eeltreeniti nullist [PubMed](https://pubmed.ncbi.nlm.nih.gov/) hoidla kokkuvõtetel.

Transformer-mudelite treenimise *de facto* standard on [Hugging Face Transformers](https://huggingface.co/) teek. See sisaldab ka kogukonna hallatavate eeltreenitud mudelite hoidlat, sealhulgas BiomedBERTi. Selle mudeli laadimiseks ja kasutamiseks piisab paarist koodireast:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

See annab meile `model` enda, mis on loodud tokenite klassifitseerimise ülesande jaoks, kasutades `classes` klassi, samuti `tokenizer` objekti, mis suudab sisendteksti tokeniteks jagada. Andmestik tuleb teisendada BIO-vormingusse, arvestades BiomedBERTi tokeniseerimist. Inspiratsiooniks võite kasutada [seda Pythoni koodilõiku](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) inspiratsioonina.

## Kokkuvõte

See ülesanne on väga sarnane tegelikule ülesandele, millega tõenäoliselt kokku puutute, kui soovite saada rohkem teadmisi suurtest loomuliku keele tekstide kogumitest. Meie puhul saame treenitud mudelit rakendada [COVIDiga seotud artiklite andmestikule](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) ja vaadata, milliseid teadmisi saame hankida. [See blogipostitus](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) ja [see artikkel](https://www.mdpi.com/2504-2289/6/1/4) kirjeldavad NER-i abil selle artiklikorpuse kohta tehtavaid uuringuid.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->