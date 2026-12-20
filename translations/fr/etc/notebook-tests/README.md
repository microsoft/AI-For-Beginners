# Exécution reproductible des notebooks

Ce lanceur aide les contributeurs à montrer quelles cellules de notebook ont réellement été exécutées, avec
quelle révision du code source et quel environnement Python. Il enregistre des copies exécutées des notebooks
et un rapport JSON sans remplacer les notebooks sources.

Une exécution réussie ne prouve pas la qualité du modèle. Examinez les objectifs
d’apprentissage, la méthode d’évaluation et les résultats mesurés, ainsi que le rapport
d’exécution. Les dossiers de traduction sont toujours exclus.

## Préparer un environnement isolé

Utilisez la version de Python prise en charge par la leçon que vous examinez. Un environnement
virtuel sépare ses paquets de ceux des autres leçons et de ceux de votre système
Python. Installez d’abord les dépendances compatibles avec la leçon, puis les outils
du harnais depuis ce dossier.

Par exemple, depuis la racine du dépôt dans PowerShell :

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Pour les installations, utilisez la source de paquets ou le mécanisme de routage approuvé par votre organisation.
Ne mettez pas d’URL de dépôts de paquets internes ni d’identifiants dans les fichiers requirements.
Le lanceur n’installe pas de paquets et ne télécharge pas le code des PR à votre place.

Les outils du harnais n’incluent ni PyTorch, ni TensorFlow, ni jeux de données, ni poids de modèles.
Utilisez un environnement distinct pour chaque ensemble de dépendances incompatible. Ne mélangez pas
les environnements TensorFlow et PyTorch des leçons simplement pour exécuter toutes les suites en une seule
commande.

## Exécuter un notebook complet

Examinez d’abord le code du notebook : son exécution peut télécharger des données, créer des fichiers dans
le répertoire de la leçon et accéder à votre environnement. Le lanceur n’est pas un bac à sable.
Chaque notebook utilise un nouveau noyau avec le même exécutable Python que celui qui lance
le lanceur, quel que soit le nom de noyau enregistré dans le notebook.

La racine source peut être cette copie de travail ou une copie distincte de la révision exacte de la PR
Choisissez un nouveau répertoire de preuves **en dehors de** cette copie de travail :

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Utilisez `--notebook` plusieurs fois pour exécuter plusieurs notebooks. Vous pouvez aussi sélectionner
une suite prédéfinie :

