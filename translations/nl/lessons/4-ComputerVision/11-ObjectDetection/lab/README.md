# Hoofddetectie met de Hollywood Heads-dataset

Practicumopdracht uit [AI for Beginners-curriculum](https://github.com/microsoft/ai-for-beginners).

## Opdracht

Het tellen van het aantal mensen op de videostream van een bewakingscamera is een belangrijke taak waarmee we het aantal bezoekers in winkels, drukke uren in een restaurant enzovoort kunnen schatten. Om deze taak op te lossen, moeten we menselijke hoofden vanuit verschillende hoeken kunnen detecteren. Om een objectdetectiemodel te trainen dat menselijke hoofden detecteert, kunnen we gebruikmaken van [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## De dataset

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) bevat 369.846 menselijke hoofden die zijn geannoteerd in 224.740 filmbeelden uit Hollywoodfilms. De gegevens worden aangeleverd in [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) indeling, waarbij voor elke afbeelding ook een XML-beschrijvingsbestand aanwezig is dat er als volgt uitziet:

```xml
<annotation>
	<folder>HollywoodHeads</folder>
	<filename>mov_021_149390.jpeg</filename>
	<source>
		<database>HollywoodHeads 2015 Database</database>
		<annotation>HollywoodHeads 2015</annotation>
		<image>WILLOW</image>
	</source>
	<size>
		<width>608</width>
		<height>320</height>
		<depth>3</depth>
	</size>
	<segmented>0</segmented>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>201</xmin>
			<ymin>1</ymin>
			<xmax>480</xmax>
			<ymax>263</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>3</xmin>
			<ymin>4</ymin>
			<xmax>241</xmax>
			<ymax>285</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
</annotation>
```

In deze dataset is er slechts één objectklasse `head`, en voor elk hoofd krijg je de coördinaten van het begrenzingsvak. Je kunt XML parseren met Python-bibliotheken, of [deze bibliotheek](https://pypi.org/project/pascal-voc/) gebruiken om rechtstreeks met de PASCAL VOC-indeling te werken.

## Objectdetectie trainen 

Je kunt een objectdetectiemodel op een van de volgende manieren trainen:

* Met [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) en de Python-API ervan kun je het model programmatisch in de cloud trainen. Custom Vision kan niet meer dan een paar honderd afbeeldingen gebruiken om het model te trainen, dus moet je mogelijk de dataset beperken.
* Met het voorbeeld uit [de Keras-tutorial](https://keras.io/examples/vision/retinanet/) kun je een RetinaNet-model trainen.
* Gebruik [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) als ingebouwde module in torchvision.
* Een vooraf getrainde detector van torchvision finetunen, zoals beschreven in de [TorchVision-tutorial over het finetunen van objectdetectie](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Dit is de snelste manier om een goed resultaat te behalen op een kleine subset van de dataset; het [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) notitieboek laat zien hoe je zo'n detector laadt en uitvoert.

## Conclusie

Objectdetectie is een taak die vaak nodig is in de industrie. Hoewel er diensten zijn die kunnen worden gebruikt om objectdetectie uit te voeren (zoals [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), is het belangrijk te begrijpen hoe objectdetectie werkt en je eigen modellen te kunnen trainen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->