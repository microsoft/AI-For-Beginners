# Hodedeteksjon med Hollywood Heads-datasettet

Laboratorieoppgave fra [AI for Beginners-læreplanen](https://github.com/microsoft/ai-for-beginners).

## Oppgave

Å telle antall personer i videostrømmen fra et overvåkningskamera er en viktig oppgave som lar oss anslå antall besøkende i butikker, travle perioder på restauranter osv. For å løse denne oppgaven må vi kunne oppdage menneskehoder fra ulike vinkler. For å trene en objektdeteksjonsmodell til å oppdage menneskehoder kan vi bruke [Hollywood Heads-datasettet](https://www.di.ens.fr/willow/research/headdetection/).

## Datasettet

[Hollywood Heads-datasettet](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) inneholder 369 846 menneskehoder annotert i 224 740 filmruter fra Hollywood-filmer. Det leveres i [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) -formatet, der det også finnes en XML-beskrivelsesfil for hvert bilde, som ser slik ut:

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

I dette datasettet finnes det bare én objektklasse `head`, og for hvert hode får du koordinatene til avgrensningsboksen. Du kan analysere XML ved hjelp av Python-biblioteker eller bruke [dette biblioteket](https://pypi.org/project/pascal-voc/) for å håndtere PASCAL VOC-formatet direkte.

## Trening av objektdeteksjon 

Du kan trene en objektdeteksjonsmodell på en av følgende måter:

* Ved å bruke [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) og Python-API-et til å trene modellen programmatisk i skyen. Custom Vision kan ikke bruke mer enn noen få hundre bilder til å trene modellen, så du må kanskje begrense datasettet.
* Ved å bruke eksempelet fra [Keras-veiledningen](https://keras.io/examples/vision/retinanet/) til å trene en RetinaNet-modell.
* Ved å bruke [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) den innebygde modulen i torchvision.
* Finjustere en forhåndstrent detektor fra torchvision, slik det beskrives i [veiledningen for finjustering av objektdeteksjon i TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Dette er den raskeste måten å oppnå et godt resultat på med et lite delsett av datasettet; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) notatboken viser hvordan du laster inn og kjører en slik detektor.

## Hovedpoeng

Objektdeteksjon er en oppgave som ofte er nødvendig i industrien. Selv om det finnes noen tjenester som kan brukes til å utføre objektdeteksjon, (for eksempel [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), er det viktig å forstå hvordan objektdeteksjon fungerer, og å kunne trene dine egne modeller.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->