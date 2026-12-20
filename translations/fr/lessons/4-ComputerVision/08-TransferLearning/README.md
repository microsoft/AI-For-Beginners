# Réseaux pré-entraînés et apprentissage par transfert

L’entraînement des CNN peut prendre beaucoup de temps et nécessite une grande quantité de données. Cependant, une grande partie de ce temps est consacrée à l’apprentissage des meilleurs filtres de bas niveau qu’un réseau peut utiliser pour extraire des motifs des images. Une question naturelle se pose : peut-on utiliser un réseau neuronal entraîné sur un jeu de données et l’adapter à la classification d’images différentes sans avoir à l’entraîner entièrement ?

## [Quiz pré-cours](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Cette approche s’appelle l’ **apprentissage par transfert**, car nous transférons des connaissances d’un modèle de réseau neuronal à un autre. En apprentissage par transfert, nous partons généralement d’un modèle pré-entraîné, entraîné sur un grand jeu de données d’images tel qu’ **ImageNet**. Ces modèles savent déjà bien extraire différentes caractéristiques d’images génériques et, dans bien des cas, il suffit de construire un classificateur à partir des caractéristiques extraites pour obtenir de bons résultats.

> ✅ L’apprentissage par transfert est un terme que l’on retrouve dans d’autres domaines universitaires, comme l’éducation. Il désigne le processus qui consiste à tirer des connaissances d’un domaine et à les appliquer à un autre.

## Modèles pré-entraînés comme extracteurs de caractéristiques

Les réseaux convolutifs dont nous avons parlé dans la section précédente comportaient plusieurs couches, chacune étant censée extraire certaines caractéristiques de l’image, en commençant par des combinaisons de pixels de bas niveau (comme une ligne horizontale/verticale ou un trait), puis en passant à des combinaisons de caractéristiques de niveau supérieur, correspondant à des éléments tels qu’un œil ou une flamme. Si nous entraînons un CNN sur un jeu de données suffisamment vaste d’images génériques et variées, le réseau devrait apprendre à extraire ces caractéristiques communes.

Keras et PyTorch proposent tous deux des fonctions permettant de charger facilement les poids pré-entraînés de certaines architectures courantes, dont la plupart ont été entraînées sur des images d’ImageNet. Les plus utilisées sont décrites sur la page des [architectures CNN](../07-ConvNets/CNN_Architectures.md) de la leçon précédente. En particulier, vous pouvez envisager d’utiliser l’un des modèles suivants :

* **VGG-16/VGG-19** sont des modèles relativement simples qui offrent tout de même une bonne précision ; ils constituent donc un bon premier choix pour découvrir le fonctionnement de l’apprentissage par transfert. Ils sont toutefois volumineux (les poids de VGG-16 font environ 500 Mo), si bien que, pour des projets réels, les modèles plus récents comme ResNet offrent souvent une meilleure précision compte tenu de leur taille.
* **ResNet** est une famille de modèles proposée par Microsoft Research en 2015. Ces modèles comportent davantage de couches que VGG, mais ils sont généralement plus précis et nécessitent moins de paramètres.
* **MobileNet** est une famille de modèles de taille réduite, adaptés aux appareils mobiles. Utilisez-les si vos ressources sont limitées et que vous pouvez sacrifier un peu de précision.

Voici des exemples de caractéristiques extraites d’une photo de chat par le réseau VGG-16 :

![Caractéristiques extraites par VGG-16](../../../../../translated_images/fr/features.6291f9c7ba3a0b95.webp)

## Jeu de données Chats contre Chiens

Dans cet exemple, nous utiliserons un jeu de données de [chats et de chiens](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), très proche d’un scénario réel de classification d’images.

## ✍️ Exercice : apprentissage par transfert

Voyons l’apprentissage par transfert en action dans les notebooks correspondants :

* [Apprentissage par transfert - PyTorch](TransferLearningPyTorch.ipynb)
* [Apprentissage par transfert - TensorFlow](TransferLearningTF.ipynb)

## Visualisation du chat adversarial

