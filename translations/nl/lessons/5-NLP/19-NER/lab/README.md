# NER

Practicumopdracht uit [AI for Beginners-curriculum](https://github.com/microsoft/ai-for-beginners).

## Opdracht

In dit practicum moet je een model voor named entity recognition trainen voor medische termen.

## De dataset

Om een NER-model te trainen, hebben we een dataset nodig met medische entiteiten die correct zijn gelabeld. [BC5CDR-dataset](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) bevat gelabelde ziekte- en chemische entiteiten uit meer dan 1500 artikelen. Je kunt de dataset downloaden nadat je je op hun website hebt geregistreerd.

De BC5CDR-dataset ziet er als volgt uit:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

In deze dataset staan de titel en de samenvatting van een artikel op de eerste twee regels. Daarna volgen de afzonderlijke entiteiten, met hun begin- en eindposities binnen het blok met de titel en samenvatting. Naast het entiteitstype krijg je ook de ontologie-ID van deze entiteit binnen een bepaalde medische ontologie.

Je moet Python-code schrijven om dit om te zetten naar BIO-codering.

## Het netwerk

Een eerste poging om NER uit te voeren, kun je doen met een LSTM-netwerk, zoals in het voorbeeld dat je tijdens de les hebt gezien. Bij NLP-taken leveren [transformerarchitecturen](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), en met name [BERT-taalmodellen](https://en.wikipedia.org/wiki/BERT_(language_model)) veel betere resultaten op. Vooraf getrainde BERT-modellen begrijpen de algemene structuur van een taal en kunnen met relatief kleine datasets en beperkte rekenkracht worden gefinetuned voor specifieke taken.

Omdat we NER willen toepassen in een medische context, is het logisch om een BERT-model te gebruiken dat is getraind op medische teksten. Microsoft Research heeft een vooraf getraind model uitgebracht met de naam [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (dat voorheen *PubMedBERT*; heette; zie de [publicatie](https://arxiv.org/abs/2007.15779)). Het is vanaf nul vooraf getraind op samenvattingen uit de [PubMed](https://pubmed.ncbi.nlm.nih.gov/) -repository.

De *de facto* standaard voor het trainen van transformermodellen is de bibliotheek [Hugging Face Transformers](https://huggingface.co/) . Deze bevat ook een repository met vooraf getrainde modellen die door de community worden onderhouden, waaronder BiomedBERT. Om dit model te laden en te gebruiken, hebben we slechts een paar regels code nodig:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

Dit levert ons het `model` , dat is gebouwd voor de taak van tokenclassificatie met behulp van `classes` als aantal klassen, en ook het `tokenizer` -object dat de invoertekst in tokens kan opsplitsen. Je moet de dataset naar BIO-formaat converteren, rekening houdend met de tokenisatie van BiomedBERT. Je kunt [dit stukje Python-code](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) als inspiratie gebruiken.

## Conclusie

Deze taak lijkt sterk op de daadwerkelijke taak die je waarschijnlijk krijgt als je meer inzicht wilt krijgen in grote hoeveelheden natuurlijke-taalteksten. In ons geval kunnen we ons getrainde model toepassen op de [dataset met COVID-gerelateerde artikelen](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) en bekijken welke inzichten we kunnen verkrijgen. [Deze blogpost](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) en [dit artikel](https://www.mdpi.com/2504-2289/6/1/4) beschrijven het onderzoek dat met behulp van NER op dit corpus van artikelen kan worden uitgevoerd.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->