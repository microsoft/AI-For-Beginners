# Détection de têtes à l’aide du jeu de données Hollywood Heads

Travail pratique du programme [AI for Beginners Curriculum](https://github.com/microsoft/ai-for-beginners).

## Tâche

Compter le nombre de personnes dans le flux vidéo d’une caméra de surveillance est une tâche importante qui nous permet d’estimer le nombre de visiteurs dans un magasin, les heures de pointe dans un restaurant, etc. Pour résoudre cette tâche, nous devons pouvoir détecter les têtes humaines sous différents angles. Pour entraîner un modèle de détection d’objets à détecter les têtes humaines, nous pouvons utiliser [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## Le jeu de données

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) contient 369 846 têtes humaines annotées dans 224 740 images de films hollywoodiens. Il est fourni au format [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) où chaque image est également accompagnée d’un fichier de description XML qui ressemble à ceci :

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

Dans ce jeu de données, il n’y a qu’une seule classe d’objets `head`, et pour chaque tête, vous obtenez les coordonnées de la boîte englobante. Vous pouvez analyser le XML à l’aide de bibliothèques Python, ou utiliser [cette bibliothèque](https://pypi.org/project/pascal-voc/) pour traiter directement le format PASCAL VOC.

## Entraînement à la détection d’objets 

Vous pouvez entraîner un modèle de détection d’objets de l’une des manières suivantes :

* Utiliser [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) et son API Python pour entraîner le modèle par programmation dans le cloud. Custom Vision ne pourra pas utiliser plus de quelques centaines d’images pour entraîner le modèle ; vous devrez donc peut-être limiter le jeu de données.
* Utiliser l’exemple du [tutoriel Keras](https://keras.io/examples/vision/retinanet/) pour entraîner un modèle RetinaNet.
* Utiliser le module intégré [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) de torchvision.
* Ajuster finement un détecteur préentraîné de torchvision, comme décrit dans le [tutoriel d’ajustement fin de la détection d’objets avec TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). C’est le moyen le plus rapide d’obtenir un bon résultat sur un petit sous-ensemble du jeu de données ; le notebook [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) montre comment charger et exécuter un tel détecteur.

## À retenir

La détection d’objets est une tâche fréquemment requise dans l’industrie. Bien qu’il existe des services permettant d’effectuer une détection d’objets (tels que [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), il est important de comprendre le fonctionnement de la détection d’objets et de savoir entraîner ses propres modèles.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->