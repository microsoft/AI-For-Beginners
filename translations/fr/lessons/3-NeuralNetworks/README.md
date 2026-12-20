# Introduction aux réseaux neuronaux

![Résumé du contenu sur les réseaux neuronaux introductifs sous forme de doodle](../../../../translated_images/fr/ai-neuralnetworks.1c687ae40bc86e83.webp)

Comme nous l'avons vu dans l'introduction, l'une des façons de parvenir à l'intelligence consiste à entraîner un **modèle informatique** ou un **cerveau artificiel**. Depuis le milieu du XXe siècle, les chercheurs ont essayé différents modèles mathématiques, jusqu'à ce que cette approche se révèle extrêmement fructueuse ces dernières années. Ces modèles mathématiques du cerveau sont appelés **réseaux neuronaux**.

> Parfois, les réseaux neuronaux sont appelés *réseaux neuronaux artificiels*, ANNs, afin d'indiquer que nous parlons de modèles et non de véritables réseaux de neurones.

## Apprentissage automatique

Les réseaux neuronaux font partie d'une discipline plus vaste appelée **apprentissage automatique**, dont l'objectif est d'utiliser des données pour entraîner des modèles informatiques capables de résoudre des problèmes. L'apprentissage automatique constitue une grande partie de l'intelligence artificielle ; toutefois, nous ne traitons pas l'apprentissage automatique classique dans ce cursus.

> Consultez notre cursus distinct **[L'apprentissage automatique pour les débutants](http://github.com/microsoft/ml-for-beginners)** pour en savoir plus sur l'apprentissage automatique classique.

En apprentissage automatique, nous supposons que nous disposons d'un ensemble de données composé d'exemples **X**, et de valeurs de sortie correspondantes **Y**. Les exemples sont souvent des vecteurs à N dimensions composés de **caractéristiques**, et les sorties sont appelées **étiquettes**.

Nous étudierons les deux problèmes d'apprentissage automatique les plus courants :

* **Classification**, où nous devons classer un objet donné en deux classes ou plus.
* **Régression**, où nous devons prédire une valeur numérique pour chacun des échantillons d'entrée.

> Lorsqu'on représente les entrées et les sorties sous forme de tenseurs, l'ensemble de données d'entrée est une matrice de taille M&times;N, où M est le nombre d'échantillons et N le nombre de caractéristiques. Les étiquettes de sortie Y forment un vecteur de taille M.

Dans ce cursus, nous nous concentrerons uniquement sur les modèles de réseaux neuronaux.

## Un modèle de neurone

La biologie nous apprend que notre cerveau est constitué de cellules nerveuses ((neurones)), chacune possédant plusieurs « entrées » (dendrites) et une seule « sortie » (axone). Les dendrites comme les axones peuvent conduire des signaux électriques, et les connexions entre eux — appelées synapses — peuvent présenter différents degrés de conductivité, régulés par les neurotransmetteurs.

![Modèle de neurone](../../../../translated_images/fr/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Modèle de neurone](../../../../translated_images/fr/artneuron.1a5daa88d20ebe6f.webp)
----|----
Neurone réel *([Image](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) tirée de Wikipédia)* | Neurone artificiel *(Image de l'auteur)*

Ainsi, le modèle mathématique le plus simple d'un neurone comporte plusieurs entrées X<sub>1</sub>, ..., X<sub>N</sub> et une sortie Y, ainsi qu'une série de poids W<sub>1</sub>, ..., W<sub>N</sub>. La sortie est calculée comme suit :

<img src="../../../../translated_images/fr/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

où f est une certaine **fonction d'activation non linéaire**.

> Les premiers modèles de neurones ont été décrits dans l'article classique [Un calcul logique des idées immanentes à l'activité nerveuse](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) de Warren McCullock et Walter Pitts, publié en 1943. Dans son livre intitulé «[L'Organisation du comportement : une théorie neuropsychologique](https://books.google.com/books?id=VNetYrB8EBoC)», Donald Hebb a proposé une méthode pour entraîner ces réseaux.

## Dans cette section

Dans cette section, nous découvrirons :
* [Perceptron](03-Perceptron/README.md), l'un des premiers modèles de réseaux neuronaux pour la classification binaire
* [Réseaux à plusieurs couches](04-OwnFramework/README.md) avec un notebook associé [comment créer notre propre framework](04-OwnFramework/OwnFramework.ipynb)
* [Frameworks de réseaux neuronaux](05-Frameworks/README.md), avec ces notebooks : [PyTorch](05-Frameworks/IntroPyTorch.ipynb) et [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Surapprentissage](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->