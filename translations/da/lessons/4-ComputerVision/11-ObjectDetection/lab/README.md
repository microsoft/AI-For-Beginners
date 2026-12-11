# Detektion af hoveder med Hollywood Heads Dataset

Laboratorieopgave fra [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Opgave

At tælle antallet af personer i en videostrøm fra et overvågningskamera er en vigtig opgave, som gør det muligt at estimere antallet af besøgende i butikker, travle perioder på restauranter osv. For at løse denne opgave skal vi kunne detektere menneskehoveder fra forskellige vinkler. Til at træne en objektdetektionsmodel til at detektere menneskehoveder kan vi bruge [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Datasættet

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) indeholder 369.846 annoterede menneskehoveder i 224.740 filmrammer fra Hollywood-film. Det leveres i [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) -format, hvor der også findes en XML-beskrivelsesfil for hvert billede, som ser sådan ud:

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

I dette datasæt findes der kun én objektklasse `head`, og for hvert hoved får du koordinaterne for afgrænsningsboksen. Du kan parse XML med Python-biblioteker eller bruge [dette bibliotek](https://pypi.org/project/pascal-voc/) til at arbejde direkte med PASCAL VOC-formatet.

## Træning af objektdetektion 

Du kan træne en objektdetektionsmodel på en af følgende måder:

* Ved brug af [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) og dets Python-API til at træne modellen programmatisk i skyen. Custom Vision kan ikke bruge mere end et par hundrede billeder til at træne modellen, så du kan være nødt til at begrænse datasættet.
* Ved brug af eksemplet fra [Keras-tutorialen](https://keras.io/examples/vision/retinanet/) til at træne RetinaNet-modellen.
* Ved brug af [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) det indbyggede modul i torchvision.
* Finjustering af en forudtrænet detektor fra torchvision, som beskrevet i [TorchVision Object Detection Finetuning-tutorialen](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Dette er den hurtigste måde at opnå et godt resultat på et lille udsnit af datasættet; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) notesbogen viser, hvordan man indlæser og kører sådan en detektor.

## Konklusion

Objektdetektion er en opgave, der ofte er nødvendig i industrien. Selvom der findes nogle tjenester, som kan bruges til at udføre objektdetektion (såsom [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), er det vigtigt at forstå, hvordan objektdetektion fungerer, og at kunne træne sine egne modeller.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->