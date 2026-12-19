# NER

Laboratorieoppgave fra [AI for Beginners-læreplanen](https://github.com/microsoft/ai-for-beginners).

## Oppgave

I denne laboppgaven må du trene en modell for gjenkjenning av navngitte entiteter for medisinske termer.

## Datasettet

For å trene en NER-modell trenger vi et korrekt merket datasett med medisinske entiteter. [BC5CDR-datasettet](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) inneholder merkede sykdoms- og kjemikalieentiteter fra over 1500 artikler. Du kan laste ned datasettet etter at du har registrert deg på nettstedet deres.

BC5CDR-datasettet ser slik ut:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

I dette datasettet står artikkelens tittel og sammendrag på de to første linjene. Deretter følger de enkelte entitetene, med start- og sluttposisjoner i tittel- og sammendragsblokken. I tillegg til entitetstypen får du ontologi-ID-en for entiteten i en medisinsk ontologi.

Du må skrive litt Python-kode for å konvertere dette til BIO-koding.

## Nettverket

Et første forsøk på NER kan gjøres ved å bruke et LSTM-nettverk, slik som i eksemplet du så i leksjonen. I NLP-oppgaver gir imidlertid [transformerarkitekturen](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), og spesielt [BERT-språkmodeller](https://en.wikipedia.org/wiki/BERT_(language_model)) mye bedre resultater. Forhåndstrente BERT-modeller forstår den generelle strukturen i et språk og kan finjusteres for spesifikke oppgaver med relativt små datasett og lave beregningskostnader.

Siden vi planlegger å bruke NER i en medisinsk sammenheng, er det fornuftig å bruke en BERT-modell som er trent på medisinske tekster. Microsoft Research har utgitt en forhåndstrent modell kalt [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (den het tidligere *PubMedBERT*; se [publikasjonen](https://arxiv.org/abs/2007.15779)). Den ble forhåndstrent fra grunnen av på sammendrag fra [PubMed](https://pubmed.ncbi.nlm.nih.gov/) -arkivet.

Den *de facto* standarden for trening av transformermodeller er [Hugging Face Transformers](https://huggingface.co/) -biblioteket. Det inneholder også et arkiv med forhåndstrente modeller som vedlikeholdes av fellesskapet, blant annet BiomedBERT. For å laste inn og bruke denne modellen trenger vi bare et par kodelinjer:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Dette gir oss `model` selve modellen, som er bygget for tokenklassifisering med `classes` antall klasser, samt et `tokenizer` objekt som kan dele opp inndatateksten i tokener. Du må konvertere datasettet til BIO-format og ta hensyn til BiomedBERT-tokeniseringen. Du kan bruke [denne Python-kodesnutten](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) som inspirasjon.

## Oppsummering

Denne oppgaven ligger svært nær den faktiske oppgaven du sannsynligvis vil stå overfor hvis du ønsker å få mer innsikt i store mengder tekst på naturlig språk. I vårt tilfelle kan vi bruke den trente modellen på [datasettet med COVID-relaterte artikler](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) og se hvilken innsikt vi kan få. [Dette blogginnlegget](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) og [denne artikkelen](https://www.mdpi.com/2504-2289/6/1/4) beskriver forskningen som kan utføres på dette artikkelkorpuset ved hjelp av NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->