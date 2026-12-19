# Architectures CNN bien connues

### VGG-16

VGG-16 est un réseau qui a atteint une précision de 92,7 % dans la classification ImageNet top-5 en 2014. Il possède la structure de couches suivante :

![Couches ImageNet](../../../../../translated_images/fr/vgg-16-arch1.d901a5583b3a51ba.webp)

Comme vous pouvez le constater, VGG suit une architecture pyramidale traditionnelle, composée d’une séquence de couches convolution-pooling.

![Pyramide ImageNet](../../../../../translated_images/fr/vgg-16-arch.64ff2137f50dd49f.webp)

> Image tirée de [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet est une famille de modèles proposée par Microsoft Research en 2015. L’idée principale de ResNet est d’utiliser **des blocs résiduels**:

<img src="../../../../../translated_images/fr/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Image tirée de [cet article](https://arxiv.org/pdf/1512.03385.pdf)

Le passage direct par identité permet à notre couche de prédire **la différence** entre le résultat d’une couche précédente et la sortie du bloc résiduel — d’où son nom *résiduel*. Ces blocs sont beaucoup plus faciles à entraîner, et l’on peut construire des réseaux très profonds en empilant un grand nombre de ces blocs (les variantes les plus courantes sont ResNet-50, ResNet-101 et ResNet-152, où le nombre indique le nombre de couches).

On peut également considérer que ce réseau est capable d’adapter sa complexité au jeu de données. Au début de l’entraînement du réseau, les valeurs des poids sont faibles et la majeure partie du signal passe par les couches d’identité à propagation directe. Au fil de l’entraînement, les poids augmentent et l’importance des paramètres du réseau grandit ; le réseau s’adapte alors pour atteindre la capacité d’expression nécessaire à la classification correcte des images d’entraînement.

### Google Inception

L’architecture Google Inception pousse cette idée plus loin et construit chaque couche du réseau comme une combinaison de plusieurs chemins différents :

<img src="../../../../../translated_images/fr/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Image tirée de [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Ici, il faut souligner le rôle des convolutions 1x1, car elles semblent à première vue dépourvues de sens. Pourquoi appliquer à l’image un filtre 1x1 ? Il faut toutefois se rappeler que les filtres de convolution fonctionnent également sur plusieurs canaux de profondeur (à l’origine, les couleurs RVB ; dans les couches suivantes, les canaux correspondant à différents filtres), et la convolution 1x1 sert à mélanger ces canaux d’entrée à l’aide de différents poids entraînables. On peut également la considérer comme un sous-échantillonnage (mise en commun) sur la dimension des canaux.

Voici [un article de blog intéressant](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) sur le sujet, ainsi que [l’article original](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet est une famille de modèles de taille réduite, adaptée aux appareils mobiles. Utilisez-les si vos ressources sont limitées et que vous pouvez sacrifier un peu de précision. L’idée principale qui les sous-tend est la convolution dite **séparable en profondeur**, qui permet de représenter les filtres de convolution comme une combinaison de convolutions spatiales et d’une convolution 1x1 sur les canaux de profondeur. Cela réduit considérablement le nombre de paramètres, ce qui rend le réseau plus petit et facilite également son entraînement avec moins de données.

Voici [un article de blog intéressant sur MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Conclusion

Dans cette unité, vous avez découvert le concept principal des réseaux neuronaux de vision par ordinateur : les réseaux convolutifs. Les architectures utilisées dans le monde réel pour la classification d’images, la détection d’objets et même la génération d’images reposent toutes sur les CNN, avec simplement davantage de couches et quelques astuces d’entraînement supplémentaires.

## 🚀 Défi

Les notebooks associés contiennent, à la fin, des notes sur la manière d’obtenir une meilleure précision. Faites quelques expériences pour voir si vous pouvez obtenir une précision supérieure.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Révision et étude autonome

Bien que les CNN soient le plus souvent utilisés pour des tâches de vision par ordinateur, ils sont généralement efficaces pour extraire des motifs de taille fixe. Par exemple, si nous traitons des sons, nous pouvons également vouloir utiliser des CNN pour rechercher certains motifs dans un signal audio — dans ce cas, les filtres seraient unidimensionnels (et ce CNN serait appelé CNN 1D). De plus, on utilise parfois des CNN 3D pour extraire des caractéristiques dans un espace multidimensionnel, par exemple certains événements survenant dans une vidéo : un CNN peut détecter certains motifs de variation des caractéristiques au fil du temps. Faites quelques recherches et révisez les autres tâches auxquelles les CNN peuvent être appliqués.

## [Devoir](lab/README.md)

Dans ce laboratoire, vous devez classer différentes races de chats et de chiens. Ces images sont plus complexes que celles du jeu de données MNIST et possèdent des dimensions plus élevées ; il y a également plus de 10 classes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->