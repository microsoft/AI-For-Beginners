# Représenter le texte sous forme de tenseurs

## [Quiz préalable au cours](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Classification de texte

Dans toute la première partie de cette section, nous nous concentrerons sur la tâche de **classification de texte** . Nous utiliserons le [jeu de données AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) , qui contient des articles d’actualité comme celui-ci :

* Catégorie : Sci/Tech
* Titre : Une entreprise du Kentucky obtient une subvention pour étudier les peptides (AP)
* Corps : AP - Une entreprise fondée par un chercheur en chimie de l’Université de Louisville a obtenu une subvention pour développer…

Notre objectif sera de classer l’article dans l’une des catégories en fonction de son texte.

## Représentation du texte

Si nous voulons résoudre des tâches de traitement automatique du langage naturel (TALN) avec des réseaux neuronaux, nous avons besoin d’un moyen de représenter le texte sous forme de tenseurs. Les ordinateurs représentent déjà les caractères textuels sous forme de nombres associés aux polices affichées à l’écran, à l’aide d’encodages tels qu’ASCII ou UTF-8.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/fr/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Source de l’image](https://www.seobility.net/en/wiki/ASCII)

En tant qu’êtres humains, nous comprenons ce que chaque lettre **représente**, et comment tous les caractères s’assemblent pour former les mots d’une phrase. Cependant, les ordinateurs ne disposent pas eux-mêmes d’une telle compréhension, et un réseau neuronal doit apprendre le sens pendant l’entraînement.

Nous pouvons donc utiliser différentes approches pour représenter le texte :

* **Représentation au niveau des caractères**, où nous représentons le texte en traitant chaque caractère comme un nombre. Si notre corpus de texte contient *C* caractères différents, le mot *Hello* serait représenté par un tenseur de 5 ×*C* . Chaque lettre correspondrait à une colonne du tenseur dans un encodage one-hot.
* **Représentation au niveau des mots**, où nous créons un **vocabulaire** de tous les mots de notre texte, puis représentons les mots à l’aide d’un encodage one-hot. Cette approche est en quelque sorte meilleure, car chaque lettre prise individuellement n’a pas beaucoup de sens ; en utilisant des concepts sémantiques de niveau supérieur — les mots —, nous simplifions donc la tâche du réseau neuronal. Toutefois, compte tenu de la grande taille du dictionnaire, nous devons gérer des tenseurs creux de grande dimension.

Quelle que soit la représentation, nous devons d’abord convertir le texte en une séquence de **jetons**, , chacun étant un caractère, un mot ou parfois même une partie de mot. Ensuite, nous convertissons le jeton en nombre, généralement à l’aide d’un **vocabulaire**, , et ce nombre peut être transmis à un réseau neuronal au moyen d’un encodage one-hot.

## N-grammes

En langage naturel, le sens précis des mots ne peut être déterminé qu’en contexte. Par exemple, les expressions *réseau neuronal* et *réseau de pêche* ont des sens complètement différents. Pour en tenir compte, on peut notamment construire notre modèle à partir de paires de mots et considérer chaque paire comme un jeton distinct du vocabulaire. Ainsi, la phrase *J’aime partir à la pêche* sera représentée par la séquence de jetons suivante : *J’aime partir*, *partir à*, *à la*, *la pêche*. Le problème de cette approche est que la taille du dictionnaire augmente considérablement, et que des combinaisons comme *aller à la pêche* et *faire du shopping* sont représentées par des jetons différents, qui ne partagent aucune similarité sémantique malgré le même verbe.  

Dans certains cas, nous pouvons également envisager d’utiliser des tri-grammes — des combinaisons de trois mots. Cette approche est donc souvent appelée **n-grammes**. . Il est également judicieux d’utiliser des n-grammes avec une représentation au niveau des caractères ; dans ce cas, les n-grammes correspondront approximativement à différentes syllabes.

## Sac de mots et TF/IDF

Pour résoudre des tâches comme la classification de texte, nous devons pouvoir représenter le texte par un vecteur de taille fixe, que nous utiliserons comme entrée du classificateur dense final. L’une des façons les plus simples d’y parvenir consiste à combiner toutes les représentations individuelles des mots, par exemple en les additionnant. Si nous additionnons les encodages one-hot de chaque mot, nous obtenons un vecteur de fréquences indiquant combien de fois chaque mot apparaît dans le texte. Cette représentation du texte est appelée **sac de mots** (BoW).

<img src="../../../../../translated_images/fr/bow.3811869cff59368d.webp" width="90%"/>

> Image de l’auteur

Un BoW représente essentiellement les mots qui apparaissent dans un texte et leur fréquence, ce qui peut effectivement indiquer de quoi parle le texte. Par exemple, un article d’actualité politique contiendra probablement des mots comme *président* et *pays*, tandis qu’une publication scientifique contiendra des mots comme *collisionneur*, *découvert*, , entre autres. Ainsi, la fréquence des mots peut souvent bien indiquer le contenu d’un texte.

Le problème du BoW est que certains mots courants, comme *et*, *est*, etc., apparaissent dans la plupart des textes et sont les plus fréquents, masquant ainsi les mots qui sont vraiment importants. Nous pouvons réduire l’importance de ces mots en tenant compte de leur fréquence dans l’ensemble des documents. C’est le principe de l’approche TF-/IDF, présentée plus en détail dans les notebooks associés à cette leçon.

Cependant, aucune de ces approches ne permet de pleinement prendre en compte la **sémantique** du texte. Pour cela, nous avons besoin de modèles de réseaux neuronaux plus puissants, dont nous parlerons plus loin dans cette section.

## ✍️ Exercices : représentation du texte

Poursuivez votre apprentissage dans les notebooks suivants :

* [Représentation du texte avec PyTorch](TextRepresentationPyTorch.ipynb)
* [Représentation du texte avec TensorFlow](TextRepresentationTF.ipynb)

## Conclusion

Jusqu’à présent, nous avons étudié des techniques qui peuvent pondérer les différents mots selon leur fréquence. Elles ne permettent toutefois pas de représenter le sens ni l’ordre. Comme l’a dit le célèbre linguiste J. R. Firth en 1935 : « Le sens complet d’un mot dépend toujours du contexte, et aucune étude du sens indépendante du contexte ne peut être prise au sérieux. » Plus tard dans le cours, nous verrons comment capter les informations contextuelles d’un texte à l’aide de la modélisation du langage.

## 🚀 Défi

Essayez d’autres exercices avec le sac de mots et différents modèles de données. Cette [compétition sur Kaggle](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Révision et étude autonome

Entraînez-vous aux représentations vectorielles du texte et aux techniques de sac de mots sur [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Devoir : notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->