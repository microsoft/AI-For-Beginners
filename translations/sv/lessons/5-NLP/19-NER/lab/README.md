# NER

Laborationsuppgift från [AI för nybörjare – kursplan](https://github.com/microsoft/ai-for-beginners).

## Uppgift

I den här laborationen ska du träna en modell för igenkänning av namngivna entiteter för medicinska termer.

## Datasetet

För att träna en NER-modell behöver vi ett korrekt annoterat dataset med medicinska entiteter. [BC5CDR-datasetet](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) innehåller annoterade sjukdoms- och kemikalieentiteter från över 1 500 artiklar. Du kan ladda ned datasetet efter att du har registrerat dig på deras webbplats.

BC5CDR-datasetet ser ut så här:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

I det här datasetet finns artikelns titel och sammanfattning på de två första raderna, följt av enskilda entiteter med start- och slutpositioner inom titel- och sammanfattningsblocket. Utöver entitetstypen får du även entitetens ontologi-ID inom en viss medicinsk ontologi.

Du behöver skriva lite Python-kod för att konvertera detta till BIO-kodning.

## Nätverket

Ett första försök med NER kan göras med ett LSTM-nätverk, som i exemplet du såg under lektionen. Inom NLP-uppgifter ger dock [transformerarkitekturen](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), och i synnerhet [BERT-språkmodeller](https://en.wikipedia.org/wiki/BERT_(language_model)) mycket bättre resultat. Förtränade BERT-modeller förstår språkets allmänna struktur och kan finjusteras för specifika uppgifter med relativt små dataset och låga beräkningskostnader.

Eftersom vi planerar att använda NER inom det medicinska området är det rimligt att använda en BERT-modell som tränats på medicinska texter. Microsoft Research har släppt en förtränad modell som heter [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (som tidigare hette *PubMedBERT*; se [publikationen](https://arxiv.org/abs/2007.15779)). Den förtränades från grunden på sammanfattningar från [PubMed](https://pubmed.ncbi.nlm.nih.gov/) arkivet.

Den *de facto* standardiserade metoden för att träna transformermodeller är [Hugging Face Transformers](https://huggingface.co/) biblioteket. Det innehåller också ett arkiv med förtränade modeller som underhålls av communityn, däribland BiomedBERT. För att läsa in och använda den här modellen behöver vi bara några rader kod:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Detta ger oss `model` själva, byggd för tokenklassificeringsuppgiften med `classes` antalet klasser, samt ett `tokenizer` objekt som kan dela upp inmatningstexten i token. Du behöver konvertera datasetet till BIO-format och ta hänsyn till BiomedBERT-tokeniseringen. Du kan använda [den här Python-kodsnutten](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) som inspiration.

## Slutsats

Den här uppgiften ligger mycket nära den faktiska uppgift du sannolikt kommer att ställas inför om du vill få fler insikter från stora mängder naturliga språktexter. I vårt fall kan vi använda vår tränade modell på [datasetet med covidrelaterade artiklar](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) och se vilka insikter vi kan få. [Det här blogginlägget](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) och [den här artikeln](https://www.mdpi.com/2504-2289/6/1/4) beskriver vilken forskning som kan göras med NER på den här artikelsamlingen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->