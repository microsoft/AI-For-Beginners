# Autoencodeurs

Lors de l’entraînement des CNN, l’un des problèmes est que nous avons besoin de beaucoup de données étiquetées. Dans le cas de la classification d’images, nous devons répartir les images en différentes classes, ce qui demande un travail manuel.

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Cependant, nous pourrions vouloir utiliser des données brutes (non étiquetées) pour entraîner des extracteurs de caractéristiques CNN, ce que l’on appelle l’ **apprentissage auto-supervisé**. À la place des étiquettes, nous utiliserons les images d’entraînement à la fois comme entrée et comme sortie du réseau. L’idée principale des **autoencodeurs** est que nous aurons un **réseau encodeur** qui convertit l’image d’entrée en un certain **espace latent** (qui est généralement simplement un vecteur de plus petite dimension), puis le **réseau décodeur**, dont l’objectif est de reconstruire l’image d’origine.

> ✅ Un [autoencodeur](https://wikipedia.org/wiki/Autoencoder) est « un type de réseau de neurones artificiels utilisé pour apprendre des codages efficaces de données non étiquetées ».

Comme nous entraînons un autoencodeur pour qu’il capture autant d’informations que possible de l’image d’origine afin de la reconstruire avec précision, le réseau tente de trouver le meilleur **plongement** des images d’entrée pour en saisir le sens.

![Schéma d’un autoencodeur](../../../../../translated_images/fr/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Image tirée de [l’article du blog Keras](https://blog.keras.io/building-autoencoders-in-keras.html)

## Cas d’utilisation des autoencodeurs

Même si la reconstruction des images d’origine ne semble pas utile en soi, il existe quelques situations dans lesquelles les autoencodeurs sont particulièrement utiles :

* **Réduire la dimension des images pour les visualiser** ou **entraîner des plongements d’images**. En général, les autoencodeurs donnent de meilleurs résultats que la PCA, car ils tiennent compte de la nature spatiale des images et des caractéristiques hiérarchiques.
* **Débruitage**, c’est-à-dire suppression du bruit de l’image. Comme le bruit contient beaucoup d’informations inutiles, l’autoencodeur ne peut pas tout faire tenir dans un espace latent relativement petit et ne capture donc que les éléments importants de l’image. Pour entraîner des débruiteurs, nous partons d’images d’origine et utilisons comme entrée de l’autoencodeur des images auxquelles nous avons ajouté artificiellement du bruit.
* **Super-résolution**, augmentation de la résolution de l’image. Nous partons d’images haute résolution et utilisons comme entrée de l’autoencodeur des images de résolution inférieure.
* **Modèles génératifs**. Une fois l’autoencodeur entraîné, la partie décodeur peut servir à créer de nouveaux objets à partir de vecteurs latents aléatoires.

## Autoencodeurs variationnels (VAE)

Les autoencodeurs traditionnels réduisent d’une manière ou d’une autre la dimension des données d’entrée en déterminant les caractéristiques importantes des images d’entrée. Cependant, les vecteurs latents n’ont souvent pas beaucoup de sens. Autrement dit, si l’on prend le jeu de données MNIST comme exemple, déterminer quels chiffres correspondent aux différents vecteurs latents n’est pas une tâche facile, car des vecteurs latents proches ne correspondent pas nécessairement aux mêmes chiffres.

En revanche, pour entraîner des *génératifs* modèles, il est préférable de comprendre un peu l’espace latent. Cette idée nous mène aux **autoencodeurs variationnels** (VAE).

Le VAE est un autoencodeur qui apprend à prédire une *distribution statistique* des paramètres latents, appelée **distribution latente**. Par exemple, nous pouvons vouloir que les vecteurs latents suivent une loi normale de moyenne z<sub>moyenne</sub> et d’écart-type z<sub>sigma</sub> (la moyenne et l’écart-type sont tous deux des vecteurs de dimension d). L’encodeur du VAE apprend à prédire ces paramètres, puis le décodeur prend un vecteur aléatoire de cette distribution pour reconstruire l’objet.

En résumé :

 * À partir du vecteur d’entrée, nous prédisons `z_mean` et `z_log_sigma` (au lieu de prédire l’écart-type lui-même, nous en prédisons le logarithme)
 * Nous échantillonnons un vecteur `sample` issu de la distribution N(z<sub>moyenne</sub>,exp(z<sub>log\_sigma</sub>))
 * Le décodeur tente de décoder l’image d’origine en utilisant `sample` comme vecteur d’entrée

 <img src="../../../../../translated_images/fr/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Image tirée de [cet article de blog](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) d’Isaak Dykeman

Les autoencodeurs variationnels utilisent une fonction de perte complexe composée de deux parties :

* **Perte de reconstruction** est la fonction de perte qui indique à quel point une image reconstruite est proche de l’image cible (il peut s’agir de l’erreur quadratique moyenne, ou MSE). C’est la même fonction de perte que pour les autoencodeurs classiques.
* **Perte KL**, qui garantit que les distributions des variables latentes restent proches d’une loi normale. Elle repose sur la notion de [divergence de Kullback-Leibler](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) — une mesure permettant d’estimer la similarité entre deux distributions statistiques.

L’un des principaux avantages des VAE est qu’ils nous permettent de générer assez facilement de nouvelles images, car nous savons de quelle distribution échantillonner les vecteurs latents. Par exemple, si nous entraînons un VAE avec un vecteur latent 2D sur MNIST, nous pouvons ensuite faire varier les composantes du vecteur latent pour obtenir différents chiffres :

<img alt="vaemnist" src="../../../../../translated_images/fr/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Image de [Dmitry Soshnikov](http://soshnikov.com)

Observez comment les images se fondent les unes dans les autres lorsque nous commençons à échantillonner des vecteurs latents dans différentes parties de l’espace des paramètres latents. Nous pouvons également visualiser cet espace en 2D :

<img alt="vaemnist cluster" src="../../../../../translated_images/fr/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Image de [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Exercices : autoencodeurs

Pour en savoir plus sur les autoencodeurs, consultez les notebooks correspondants :

* [Autoencodeurs avec TensorFlow](AutoencodersTF.ipynb)
* [Autoencodeurs avec PyTorch](AutoEncodersPyTorch.ipynb)

La section VAE du notebook TensorFlow utilise des API héritées du mode graphe et n’est pas compatible avec Keras 3. Pour une implémentation actuelle, utilisez l’ [exemple de VAE avec Keras](https://keras.io/examples/generative/vae/).

## Propriétés des autoencodeurs

* **Spécifiques aux données** — ils ne fonctionnent bien qu’avec le type d’images sur lequel ils ont été entraînés. Par exemple, si nous entraînons un réseau de super-résolution sur des fleurs, il ne fonctionnera pas bien sur des portraits. Cela s’explique par le fait que le réseau peut produire une image de résolution supérieure en reprenant les détails fins des caractéristiques apprises à partir du jeu de données d’entraînement.
* **Avec perte** — l’image reconstruite n’est pas identique à l’image d’origine. La nature de la perte est définie par la *fonction de perte* utilisée pendant l’entraînement
* Fonctionnent avec des **données non étiquetées**

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Conclusion

Dans cette leçon, vous avez découvert les différents types d’autoencodeurs à la disposition des spécialistes de l’IA. Vous avez appris à les construire et à les utiliser pour reconstruire des images. Vous avez également découvert le VAE et appris à l’utiliser pour générer de nouvelles images.

## 🚀 Défi

Dans cette leçon, vous avez découvert l’utilisation des autoencodeurs pour les images. Mais ils peuvent également être utilisés pour la musique! Découvrez le projet Magenta et son [MusicVAE](https://magenta.tensorflow.org/music-vae) projet, qui utilise des autoencodeurs pour apprendre à reconstruire de la musique. Faites quelques [expériences](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) avec cette bibliothèque pour voir ce que vous pouvez créer.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Révision et étude autonome

Pour référence, découvrez-en davantage sur les autoencodeurs grâce aux ressources suivantes :

* [Construire des autoencodeurs avec Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Article de blog sur NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Les autoencodeurs variationnels expliqués](https://kvfrans.com/variational-autoencoders-explained/)
* [Autoencodeurs variationnels conditionnels](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Devoir

À la fin de [ce notebook avec TensorFlow](AutoencodersTF.ipynb), vous trouverez un « exercice » à utiliser comme devoir.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->