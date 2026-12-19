# Réseaux antagonistes génératifs

Dans la section précédente, nous avons découvert les **modèles génératifs**: modèles capables de générer de nouvelles images semblables à celles du jeu de données d’entraînement. Le VAE était un bon exemple de modèle génératif.

## [Quiz préliminaire](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Cependant, si nous essayons de générer quelque chose de vraiment significatif, comme un tableau à une résolution raisonnable, avec un VAE, nous constaterons que l’entraînement ne converge pas bien. Pour ce cas d’utilisation, nous devons découvrir une autre architecture spécialement conçue pour les modèles génératifs : les **réseaux antagonistes génératifs**, ou GAN.

L’idée principale d’un GAN est d’entraîner deux réseaux neuronaux l’un contre l’autre :

<img src="../../../../../translated_images/fr/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Image de [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Un peu de vocabulaire :
> * **Générateur** est un réseau qui prend un vecteur aléatoire et produit une image en sortie
> * **Discriminateur** est un réseau qui prend une image et doit déterminer s’il s’agit d’une véritable image (du jeu de données d’entraînement), ou si elle a été générée par un générateur. Il s’agit essentiellement d’un classificateur d’images.

### Discriminateur

L’architecture du discriminateur ne diffère pas de celle d’un réseau ordinaire de classification d’images. Dans le cas le plus simple, il peut s’agir d’un classificateur entièrement connecté, mais il s’agira probablement d’un [réseau convolutif](../07-ConvNets/README.md).

