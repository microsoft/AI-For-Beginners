# Introduction aux réseaux de neurones. Perceptron multicouche

Dans la section précédente, vous avez découvert le modèle de réseau neuronal le plus simple : le perceptron à une couche, un modèle linéaire de classification binaire.

Dans cette section, nous allons étendre ce modèle pour en faire un cadre plus flexible, qui nous permettra de :

* effectuer **une classification multiclasse** en plus de la classification binaire
* résoudre **des problèmes de régression** en plus des problèmes de classification
* séparer des classes qui ne sont pas linéairement séparables

Nous allons également développer notre propre cadre modulaire en Python, qui nous permettra de construire différentes architectures de réseaux de neurones.

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalisation de l’apprentissage automatique

Commençons par formaliser le problème d’apprentissage automatique. Supposons que nous disposions d’un jeu de données d’entraînement **X** étiqueté par **Y**, et que nous devions construire un modèle *f* qui produira les prédictions les plus précises possible. La qualité des prédictions est mesurée par la **fonction de perte** &lagran;. Les fonctions de perte suivantes sont souvent utilisées :

* Pour un problème de régression, lorsqu’il faut prédire un nombre, on peut utiliser l’ **erreur absolue** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, ou l’ **erreur quadratique** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Pour la classification, on peut mesurer la **perte 0-1**, , c’est-à-dire la proportion de prédictions incorrectes. Pour la classification ordinaire à étiquette unique, elle équivaut à 1 moins la précision. Pour l’entraînement par descente de gradient, on utilise généralement plutôt une fonction de perte différentiable, comme la **perte logistique** .

Pour le perceptron à une couche, la fonction *f* était définie comme une fonction linéaire *f(x)=wx+b* (où *w* est la matrice des poids, *x* est le vecteur des caractéristiques d’entrée et *b* est le vecteur de biais). Pour différentes architectures de réseaux de neurones, cette fonction peut prendre une forme plus complexe.

> Dans le cas de la classification, il est souvent souhaitable que le réseau fournisse en sortie les probabilités des classes correspondantes. Pour convertir des nombres arbitraires en probabilités (par exemple, pour normaliser la sortie), on utilise souvent la fonction **softmax** et la fonction &sigma;, tandis que la fonction *f* devient *f(x)=&sigma;(wx+b)*

Dans la définition de *f* ci-dessus, *w* et *b* sont appelés **paramètres** &theta;=⟨*w,b*⟩. À partir du jeu de données ⟨**X**,**Y**⟩, nous pouvons calculer une erreur globale sur l’ensemble du jeu de données en fonction des paramètres &theta;.

> ✅ **L’objectif de l’entraînement d’un réseau de neurones est de minimiser l’erreur en faisant varier les paramètres &theta;**

## Optimisation par descente de gradient

Il existe une méthode bien connue d’optimisation de fonction appelée **descente de gradient**. L’idée consiste à calculer une dérivée (appelée, dans le cas multidimensionnel, le **gradient**) de la fonction de perte par rapport aux paramètres, puis à faire varier les paramètres de manière à réduire l’erreur. On peut formaliser cela comme suit :

* Initialiser les paramètres avec des valeurs aléatoires quelconques w<sup>(0)</sup>, b<sup>(0)</sup>
* Répéter plusieurs fois l’étape suivante :
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Pendant l’entraînement, les étapes d’optimisation sont censées être calculées en tenant compte de l’ensemble du jeu de données (rappelez-vous que la perte est calculée comme une somme sur tous les exemples d’entraînement). Cependant, en pratique, nous prenons de petites portions du jeu de données appelées **mini-lots**, et calculons les gradients à partir d’un sous-ensemble de données. Comme le sous-ensemble est choisi aléatoirement à chaque fois, cette méthode est appelée **descente de gradient stochastique** (SGD).

## Perceptrons multicouches et rétropropagation

Comme nous l’avons vu précédemment, un réseau à une couche peut classer des classes linéairement séparables. Pour construire un modèle plus riche, nous pouvons combiner plusieurs couches du réseau. Mathématiquement, cela signifie que la fonction *f* aurait une forme plus complexe et serait calculée en plusieurs étapes :
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Ici, &alpha; est une **fonction d’activation non linéaire**, &sigma; est une fonction softmax, et les paramètres &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

L’algorithme de descente de gradient resterait le même, mais le calcul des gradients serait plus difficile. En appliquant la règle de dérivation en chaîne, nous pouvons calculer les dérivées comme suit :

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ La règle de dérivation en chaîne sert à calculer les dérivées de la fonction de perte par rapport aux paramètres.

Notez que la partie la plus à gauche de toutes ces expressions est identique ; nous pouvons donc calculer efficacement les dérivées en partant de la fonction de perte et en remontant le graphe de calcul. Ce calcul du gradient est appelé **rétropropagation**, ou « rétropropagation » ; un optimiseur tel que la descente de gradient utilise ensuite les gradients pour mettre à jour les paramètres.

<img alt="compute graph" src="../../../../../translated_images/fr/ComputeGraphGrad.4626252c0de03507.webp"/>

> Image de [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Nous étudierons la rétropropagation bien plus en détail dans l’exemple de notre notebook.  

## Conclusion

Dans cette leçon, nous avons créé notre propre bibliothèque de réseaux de neurones et l’avons utilisée pour une tâche simple de classification en deux dimensions.

## 🚀 Défi

Dans le notebook associé, vous allez implémenter votre propre cadre pour construire et entraîner des perceptrons multicouches. Vous pourrez ainsi voir en détail le fonctionnement des réseaux de neurones modernes.

Passez au [OwnFramework](OwnFramework.ipynb) notebook et parcourez-le.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Révision et étude personnelle

La rétropropagation est un algorithme courant utilisé en IA et en apprentissage automatique, qui mérite d’être étudié [plus en détail](https://wikipedia.org/wiki/Backpropagation)

## [Devoir](lab/README.md)

Dans ce laboratoire, vous devrez utiliser le cadre que vous avez construit dans cette leçon pour résoudre le problème de classification des chiffres manuscrits MNIST.

* [Instructions](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->