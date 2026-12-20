# Vérificateur de compatibilité Python

Utilisez ce dossier pour répondre à une question avant de modifier une version de Python dans
le cours : **peut-on installer chaque fichier d’exigences d’une voie à partir de wheels avec
cette version de Python?**

Le vérificateur interroge le résolveur de pip. Il n’installe aucun paquet, ne compile
rien à partir des sources et n’exécute aucun code de notebook. Un ordinateur équipé d’une seule version de Python
peut donc évaluer Python 3.11, 3.12, 3.13, 3.14 et 3.15 sous Windows et
Linux. La version cible de Python n’est qu’un nombre transmis à pip.

> **Brouillon à examiner par le responsable de maintenance.** Rien dans ce dossier ne s’exécute dans CI. Le
> flux de travail dans `ci-draft/` est volontairement conservé en dehors de `.github/` .

## Contenu de ce dossier

| Chemin | Utilité |
|---|---|
| `check_lane.py` | Le vérificateur. Il utilise uniquement la bibliothèque standard de Python. |
| `lanes.json` | Définitions des voies, ensembles d’exigences, plateformes et liste des échecs attendus. |
| `fixtures/` | Exécutions enregistrées du résolveur, afin que les tests et `--from-fixtures` fonctionnent hors ligne. |
| `tests/` | Tests unitaires hors ligne. Ils ne lancent jamais pip. |
| `ci-draft/lane-checks.yml` | Brouillon de flux de travail GitHub Actions, inactif. |

## Exécuter une voie

1. Depuis la racine du dépôt, créez un petit environnement pour le vérificateur. Utilisez
   Python 3.10 ou une version ultérieure : les tests unitaires réussissent avec 3.10, 3.11, 3.12, 3.13, 3.14
   et 3.15 ; les versions antérieures n’ont pas été testées. La version de Python de la voie n’a pas besoin
   d’être installée.

   ```powershell
   python -m venv .venv-compat
   ```

   Sous Linux ou macOS, utilisez `python3 -m venv .venv-compat`, puis exécutez
   `./.venv-compat/bin/python` là où les commandes ci-dessous indiquent
   `.\.venv-compat\Scripts\python.exe`. Le vérificateur a besoin de l’option `--report`
   de pip et n’a été testé qu’avec pip 26.1 et 26.3 ; utilisez donc pip 26 ou une version ultérieure.

2. Vérifiez une voie ou toutes les voies :

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Consultez la ligne d’état pour chaque fichier d’exigences ((voir le tableau ci-dessous)). Le
   code de sortie est `0` si chaque fichier est résolu ou constitue un échec attendu, `1`
   si la vérification d’une voie a échoué et `2` si le problème vient de l’outil,
   de l’index ou `lanes.json`. `2` ne constitue pas une preuve concernant la voie : relancez la commande.

pip lit l’index des paquets à partir de **votre propre configuration pip**. Le vérificateur
n’accepte aucune option d’index, n’affiche jamais l’adresse de l’index et ne l’écrit jamais
dans un fichier. N’ajoutez aucune adresse d’index, aucun jeton ni aucun identifiant à un
fichier de ce dossier.

## Lire le résultat

| État | Signification |
|---|---|
| `RESOLVES` | pip a trouvé un wheel pour chaque paquet sur cette version de Python et cette plateforme. |
| `NO WHEEL FOR <platform>` | Au moins une exigence ne possède aucun wheel installable. Les lignes de blocage indiquent le paquet, la version et la raison (par exemple `Requires-Python`, aucun wheel pour cette balise, ou seulement une version candidate). |
| `CONFLICT` | Chaque paquet possède un wheel, mais les versions épinglées ne peuvent pas toutes être satisfaites ensemble. Les paquets en conflit sont nommés. |
| `EXPECTED-FAIL` | L’ensemble échoue comme `lanes.json` prévu, et la raison est indiquée. |
| `UNEXPECTED-PASS` | Un ensemble répertorié comme échec attendu est maintenant résolu. Retirez-le de `expected_fail` et réjouissez-vous. |
| `ERROR` | L’outil ou l’index a rencontré un problème ((délai d’attente dépassé, erreur HTTP)). Réessayez. |

