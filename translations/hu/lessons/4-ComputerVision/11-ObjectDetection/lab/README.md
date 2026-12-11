# Fejdetektálás a Hollywood Heads Dataset használatával

Laborfeladat az [AI for Beginners tananyagból](https://github.com/microsoft/ai-for-beginners).

## Feladat

Az emberek számának megszámlálása egy térfigyelő kamera videóstreamjén fontos feladat, amely lehetővé teszi például az üzletek látogatószámának és az éttermek forgalmas időszakainak becslését. A feladat megoldásához különböző szögekből kell tudnunk emberi fejeket detektálni. Az emberi fejek felismerésére szolgáló objektumdetektáló modell betanításához használhatjuk a [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Az adatkészlet

[A Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) 369 846 emberi fejet tartalmaz, amelyeket hollywoodi filmek 224 740 képkockáján jelöltek meg. Az adatkészletet [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) formátumban tették közzé; minden képhez tartozik egy XML-leírófájl, amely így néz ki:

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

Ebben az adatkészletben csak egyetlen objektumosztály van: `head`, és minden fejhez megkapjuk a befoglaló keret koordinátáit. Az XML Python-könyvtárakkal is feldolgozható, vagy használhatjuk [ezt a könyvtárat](https://pypi.org/project/pascal-voc/) a PASCAL VOC formátummal való közvetlen munkához.

## Objektumdetektáló modell betanítása 

Az objektumdetektáló modellt az alábbi módszerek egyikével taníthatod be:

* Az [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) és annak Python API-ja segítségével, amellyel a modellt programozottan, a felhőben taníthatod be. A Custom Vision legfeljebb néhány száz képet tud felhasználni a modell betanításához, ezért előfordulhat, hogy korlátoznod kell az adatkészlet méretét.
* A [Keras oktatóanyag](https://keras.io/examples/vision/retinanet/) példájának használatával RetinaNet modell tanítható be.
* A [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) beépített modul használatával a torchvisionban.
* Egy előre betanított torchvision-detektor finomhangolásával, a [TorchVision Object Detection Finetuning oktatóanyagban](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Ez a leggyorsabb módja annak, hogy jó eredményt érjünk el az adatkészlet egy kis részhalmazán; az [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) jegyzetfüzet bemutatja, hogyan tölthető be és futtatható egy ilyen detektor.

## Összefoglalás

Az objektumdetektálás gyakran szükséges feladat az iparban. Bár léteznek objektumdetektálásra használható szolgáltatások, (például az [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), fontos megérteni az objektumdetektálás működését, és képesnek lenni saját modellek betanítására.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->