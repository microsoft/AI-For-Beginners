# Comparer des embeddings avec un modèle local

Bienvenue! Cette activité facultative accompagne [la leçon 14, Embeddings](../../5-NLP/14-Embeddings/README.md). Elle vous permet d’essayer un **modèle d’embeddings** (un modèle qui transforme une phrase en une liste de nombres) sur votre propre ordinateur, à l’aide de Foundry Local. Le parcours requis ne nécessite ni compte, ni clé, ni paiement, et aucun modèle n’est téléchargé avant que vous ne donniez votre accord.

Vous allez comparer deux façons de mesurer la ressemblance entre deux phrases. La première est un simple **sac de mots** qui ne fait que compter les mots communs. La seconde est un véritable modèle d’embeddings. Les deux sont évalués sur les mêmes 20 questions fictives d’assistance aux cours, afin que vous puissiez constater par vous-même où chacune échoue.

Aucune autre leçon ne dépend de celle-ci : vous pouvez donc la passer pour le moment et y revenir quand vous le souhaitez.

## Ce que vous allez apprendre

* Comment transformer du texte en vecteurs avec un modèle d’embeddings local et à quoi ressemble un vecteur de 1024 nombres
* Comment mesurer la similarité de deux textes à l’aide de la **similarité cosinus**
* Comment créer une référence de sac de mots en quelques lignes de Python, afin de pouvoir comparer le modèle d’embeddings
* Comment évaluer une méthode avec le **plus proche voisin, en laissant un élément de côté**, et pourquoi un score doit avoir son *dénominateur* (« 15 sur 20 », et non un pourcentage sans autre précision)
* Comment examiner manuellement une réponse incorrecte et déterminer qui est en cause : la méthode, l’étiquette ou les données

## Quelques termes

| Terme | Signification ici |
|---|---|
| embedding | une liste de nombres qui représente le sens d’un texte et qui est produite par un modèle |
| vecteur | n’importe quelle liste de nombres ; ici, 1024 nombres pour l’embedding et 232 comptes de mots pour le sac de mots |
| similarité cosinus | un nombre de -1 à 1 qui indique à quel point deux vecteurs pointent dans la même direction ; plus il est élevé, plus ils se ressemblent |
| sac de mots | compter la fréquence d’apparition de chaque mot en ignorant l’ordre |
| plus proche voisin | l’élément *autre* le plus similaire |
| laisser un élément de côté | chaque question est comparée aux 19 autres, jamais à elle-même |
| étiquette de référence | la réponse que nous avons définie comme correcte avant que la méthode ne voie la question |
| dénominateur | le total sur lequel porte un score : dans « 15 sur 20 », le dénominateur est 20 |
| alias | le nom abrégé d’un modèle dans le catalogue Foundry Local |

## Avant de commencer

| Ce dont vous avez besoin | Détails |
|---|---|
| Python | de 3.11 à 3.14, la plage déclarée par le SDK épinglé |
| Espace disque | environ 300 Mo pour les packages Python, plus 495 Mo pour télécharger le modèle (il a utilisé 511 Mo d’espace disque lors de notre essai) |
| Mémoire | le script a utilisé environ 1,6 Go au maximum lors de notre essai (1556 Mo) |
| Durée | prévoyez quelques minutes. Lors de nos essais, l’embedding des 36 phrases sur le processeur a pris de 32 à 53 secondes, et le script complet de 37 à 58 secondes, le modèle étant déjà téléchargé |
| Compte, clé ou paiement | aucun |
| Testé sur | un ordinateur portable Windows 11 x64, avec le modèle exécuté sur le processeur (voir Différences entre les plateformes) |

Si vous n’avez pas encore configuré Python pour le cours, commencez par [Comment exécuter le code](../../0-course-setup/how-to-run.md).

## Installation

Ouvrez un terminal dans ce dossier (`lessons/X-Extras/X4-Embeddings`) et créez un **environnement virtuel**, un dossier privé contenant des packages.