Le tableau des paquets répertorie chaque paquet résolu, avec sa version et sa balise de wheel.
Un `*` indique qu’un paquet est indiqué dans le fichier d’exigences. Les autres ont été
ajoutés en tant que dépendances.

Un blocage marqué `(needed by <package>)` est une dépendance satisfaite par pip via
un autre paquet. La note de pip sur les versions ignorées n’indique pas à quel projet
appartient chaque version ; le vérificateur n’utilise donc pas cette note pour ce type de blocage,
ni pour aucun blocage détecté lors d’une exécution avec plusieurs exigences. Il indique
`no-wheel` sauf si pip précise lui-même que le paquet nécessite une version différente de
Python. Le vérificateur n’utilise cette note que lorsqu’il interroge pip sur une seule exigence
à la fois. C’est pourquoi `--no-diagnose`, qui ignore ces exécutions portant sur une seule exigence,
indique qu’un paquet dont la version la plus récente nécessite une autre version de Python est `no-wheel`.

Pour obtenir le tableau complet pour une version de Python, vérifiez directement un fichier d’exigences :

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Pour remplir une matrice de plusieurs versions de Python et plateformes (cela prend un certain temps ;
`--record` enregistre chaque cellule et `--reuse` ignore les cellules déjà enregistrées):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Utilisez `--list` pour afficher tous les ensembles d’exigences, toutes les plateformes et toutes les voies.

## Fonctionnement

Pour chaque cellule ((un ensemble d’exigences, une version de Python, une plateforme)) le vérificateur exécute

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

et lit le rapport JSON dans la sortie de pip. Rien n’est installé, et le
rapport (qui contient les adresses de téléchargement) est épuré en mémoire ; ces
adresses ne sont donc jamais écrites dans un fichier.

- **Pourquoi c’est économique:** l’index fournit les métadonnées des paquets, donc pip ne
  télécharge pas les gros wheels pour les résoudre.
- **Pourquoi `--only-binary=:all:`:** le cours ne devrait pas compiler de paquets sur l’ordinateur portable d’un
  apprenant. Un paquet qui n’existe qu’en version source est considéré comme « sans wheel ».
- **Marqueurs d’environnement:** le vérificateur indique à pip quelles valeurs de `sys_platform`,
  `os_name` et valeurs similaires s’appliquent à la plateforme cible. Seuls les marqueurs
  répertoriés dans `allowed_marker_overrides` peuvent être remplacés.
- **Lignes ignorées:** si le marqueur propre à une ligne est faux pour la version de Python cible (par
  exemple `foundry-local-sdk>=2.5.0; python_version < "3.15"` vérifié sur la version 3.15),
  pip ignore la ligne sans erreur. Le vérificateur affiche un `note:` pour chaque ligne
  ignorée, afin qu’un marqueur ne puisse pas masquer accidentellement l’absence d’un wheel. Pour que
  pip échoue explicitement, conservez une limite inférieure simple et n’ajoutez pas de marqueur.
- **Trouver le coupable:** lorsqu’un fichier entier échoue, le vérificateur teste chaque
  exigence seule, retire celles qui échouent, puis résout à nouveau les autres.
  C’est ainsi qu’une exécution de voie peut nommer plusieurs blocages (et qu’un véritable conflit
  est distingué d’un wheel manquant).
- **Versions préliminaires:** si seule une version préliminaire peut être installée, l’état
  est `NO WHEEL` sauf si l’ensemble demande des versions `pre` dans `lanes.json`.

### Plateformes

