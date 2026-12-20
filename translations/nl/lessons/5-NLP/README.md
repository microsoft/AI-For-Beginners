# Natuurlijke taalverwerking

![Samenvatting van NLP-taken in een doodle](../../../../translated_images/nl/ai-nlp.b22dcb8ca4707cea.webp)

In dit gedeelte richten we ons op het gebruik van neurale netwerken voor taken die verband houden met **natuurlijke taalverwerking (NLP)**. Er zijn veel NLP-problemen die we door computers willen laten oplossen:

* **Tekstclassificatie** is een typisch classificatieprobleem met betrekking tot tekstsequenties. Voorbeelden zijn het classificeren van e-mailberichten als spam of geen spam, of het categoriseren van artikelen als sport, zakelijk, politiek enzovoort. Ook moeten we bij het ontwikkelen van chatbots vaak begrijpen wat een gebruiker wilde zeggen — in dit geval hebben we te maken met **intentieclassificatie**. Bij intentieclassificatie moeten we vaak met veel categorieën omgaan.
* **Sentimentanalyse** bepaalt het sentiment van een tekst. Dit kan een classificatietaak zijn (bijvoorbeeld positief of negatief) of een regressietaak (waarbij een continue score wordt voorspeld). Bij **aspectgebaseerde sentimentanalyse** (ABSA)kennen we sentiment toe aan verschillende aspecten, bijvoorbeeld: *In dit restaurant vond ik de keuken lekker, maar de sfeer was verschrikkelijk*.
* **Herkenning van benoemde entiteiten** (NER) verwijst naar het probleem van het extraheren van bepaalde entiteiten uit tekst. We willen bijvoorbeeld begrijpen dat in de zin *Ik moet morgen naar Parijs vliegen* het woord *morgen* verwijst naar DATE, en *Parijs* een LOCATION is.  
* **Trefwoorden extraheren** lijkt op NER, maar we willen automatisch woorden extraheren die belangrijk zijn voor de betekenis van de zin, zonder vooraf te trainen op specifieke typen entiteiten.
* **Tekstclustering** kan nuttig zijn als we vergelijkbare zinnen willen groeperen, bijvoorbeeld vergelijkbare verzoeken in gesprekken met de technische ondersteuning.
* **Vraagbeantwoording** verwijst naar het vermogen van een model om een specifieke vraag te beantwoorden. Het model krijgt een tekstfragment en een vraag als invoer en moet aangeven op welke plek in de tekst het antwoord op de vraag staat (of soms de antwoordtekst genereren).
* **Tekstgeneratie** is het vermogen van een model om nieuwe tekst te genereren. Dit kan worden beschouwd als een classificatietaak die de volgende letter voorspelt/of het volgende woord op basis van een *tekstprompt*. Geavanceerde tekstgeneratiemodellen, bekend als grote taalmodellen (de GPT-familie is hiervan een voorbeeld, zie [les 20](./20-LangModels/README.md)), kunnen andere NLP-taken oplossen, zoals classificatie, met behulp van een techniek die [promptprogrammering](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) of [prompt engineering](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Tekstsamenvatting** is een techniek waarbij we een computer lange tekst laten ‘lezen’ en die in een paar zinnen laten samenvatten.
* **Machinevertaling** kan worden gezien als een combinatie van tekstbegrip in de ene taal en tekstgeneratie in een andere taal.

Aanvankelijk werden de meeste NLP-taken opgelost met traditionele methoden, zoals grammatica's. Bij machinevertaling werden bijvoorbeeld parsers gebruikt om de oorspronkelijke zin om te zetten in een syntaxisboom. Vervolgens werden structuren op een hoger semantisch niveau geëxtraheerd om de betekenis van de zin weer te geven. Op basis van die betekenis en de grammatica van de doeltaal werd daarna het resultaat gegenereerd. Tegenwoordig worden veel NLP-taken effectiever opgelost met neurale netwerken.

> Veel klassieke NLP-methoden zijn geïmplementeerd in [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) een Python-bibliotheek. Er is een uitstekend [NLTK Book](https://www.nltk.org/book/) online beschikbaar, waarin wordt uitgelegd hoe verschillende NLP-taken met NLTK kunnen worden opgelost.

In onze cursus richten we ons vooral op het gebruik van neurale netwerken voor NLP, en gebruiken we NLTK waar nodig.

We hebben al geleerd hoe we neurale netwerken kunnen gebruiken voor tabelgegevens en afbeeldingen. Het belangrijkste verschil tussen deze soorten gegevens en tekst is dat tekst een sequentie met variabele lengte is, terwijl de invoergrootte bij afbeeldingen vooraf bekend is. Convolutionele netwerken kunnen patronen uit invoergegevens halen, maar patronen in tekst zijn complexer. Zo kan de ontkenning, ongeacht hoeveel woorden ertussen staan, gescheiden zijn van het onderwerp (bijv. *Ik hou niet van sinaasappels*, tegenover *Ik hou niet van die grote, kleurrijke, lekkere sinaasappels*), en toch moet dat als één patroon worden geïnterpreteerd. Om taal te verwerken, moeten we daarom nieuwe typen neurale netwerken introduceren, zoals *recurrente netwerken* en *transformers*.

## Bibliotheken installeren

De vereisten voor PyTorch (`requirements-pytorch.txt`) en de vereisten voor TensorFlow (`requirements-tf.txt`) zijn bijgewerkt voor de huidige notebooks. Met name:

* De PyTorch-notebooks gebruiken niet langer `torchtext`, waarvan de [ontwikkeling is stopgezet](https://docs.pytorch.org/text/stable/). Ze laden gegevens en bouwen woordenschatten op met de kleine `nlpdata.py` helper in de map van elke les, en de GloVe-vectoren in het embeddings-notebook zijn afkomstig van `gensim.downloader`.
* De TensorFlow-notebooks gebruiken Keras 3 met de versies die zijn vastgelegd in [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). In het bestand staat Hugging Face Transformers niet vermeld: [Transformers v5 verwijdert de TensorFlow-backend](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), dus bouwt het TensorFlow-transformer-notebook zelf een transformerblok en worden Hugging Face BERT-modellen niet gefinetuned; gebruik daarvoor het PyTorch-notebook.
* `tensorflow_text` heeft geen Windows-wheels en wordt daarom alleen op Linux en macOS geïnstalleerd. Geen van de TensorFlow-notebooks heeft het nodig.
* `tensorflow-datasets` importeert `importlib_resources` maar vermeldt het alleen voor Python-versies lager dan 3.9 als vereiste. Daarom staat het zowel in dit bestand als in de cursusvereisten. Ook wordt PyArrow 25.0.0 vastgezet om compatibiliteit met de NumPy 1.26-omgeving van de cursus te behouden. De hoofdvereisten gebruiken nu dezelfde TensorFlow 2.21-reeks; oudere TensorFlow 2.17-omgevingen kunnen een protobuf-conflict hebben (zie [troubleshoot.md](../../troubleshoot.md)).
* Het TensorFlow-notebook voor herkenning van benoemde entiteiten heeft het `ner_dataset.csv` bestand nodig van [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), dat je naar de notebookmap moet downloaden.

Gebruik een geïsoleerde omgeving en controleer de afhankelijkheden voor het notebook dat je kiest. De twee frameworks hebben afzonderlijke vereisten.

**VOLLEDIG UITGEVOERD:** De huidige TensorFlow-vereisten zijn samen met de cursus- en Binder-vereisten geïnstalleerd in Linux Docker met Python 3.11.18 en 3.12.16, NumPy 1.26.4 en SciPy 1.13.1. Vanuit de hoofdmap van de repository `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` zijn alle acht offline controles geslaagd, waaronder gegevensvoorbereiding, tokenisatie, training en het opslaan van modellen.

**SMOKETEST UITGEVOERD:** Eerdere versies van deze vereisten zijn geïnstalleerd met Python 3.13. Daarin zijn de zes TensorFlow Datasets-notebooks en de zeven PyTorch-notebooks uitgevoerd tot en met hun eerste zes codecellen.

**NIET UITGEVOERD:** De NLP-notebooks zijn niet volledig opnieuw uitgevoerd met de bijgewerkte stack. Sommige downloaden datasets of vooraf getrainde modellen (het embeddings-notebook downloadt ongeveer 1,7 GB), waarvoor mogelijk veel schijfruimte en netwerktoegang nodig zijn.

> Je kunt NLP met TensorFlow uitproberen op [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Opmerkingen over de PyTorch-helpercode

De PyTorch-helpers reserveren index 0 voor opvulling en index 1 voor onbekende woorden in de datasetwoordenschat. Als je een externe woordenschat gebruikt zonder `<unk>`geef dan een `unk` index door aan `encode` en zorg ervoor dat het model een overeenkomstige embeddingrij heeft. De gerapporteerde epoch loss is het steekproefgewogen gemiddelde van scalaire batchverliezen; losses die over de batch zijn opgeteld, worden gedeeld door het aantal voorbeelden.

## Waarschuwing voor GPU's

In dit gedeelte trainen we in sommige voorbeelden behoorlijk grote modellen.
* **Gebruik een computer met GPU**: Het is raadzaam je notebooks uit te voeren op een computer met GPU om wachttijden te verkorten wanneer je met grote modellen werkt.
* **Beperkingen van GPU-geheugen**: Werken met een GPU kan ertoe leiden dat het GPU-geheugen vol raakt, vooral bij het trainen van grote modellen.
* **GPU-geheugengebruik**: De hoeveelheid GPU-geheugen die tijdens de training wordt gebruikt, hangt af van verschillende factoren, waaronder de minibatchgrootte.
* **Verklein de minibatchgrootte**: Als je problemen met GPU-geheugen ondervindt, kun je als mogelijke oplossing de minibatchgrootte in je code verkleinen.
* **GPU-geheugen vrijmaken in TensorFlow**: Oudere versies van TensorFlow geven GPU-geheugen mogelijk niet correct vrij wanneer meerdere modellen binnen één Python-kernel worden getraind. Je kunt het GPU-geheugengebruik beheren door TensorFlow zo in te stellen dat het alleen GPU-geheugen toewijst wanneer dat nodig is.
* **Code toevoegen**: Voeg de volgende code toe aan je notebooks om TensorFlow alleen GPU-geheugen te laten toewijzen wanneer dat nodig is:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Als je NLP vanuit een klassiek ML-perspectief wilt leren, bezoek dan [deze lessenreeks](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## In dit gedeelte
In dit gedeelte leren we over:

* [Tekst weergeven als tensors](13-TextRep/README.md)
* [Word Embeddings](14-Embeddings/README.md)
* [Taalmodellering](15-LanguageModeling/README.md)
* [Recurrente neurale netwerken](16-RNN/README.md)
* [Generatieve netwerken](17-GenerativeNetworks/README.md)
* [Transformers](18-Transformers/README.md)
* [Herkenning van benoemde entiteiten](19-NER/README.md)
* [Vooraf getrainde grote taalmodellen](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->