> ✅ Un GAN basé sur des réseaux convolutifs est appelé [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Un discriminateur CNN se compose des couches suivantes : plusieurs convolutions et opérations de pooling (avec une taille spatiale décroissante) puis une ou plusieurs couches entièrement connectées pour obtenir un « vecteur de caractéristiques », et enfin un classificateur binaire.

> ✅ Le « pooling » désigne ici une technique qui réduit la taille de l’image. « Les couches de pooling réduisent les dimensions des données en combinant les sorties de groupes de neurones d’une couche en un seul neurone de la couche suivante. » — [source](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Générateur

Un générateur est un peu plus complexe. On peut le considérer comme un discriminateur inversé. En partant d’un vecteur latent (à la place d’un vecteur de caractéristiques), il comporte une couche entièrement connectée pour le convertir à la taille requise/et à la forme voulues, suivie de déconvolutions et d’un agrandissement. Cela ressemble à la partie *décodeur* de l’ [autoencodeur](../09-Autoencoders/README.md).

> ✅ Comme la couche convolutive est implémentée sous la forme d’un filtre linéaire qui parcourt l’image, la déconvolution est essentiellement similaire à la convolution et peut être implémentée selon la même logique de couche.

<img src="../../../../../translated_images/fr/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Image de [Dmitry Soshnikov](http://soshnikov.com)

### Entraîner le GAN

Les GAN sont dits **antagonistes** car le générateur et le discriminateur sont en compétition permanente. Au cours de cette compétition, le générateur comme le discriminateur s’améliorent, et le réseau apprend ainsi à produire des images de meilleure en meilleure qualité.

L’entraînement se déroule en deux étapes :

* **Entraînement du discriminateur**. Cette tâche est assez simple : nous générons un lot d’images avec le générateur et leur attribuons l’étiquette 0, qui correspond à une fausse image, puis nous prenons un lot d’images du jeu de données d’entrée (avec l’étiquette 1, qui correspond à une vraie image). Nous obtenons une certaine *perte du discriminateur*, et effectuons la rétropropagation.
* **Entraînement du générateur**. C’est un peu plus complexe, car nous ne connaissons pas directement la sortie attendue du générateur. Nous prenons l’ensemble du réseau GAN, composé d’un générateur suivi d’un discriminateur, lui fournissons des vecteurs aléatoires et attendons un résultat égal à 1 (ce qui correspond à de vraies images). Nous gelons ensuite les paramètres du discriminateur (car nous ne voulons pas qu’il soit entraîné à cette étape), puis effectuons la rétropropagation.

Au cours de ce processus, les pertes du générateur et du discriminateur ne diminuent pas de façon significative. Dans la situation idéale, elles devraient osciller, ce qui correspond à une amélioration des performances des deux réseaux.

## ✍️ Exercices : GAN

* [Notebook GAN avec TensorFlow/Keras](GANTF.ipynb)
* [Notebook GAN avec PyTorch](GANPyTorch.ipynb)

### Problèmes liés à l’entraînement des GAN

Les GAN sont réputés particulièrement difficiles à entraîner. Voici quelques problèmes :

* **Effondrement des modes**. Le générateur produit une variété restreinte d’images capables de tromper le discriminateur, au lieu de reproduire la diversité des données d’entraînement.
* **Sensibilité aux hyperparamètres**. On constate souvent qu’un GAN ne converge pas du tout, puis qu’une baisse soudaine du taux d’apprentissage entraîne la convergence.
* Maintenir un **équilibre** entre le générateur et le discriminateur. Dans bien des cas, la perte du discriminateur peut rapidement tomber à zéro, ce qui empêche le générateur de continuer son entraînement. Pour remédier à cela, on peut définir des taux d’apprentissage différents pour le générateur et le discriminateur, ou ignorer l’entraînement du discriminateur si sa perte est déjà trop faible.
* Entraînement en **haute résolution**. Comme pour les autoencodeurs, ce problème est dû au fait que la reconstruction à travers un trop grand nombre de couches convolutives entraîne des artefacts. Il est généralement résolu par la méthode dite de **croissance progressive**, qui consiste à entraîner d’abord quelques couches sur des images de basse résolution, puis à « débloquer » ou à ajouter des couches. Une autre solution consiste à ajouter des connexions supplémentaires entre les couches et à entraîner plusieurs résolutions simultanément : voir cet article sur les [GAN à gradients multiscalaires](https://arxiv.org/abs/1903.06048) pour en savoir plus.

## Transfert de style

Les GAN sont un excellent moyen de générer des images artistiques. Une autre technique intéressante est le **transfert de style**, qui prend une **image de contenu**, et la redessine dans un style différent, en appliquant les filtres d’une **image de style**. 

Voici comment cela fonctionne :
* On commence par une image de bruit aléatoire (ou par une image de contenu, mais, pour faciliter la compréhension, il est plus simple de partir d’un bruit aléatoire)
* L’objectif est de créer une image qui soit proche à la fois de l’image de contenu et de l’image de style. Cela se traduit par deux fonctions de perte :
   - **Perte de contenu** calculée à partir des caractéristiques extraites par le CNN, à certaines couches, de l’image actuelle et de l’image de contenu
   - **Perte de style** calculée entre l’image actuelle et l’image de style à l’aide d’une méthode astucieuse utilisant des matrices de Gram (pour en savoir plus, consultez le [notebook d’exemple](StyleTransfer.ipynb))
* Pour lisser l’image et supprimer le bruit, nous ajoutons également la **perte de variation**, qui calcule la distance moyenne entre les pixels voisins
* La boucle d’optimisation principale ajuste l’image actuelle par descente de gradient (ou au moyen d’un autre algorithme d’optimisation) afin de minimiser la perte totale, qui est une somme pondérée des trois pertes. 

## ✍️ Exemple : [Transfert de style](StyleTransfer.ipynb)

## Une approche moderne : les modèles d’images hébergés

Aujourd’hui, de nombreux générateurs et éditeurs d’images reposent sur des modèles de diffusion plutôt que sur des GAN. Un modèle de diffusion part d’un bruit aléatoire et le supprime étape par étape, en suivant une instruction textuelle. Si vous souhaitez essayer un modèle de ce type hébergé, le laboratoire facultatif [Laboratoire sur les modèles d’images MAI](../X1-MAIVision/README.md) montre comment générer et modifier des images. Il nécessite un compte Azure, chaque image est payante, et il a été testé en direct avec un modèle le 2026-12-11. Il ne remplace pas cette leçon : vous y apprendrez comment un générateur et un discriminateur s’entraînent l’un contre l’autre.

## [Quiz de fin de cours](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Conclusion

Dans cette leçon, vous avez découvert les GAN et appris à les entraîner. Vous avez également appris les difficultés particulières que peut rencontrer ce type de réseau neuronal et quelques stratégies pour les surmonter.

## 🚀 Défi

Suivez les étapes du [notebook sur le transfert de style](StyleTransfer.ipynb) en utilisant vos propres images.

## Révision et autoformation

Pour en savoir plus sur les GAN, consultez les ressources suivantes :

* Marco Pasini, [10 leçons tirées d’une année d’entraînement de GAN](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), une architecture GAN *de facto* à découvrir
* [Créer de l’art génératif à l’aide de GAN sur Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Devoir

Reprenez l’un des deux notebooks associés à cette leçon et réentraînez le GAN avec vos propres images. Que pouvez-vous créer ?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->