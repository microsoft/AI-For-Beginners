# Introduction aux réseaux de neurones : perceptron

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ai/quiz/5)

L’une des premières tentatives visant à mettre en œuvre quelque chose de semblable à un réseau de neurones moderne a été réalisée par Frank Rosenblatt, du Cornell Aeronautical Laboratory, en 1957. Il s’agissait d’une réalisation matérielle appelée « Mark-1 », conçue pour reconnaître des formes géométriques élémentaires, telles que des triangles, des carrés et des cercles.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/fr/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/fr/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> Images [de Wikipédia](https://en.wikipedia.org/wiki/Perceptron)

Une image d’entrée était représentée par un réseau de 20x20 cellules photoélectriques ; le réseau de neurones avait donc 400 entrées et une sortie binaire. Un réseau simple contenait un neurone, également appelé une **unité logique à seuil**. Les poids du réseau de neurones fonctionnaient comme des potentiomètres qui nécessitaient un réglage manuel pendant la phase d’apprentissage.

> ✅ Un potentiomètre est un dispositif qui permet à l’utilisateur de régler la résistance d’un circuit.

> Le New York Times écrivait alors à propos du perceptron : *l’embryon d’un ordinateur électronique qui [the Navy] s’attend à pouvoir marcher, parler, voir, écrire, se reproduire et être conscient de son existence.*

## Modèle du perceptron

Supposons que notre modèle comporte N caractéristiques ; dans ce cas, le vecteur d’entrée serait un vecteur de taille N. Un perceptron est un modèle de **classification binaire** , c’est-à-dire qu’il peut distinguer deux classes de données d’entrée. Nous supposerons que, pour chaque vecteur d’entrée x, la sortie de notre perceptron sera soit +1, soit -1, selon la classe. La sortie sera calculée à l’aide de la formule :

y(x) = f(w<sup>T</sup>x)

où f est une fonction d’activation en échelon

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/fr/activation-func.b4924007c7ce7764.webp"/>

## Entraînement du perceptron

Pour entraîner un perceptron, nous devons trouver un vecteur de poids w qui classe correctement la plupart des valeurs, c’est-à-dire qui donne la plus petite **erreur**. Cette erreur E est définie selon le **critère du perceptron** de la manière suivante :

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

où :

* la somme porte sur les points de données d’entraînement i qui sont mal classés
* x<sub>i</sub> correspond aux données d’entrée, et t<sub>i</sub> vaut -1 ou +1, respectivement pour les exemples négatifs et positifs.

Ce critère est considéré comme une fonction des poids w, et nous devons le minimiser. On utilise souvent une méthode appelée **descente de gradient** , qui consiste à partir de poids initiaux w<sup>(0)</sup>, puis à mettre à jour les poids à chaque étape selon la formule :

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

Ici &eta; est ce qu’on appelle le **taux d’apprentissage**, et &nabla;E(w) désigne le **gradient** de E. Après avoir calculé le gradient, on obtient

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

L’algorithme en Python ressemble à ceci :

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## Conclusion

Dans cette leçon, vous avez découvert le perceptron, un modèle de classification binaire, et appris à l’entraîner à l’aide d’un vecteur de poids.

## 🚀 Défi

Si vous souhaitez essayer de créer votre propre perceptron, consultez la [référence du composant Perceptron moyen à deux classes](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) dans le [concepteur Azure ML](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## Révision et étude personnelle

Pour découvrir comment utiliser le perceptron afin de résoudre un problème simple ainsi que des problèmes du monde réel, et pour poursuivre votre apprentissage, consultez le [Perceptron](Perceptron.ipynb) carnet de notes.

Voici un article [intéressant sur les perceptrons](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) également.

## [Devoir](lab/README.md)

Dans cette leçon, nous avons mis en œuvre un perceptron pour une tâche de classification binaire et l’avons utilisé pour distinguer deux chiffres manuscrits. Dans ce laboratoire, vous devez résoudre entièrement le problème de classification des chiffres, c’est-à-dire déterminer quel chiffre correspond le plus probablement à une image donnée.

* [Instructions](lab/README.md)
* [Carnet de notes](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->