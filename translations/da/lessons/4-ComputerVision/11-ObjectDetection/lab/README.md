# Hoveddetektion med Hollywood Heads-datasættet

Laboratorieopgave fra [AI for Beginners-læseplanen](https://github.com/microsoft/ai-for-beginners).

## Opgave

At tælle antallet af personer på en videoovervågningskameras videostream er en vigtig opgave, som gør det muligt for os at anslå antallet af besøgende i butikker, travle perioder på restauranter osv. For at løse denne opgave skal vi kunne detektere menneskehoveder fra forskellige vinkler. Til at træne en objektdetektionsmodel til at detektere menneskehoveder kan vi bruge [Hollywood Heads-datasættet](https://www.di.ens.fr/willow/research/headdetection/).

## Datasættet

[Hollywood Heads-datasættet](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) indeholder 369.846 menneskehoveder, der er annoteret i 224.740 filmrammer fra Hollywood-film. Det leveres i [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) -format, hvor der også findes en XML-beskrivelsesfil for hvert billede, som ser sådan ud:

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

I dette datasæt findes der kun én objektklasse `head`, og for hvert hoved får du koordinaterne for afgrænsningsboksen. Du kan fortolke XML ved hjælp af Python-biblioteker eller bruge [dette bibliotek](https://pypi.org/project/pascal-voc/) til at arbejde direkte med PASCAL VOC-formatet.

## Træning af objektdetektion 

Du kan træne en objektdetektionsmodel på en af følgende måder:

* Ved at bruge eksemplet fra [Keras-vejledningen](https://keras.io/examples/vision/retinanet/) til at træne en RetinaNet-model.
* Ved at bruge [torchvisions RetinaNet-model](https://pytorch.org/vision/stable/models/retinanet.html).
* Finjustering af en forudtrænet detektor fra torchvision som beskrevet i [TorchVision-vejledningen til finjustering af objektdetektion](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Den [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) -notesbog viser, hvordan man indlæser og kører en forudtrænet detektor.

Azure Custom Vision var endnu en cloudbaseret mulighed, men Microsoft udfaser tjenesten den 25. september 2028. Se [vejledningen til migrering](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) hvis du allerede bruger den. De lokale metoder ovenfor kræver ikke et cloudabonnement.

## Vigtig pointe

Objektdetektion er ofte nødvendig i industrien. Hvis du forstår, hvordan det fungerer, kan du evaluere og træne modeller til dine egne data.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->