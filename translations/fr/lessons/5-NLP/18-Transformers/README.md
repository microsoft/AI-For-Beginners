# Mécanismes d’attention et transformeurs

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ai/quiz/35)

L’un des problèmes les plus importants dans le domaine du TAL est **la traduction automatique**, une tâche essentielle à la base d’outils comme Google Traduction. Dans cette section, nous nous concentrerons sur la traduction automatique ou, plus généralement, sur toute tâche de *séquence à séquence* tâche (qui est également appelée **transduction de phrases**).

Avec les RNN, la séquence à séquence est mise en œuvre à l’aide de deux réseaux récurrents, dont le premier, l’ **encodeur**, compresse une séquence d’entrée en un état caché, tandis que l’autre réseau, le **décodeur**, déploie cet état caché pour produire un résultat traduit. Cette approche pose quelques problèmes :

* L’état final du réseau encodeur peine à mémoriser le début d’une phrase, ce qui entraîne une faible qualité du modèle pour les phrases longues
* Tous les mots d’une séquence ont la même incidence sur le résultat. En réalité, cependant, certains mots de la séquence d’entrée ont souvent plus d’incidence que d’autres sur les sorties séquentielles.

**Les mécanismes d’attention** permettent de pondérer l’incidence contextuelle de chaque vecteur d’entrée sur chaque prédiction de sortie du RNN. Pour ce faire, on crée des raccourcis entre les états intermédiaires du RNN d’entrée et ceux du RNN de sortie. Ainsi, lors de la génération du symbole de sortie y<sub>t</sub>, nous tenons compte de tous les états cachés d’entrée h<sub>i</sub>, auxquels sont attribués différents coefficients de pondération &alpha;<sub>t,i</sub>.

![Image représentant un modèle encodeur/décodeur avec une couche d’attention additive](../../../../../translated_images/fr/encoder-decoder-attention.7a726296894fb567.webp)

