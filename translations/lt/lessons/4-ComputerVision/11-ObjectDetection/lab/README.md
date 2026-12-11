# Galvų aptikimas naudojant Hollywood Heads Dataset

Praktinė užduotis iš [Dirbtinio intelekto pradedantiesiems mokymo programos](https://github.com/microsoft/ai-for-beginners).

## Užduotis

Žmonių skaičiavimas vaizdo stebėjimo kameros vaizdo sraute yra svarbi užduotis, padedanti įvertinti lankytojų skaičių parduotuvėse, užimtumo valandas restorane ir pan. Norėdami ją išspręsti, turime gebėti aptikti žmonių galvas iš skirtingų kampų. Norėdami išmokyti objektų aptikimo modelį aptikti žmonių galvas, galime naudoti [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Duomenų rinkinys

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) yra 369 846 žmonių galvos, pažymėtos 224 740 Holivudo filmų kadruose. Duomenų rinkinys pateikiamas [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) formatu, kuriame kiekvienam vaizdui taip pat yra XML aprašo failas, atrodantis taip:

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

Šiame duomenų rinkinyje yra tik viena objektų klasė `head`, o kiekvienai galvai pateikiamos ribojančiojo langelio koordinatės. XML galite analizuoti naudodami Python bibliotekas arba naudoti [šią biblioteką](https://pypi.org/project/pascal-voc/) kad galėtumėte tiesiogiai dirbti su PASCAL VOC formatu.

## Objektų aptikimo mokymas 

Objektų aptikimo modelį galite mokyti vienu iš šių būdų:

* Naudojant [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) ir jos Python API, kad modelį būtų galima programiškai mokyti debesyje. Custom Vision mokymui negalės naudoti daugiau nei kelių šimtų vaizdų, todėl gali tekti apriboti duomenų rinkinį.
* Naudojant pavyzdį iš [Keras mokymo programos](https://keras.io/examples/vision/retinanet/) ir mokant RetinaNet modelį.
* Naudojant [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) integruotąjį torchvision modulį.
* Iš anksto apmokyto detektoriaus iš torchvision tikslinimas, kaip aprašyta [TorchVision objektų aptikimo tikslinimo mokymo programoje](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Tai greičiausias būdas gauti gerą rezultatą naudojant nedidelį duomenų rinkinio poaibį; [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) užrašinėje parodyta, kaip įkelti ir paleisti tokį detektorių.

## Išvada

Objektų aptikimas yra užduotis, kurios pramonėje dažnai prireikia. Nors yra paslaugų, kurias galima naudoti objektams aptikti (pavyzdžiui, [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), svarbu suprasti, kaip veikia objektų aptikimas, ir gebėti apmokyti savo modelius.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->