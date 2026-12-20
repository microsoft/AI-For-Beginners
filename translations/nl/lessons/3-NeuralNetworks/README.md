# Inleiding tot neurale netwerken

![Samenvatting van de inhoud over neurale netwerken in een doodle](../../../../translated_images/nl/ai-neuralnetworks.1c687ae40bc86e83.webp)

Zoals we in de inleiding hebben besproken, is een van de manieren om intelligentie te bereiken het trainen van een **computermodel** of een **kunstmatig brein**. Sinds het midden van de 20e eeuw hebben onderzoekers verschillende wiskundige modellen geprobeerd, totdat deze aanpak de afgelopen jaren zeer succesvol bleek. Zulke wiskundige modellen van de hersenen worden **neurale netwerken**.

> Neurale netwerken worden soms ook *kunstmatige neurale netwerken*, of ANN's genoemd, om aan te geven dat we het over modellen hebben en niet over echte netwerken van neuronen.

## Machinaal leren

Neurale netwerken maken deel uit van een groter vakgebied dat **machinaal leren**, wordt genoemd. Het doel daarvan is om gegevens te gebruiken om computermodellen te trainen die problemen kunnen oplossen. Machinaal leren vormt een groot deel van kunstmatige intelligentie, maar in dit curriculum behandelen we klassiek machinaal leren niet.

> Bezoek ons aparte curriculum **[Machinaal leren voor beginners](http://github.com/microsoft/ml-for-beginners)** om meer te leren over klassiek machinaal leren.

Bij machinaal leren gaan we ervan uit dat we een dataset met voorbeelden hebben **X**, en bijbehorende uitvoerwaarden **Y**. Voorbeelden zijn vaak N-dimensionale vectoren die bestaan uit **kenmerken**, en de uitvoerwaarden worden **labels**.

We bekijken de twee meest voorkomende problemen bij machinaal leren:

* **Classificatie**, waarbij we een invoerobject in twee of meer klassen moeten indelen.
* **Regressie**, waarbij we voor elk invoervoorbeeld een numerieke waarde moeten voorspellen.

> Wanneer we invoer en uitvoer als tensors weergeven, is de invoerdataset een matrix met de afmetingen M&times;×N, waarbij M het aantal voorbeelden is en N het aantal kenmerken. De uitvoerlabels Y vormen een vector met de afmeting M.

In dit curriculum richten we ons alleen op neurale-netwerkmodellen.

## Een model van een neuron

Uit de biologie weten we dat onze hersenen bestaan uit neurale cellen, (neuronen), die elk meerdere ‘invoerkanalen’ hebben, (dendrieten) en één ‘uitvoer’ (axon). Zowel dendrieten als axonen kunnen elektrische signalen geleiden, en de verbindingen ertussen — synapsen genoemd — kunnen in verschillende mate geleidend zijn; neurotransmitters reguleren dit.

![Model van een neuron](../../../../translated_images/nl/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Model van een neuron](../../../../translated_images/nl/artneuron.1a5daa88d20ebe6f.webp)
----|----
Echt neuron *([Afbeelding](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) van Wikipedia)* | Kunstmatig neuron *(Afbeelding van de auteur)*

Het eenvoudigste wiskundige model van een neuron bevat dus meerdere invoerwaarden X<sub>1</sub>, ..., X<sub>N</sub> en een uitvoerwaarde Y, plus een reeks gewichten W<sub>1</sub>, ..., W<sub>N</sub>. De uitvoer wordt als volgt berekend:

<img src="../../../../translated_images/nl/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

waarbij f een niet-lineaire **activeringsfunctie**.

> Vroege neuronmodellen werden beschreven in het klassieke artikel [A logical calculus of the ideas immanent in nervous activity](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) van Warren McCullock en Walter Pitts uit 1943. Donald Hebb beschreef in zijn boek ‘[The Organization of Behavior: A Neuropsychological Theory](https://books.google.com/books?id=VNetYrB8EBoC)’ hoe die netwerken kunnen worden getraind.

## In dit onderdeel

In dit onderdeel leren we over:
* [Perceptron](03-Perceptron/README.md), een van de eerste neurale-netwerkmodellen voor classificatie in twee klassen
* [Netwerken met meerdere lagen](04-OwnFramework/README.md) met een bijbehorend notebook [hoe we ons eigen raamwerk kunnen bouwen](04-OwnFramework/OwnFramework.ipynb)
* [Raamwerken voor neurale netwerken](05-Frameworks/README.md), met deze notebooks: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) en [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Overfitting](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->