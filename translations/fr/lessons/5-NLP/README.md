# Traitement automatique du langage naturel

![Résumé des tâches de TALN sous forme de dessin](../../../../translated_images/fr/ai-nlp.b22dcb8ca4707cea.webp)

Dans cette section, nous allons nous concentrer sur l’utilisation des réseaux de neurones pour traiter les tâches liées au **traitement automatique du langage naturel (TALN)**. De nombreux problèmes de TALN pourraient être résolus par des ordinateurs :

* **Classification de texte** est un problème de classification typique portant sur des séquences de texte. Par exemple, on peut classer des e-mails comme spam ou non-spam, ou catégoriser des articles par thème : sport, affaires, politique, etc. De plus, lors du développement de robots conversationnels, nous devons souvent comprendre ce que l’utilisateur voulait dire — il s’agit alors de **classification d’intentions**. Souvent, la classification d’intentions implique de traiter de nombreuses catégories.
* **Analyse des sentiments** identifie le sentiment exprimé dans un texte. Il peut s’agir d’une tâche de classification (par exemple, positif ou négatif) ou d’une tâche de régression (qui prédit un score continu). Dans l’ **analyse des sentiments fondée sur les aspects** (ABSA), nous attribuons un sentiment à différents aspects, par exemple : *Dans ce restaurant, j’ai aimé la cuisine, mais l’ambiance était horrible*.
* **Reconnaissance d’entités nommées** (REN) désigne le problème consistant à extraire certaines entités d’un texte. Par exemple, nous pourrions vouloir comprendre que, dans la phrase *Je dois prendre l’avion pour Paris demain* le mot *demain* désigne une DATE, et que *Paris* est un LIEU.  
* **Extraction de mots-clés** est similaire à la reconnaissance d’entités nommées, mais nous devons extraire automatiquement les mots importants pour le sens de la phrase, sans entraînement préalable sur des types d’entités spécifiques.
* **Regroupement de textes** peut être utile lorsque nous voulons regrouper des phrases similaires, par exemple des demandes similaires dans des conversations avec le support technique.
* **Réponse aux questions** désigne la capacité d’un modèle à répondre à une question précise. Le modèle reçoit en entrée un passage de texte et une question, puis doit indiquer l’endroit du texte où se trouve la réponse à la question (ou, parfois, générer le texte de la réponse).
* **Génération de texte** est la capacité d’un modèle à générer du texte inédit. On peut la considérer comme une tâche de classification qui prédit la prochaine lettre/ou le prochain mot à partir d’une certaine *invite textuelle*. Les modèles avancés de génération de texte, appelés grands modèles de langage (la famille GPT en est un exemple, voir la [leçon 20](./20-LangModels/README.md)), sont capables de réaliser d’autres tâches de TALN, comme la classification, à l’aide d’une technique appelée [programmation par invites](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) ou [ingénierie des invites](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Résumé de texte** est une technique qui consiste à faire « lire » un long texte à un ordinateur afin qu’il le résume en quelques phrases.
* **Traduction automatique** peut être considérée comme une combinaison de compréhension de texte dans une langue et de génération de texte dans une autre.

Au départ, la plupart des tâches de TALN étaient résolues à l’aide de méthodes traditionnelles, comme les grammaires. Par exemple, en traduction automatique, on utilisait des analyseurs syntaxiques pour transformer la phrase d’origine en arbre syntaxique, puis on en extrayait des structures sémantiques de niveau supérieur pour représenter le sens de la phrase. À partir de ce sens et de la grammaire de la langue cible, on générait ensuite le résultat. De nos jours, les réseaux de neurones permettent de résoudre plus efficacement de nombreuses tâches de TALN.

> De nombreuses méthodes classiques de TALN sont implémentées dans le [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) une bibliothèque Python. Un excellent [livre sur NLTK](https://www.nltk.org/book/) est disponible en ligne et explique comment différentes tâches de TALN peuvent être résolues avec NLTK.

Dans notre cours, nous nous concentrerons principalement sur l’utilisation des réseaux de neurones pour le TALN, et nous utiliserons NLTK au besoin.

Nous avons déjà appris à utiliser les réseaux de neurones pour traiter des données tabulaires et des images. La principale différence entre ces types de données et le texte est que le texte est une séquence de longueur variable, tandis que la taille de l’entrée des images est connue à l’avance. Les réseaux convolutifs peuvent extraire des motifs des données d’entrée, mais les motifs présents dans le texte sont plus complexes. Par exemple, la négation peut être séparée du sujet par un nombre arbitraire de mots (par ex. *Je n’aime pas les oranges*, contre *Je n’aime pas ces grosses oranges colorées et savoureuses*), et cela devrait tout de même être interprété comme un seul motif. Ainsi, pour traiter le langage, nous devons introduire de nouveaux types de réseaux de neurones, comme les *réseaux récurrents* et les *transformeurs*.

## Installer les bibliothèques

Les dépendances PyTorch (`requirements-pytorch.txt`) et celles de TensorFlow (`requirements-tf.txt`) ont été mises à jour pour les notebooks actuels. Plus précisément :

* Les notebooks PyTorch n’utilisent plus `torchtext`, dont le [développement a été arrêté](https://docs.pytorch.org/text/stable/). Ils chargent les données et construisent les vocabulaires à l’aide du petit `nlpdata.py` outil auxiliaire présent dans le dossier de chaque leçon, et les vecteurs GloVe utilisés dans le notebook sur les embeddings proviennent de `gensim.downloader`.
* Les notebooks TensorFlow utilisent Keras 3, avec les versions indiquées dans [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Le fichier ne répertorie pas Hugging Face Transformers : [Transformers v5 supprime la prise en charge de TensorFlow](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), si bien que le notebook TensorFlow sur les transformeurs construit son propre bloc transformeur et ne procède pas au réglage fin des modèles BERT de Hugging Face ; utilisez plutôt le notebook PyTorch pour cela.
* `tensorflow_text` ne possède pas de paquets Windows ; il est donc installé uniquement sous Linux et macOS. Aucun des notebooks TensorFlow n’en a besoin.
* `tensorflow-datasets` importe `importlib_resources` mais ne le déclare que pour les versions de Python antérieures à 3.9 ; ce fichier et les dépendances du cours le répertorient donc tous deux. Ils épinglent également PyArrow 25.0.0 afin de préserver la compatibilité avec l’environnement NumPy 1.26 du cours. Le fichier de dépendances racine utilise désormais la même famille TensorFlow 2.21 ; les anciens environnements TensorFlow 2.17 peuvent rencontrer un conflit avec protobuf (voir [troubleshoot.md](../../troubleshoot.md)).
* Le notebook TensorFlow de reconnaissance d’entités nommées nécessite le `ner_dataset.csv` fichier disponible sur [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), que vous devez télécharger dans le dossier du notebook.

Utilisez un environnement isolé et vérifiez les dépendances du notebook choisi. Les deux frameworks ont des dépendances distinctes.

**EXÉCUTION COMPLÈTE:** Les dépendances TensorFlow actuelles ont été installées avec celles du cours et de Binder dans un conteneur Docker Linux, sous Python 3.11.18 et 3.12.16, avec NumPy 1.26.4 et SciPy 1.13.1. Depuis la racine du dépôt, `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` a réussi les huit vérifications hors ligne, notamment la préparation des jeux de données, la tokenisation, l’entraînement et l’enregistrement du modèle.

**TEST RAPIDE EXÉCUTÉ:** Des versions antérieures de ces dépendances ont été installées sous Python 3.13 ; les six notebooks TensorFlow Datasets et les sept notebooks PyTorch ont alors exécuté leurs six premières cellules de code.

**NON EXÉCUTÉ:** Les notebooks de TALN n’ont pas été réexécutés intégralement avec la pile mise à jour. Certains téléchargent des jeux de données ou des modèles préentraînés (le notebook sur les embeddings télécharge environ 1,7 Go), ce qui peut nécessiter beaucoup d’espace disque et une connexion réseau.

> Vous pouvez essayer le TALN avec TensorFlow sur [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Remarques sur le code auxiliaire PyTorch

Les fonctions auxiliaires PyTorch réservent l’indice 0 au remplissage et l’indice 1 aux mots inconnus dans le vocabulaire du jeu de données. Si vous utilisez un vocabulaire externe sans `<unk>`, fournissez un `unk` indice à `encode` et veillez à ce que le modèle comporte une ligne d’embedding correspondante. La perte par époque indiquée est la moyenne des pertes scalaires par lot, pondérée par le nombre d’exemples ; les pertes calculées par somme sont divisées par le nombre d’exemples.

## Avertissement concernant le GPU

Dans cette section, certains exemples utiliseront des modèles assez volumineux.
* **Utiliser un ordinateur équipé d’un GPU**: Il est conseillé d’exécuter vos notebooks sur un ordinateur équipé d’un GPU afin de réduire les temps d’attente lors de l’utilisation de modèles volumineux.
* **Limites de mémoire du GPU**: L’exécution sur GPU peut entraîner une insuffisance de mémoire GPU, en particulier lors de l’entraînement de modèles volumineux.
* **Consommation de mémoire GPU**: La quantité de mémoire GPU consommée pendant l’entraînement dépend de divers facteurs, notamment de la taille du mini-lot.
* **Réduire la taille du mini-lot**: Si vous rencontrez des problèmes de mémoire GPU, vous pouvez notamment essayer de réduire la taille du mini-lot dans votre code.
* **Libération de la mémoire GPU par TensorFlow**: Les anciennes versions de TensorFlow peuvent ne pas libérer correctement la mémoire GPU lors de l’entraînement de plusieurs modèles dans un même noyau Python. Pour mieux gérer l’utilisation de la mémoire GPU, vous pouvez configurer TensorFlow afin qu’il n’alloue de la mémoire GPU qu’en fonction des besoins.
* **Ajout du code**: Pour que TensorFlow n’augmente l’allocation de mémoire GPU qu’en cas de besoin, ajoutez le code suivant à vos notebooks :

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Si vous souhaitez découvrir le TALN du point de vue de l’apprentissage automatique classique, consultez [cette série de leçons](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## Dans cette section
Dans cette section, nous apprendrons à :

* [Représenter le texte sous forme de tenseurs](13-TextRep/README.md)
* [Embeddings de mots](14-Embeddings/README.md)
* [Modélisation du langage](15-LanguageModeling/README.md)
* [Réseaux de neurones récurrents](16-RNN/README.md)
* [Réseaux génératifs](17-GenerativeNetworks/README.md)
* [Transformeurs](18-Transformers/README.md)
* [Reconnaissance d’entités nommées](19-NER/README.md)
* [Grands modèles de langage préentraînés](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->