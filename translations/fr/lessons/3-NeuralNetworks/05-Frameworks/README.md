# Frameworks de réseaux de neurones

Comme nous l’avons déjà appris, pour pouvoir entraîner efficacement des réseaux de neurones, nous devons faire deux choses :

* Effectuer des opérations sur des tenseurs, par exemple les multiplier, les additionner et calculer certaines fonctions telles que la sigmoïde ou softmax
* Calculer les gradients de toutes les expressions afin d’effectuer une optimisation par descente de gradient

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Bien que la `numpy` bibliothèque puisse assurer la première partie, nous avons besoin d’un mécanisme pour calculer les gradients. Dans [notre framework](../04-OwnFramework/OwnFramework.ipynb) que nous avons développé dans la section précédente, nous devions programmer manuellement toutes les fonctions dérivées dans la `backward` méthode, qui effectue la rétropropagation. Idéalement, un framework devrait nous permettre de calculer les gradients de *n’importe quelle expression* que nous pouvons définir.

Un autre aspect important est de pouvoir effectuer des calculs sur GPU, ou sur toute autre unité de calcul spécialisée, comme les [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). L’entraînement des réseaux de neurones profonds nécessite *beaucoup* de calculs, et il est très important de pouvoir les paralléliser sur des GPU.

> ✅ La **parallélisation** d’un calcul consiste à effectuer simultanément des parties indépendantes, par exemple sur plusieurs unités de traitement d’un GPU ou sur plusieurs appareils.

