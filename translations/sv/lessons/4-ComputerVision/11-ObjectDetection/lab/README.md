# Huvuddetektering med datasetet Hollywood Heads Dataset

Laborationsuppgift från [AI for Beginners-läroplanen](https://github.com/microsoft/ai-for-beginners).

## Uppgift

Att räkna antalet personer i videoströmmen från en övervakningskamera är en viktig uppgift som gör det möjligt att uppskatta antalet besökare i en butik, rusningstider på en restaurang osv. För att lösa den här uppgiften behöver vi kunna detektera människohuvuden från olika vinklar. För att träna en objektdetekteringsmodell för att detektera människohuvuden kan vi använda [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Datasetet

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) innehåller 369 846 människohuvuden som annoterats i 224 740 filmrutor från Hollywoodfilmer. Det tillhandahålls i [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) formatet, där det för varje bild även finns en XML-beskrivningsfil som ser ut så här:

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

I det här datasetet finns det bara en objektsklass `head`, och för varje huvud får du koordinaterna för avgränsningsrutan. Du kan tolka XML med hjälp av Python-bibliotek eller använda [det här biblioteket](https://pypi.org/project/pascal-voc/) för att arbeta direkt med PASCAL VOC-formatet.

## Träna objektdetektering 

Du kan träna en objektdetekteringsmodell på något av följande sätt:

* Använd [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) och dess Python-API för att träna modellen programmatiskt i molnet. Custom Vision kan inte använda mer än några hundra bilder för att träna modellen, så du kan behöva begränsa datasetet.
* Använd exemplet från [Keras-handledningen](https://keras.io/examples/vision/retinanet/) för att träna en RetinaNet-modell.
* Använd [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) inbyggda modul i torchvision.
* Finjustera en förtränad detektor från torchvision, enligt beskrivningen i [TorchVision-handledningen om finjustering av objektdetektering](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Det här är det snabbaste sättet att få ett bra resultat på en liten delmängd av datasetet; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) anteckningsboken visar hur man läser in och kör en sådan detektor.

## Slutsats

Objektdetektering är en uppgift som ofta behövs inom industrin. Även om det finns vissa tjänster som kan användas för att utföra objektdetektering (såsom [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), är det viktigt att förstå hur objektdetektering fungerar och att kunna träna egna modeller.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->