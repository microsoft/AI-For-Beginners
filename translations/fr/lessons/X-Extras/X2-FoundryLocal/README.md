# Exécuter un petit modèle de langage sur votre propre ordinateur avec Foundry Local

Bienvenue! Cette section facultative vous montre comment exécuter un **modèle de langage** (un programme qui lit du texte et en écrit) entièrement **sur votre propre ordinateur**. Le parcours obligatoire ne nécessite ni compte, ni clé, ni paiement, et aucun modèle n'est téléchargé avant que vous ne donniez votre accord.

Vous confierez deux petites tâches au modèle. D'abord, il classe 20 questions fictives d'assistance aux cours en cinq catégories, puis vous **évaluez** ses réponses à l'aide de règles Python simples. Ensuite, il répond à une question en demandant à une petite fonction de recherche en lecture seule (un **outil**) qui indique quelle leçon traite un sujet. Un modèle très petit fait beaucoup d'erreurs, et c'est justement le but de cette leçon : vous mesurerez ces erreurs, en examinerez certaines manuellement et déciderez dans quelle mesure vous pouvez faire confiance au modèle.

Aucune autre leçon ne dépend de celle-ci : vous pouvez donc la passer pour le moment et y revenir quand vous le souhaitez.

## Ce que vous allez apprendre

* Ce qu'est Foundry Local et comment exécuter un modèle avec son SDK Python
* Comment consulter les informations sur un modèle (taille, licence, appareil) *avant* d'accepter de le télécharger
* Comment envoyer un message de discussion et lire la réponse, le nombre de jetons et la durée
* Comment évaluer un modèle sur 20 questions étiquetées et pourquoi un score doit inclure son *dénominateur* (« 6 sur 20 », et pas seulement un pourcentage)
* Comment examiner manuellement une réponse incorrecte et déterminer s'il s'agit d'une erreur du modèle, d'une étiquette discutable ou d'un problème d'évaluation
* Comment un modèle peut appeler un outil en toute sécurité : vérifier les arguments, exécuter une fonction en lecture seule et lui renvoyer le résultat

## Qu'est-ce que Foundry Local ?

**Foundry Local** est un environnement d'exécution Microsoft permettant d'exécuter des modèles d'IA sur votre appareil. Il fournit un **SDK** (kit de développement logiciel : un package qui permet à votre code de l'utiliser), un catalogue de modèles préparés pour les ordinateurs courants et une utilisation automatique de votre matériel, avec le processeur comme solution de repli. Chaque modèle peut exister en plusieurs *variantes*. Une variante est une compilation d'un modèle conçue pour un type de matériel : le processeur (CPU), une carte graphique (GPU) ou une unité de traitement neuronal (NPU). Cette leçon demande toujours la variante CPU, afin que tous les apprenants obtiennent le même type d'exécution.

Avec le SDK, le modèle s'exécute **dans votre propre programme Python**, et vous n'avez donc pas à démarrer un serveur distinct. Foundry Local dispose également d'un outil en ligne de commande (encore en préversion) et d'un serveur web local facultatif. Cette leçon n'utilise ni l'un ni l'autre.

Est-ce privé ? La documentation de Microsoft indique que les invites et les réponses sont traitées sur l'appareil, et que Foundry Local peut tout de même utiliser le réseau pour télécharger des modèles et des composants, ainsi que pour des diagnostics facultatifs. Aucun abonnement Azure n'est nécessaire. L'exécution locale garde vos textes sur votre ordinateur, mais ne garantit pas qu'un modèle soit correct ou inoffensif. Lisez donc la section Utilisation responsable avant d'utiliser un modèle pour quoi que ce soit de réel.

Voici quelques termes utilisés dans cette leçon :

| Terme | Signification ici |
|---|---|
| modèle | le gros fichier de nombres qui transforme votre texte en réponse |
| alias | le nom court d'un modèle dans le catalogue, par exemple `qwen2.5-0.5b` (le `0.5b` signifie environ un demi-milliard de paramètres ajustables, ce qui est minuscule par rapport aux modèles qui alimentent les services de discussion hébergés) |
| jeton | un petit morceau de texte, correspondant à peu près à un mot court ou à une partie de mot |
| étiquette de référence | la réponse que nous avons déterminée comme étant correcte *avant* qu'un modèle ne voie la question |
| dénominateur | le nombre total sur lequel porte un score : dans « 6 sur 20 », le dénominateur est 20 |
| outil | une fonction ordinaire que le modèle peut *demander* à votre code d'exécuter |

## Avant de commencer