| Suite | Couverture du code source | PR associée |
|---|---|---|
| `nlp` | Sept notebooks NLP avec PyTorch, dont GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | DQN sur CartPole | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | NER avec PyTorch | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Introduction à Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Plongements Gensim | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Ces suites indiquent des chemins, et non des implémentations approuvées ou fusionnées. Un notebook
absent de la copie de travail sélectionnée échoue explicitement au lieu d’être ignoré.
Pointez `--root` vers la copie de travail de la PR examinée appropriée lors du test d’un ajout.
Conservez le script du harnais sur cette branche et exécutez-le sur cette source distincte :

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` est une limite en secondes **par cellule**, y compris l’entraînement/et le téléchargement
des cellules. Une erreur ou un dépassement de délai entraîne une sortie de commande non nulle et conserve le
notebook exécuté partiellement. Les répertoires de preuves existants ne sont jamais écrasés.
Les balises de notebook telles que `skip-execution` ou `raises-exception` ne masquent pas les échecs.

## Interpréter honnêtement les résultats des tests rapides

Un test rapide n’exécute que les premières cellules de code non vides. Il peut rapidement révéler une
erreur d’importation ou de configuration, mais ne permet pas d’établir que l’entraînement,
l’évaluation ou les exercices suivants fonctionnent.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Le rapport indique `smoke_passed`, jamais `passed`, même si le notebook est plus court
que la limite du test rapide. Une exécution complète n’accepte jamais `--max-cells`. Aucun des deux modes
ne réécrit silencieusement les modèles, ne réduit le nombre d’époques et ne remplace les ressources indisponibles.

## Interpréter les éléments probants

Lisez `report.json` avec les notebooks exécutés sous `notebooks/`.
Les rapports comprennent la révision Git et l’indicateur de modifications locales, les hachages SHA-256 du code source, la version de l’exécutable
Python/, les versions des paquets installés, la graine demandée, l’appareil/et le nombre de cellules, le temps écoulé, la cohérence des dépendances et les erreurs d’exécution.
les décomptes de cellules, le temps écoulé, la cohérence des dépendances et les erreurs d’exécution.

Le lanceur efface les sorties enregistrées avant l’exécution, exige que `pip check` réussisse,
utilise par défaut des paramètres CUDA visibles par le processeur et initialise Python ainsi que les paquets
NumPy/et PyTorch installés avant chaque notebook. Utilisez `--device auto` pour conserver la visibilité du processeur graphique de votre
environnement et `--seed` pour modifier la graine initiale. Le code du notebook
peut remplacer ces paramètres ; documentez son comportement. Les graines aléatoires seules ne
garantissent pas des résultats identiques d’un matériel, d’une version de paquet ou d’un jeu de données à l’autre.

Pour assurer la reproductibilité, utilisez une copie de travail propre et conservez la spécification
de l’environnement compatible ainsi que l’inventaire des versions. Un indicateur de modifications locales avertit que
le commit seul ne permet pas de reproduire le code source : conservez également le correctif examiné.
Les inventaires de paquets contiennent les noms et les versions,/et non les URL de registres privés.
Les sorties exécutées et les messages d’erreur peuvent encore contenir des informations sensibles ;
examinez les artefacts avant de les partager.

Utilisez ces vérifications supplémentaires pour les contributions examinées :

| Domaine | Éléments à examiner au-delà d’une exécution réussie |
|---|---|
| Dépendances NLP | Version de Python prise en charge, résolution propre des dépendances, modèles réellement utilisés et éventuels téléchargements omis de vecteurs préentraînés. Une exécution modifiée ou partielle n’est pas une exécution complète inchangée. |
| DQN | Entraînement/récompenses d’évaluation, nombre d’épisodes, graine et temps d’exécution mesuré sur processeur. Ne déduisez pas la convergence de l’absence d’exceptions. |
| NER | Traitement cohérent des balises BIO invalides/ou orphelines entre le décodeur d’entités et l’évaluation ; un petit exemple explicite ainsi que des scores au niveau des entités sur des données réservées à cet effet. |
| Lightning | Appels réels des boucles d’entraînement, de validation et de test ; journalisation et/sortie de visualisation. `trainer.fit(...)` ne sollicite pas la boucle de test. |
| Gensim | Articles ne contenant que des éléments inconnus, création de lots vides et plongements initiaux indépendants pour chaque comparaison. |

Le lanceur consigne ce qui s’est passé ; il ne certifie pas automatiquement ces
vérifications scientifiques et ne déclare pas sûres les combinaisons de paquets non prises en charge.

## Tester le harnais

Les tests du lanceur exécutent de minuscules notebooks générés dans des dépôts Git temporaires.
Des tests supplémentaires de la logique des leçons chargent les définitions réelles des notebooks d’introduction à
PyTorch et sur les algorithmes génétiques, en utilisant au besoin des substituts légers de tenseurs
lorsque nécessaire. Ils nécessitent les dépendances du harnais, mais aucun paquet de ML,
jeu de données ni téléchargement de modèle.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Les tests couvrent la préservation de la source, la sélection de l’interpréteur et du/répertoire de travail,
les noyaux neufs, les échecs et dépassements de délai visibles des cellules, les notebooks manquants, les rapports explicites
de tests rapides, les conflits de dépendances et les chemins exclus.
Les vérifications des leçons portent sur la mise à jour du gradient des paramètres/et le retour arrière pour le problème des N reines, ainsi que sur
la sortie des modèles de segmentation PyTorch. Pour ce dernier point, elles lisent le
code source du notebook et vérifient que les modèles renvoient des scores bruts, comme l’attendent la fonction de perte et
le seuil du masque. Elles n’établissent ni l’exécution réelle de PyTorch ni la
convergence de l’entraînement.

Les tests de régression des fonctions auxiliaires NLP et de NER nécessitent également NumPy parmi les dépendances de la leçon,
mais pas PyTorch, TensorFlow, de jeux de données ni de téléchargements de modèles :

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Ils chargent les fonctions auxiliaires réelles et les cellules de préparation et/d’évaluation
des notebooks. Des substituts légers du framework vérifient les pertes pondérées par échantillon, les jetons inconnus,
les séparations de phrases réservées à l’évaluation et les masques de remplissage ; l’exécution complète du framework
reste une étape de validation distincte.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->