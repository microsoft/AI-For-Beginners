# Detektering av huvuden med Hollywood Heads Dataset

Laborationsuppgift från [AI for Beginners-kursplanen](https://github.com/microsoft/ai-for-beginners).

## Uppgift

Att räkna antalet personer i videoströmmen från en övervakningskamera är en viktig uppgift som gör det möjligt att uppskatta antalet besökare i butiker, rusningstider på restauranger och liknande. För att lösa uppgiften behöver vi kunna detektera människors huvuden från olika vinklar. För att träna en objektdetekteringsmodell som kan detektera människohuvuden kan vi använda [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Datamängden

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) innehåller 369 846 människohuvuden som annoterats i 224 740 filmrutor från Hollywoodfilmer. Den tillhandahålls i [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) format, där det också finns en XML-beskrivningsfil för varje bild, som ser ut så här:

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

I den här datamängden finns bara en objektklass `head`, och för varje huvud får du koordinaterna för begränsningsrutan. Du kan tolka XML med hjälp av Python-bibliotek eller använda [det här biblioteket](https://pypi.org/project/pascal-voc/) för att arbeta direkt med PASCAL VOC-formatet.

## Träning av objektdetektering 

Du kan träna en objektdetekteringsmodell på något av följande sätt:

* Använd exemplet från [Keras-handledningen](https://keras.io/examples/vision/retinanet/) för att träna en RetinaNet-modell.
* Använd [torchvisions RetinaNet-modell](https://pytorch.org/vision/stable/models/retinanet.html).
* Finjustera en förtränad detektor från torchvision enligt beskrivningen i [TorchVision-handledningen om finjustering av objektdetektering](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Anteckningsboken [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) visar hur du läser in och kör en förtränad detektor.

Azure Custom Vision var ett annat molnbaserat alternativ, men Microsoft kommer att avveckla tjänsten den 25 september 2028. Se [migreringsvägledningen](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) om du redan använder tjänsten. De lokala metoderna ovan kräver inget molnabonnemang.

## Slutsats

Objektdetektering behövs ofta inom industrin. Genom att förstå hur den fungerar blir det lättare att utvärdera och träna modeller för dina egna data.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->