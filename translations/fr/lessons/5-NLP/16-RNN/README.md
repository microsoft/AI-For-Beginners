# Réseaux neuronaux récurrents

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ai/quiz/31)

Dans les sections précédentes, nous avons utilisé des représentations sémantiques riches du texte et un classificateur linéaire simple appliqué aux plongements. Cette architecture capture le sens global des mots d'une phrase, mais ne tient pas compte de l' **ordre** des mots, car l'opération d'agrégation appliquée aux plongements a supprimé cette information du texte d'origine. Comme ces modèles sont incapables de modéliser l'ordre des mots, ils ne peuvent pas résoudre des tâches plus complexes ou ambiguës, comme la génération de texte ou la réponse à des questions.

Pour saisir le sens d'une séquence de texte, nous devons utiliser une autre architecture de réseau neuronal, appelée **réseau neuronal récurrent**, ou RNN. Dans un RNN, nous faisons passer notre phrase dans le réseau symbole par symbole, et le réseau produit un certain **état**, que nous transmettons ensuite de nouveau au réseau avec le symbole suivant.

![RNN](../../../../../translated_images/fr/rnn.27f5c29c53d727b5.webp)

> Image de l'auteur

Étant donnée la séquence d'entrée de jetons X<sub>0</sub>,...,X<sub>n</sub>, le RNN crée une séquence de blocs de réseau neuronal et entraîne cette séquence de bout en bout par rétropropagation. Chaque bloc du réseau reçoit une paire (X<sub>i</sub>,S<sub>i</sub>) en entrée et produit S<sub>i+1</sub> en résultat. L'état final S<sub>n</sub> ou (la sortie Y<sub>n</sub>) est transmis à un classificateur linéaire qui produit le résultat. Tous les blocs du réseau partagent les mêmes poids et sont entraînés de bout en bout en une seule passe de rétropropagation.

Comme les vecteurs d'état S<sub>0</sub>,...,S<sub>n</sub> sont propagés dans le réseau, celui-ci est capable d'apprendre les dépendances séquentielles entre les mots. Par exemple, lorsque le mot *pas* apparaît quelque part dans la séquence, le réseau peut apprendre à nier certains éléments du vecteur d'état, ce qui produit une négation.

> ✅ Comme les poids de tous les blocs RNN de l'image ci-dessus sont partagés, on peut représenter la même image par un seul bloc (à droite) avec une boucle de rétroaction récurrente, qui renvoie l'état de sortie du réseau à son entrée.

## Anatomie d'une cellule RNN

Voyons comment est organisée une simple cellule RNN. Elle accepte l'état précédent S<sub>i-1</sub> et le symbole actuel X<sub>i</sub> en entrée, et doit produire l'état de sortie S<sub>i</sub> (et, parfois, une autre sortie Y nous intéresse également<sub>i</sub>, comme dans le cas des réseaux génératifs).

Une simple cellule RNN contient deux matrices de poids : l'une transforme un symbole d'entrée (appelons-la W), et l'autre transforme un état d'entrée (H). Dans ce cas, la sortie du réseau est calculée comme suit : &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), où &sigma; est la fonction d'activation et b est un biais supplémentaire.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/fr/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Image de l'auteur

Dans de nombreux cas, les jetons d'entrée passent par la couche d'incorporation avant d'entrer dans le RNN, afin de réduire la dimensionnalité. Dans ce cas, si la dimension des vecteurs d'entrée est *emb_size*, et celle du vecteur d'état est *hid_size* - la taille de W est *emb_size*&times;*hid_size*, et celle de H est *hid_size*&times;*hid_size*.

## Mémoire à court et long terme (LSTM)

L'un des principaux problèmes des RNN classiques est le problème dit des **gradients évanescents** . Comme les RNN sont entraînés de bout en bout en une seule passe de rétropropagation, ils ont du mal à propager l'erreur jusqu'aux premières couches du réseau, qui ne peut donc pas apprendre les relations entre des jetons éloignés. L'une des façons d'éviter ce problème consiste à introduire une **gestion explicite de l'état** à l'aide de ce que l'on appelle des **portes**. Il existe deux architectures bien connues de ce type : **la mémoire à court et long terme** (LSTM) et l' **unité à portes récurrentes** (GRU).