Sous Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

Sous macOS ou Linux (nous avons testé uniquement les commandes Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` contient une seule ligne : `foundry-local-sdk==2.4.1; python_version < "3.15"`. La `==` épingle volontairement une version : c’est celle que nous avons testée, et [la leçon X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) explique pourquoi une version plus récente n’est pas automatiquement meilleure. Nous n’avons pas essayé cet atelier avec le SDK 2.5.0. Le marqueur `python_version < "3.15"` interrompt pip si la version de Python n’est pas prise en charge par le SDK, puis le script s’arrête en affichant un message clair. Le package est `foundry-local-sdk`; un package appelé `foundry-local` est différent.

## Regardez avant de télécharger

Un modèle est un fichier volumineux : cet atelier ne le télécharge donc jamais à votre insu. Commencez par vérifier ce que propose votre catalogue (cette opération ne télécharge rien):

```powershell
python 01_compare_embeddings.py --list
```

*Exemple d’exécution le 2026-12-12, sur un ordinateur portable Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Utilisez le plus petit. Le modèle 8b est plus de dix fois plus volumineux et nous ne l’avons pas exécuté. Il n’y a volontairement aucun alias par défaut : vous choisissez le modèle.

Exécutez ensuite le script avec l’alias. Si le modèle est absent et que vous n’avez pas donné votre accord, le script affiche les informations, indique qu’aucun téléchargement n’a eu lieu et s’arrête avec le code de sortie 2 :

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Pour donner votre accord, ajoutez l’indicateur. Le téléchargement n’a lieu qu’une seule fois :

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Remarque sur la vérification des modèles du cours

Le cours dispose d’un [contrôle préalable du modèle](../../../etc/model-preflight/README.md) qui vérifie un modèle avant qu’une leçon ne l’utilise. Pour `qwen3-embedding-0.6b` il a accepté les informations du catalogue (une variante pour processeur, 495 Mo, `apache-2.0`, une source publique), mais ses vérifications en direct ne savent tester qu’un modèle de chat ou un modèle capable d’appeler des outils. Il n’a pas pu tester un modèle d’embeddings et ne télécharge jamais rien. Pour cet atelier, la vérification en direct est donc l’atelier lui-même : ce script refuse un modèle dont la tâche n’est pas `embeddings` ou dont la licence n’est pas `apache-2.0` ou `mit`, et nous l’avons exécuté une fois avec le véritable modèle (voir Ce que nous avons testé).

## Étape 1 : faites d’abord une prédiction

Ouvrez `support_questions.json`. Il contient 20 questions fictives, chacune associée à une étiquette de référence : `setup`, `notebook`, `concept`, `ethics` ou `other`. Par exemple, « Quelle est la différence entre le surapprentissage et le sous-apprentissage ? » est `concept`.

Avant d’exécuter quoi que ce soit, notez votre estimation : sur 20, combien de questions auront un plus proche voisin avec la même *même* étiquette, avec le sac de mots et avec le modèle d’embeddings ? Lancez ensuite l’atelier et comparez.

## Étape 2 : exécutez le script

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Le script effectue cinq opérations, dans cet ordre :

1. affiche les informations sur le modèle et les vérifie ;
2. calcule les embeddings des 20 questions et des 16 phrases de `pairs.json` en une seule requête, puis affiche la forme des données et la durée ;
3. crée un vecteur de sac de mots pour les mêmes textes (un vocabulaire de 232 mots);
4. pour chaque question, trouve le *autre* plus proche voisin avec chaque méthode et vérifie les étiquettes de référence ;
5. affiche le score de chaque méthode, le tableau des paires et les questions à examiner.

Options utiles : `--limit 10` n’utilise que les 10 premières questions (le score est alors sur 10), et `--results-json out.json` enregistre les scores et les durées, sans les vecteurs.

*Exemple d’exécution (extrait), sur un ordinateur portable Windows 11 x64, processeur, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

Lors de quatre exécutions sur le même ordinateur, les deux scores étaient identiques (7 sur 20 et 15 sur 20); seules les durées ont changé. Il s’agit d’une **seule** petite expérience : voir Limites honnêtes.

## Étape 3 : même sens ou mêmes mots ?

`pairs.json` contient 8 paires de phrases fictives. Quatre ont un sens commun et peu de mots en commun (`same_meaning`), et quatre ont des mots en commun, mais pas le même sens (`shared_words`). Le script affiche la similarité cosinus de chaque paire pour les deux méthodes :

| Paire | Type | Sac de mots | Embedding |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Pour les quatre `same_meaning` paires, l’embedding a donné à chaque fois une valeur supérieure à celle du sac de mots. Pour p05 et p06, le sac de mots a donné une valeur supérieure, alors que les sens diffèrent. Examinez attentivement p07 et p08 : l’embedding a attribué à p07 la valeur 0,964, ce qui est élevé pour une paire que nous avons considérée comme *ne* partageant pas le même sens. C’est un résultat qu’il vaut mieux examiner que dissimuler : ouvrez `pairs.json` et déterminez si la paire, notre étiquette ou le modèle est en cause. Notez également que les valeurs cosinus de différents modèles n’utilisent pas la même échelle : 0,6 avec un modèle ne signifie donc pas la même chose que 0,6 avec un autre.

## Étape 4 : examinez manuellement une erreur

Lors de notre essai, la méthode d’embeddings a commis 5 erreurs : q03↔q04, q06, q08 et q10. Par exemple, q03 (« Quelle est la différence entre le surapprentissage et le sous-apprentissage ? », étiquette de référence `concept`) avait q04 (« Comment un ensemble d’entraînement qui sous-représente certains groupes peut-il entraîner des résultats injustes ? », étiquette de référence `ethics`) comme plus proche voisin, avec une similarité cosinus de 0,581, et q04 renvoyait à q03. Les deux questions portent sur la façon dont un modèle apprend à partir des données ; un lecteur pourrait donc contester les étiquettes.

Choisissez l’une de vos propres erreurs et posez-vous trois questions : le *modèle* a-t-il tort, l’ *étiquette* est-elle discutable, ou les *données* sont-elles trop limitées pour que la méthode trouve un meilleur voisin ? Écrivez une phrase pour chacune. Seule la première correspond à une erreur du modèle.

## Comment interpréter les résultats

* **Un score est un compte rapporté à un dénominateur.** « 15 sur 20 » signifie que, pour 15 des 20 questions, le plus proche voisin avait la même étiquette.
* **Chaque `ERR` ligne** indique la question, son plus proche voisin et la similarité cosinus. Vérifiez l’étiquette de référence du voisin.
* **Le script se termine volontairement par un avertissement:** il s’agit d’une seule exécution sur un tout petit ensemble, qui ne permet pas de savoir quelle méthode est meilleure.

## Exercices

1. **Modifier le vocabulaire.** Dans `embedding_tools.py`, trouvez `tokenize` et faites-lui supprimer les mots `the`, `a`, `is`, `how` et `i`. Exécutez les tests hors ligne, puis l’atelier. Le score du sac de mots a-t-il changé ? Indiquez-le avec son dénominateur.
2. **Écrire une nouvelle paire.** Ajoutez une neuvième paire à `pairs.json` dont vous pensez que le sac de mots se trompera et que l’embedding traitera correctement. Lancez l’atelier. Votre prédiction était-elle juste ?
3. **Modifier l’étiquette.** Copiez `support_questions.json` dans un nouveau fichier, modifiez une étiquette de référence qui vous semble discutable, puis exécutez avec `--questions your-file.json`. Comment le score a-t-il évolué et qu’est-ce que cela vous apprend sur un score calculé sur 20 éléments ?
4. **Utiliser `--limit`.** Exécutez avec `--limit 10`. Pourquoi un score sur 10 n’est-il pas comparable à un score sur 20 ?
5. **Essayer l’autre modèle.** Si vous disposez de 5773 Mo d’espace disque, exécutez `--list` puis l’alias 8b avec `--consent-download`. Comparez les *types* d’erreurs. Ne comparez jamais un vecteur d’un modèle avec un vecteur d’un autre.

## Limites honnêtes

* **20 questions, c’est bien trop peu pour constituer un benchmark.** Une réponse correcte de plus ou de moins fait varier le score de 5 points de pourcentage. Les questions ont été rédigées par les mêmes auteurs que les étiquettes.
* **Une seule exécution ne prouve pas quelle méthode est la meilleure.** Le résultat dépend de ce modèle, de ces données et de cet ordinateur.
* **Le sac de mots utilisé ici est la référence la plus simple possible.** Une meilleure référence (par exemple, qui accorderait plus de poids aux mots rares) pourrait obtenir de meilleurs résultats, mais nous n’en avons pas testé.
* **Les vecteurs de modèles différents ne peuvent pas être comparés** entre eux, car leurs nombres n’ont pas la même signification.
* **Données fictives uniquement.** Ne collez pas dans un modèle les messages de vrais apprenants ni aucune information confidentielle, sauf si vous en avez le droit. Les invites restent sur votre ordinateur, car le script n’effectue aucun appel réseau pour intégrer le texte. Le téléchargement du modèle utilise le réseau, et le SDK peut tout de même contacter le réseau pour ses propres composants. Nous n’avons pas inspecté le trafic réseau.
* **Vérifiez la licence.** Le laboratoire n’accepte que les modèles dont les métadonnées indiquent `apache-2.0` ou `mit`. Les métadonnées correspondent à la déclaration de l’éditeur.

## Coût et sécurité

| Élément | À quoi s’attendre |
|---|---|
| Coût | aucun. Pas de compte, pas de clé, pas de service hébergé |
| Téléchargement | une seule fois, environ 495 Mo pour `qwen3-embedding-0.6b` (environ 511 Mo sur le disque lors de notre essai) |
| Mémoire | environ 1,6 Go au pic de consommation lors de notre essai |
| Temps processeur | de 32 à 53 secondes pour intégrer 36 phrases lors de nos quatre essais |
| Emplacement du modèle | dans un dossier de cache portant le nom du laboratoire : `.ai-for-beginners-x4` dans votre dossier utilisateur, si vous ne transmettez pas `--cache-dir` |
| Comment le supprimer | fermez tous les programmes qui l’utilisent, puis supprimez ce dossier. Sous Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. Sous macOS ou Linux : `rm -rf ~/.ai-for-beginners-x4`. Vérifiez d’abord le chemin, car la suppression est irréversible |

## Dépannage

| Ce que vous voyez | Pourquoi cela se produit | Que faire |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Ou pip affiche `Ignoring foundry-local-sdk: markers ...` | Votre version de Python est plus récente que celles prises en charge par le SDK | Créez un environnement virtuel avec Python 3.11 à 3.14, puis réinstallez |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | Le SDK est absent de l’environnement qui exécute le script | Installez les dépendances dans cet environnement |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | L’alias est mal orthographié ou votre catalogue ne le répertorie pas | Exécutez `--list` et copiez-en un alias. Rien n’a été téléchargé |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Il s’agit de l’étape de consentement, pas d’une erreur | Acceptez avec `--consent-download` |
| `cached: False` alors que vous avez déjà téléchargé le modèle | Le SDK a recherché le modèle dans un autre dossier | Ajoutez `--cache-dir <folder with your downloaded models>` |
| L’exécution prend une minute ou plus | L’intégration sur un processeur est lente, et un ordinateur occupé l’est encore plus | Patientez et fermez les programmes dont vous n’avez pas besoin |
| Vos scores diffèrent des exemples | Une autre version du SDK, d’autres fichiers de modèle ou un autre matériel | Comparez les nombres *avec leurs dénominateurs* et les types d’erreurs |

## Différences entre les plateformes

Selon la documentation de Microsoft, Foundry Local prend en charge Windows, macOS (avec puce Apple) et Linux. **Nous avons exécuté ce laboratoire sur un ordinateur portable Windows 11 x64, avec le modèle sur le processeur.** Nous ne l’avons pas exécuté sur macOS ou Linux, et nous n’avons pas utilisé les variantes GPU ou NPU. Le laboratoire demande volontairement la variante CPU afin que chaque apprenant obtienne le même type d’exécution.

La page Microsoft Learn « Générer des embeddings de texte avec Foundry Local » présente une méthode plus récente pour lire un embedding (une `embedding.dimensions` propriété). Cette propriété n’existe pas dans la version épinglée du SDK, 2.4.1 ; ce laboratoire décode donc lui-même les nombres bruts dans `01_compare_embeddings.py`. Si vous passez à une version plus récente du SDK, exécutez de nouveau les tests hors ligne et le laboratoire.

## Ce que nous avons testé, et ce que nous n’avons pas testé

| Élément | Méthode | État |
|---|---|---|
| Mathématiques, sac de mots, plus proche voisin, notation, mise en forme, adaptateur SDK avec un faux SDK, flux de consentement, documents | Les tests hors ligne, sans SDK ni modèle : `python -W error -m unittest discover -s tests`, sous Windows 11 x64 | Exécutés : 70 tests réussis avec Python 3.11.18, 3.12.16, 3.13.14 et 3.14.10 |
| Le modèle réel | Le script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: quatre exécutions, la première avec le téléchargement | Exécuté |
| `--list`, l’alias inconnu et la branche de consentement (dossier de cache vide, rien n’a été téléchargé) | Python 3.13.14 | Exécuté |
| Le modèle 8b | | **Non exécuté** |
| macOS, Linux, GPU et NPU | | **Non exécuté** |
| SDK 2.5.0 | | **Non exécuté** |
| Les commandes bash de ce README | | **Non exécutées** |
| Les vérifications préalables du cours sur ce modèle | Les vérifications du catalogue ont réussi ; les vérifications en direct ne s’appliquent pas à un modèle d’embedding (voir la remarque ci-dessus) | Partiellement exécuté |

## Exécuter les tests hors ligne

```powershell
python -W error -m unittest discover -s tests
```

Ils ne nécessitent ni SDK ni modèle, et prennent moins d’une seconde.

## Pour aller plus loin

Si vous souhaitez essayer plutôt un modèle hébergé, consultez la [ressource complémentaire Microsoft Foundry](../X3-Foundry/README.md). Cette solution nécessite un abonnement Azure et peut entraîner des frais ; ce laboratoire n’en dépend pas. Pour exécuter localement un petit modèle de clavardage, consultez la [ressource complémentaire Foundry Local](../X2-FoundryLocal/README.md).

## Fichiers de ce dossier

| Fichier | Description |
|---|---|
| `README.md` | Ce laboratoire |
| `01_compare_embeddings.py` | Le script en ligne de commande et l’adaptateur Foundry Local |
| `embedding_tools.py` | Le code utilitaire : cosinus, sac de mots, plus proche voisin, notation, mise en forme |
| `support_questions.json` | Les 20 questions fictives et leurs étiquettes de référence (le même fichier que dans X2) |
| `pairs.json` | Les 8 paires de phrases fictives |
| `requirements.txt` | Le SDK épinglé |
| `tests/test_tools.py` | Tests hors ligne du code utilitaire et des données |
| `tests/test_lab.py` | Tests hors ligne du script, avec un faux SDK |
| `tests/test_docs.py` | Tests hors ligne qui assurent la cohérence entre ce README et le code |

## Références

* [Générer des embeddings de texte avec Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Qu’est-ce que Foundry Local ?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Référence du SDK Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Leçon 14 : embeddings](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->