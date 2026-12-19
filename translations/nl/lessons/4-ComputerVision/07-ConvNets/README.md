# Convolutionele neurale netwerken

We hebben eerder gezien dat neurale netwerken goed met afbeeldingen overweg kunnen en dat zelfs een perceptron met één laag handgeschreven cijfers uit de MNIST-dataset met een redelijke nauwkeurigheid kan herkennen. De MNIST-dataset is echter heel bijzonder: alle cijfers staan midden in de afbeelding, waardoor de taak eenvoudiger wordt.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/13)

In de praktijk willen we objecten op een afbeelding kunnen herkennen, ongeacht hun precieze locatie. Computer vision verschilt van algemene classificatie, omdat we, wanneer we een bepaald object op de afbeelding proberen te vinden, de afbeelding scannen op zoek naar specifieke **patronen** en hun combinaties. Wanneer we bijvoorbeeld een kat zoeken, kijken we eerst naar horizontale lijnen die snorharen kunnen vormen. Een bepaalde combinatie van snorharen kan ons vervolgens vertellen dat het daadwerkelijk om een afbeelding van een kat gaat. De relatieve positie en aanwezigheid van bepaalde patronen zijn belangrijk, niet hun precieze positie op de afbeelding.

Om patronen te extraheren, gebruiken we het begrip **convolutionele filters**. Zoals je weet, wordt een afbeelding weergegeven door een 2D-matrix of een 3D-tensor met kleurdiepte. Een filter toepassen betekent dat we een relatief kleine **filterkern** matrix nemen en voor elke pixel in de oorspronkelijke afbeelding het gewogen gemiddelde met aangrenzende punten berekenen. We kunnen dit zien als een klein venster dat over de hele afbeelding schuift en alle pixels middelt volgens de gewichten in de filterkernmatrix.

![Filter voor verticale randen](../../../../../translated_images/nl/filter-vert.b7148390ca0bc356.webp) | ![Filter voor horizontale randen](../../../../../translated_images/nl/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Afbeelding van Dmitry Soshnikov

Als we bijvoorbeeld filters van 3x3 toepassen voor verticale en horizontale randen op de MNIST-cijfers, krijgen we highlights ((bijv. hoge waarden)) op de plaatsen waar zich verticale en horizontale randen in de oorspronkelijke afbeelding bevinden. Deze twee filters kunnen dus worden gebruikt om naar randen te 'zoeken'. Op vergelijkbare wijze kunnen we verschillende filters ontwerpen om naar andere patronen op laag niveau te zoeken:

<img src="../../../../../translated_images/nl/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Afbeelding van [Leung-Malik-filterbank](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Hoewel we de filters handmatig kunnen ontwerpen om bepaalde patronen te extraheren, kunnen we het netwerk ook zo ontwerpen dat het de patronen automatisch leert. Dit is een van de belangrijkste ideeën achter CNN's.

## Belangrijkste ideeën achter CNN's

De werking van CNN's is gebaseerd op de volgende belangrijke ideeën:

* Convolutionele filters kunnen patronen extraheren
* We kunnen het netwerk zo ontwerpen dat de filters automatisch worden getraind
* We kunnen dezelfde aanpak gebruiken om patronen in kenmerken op hoog niveau te vinden, niet alleen in de oorspronkelijke afbeelding. Zo werkt kenmerkextractie in CNN's op basis van een hiërarchie van kenmerken, beginnend met combinaties van pixels op laag niveau en oplopend tot combinaties op hoger niveau van afbeeldingsonderdelen.

![Hiërarchische kenmerkextractie](../../../../../translated_images/nl/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Afbeelding uit [een artikel van Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), gebaseerd op [hun onderzoek](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Oefeningen: convolutionele neurale netwerken

Laten we verder onderzoeken hoe convolutionele neurale netwerken werken en hoe we trainbare filters kunnen realiseren door de bijbehorende notebooks te doorlopen:

* [Convolutionele neurale netwerken - PyTorch](ConvNetsPyTorch.ipynb)
* [Convolutionele neurale netwerken - TensorFlow](ConvNetsTF.ipynb)

## Piramidearchitectuur

De meeste CNN's die voor beeldverwerking worden gebruikt, volgen een zogenoemde piramidearchitectuur. De eerste convolutionele laag die op de oorspronkelijke afbeeldingen wordt toegepast, heeft doorgaans een relatief klein aantal filters (8-16) (8-16), die overeenkomen met verschillende pixelcombinaties, zoals horizontale/en verticale lijnsegmenten. Op het volgende niveau verkleinen we de ruimtelijke dimensie van het netwerk en vergroten we het aantal filters, wat overeenkomt met meer mogelijke combinaties van eenvoudige kenmerken. Bij elke laag nemen de ruimtelijke dimensies van de afbeelding af en groeit het aantal filters naarmate we de uiteindelijke classifier naderen.

Laten we als voorbeeld eens kijken naar de architectuur van VGG-16, een netwerk dat in 2014 een top-5-classificatienauwkeurigheid van 92,7% behaalde op ImageNet:

![ImageNet-lagen](../../../../../translated_images/nl/vgg-16-arch1.d901a5583b3a51ba.webp)

![ImageNet-piramide](../../../../../translated_images/nl/vgg-16-arch.64ff2137f50dd49f.webp)

> Afbeelding van [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Bekendste CNN-architecturen

[Ga verder met je studie van de bekendste CNN-architecturen](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->