Deux frameworks de réseaux de neurones très utilisés sont [TensorFlow](https://www.tensorflow.org/) et [PyTorch](https://pytorch.org/). Les deux proposent des opérations sur les tenseurs et la différentiation automatique. [Keras](https://keras.io/keras_3/) propose des API de niveau supérieur pour créer et entraîner des modèles ; Keras 3 peut utiliser TensorFlow, PyTorch ou JAX comme backend. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) propose des outils d’entraînement de niveau supérieur pour PyTorch.

API de bas niveau | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API de haut niveau| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 peut également fonctionner avec PyTorch ou JAX ; ce tableau présente donc l’association habituelle, et non la seule possible.

**Les API de bas niveau** des deux frameworks vous permettent de créer ce que l’on appelle des **graphes de calcul**. Ce graphe définit le calcul de la sortie (généralement la fonction de perte) à partir des paramètres d’entrée fournis. Il peut être exécuté sur GPU, si celui-ci est disponible. Des fonctions permettent de différencier ce graphe de calcul et de calculer les gradients, qui peuvent ensuite servir à optimiser les paramètres du modèle.

**Les API de haut niveau** facilitent la création et l’entraînement des réseaux de neurones. Un modèle simple peut être une séquence de couches, tandis que les modèles plus complexes peuvent comporter des branches ou des couches partagées. Keras propose une `fit` méthode ; les autres bibliothèques peuvent organiser leurs interfaces d’entraînement différemment.

L’API de haut niveau permet de créer très rapidement des réseaux de neurones classiques sans se préoccuper de nombreux détails. En parallèle, l’API de bas niveau offre beaucoup plus de contrôle sur le processus d’entraînement ; elle est donc très utilisée en recherche, lorsqu’on travaille sur de nouvelles architectures de réseaux de neurones.

Il est également important de comprendre que vous pouvez utiliser les deux API ensemble. Par exemple, vous pouvez développer l’architecture de vos propres couches de réseau à l’aide de l’API de bas niveau, puis l’utiliser au sein d’un réseau plus vaste créé et entraîné avec l’API de haut niveau. Ou bien, vous pouvez définir un réseau comme une séquence de couches avec l’API de haut niveau, puis utiliser votre propre boucle d’entraînement de bas niveau pour effectuer l’optimisation. Les deux API reposent sur les mêmes concepts fondamentaux et sont conçues pour fonctionner efficacement ensemble.

## Apprentissage

Dans ce cours, la plupart des contenus sont proposés à la fois pour PyTorch et TensorFlow. Vous pouvez choisir le framework que vous préférez et ne consulter que les notebooks correspondants. Si vous ne savez pas quel framework choisir, consultez sur Internet quelques comparatifs de **PyTorch et TensorFlow**. Vous pouvez également essayer les deux frameworks pour mieux les comprendre.

Dans la mesure du possible, nous utiliserons les API de haut niveau par souci de simplicité. Cependant, nous pensons qu’il est important de comprendre le fonctionnement des réseaux de neurones à partir des bases ; nous commencerons donc par utiliser l’API de bas niveau et les tenseurs. Toutefois, si vous souhaitez vous lancer rapidement et ne voulez pas consacrer beaucoup de temps à l’apprentissage de ces détails, vous pouvez passer ces notebooks et commencer directement par ceux sur les API de haut niveau.

## ✍️ Exercices : frameworks

Poursuivez votre apprentissage dans les notebooks suivants :

API de bas niveau | [Notebook TensorFlow+Keras](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API de haut niveau| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Après avoir maîtrisé les frameworks, récapitulons la notion de surapprentissage.

# Surapprentissage

Le surapprentissage est un concept extrêmement important en apprentissage automatique ; il est essentiel de bien le comprendre!

Considérez le problème suivant : approximer 5 points (représentés par `x` sur les graphiques ci-dessous):

![linéaire](../../../../../translated_images/fr/overfit1.f24b71c6f652e59e.webp) | ![surajusté](../../../../../translated_images/fr/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Modèle linéaire, 2 paramètres** | **Modèle non linéaire, 7 paramètres**
Erreur d’entraînement = 5,3 | Erreur d’entraînement = 0
Erreur de validation = 5,1 | Erreur de validation = 20

* À gauche, nous voyons une bonne approximation par une droite. Le nombre de paramètres étant adapté, le modèle parvient à saisir correctement la répartition des points.
* À droite, le modèle est trop puissant. Comme nous n’avons que 5 points et que le modèle comporte 7 paramètres, il peut s’ajuster de façon à passer par tous les points, ce qui ramène l’erreur d’entraînement à 0. Cependant, cela empêche le modèle de comprendre le véritable motif sous-jacent aux données ; l’erreur de validation est donc très élevée.

Il est très important de trouver le juste équilibre entre la complexité du modèle (le nombre de paramètres) et le nombre d’exemples d’entraînement.

## Pourquoi le surapprentissage se produit

  * Pas assez de données d’entraînement
  * Modèle trop puissant
  * Trop de bruit dans les données d’entrée

## Comment détecter le surapprentissage

Comme vous pouvez le voir sur le graphique ci-dessus, on peut détecter le surapprentissage lorsque l’erreur d’entraînement est très faible et que l’erreur de validation est élevée. En général, pendant l’entraînement, les erreurs d’entraînement et de validation commencent toutes deux à diminuer, puis, à un moment donné, l’erreur de validation peut cesser de diminuer et commencer à augmenter. C’est un signe de surapprentissage et indique qu’il faudrait probablement arrêter l’entraînement à ce stade (ou au moins enregistrer un instantané du modèle).

![surapprentissage](../../../../../translated_images/fr/Overfitting.408ad91cd90b4371.webp)

## Comment éviter le surapprentissage

Si vous constatez un surapprentissage, vous pouvez prendre l’une des mesures suivantes :

 * Augmenter la quantité de données d’entraînement
 * Réduire la complexité du modèle
 * Utiliser une technique de [régularisation](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), telle que [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), que nous examinerons plus tard.

## Surapprentissage et compromis biais-variance

Le surapprentissage est en fait un cas particulier d’un problème plus général en statistique appelé [compromis biais-variance](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Si nous examinons les sources d’erreur possibles de notre modèle, nous pouvons distinguer deux types d’erreurs :

* **Les erreurs de biais** sont dues à l’incapacité de notre algorithme à saisir correctement la relation entre les données d’entraînement. Cela peut s’expliquer par le fait que notre modèle n’est pas assez puissant (**sous-apprentissage**).
* **Les erreurs de variance**, sont dues au fait que le modèle approxime le bruit des données d’entrée au lieu de la relation significative (**surapprentissage**).

Dans le cadre du compromis biais-variance, un modèle à forte variance s’adapte au bruit des données d’entraînement : l’erreur d’entraînement peut donc continuer à diminuer tandis que l’erreur de validation commence à augmenter. **Arrêt anticipé** consiste à mettre fin à l’entraînement lorsque l’erreur de validation cesse de s’améliorer. La régularisation est une autre façon de réduire le surapprentissage. Aucune de ces méthodes ne garantit une bonne généralisation du modèle.

## Conclusion

Dans cette leçon, vous avez découvert les différences entre les diverses API des deux frameworks d’IA les plus populaires, TensorFlow et PyTorch. Vous avez également étudié un sujet très important : le surapprentissage.

## 🚀 Défi

Dans les notebooks associés, vous trouverez des « tâches » à la fin ; parcourez les notebooks et réalisez ces tâches.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Révision et étude autonome

Faites des recherches sur les sujets suivants :

- TensorFlow
- PyTorch
- Surapprentissage

Posez-vous les questions suivantes :

- Quelle est la différence entre TensorFlow et PyTorch ?
- Quelle est la différence entre le surapprentissage et le sous-apprentissage ?

## [Devoir](lab/README.md)

Dans ce TP, vous devez résoudre deux problèmes de classification à l’aide de réseaux entièrement connectés à une ou plusieurs couches, avec PyTorch ou TensorFlow.

* [Instructions](lab/README.md)
* [Notebook](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->