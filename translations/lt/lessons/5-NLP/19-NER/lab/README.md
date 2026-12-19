# NER

Laboratorinė užduotis iš [Dirbtinio intelekto pradedantiesiems mokymo programos](https://github.com/microsoft/ai-for-beginners).

## Užduotis

Šioje laboratorinėje užduotyje reikia išmokyti medicinos terminų pavadintų esybių atpažinimo modelį.

## Duomenų rinkinys

Norint išmokyti NER modelį, reikia tinkamai pažymėto duomenų rinkinio su medicininėmis esybėmis. [BC5CDR duomenų rinkinyje](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) yra pažymėtų ligų ir cheminių medžiagų esybių iš daugiau nei 1500 straipsnių. Duomenų rinkinį galite atsisiųsti užsiregistravę jų svetainėje.

BC5CDR duomenų rinkinys atrodo taip:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

Šiame duomenų rinkinyje pirmose dviejose eilutėse pateikiamas straipsnio pavadinimas ir santrauka, o toliau – atskiros esybės su jų pradžios ir pabaigos pozicijomis pavadinimo ir santraukos tekste. Be esybės tipo, gaunate ir jos ontologijos ID tam tikroje medicinos ontologijoje.

Reikės parašyti šiek tiek Python kodo, kad tai būtų konvertuota į BIO kodavimą.

## Tinklas

Pirmąjį NER modelį galima sukurti naudojant LSTM tinklą, kaip mūsų pavyzdyje, kurį matėte per pamoką. Tačiau atliekant NLP užduotis, [transformerių architektūros](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model))ir konkrečiai [BERT kalbos modeliai](https://en.wikipedia.org/wiki/BERT_(language_model)) duoda gerokai geresnių rezultatų. Iš anksto apmokyti BERT modeliai supranta bendrą kalbos struktūrą, todėl juos galima tikslinti konkrečioms užduotims, naudojant palyginti nedidelius duomenų rinkinius ir skaičiavimo išteklius.

Kadangi NER planuojame taikyti medicinoje, prasminga naudoti BERT modelį, apmokytą su medicininiais tekstais. „Microsoft Research“ išleido iš anksto apmokytą modelį, pavadintą [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (anksčiau jis buvo vadinamas *PubMedBERT*; žr. [publikaciją](https://arxiv.org/abs/2007.15779)). Jis buvo apmokytas nuo nulio naudojant santraukas iš [PubMed](https://pubmed.ncbi.nlm.nih.gov/) saugyklos.

Vadinamasis *de facto* standartas transformerių modeliams mokyti yra [„Hugging Face Transformers“](https://huggingface.co/) biblioteka. Joje taip pat yra bendruomenės prižiūrimų iš anksto apmokytų modelių saugykla, kurioje rasite ir BiomedBERT. Norint įkelti ir naudoti šį modelį, tereikia kelių kodo eilučių:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Taip gauname `model` patį modelį, sukurtą žetonų klasifikavimo užduočiai, naudojant `classes` klasių skaičių, taip pat `tokenizer` objektą, galintį suskaidyti įvesties tekstą į žetonus. Duomenų rinkinį reikės konvertuoti į BIO formatą, atsižvelgiant į BiomedBERT žetonizavimą. Galite pasinaudoti [šiuo Python kodo fragmentu](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) kaip įkvėpimo šaltiniu.

## Apibendrinimas

Ši užduotis labai panaši į tą, su kuria tikriausiai susidursite, jei norėsite gauti daugiau įžvalgų iš didelių natūraliosios kalbos tekstų kiekių. Mūsų atveju apmokytą modelį galime pritaikyti [su COVID-19 susijusių straipsnių duomenų rinkiniui](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) ir pažiūrėti, kokių įžvalgų pavyks gauti. [Šiame tinklaraščio įraše](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) ir [šiame straipsnyje](https://www.mdpi.com/2504-2289/6/1/4) aprašomi tyrimai, kuriuos galima atlikti taikant NER šiam straipsnių korpusui.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->