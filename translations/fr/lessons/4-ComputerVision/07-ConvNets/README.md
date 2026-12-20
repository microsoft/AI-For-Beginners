# Réseaux de neurones convolutifs

Nous avons vu précédemment que les réseaux de neurones sont très efficaces pour traiter les images, et qu’un perceptron à une seule couche est même capable de reconnaître les chiffres manuscrits de l’ensemble de données MNIST avec une précision raisonnable. Cependant, l’ensemble de données MNIST est très particulier : tous les chiffres sont centrés dans l’image, ce qui simplifie la tâche.

## [Quiz préalable au cours](https://ff-quizzes.netlify.app/en/ai/quiz/13)

Dans la vie réelle, nous voulons pouvoir reconnaître des objets sur une image, quelle que soit leur position exacte. La vision par ordinateur diffère de la classification générique, car lorsque nous essayons de trouver un objet particulier dans une image, nous parcourons celle-ci à la recherche de motifs spécifiques **motifs** et de leurs combinaisons. Par exemple, pour repérer un chat, nous pouvons d’abord chercher des lignes horizontales, qui pourraient former des moustaches. Une certaine combinaison de moustaches peut ensuite nous indiquer qu’il s’agit bien d’une image de chat. La position relative et la présence de certains motifs sont importantes, et non leur position exacte dans l’image.

Pour extraire des motifs, nous utiliserons la notion de **filtres convolutifs**. Comme vous le savez, une image est représentée par une matrice 2D, ou par un tenseur 3D avec une profondeur de couleur. Appliquer un filtre signifie que nous prenons un **noyau de filtre** matriciel relativement petit, puis que nous calculons, pour chaque pixel de l’image d’origine, la moyenne pondérée des points voisins. On peut se représenter cela comme une petite fenêtre qui glisse sur toute l’image et calcule la moyenne de tous les pixels en fonction des poids de la matrice du noyau de filtre.

![Filtre de contours verticaux](../../../../../translated_images/fr/filter-vert.b7148390ca0bc356.webp) | ![Filtre de contours horizontaux](../../../../../translated_images/fr/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Image de Dmitry Soshnikov

Par exemple, si nous appliquons aux chiffres de MNIST des filtres 3x3 de contours verticaux et horizontaux, nous pouvons faire ressortir les zones (c’est-à-dire les valeurs élevées) où se trouvent des contours verticaux et horizontaux dans l’image d’origine. Ces deux filtres peuvent donc servir à « rechercher » des contours. De même, nous pouvons concevoir différents filtres pour rechercher d’autres motifs de bas niveau :

<img src="../../../../../translated_images/fr/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Image de la [banque de filtres de Leung-Malik](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Cependant, même si nous pouvons concevoir manuellement des filtres pour extraire certains motifs, nous pouvons aussi concevoir le réseau de manière à ce qu’il apprenne ces motifs automatiquement. C’est l’une des idées principales des CNN.

## Principales idées des CNN

Le fonctionnement des CNN repose sur les idées importantes suivantes :

* Les filtres convolutifs peuvent extraire des motifs
* Nous pouvons concevoir le réseau de manière à ce que les filtres soient entraînés automatiquement
* Nous pouvons utiliser la même approche pour trouver des motifs dans des caractéristiques de haut niveau, et pas seulement dans l’image d’origine. L’extraction de caractéristiques par un CNN suit ainsi une hiérarchie, qui commence par des combinaisons de pixels de bas niveau et va jusqu’à des combinaisons de parties de l’image de niveau supérieur.

![Extraction hiérarchique de caractéristiques](../../../../../translated_images/fr/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Image tirée de [un article de Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), fondé sur [leurs recherches](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Exercices : réseaux de neurones convolutifs

Continuons à explorer le fonctionnement des réseaux de neurones convolutifs et la façon d’obtenir des filtres entraînables en travaillant sur les notebooks correspondants :

* [Réseaux de neurones convolutifs - PyTorch](ConvNetsPyTorch.ipynb)
* [Réseaux de neurones convolutifs - TensorFlow](ConvNetsTF.ipynb)

## Architecture pyramidale

La plupart des CNN utilisés pour le traitement d’images suivent une architecture dite pyramidale. La première couche convolutive appliquée aux images d’origine comporte généralement un nombre relativement faible de filtres (8 à 16) (8-16), qui correspondent à différentes combinaisons de pixels, telles que des lignes horizontales/et verticales formées par les traits. Au niveau suivant, nous réduisons la dimension spatiale du réseau et augmentons le nombre de filtres, ce qui permet davantage de combinaisons possibles de caractéristiques simples. À chaque couche, à mesure que nous nous rapprochons du classificateur final, les dimensions spatiales de l’image diminuent et le nombre de filtres augmente.

À titre d’exemple, examinons l’architecture de VGG-16, un réseau qui a atteint une précision de 92,7 % dans la classification top-5 d’ImageNet en 2014 :

![Couches d’ImageNet](../../../../../translated_images/fr/vgg-16-arch1.d901a5583b3a51ba.webp)

![Pyramide d’ImageNet](../../../../../translated_images/fr/vgg-16-arch.64ff2137f50dd49f.webp)

> Image tirée de [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Architectures de CNN les plus connues

[Poursuivez votre étude des architectures de CNN les plus connues](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->