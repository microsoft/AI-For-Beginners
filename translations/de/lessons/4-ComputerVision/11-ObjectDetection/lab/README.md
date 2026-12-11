# Kopferkennung mit dem Hollywood-Heads-Datensatz

Laboraufgabe aus dem [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Aufgabe

Die Anzahl der Personen auf dem Videostream einer Überwachungskamera zu zählen, ist eine wichtige Aufgabe, mit der sich beispielsweise die Besucherzahl in Geschäften oder die Stoßzeiten in einem Restaurant schätzen lassen. Um diese Aufgabe zu lösen, müssen wir menschliche Köpfe aus verschiedenen Blickwinkeln erkennen können. Zum Trainieren eines Objekterkennungsmodells zur Erkennung menschlicher Köpfe können wir den [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Der Datensatz

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) enthält 369.846 annotierte menschliche Köpfe in 224.740 Filmframes aus Hollywoodfilmen. Er wird im [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) -Format bereitgestellt, wobei es für jedes Bild auch eine XML-Beschreibungsdatei gibt, die etwa so aussieht:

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

In diesem Datensatz gibt es nur eine Objektklasse `head`, und für jeden Kopf erhält man die Koordinaten der Begrenzungsbox. XML-Dateien lassen sich mit Python-Bibliotheken parsen. Alternativ kann man [diese Bibliothek](https://pypi.org/project/pascal-voc/) verwenden, um direkt mit dem PASCAL-VOC-Format zu arbeiten.

## Objekterkennung trainieren 

Sie können ein Objekterkennungsmodell auf eine der folgenden Arten trainieren:

* Mit [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) und seiner Python-API, um das Modell programmgesteuert in der Cloud zu trainieren. Mit Custom Vision können höchstens einige Hundert Bilder zum Trainieren des Modells verwendet werden; daher müssen Sie den Datensatz möglicherweise begrenzen.
* Mit dem Beispiel aus dem [Keras-Tutorial](https://keras.io/examples/vision/retinanet/) zum Trainieren eines RetinaNet-Modells.
* Mit dem [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) integrierten Modul in torchvision.
* Durch Feinabstimmung eines vortrainierten Detektors aus torchvision, wie im [TorchVision-Tutorial zur Feinabstimmung der Objekterkennung](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Dies ist der schnellste Weg, mit einer kleinen Teilmenge des Datensatzes ein gutes Ergebnis zu erzielen; das [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) Notebook zeigt, wie ein solcher Detektor geladen und ausgeführt wird.

## Fazit

Objekterkennung ist eine Aufgabe, die in der Industrie häufig benötigt wird. Zwar gibt es einige Dienste, mit denen sich Objekterkennung durchführen lässt, (wie zum Beispiel [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), doch ist es wichtig zu verstehen, wie Objekterkennung funktioniert, und eigene Modelle trainieren zu können.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->