![Image montrant un exemple de cellule de mémoire à court et long terme](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Source de l'image à déterminer

Le réseau LSTM est organisé de manière similaire au RNN, mais deux états sont transmis d'une couche à l'autre : l'état proprement dit C et le vecteur caché H. Dans chaque unité, le vecteur caché H<sub>i</sub> est concaténé à l'entrée X<sub>i</sub>, et ensemble, ils contrôlent ce qui arrive à l'état C au moyen de **portes**. Chaque porte est un réseau neuronal doté d'une fonction d'activation sigmoïde, dont la sortie (est comprise dans l'intervalle [0,1]), et que l'on peut considérer comme un masque bit à bit lorsqu'elle est multipliée par le vecteur d'état. Les portes suivantes apparaissent (de gauche à droite dans l'image ci-dessus):

* La **porte d'oubli** prend un vecteur caché et détermine quels éléments du vecteur C doivent être oubliés et lesquels doivent être conservés.
* La **porte d'entrée** prend certaines informations des vecteurs d'entrée et caché et les insère dans l'état.
* La **porte de sortie** transforme l'état au moyen d'une couche linéaire avec une activation *tanh* , puis sélectionne certains de ses éléments à l'aide d'un vecteur caché H<sub>i</sub> pour produire un nouvel état C<sub>i+1</sub>.

On peut considérer les éléments de l'état C comme des indicateurs que l'on peut activer ou désactiver. Par exemple, lorsque nous rencontrons un prénom *Alice* dans la séquence, nous pouvons supposer qu'il désigne un personnage féminin et activer dans l'état l'indicateur signalant la présence d'un nom féminin dans la phrase. Lorsque nous rencontrons ensuite des expressions comme *et Tom*, nous activons l'indicateur signalant la présence d'un nom pluriel. Ainsi, en manipulant l'état, nous pouvons théoriquement garder une trace des propriétés grammaticales des parties de la phrase.

> ✅ Pour comprendre le fonctionnement interne des LSTM, cet excellent article est une excellente ressource : [Comprendre les réseaux LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) de Christopher Olah.

## RNN bidirectionnels et multicouches

Nous avons parlé des réseaux récurrents qui fonctionnent dans une seule direction, du début à la fin d'une séquence. Cela semble naturel, car cela ressemble à la manière dont nous lisons et écoutons la parole. Toutefois, comme dans de nombreux cas pratiques nous pouvons accéder aux éléments de la séquence d'entrée dans n'importe quel ordre, il peut être judicieux d'effectuer les calculs récurrents dans les deux sens. Ces réseaux sont dits **bidirectionnels** RNN. Avec un réseau bidirectionnel, il faut deux vecteurs d'état caché, un pour chaque direction.

Un réseau récurrent, unidirectionnel ou bidirectionnel, capture certains motifs au sein d'une séquence et peut les stocker dans un vecteur d'état ou les transmettre en sortie. Comme pour les réseaux convolutifs, nous pouvons ajouter une autre couche récurrente au-dessus de la première afin de capturer des motifs de niveau supérieur et de les construire à partir des motifs de bas niveau extraits par la première couche. Cela nous amène à la notion de **RNN multicouche** composé de deux réseaux récurrents ou plus, où la sortie de la couche précédente est transmise à la couche suivante en entrée.

![Image montrant un RNN LSTM multicouche](../../../../../translated_images/fr/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Image tirée de [cet excellent article](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) de Fernando López*

## ✍️ Exercices : plongements

Poursuivez votre apprentissage dans les notebooks suivants :

* [RNN avec PyTorch](RNNPyTorch.ipynb)
* [RNN avec TensorFlow](RNNTF.ipynb)

## Conclusion

Dans cette unité, nous avons vu que les RNN peuvent servir à classifier des séquences, mais qu'ils peuvent en réalité accomplir bien d'autres tâches, comme la génération de texte, la traduction automatique et bien plus encore. Nous étudierons ces tâches dans la prochaine unité.

## 🚀 Défi

Lisez quelques articles sur les LSTM et réfléchissez à leurs applications :

- [Mémoire à court et long terme en grille](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Montrer, prêter attention et raconter : légender des images par réseau neuronal
Génération avec attention visuelle](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Révision et étude personnelle

- [Comprendre les réseaux LSTM](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) de Christopher Olah.

## [Devoir : notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->