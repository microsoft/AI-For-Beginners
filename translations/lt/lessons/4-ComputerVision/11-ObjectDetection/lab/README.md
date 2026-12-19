# Galvų aptikimas naudojant Hollywood Heads Dataset

Praktinė užduotis iš [AI for Beginners mokymo programos](https://github.com/microsoft/ai-for-beginners).

## Užduotis

Žmonių skaičiaus skaičiavimas vaizdo stebėjimo kameros sraute yra svarbi užduotis, leidžianti įvertinti parduotuvės lankytojų skaičių, restorano lankomiausias valandas ir pan. Norėdami išspręsti šią užduotį, turime gebėti aptikti žmonių galvas iš skirtingų kampų. Norėdami išmokyti objektų aptikimo modelį aptikti žmonių galvas, galime naudoti [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Duomenų rinkinys

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) pateikiama 369 846 žmonių galvos, anotuotos 224 740 Holivudo filmų kadruose. Jis pateikiamas [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) formatu, kuriame kiekvienam vaizdui taip pat pateikiamas XML aprašo failas, atrodantis taip:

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

Šiame duomenų rinkinyje yra tik viena objektų klasė `head`, o kiekvienai galvai pateikiamos ribojančiojo langelio koordinatės. XML galite analizuoti naudodami Python bibliotekas arba pasitelkti [šią biblioteką](https://pypi.org/project/pascal-voc/) ir tiesiogiai apdoroti PASCAL VOC formato duomenis.

## Objektų aptikimo modelio mokymas 

Objektų aptikimo modelį galite mokyti vienu iš šių būdų:

* Naudojant pavyzdį iš [Keras vadovėlio](https://keras.io/examples/vision/retinanet/) ir mokant RetinaNet modelį.
* Naudojant [torchvision RetinaNet modelį](https://pytorch.org/vision/stable/models/retinanet.html).
* Tikslinant iš anksto išmokytą torchvision detektorių, kaip aprašyta [TorchVision Object Detection Finetuning vadovėlyje](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Užrašinė [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) parodo, kaip įkelti ir paleisti iš anksto išmokytą detektorių.

Azure Custom Vision buvo dar viena debesijos paslauga, tačiau Microsoft ją nutrauks 2028 m. rugsėjo 25 d. Žr. [perėjimo instrukcijas](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) jei jau naudojate šią paslaugą. Aukščiau aprašyti vietiniai metodai nereikalauja debesijos prenumeratos.

## Svarbiausia

Objektų aptikimas dažnai reikalingas pramonėje. Supratimas, kaip jis veikia, padeda įvertinti ir išmokyti modelius naudojant savo duomenis.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->