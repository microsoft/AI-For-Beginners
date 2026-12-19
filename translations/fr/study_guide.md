# Guide d’étude

Ce guide vous aide à planifier votre parcours dans le cours AI for Beginners. Il indique par où commencer, quoi faire dans chaque leçon, combien de temps prévoir et comment savoir que vous êtes prêt à passer à l’étape suivante. Il ne remplace pas les leçons. Chaque page de leçon et chaque notebook restent la référence.

Vérification des liens : les liens de ce guide ont été vérifiés le 11 décembre 2026.

Pages associées : le [README du cours](./README.md), le [guide de dépannage](./troubleshoot.md)et le [guide d’installation](./lessons/0-course-setup/setup.md).

## Sommaire

- [Choisissez votre parcours](#choose-your-path)
- [Avant de commencer](#before-you-begin)
- [Parcours d’apprentissage](#learning-path)
- [Conseils d’étude](#study-tips)
- [Poursuivre l’apprentissage](#keep-learning)
- [Problèmes courants](#common-problems)

## Choisissez votre parcours

Choisissez la ligne qui vous correspond le mieux. Vous pouvez changer de parcours à tout moment.

| Si vous êtes… | Commencez ici | Puis |
| -- | -- | -- |
| Débutant en IA | [Leçon 1](./lessons/1-Intro/README.md), puis suivez le [Parcours d’apprentissage](#learning-path) dans l’ordre | Faites une leçon à la fois. Faites les quiz et un notebook par leçon. |
| Vous manquez de temps | Le [parcours accéléré](#fast-track) ci-dessous | Revenez plus tard aux leçons que vous avez sautées. |
| Vous êtes déjà à l’aise avec l’apprentissage automatique | [Vous connaissez déjà le ML ?](#already-know-ml) ci-dessous | Parcourez rapidement les leçons que vous connaissez. Arrêtez-vous pour faire les notebooks que vous ne connaissez pas. |
| Sans GPU ni compte cloud | [Pas de GPU, pas de compte cloud](#no-gpu-no-cloud-account) ci-dessous | Commencez en local. Vous n’avez pas besoin de compte pour démarrer. |
| Choisir entre TensorFlow et PyTorch | [TensorFlow ou PyTorch ?](#tensorflow-or-pytorch) ci-dessous | Choisissez-en un et gardez-le. |
| Vous êtes curieux des modèles de langage hébergés | [Modèles locaux ou hébergés](#local-or-hosted-ai-models) ci-dessous | Terminez d’abord les leçons principales. Les modèles hébergés sont facultatifs. |

### Débutant en IA

1. Lisez la section [Avant de commencer](#before-you-begin) de ce guide.
2. Échauffement facultatif : les [exemples pour débutants](./examples/README.md) sont de courts programmes autonomes. Consultez cette page pour connaître la version de Python requise. Les notebooks du cours nécessitent Python 3.11 ou 3.12.
3. Suivez le [Parcours d’apprentissage](#learning-path) à partir de la leçon 1. Le cours est prévu sur 12 semaines, à raison d’environ deux leçons par semaine, mais vous pouvez avancer plus lentement.

### Parcours accéléré

Cette séquence suit un fil conducteur dans le cours : bases des réseaux de neurones, vision, texte, modèles de langage et éthique. Elle omet la leçon sur les approches symboliques, celle sur la création de votre propre framework et les leçons ultérieures sur la vision.

| Ordre | Leçon | Pourquoi elle figure dans le parcours accéléré |
| -- | -- | -- |
| 1 | [Leçon 1 : Introduction et histoire de l’IA](./lessons/1-Intro/README.md) | Fournit le vocabulaire nécessaire pour tout le reste. |
| 2 | [Leçon 3 : Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Votre premier modèle entraînable. |
| 3 | [Leçon 5 : Introduction aux frameworks et au surapprentissage](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Présente le framework de votre choix et le surapprentissage. |
| 4 | [Leçon 7 : Réseaux de neurones convolutifs](./lessons/4-ComputerVision/07-ConvNets/README.md) | L’idée fondamentale des modèles d’image modernes. |
| 5 | [Leçon 8 : Réseaux préentraînés et apprentissage par transfert](./lessons/4-ComputerVision/08-TransferLearning/README.md) | La plupart des projets commencent par la réutilisation de modèles existants. |
| 6 | [Leçon 13 : Représentation du texte](./lessons/5-NLP/13-TextRep/README.md) | Comment le texte devient des nombres. |
| 7 | [Leçon 14 : Plongements lexicaux](./lessons/5-NLP/14-Embeddings/README.md) | Les mots sous forme de vecteurs. |
| 8 | [Leçon 16 : Réseaux de neurones récurrents](./lessons/5-NLP/16-RNN/README.md) | Des modèles pour les séquences. |
| 9 | [Leçon 18 : Transformers](./lessons/5-NLP/18-Transformers/README.md) | L’architecture à la base des modèles de langage actuels. |
| 10 | [Leçon 20 : Grands modèles de langage préentraînés](./lessons/5-NLP/20-LangModels/README.md) | Utiliser un modèle de langage préentraîné. |
| 11 | [Leçon 24 : Éthique de l’IA et IA responsable](./lessons/7-Ethics/README.md) | Ne la sautez pas. |

Durée estimée pour toute la séquence : environ 12 à 21 heures, sans les TP. Les estimations sont expliquées dans la section [Avant de commencer](#before-you-begin).

### Vous connaissez déjà le ML ?

Vous pouvez commencer le cours au milieu. Les leçons s’appuient sur les notions de la section III (réseaux de neurones), alors parcourez d’abord rapidement les leçons 3 à 5. La leçon 5 présente les notebooks des frameworks, ce qui vous permettra de vous familiariser rapidement avec le style TensorFlow ou PyTorch du cours.

| Votre objectif | Commencez par | Remarques |
| -- | -- | -- |
| Vision par ordinateur | [Leçon 7 : Réseaux de neurones convolutifs](./lessons/4-ComputerVision/07-ConvNets/README.md) | La leçon 6 porte sur le traitement d’images avec OpenCV. Suivez-la si vous n’avez jamais utilisé OpenCV. |
| Traitement automatique du langage naturel | [Leçon 13 : Représentation du texte](./lessons/5-NLP/13-TextRep/README.md) | Lisez d’abord le [README de la section NLP](./lessons/5-NLP/README.md) . Il répertorie les particularités des bibliothèques. |
| Modèles de langage | [Leçon 18 : Transformers](./lessons/5-NLP/18-Transformers/README.md), puis [la leçon 20](./lessons/5-NLP/20-LangModels/README.md) | Les leçons 14 et 16 apportent des connaissances utiles en amont. |
| Apprentissage par renforcement, algorithmes génétiques ou agents | [Section VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | Ces leçons sont en grande partie indépendantes des autres. |

### Pas de GPU, pas de compte cloud

Vous pouvez suivre l’intégralité du cours sur votre propre ordinateur. La page [Comment exécuter le code](./lessons/0-course-setup/how-to-run.md) indique que vous pouvez suivre le cours sans compte Azure, abonnement ni clé API de modèle.

- Commencez par les premières leçons. Elles utilisent de petits exemples.
- Les leçons ultérieures sur la vision et le NLP entraînent des modèles plus volumineux. Le texte de la leçon indique que certaines tâches « ne peuvent pas être facilement résolues sur le CPU » (leçon 8), et le README de la section NLP recommande un GPU pour les grands modèles. Si l’entraînement est lent, utilisez une option plus légère (voir [Conseils d’étude](#study-tips)) ou consultez la sortie enregistrée du notebook plutôt que de le réexécuter.
- Sous Windows natif, TensorFlow 2.11 et les versions ultérieures ne prennent pas en charge les GPU CUDA. La page d’aide à l’exécution recommande WSL2, Linux ou l’exécution sur CPU.
- Binder bloque certains accès Web ; les notebooks qui téléchargent des jeux de données ou des modèles risquent donc d’y échouer.
- Il existe des options gratuites de GPU, comme Google Colab, mais vous n’en avez pas besoin pour commencer.

### TensorFlow ou PyTorch ?

La plupart des leçons proposent les deux versions d’un notebook. La leçon 5 indique que vous pouvez choisir le framework de votre choix et ne suivre que les notebooks correspondants. Lisez tout de même au moins une version en entier, car les notebooks contiennent également de la théorie.

| Leçon | Contenu disponible |
| -- | -- |
| 2, 3, 4, 6, 21 | Pas de distinction entre PyTorch et TensorFlow. Ces notebooks n’importent aucun de ces frameworks. |
| 5 | PyTorch, TensorFlow avec Keras (bas niveau)et Keras (haut niveau). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | Un notebook PyTorch et un notebook TensorFlow. |
| 8 | Apprentissage par transfert avec PyTorch et TensorFlow. Le notebook « Adversarial Cat » est uniquement disponible pour TensorFlow. |
| 11 | Deux notebooks qui enseignent des notions différentes. Celui de TensorFlow présente une approche naïve par tuiles et la régression de boîtes englobantes avec Keras. Celui de PyTorch implémente l’IoU, la suppression non maximale et la précision moyenne, puis exécute un détecteur préentraîné. Lisez les deux. |
| 19 | Uniquement TensorFlow. |
| 20 | Uniquement PyTorch. |
| 23, 24 | Aucun framework. La leçon 23 utilise NetLogo. La leçon 24 est une lecture. |

Consultez la page de la leçon avant d’installer quoi que ce soit. Par exemple, les leçons de NLP ont un fichier de dépendances pour les notebooks PyTorch et un autre pour les notebooks TensorFlow, et le notebook de reconnaissance d’entités nommées de TensorFlow nécessite un jeu de données à télécharger au préalable depuis Kaggle.

### Modèles d’IA locaux ou hébergés

Cela correspond à la section « Choisissez votre parcours » du [README du cours](./README.md).

| | Parcours local (commencez ici) | Parcours hébergé (facultatif) |
| -- | -- | -- |
| Où le modèle s’exécute | Sur votre ordinateur | Dans votre propre projet Microsoft Foundry |
| Ce dont vous avez besoin | Aucun compte Azure, abonnement ni clé API | Un abonnement Azure et une connexion avec Microsoft Entra ID |
| Coût | Votre propre matériel | L’utilisation peut entraîner des frais |
| Qui gère le modèle | Vous | Le service. Il retire les modèles selon un calendrier publié. |

Les leçons principales ne nécessitent pas le parcours hébergé. Le notebook d’exemple de la leçon 20 exécute un modèle localement. Les leçons sur les modèles hébergés sont facultatives : [le TP sur le modèle d’image MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) nécessite un compte Azure, est facturé à l’image et n’a pas été testé avec un service en production. Si vous essayez un modèle hébergé, consultez d’abord le [calendrier de retrait](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) et vérifiez dans la leçon quel modèle est actuellement utilisé.

## Avant de commencer

### Ce qu’il faut savoir

- **Notions de base en Python.** Vous devez être capable de lire de courts scripts : variables, boucles, fonctions, listes. Il n’est pas nécessaire d’être expert.
- **Mathématiques de niveau scolaire.** Les moyennes, les probabilités simples et la notion de graphe suffisent pour commencer. Les leçons expliquent le reste au fur et à mesure, y compris la descente de gradient.
- **Curiosité.** Vous modifierez le code et observerez ce qui se passe.

Le cours n’enseigne pas les mathématiques avancées. Le README recommande un manuel pour cela.

### Configurer votre ordinateur

1. Lisez [Getting Started with this Curriculum](./lessons/0-course-setup/setup.md).
2. Suivez les instructions de [Comment exécuter le code](./lessons/0-course-setup/how-to-run.md). Le parcours local utilise miniconda et un environnement nommé `ai4beg`.
3. Utilisez Python 3.11 ou 3.12. Le [guide de dépannage](./troubleshoot.md) indique que les versions épinglées de Keras, TensorFlow et Gensim ne s’installent pas avec les versions plus anciennes ou plus récentes de Python.
4. Comme le recommande la page d’aide à l’exécution, gardez les dépendances incompatibles des leçons dans des environnements distincts.

Si vous préférez ne rien installer pour le moment, vous pouvez lire les leçons sur GitHub et consulter les sorties enregistrées dans les notebooks.

### Signification des niveaux dans ce guide

Les leçons ne sont pas classées par niveau. Ce guide utilise trois étiquettes pour faciliter la planification :

| Étiquette | Signification |
| -- | -- |
| Débutant | Principalement de la lecture et de petites modifications de code. L’exécution est rapide sur un ordinateur portable. |
| Intermédiaire | Vous entraînez un modèle ou travaillez avec un jeu de données plus volumineux. Prévoyez des temps d’attente. |
| Avancé | Des bibliothèques supplémentaires, des téléchargements volumineux ou un GPU sont fortement recommandés. |

### À propos des estimations de durée

Toutes les durées de ce guide sont des estimations pour vous aider à planifier, et non des garanties. Ce sont des fourchettes fondées sur la quantité de lecture et le nombre de notebooks d’une leçon. Elles supposent :

- Lecture de la page de la leçon et réalisation des quiz : 20 à 40 minutes.
- Travail sur un notebook : 45 à 90 minutes.
- TP : ajoutez 1 à 3 heures.

Elles ne comprennent pas l’installation, le téléchargement des jeux de données et des modèles, ni les longues sessions d’entraînement. La durée dépend de votre matériel.

### Quiz

Chaque leçon comporte un quiz avant le cours et un quiz après le cours. Ils sont sans enjeu. Le premier vous prépare au sujet et le second vous aide à le mémoriser. Tous les quiz se trouvent dans l’ [application de quiz en ligne](https://ff-quizzes.netlify.app/), et chaque leçon renvoie à son propre quiz. Vous pouvez aussi exécuter l’application de quiz localement depuis le `etc/quiz-app` dossier, comme l’explique le [README du cours](./README.md#quizzes) .

### Ce qui peut coûter de l’argent

- Le cours principal, suivi sur votre propre ordinateur, ne nécessite aucun service payant.
- Les parcours utilisant des modèles hébergés sont facultatifs et peuvent être facturés sur votre abonnement Azure. Le TP sur les images MAI est facturé à l’image.
- Les machines GPU dans le cloud (par exemple, les machines virtuelles Azure) peuvent également entraîner des frais. Vérifiez les tarifs et arrêtez la machine lorsque vous avez terminé.

## Parcours d’apprentissage

Le parcours suit les sections du cours. Dans chaque tableau, « À faire » répertorie les activités du dossier de la leçon. Les éléments marqués **Facultatif** ou **Supplémentaire** peuvent être ignorés.

Pour chaque leçon, la méthode décrite dans les [étapes d’autoformation](./lessons/0-course-setup/setup.md) est efficace :

1. Répondez au quiz avant le cours.
2. Lisez la page de la leçon.
3. Exécutez un notebook et essayez le défi qu’il contient.
4. Répondez au quiz après le cours.
5. Faites le labo ou le devoir, s’il y en a un.

### Étape 1 : Fondements (Leçons 1 et 2)

**Objectif:** Comprendre ce qu’est l’IA, comment elle s’est développée et comment l’IA symbolique représente les connaissances.

**Prérequis:** Aucune configuration n’est nécessaire pour lire la leçon 1. La leçon 2 comprend des notebooks ; terminez d’abord la [configuration](#set-up-your-computer) .

| Ordre | Leçon | À faire | Frameworks | Durée estimée |
| -- | -- | -- | -- | -- |
| 1 | [Introduction et histoire de l’IA](./lessons/1-Intro/README.md) | Quiz, lecture, défi. Devoir (facultatif): [Game Jam](./lessons/1-Intro/assignment.md), une courte dissertation. | Aucun | 20 à 40 min, plus environ 1 h pour la dissertation |
| 2 | [Représentation des connaissances et systèmes experts](./lessons/2-Symbolic/README.md) | Quiz, lecture. Notebooks : [Animaux](./lessons/2-Symbolic/Animals.ipynb) (système expert), [Ontologie familiale](./lessons/2-Symbolic/FamilyOntology.ipynb), [Graphe conceptuel](./lessons/2-Symbolic/MSConceptGraph.ipynb). Devoir (facultatif): [Créer une ontologie](./lessons/2-Symbolic/assignment.md). | Aucun | 2 à 4 h pour les trois notebooks |

**Point de contrôle.** Vous pouvez passer à la suite lorsque vous êtes capable de :

- Expliquer la différence entre l’IA faible et l’IA forte, et décrire le test de Turing.
- Distinguer l’approche descendante de l’approche ascendante en IA.
- Expliquer la différence entre le chaînage avant et le chaînage arrière dans un système expert.
- Décrire ce qu’est une ontologie et en donner un petit exemple.

### Étape 2 : Réseaux neuronaux (Leçons 3 à 5)

**Objectif:** Construire un réseau neuronal à la main, puis voir comment les frameworks facilitent les choses. Apprendre à repérer le surapprentissage.

**Prérequis:** Python et Jupyter fonctionnels sur votre ordinateur. Choisissez TensorFlow ou PyTorch dès maintenant.

| Ordre | Leçon | À faire | Frameworks | Durée estimée |
| -- | -- | -- | -- | -- |
| 3 | [Perceptron](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | Quiz, lecture, [notebook sur le perceptron](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). Labo : [classification multiclasse](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | Un notebook | 1 à 2 h, labo +1 à 3 h |
| 4 | [Perceptron multicouche et création de notre propre framework](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | Quiz, lecture, [notebook OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). Labo : [MNIST avec votre propre framework](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | Un notebook | 1 à 2 h, labo +1 à 3 h |
| 5 | [Introduction aux frameworks et au surapprentissage](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | Quiz, lecture. Au choix : [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow avec Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), ou [Keras (de haut niveau)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). Labo : [classification avec PyTorch ou TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | 1,5 à 3 h, labo +1 à 3 h |

La [présentation de la section](./lessons/3-NeuralNetworks/README.md) présente le modèle d’un neurone. Si vous voulez avancer rapidement, la leçon 5 indique que vous pouvez ignorer les notebooks de bas niveau et passer directement à celui de haut niveau.

**Point de contrôle.** Vous pouvez passer à la suite lorsque vous êtes capable de :

- Décrire un neurone artificiel comme un ensemble d’entrées, de poids et d’une fonction d’activation.
- Expliquer avec vos propres mots le rôle de la descente de gradient et de la rétropropagation.
- Entraîner un modèle sur les chiffres MNIST et indiquer sa précision.
- Dire comment détecter le surapprentissage et nommer une façon de le réduire.

### Étape 3 : Vision par ordinateur (Leçons 6 à 12, plus des contenus supplémentaires)

**Objectif:** Travailler avec des images : les traiter, les classifier, en générer, y détecter des objets et étiqueter leurs pixels.

**Prérequis:** Être à l’aise avec les notions du point de contrôle de l’étape 2. Plusieurs notebooks téléchargent des jeux de données ou des modèles préentraînés.

| Ordre | Leçon | À faire | Frameworks | Durée estimée |
| -- | -- | -- | -- | -- |
| 6 | [Introduction à la vision par ordinateur. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [notebook OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). Labo : [détecter le mouvement par flux optique](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1 à 2 h, labo +1 à 3 h |
| 7 | [Réseaux neuronaux convolutifs](./lessons/4-ComputerVision/07-ConvNets/README.md) | Un notebook : [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) ou [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). Lecture : [architectures CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). Labo : [visages d’animaux de compagnie](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | 1 à 2 h, labo +1 à 3 h |
| 8 | [Réseaux préentraînés et apprentissage par transfert](./lessons/4-ComputerVision/08-TransferLearning/README.md) | Un notebook : [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) ou [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). Lecture : [Astuces d’entraînement](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). Supplément : [Chat adversaire](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). Labo : [animaux de compagnie d’Oxford](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | 1,5 à 3 h, labo +1 à 3 h |
| 9 | [Autoencodeurs et VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | Un notebook : [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) ou [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). Le devoir est l’exercice à la fin du notebook TensorFlow. | PyTorch, TensorFlow | 1 à 2 h |
| 10 | [Réseaux antagonistes génératifs et transfert de style](./lessons/4-ComputerVision/10-GANs/README.md) | Un notebook : [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) ou [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). Facultatif : [Transfert de style](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | 1,5 à 3 h |
| 11 | [Détection d’objets](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | Les deux notebooks enseignent des choses différentes : [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) et [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). Labo : [détection de têtes](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | 1 à 2 h par notebook, labo +1 à 3 h |
| 12 | [Segmentation sémantique. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | Un notebook : [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) ou [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). Labo : [segmentation du corps](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), qui nécessite de télécharger manuellement un jeu de données depuis Kaggle. | PyTorch, TensorFlow | 1 à 2 h, labo +1 à 3 h |
| Facultatif | [Générer et modifier des images avec un modèle d’images MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [notebook MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). Hébergé, nécessite un compte Azure, coûte de l’argent par image et n’a pas été validé en direct. Consultez la leçon pour connaître le modèle actuel. | Modèle hébergé | 1 à 2 h, plus la configuration d’Azure |
| Supplément | [Réseaux multimodaux, CLIP et VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [notebook CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | Consultez la leçon | 1 à 2 h |

Remarques pour cette étape :

- La leçon 15 propose également l’ [entraînement de Word2Vec et FastText avec Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). Elle entraîne vos propres vecteurs et les compare dans un classificateur d’actualités. Utilisez ses [prérequis distincts](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) avec Python 3.11 ou 3.12.
- Le [fichier README de la leçon 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) indique que la section VAE du notebook TensorFlow utilise des API obsolètes non prises en charge par Keras 3, et renvoie plutôt à un exemple Keras.
- Le [fichier README de la leçon 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) signale que les articles sur YOLO sont historiques. Lisez-les pour en découvrir les idées.
- Le labo MAI crée et modifie des images. Il ne les classifie pas et n’y détecte pas d’objets ; il ne remplace donc pas les leçons 7 à 12.

**Point de contrôle.** Vous pouvez passer à la suite lorsque vous êtes capable de :

- Charger une image avec OpenCV et lui appliquer un filtre ou une opération simple.
- Expliquer le rôle des filtres d’un réseau convolutif et décrire ce qu’est une architecture pyramidale.
- Décrire l’apprentissage par transfert et utiliser un réseau préentraîné comme extracteur de caractéristiques.
- Expliquer comment un générateur et un discriminateur s’entraînent l’un contre l’autre.
- Définir l’IoU et la suppression non maximale, et dire ce que la segmentation apporte à la détection.

### Étape 4 : Traitement automatique du langage naturel (Leçons 13 à 20)

**Objectif:** Convertir le texte en nombres, apprendre les plongements lexicaux, puis passer des réseaux récurrents aux transformers et aux modèles de langage.

**Prérequis:** Lisez le [fichier README de la section NLP](./lessons/5-NLP/README.md) avant d’installer quoi que ce soit. Il explique les réserves concernant les bibliothèques et donne des conseils sur la mémoire GPU. Il précise que les fichiers de dépendances des leçons sont obsolètes et qu’il ne faut pas les installer tels quels.

| Ordre | Leçon | À faire | Frameworks | Durée estimée |
| -- | -- | -- | -- | -- |
| 13 | [Représentation du texte. BoW et TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | Un notebook : [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). Devoir : [notebooks](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | 1 à 2 h |
| 14 | [Plongements lexicaux. Word2Vec et GloVe](./lessons/5-NLP/14-Embeddings/README.md) | Un notebook : [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). Devoir : [notebooks](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | 1 à 2 h |
| 15 | [Modélisation du langage](./lessons/5-NLP/15-LanguageModeling/README.md) | Un notebook CBoW : [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). Labo : [entraîner un modèle skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | 1 à 2 h, labo +1 à 3 h |
| 16 | [Réseaux neuronaux récurrents](./lessons/5-NLP/16-RNN/README.md) | Un notebook : [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). Devoir : [notebooks](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | 1 à 2 h |
| 17 | [Réseaux récurrents génératifs](./lessons/5-NLP/17-GenerativeNetworks/README.md) | Un notebook : [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). Labo : [génération de texte au niveau des mots](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | 1 à 2 h, labo +1 à 3 h |
| 18 | [Transformers et BERT](./lessons/5-NLP/18-Transformers/README.md) | Un notebook : [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) ou [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). Devoir : [consultez la leçon](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | 1 à 2 h |
| 19 | [Reconnaissance d’entités nommées](./lessons/5-NLP/19-NER/README.md) | [notebook NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). Labo : [entités médicales](./lessons/5-NLP/19-NER/lab/README.md), ce qui nécessite un jeu de données à télécharger après votre inscription. | TensorFlow uniquement | 1 à 2 h, labo +1 à 3 h |
| 20 | [Grands modèles de langage préentraînés](./lessons/5-NLP/20-LangModels/README.md) | [notebook GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). Il exécute un modèle localement. L’option hébergée présentée dans la leçon est facultative. | PyTorch uniquement | 1 à 2 h |

Remarques pour cette étape :

- La leçon 20 présente plusieurs modèles comme des éléments historiques. Ils illustrent l’évolution du domaine. Pour un modèle hébergé actuel, consultez la leçon et le calendrier de retrait auquel elle renvoie.
- Le fichier README de la section NLP recommande un GPU pour les grands modèles et donne des conseils en cas de problèmes de mémoire GPU.

**Bilan.** Prêt à poursuivre lorsque vous pouvez :

- Transformer une phrase en vecteur de sac de mots ou TF-IDF et expliquer pourquoi TF-IDF réduit le poids des mots fréquents.
- Expliquer ce qu’est un plongement de mots et utiliser des plongements pré-entraînés.
- Décrire comment une cellule récurrente, et un LSTM, mémorisent les mots précédents.
- Expliquer le mécanisme d’auto-attention dans les grandes lignes et indiquer en quoi BERT diffère d’un réseau récurrent.
- Expliquer ce que mesure la perplexité et la différence entre un modèle local et un modèle hébergé.

### Étape 5 : Autres techniques (Leçons 21 à 23)

**Objectif:** Découvrir des approches qui sortent du courant dominant des réseaux neuronaux : l’évolution, l’apprentissage par récompense et les groupes d’agents.

**Prérequis:** Les leçons 21 et 23 nécessitent peu de connaissances des étapes précédentes. La leçon 22 s’appuie sur les leçons consacrées aux réseaux neuronaux.

| Ordre | Leçon | À faire | Frameworks | Durée estimée |
| -- | -- | -- | -- | -- |
| 21 | [Algorithmes génétiques](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [Notebook sur les algorithmes génétiques](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). Exercice : [Équation diophantienne](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | Un notebook | 1 à 2 h |
| 22 | [Apprentissage profond par renforcement](./lessons/6-Other/22-DeepRL/README.md) | Un notebook CartPole : [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) ou [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). Atelier : [entraîner un agent sur Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | 1,5 à 3 h, atelier en plus : 1 à 3 h |
| 23 | [Systèmes multi-agents](./lessons/6-Other/23-MultiagentSystems/README.md) | Lecture et modèles NetLogo. Exercice : [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | Aucun | 1 à 2 h |

La leçon 22 utilise Gymnasium. Après avoir essayé un notebook de gradient de politique ou acteur-critique, comparez-le aux [Deep Q-Networks dans PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), qui apprennent la valeur de chaque action. Prévoyez du temps supplémentaire pour ses 400 épisodes d’entraînement. L’affichage de l’environnement à l’écran nécessite des bibliothèques supplémentaires et un écran. Les résultats d’une seule exécution avec une graine fixe ne permettent pas d’établir la fiabilité sur plusieurs exécutions.

**Bilan.** Prêt à poursuivre lorsque vous pouvez :

- Décrire les étapes d’un algorithme génétique : population, sélection, croisement et mutation.
- Expliquer avec vos propres mots ce que sont une politique et une récompense en apprentissage par renforcement.
- Exécuter un environnement Gymnasium et décrire ce que l’agent observe et fait.
- Décrire ce que simule un modèle NetLogo et quelles sont ses limites.

### Étape 6 : Éthique (Leçon 24)

**Objectif:** Découvrir les principes d’une IA responsable et comprendre leur importance pour ce que vous créez.

**Prérequis:** Le texte de la leçon indique qu’à ce stade, vous avez presque terminé le cours ; elle convient donc mieux comme dernière leçon. Vous pouvez la lire plus tôt si vous le souhaitez.

| Ordre | Leçon | À faire | Frameworks | Durée estimée |
| -- | -- | -- | -- | -- |
| 24 | [Éthique de l’IA et IA responsable](./lessons/7-Ethics/README.md) | Questionnaires, lecture et parcours Microsoft Learn associé pour l’autoformation. | Aucun | 20 à 40 min |

**Bilan.** Prêt à terminer le cours lorsque vous pouvez :

- Citer les six principes de l’IA responsable présentés dans la leçon et donner un exemple pour chacun.
- Expliquer pourquoi équilibrer les données ne garantit pas à lui seul l’équité.
- Citer deux outils de la boîte à outils Responsible AI.

## Conseils d’étude

1. **Redémarrer et tout exécuter.** Avant de vous fier à un notebook, redémarrez le noyau et exécutez toutes les cellules depuis le début. La page expliquant comment exécuter le notebook le recommande, car les anciens résultats ne montrent pas si le code actuel fonctionne.
2. **Ne modifier qu’un seul élément à la fois.** De nombreux notebooks proposent des exercices qui vous demandent de modifier le code. Changez un paramètre, exécutez-le et notez ce qui a changé.
3. **Tenir un journal d’apprentissage.** Après chaque leçon, écrivez trois lignes : ce que vous avez appris, ce qui vous a dérouté et ce que vous voulez essayer ensuite.
4. **Faire les questionnaires.** Le premier questionnaire vous indique les éléments à repérer. Le deuxième montre ce que vous avez retenu.
5. **Choisir un framework.** Les leçons indiquent que vous pouvez suivre un seul framework. Changer en cours de route complique les comparaisons.
6. **Utiliser une option plus légère si l’entraînement est lent.** Le guide de dépannage suggère d’utiliser des données d’exemple, et le README de NLP recommande de réduire la taille des mini-lots lorsque la mémoire vient à manquer. Si vous ne pouvez pas attendre, consultez les résultats enregistrés dans le notebook.
7. **Lire avant d’exécuter.** Examinez le code avant de l’exécuter et ne chargez pas de notebooks ni de fichiers de modèle provenant de sources auxquelles vous ne faites pas confiance.
8. **Séparer les environnements.** Si une leçon nécessite une autre version d’une bibliothèque, créez un nouvel environnement. Ne mettez pas à niveau toutes les bibliothèques de l’environnement du cours.

## Continuer à apprendre

### Microsoft Learn

Le README du cours contient des liens vers les modules et collections suivants :

- [Collection Microsoft Learn pour ce cours](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [Introduction à la vision par ordinateur avec TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [Introduction au traitement du langage naturel avec TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [Adopter les principes et pratiques d’une IA responsable](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [Premiers pas avec les applications et agents d’IA sur Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Développer des applications d’IA générative dans Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### Autres programmes d’apprentissage

Le README du cours répertorie des cours connexes proposés par la même équipe. Voici de bonnes options pour la suite :

| Si vous souhaitez apprendre… | Essayez |
| -- | -- |
| Apprentissage automatique classique | [ML for Beginners](https://aka.ms/ml-beginners) |
| Travailler avec les données | [Data Science for Beginners](https://aka.ms/datascience-beginners) |
| Applications d’IA générative | [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) |
| Agents | [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) |
| Le protocole Model Context Protocol | [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) |

Consultez la section « Autres programmes d’apprentissage » du [README du cours](./README.md) pour obtenir la liste complète.

### Communauté

- Rejoignez le [serveur Discord Microsoft Foundry](https://discord.gg/nTYy5BXMWG) pour rencontrer d’autres apprenants.
- Posez vos questions sur les produits sur le [forum des développeurs Microsoft Foundry](https://aka.ms/foundry/forum).
- Rejoignez les [discussions sur le cours](https://github.com/microsoft/AI-For-Beginners/discussions) ou [ouvrez un ticket](https://github.com/microsoft/AI-For-Beginners/issues) si vous trouvez une erreur.

## Problèmes fréquents

Ces entrées figurent dans le [guide de dépannage](./troubleshoot.md). Commencez par le consulter pour connaître les étapes à suivre.

| Si vous voyez… | Consultez |
| -- | -- |
| `ModuleNotFoundError` des erreurs d’importation ou une version incorrecte de Python | Problèmes liés à l’environnement Python (l’entrée 2) |
| `jupyter: command not found` | Jupyter n’est pas installé (l’entrée 3) |
| des conflits de versions ou des avertissements concernant des packages incompatibles | Conflits de versions des dépendances (l’entrée 4) |
| une configuration manquante ou `KeyError` pour un paramètre | Variables d’environnement non définies (l’entrée 5) |
| un notebook qui ne s’ouvre pas | Le notebook ne s’ouvre pas ou ne s’exécute pas (l’entrée 6) |
| le noyau plante ou redémarre, ou vous manquez de mémoire | Le noyau plante ou se bloque (l’entrée 7) |
| des notebooks lents | Les notebooks s’exécutent lentement (l’entrée 8) |
| l’échec du clonage | Le dépôt ne se clone pas correctement (l’entrée 1) |

Vous êtes toujours bloqué ? Recherchez d’abord dans les [problèmes existants](https://github.com/microsoft/AI-For-Beginners/issues) , puis ouvrez un nouveau ticket en indiquant le nom de la leçon et le message d’erreur complet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->