# Modélisation du langage

Les plongements sémantiques, tels que Word2Vec et GloVe, constituent en fait une première étape vers la **modélisation du langage** : créer des modèles qui, d’une manière ou d’une autre, *comprennent* (ou *représentent*) la nature de la langue.

## [Quiz préliminaire](https://ff-quizzes.netlify.app/en/ai/quiz/29)

L’idée principale de la modélisation du langage consiste à entraîner les modèles sur des jeux de données non étiquetés, de manière non supervisée. C’est important, car nous disposons d’énormes quantités de texte non étiqueté, tandis que la quantité de texte étiqueté sera toujours limitée par les efforts que nous pouvons consacrer à l’annotation. Le plus souvent, nous pouvons créer des modèles de langage capables de **prédire les mots manquants** dans le texte, car il est facile de masquer un mot aléatoire dans un texte et de l’utiliser comme échantillon d’entraînement.

## Entraînement des plongements

Dans nos exemples précédents, nous avons utilisé des plongements sémantiques préentraînés, mais il est intéressant de voir comment ces plongements peuvent être entraînés. Plusieurs approches sont possibles :

* **N-gramme** modélisation du langage, où l’on prédit un jeton en examinant les N jetons précédents (N-gramme)
* **Sac de mots continu** (CBoW), où l’on prédit le jeton central $W_0$ dans une séquence de jetons $W_{-N}$, ..., $W_N$.
* **Skip-gramme**, où l’on prédit un ensemble de jetons voisins {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} à partir du jeton central $W_0$.

![image tirée d’un article sur la conversion des mots en vecteurs](../../../../../translated_images/fr/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Image tirée de [cet article](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Notebooks d’exemple : entraînement d’un modèle CBoW

Poursuivez votre apprentissage dans les notebooks suivants :

* [Entraîner Word2Vec avec CBoW et TensorFlow](CBoW-TF.ipynb)
* [Entraîner Word2Vec avec CBoW et PyTorch](CBoW-PyTorch.ipynb)

## Entraîner Word2Vec et FastText avec Gensim

Après avoir écrit vous-même une boucle d’entraînement, essayez une bibliothèque qui s’en charge à votre place. [Entraîner Word2Vec et FastText avec Gensim](Embeddings-Gensim.ipynb), initialement proposé par @pravin-python, entraîne des plongements CBoW, skip-gramme et FastText sur AG News. Il explore des mots similaires, visualise les vecteurs, les enregistre et les recharge, puis compare les plongements figés et affinés dans un classificateur d’actualités.

Utilisez Python 3.11 ou 3.12 avec Gensim 4.4.0. Installez les [dépendances](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) de ce notebook dans un environnement séparé ; le fichier utilise NumPy 1.26.4 et SciPy 1.17.1 conjointement. Les exécutions complètes sur CPU dans Docker sous Linux, le 2026-12-12, ont pris 143 secondes avec Python 3.11.18 et 151 secondes avec Python 3.12.16, avec une limite de quatre processeurs et les paramètres de données et d’entraînement par défaut. Il s’agit de mesures, et non de durées limites ; d’autres machines peuvent prendre plus de temps. Le notebook explique comment il gère les articles ne contenant aucun mot connu.

## Conclusion

Dans la leçon précédente, nous avons vu que les plongements de mots fonctionnent comme par magie! Nous savons maintenant que l’entraînement des plongements de mots n’est pas une tâche très complexe et que nous devrions pouvoir entraîner nos propres plongements de mots pour des textes spécifiques à un domaine, si nécessaire. 

## [Quiz de fin de leçon](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Révision et étude autonome

* [Tutoriel officiel de PyTorch sur la modélisation du langage](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Tutoriel officiel de TensorFlow sur l’entraînement d’un modèle Word2Vec](https://www.TensorFlow.org/tutorials/text/word2vec).
* Consultez la [documentation de Gensim sur Word2Vec](https://radimrehurek.com/gensim/models/word2vec.html) pour connaître les paramètres d’entraînement de la bibliothèque.

## 🚀 [Devoir : entraîner un modèle Skip-Gram](lab/README.md)

Dans le laboratoire, nous vous mettons au défi de modifier le code de cette leçon afin d’entraîner un modèle skip-gramme plutôt qu’un modèle CBoW. [Lire les détails](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->