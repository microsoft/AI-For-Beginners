# Détection de têtes à l’aide du jeu de données Hollywood Heads

Travaux pratiques du programme [IA pour débutants](https://github.com/microsoft/ai-for-beginners).

## Tâche

Compter le nombre de personnes filmées par une caméra de vidéosurveillance est une tâche importante qui nous permet d’estimer le nombre de visiteurs dans un magasin, les heures d’affluence dans un restaurant, etc. Pour résoudre cette tâche, nous devons pouvoir détecter des têtes humaines sous différents angles. Pour entraîner un modèle de détection d’objets à détecter des têtes humaines, nous pouvons utiliser le jeu de données [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Le jeu de données

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) contient 369 846 têtes humaines annotées dans 224 740 images de films hollywoodiens. Il est fourni au format [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) où chaque image possède également un fichier de description XML qui ressemble à ceci :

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

Dans ce jeu de données, il n’y a qu’une seule classe d’objets `head`, et les coordonnées de la boîte englobante sont fournies pour chaque tête. Vous pouvez analyser les fichiers XML à l’aide de bibliothèques Python, ou utiliser [cette bibliothèque](https://pypi.org/project/pascal-voc/) pour traiter directement le format PASCAL VOC.

## Entraînement à la détection d’objets 

Vous pouvez entraîner un modèle de détection d’objets de l’une des façons suivantes :

* En utilisant l’exemple du [tutoriel Keras](https://keras.io/examples/vision/retinanet/) pour entraîner un modèle RetinaNet.
* En utilisant le modèle [RetinaNet de torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* En affinant un détecteur préentraîné de torchvision, comme décrit dans le [tutoriel d’affinage pour la détection d’objets avec TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). Le notebook [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) montre comment charger et exécuter un détecteur préentraîné.

Azure Custom Vision était une autre option cloud, mais Microsoft la retirera le 25 septembre 2028. Consultez les [instructions de migration](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) si vous l’utilisez déjà. Les approches locales présentées ci-dessus ne nécessitent pas d’abonnement cloud.

## À retenir

La détection d’objets est fréquemment requise dans l’industrie. Comprendre son fonctionnement vous aide à évaluer et à entraîner des modèles pour vos propres données.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->