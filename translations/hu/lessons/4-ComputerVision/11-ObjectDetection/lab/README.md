# Fejdetektálás a Hollywood Heads Dataset használatával

Laborfeladat az [AI kezdőknek szóló tantervéből](https://github.com/microsoft/ai-for-beginners).

## Feladat

A videómegfigyelő kamerák képfolyamán látható emberek megszámlálása fontos feladat, amely lehetővé teszi például az üzletek látogatói számának és az éttermek forgalmas időszakainak becslését. A feladat megoldásához különböző szögekből kell tudnunk emberi fejeket felismerni. Az emberi fejek felismerésére szolgáló objektumdetektáló modell tanításához használhatjuk a [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Az adathalmaz

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) 369 846 emberi fejet tartalmaz, amelyeket 224 740 hollywoodi filmképkockán jelöltek meg. Az adathalmaz a [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) formátumot használja; minden képhez egy ilyen XML-leírófájl is tartozik:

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

Ebben az adathalmazban csak egyetlen objektumosztály van `head`, és minden fejhez megkapjuk a befoglaló keret koordinátáit. Az XML-fájlokat Python-könyvtárakkal is feldolgozhatjuk, vagy használhatjuk [ezt a könyvtárat](https://pypi.org/project/pascal-voc/) a PASCAL VOC-formátum közvetlen kezelésére.

## Objektumdetektálás tanítása 

Az objektumdetektáló modellt az alábbi módok egyikével taníthatod:

* A [Keras-oktatóanyag](https://keras.io/examples/vision/retinanet/) példáját használva RetinaNet-modell tanításához.
* A [torchvision RetinaNet-modell](https://pytorch.org/vision/stable/models/retinanet.html).
* A torchvision előre betanított detektorának finomhangolása a következő oktatóanyagban leírtak szerint: [TorchVision objektumdetektálási finomhangolási oktatóanyag](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html)című. Az [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) jegyzetfüzet bemutatja, hogyan tölthetsz be és futtathatsz egy előre betanított detektort.

Az Azure Custom Vision korábban egy másik felhőalapú lehetőség volt, de a Microsoft 2028. szeptember 25-én megszünteti. Lásd az [átállási útmutatót](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) , ha már használod. A fenti helyi megoldásokhoz nincs szükség felhő-előfizetésre.

## Összefoglalás

Az objektumdetektálásra gyakran van szükség az iparban. Működésének megértése segít a saját adataidhoz készült modellek kiértékelésében és tanításában.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->