| Ce dont vous avez besoin | Détails |
|---|---|
| Python | de 3.11 à 3.14, la plage déclarée par le SDK épinglé. Nous avons exécuté la leçon avec le véritable modèle sous Python 3.13.14 et les tests unitaires sur chaque version de la plage (voir [Ce que nous avons testé et ce que nous n'avons pas testé](#what-we-tested-and-what-we-did-not)) |
| Espace disque | environ 300 Mo pour les packages Python, auxquels s'ajoutent 822 Mo pour le modèle testé, une fois que vous acceptez de le télécharger |
| Mémoire | lors de nos essais, le script a utilisé environ 1,6 Go au maximum |
| Durée | prévoyez quelques minutes. Lors de nos essais, le SDK a mis de 20 à 36 secondes à démarrer et la leçon entière a pris 97 secondes (notre exécution de script la plus rapide) à 213 secondes (l'exécution du notebook) sur un ordinateur très sollicité |
| Compte, clé ou paiement | aucun |
| Testé sur | un ordinateur portable Windows 11 x64, avec le modèle exécuté sur le CPU (voir Différences entre les plateformes) |

Si vous n'avez pas encore configuré Python pour le cours, commencez par [Comment exécuter le code](../../0-course-setup/how-to-run.md).

## Installation

Ouvrez un terminal dans ce dossier (`lessons/X-Extras/X2-FoundryLocal`) et créez un **environnement virtuel**. Il s'agit d'un dossier privé contenant des packages, afin que cette leçon ne modifie pas vos autres environnements Python.

Sous Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

Sous macOS ou Linux (nous n'avons testé que les commandes Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` doit afficher une version comprise entre 3.11 et 3.14. Si vous utilisez plutôt l'environnement conda du cours, exécutez `python --version` d'abord dans cet environnement, car ce SDK ne s'installe pas sur les versions antérieures ou ultérieures. `pip install -r requirements.txt` installe ensuite le SDK et ses dépendances ; c'est la seule étape d'installation. Vous n'avez pas besoin d'installer l'outil Foundry Local en ligne de commande.

Le script n'a besoin de rien d'autre. Pour exécuter le **notebook** depuis un nouvel environnement virtuel, cet environnement a également besoin d'un noyau notebook : exécutez `pip install ipykernel` dans cet environnement (nous avons exécuté le notebook avec `ipykernel` 7.4.0), ou utilisez l'environnement conda du cours, qui l'inclut déjà.

### Pourquoi cette version précise du SDK ?

`requirements.txt` ne contient qu'une ligne : `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** épingle volontairement une version. Nous avons choisi la version la plus récente qui a passé nos vérifications, et non la version la plus récente disponible : le 2026-12-11, la version 2.5.0 était la plus récente dans l'index de packages que nous avons utilisé. Lors d'un petit test d'outil qui ne fait pas partie de ce dossier (un outil météo, puis une deuxième requête renvoyant le résultat de l'outil), la version 2.4.1 a utilisé le résultat dans sa réponse, mais la version 2.5.0 a effectué le même appel d'outil avant de répondre « Désolé, mais je ne peux pas vous aider pour cette demande. » Nous avons effectué ce test sur les versions 2.4.1 et 2.5.0 le 2026-12-11. Des vérifications antérieures des versions 2.2.1, 2.3.0, 2.3.1 et 2.4.0 avaient également donné une réponse correcte, et nous ne les avons pas répétées. La discussion ordinaire fonctionnait avec la version 2.5.0. Le test utilisait un seul modèle très petit ; nous ne pouvons donc pas dire si des modèles plus grands sont concernés, et nous n'avons pas exécuté le script de cette leçon avec la version 2.5.0. Nous épinglons la version 2.4.1. Si vous souhaitez utiliser ultérieurement un SDK plus récent, relancez les tests unitaires et l'étape de l'outil avant de lui faire confiance.
* **`; python_version < "3.15"`** est un *marqueur*. Il indique à pip de n'utiliser cette ligne que sous Python 3.15, car les métadonnées du SDK indiquent qu'il prend en charge Python 3.11 à 3.14. Sous Python 3.15, pip affiche `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` et n'installe rien ; le script s'arrête alors en affichant un message explicite (voir Dépannage).
* Le package s'appelle **`foundry-local-sdk`**. Un package appelé `foundry-local` (sans `-sdk`) n'est pas ce SDK ; ne l'installez donc pas.

### Vérifier l'installation (Aucun modèle n'est téléchargé)

```powershell
python foundry_local_labeller.py --list
```

Cette commande démarre Foundry Local, affiche les modèles utilisables dans cette leçon et ne télécharge aucun modèle. Lors de nos essais, le premier démarrage a pris de 20 à 36 secondes. La liste est volontairement limitée : la licence d'un modèle doit être indiquée comme `apache-2.0` ou `mit`, il doit disposer d'une variante CPU et être un modèle textuel destiné à la discussion ou au codage.

*Exemple d'exécution du 2026-12-11 sur un ordinateur portable Windows 11 x64, Python 3.13.14, SDK 2.4.1 (extrait : trois lignes de la sortie réelle de la `--list` commande, les autres lignes étant omises):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Chaque ligne indique l'alias, la taille du téléchargement, si le SDK a trouvé le modèle dans le dossier où il a effectué sa recherche (`downloaded`)et si le catalogue indique que le modèle prend en charge les appels d'outils. Cette dernière information est une affirmation de l'éditeur, pas une preuve ; la leçon la vérifie donc au moyen d'un véritable aller-retour dans la section « Laisser le modèle appeler un outil ». Nous n'avons testé que `qwen2.5-0.5b`. Les autres lignes vous permettent de voir ce que propose votre propre catalogue.

Ici, `downloaded=no` a été affiché même si le modèle se trouvait déjà sur cet ordinateur, car nous n'avions pas indiqué au script où se trouvaient les modèles. Les sections « Vérifier avant de télécharger » et « Dépannage » expliquent pourquoi.

## Vérifier avant de télécharger

Un modèle est un gros fichier ; une leçon ne devrait donc jamais le télécharger sans vous prévenir. Cette leçon ne le fait jamais. Si le modèle est absent, le script affiche d'abord les informations et s'arrête ; il ne le télécharge que si vous ajoutez `--consent-download` (dans le notebook, si vous remplacez `I_CONSENT_TO_DOWNLOAD` par `True`).

| Situation | Résultat |
|---|---|
| Le modèle se trouve déjà sur votre ordinateur | Rien n'est à télécharger et la leçon continue |
| Le modèle est absent et vous n'avez pas donné votre accord | Le script affiche les informations, indique qu'aucun téléchargement n'a été effectué et s'arrête avec le code de sortie 2 |
| Le modèle est absent et vous avez ajouté `--consent-download` | Le script le télécharge, en affichant une ligne tous les 10 %, puis continue |

Les informations comprennent l'alias, la variante exacte, l'appareil, la taille du téléchargement, la licence et le dossier où les fichiers seraient stockés. Voici ce que nous avons obtenu sur un ordinateur où le dossier de modèles par défaut du SDK était vide :

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Exemple d'exécution du 2026-12-11 sur un ordinateur portable Windows 11 x64, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (sortie réelle, code de sortie 2, aucun téléchargement):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Lisez ces informations avant de donner votre accord. Vérifiez que vous disposez de suffisamment d'espace disque et que la connexion utilisée vous convient, puis lisez la licence du modèle. La licence indiquée est celle que revendique l'éditeur : consultez donc la licence réelle avant de construire quoi que ce soit à partir du modèle. Pour donner votre accord :

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Nous n'avons pas effectué le téléchargement, car le modèle se trouvait déjà sur l'ordinateur utilisé ; nous n'avons donc aucune sortie réelle de téléchargement à montrer. La logique de décision est couverte par les tests unitaires, qui utilisent un faux modèle.

Si vous avez déjà téléchargé des modèles à l'aide de l'outil Foundry Local en ligne de commande, le SDK peut rechercher les modèles dans un dossier différent de celui utilisé par l'outil. C'était le cas sur notre ordinateur : le SDK indiquait `cached: False` jusqu'à ce que nous ajoutions `--cache-dir <folder with your downloaded models>`. La commande de l'outil en ligne de commande `foundry cache location` affiche son dossier.

## ✍️ Exemple : [Étiquetage de questions et appel d'un outil avec Foundry Local](X2-FoundryLocal.ipynb)

Ouvrez le [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) notebook et exécutez les cellules une par une. Sélectionnez le noyau (l'environnement Python) dans lequel vous avez exécuté `pip install -r requirements.txt`. Le notebook explique chaque étape au fur et à mesure et contient les résultats d'une exécution réelle, ce qui vous permet de comparer avec les vôtres. Aucun modèle n'est téléchargé, sauf si vous modifiez `I_CONSENT_TO_DOWNLOAD`.

Vous préférez un terminal ? Exécutez la même leçon sous forme de script depuis ce dossier :

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Option | Fonction |
|---|---|
| `--alias` | L'alias du modèle à utiliser. Il est obligatoire et n'a pas de valeur par défaut. `qwen2.5-0.5b` est l'alias que nous avons *testé*, pas une recommandation |
| `--list` | Affiche les modèles utilisables dans cette leçon, puis s'arrête |
| `--cache-dir` | Le dossier contenant les modèles que vous avez téléchargés. Omettez cette option pour utiliser le dossier par défaut du SDK |
| `--consent-download` | Accepte le téléchargement du modèle s'il est absent |
| `--system-prompt-file` | Utilise votre propre invite système, provenant d'un fichier texte, au lieu de celle intégrée |
| `--limit N` | N'utilise que les N premières questions. Le score utilise alors N comme dénominateur |
| `--skip-tool` | Ignore l'aller-retour de l'outil |
| `--results-json` | Écrit les réponses brutes, les durées et le score dans un fichier JSON |
| `--questions` | Utilise un autre fichier de questions étiquetées |

Le script se termine avec le code 0 lorsqu'il a terminé, 1 en cas d'échec et 2 lorsqu'il a ignoré l'opération (par exemple, un alias absent du catalogue, ou un modèle qui n'est pas téléchargé et pour lequel aucun consentement n'a été donné).

`qwen2.5-0.5b` est un très petit modèle d'une ancienne famille. Un petit modèle plus récent pourrait faire mieux, mais nous n'avons testé aucun autre modèle, et chaque nouveau modèle nécessiterait sa propre décision de téléchargement et ses propres vérifications.

Les résultats ci-dessous proviennent de nos exécutions du script et du notebook. Ils sont tous authentiques et n'ont été modifiés que lorsqu'un bloc indique « extrait ».

> **Exemple d'exécution le 2026-12-11, sur un ordinateur portable Windows 11 x64 (Intel Core Ultra 9 285H, 63 Go de mémoire ; le modèle a fonctionné sur le processeur, partagé avec d'autres programmes et très occupé à ce moment-là), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** Le modèle était déjà sur cet ordinateur et nous l'avons indiqué `--cache-dir` comme cible. Vos durées seront différentes.

## Une complétion de chat

Une **complétion de chat** correspond à une question et une réponse. Le script charge le modèle en mémoire (9,2 secondes lors de l'exécution du notebook) et lui demande d'expliquer un perceptron en une phrase, avec une réponse limitée à 80 jetons afin qu'un ordinateur lent n'ait pas à attendre un long essai.

*Exemple d'exécution le 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (exécution du script, extrait):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Points à noter :

* La réponse s'interrompt au milieu d'une phrase. `finish: length` indique que notre limite de 80 jetons l'a interrompue, et non le modèle. `finish: stop` signifierait que le modèle s'est arrêté de lui-même.
* Nous avons demandé *une* phrase et en avons obtenu plusieurs. Les petits modèles ne respectent souvent pas les consignes de longueur.
* La fluidité n'est pas synonyme d'exactitude. « Classification binaire » désigne deux classes, mais la réponse parle de « deux groupes ou plus ». Un texte fluide peut dissimuler une erreur ; c'est pourquoi la suite de la leçon évalue les réponses au lieu de se fier à leur apparence.
* La température est de 0, ce qui signifie que le modèle choisit toujours le jeton suivant le plus probable. La même question devrait donc produire la même réponse. Les résultats sont ainsi *reproductibles*. Cela ne les rend pas exacts.

## Étiqueter les questions et évaluer les réponses

`support_questions.json` contient 20 **questions fictives** qu'un apprenant pourrait envoyer à ce cours, sans utiliser de données réelles d'apprenants. Chacune a une étiquette de référence. Il y a cinq étiquettes (`setup`, `notebook`, `concept`, `ethics` et `other`) et quatre questions pour chaque étiquette. Un programme qui devinerait toujours la *même* étiquette en aurait 4 sur 20 de correctes, tout comme le hasard en moyenne (une fois sur cinq). C'est le résultat que le modèle doit dépasser pour montrer qu'il fait quelque chose d'utile.

Le **message système** est la consigne que le modèle lit avant chaque question. Voici celle intégrée :

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Chaque question est envoyée au modèle sous la forme `Question: <the question>` suivie de `Label:`, dans une nouvelle session de chat, de sorte qu'une question ne voit jamais les autres. Chaque réponse est limitée à 16 jetons.

Les modèles ne répondent pas toujours par un seul mot bien net ; le système d'évaluation est donc strict et simple. `normalise_answer` supprime les espaces aux deux extrémités, convertit la réponse en minuscules et conserve sa **première séquence de lettres**. Ainsi, `Setup.` et `**Setup**` deviennent `setup`, et `I think this is about ethics` devient `i`, ce qui n'est pas une étiquette. Une réponse vide ou qui ne correspond à aucune des cinq étiquettes est considérée comme **invalide**. Elle est incorrecte et compte tout de même dans le total de 20. Vous pouvez ne pas être d'accord avec cette règle. C'est une règle que *nous* avons définie, et une règle différente produirait un score différent.

`score_labels` compare les réponses normalisées aux étiquettes de référence. Il renvoie le nombre de réponses correctes, le total (le dénominateur), le nombre de réponses invalides et une **matrice de confusion**: une ligne par étiquette de référence, une colonne par réponse, de sorte que les réponses correctes se trouvent sur la diagonale. Il n'affiche aucun pourcentage, car un pourcentage calculé sur 20 questions paraît plus précis qu'il ne l'est.

*Exemple d'exécution le 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (exécution du script avec le message intégré, extrait):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Comment interpréter ces résultats :

* Le modèle a obtenu **6 sur 20** réponses correctes, contre 4 sur 20 en devinant toujours une seule étiquette. Deux questions de plus, ce n'est **pas** une preuve que le classificateur est bon ; avec seulement 20 questions, une ou deux réponses peuvent changer le résultat.
* Le modèle n'a **jamais** répondu `concept` ni `other`. Il a répondu `notebook` 8 fois et `ethics` 7 fois : 15 de ses 20 réponses se résumaient donc à ces deux mots.
* 3 des 20 réponses étaient **invalides**: `activation`, `convolutions` et `language` sont des mots repris de la question, pas des étiquettes.
* Les réponses sont courtes (37 jetons de complétion pour les 20 réponses), mais les consignes et la question sont renvoyées à chaque appel. C'est ce qui explique les 2636 jetons de prompt.
* Les durées ont été mesurées sur un ordinateur partagé et très sollicité. Les mêmes 20 questions ont pris 70,21 secondes lors de cette exécution du script et 84,74 secondes lors de l'exécution du notebook, qui a également produit les mêmes 20 réponses brutes.

### Compte rendu honnête d'une modification du prompt

Après la première exécution, nous avons essayé **une** modification du prompt : la dernière ligne, `Reply with the label only: one lowercase word and nothing else.`, est devenue `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Voici toutes les exécutions effectuées :

| Exécution (script ou notebook) | Prompt | Réponses correctes | Réponses invalides | Durée pour 20 appels |
|---|---|---|---|---|
| Script | Intégré | 6 sur 20 | 3 sur 20 | 70,21 s |
| Notebook | Intégré | 6 sur 20 | 3 sur 20 | 84,74 s |
| Script | Dernière ligne modifiée | 7 sur 20 | 4 sur 20 | 47,83 s |

* La ligne modifiée a changé **15 des 20 réponses** (seulement 5 sont restées identiques après normalisation), mais le score n'a progressé que d'une question (de 6 à 7 sur 20) et le nombre de réponses invalides est passé de 3 à 4. Un changement qui fait varier le score d'une seule question sur 20 relève du bruit, pas du progrès.
* L'angle mort du modèle s'est déplacé. Avec le prompt intégré, il n'a jamais répondu `concept` ni `other`. Avec la ligne modifiée, il n'a jamais répondu `setup` ni `notebook`.
* Nous avons modifié le prompt *après* avoir examiné les erreurs du modèle sur ces mêmes 20 questions ; le résultat de 7 sur 20 n'est donc **pas une estimation équitable** des performances du prompt modifié sur de nouvelles questions. Les questions et le prompt ont également les mêmes auteurs. Considérez tous ces chiffres comme un exercice de classe, et non comme une référence de performance.

## Examiner une erreur à la main

Un score ne révèle pas *pourquoi* une réponse était incorrecte. Le script termine donc l'étiquetage par une liste de toutes les questions qu'il n'a pas comptées comme correctes (14 sur 20 dans l'exécution ci-dessus), avec la réponse brute. À vous d'en lire quelques-unes. En voici une analysée étape par étape.

*Exemple d'exécution le 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (exécution du script, extrait : 2 des 14 entrées):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Analyse détaillée de q17**

1. **Lisez la question.** Elle mentionne un notebook de leçon précis et une cellule qu'il contient. Le prompt indique que `notebook` signifie « un problème ou une question concernant l'exécution d'un notebook de leçon précis » ; l'étiquette de référence découle donc du prompt.
2. **Lisez les autres définitions du prompt.** `setup` signifie « installer ou configurer des logiciels, des environnements, des noyaux, du matériel ou des espaces de travail cloud ». Cette définition mentionne les *noyaux*, et un noyau qui ne cesse de redémarrer pendant le chargement d'images peut signaler un problème de mémoire, ce qui relève du matériel. Le prompt oriente dans les deux directions.
3. **Rendez votre verdict.** Il s'agit d'une **étiquette de référence discutable** et de définitions d'étiquettes qui se chevauchent. Ce n'est pas une erreur manifeste du modèle : un autre lecteur pourrait raisonnablement choisir `setup`.
4. **Décidez quoi faire.** Conservez l'étiquette de référence telle qu'elle est. Modifier une étiquette après avoir vu la réponse du modèle ferait augmenter le score pour une mauvaise raison. Si vous souhaitez modifier une étiquette ou une définition, faites-le *avant* une exécution, puis réévaluez les 20 questions.

**Toutes les erreurs ne ressemblent pas à celle-ci.** Lisez q03 : « Quelle est la différence entre le surapprentissage et le sous-apprentissage ? », qui a reçu `ethics`. Aucune interprétation de cette question ne rend `ethics` correct ; il s'agit donc d'une simple erreur du modèle. Classer les erreurs par type vous en apprend davantage que le score à lui seul. Et si l'étiquette de référence de q17 était `setup`, la première exécution obtiendrait 7 sur 20 au lieu de 6 : une seule étiquette discutable peut faire varier le score d'une question entière, ce qui montre tout ce que 20 questions permettent difficilement de conclure.

## Laisser le modèle appeler un outil

Un **outil** (également appelé *appel de fonction*) est une fonction Python ordinaire que le modèle peut demander à votre code d'exécuter. Le modèle n'exécute jamais rien lui-même : il écrit le nom d'un outil et des arguments, et **votre code décide** s'il faut l'exécuter. L'outil de cette leçon est `lookup_lesson(topic)`. Il est volontairement simple et sûr : il lit uniquement un tableau défini dans `foundry_local_labeller.py`, n'ouvre aucun fichier, n'utilise pas le réseau et renvoie le titre et le chemin d'une leçon ou un `error`.

L'aller-retour comporte quatre étapes :

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Ne faites jamais confiance aux arguments provenant d'un modèle.** Ils arrivent sous forme de texte, et ce texte peut être vide, trop long, d'un type incorrect, voire ne pas être du JSON. `run_tool_call` vérifie le nom de l'outil et les arguments *avant* l'exécution de la recherche : exactement une clé, `topic`, contenant une chaîne de 1 à 60 caractères. Ces appels ont été inventés par nous (ils ne proviennent pas du modèle):

*Exemple d'exécution le 2026-12-11, SDK 2.4.1 (exécution du notebook ; aucun modèle n'intervient dans ce bloc):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Voici maintenant le véritable aller-retour avec le modèle. Nous *forçons* la première étape avec `ToolChoice.REQUIRED`, afin que la démonstration affiche toujours un appel d'outil.

*Exemple d'exécution le 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (exécution du script):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

Points à noter :

* **L'aller-retour a fonctionné.** Le modèle a écrit `{"topic":"perceptron"}`, notre code l'a vérifié, a exécuté la recherche et a renvoyé le résultat. Comme nous avons forcé la première étape, cette exécution ne nous indique pas si le modèle aurait choisi d'utiliser l'outil de lui-même. Nous ne l'avons pas testé.
* **Comparez le texte final au résultat de l'outil.** La première phrase correspond au titre `Perceptron` et au dossier `lessons/3-NeuralNetworks/03-Perceptron/` (le modèle a omis le nom du fichier `README.md`). La deuxième phrase, elle, **n'est** pas issue de l'outil, qui n'a renvoyé qu'un titre et un chemin. Le modèle l'a ajoutée, et elle n'apporte pas grand-chose. Le résultat d'un outil peut étayer une partie d'une réponse sans l'étayer dans son intégralité.
* **`True` sur la dernière ligne constitue une vérification peu fiable.** Cela indique seulement que la réponse mentionne le dossier ou le chemin de la leçon. Cela ne signifie pas que toutes les affirmations de la réponse sont étayées.

## Exercices

Chaque exercice utilise uniquement le notebook, le script et ce dossier ; aucun téléchargement supplémentaire n'est nécessaire.

1. **Examinez une erreur à la main.** Choisissez dans votre liste d'erreurs une question autre que *la* q17. Notez la question, l'étiquette de référence, la réponse brute et votre verdict : *erreur du modèle*, *étiquette de référence discutable*, *système d'évaluation trop strict* ou *prompt peu clair*. Si vous choisissez « étiquette de référence discutable », indiquez quelle étiquette vous attribueriez et pourquoi. Modèle de réponse :

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Dépasser le niveau de référence?** Comparez le score du modèle à celui obtenu en « devinant toujours une seule étiquette », soit 4 sur 20. Avec seulement 20 questions, l'écart est-il assez important pour être significatif ? Que faudrait-il découvrir pour le savoir ?
3. **Modifiez l’invite, puis vérifiez de façon équitable.** Copiez l’invite système dans votre propre fichier texte, modifiez sa formulation et exécutez le script avec `--system-prompt-file`. Notez chaque formulation que vous essayez. Si vous ajustez la formulation en examinant ces 20 questions, le nouveau score ne constitue plus une estimation équitable. Rédigez 5 à 10 **nouvelles** questions avec les bonnes étiquettes *avant* de les exécuter, et indiquez les deux scores avec leurs dénominateurs.
4. **Apprenez un nouveau mot à l’outil.** L’outil ne connaît pas encore le mot « neuron », donc `lookup_lesson("neuron")` renvoie une erreur. Dans `foundry_local_labeller.py`, ajoutez `"neuron"` aux mots-clés de l’entrée Perceptron du `LESSONS` tableau, appelez `lookup_lesson("neuron")` et vérifiez qu’il renvoie maintenant la leçon Perceptron. Exécutez ensuite les tests unitaires depuis ce dossier : `python -m unittest discover -s tests`. Ils ne nécessitent ni SDK ni modèle. Enfin, remplacez votre mot-clé par `"Neuron"` avec une majuscule et exécutez à nouveau les tests. Quel test échoue, et pourquoi la recherche échoue-t-elle aussi ? (Indice : la recherche convertit le sujet en minuscules avant de le comparer.)

## Utilisation responsable

* **Un modèle de 500 millions de paramètres n’est pas un bon classificateur.** Le score ci-dessus en est la preuve. Il s’agit aussi d’un score obtenu sur 20 questions fictives, rédigées par les mêmes auteurs que l’invite : considérez-le donc comme un exercice en classe, et non comme une référence. N’utilisez pas un modèle de ce type pour prendre des décisions concernant de vraies personnes, notamment les messages de véritables apprenants.
* **Vérifiez ce que dit le modèle, même après un appel d’outil.** Le texte final de « Laisser le modèle appeler un outil » contient une affirmation que l’outil n’a jamais renvoyée. Comparez une réponse au résultat de l’outil avant de la répéter.
* **Utilisez des données fictives ou obtenues avec consentement.** Ne collez pas de messages de véritables apprenants, de données personnelles ni d’informations confidentielles dans un modèle, sauf si vous y êtes autorisé et savez où vont les données. Une exécution locale garde le *modèle* sur votre ordinateur. La leçon indique au SDK de ne pas envoyer de télémétrie non essentielle, mais nous n’avons pas inspecté le trafic réseau et ne pouvons donc pas promettre que rien ne quitte votre ordinateur. Le téléchargement d’un modèle utilise le réseau.
* **Sécurisez les outils.** Validez ce que le modèle envoie, n’exposez que le nécessaire, gardez les outils en lecture seule sauf approbation d’une personne, et consignez ce qui a été exécuté. `lookup_lesson` lit une table fixe et rien d’autre.
* **Vérifiez la licence.** La leçon n’accepte que les modèles dont les métadonnées indiquent `apache-2.0` ou `mit`. Les métadonnées reflètent les déclarations de l’éditeur : lisez donc la licence de tout modèle avant de vous en servir.
* **Indiquez ce que vous avez mesuré.** Indiquez toujours un score avec son dénominateur, le modèle, la version du SDK et l’invite, et précisez si l’invite a été modifiée après que vous avez constaté les erreurs.

## Dépannage

Tout ce qui suit est normal lorsque vous essayez quelque chose de nouveau ; rien de tout cela n’est de votre faute.

| Ce que vous voyez | Pourquoi cela se produit | Que faire |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Ou pip affiche `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Votre version de Python est plus récente que la plage prise en charge par le SDK | Créez un nouvel environnement virtuel avec Python 3.11 à 3.14 et réinstallez |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | Le SDK est absent de l’environnement qui exécute le code. Dans un notebook, il s’agit de l’environnement du noyau, pas de celui de votre terminal | Installez les dépendances dans cet environnement et redémarrez le noyau |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | L’alias est mal orthographié ou votre catalogue ne le répertorie pas | Exécutez `--list` et copiez-en un alias. Aucun modèle n’a été téléchargé |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Il s’agit de l’étape de consentement, pas d’une erreur | Acceptez avec `--consent-download`, ou lisez la ligne suivante |
| `cached: False` ou `downloaded=no`, mais vous avez déjà téléchargé le modèle | Le SDK a recherché le modèle dans un autre dossier que celui où il se trouve | Ajoutez `--cache-dir <folder with your downloaded models>` (dans le notebook, définissez `CACHE_DIR`) |
| Vous avez modifié `CACHE_DIR` dans le notebook sans que rien ne change | Le SDK est déjà en cours d’exécution dans ce noyau et conserve son premier réglage | Redémarrez le noyau et réexécutez les cellules depuis le début |
| Le premier démarrage est lent, ou l’exécution complète prend plusieurs minutes | Le démarrage du SDK a pris de 20 à 36 secondes lors de nos essais ; un ordinateur occupé est plus lent | Patientez et fermez les programmes dont vous n’avez pas besoin. Lors de nos essais, le script a utilisé environ 1,6 Go de mémoire au maximum |
| Une réponse s’interrompt au milieu d’une phrase et affiche `finish: length` | La limite de jetons a été atteinte | Augmentez `max_output_tokens`, ou acceptez-la, comme le fait volontairement l’étape d’étiquetage |
| Vos scores diffèrent des exemples présentés ici | Une autre version du SDK, d’autres fichiers de modèle, un autre matériel ou une autre invite donnent d’autres réponses | Comparez les chiffres *avec leurs dénominateurs*, et comparez les types d’erreurs, pas le score exact |
| Après avoir vous-même mis à niveau le SDK, l’étape avec l’outil répond « Je suis désolé, mais je ne peux pas vous aider pour cette demande. » | C’est ce que nous avons constaté avec le SDK 2.5.0 lors d’un petit test d’outil (voir « Pourquoi cette version précise du SDK ? ») | Revenez à la version verrouillée, ou réexécutez l’étape avec l’outil et les tests unitaires avant de faire confiance à la nouvelle version |
| L’étape avec l’outil s’arrête avec une erreur qui mentionne `multi-call assistant turn` (le script affiche `FAILED: FoundryLocalException: ...`) | Le modèle a demandé deux appels d’outil dans une réponse, mais `ask_with_tool` ne renvoie un résultat que pour le premier appel, alors que le SDK exige un résultat pour chaque appel. Nous n’avons pas observé ce problème lors des trois exécutions de cette leçon (deux exécutions du script et une exécution du notebook) | Ignorez l’étape avec `--skip-tool`, ou modifiez `ask_with_tool` pour répondre à chaque appel : un `ToolResultItem` pour chaque identifiant d’appel, le tout dans la même requête de suivi |

## Différences entre les plateformes

Selon la documentation de Microsoft, Foundry Local prend en charge Windows, macOS (avec puce Apple) et Linux. **Nous avons exécuté cette leçon sur un ordinateur portable Windows 11 x64, avec le modèle fonctionnant sur le processeur.** L’ordinateur portable possède également des processeurs graphiques (GPU) et une unité de traitement neuronal (NPU), que nous n’avons pas utilisés. Nous ne l’avons pas exécutée sur macOS ni Linux : nous ne pouvons donc pas affirmer que le SDK verrouillé s’y installe, ni que le même alias et la même variante CPU figurent dans votre catalogue. Exécutez `--list` pour voir ce que propose votre ordinateur. Si un alias est absent, le script s’arrête avec un message explicite et ne télécharge rien.

La leçon demande volontairement la **variante CPU** d’un modèle afin que chaque apprenant obtienne le même type d’exécution. Un catalogue peut aussi proposer des variantes GPU et NPU. Nous ne les avons pas testées ; elles peuvent être plus rapides ou se comporter différemment. Les commandes permettant de créer et d’activer un environnement virtuel diffèrent entre Windows et macOS ou Linux (voir Installation), et le dossier par défaut des modèles téléchargés dépend de votre système. Ajoutez donc `--cache-dir` si le script ne trouve pas un modèle que vous avez déjà téléchargé.

## Ce que nous avons testé et ce que nous n’avons pas testé

| Élément | Méthode | État |
|---|---|---|
| Évaluateur, outil de recherche, vérifications des arguments, normalisation des réponses, décisions de consentement | 62 tests unitaires avec un faux modèle, sans SDK ni modèle : `python -W error -m unittest discover -s tests`, Python 3.13.14 | Exécuté |
| Les mêmes 62 tests unitaires sur les autres versions de la plage | La même commande sous Windows 11 x64 avec Python 3.11.18, 3.12.16, 3.14.10 et 3.15.2, dans des environnements sans le SDK (les tests n’en ont pas besoin) | Exécuté |
| Installation du SDK sous Python 3.14 | Dans un nouvel environnement virtuel sous Python 3.14.10, `pip install -r requirements.txt` a installé `foundry-local-sdk` 2.4.1 et `onnxruntime` 1.31.0, et les deux ont été importés. Les 62 tests ont également réussi dans cet environnement. Aucun modèle n’a été chargé | Exécuté (de vérification rapide) |
| Complétion de chat, étiquetage de 20 questions et aller-retour avec un outil utilisant le vrai modèle | Le script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (deux exécutions, dont une avec une invite modifiée) | Exécuté |
| Le notebook | Exécution de bout en bout une fois, dans un nouveau noyau, avec le modèle déjà présent sur l’ordinateur | Exécuté |
| La branche de consentement | Le script sur un ordinateur dont le dossier par défaut du SDK ne contenait aucun modèle | Exécuté |
| Messages d’ignorance | Un alias inexistant (Python 3.13.14) et Python 3.15.2 (une simulation d’exécution pip et le script, sans le SDK) | Exécuté |
| Le téléchargement lui-même | | **Non exécuté** (le modèle était déjà présent sur l’ordinateur) |
| Le script avec un vrai modèle sous Python 3.11, 3.12 et 3.14, ainsi que l’installation du SDK sous 3.11 et 3.12 | | **Non exécuté** |
| macOS, Linux et variantes GPU et NPU | | **Non exécuté** |
| Tout modèle autre que `qwen2.5-0.5b`; laisser le modèle choisir lui-même l’outil | | **Non exécuté** |
| Un petit test d’outil avec les SDK 2.4.1 et 2.5.0, hors de ce dossier | Un outil météo, puis une deuxième requête renvoyant le résultat : Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Exécuté |
| SDK 2.5.0 avec le script de cette leçon | | **Non exécuté** (voir « Pourquoi cette version précise du SDK ? ») |

## Pour aller plus loin

Si vous souhaitez essayer plutôt un modèle hébergé, consultez le [complément Microsoft Foundry](../X3-Foundry/README.md). Cette option nécessite un abonnement Azure et peut entraîner des frais ; cette leçon n’en dépend pas. Pour découvrir comment un modèle local transforme des phrases en vecteurs, essayez le [complément sur les plongements](../X4-Embeddings/README.md).

## Fichiers de ce dossier

| Fichier | Description |
|---|---|
| `README.md` | Cette leçon |
| `X2-FoundryLocal.ipynb` | Le notebook, contenant les résultats d’une exécution réelle |
| `foundry_local_labeller.py` | Le code auxiliaire et le script en ligne de commande : l’évaluateur, l’outil de recherche et l’adaptateur Foundry Local |
| `support_questions.json` | Les 20 questions fictives avec leurs bonnes étiquettes |
| `requirements.txt` | Le SDK dont la version est verrouillée |
| `tests/test_scorer.py` | Les tests unitaires hors ligne |

## Références

* [Qu’est-ce que Foundry Local ?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Bien démarrer avec Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Référence du SDK Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Référence de l’interface en ligne de commande Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (l’outil en ligne de commande est en préversion)
* [Foundry Local sur GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->