# Segmentation

Nous avons précédemment découvert la détection d’objets, qui nous permet de localiser les objets dans l’image en prédisant leurs *boîtes englobantes*. Cependant, pour certaines tâches, nous avons besoin non seulement de boîtes englobantes, mais aussi d’une localisation plus précise des objets. Cette tâche s’appelle la  **segmentation**.

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ai/quiz/23)

La segmentation peut être considérée comme une **classification des pixels**, tandis que pour **chaque** pixel de l’image, nous devons prédire sa classe (*l’arrière-plan* étant l’une des classes). Il existe deux principaux algorithmes de segmentation :

* **La segmentation sémantique** indique uniquement la classe du pixel et ne distingue pas les différents objets appartenant à une même classe
* **La segmentation par instance** sépare les classes en différentes instances.

Par exemple, pour la segmentation par instance, ces moutons sont des objets différents, tandis que pour la segmentation sémantique, tous les moutons sont représentés par une seule classe.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/fr/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Image tirée de [cet article de blog](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Il existe différentes architectures neuronales pour la segmentation, mais elles ont toutes la même structure. D’une certaine manière, elle ressemble à l’autoencodeur que vous avez découvert précédemment, mais au lieu de déconstruire l’image d’origine, notre objectif est de déconstruire un **masque**. Ainsi, un réseau de segmentation comporte les éléments suivants :

* **L’encodeur** extrait les caractéristiques de l’image d’entrée
* **Le décodeur** transforme ces caractéristiques en **image de masque**, de mêmes dimensions, avec un nombre de canaux correspondant au nombre de classes.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/fr/segm.92442f2cb42ff4fa.webp" width="80%">

> Image tirée de [cette publication](https://arxiv.org/pdf/2001.05566.pdf)

Il convient de mentionner tout particulièrement la fonction de perte utilisée pour la segmentation. Avec les autoencodeurs classiques, nous devons mesurer la similarité entre deux images, et nous pouvons utiliser l’erreur quadratique moyenne (MSE) pour cela. En segmentation, chaque pixel de l’image du masque cible représente le numéro de classe (encodé en one-hot le long de la troisième dimension), nous devons donc utiliser des fonctions de perte propres à la classification : la perte d’entropie croisée, moyennée sur tous les pixels. Si le masque est binaire, on utilise la **perte d’entropie croisée binaire** (BCE) .

> ✅ L’encodage one-hot est une méthode permettant de coder une étiquette de classe dans un vecteur dont la longueur est égale au nombre de classes. Consultez [cet article](https://datagy.io/sklearn-one-hot-encode/) sur cette technique.

## Segmentation pour l’imagerie médicale

Dans cette leçon, nous verrons la segmentation en action en entraînant le réseau à reconnaître les nævus humains (également appelés grains de beauté) sur des images médicales. Les images proviennent de la base de données d’images dermoscopiques PH², décrite dans [l’article de 2013 de Mendonça et ses collègues](https://doi.org/10.1109/EMBC.2013.6610779). Le lien vers l’archive précédente n’est plus disponible, et le téléchargement autorisé actuel ainsi que ses conditions n’ont pas été vérifiés. Consultez la note de configuration du jeu de données dans l’un ou l’autre des notebooks avant de continuer. Ce jeu de données contient 200 images réparties en trois classes : nævus typique, nævus atypique et mélanome. Toutes les images comportent également un **masque** qui délimite le nævus.

> ✅ Cette technique est particulièrement adaptée à ce type d’imagerie médicale, mais quelles autres applications concrètes pourriez-vous imaginer ?

<img alt="navi" src="../../../../../translated_images/fr/navi.2f20b727910110ea.webp"/>

> Image tirée de la base de données PH<sup>2</sup> Database

Nous allons entraîner un modèle à segmenter tout nævus en le distinguant de l’arrière-plan.

## ✍️ Exercices : segmentation sémantique

Ouvrez les notebooks ci-dessous pour en savoir plus sur différentes architectures de segmentation sémantique, vous exercer à les utiliser et les voir en action.

* [Segmentation sémantique avec PyTorch](SemanticSegmentationPytorch.ipynb)
* [Segmentation sémantique avec TensorFlow](SemanticSegmentationTF.ipynb)

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Conclusion

La segmentation est une technique très puissante pour la classification d’images, qui va au-delà des boîtes englobantes pour effectuer une classification au niveau des pixels. Elle est utilisée notamment en imagerie médicale.

## 🚀 Défi

La segmentation du corps n’est qu’une des tâches courantes que nous pouvons réaliser avec des images de personnes. D’autres tâches importantes incluent la **détection du squelette** et la **détection de la pose**. Essayez la bibliothèque [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) pour voir comment la détection de la pose peut être utilisée.

## Révision et étude personnelle

Cet [article de Wikipédia](https://wikipedia.org/wiki/Image_segmentation) présente un bon aperçu des différentes applications de cette technique. Renseignez-vous par vous-même sur les sous-domaines de la segmentation par instance et de la segmentation panoptique dans ce domaine d’étude.

## [Devoir](lab/README.md)

Dans ce laboratoire, essayez la **segmentation du corps humain** à l’aide du [jeu de données Segmentation Full Body MADS](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) de Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->