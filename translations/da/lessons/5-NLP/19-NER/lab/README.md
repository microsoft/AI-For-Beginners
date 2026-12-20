# NER

Laboratorieopgave fra [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Opgave

I denne øvelse skal du træne en model til genkendelse af navngivne entiteter for medicinske termer.

## Datasættet

For at træne en NER-model skal vi bruge et korrekt mærket datasæt med medicinske entiteter. [BC5CDR-datasættet](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) indeholder mærkede sygdoms- og kemikalieentiteter fra mere end 1.500 artikler. Du kan downloade datasættet, når du har oprettet en konto på deres websted.

BC5CDR-datasættet ser sådan ud:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

I dette datasæt indeholder de to første linjer artiklens titel og abstract, og derefter følger de enkelte entiteter med start- og slutpositioner i titel- og abstractblokken. Ud over entitetstypen får du entitetens ontologi-id i en medicinsk ontologi.

Du skal skrive noget Python-kode for at konvertere dette til BIO-kodning.

## Netværket

Et første forsøg på NER kan gøres ved at bruge et LSTM-netværk, som i vores eksempel, du så under lektionen. I NLP-opgaver giver [transformerarkitekturen](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), og især [BERT-sprogmodeller](https://en.wikipedia.org/wiki/BERT_(language_model)) langt bedre resultater. Fortrænede BERT-modeller forstår sprogets generelle struktur og kan finjusteres til specifikke opgaver med relativt små datasæt og lave beregningsomkostninger.

Da vi planlægger at anvende NER inden for det medicinske område, giver det mening at bruge en BERT-model, der er trænet på medicinske tekster. Microsoft Research har udgivet en fortrænet model kaldet [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (den hed tidligere *PubMedBERT*; se [publikationen](https://arxiv.org/abs/2007.15779)). Den blev fortrænet fra bunden på abstracts fra [PubMed](https://pubmed.ncbi.nlm.nih.gov/) -arkivet.

Den *de facto* standard for træning af transformermodeller er [Hugging Face Transformers](https://huggingface.co/) -biblioteket. Det indeholder også et arkiv med fortrænede modeller, der vedligeholdes af fællesskabet, herunder BiomedBERT. For at indlæse og bruge denne model skal vi blot bruge et par linjer kode:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Dette giver os `model` , der er bygget til tokenklassificering ved hjælp af `classes` klasser samt et `tokenizer` objekt, der kan opdele inputteksten i tokens. Du skal konvertere datasættet til BIO-format og tage højde for BiomedBERT-tokeniseringen. Du kan bruge [dette stykke Python-kode](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) som inspiration.

## Konklusion

Denne opgave ligger meget tæt på den slags opgaver, du sandsynligvis vil stå over for, hvis du vil få mere indsigt i store mængder naturlige sprogtekster. I vores tilfælde kan vi anvende den trænede model på [datasættet med COVID-relaterede artikler](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) og se, hvilken indsigt vi kan få. [Dette blogindlæg](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) og [denne artikel](https://www.mdpi.com/2504-2289/6/1/4) beskriver den forskning, der kan udføres på dette korpus af artikler ved hjælp af NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->