| Nom dans `lanes.json` | Description |
|---|---|
| `win_amd64` | Windows en x86-64. |
| `manylinux2014_x86_64` | Linux avec la balise de wheel commune la plus ancienne. |
| `manylinux_2_28_x86_64` | Linux avec une glibc récente. Utilisez celle-ci pour les voies Linux : NumPy 2.3 et les versions ultérieures ne publient que des wheels `manylinux_2_27` et `manylinux_2_28` ; par conséquent, `manylinux2014_x86_64` produit pour ces versions de faux résultats « sans wheel ». |
| `macosx_14_0_arm64` | macOS sur Apple silicon. |

## Modifier une voie

Tout se trouve dans `lanes.json`.

1. Pour ajouter un ensemble d’exigences, ajoutez une entrée sous `requirement_sets`. Indiquez
   un fichier (`"file": "requirements.txt"`), la `pip:` liste d’un fichier conda
   (`"file": "environment.yml", "section": "pip"`)ou les lignes directement
   (`"inline": ["numpy>=2"]`).
2. Pour l’utiliser dans une voie, ajoutez son nom à la `sets`de la voie. Ces ensembles doivent être résolus.
3. Pour consigner un problème connu, déplacez l’ensemble vers `expected_fail` avec les
   paquets et une raison d’au moins une phrase :

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Relancez la voie. Lorsqu’un blocage disparaît, vous verrez `UNEXPECTED-PASS`,
   ce qui indique qu’il faut mettre à jour `lanes.json` et le plan.

## Enregistrer les exécutions pour les tests

Les fixtures contiennent les réponses du résolveur, toutes les adresses étant supprimées. Pour chaque exécution de pip,
une fixture conserve les lignes d’exigences, le code de sortie, le texte d’erreur de pip et
un rapport épuré : nom du paquet, version, nom du fichier wheel et indication précisant s’il était
demandé, retiré ou limité par `Requires-Python`. Elle ne conserve aucune adresse de téléchargement,
aucune empreinte de fichier, aucune adresse d’index ni aucun chemin local. Réenregistrez-les
après avoir modifié `lanes.json` ou un fichier d’exigences :

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Relancez-les sans pip ni réseau :

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Une fixture est « obsolète » lorsque les lignes d’exigences, la version de Python, la
plateforme ou les remplacements de marqueurs ont changé. Le vérificateur le signale au lieu de
deviner.

## Exécuter les tests

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Les tests sont hors ligne. Ils vérifient également qu’aucun fichier distribué ne contient d’URL, de
lien de téléchargement, d’empreinte de fichier ou de chemin local.

## Ce que le vérificateur ne peut pas déterminer

- **Paquets Conda.** `pytorch`, `torchvision` et `opencv` dans les fichiers conda
  ne sont pas des paquets pip et ne sont pas vérifiés. L’ensemble
  `conda-pins-proxy` interroge uniquement pip au sujet des mêmes versions épinglées,
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` et ainsi de suite). Les compilations conda
  sont distinctes ; considérez donc cet ensemble comme une indication, et non comme une preuve.
- **Si le code s’exécute.** Un ensemble résolu peut tout de même échouer à l’importation ou à l’exécution
  au moment de l’exécution. Utilisez `etc/notebook-tests` pour exécuter les notebooks.
- **La réalité en amont.** Le résultat décrit l’index de paquets que votre pip
  est configuré pour utiliser. Un wheel plus récent peut exister sur un autre index, et un index
  peut être en retard sur le registre public.
- **CI public.** Les exécuteurs hébergés par GitHub utilisent le registre public. Une exécution réussie
  indique ce que le registre public fournit. Elle ne prouve pas que l’index
  de votre propre machine fournit les mêmes fichiers.
- **Paquets installés depuis Git.** Les lignes d’exigences contenant des URL ou des chemins sont
  refusées volontairement, afin qu’un fichier d’exigences ne puisse pas diriger le vérificateur vers un autre index.

Si vous interrompez une exécution avant la fin, supprimez le dossier `.compat-check-work` qu’elle laisse
derrière, ou choisissez un autre emplacement avec `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->