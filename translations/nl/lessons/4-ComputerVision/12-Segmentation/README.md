# Segmentatie

We hebben eerder geleerd over Object Detection, waarmee we objecten in de afbeelding kunnen lokaliseren door hun *begrenzingskaders*. te voorspellen. Voor sommige taken hebben we echter niet alleen begrenzingskaders nodig, maar ook een nauwkeurigere lokalisatie van objecten. Deze taak heet  **segmentatie**.

## [Quiz vóór de les](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentatie kan worden gezien als **pixelclassificatie**, terwijl we voor **elke** pixel van de afbeelding de klasse moeten voorspellen (*achtergrond* waarbij achtergrond een van de klassen is). Er zijn twee hoofdalgoritmen voor segmentatie:

* **Semantische segmentatie** geeft alleen de pixelklasse aan en maakt geen onderscheid tussen verschillende objecten van dezelfde klasse
* **Instantiesegmentatie** verdeelt klassen in verschillende instanties.

Bij instantiesegmentatie zijn deze schapen verschillende objecten, maar bij semantische segmentatie worden alle schapen weergegeven als één klasse.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/nl/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Afbeelding uit [deze blogpost](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Er zijn verschillende neurale architecturen voor segmentatie, maar ze hebben allemaal dezelfde structuur. In zekere zin lijkt deze op de auto-encoder waarover je eerder hebt geleerd, maar in plaats van de oorspronkelijke afbeelding te ontleden, is ons doel om een **masker**. te ontleden. Een segmentatienetwerk bestaat dus uit de volgende onderdelen:

* **Encoder** haalt kenmerken uit de invoerafbeelding
* **Decoder** zet die kenmerken om in de **maskerafbeelding**, met dezelfde afmetingen en een aantal kanalen dat overeenkomt met het aantal klassen.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/nl/segm.92442f2cb42ff4fa.webp" width="80%">

> Afbeelding uit [deze publicatie](https://arxiv.org/pdf/2001.05566.pdf)

We moeten vooral de verliesfunctie bespreken die voor segmentatie wordt gebruikt. Bij gewone auto-encoders moeten we de overeenkomst tussen twee afbeeldingen meten; daarvoor kunnen we de gemiddelde kwadratische fout gebruiken (MSE) . Bij segmentatie geeft elke pixel in de doelmaskerafbeelding het klassennummer weer, (one-hot-gecodeerd langs de derde dimensie), dus moeten we verliesfuncties gebruiken die specifiek zijn voor classificatie: cross-entropieverlies, gemiddeld over alle pixels. Als het masker binair is, wordt **binaire cross-entropieverliesfunctie** (BCE) gebruikt.

> ✅ One-hot-codering is een manier om een klasselabel te coderen als een vector waarvan de lengte gelijk is aan het aantal klassen. Bekijk [dit artikel](https://datagy.io/sklearn-one-hot-encode/) over deze techniek.

## Segmentatie voor medische beeldvorming

In deze les passen we segmentatie toe door het netwerk te trainen om menselijke naevi te herkennen (ook wel moedervlekken genoemd) op medische afbeeldingen. De afbeeldingen zijn afkomstig uit de PH²-dermoscopische afbeeldingsdatabase, beschreven in [het artikel van Mendonça en collega's uit 2013](https://doi.org/10.1109/EMBC.2013.6610779). De link naar het eerdere archief is niet beschikbaar en een actuele, geautoriseerde download en de bijbehorende voorwaarden zijn niet geverifieerd. Raadpleeg de notitie over de datasetconfiguratie in een van beide notebooks voordat je verdergaat. Deze dataset bevat 200 afbeeldingen van drie klassen: typische naevus, atypische naevus en melanoom. Alle afbeeldingen bevatten ook een bijbehorend **masker** dat de naevus omlijnt.

> ✅ Deze techniek is bijzonder geschikt voor dit type medische beeldvorming, maar welke andere toepassingen in de praktijk kun je bedenken?

<img alt="navi" src="../../../../../translated_images/nl/navi.2f20b727910110ea.webp"/>

> Afbeelding uit de PH<sup>2</sup> Database

We trainen een model om elke naevus van de achtergrond te segmenteren.

## ✍️ Oefeningen: semantische segmentatie

Open de onderstaande notebooks om meer te leren over verschillende architecturen voor semantische segmentatie, ermee te oefenen en ze in actie te zien.

* [Semantic Segmentation Pytorch](SemanticSegmentationPytorch.ipynb)
* [Semantic Segmentation TensorFlow](SemanticSegmentationTF.ipynb)

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Conclusie

Segmentatie is een zeer krachtige techniek voor beeldclassificatie: hiermee ga je verder dan begrenzingskaders en classificeer je pixels. Deze techniek wordt onder meer gebruikt in medische beeldvorming.

## 🚀 Uitdaging

Lichaamssegmentatie is een van de veelvoorkomende taken die we met afbeeldingen van mensen kunnen uitvoeren. Andere belangrijke taken zijn onder meer **skeletdetectie** en **posedetectie**. Probeer de [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) -bibliotheek uit om te zien hoe posedetectie kan worden gebruikt.

## Herhaling en zelfstudie

Dit [Wikipedia-artikel](https://wikipedia.org/wiki/Image_segmentation) biedt een goed overzicht van de verschillende toepassingen van deze techniek. Verdiep je zelfstandig in de deelgebieden instantiesegmentatie en panoptische segmentatie binnen dit onderzoeksgebied.

## [Opdracht](lab/README.md)

Probeer in dit practicum **segmentatie van het menselijk lichaam** met behulp van [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) van Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->