Un réseau neuronal pré-entraîné contient différents motifs dans son *cerveau*, notamment des représentations du **chat idéal** (ainsi que du chien idéal, du zèbre idéal, etc.). Il serait intéressant de pouvoir **visualiser cette image**. Cependant, ce n’est pas simple, car les motifs sont répartis dans l’ensemble des poids du réseau et organisés selon une structure hiérarchique.

Une approche consiste à partir d’une image aléatoire, puis à utiliser la **technique d’optimisation par descente de gradient** pour ajuster cette image de manière à ce que le réseau commence à penser qu’il s’agit d’un chat. 

![Boucle d’optimisation de l’image](../../../../../translated_images/fr/ideal-cat-loop.999fbb8ff306e044.webp)

Cependant, si nous procédons ainsi, nous obtiendrons quelque chose de très semblable à du bruit aléatoire. Cela s’explique par le fait qu’ *il existe de nombreuses façons de faire croire au réseau que l’image d’entrée représente un chat*, y compris certaines qui n’ont aucun sens visuellement. Même si ces images contiennent de nombreux motifs typiques d’un chat, rien ne les contraint à être visuellement distinctives.

Pour améliorer le résultat, nous pouvons ajouter un autre terme à la fonction de perte, appelé **perte de variation**. Il s’agit d’une mesure de la ressemblance entre les pixels voisins de l’image. Minimiser la perte de variation rend l’image plus lisse et élimine le bruit, révélant ainsi des motifs plus agréables à regarder. Voici des exemples d’images « idéales » de ce type, classées comme chat et comme zèbre avec une forte probabilité :

![Chat idéal](../../../../../translated_images/fr/ideal-cat.203dd4597643d6b0.webp) | ![Zèbre idéal](../../../../../translated_images/fr/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Chat idéal* | *Zèbre idéal*

Une approche similaire peut être utilisée pour réaliser ce que l’on appelle des **attaques adversariales** contre un réseau neuronal. Supposons que nous voulions tromper un réseau neuronal et faire passer un chien pour un chat. Si nous prenons l’image d’un chien, reconnue comme telle par le réseau, nous pouvons alors la modifier légèrement à l’aide de l’optimisation par descente de gradient, jusqu’à ce que le réseau commence à la classer comme un chat :

![Photo d’un chien](../../../../../translated_images/fr/original-dog.8f68a67d2fe0911f.webp) | ![Photo d’un chien classé comme chat](../../../../../translated_images/fr/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Photo originale d’un chien* | *Photo d’un chien classé comme chat*

Consultez le notebook suivant pour reproduire les résultats ci-dessus :

* [Chat idéal et chat adversarial - TensorFlow](AdversarialCat_TF.ipynb)
## Conclusion

Grâce à l’apprentissage par transfert, vous pouvez rapidement créer un classificateur pour une tâche de classification d’objets personnalisée et obtenir une grande précision. Vous pouvez constater que les tâches plus complexes que nous traitons maintenant nécessitent davantage de puissance de calcul et ne peuvent pas être facilement résolues sur un CPU. Dans l’unité suivante, nous essaierons d’utiliser une implémentation plus légère pour entraîner le même modèle avec moins de ressources de calcul, au prix d’une précision légèrement inférieure.

## 🚀 Défi

Dans les notebooks associés, des notes en bas de page expliquent que le transfert de connaissances fonctionne mieux avec des données d’entraînement relativement similaires (un nouveau type d’animal, peut-être). Faites quelques expériences avec des images de types entièrement nouveaux pour voir si vos modèles fondés sur le transfert de connaissances fonctionnent bien ou mal.

## [Quiz post-cours](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Révision et étude autonome

Lisez [TrainingTricks.md](TrainingTricks.md) pour approfondir vos connaissances sur d’autres méthodes d’entraînement de vos modèles.

## [Devoir](lab/README.md)

Dans ce laboratoire, nous utiliserons le jeu de données réel [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) Pets, qui comprend 37 races de chats et de chiens, et nous construirons un classificateur par apprentissage par transfert.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->