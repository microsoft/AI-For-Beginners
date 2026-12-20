# Reconnaissance d’entités nommées

Jusqu’à présent, nous nous sommes surtout concentrés sur une tâche de TAL : la classification. Cependant, il existe aussi d’autres tâches de TAL réalisables à l’aide de réseaux neuronaux. L’une d’elles est la **[reconnaissance d’entités nommées](https://wikipedia.org/wiki/Named-entity_recognition)** (REN), qui consiste à reconnaître des entités spécifiques dans un texte, telles que des lieux, des noms de personnes, des intervalles de date et d’heure, des formules chimiques, etc.

## [Quiz avant le cours](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Exemple d’utilisation de la REN

Supposons que vous souhaitiez développer un chatbot en langage naturel, semblable à un assistant vocal comme Amazon Alexa. Le fonctionnement des chatbots intelligents consiste à *comprendre* ce que veut l’utilisateur en classifiant la phrase saisie. Le résultat de cette classification est ce qu’on appelle une **intention**, qui détermine ce que le chatbot doit faire.

<img alt="Bot NER" src="../../../../../translated_images/fr/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Image de l’auteur

Cependant, l’utilisateur peut inclure des paramètres dans sa phrase. Par exemple, lorsqu’elle demande la météo, elle peut préciser un lieu ou une date. Un bot doit pouvoir comprendre ces entités et renseigner les paramètres correspondants avant d’effectuer l’action. C’est précisément là qu’intervient la REN.

> ✅ Un autre exemple serait [l’analyse d’articles scientifiques médicaux](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). L’une des principales choses à rechercher est la présence de termes médicaux spécifiques, comme des maladies et des substances médicales. Un petit nombre de maladies peuvent probablement être extraites par recherche de sous-chaînes, mais les entités plus complexes, comme les composés chimiques et les noms de médicaments, nécessitent une approche plus élaborée.

## La REN comme classification de tokens

Les modèles de REN sont essentiellement des **modèles de classification de tokens**, car, pour chacun des tokens d’entrée, nous devons déterminer s’il appartient ou non à une entité et, le cas échéant, à quelle classe d’entité.

Considérons le titre d’article suivant :

**Régurgitation de la valve tricuspide** et **carbonate de lithium** **toxicité** chez un nouveau-né.

Les entités sont ici :

* La régurgitation de la valve tricuspide est une maladie (`DIS`)
* Le carbonate de lithium est une substance chimique (`CHEM`)
* La toxicité est également une maladie (`DIS`)

Remarquez qu’une entité peut s’étendre sur plusieurs tokens. Et, comme dans ce cas, il faut distinguer deux entités consécutives. Il est donc courant d’utiliser deux classes pour chaque entité : l’une indiquant le premier token de l’entité (on utilise souvent le `B-` préfixe pour désigner le **d**ébut), et l’autre la continuation d’une entité (`I-`, pour les **i**ntérieurs). On utilise également `O` comme classe pour représenter tous les **a**utres tokens. Ce balisage des tokens s’appelle le [balisage BIO](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (ou IOB). Une fois balisé, notre titre ressemblera à ceci :

Token | Étiquette
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### Lire et écrire les étiquettes BIO

Le `B-` préfixe nous permet de séparer deux entités du même type situées côte à côte, car une nouvelle `B-` étiquette commence toujours une nouvelle entité. Prenons un exemple général avec des entités de personne (`PER`), d’organisation (`ORG`) et de lieu (`LOC`) :

Token | Étiquette | Commentaire
------|-----|--------
Angela | B-PER | une nouvelle entité de personne commence ici
Merkel | I-PER | ...et continue
visited | O | ne fait partie d’aucune entité
the | O |
United | B-ORG | une nouvelle organisation commence ici
Nations | I-ORG | ...et continue
in | O |
New | B-LOC | un nouveau lieu commence ici
York | I-LOC | ...et continue
. | O |

Pour retrouver les entités à partir des étiquettes, il suffit de parcourir la séquence : commencer une nouvelle entité à chaque `B-X`, la prolonger à chaque `I-X` du même type, et la terminer à `O` (ou au début de l’entité suivante). Un modèle peut produire une étiquette orpheline `I-X`: une étiquette intérieure sans entité précédente de ce type. Comme dans l’évaluation par défaut de `seqeval`, nous la traitons comme le début d’une nouvelle entité, y compris lorsque le type d’entité change :

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

L’appel avec le tableau ci-dessus renvoie `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

Pour `["met", "Angela", "Merkel", "."]` avec les étiquettes `O I-PER I-PER O`, le décodeur renvoie `[("PER", "Angela Merkel")]`. Comparé aux étiquettes de référence, `O B-PER I-PER O`, `seqeval` donne un F1 = 1.0 : l’entité renvoyée et l’entité évaluée concordent. Si `I-ORG` suit `I-PER`, cela commence une organisation au lieu de prolonger la personne.

Le schéma décrit ci-dessus est parfois appelé IOB2. Vous pouvez aussi rencontrer *IOB1* (où `B-` n’est utilisé que pour séparer deux entités adjacentes du même type) et *BIOES* (qui ajoute `E-` pour la **f**in d’une entité et `S-` pour les entités **à un seul**token). Les principes sont les mêmes ; veillez simplement à utiliser un seul schéma de manière cohérente pour l’entraînement et l’évaluation.

Comme nous devons établir une correspondance biunivoque entre les tokens et les classes, nous pouvons entraîner un modèle de réseau neuronal **many-to-many** à partir de cette illustration :

![Image montrant des architectures courantes de réseaux neuronaux récurrents.](../../../../../translated_images/fr/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Image tirée de [cet article de blog](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) de [Andrej Karpathy](http://karpathy.github.io/). Les modèles de classification de tokens pour la REN correspondent à l’architecture tout à droite de cette illustration.*

## Entraîner des modèles de REN

Puisqu’un modèle de REN est essentiellement un modèle de classification de tokens, nous pouvons utiliser les RNN que nous connaissons déjà pour cette tâche. Dans ce cas, chaque bloc du réseau récurrent renvoie un ID d’étiquette. Le [notebook TensorFlow](NER-TF.ipynb) montre comment entraîner un LSTM pour la classification de tokens.

### Ajustement fin d’un transformeur pré-entraîné

Les LSTM constituent un bon point de départ, mais en pratique, la plupart des systèmes modernes de REN ajustent finement un transformeur pré-entraîné tel que [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (voir les [leçons précédentes](../18-Transformers/README.md)). Le modèle pré-entraîné « connaît » déjà bien la langue ; un jeu de données annoté relativement petit et une quantité modeste d’entraînement suffisent donc. Voici la marche à suivre :

1. Prenez un modèle pré-entraîné et ajoutez une petite couche de classification au-dessus de **chaque** vecteur de sortie du token (dans la bibliothèque [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) : il s’agit de `AutoModelForTokenClassification`). Le nombre de classes de sortie est `2 * (number of entity types) + 1`: une classe `B-` et une classe `I-` pour chaque type d’entité, plus `O`.
2. Convertissez votre jeu de données en mots accompagnés d’étiquettes BIO, puis tokenisez-le avec le tokenizer du modèle pré-entraîné (nous y reviendrons dans la section suivante).
3. Entraînez le modèle avec la perte d’entropie croisée habituelle, calculée pour chaque token, et un faible taux d’apprentissage (de l’ordre de `2e-5` à `5e-5`) pendant quelques époques.
4. Évaluez le modèle à l’aide de métriques au niveau des entités (voir ci-dessous) sur un jeu de données réservé, puis exécutez-le sur vos propres phrases.

### Tokens sous-mots et alignement des étiquettes

Il y a une difficulté pratique. Les modèles Transformer ne traitent pas des mots entiers, mais des **tokens sous-mots**: un mot rare est découpé en plusieurs morceaux, et des tokens spéciaux tels que `[CLS]` et `[SEP]` sont ajoutés à la phrase. Le nombre de tokens ne correspond donc plus au nombre d’étiquettes au niveau des mots! Par exemple, un tokenizer BERT généraliste découpe le mot `Tricuspid` en `Tri`, `##cus` et le `##pid` (préfixe `##` indique la continuation d’un mot), nous devons donc décider quoi faire de l’étiquette unique `B-DIS` associée à ce mot.

Le tokenizer nous aide : il peut indiquer de quel mot d’origine provient chaque token (`word_ids()` dans les tokenizers Hugging Face). La stratégie la plus courante consiste à :

* attribuer l’étiquette du mot au **premier** token sous-mot ;
* attribuer la valeur spéciale `-100` à tous les autres tokens ((tokens spéciaux et morceaux de continuation)). C’est la valeur que la perte d’entropie croisée de PyTorch ignore par défaut ; ces positions ne contribuent donc pas à la perte d’entraînement et sont ignorées lors de l’évaluation.

Token | Mot | Étiquette utilisée pour l’entraînement
------|------|------------------------
[CLS] | *(spécial)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(spécial)* | -100

Une autre option consiste à étiqueter tous les morceaux du mot, en remplaçant `B-DIS` par `I-DIS` pour les morceaux de continuation. Quelle que soit l’option choisie, au moment de la prédiction, on lit l’étiquette du premier token sous-mot comme étiquette du mot entier. Le [notebook d’exemple](NER-PyTorch.ipynb) montre comment mettre en œuvre cet alignement en pratique.

## Évaluer les modèles de REN

Comment savoir si un modèle de REN est performant ? La première idée consiste à mesurer la **précision au niveau des tokens**: c’est-à-dire le pourcentage de tokens portant la bonne étiquette. Malheureusement, ce chiffre est très trompeur, car dans la plupart des textes, la grande majorité des tokens sont `O` (dans le jeu de données CoNLL-2003 très utilisé, cette proportion dépasse 80 %). Un « modèle » qui renvoie toujours `O` obtiendrait une grande précision sans détecter une seule entité!

Ce qui nous importe vraiment, c’est de savoir si nous avons trouvé des **entités**. Lors de l’ **évaluation au niveau des entités** , une entité prédite n’est considérée comme correcte que si ses deux limites *et* son type correspondent exactement à une entité (de référence) . On peut alors compter :

* **Vrais positifs (VP)**: entités prédites qui correspondent exactement à une entité de référence ;
* **Faux positifs (FP)**: entités prédites qui ne correspondent à aucune entité de référence ;
* **Faux négatifs (FN)**: entités de référence que le modèle n’a pas détectées.

À partir de ces valeurs, nous calculons la **précision** = VP / (VP + FP) (c’est-à-dire la proportion des entités détectées qui sont correctes), **rappel** = VP / (VP + FN) (c’est-à-dire la proportion des entités réelles qui ont été détectées), ainsi que le **F1**, , leur moyenne harmonique : 2 × * précision * × rappel / (précision + rappel).

Voyons comment cela fonctionne sur une courte phrase :

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Référence | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Prédiction | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Le modèle obtient la bonne étiquette pour 7 tokens sur 9 (précision de 78 % au niveau des tokens). Les entités de référence sont `Barack Obama` (PER), `Honolulu` (LOC) et `Hawaii` (LOC). Le modèle a détecté `Obama` (PER), `Honolulu` et `Hawaii`. Seules les deux dernières correspondent exactement ; VP = 2, FP = 1 (`Obama`, limite incorrecte), FN = 1 (`Barack Obama`), et précision = rappel = F1 = 2/3 ≈ 0,67. Une limite légèrement incorrecte compte comme un échec complet, ce qui explique pourquoi les scores au niveau des entités sont généralement inférieurs à la précision au niveau des tokens — et beaucoup plus honnêtes.

Vous n’avez pas besoin de l’implémenter vous-même : la bibliothèque [`seqeval`](https://github.com/chakki-works/seqeval) calcule la précision, le rappel et le F1 au niveau des entités à partir de listes d’étiquettes BIO, par type d’entité et globalement :

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Si vous avez plusieurs types d’entités, vous pouvez calculer la moyenne des scores par type de différentes manières (*la moyenne micro* compte toutes les entités ensemble ; la *moyenne macro* accorde le même poids à chaque type). Laquelle choisiriez-vous si un type d’entité rare est particulièrement important pour votre application ?

## ✍️ Notebooks d’exemple : REN

Poursuivez votre apprentissage avec les notebooks suivants :

* [REN avec TensorFlow](NER-TF.ipynb)
* [NER avec PyTorch et Transformers](NER-PyTorch.ipynb) - réglage fin d’un petit transformeur préentraîné (DistilBERT) sur un sous-ensemble de CoNLL-2003

Pour le notebook PyTorch, utilisez Python 3.11 ou 3.12 dans un environnement distinct de ceux des leçons TensorFlow. Depuis ce dossier, créez un environnement avec `python -m venv .venv` (vérifiez `python --version` d’abord). Installez les paquets de la leçon à l’aide de la commande correspondant à votre système d’exploitation :

| Système d’exploitation | Commande d’installation |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS ou Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Ouvrez le notebook dans VS Code ou dans votre installation Jupyter existante et sélectionnez le noyau de cet `.venv` environnement. Conservez le dossier de travail du notebook dans le dossier de cette leçon. La première cellule du notebook exécute aussi `%pip install -r requirements.txt`; aucune installation cachée ou sans version épinglée n’est effectuée. Un accès à Internet est nécessaire pour télécharger les paquets, le jeu de données et les modèles lors de la première utilisation. L’expérience par défaut utilise 2 000 phrases d’entraînement pendant 3 époques et 500 phrases pour chacun des ensembles de validation et de test.

Cette leçon épingle NumPy 2 et PyArrow ensemble, car les versions actuelles de PyArrow nécessitent NumPy 2. N’installez pas cette pile dans l’environnement Gensim du cours, qui nécessite NumPy 1.

**EXÉCUTION COMPLÈTE, 2026-12-12:** les 17 cellules de code ont été exécutées avec les paramètres par défaut dans Docker Linux sur un processeur, avec Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 et PyArrow 26.0.1. L’exécution du notebook a pris 630,29 secondes (environ 10,5 minutes); avec deux threads de calcul et une limite de quatre processeurs pour le conteneur. Précision des entités sur l’ensemble de validation/rappel/score F1 : 0,860/0.868/0,864 ; le score F1 des entités sur l’ensemble de test était de 0,829. La précision des tokens sur l’ensemble de validation était de 97,7 %, contre 83,6 % en prédisant toujours `O`. Il s’agit des résultats d’une seule exécution avec une graine fixée, et non de scores garantis ou d’un benchmark matériel. L’exemple de phrase personnalisée a tout de même classé à tort `Eiffel Tower` comme une organisation.

Depuis la racine du dépôt, exécutez les tests de régression du décodeur avec `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXÉCUTION COMPLÈTE:** les quatre tests ont réussi dans le même environnement, en vérifiant à la fois l’extrait de code de cette leçon et le notebook par rapport à `seqeval`. Pour répéter l’exécution complète du notebook et obtenir une copie exécutée ainsi qu’un rapport JSON, utilisez le [banc d’essai pour notebooks](../../../etc/notebook-tests/README.md); ses dépendances d’exécution sont distinctes des exigences de cette leçon. L’entraînement natif sous Windows ou macOS et l’entraînement sur GPU n’ont **PAS ÉTÉ EXÉCUTÉS**: cette vérification a été réalisée uniquement sur un processeur dans Docker Linux. Le notebook TensorFlow et les variantes facultatives du défi n’ont pas été modifiés ni réexécutés.

**Vérification du modèle à poids ouverts, 2026-12-12.** Le modèle et le tokenizer se chargent tous deux `distilbert/distilbert-base-cased` à la révision `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`La [fiche du modèle épinglée par l’éditeur](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) et la [documentation actuelle de Transformers](https://huggingface.co/docs/transformers/model_doc/distilbert) décrivent la prise en charge de la classification de tokens. L’éditeur ne fournit aucune date d’obsolescence ou de retrait ; les dates du cycle de vie et la disponibilité pendant six mois sont donc **NON VÉRIFIÉES**. Il s’agit d’un exercice local, et non d’une approbation du cycle de vie d’un modèle hébergé. Le jeu de données est également épinglé à la révision `3a0c0677d3177b6122fceed3239dda7a5de6a514`; consultez sa [fiche descriptive et sa licence](https://huggingface.co/datasets/tomaarsen/conll2003) avant tout autre usage.

> **Jeu de données.** `NER-TF.ipynb` provient du jeu de données Kaggle [Corpus annoté pour la reconnaissance d’entités nommées](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Le fichier `ner_dataset.csv` ne se trouve pas dans ce dépôt : téléchargez-le depuis Kaggle et placez-le à côté du notebook avant de l’exécuter.

## Conclusion

Un modèle NER est un **modèle de classification de tokens**, ce qui signifie qu’il peut être utilisé pour effectuer une classification de tokens. Il s’agit d’une tâche très courante en TAL, qui permet de reconnaître dans un texte des entités précises, notamment des lieux, des noms, des dates, etc.

## 🚀 Défi

Réalisez le devoir indiqué ci-dessous pour entraîner un modèle de reconnaissance d’entités nommées pour les termes médicaux, puis testez-le sur un autre jeu de données.

## [Quiz après le cours](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Révision et étude personnelle

Lisez l’article de blog [L’efficacité déraisonnable des réseaux de neurones récurrents](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) et suivez la section Lectures complémentaires de cet article pour approfondir vos connaissances.

## [Devoir](lab/README.md)

Dans le devoir de cette leçon, vous devrez entraîner un modèle de reconnaissance d’entités médicales. Vous pouvez commencer par entraîner un modèle LSTM comme décrit dans cette leçon, puis passer au modèle transformeur BERT. Lisez [les instructions](lab/README.md) pour connaître tous les détails.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->