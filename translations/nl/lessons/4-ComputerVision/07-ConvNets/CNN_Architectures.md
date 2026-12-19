# Bekende CNN-architecturen

### VGG-16

VGG-16 is een netwerk dat in 2014 een nauwkeurigheid van 92,7% behaalde bij de top-5-classificatie op ImageNet. Het heeft de volgende laagstructuur:

![ImageNet-lagen](../../../../../translated_images/nl/vgg-16-arch1.d901a5583b3a51ba.webp)

Zoals je kunt zien, volgt VGG een traditionele piramidearchitectuur, bestaande uit een reeks convolutie- en poolinglagen.

![ImageNet-piramide](../../../../../translated_images/nl/vgg-16-arch.64ff2137f50dd49f.webp)

> Afbeelding van [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet is een familie van modellen die Microsoft Research in 2015 heeft voorgesteld. Het belangrijkste idee van ResNet is het gebruik van **residuele blokken**:

<img src="../../../../../translated_images/nl/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Afbeelding uit [dit artikel](https://arxiv.org/pdf/1512.03385.pdf)

De reden om een identiteitsdoorgang te gebruiken, is dat onze laag **het verschil** voorspelt tussen het resultaat van een vorige laag en de uitvoer van het residuele blok — vandaar de naam *residueel*. Deze blokken zijn veel eenvoudiger te trainen, en door veel van zulke blokken op elkaar te stapelen, kun je zeer diepe netwerken bouwen (de meest voorkomende varianten zijn ResNet-50, ResNet-101 en ResNet-152, waarbij het getal het aantal lagen aangeeft).

Je kunt dit netwerk ook zien als een netwerk dat zijn complexiteit aan de dataset kan aanpassen. Wanneer je begint met het trainen van het netwerk, zijn de gewichtswaarden aanvankelijk klein en loopt het grootste deel van het signaal via identiteitslagen met een rechtstreekse doorgang. Naarmate de training vordert en de gewichten groter worden, neemt het belang van de netwerkparameters toe en past het netwerk zich aan om over voldoende expressievermogen te beschikken om de trainingsafbeeldingen correct te classificeren.

### Google Inception

De Google Inception-architectuur gaat nog een stap verder en bouwt elke netwerklaag op uit een combinatie van verschillende paden:

<img src="../../../../../translated_images/nl/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Afbeelding van [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Hier moeten we de rol van 1x1-convoluties benadrukken, omdat ze op het eerste gezicht geen zin lijken te hebben. Waarom zouden we de afbeelding met een 1x1-filter willen doorlopen? Je moet echter onthouden dat convolutiefilters ook met meerdere dieptekanalen werken (oorspronkelijk de RGB-kleuren, en in volgende lagen kanalen voor verschillende filters); een 1x1-convolutie wordt gebruikt om die invoerkanalen met verschillende trainbare gewichten met elkaar te mengen. Je kunt dit ook zien als downsampling (pooling) over de kanaaldimensie.

Hier is [een goede blogpost](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) over dit onderwerp, en [het oorspronkelijke artikel](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet is een familie van modellen met een kleinere omvang, geschikt voor mobiele apparaten. Gebruik ze als je weinig middelen tot je beschikking hebt en een beetje nauwkeurigheid kunt inleveren. Het belangrijkste idee erachter is de zogenaamde **dieptegewijs scheidbare convolutie**, waarmee convolutiefilters kunnen worden weergegeven als een combinatie van ruimtelijke convoluties en een 1x1-convolutie over dieptekanalen. Dit vermindert het aantal parameters aanzienlijk, waardoor het netwerk kleiner wordt en bovendien eenvoudiger te trainen is met minder gegevens.

Hier is [een goede blogpost over MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Conclusie

In deze unit heb je kennisgemaakt met het belangrijkste concept achter neurale netwerken voor computervisie: convolutionele netwerken. Architecturen uit de praktijk die beeldclassificatie, objectdetectie en zelfs beeldgeneratie mogelijk maken, zijn allemaal gebaseerd op CNN's, maar hebben meer lagen en enkele aanvullende trainingstrucs.

## 🚀 Uitdaging

In de bijbehorende notebooks staan onderaan aantekeningen over hoe je een hogere nauwkeurigheid kunt behalen. Voer enkele experimenten uit om te zien of je de nauwkeurigheid kunt verbeteren.

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Herhaling en zelfstudie

Hoewel CNN's het vaakst worden gebruikt voor computervisietaken, zijn ze over het algemeen geschikt om patronen met een vaste grootte te extraheren. Als we bijvoorbeeld met geluid werken, willen we CNN's misschien ook gebruiken om naar specifieke patronen in een audiosignaal te zoeken. In dat geval zijn de filters eendimensionaal (en wordt dit een 1D-CNN genoemd). Soms wordt ook een 3D-CNN gebruikt om kenmerken in een multidimensionale ruimte te extraheren, zoals bepaalde gebeurtenissen in een video. Een CNN kan bepaalde patronen vastleggen van kenmerken die in de loop van de tijd veranderen. Verdiep je in andere taken waarvoor CNN's kunnen worden gebruikt.

## [Opdracht](lab/README.md)

In dit practicum moet je verschillende katten- en hondenrassen classificeren. Deze afbeeldingen zijn complexer en hebben een hogere dimensie dan de MNIST-dataset, en er zijn meer dan 10 klassen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->