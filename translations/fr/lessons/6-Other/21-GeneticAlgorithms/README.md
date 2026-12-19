# Algorithmes génétiques

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Algorithmes génétiques** (GA) s'appuient sur une **approche évolutionnaire** de l'IA, dans laquelle une population de solutions candidates évolue à la recherche d'une bonne solution. Les algorithmes génétiques ne garantissent pas un résultat optimal. Cette méthode a été proposée en 1975 par [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Les algorithmes génétiques reposent sur les idées suivantes :

* Les solutions valides au problème peuvent être représentées comme des **gènes**
* **Le croisement** permet de combiner deux solutions pour en obtenir une nouvelle solution valide
* **La sélection** sert à sélectionner des solutions plus optimales à l'aide d'une **fonction de fitness**
* **Les mutations** sont introduites pour déstabiliser l'optimisation et nous faire sortir du minimum local

Pour implémenter un algorithme génétique, vous devez :

 * Trouver une méthode pour coder les solutions de notre problème à l'aide de **gènes** g&in;&Gamma;
 * Sur l'ensemble des gènes &Gamma; nous devons définir une **fonction de fitness** fit : &Gamma;&rightarrow;**R**. Les valeurs plus faibles de la fonction correspondent à de meilleures solutions.
 * Définir un **croisement** mécanisme permettant de combiner deux gènes pour obtenir une nouvelle solution valide, crossover : &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Définir un mécanisme de **mutation** mutation : &Gamma;&rightarrow;&Gamma;.

Dans de nombreux cas, le croisement et la mutation sont des algorithmes assez simples qui manipulent les gènes sous forme de séquences numériques ou de vecteurs de bits.

L'implémentation d'un algorithme génétique peut varier d'un cas à l'autre, mais sa structure générale est la suivante :

1. Sélectionner une population initiale G&subset;&Gamma;
2. Sélectionner aléatoirement l'une des opérations à effectuer à cette étape : croisement ou mutation
3. **Croisement**:
  * Sélectionner aléatoirement deux gènes g<sub>1</sub>, g<sub>2</sub> &in; G
  * Calculer le croisement g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Si fit(g)<fit(g<sub>1</sub>) ou fit(g)<fit(g<sub>2</sub>) - remplacer le gène correspondant dans la population par g.
4. **Mutation** - sélectionner un gène g au hasard&in;G et le remplacer par mutate(g)
5. Recommencer à l'étape 2 jusqu'à obtenir une valeur de fit suffisamment faible, ou jusqu'à atteindre la limite du nombre d'étapes.

## Tâches courantes

Les tâches généralement résolues par les algorithmes génétiques comprennent :

1. Optimisation de la planification
1. Emballage optimal
1. Découpe optimale
1. Accélération de la recherche exhaustive

## ✍️ Exercices : algorithmes génétiques

Poursuivez votre apprentissage dans les notebooks suivants :

Consultez [ce notebook](Genetic.ipynb) pour découvrir deux exemples d'utilisation des algorithmes génétiques :

1. Partage équitable d'un trésor
1. Problème des 8 reines

## Conclusion

Les algorithmes génétiques servent à résoudre de nombreux problèmes, notamment des problèmes de logistique et de recherche. Ce domaine s'inspire de recherches qui ont rapproché la psychologie et l'informatique. 

## 🚀 Défi

« Les algorithmes génétiques sont simples à implémenter, mais leur comportement est difficile à comprendre. » [source](https://wikipedia.org/wiki/Genetic_algorithm) Faites des recherches pour trouver une implémentation d'un algorithme génétique, par exemple pour résoudre un sudoku, puis expliquez son fonctionnement sous forme d'esquisse ou d'organigramme.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Révision et étude autonome

Regardez [cette excellente vidéo](https://www.youtube.com/watch?v=qv6UVOQ0F44) qui explique comment un ordinateur peut apprendre à jouer à Super Mario à l'aide de réseaux neuronaux entraînés par des algorithmes génétiques. Nous en apprendrons davantage sur la manière dont un ordinateur apprend à jouer à des jeux de ce type [dans la section suivante](../22-DeepRL/README.md).

## [Devoir : équation diophantienne](Diophantine.ipynb)

Votre objectif est de résoudre ce qu'on appelle une **équation diophantienne** — une équation à racines entières. Par exemple, considérons l'équation a+2b+3c+4d=30. Vous devez trouver les racines entières qui satisfont cette équation.

*Ce devoir s'inspire de [cet article](https://habr.com/post/128704/).*

Conseils :

1. Vous pouvez considérer que les racines appartiennent à l'intervalle [0;30]
1. Comme gène, envisagez d'utiliser la liste des valeurs des racines

Utilisez [Diophantine.ipynb](Diophantine.ipynb) comme point de départ.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->