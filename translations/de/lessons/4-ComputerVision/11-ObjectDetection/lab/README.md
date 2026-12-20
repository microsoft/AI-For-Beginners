# Kopferkennung mit dem Hollywood-Heads-Datensatz

Laboraufgabe aus dem [Lehrplan „KI für Anfänger“](https://github.com/microsoft/ai-for-beginners).

## Aufgabe

Die Anzahl der Personen auf dem Videostream einer Überwachungskamera zu zählen, ist eine wichtige Aufgabe. So können wir beispielsweise die Besucherzahl in einem Geschäft oder die Stoßzeiten in einem Restaurant abschätzen. Um diese Aufgabe zu lösen, müssen wir menschliche Köpfe aus verschiedenen Blickwinkeln erkennen können. Zum Trainieren eines Objekterkennungsmodells zur Erkennung menschlicher Köpfe können wir [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Der Datensatz

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) enthält 369.846 annotierte menschliche Köpfe in 224.740 Filmframes aus Hollywoodfilmen. Er wird im [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) Format bereitgestellt, wobei es zu jedem Bild auch eine XML-Beschreibungsdatei gibt, die wie folgt aussieht:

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

In diesem Datensatz gibt es nur eine Objektklasse `head`, und für jeden Kopf erhalten Sie die Koordinaten des Begrenzungsrahmens. Sie können XML mit Python-Bibliotheken parsen oder [diese Bibliothek](https://pypi.org/project/pascal-voc/) verwenden, um direkt mit dem PASCAL-VOC-Format zu arbeiten.

## Objekterkennung trainieren 

Sie können ein Objekterkennungsmodell auf eine der folgenden Arten trainieren:

* Mit dem Beispiel aus dem [Keras-Tutorial](https://keras.io/examples/vision/retinanet/) das RetinaNet-Modell trainieren.
* Verwendung des [torchvision-RetinaNet-Modells](https://pytorch.org/vision/stable/models/retinanet.html).
* Feinabstimmung eines vortrainierten Detektors aus torchvision, wie im [Tutorial zur Feinabstimmung der Objekterkennung mit TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Das [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) Notebook zeigt, wie ein vortrainierter Detektor geladen und ausgeführt wird.

Azure Custom Vision war eine weitere Cloud-Option, aber Microsoft stellt den Dienst am 25. September 2028 ein. Weitere Informationen finden Sie in den [Migrationshinweisen](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) , wenn Sie den Dienst bereits verwenden. Für die oben genannten lokalen Ansätze ist kein Cloud-Abonnement erforderlich.

## Fazit

Objekterkennung wird in der Industrie häufig benötigt. Wenn Sie verstehen, wie sie funktioniert, können Sie Modelle für Ihre eigenen Daten besser bewerten und trainieren.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->