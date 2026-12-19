# Plongements

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Lors de l'entraînement de classificateurs basés sur BoW ou TF/IDF, nous travaillions avec des vecteurs sac-de-mots de grande dimension, de longueur `vocab_size`, et nous convertissions explicitement des vecteurs de représentation positionnelle de faible dimension en représentations one-hot éparses. Cette représentation one-hot n'est toutefois pas économe en mémoire. De plus, chaque mot est traité indépendamment des autres : les vecteurs encodés en one-hot n'expriment donc aucune similarité sémantique entre les mots.

L'idée des **plongements** est de représenter les mots par des vecteurs denses de plus faible dimension, qui reflètent en quelque sorte leur sens sémantique. Nous verrons plus tard comment créer des plongements de mots pertinents ; pour l'instant, considérons simplement les plongements comme un moyen de réduire la dimension d'un vecteur de mot.

La couche de plongement prend donc un mot en entrée et produit un vecteur de sortie de dimension spécifiée `embedding_size`. En un sens, elle ressemble beaucoup à une couche `Linear` , mais au lieu de prendre un vecteur encodé en one-hot, elle peut prendre un numéro de mot en entrée, ce qui nous évite de créer de grands vecteurs encodés en one-hot.

En utilisant une couche de plongement comme première couche de notre réseau de classification, nous pouvons passer d'un sac de mots à un modèle de **sac de plongements** , dans lequel nous convertissons d'abord chaque mot de notre texte en son plongement correspondant, puis calculons une fonction d'agrégation sur tous ces plongements, telle qu'une somme `sum`, `average` ou une moyenne `max`.  

![Image montrant un classificateur à plongements pour une séquence de cinq mots.](../../../../../translated_images/fr/embedding-classifier-example.b77f021a7ee67eee.webp)

> Image de l'auteur

## ✍️ Exercices : plongements

Poursuivez votre apprentissage dans les notebooks suivants :
* [Plongements avec PyTorch](EmbeddingsPyTorch.ipynb)
* [Plongements avec TensorFlow](EmbeddingsTF.ipynb)

## Plongements sémantiques : Word2Vec

La couche de plongement apprend à associer des mots à des représentations vectorielles, mais cette représentation n'a pas nécessairement beaucoup de sens sémantique. Il serait utile d'apprendre une représentation vectorielle telle que les mots similaires ou synonymes correspondent à des vecteurs proches les uns des autres selon une certaine distance vectorielle (par exemple, la distance euclidienne).

Pour cela, nous devons préentraîner notre modèle de plongement sur un vaste corpus de textes, d'une manière spécifique. Une méthode d'entraînement des plongements sémantiques s'appelle [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Elle repose sur deux architectures principales utilisées pour produire une représentation distribuée des mots :

 - **Sac de mots continu** (CBoW) — dans cette architecture, nous entraînons le modèle à prédire un mot à partir du contexte qui l'entoure. Étant donné le n-gramme $(W_{-2},W_{-1},W_0,W_1,W_2)$, l'objectif du modèle est de prédire $W_0$ à partir de $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** inverse la tâche CBoW : il utilise le mot courant pour prédire les mots qui l'entourent.

CBoW est plus rapide, tandis que Skip-gram est plus lent, mais représente mieux les mots peu fréquents.

![Image montrant les algorithmes CBoW et Skip-gram qui convertissent des mots en vecteurs.](../../../../../translated_images/fr/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Image tirée de [cet article](https://arxiv.org/pdf/1301.3781.pdf)

Les plongements préentraînés de Word2Vec (ainsi que d'autres modèles similaires, comme GloVe) peuvent également remplacer la couche de plongement dans les réseaux neuronaux. Nous devons toutefois tenir compte des vocabulaires, car le vocabulaire utilisé pour préentraîner Word2Vec/GloVe est susceptible de différer du vocabulaire de notre corpus de textes. Consultez les notebooks ci-dessus pour voir comment résoudre ce problème.

## Plongements contextuels

Une limite importante des représentations traditionnelles de plongements préentraînés, comme Word2Vec, est la désambiguïsation du sens des mots. Les plongements préentraînés peuvent saisir une partie du sens des mots en contexte, mais tous les sens possibles d'un mot sont encodés dans le même plongement. Cela peut poser problème dans les modèles en aval, car de nombreux mots, comme « play », ont des sens différents selon le contexte dans lequel ils sont utilisés.

Par exemple, le mot « play » a un sens assez différent dans ces deux phrases :

- Je suis allé voir une **pièce** au théâtre.
- John veut **jouer** avec ses amis.

Les plongements préentraînés ci-dessus représentent ces deux sens du mot « play » par le même plongement. Pour surmonter cette limite, nous devons créer des plongements à partir du **modèle de langue**, qui est entraîné sur un vaste corpus de textes et *sait* comment les mots peuvent s'assembler dans différents contextes. L'étude des plongements contextuels dépasse le cadre de ce tutoriel, mais nous y reviendrons lorsque nous aborderons les modèles de langue plus tard dans le cours.

## Conclusion

Dans cette leçon, vous avez découvert comment créer et utiliser des couches de plongement dans TensorFlow et PyTorch afin de mieux refléter le sens sémantique des mots.

## 🚀 Défi

Word2Vec a été utilisé dans des applications intéressantes, notamment pour générer des paroles de chansons et de la poésie. Consultez [cet article](https://www.politetype.com/blog/word2vec-color-poems) qui explique comment son auteur a utilisé Word2Vec pour générer de la poésie. Regardez également [cette vidéo de Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) pour découvrir une autre explication de cette technique. Essayez ensuite d'appliquer ces techniques à votre propre corpus de textes, éventuellement obtenu sur Kaggle.

## Complément facultatif : comparer les plongements sur votre propre ordinateur

Pour découvrir un modèle de plongement moderne à côté d'un simple sac de mots, essayez le laboratoire facultatif [Comparer les plongements avec un modèle local](../../X-Extras/X4-Embeddings/README.md) . Il exécute un petit modèle avec Foundry Local sur votre ordinateur, ne nécessite ni compte ni clé, et télécharge environ 495 Mo uniquement si vous y consentez. Rien d'autre dans le cours n'en dépend.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Révision et étude personnelle

Lisez cet article sur Word2Vec : [Estimation efficace des représentations vectorielles des mots dans l'espace](https://arxiv.org/pdf/1301.3781.pdf)

## [Devoir : notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->