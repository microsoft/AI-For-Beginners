# Inleiding tot neurale netwerken

![Samenvatting van de inhoud over neurale netwerken voor beginners in een doodle](../../../../translated_images/nl/ai-neuralnetworks.1c687ae40bc86e83.webp)

Zoals we in de inleiding hebben besproken, is een van de manieren om intelligentie te bereiken het trainen van een **computermodel** of een **kunstmatig brein**. Sinds het midden van de 20e eeuw hebben onderzoekers verschillende wiskundige modellen geprobeerd, totdat deze richting de afgelopen jaren enorm succesvol bleek. Zulke wiskundige modellen van de hersenen worden **neurale netwerken**.

> Soms worden neurale netwerken *kunstmatige neurale netwerken*, ANNs genoemd, om aan te geven dat we het over modellen hebben en niet over echte netwerken van neuronen.

## Machinaal leren

Neurale netwerken maken deel uit van een groter vakgebied dat **machinaal leren**, heet. Het doel daarvan is gegevens te gebruiken om computermodellen te trainen die problemen kunnen oplossen. Machinaal leren vormt een groot deel van kunstmatige intelligentie, maar klassieke ML behandelen we niet in dit lesprogramma.

> Bezoek ons aparte lesprogramma **[Machinaal leren voor beginners](http://github.com/microsoft/ml-for-beginners)** om meer te leren over klassiek machinaal leren.

Bij machinaal leren gaan we ervan uit dat we een dataset met voorbeelden hebben **X**, en bijbehorende uitvoerwaarden **Y**. Voorbeelden zijn vaak N-dimensionale vectoren die bestaan uit **kenmerken**, en uitvoerwaarden worden **labels**.

We bekijken de twee meest voorkomende problemen binnen machinaal leren:

* **Classificatie**, waarbij we een invoerobject in een of meer klassen moeten indelen.
* **Regressie**, waarbij we voor elk invoervoorbeeld een numerieke waarde moeten voorspellen.

> Wanneer we invoer en uitvoer weergeven als tensors, is de invoerdataset een matrix met afmetingen M&times;N, waarbij M het aantal voorbeelden is en N het aantal kenmerken. De uitvoerlabels Y vormen een vector met afmetingen M.

In dit lesprogramma richten we ons uitsluitend op neurale-netwerkmodellen.

## Een model van een neuron

Uit de biologie weten we dat onze hersenen bestaan uit neurale cellen (neuronen), die elk meerdere ‘ingangen’ hebben (dendrieten) en één ‘uitgang’ (axon). Zowel dendrieten als axonen kunnen elektrische signalen geleiden, en de verbindingen ertussen — synapsen genoemd — kunnen een verschillende mate van geleidbaarheid vertonen, die door neurotransmitters wordt geregeld.

![Model van een neuron](../../../../translated_images/nl/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Model van een neuron](../../../../translated_images/nl/artneuron.1a5daa88d20ebe6f.webp)
----|----
Echt neuron *([Afbeelding](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) van Wikipedia)* | Kunstmatig neuron *(Afbeelding van de auteur)*

Het eenvoudigste wiskundige model van een neuron bevat dus verschillende ingangen X<sub>1</sub>, ..., X<sub>N</sub> en een uitvoer Y, en een reeks gewichten W<sub>1</sub>, ..., W<sub>N</sub>. Een uitvoer wordt als volgt berekend:

<img src="../../../../translated_images/nl/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

waarbij f een niet-lineaire **activeringsfunctie**.

> Vroege modellen van neuronen werden beschreven in het klassieke artikel [Een logische calculus van de ideeën die inherent zijn aan zenuwactiviteit](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) van Warren McCullock en Walter Pitts uit 1943. Donald Hebb stelde in zijn boek ‘[De organisatie van gedrag: een neuropsychologische theorie](https://books.google.com/books?id=VNetYrB8EBoC)’ voor hoe deze netwerken getraind kunnen worden.

## In deze sectie

In deze sectie leren we over:
* [Perceptron](03-Perceptron/README.md), een van de vroegste neurale-netwerkmodellen voor classificatie in twee klassen
* [Meerlagige netwerken](04-OwnFramework/README.md) met een bijbehorend notebook [hoe we ons eigen framework kunnen bouwen](04-OwnFramework/OwnFramework.ipynb)
* [Frameworks voor neurale netwerken](05-Frameworks/README.md), met deze notebooks: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) en [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Overfitting](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->