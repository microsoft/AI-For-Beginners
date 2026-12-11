# Introduction aux réseaux de neurones

![Résumé du contenu sur les réseaux de neurones introductifs sous forme de gribouillage](../../../../translated_images/fr/ai-neuralnetworks.1c687ae40bc86e83.webp)

Comme nous l’avons vu dans l’introduction, l’une des façons d’atteindre l’intelligence consiste à entraîner un **modèle informatique** ou un **cerveau artificiel**. Depuis le milieu du XXe siècle, les chercheurs ont essayé différents modèles mathématiques, jusqu’à ce que cette approche se révèle très efficace ces dernières années. Ces modèles mathématiques du cerveau sont appelés **réseaux de neurones**.

> Les réseaux de neurones sont parfois appelés *réseaux de neurones artificiels*, RNA, afin d’indiquer que nous parlons de modèles, et non de véritables réseaux de neurones.

## Apprentissage automatique

Les réseaux de neurones font partie d’une discipline plus vaste appelée **apprentissage automatique**, dont l’objectif est d’utiliser des données pour entraîner des modèles informatiques capables de résoudre des problèmes. L’apprentissage automatique constitue une grande partie de l’intelligence artificielle ; toutefois, nous n’abordons pas l’apprentissage automatique classique dans ce programme.

> Consultez notre programme distinct sur l’ **[Apprentissage automatique pour les débutants](http://github.com/microsoft/ml-for-beginners)** pour en savoir plus sur l’apprentissage automatique classique.

En apprentissage automatique, nous supposons que nous disposons d’un ensemble de données d’exemples **X**, et des valeurs de sortie correspondantes **Y**. Les exemples sont souvent des vecteurs à N dimensions composés de **caractéristiques**, et les sorties sont appelées **étiquettes**.

Nous allons étudier les deux problèmes d’apprentissage automatique les plus courants :

* **Classification**, où nous devons classer un objet en entrée dans une ou plusieurs classes.
* **Régression**, où nous devons prédire une valeur numérique pour chacun des échantillons en entrée.

> Lorsque les entrées et les sorties sont représentées sous forme de tenseurs, l’ensemble de données d’entrée est une matrice de taille M&times;N, où M est le nombre d’échantillons et N le nombre de caractéristiques. Les étiquettes de sortie Y forment un vecteur de taille M.

Dans ce programme, nous nous concentrerons uniquement sur les modèles de réseaux de neurones.

## Modèle d’un neurone

Grâce à la biologie, nous savons que notre cerveau est constitué de cellules nerveuses (neurones), chacune ayant plusieurs « entrées » (dendrites) et une seule « sortie » (axone). Les dendrites et les axones peuvent tous deux transmettre des signaux électriques, et les connexions entre eux — appelées synapses — peuvent présenter différents degrés de conductivité, régulés par les neurotransmetteurs.

![Modèle d’un neurone](../../../../translated_images/fr/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Modèle d’un neurone](../../../../translated_images/fr/artneuron.1a5daa88d20ebe6f.webp)
----|----
Neurone réel *([Image](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) tirée de Wikipédia)* | Neurone artificiel *(Image de l’auteur)*

Ainsi, le modèle mathématique le plus simple d’un neurone comprend plusieurs entrées X<sub>1</sub>, ..., X<sub>N</sub> et une sortie Y, ainsi qu’une série de poids W<sub>1</sub>, ..., W<sub>N</sub>. Une sortie est calculée comme suit :

<img src="../../../../translated_images/fr/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

où f est une fonction non linéaire appelée **fonction d’activation**.

> Les premiers modèles de neurones ont été décrits dans l’article classique [Un calcul logique des idées immanentes à l’activité nerveuse](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) de Warren McCullock et Walter Pitts, paru en 1943. Donald Hebb, dans son livre «[L’Organisation du comportement : une théorie neuropsychologique](https://books.google.com/books?id=VNetYrB8EBoC)», a proposé une méthode pour entraîner ces réseaux.

## Dans cette section

Dans cette section, nous allons découvrir :
* [Perceptron](03-Perceptron/README.md), l’un des premiers modèles de réseau de neurones pour la classification en deux classes
* [Réseaux multicouches](04-OwnFramework/README.md) avec un notebook associé [comment créer notre propre framework](04-OwnFramework/OwnFramework.ipynb)
* [Frameworks de réseaux de neurones](05-Frameworks/README.md), avec ces notebooks : [PyTorch](05-Frameworks/IntroPyTorch.ipynb) et [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Surapprentissage](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->