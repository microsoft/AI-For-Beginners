# Generatieve netwerken

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Recurrente neurale netwerken (RNN's) en hun gated celvarianten, zoals Long Short-Term Memory-cellen (LSTM's) en Gated Recurrent Units (GRU's) bieden een mechanisme voor taalmodellering, omdat ze de woordvolgorde kunnen leren en voorspellingen kunnen doen voor het volgende woord in een reeks. Hierdoor kunnen we RNN's gebruiken voor **generatieve taken**, zoals gewone tekstgeneratie, machinevertaling en zelfs het beschrijven van afbeeldingen.

> ✅ Denk aan alle momenten waarop je baat hebt gehad bij generatieve taken, zoals tekst aanvullen terwijl je typt. Zoek informatie op over je favoriete toepassingen om te zien of ze RNN's gebruiken.

In de RNN-architectuur die we in de vorige eenheid hebben besproken, produceerde elke RNN-eenheid de volgende verborgen toestand als uitvoer. We kunnen echter ook een extra uitvoer toevoegen aan elke recurrente eenheid, waardoor we een **reeks** (kunnen uitvoeren die even lang is als de oorspronkelijke reeks). Bovendien kunnen we RNN-eenheden gebruiken die niet bij elke stap invoer accepteren, maar alleen een initiële toestandsvector ontvangen en vervolgens een reeks uitvoerwaarden produceren.

Dit maakt verschillende neurale architecturen mogelijk, zoals hieronder weergegeven:

![Afbeelding met veelvoorkomende patronen van recurrente neurale netwerken.](../../../../../translated_images/nl/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Afbeelding uit de blogpost [De onredelijke effectiviteit van recurrente neurale netwerken](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) van [Andrej Karpaty](http://karpathy.github.io/)

* **Een-op-een** is een traditioneel neuraal netwerk met één invoer en één uitvoer
* **Een-op-veel** is een generatieve architectuur die één invoerwaarde accepteert en een reeks uitvoerwaarden genereert. Als we bijvoorbeeld een netwerk voor **het beschrijven van afbeeldingen** willen trainen dat een tekstuele beschrijving van een afbeelding maakt, kunnen we een afbeelding als invoer gebruiken, deze door een CNN halen om de verborgen toestand te verkrijgen en vervolgens een recurrente keten woord voor woord een bijschrift laten genereren
* **Veel-op-een** komt overeen met de RNN-architecturen die we in de vorige eenheid hebben beschreven, zoals tekstclassificatie
* **Veel-op-veel**, of **sequence-to-sequence** komt overeen met taken zoals **machinevertaling**, waarbij de eerste RNN alle informatie uit de invoerreeks verzamelt in de verborgen toestand, waarna een andere RNN-keten deze toestand uitrolt tot de uitvoerreeks.

In deze eenheid richten we ons op eenvoudige generatieve modellen waarmee we tekst kunnen genereren. Voor de eenvoud gebruiken we tokenisatie op tekenniveau.

We trainen deze RNN om stap voor stap tekst te genereren. Bij elke stap nemen we een reeks tekens met een lengte van `nchars`, en vragen we het netwerk om voor elk invoerteken het volgende teken als uitvoer te genereren:

![Afbeelding met een voorbeeld van RNN-generatie van het woord 'HELLO'.](../../../../../translated_images/nl/rnn-generate.56c54afb52f9781d.webp)

Bij het genereren van tekst (tijdens inferentie), beginnen we met een **prompt**, die door RNN-cellen wordt verwerkt om de tussenliggende toestand te genereren. Vervolgens begint de tekstgeneratie vanuit deze toestand. We genereren telkens één teken en geven de toestand en het gegenereerde teken door aan een andere RNN-cel om het volgende teken te genereren, totdat we genoeg tekens hebben gegenereerd.

<img src="../../../../../translated_images/nl/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Afbeelding van de auteur

## ✍️ Oefeningen: generatieve netwerken

Ga verder met leren in de volgende notebooks:

* [Generatieve netwerken met PyTorch](GenerativePyTorch.ipynb)
* [Generatieve netwerken met TensorFlow](GenerativeTF.ipynb)

## Zachte tekstgeneratie en temperatuur

De uitvoer van elke RNN-cel is een kansverdeling van tekens. Als we steeds het teken met de hoogste kans kiezen als het volgende teken in de gegenereerde tekst, kan de tekst vaak in een herhalende lus terechtkomen, waarbij dezelfde tekenreeksen steeds opnieuw verschijnen, zoals in dit voorbeeld:

```
today of the second the company and a second the company ...
```

Als we echter naar de kansverdeling voor het volgende teken kijken, kan het verschil tussen enkele van de hoogste kansen klein zijn. Het ene teken kan bijvoorbeeld een kans van 0,2 hebben en een ander 0,19, enzovoort. Wanneer we bijvoorbeeld het volgende teken in de reeks zoeken '*play*', kan het volgende teken evengoed een spatie zijn als **e** (zoals in het woord *player*).

Hieruit kunnen we afleiden dat het niet altijd 'eerlijk' is om het teken met de hoogste kans te kiezen, omdat de keuze voor het teken met de op één na hoogste kans nog steeds tot betekenisvolle tekst kan leiden. Het is verstandiger om **tekens te trekken** uit de kansverdeling die de netwerkuitvoer geeft. We kunnen ook een parameter gebruiken, de **temperatuur**, waarmee de kansverdeling vlakker wordt als we meer willekeur willen toevoegen, of juist steiler als we vaker de tekens met de hoogste kans willen kiezen.

Bekijk hoe deze zachte tekstgeneratie is geïmplementeerd in de notebooks waarnaar hierboven wordt verwezen.

## Conclusie

Hoewel tekstgeneratie op zichzelf nuttig kan zijn, liggen de belangrijkste voordelen in de mogelijkheid om met RNN's tekst te genereren op basis van een initiële kenmerkvector. Zo wordt tekstgeneratie bijvoorbeeld gebruikt bij machinevertaling (sequence-to-sequence; in dit geval wordt de toestandsvector van de *encoder* gebruikt om het vertaalde bericht te genereren of te *decoderen* vertaalde bericht), of bij het genereren van een tekstuele beschrijving van een afbeelding (waarbij de kenmerkvector afkomstig is van een CNN-extractor).

## 🚀 Uitdaging

Volg enkele lessen over dit onderwerp op Microsoft Learn

* Tekst genereren met [PyTorch](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Herhaling en zelfstudie

Hier zijn enkele artikelen om je kennis uit te breiden

* Verschillende benaderingen voor tekstgeneratie met Markov-ketens, LSTM en GPT-2: [blogpost](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Voorbeeld van tekstgeneratie in de [Keras-documentatie](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Opdracht](lab/README.md)

We hebben gezien hoe je tekst teken voor teken kunt genereren. In het practicum onderzoek je tekstgeneratie op woordniveau.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->