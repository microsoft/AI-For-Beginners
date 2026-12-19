# Hoofddetectie met de Hollywood Heads-dataset

Labopdracht uit het [curriculum AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## Opdracht

Het tellen van het aantal mensen op videobeelden van een bewakingscamera is een belangrijke taak waarmee we het aantal bezoekers in winkels, drukke uren in een restaurant enzovoort kunnen inschatten. Om deze taak uit te voeren, moeten we menselijke hoofden vanuit verschillende hoeken kunnen detecteren. Om een objectdetectiemodel te trainen dat menselijke hoofden detecteert, kunnen we gebruikmaken van de [Hollywood Heads-dataset](https://www.di.ens.fr/willow/research/headdetection/).

## De dataset

[Hollywood Heads-dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) bevat 369.846 menselijke hoofden die zijn geannoteerd in 224.740 filmbeelden uit Hollywoodfilms. De dataset wordt aangeboden in de [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) -indeling, waarbij voor elke afbeelding ook een XML-beschrijvingsbestand beschikbaar is dat er als volgt uitziet:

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

In deze dataset is er slechts één objectklasse `head`, en voor elk hoofd krijg je de coördinaten van het begrenzingsvak. Je kunt XML parsen met Python-bibliotheken, of gebruikmaken van [deze bibliotheek](https://pypi.org/project/pascal-voc/) om rechtstreeks met de PASCAL VOC-indeling te werken.

## Objectdetectie trainen 

Je kunt een objectdetectiemodel op een van de volgende manieren trainen:

* Met het voorbeeld uit de [Keras-tutorial](https://keras.io/examples/vision/retinanet/) kun je een RetinaNet-model trainen.
* Het [torchvision RetinaNet-model](https://pytorch.org/vision/stable/models/retinanet.html).
* Een vooraf getrainde detector van torchvision finetunen, zoals beschreven in de [TorchVision-tutorial voor het finetunen van objectdetectie](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Het [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) -notebook laat zien hoe je een vooraf getrainde detector laadt en uitvoert.

Azure Custom Vision was een andere cloudoptie, maar Microsoft beëindigt deze dienst op 25 september 2028. Bekijk de [migratiehandleiding](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) als je de dienst al gebruikt. Voor de bovenstaande lokale methoden is geen cloudabonnement nodig.

## Conclusie

Objectdetectie is in de industrie vaak nodig. Inzicht in de werking ervan helpt je modellen voor je eigen gegevens te evalueren en te trainen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->