> Le modèle encodeur-décodeur avec mécanisme d’attention additive présenté dans [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf), cité dans [cet article de blogue](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

La matrice d’attention {&alpha;<sub>i,j</sub>} représenterait le degré auquel certains mots d’entrée contribuent à la génération d’un mot donné dans la séquence de sortie. Voici un exemple d’une telle matrice :

![Image montrant un alignement type obtenu par RNNsearch-50, tirée de Bahdanau - arviz.org](../../../../../translated_images/fr/bahdanau-fig3.09ba2d37f202a6af.webp)

> Figure tirée de [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (Fig.3)

Les mécanismes d’attention sont à l’origine d’une grande partie des résultats de pointe actuels ou presque en TAL. L’ajout de l’attention augmente toutefois considérablement le nombre de paramètres du modèle, ce qui a entraîné des problèmes de passage à l’échelle avec les RNN. Une contrainte majeure à la mise à l’échelle des RNN est que leur nature récurrente complique le traitement par lots et la parallélisation de l’entraînement. Dans un RNN, chaque élément d’une séquence doit être traité dans un ordre séquentiel, ce qui empêche de le paralléliser facilement.

![Un encodeur lit des caractères chinois tandis qu’un décodeur produit la phrase anglaise « Knowledge is power ».](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Figure tirée du [blog de Google](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

L’adoption des mécanismes d’attention, combinée à cette contrainte, a conduit à la création des modèles Transformer que nous connaissons et utilisons aujourd’hui, de BERT (2018) à la famille de grands modèles de langage GPT.

## Modèles Transformer

L’une des principales idées derrière les transformeurs est d’éviter la nature séquentielle des RNN et de créer un modèle dont l’entraînement peut être parallélisé. Pour ce faire, deux idées sont mises en œuvre :

* l’encodage positionnel
* utiliser le mécanisme d’auto-attention pour saisir des motifs plutôt que des RNN (ou des CNN) (c’est pourquoi l’article qui présente les transformeurs s’intitule *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Encodage positionnel/Plongements

L’idée de l’encodage positionnel est la suivante. 
1. Avec les RNN, la position relative des jetons est représentée par le nombre d’étapes et n’a donc pas besoin d’être représentée explicitement. 
2. Cependant, lorsque nous passons à l’attention, nous devons connaître les positions relatives des jetons dans une séquence. 
3. Pour obtenir un encodage positionnel, nous augmentons notre séquence de jetons en lui associant une séquence de positions des jetons (c’est-à-dire une séquence de nombres 0, 1, 2, ... ; la figure ci-dessous commence à compter à partir de 1, ce qui revient au même).
4. Nous combinons ensuite la position du jeton avec un vecteur de plongement du jeton. Pour transformer la position (entière) en vecteur, nous pouvons utiliser différentes approches :

* Un plongement entraînable, similaire au plongement des jetons. C’est l’approche que nous adoptons ici. Nous appliquons des couches de plongement aux jetons et à leurs positions, ce qui produit des vecteurs de plongement de mêmes dimensions, que nous additionnons ensuite.
* Une fonction d’encodage positionnel fixe, telle que proposée dans l’article original.

<img src="../../../../../translated_images/fr/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Image de l’auteur

Le résultat obtenu avec le plongement positionnel représente à la fois le jeton d’origine et sa position dans une séquence.

### Auto-attention à plusieurs têtes

Ensuite, nous devons saisir certains motifs dans notre séquence. Pour ce faire, les transformeurs utilisent un mécanisme d’ **auto-attention** qui consiste essentiellement à appliquer l’attention à une même séquence en entrée et en sortie. L’auto-attention nous permet de prendre en compte le **contexte** dans la phrase et de voir quels mots sont liés les uns aux autres. Par exemple, elle nous permet de déterminer quels mots sont désignés par des coréférences, comme *il*, et également de tenir compte du contexte :

![Dans « The animal didn't cross the street because it was too tired », l’attention portée à « it » est la plus forte sur « animal ». Lorsque « tired » est remplacé par « wide », elle est la plus forte sur « street ».](../../../../../translated_images/fr/CoreferenceResolution.861924d6d384a7d6.webp)

> Image tirée du [blog de Google](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

Dans les transformeurs, nous utilisons l’ **attention à plusieurs têtes** pour permettre au réseau de saisir plusieurs types de dépendances, par exemple les relations à long terme ou à court terme entre les mots, la coréférence ou d’autres types de relations, etc.

[Notebook TensorFlow](TransformersTF.ipynb) contient plus de détails sur la mise en œuvre des couches Transformer.

### Attention encodeur-décodeur

Dans les transformeurs, l’attention est utilisée à deux endroits :

* Pour saisir les motifs du texte d’entrée à l’aide de l’auto-attention
* Pour effectuer la traduction de séquence : il s’agit de la couche d’attention entre l’encodeur et le décodeur.

L’attention encodeur-décodeur est très similaire au mécanisme d’attention utilisé dans les RNN, décrit au début de cette section. Ce schéma animé explique le rôle de l’attention encodeur-décodeur.

![GIF animé montrant comment les évaluations sont effectuées dans les modèles Transformer.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Comme chaque position d’entrée est associée indépendamment à chaque position de sortie, les transformeurs se parallélisent mieux que les RNN, ce qui permet de créer des modèles de langage beaucoup plus grands et expressifs. Chaque tête d’attention peut apprendre différentes relations entre les mots, ce qui améliore les tâches de traitement automatique du langage naturel en aval.

## BERT

**BERT** (Représentations d’encodeur bidirectionnel issues de transformeurs) est un très grand réseau Transformer à plusieurs couches, avec 12 couches pour *BERT-base*, et 24 pour *BERT-large*. Le modèle est d’abord préentraîné sur un vaste corpus de données textuelles (Wikipédia + livres) au moyen d’un apprentissage non supervisé (consistant à prédire les mots masqués dans une phrase). Pendant le préentraînement, le modèle acquiert une compréhension approfondie de la langue, qui peut ensuite être exploitée avec d’autres jeux de données grâce à un ajustement fin. Ce processus est appelé **apprentissage par transfert**.

![BERT reçoit une phrase contenant un mot masqué et prédit ce mot à partir de la sortie à la position masquée.](../../../../../translated_images/fr/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Image [source](http://jalammar.github.io/illustrated-bert/)

## ✍️ Exercices : transformeurs

Poursuivez votre apprentissage dans les notebooks suivants :

* [Transformeurs avec PyTorch](TransformersPyTorch.ipynb)
* [Transformeurs avec TensorFlow](TransformersTF.ipynb)

## Conclusion

Dans cette leçon, vous avez découvert les transformeurs et les mécanismes d’attention, des outils essentiels de la boîte à outils du TAL. Il existe de nombreuses variantes d’architectures Transformer, notamment BERT, DistilBERT, BigBird, GPT et d’autres, qui peuvent être ajustées finement. Le package [HuggingFace](https://github.com/huggingface/) fournit un dépôt permettant d’entraîner bon nombre de ces architectures avec PyTorch. Transformers v5 ne prend plus en charge TensorFlow ; le [notebook TensorFlow](TransformersTF.ipynb) met donc en œuvre un bloc Transformer avec Keras et n’utilise pas les modèles Hugging Face.

## 🚀 Défi

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Révision et étude autonome

* [Article de blogue](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), qui explique l’article classique [Attention is all you need](https://arxiv.org/abs/1706.03762) sur les transformeurs.
* [Une série d’articles de blogue](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) sur les transformeurs, qui explique l’architecture en détail.

## [Devoir](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->