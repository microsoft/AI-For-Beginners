# Hodedeteksjon med Hollywood Heads Dataset

Laboratorieoppgave fra [AI for Beginners-læreplanen](https://github.com/microsoft/ai-for-beginners).

## Oppgave

Å telle antallet personer i videostrømmen fra et overvåkningskamera er en viktig oppgave som lar oss anslå antallet besøkende i butikker, travle perioder på restauranter osv. For å løse denne oppgaven må vi kunne oppdage menneskehoder fra ulike vinkler. For å trene en objektdeteksjonsmodell til å oppdage menneskehoder kan vi bruke [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Datasettet

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) inneholder 369 846 menneskehoder som er annotert i 224 740 filmruter fra Hollywood-filmer. Det er tilgjengelig i [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) format, der det også finnes en XML-beskrivelsesfil for hvert bilde, som ser slik ut:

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

I dette datasettet finnes det bare én objektklasse `head`, og for hvert hode får du koordinatene til avgrensningsboksen. Du kan analysere XML med Python-biblioteker, eller bruke [dette biblioteket](https://pypi.org/project/pascal-voc/) til å arbeide direkte med PASCAL VOC-formatet.

## Trening av objektdeteksjon 

Du kan trene en objektdeteksjonsmodell på en av følgende måter:

* Bruke eksemplet fra [Keras-veiledningen](https://keras.io/examples/vision/retinanet/) for å trene en RetinaNet-modell.
* Bruke [torchvision RetinaNet-modellen](https://pytorch.org/vision/stable/models/retinanet.html).
* Finjustere en forhåndstrent detektor fra torchvision, slik det beskrives i [TorchVision-veiledningen for finjustering av objektdeteksjon](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Notatboken [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) viser hvordan du laster inn og kjører en forhåndstrent detektor.

Azure Custom Vision var et annet skybasert alternativ, men Microsoft avvikler tjenesten 25. september 2028. Se [veiledningen for migrering](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) hvis du allerede bruker den. De lokale metodene ovenfor krever ikke et skyabonnement.

## Oppsummering

Objektdeteksjon er ofte nødvendig i industrien. Når du forstår hvordan det fungerer, blir det enklere å evaluere og trene modeller for dine egne data.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->