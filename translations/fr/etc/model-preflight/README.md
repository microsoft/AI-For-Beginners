# Vérifications préalables des modèles

Deux petites vérifications qui aident un contributeur à montrer, preuves datées à l’appui, qu’un
modèle peut être utilisé dans une leçon. Exécutez-en une avant que l’exemple qui dépend d’un modèle
soit fusionné ou publié, et conservez son résultat avec la demande de fusion.

| Outil | Question à laquelle il répond | Fichier |
|---|---|---|
| Vérification préalable du cycle de vie | Ce modèle cloud, à cette version, dans cette région et avec ce type de déploiement précis, est-il toujours proposé six mois calendaires après la date de révision ? | `lifecycle_preflight.py` |
| Vérification préalable de Foundry Local | Cet alias Foundry Local peut-il être utilisé dans une leçon sur une machine dotée du SDK épinglé ? | `foundry_local_preflight.py` |

Les deux outils utilisent uniquement la bibliothèque standard Python. Chacun est composé de
fonctions simples qui prennent une date de référence et des données, puis renvoient une décision avec
ses motifs, ainsi qu’une interface en ligne de commande légère. La vérification préalable du cycle de vie lit deux fichiers JSON
que vous lui fournissez et n’effectue aucun appel réseau. La vérification préalable de Foundry Local lit
les fichiers de catalogue enregistrés ; seul le `--live` test facultatif utilise le SDK installé.
Aucun des deux outils ne télécharge de modèle ni ne démarre le service Foundry Local.

| Code de sortie | Décision | Signification |
|---|---|---|
| 0 | ACCEPTED | Tous les éléments ont satisfait à toutes les règles. |
| 1 | REJECTED | Au moins une règle a rejeté un élément. |
| 2 | NOT EXECUTED | Rien n’a été prouvé : il n’y avait ni données, ni outils, ni connexion. Ce n’est ni un échec ni une approbation. Une ligne de commande impossible à analyser se termine également avec le code 2. |

Chaque outil affiche son résultat JSON sur stdout et un bref résumé sur stderr. Dans
PowerShell, lisez le code de sortie avec `$LASTEXITCODE`. `--output PATH` écrit aussi
le JSON dans un fichier UTF-8.

Un résultat accepté est un relevé daté, pas une garantie. Les fournisseurs peuvent modifier un
calendrier, y compris en procédant à un retrait d’urgence. Réexécutez la vérification préalable
avant la fusion et avant la publication, puis chaque mois, et immédiatement
après un avis relatif au cycle de vie. Il n’existe délibérément aucune liste de modèles « sûrs » : les
preuves sont la décision. Les vérifications préalables ne contrôlent ni les autorisations, ni les quotas,
ni les connexions, ni la prise en charge des outils par un déploiement cloud.

## Exécuter les tests

Depuis la racine du dépôt :

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Les tests ne nécessitent ni réseau, ni abonnement Azure, ni Foundry Local. Ils utilisent
les fichiers de `fixtures/` et des doublures de test, et échouent si une vérification préalable ouvre une
connexion réseau. Ils réussissent avec Python 3.10, 3.11, 3.12, 3.13, 3.14 et 3.15.2
(exécutés uniquement sur Windows, le 2026-12-12). Certains tests créent des dossiers temporaires `scratch-*`
à côté des fichiers de test et les suppriment ; effacez ceux qui subsistent après une
exécution interrompue.

## Vérification préalable du cycle de vie

### Ce qu’elle décide

Pour chaque exemple livré, la vérification préalable prend le tuple modèle, version exacte,
emplacement, type de déploiement et politique de mise à niveau, et le compare à un enregistrement de cycle de vie.
Les dépendances cachées (un évaluateur, un modèle d’outil, une définition d’agent ou un
routeur) sont soumises aux mêmes règles, et une dépendance qui échoue entraîne le rejet de l’exemple. Un
nom de déploiement ou une variable d’environnement ne constitue pas l’identité d’un modèle : indiquez
à quoi cela correspond.

La date limite est la date de référence plus six mois calendaires, ramenée au dernier jour
du mois : le 2026-12-11 donne le 2027-06-11 et le 2026-08-31 donne le 2027-02-28. Un
exemple n’est accepté que si les dates de dépréciation et de retrait sont toutes deux
strictement postérieures à la date limite. Un jalon à la date limite entraîne un rejet. Après le
retrait, les requêtes au modèle renvoient `410 Gone`.

L’outil applique le principe du refus par défaut. Un rejet relève de l’un de ces deux types :

| Type | Quand | Ce que le contributeur peut faire |
|---|---|---|
| exclu | Les preuves indiquent que le modèle ne convient pas : phase préliminaire, obsolète, en cours de dépréciation, dépréciée ou retirée, jalon situé dans la période, ou politique de mise à niveau ou déploiement susceptible d’aboutir à une autre version. | Choisir un autre modèle. |
| non vérifié | Les preuves sont absentes, périmées, contradictoires ou concernent une autre région, un autre type de déploiement ou une autre version, ou une date est seulement une borne inférieure qui n’est pas postérieure à la date limite. | Corriger les preuves ou ne proposer que l’exercice local. |

### Bornes inférieures et phases

Un enregistrement peut indiquer une date comme borne inférieure, c’est-à-dire « pas avant ». Une borne inférieure
postérieure à la date limite est acceptée ; si elle se situe à cette date ou avant, le résultat est non vérifié, car
la date réelle n’est pas connue comme étant postérieure. Les bornes inférieures ne sont autorisées que si
l’enregistrement indique que `cloud` est `public` et que `fine_tuned` est `false`. La décision de savoir si un
éditeur respecte un cycle de vie exceptionnel appartient à la personne chargée de la révision, pas à
l’outil.

Ne déduisez pas une borne inférieure à partir du seul calcul de la politique. La date de retrait publiée
pour `gpt-5.2` la version `2025-12-11` est le 2027-06-08, soit trois jours avant
la date de version plus 18 mois (2027-06-11), de sorte qu’une date calculée à partir de la
politique peut être postérieure à la date réelle. N’indiquez une borne inférieure que si un
document la garantit, et mentionnez ce document dans les preuves.

Seul `GenerallyAvailable` (ou `GA`) est accepté. L’API Models peut aussi signaler
`Stable`, que la vérification préalable considère comme non vérifié : confirmez la phase dans le calendrier de
retrait et consignez `GenerallyAvailable` avec les preuves.

### Entrées

Deux fichiers JSON. Les données de test dans `fixtures/lifecycle/` présentent tous les champs.

L’inventaire est un objet avec une `samples` liste (une liste simple fonctionne également), un élément
pour chaque exemple livré :

| Champ | Signification |
|---|---|
| `sample_path` | Le fichier du notebook, du script ou de la leçon qui utilise le modèle. |
| `publisher` | Facultatif. L’éditeur du modèle. |
| `model` | Le nom du modèle tel que publié par le fournisseur. |
| `version` | La version exacte examinée. `latest`, `default`, `auto` et une valeur vide sont rejetés. |
| `location` | La région Azure du déploiement. |
| `deployment_type` | La référence SKU du déploiement, par exemple `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` est également accepté). Une politique susceptible de faire passer le déploiement à une autre version est rejetée. |
| `resolved_version` | Facultatif. La version actuellement proposée par le déploiement. Une valeur différente de `version` est rejetée, car l’alias a changé. |
| `dependencies` | Facultatif. Les dépendances cachées, chacune avec un `role` et les mêmes champs de tuple, par exemple un modèle d’évaluation. |

Les données de cycle de vie sont un objet avec une `records` liste (une liste simple fonctionne également)
et `authenticated`:

| Champ | Signification |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Le tuple décrit par l’enregistrement. Un enregistrement portant sur une autre région ou un autre type de déploiement ne constitue pas une preuve pour celui-ci. |
| `cloud`, `fine_tuned` | Les deux sont nécessaires pour autoriser une borne inférieure : `public` et `false`. |
| `stage` | `GenerallyAvailable` ou `GA` est accepté. `Preview` et `Legacy` sont exclus, tout comme `Deprecating`, `Deprecated` et `Retired`. |
| `deprecation_date`, `retirement_date` | Une date telle que `2027-06-08` ou une date et une heure. Une valeur absente ou invalide n’est pas vérifiée. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` lorsque la date n’est qu’une borne inférieure. |
| `deprecation_evidence`, `retirement_evidence` | Texte indiquant la provenance de chaque date. Obligatoire. |
| `sources` | Au moins une source : un lien vers la documentation ou la commande exécutée. |
| `checked_utc` | La date UTC à laquelle les données ont été lues. Une vérification datant de plus d’un mois calendaire par rapport à la date de référence est périmée. |
| `authenticated` | Déclaré par l’utilisateur : la vérification préalable ne peut pas le contrôler. `false` signifie que les données ont été exportées sans connexion ; ce n’est pas une preuve et l’exécution est NOT EXECUTED. |

### Lancer l’outil

Passez `--reference-date` pour que le résultat reste identique quel que soit le jour ; omettez-le
pour utiliser la date du jour en UTC.

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

L’inventaire de régression contient `gpt-5.2` version `2025-12-11`, `gpt-4o-mini`
version `2024-07-18` et un modèle Mistral dont la dépréciation figure uniquement dans une note de bas de page du
calendrier. À cette date, les trois sont rejetés :

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

Les données exportées sans connexion ne constituent pas une preuve. L’exécution est NOT
EXECUTED et n’effectue aucun appel réseau :

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Pour examiner vos propres exemples, indiquez vos propres fichiers à la même commande :

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Un inventaire vide, un fichier absent ou illisible et un fichier de cycle de vie sans
enregistrement donnent également NOT EXECUTED, car rien n’a été vérifié.

### Lire le résultat

Chaque exemple reçoit un enregistrement de révision dans la liste JSON `review_records` . Collez
l’enregistrement dans la demande de fusion.

| Champ de l’enregistrement de révision | Clé JSON |
|---|---|
| Chemin de l’exemple | `sample_path` |
| Modèle et version | `model`, `version` et `resolved_version` |
| Emplacement | `location` et `deployment_type` |
| Phase | `stage` |
| Preuves des deux jalons | `deprecation.evidence` et `retirement.evidence`, chacun avec son `date` et son `basis` (`exact` ou `lower_bound`) |
| Sources | `sources` |
| Date de vérification UTC | `checked_utc` |
| Réviseur | `reviewer` |
| Date limite | `cutoff` |
| Décision | `decision`, `rejection_kind` et `reasons` |
| Prochaine révision | `next_review`: un mois après la date de référence, ou plus tôt lorsqu’un jalon est sur le point d’entrer dans la période. Seul un exemple accepté en possède une. |

La clé de premier niveau `network_calls` est toujours `0`. Il s’agit d’une constante, pas d’une
mesure : les tests de garde vérifient qu’aucun des deux outils n’importe de module réseau
et qu’une exécution n’ouvre aucun socket.

### Collecter les données en lecture seule

Utilisez des sources en lecture seule et nommez-les dans `sources`:

- Le calendrier de retrait des modèles et la politique de retrait sur Microsoft Learn :
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  et
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- La liste des modèles par région (Models - List, API 2024-10-01), qui indique
  `lifecycleStatus` et `deprecation.inference`, la date de retrait :
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  La requête Azure CLI `az cognitiveservices model list --location <region>`
  lit les métadonnées des modèles régionaux. La structure de sa sortie n’a pas été vérifiée pour cet
  outil ; copiez donc manuellement les valeurs dans le JSON et indiquez la commande comme
  source.

Selon la documentation des autorisations Learn, la liste des modèles nécessite
`Microsoft.CognitiveServices/locations/models/read` et la liste des déploiements
nécessite `Microsoft.CognitiveServices/accounts/deployments/read`. Le rôle intégré
Reader dispose de `*/read` sur le plan de contrôle, ce qui couvre les deux opérations. Cela provient
de la documentation ; aucune exécution n’a été faite sur un abonnement.

Ne placez jamais de clés, jetons, identifiants de locataire ou d’abonnement, ni points de terminaison dans ces fichiers.
Les tests analysent les fichiers de ce dossier à la recherche d’UUID, de chemins de ressources Azure et
de noms d’hôtes de points de terminaison, de jetons porteurs, de chaînes ressemblant à des clés et de chemins de profils utilisateur,
mais ils ne peuvent pas analyser vos propres fichiers.

### Valider un déploiement partagé (formateurs)

Un déploiement partagé est un déploiement auquel une classe accède par une connexion de projet ou
une passerelle. Ces étapes ne font que lire les métadonnées :

1. Lisez le nom du modèle, la version et l’éditeur du déploiement (`properties.model`),
   son SKU (`sku.name`) et son option de mise à niveau (`properties.versionUpgradeOption`).
   La référence Deployments - List (API 2024-10-01) les décrit :
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   La commande Azure CLI permettant de répertorier les déploiements n’a pas été vérifiée ici.
2. Rédigez une entrée d’inventaire. `deployment_type` est le nom du SKU. Indiquez la
   version que vous avez vérifiée dans `version` et la version actuellement utilisée par le déploiement
   dans `resolved_version`; toute différence est rejetée. La stratégie de mise à niveau doit être
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` et
   `OnceCurrentVersionExpired` peut faire passer le déploiement à une autre version, et
   un déploiement sans version explicite reçoit une valeur par défaut susceptible de changer.
3. Répertoriez les dépendances cachées (évaluateurs, modèles d’outils, définitions d’agents,
   routeurs) en tant que `dependencies`.
4. Lorsqu’une connexion de projet ou une passerelle se trouve devant le modèle, vérifiez
   les deux extrémités et la version réelle du backend. Une connexion fonctionnelle ne vaut pas
   approbation du modèle.
5. Relancez le précontrôle après tout changement de version, de région ou de SKU, après un
   avis du fournisseur et tous les mois.

## Précontrôle Foundry Local

### Ce qu’il vérifie

Les vérifications s’exécutent dans cet ordre. Python et le SDK proviennent de l’environnement, les
vérifications du catalogue de deux fichiers de catalogue enregistrés, et la sonde d’une exécution en direct :

1. Python est en version 3.11 à 3.14, la plage couverte par le SDK épinglé.
2. La version installée de `foundry-local-sdk` est exactement la version épinglée.
3. L’alias figure dans le catalogue. Aucun autre modèle n’est substitué.
4. L’alias et sa variante CPU proviennent de la source `Public` avec une licence
   `apache-2.0` ou `MIT` , et la variante CPU indique une taille de téléchargement. La
   taille est indiquée afin que l’apprenant puisse la voir avant tout téléchargement.
5. Une leçon avec agent exige que l’indicateur d’appel d’outils du catalogue soit vrai. Un indicateur faux
   et un indicateur non indiqué par le catalogue rendent tous deux le modèle inadmissible.
6. La sonde réussit. L’admission d’un modèle dépend de son comportement, et non d’un indicateur : un modèle
   peut indiquer que l’indicateur est vrai et néanmoins échouer à l’aller-retour avec l’outil. Une leçon de conversation
   nécessite une réponse brève et une leçon avec agent un aller-retour avec un outil.

Sans `--live` il n’y a pas de sonde ; le meilleur résultat possible est NOT EXECUTED
(`probe_not_run`, ou `sdk_not_installed` si le SDK est absent). Seule une sonde
réussie est ACCEPTED. Un rejet l’emporte toujours sur une raison NOT EXECUTED, et les deux
sont indiqués.

Un alias absent est rejeté ici. Dans une leçon, résolvez l’alias dans le code au
moment de l’exécution et ignorez-le en affichant un message clair ; ne le remplacez jamais par un autre modèle.

### Enregistrer le catalogue

L’outil lit le catalogue à partir de deux fichiers enregistrés depuis l’interface CLI Foundry Local :

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

La première exécution de cette interface CLI démarre le service Foundry Local et peut télécharger
des fournisseurs d’exécution. Le précontrôle n’exécute jamais l’interface CLI. Windows PowerShell 5.1
écrit en UTF-16 lors d’une redirection avec `>`; l’outil ne lit que l’UTF-8 et signale
`catalog_unreadable` au lieu de faire une supposition.

### Exécution

Une leçon avec agent utilisant un alias dont l’indicateur du catalogue est faux :

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

La date de vérification est la date du jour en UTC. Foundry Local n’est pas installé sur cette machine, donc
le rejet est indiqué à côté de la raison NOT EXECUTED. Un alias qui réussit
toutes les vérifications du catalogue sur une machine sans Foundry Local reçoit le résultat NOT EXECUTED, ce qui
n’est jamais un échec ni un téléchargement :

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python et le SDK

| Python | SDK installé | Résultat |
|---|---|---|
| 3.11 à 3.14 | `foundry-local-sdk` 2.4.1 | Poursuivez avec les vérifications du catalogue. |
| 3.11 à 3.14 | Toute autre version | REJECTED, `sdk_outside_pin`. |
| 3.11 à 3.14 | Aucun | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 ou version ultérieure, ou antérieure à 3.11 | N’importe quelle version | REJECTED, `python_version_unsupported`. |

Épinglez le SDK dans les exigences d’une leçon comme suit :

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Les roues 2.4.1 et 2.5.0 déclarent `Requires-Python: <3.15,>=3.11`. Sans le marqueur
, pip sur Python 3.15 résout silencieusement vers l’ancienne série 1.2.x (La version 1.2.4 a été
observée) à la place, sans provoquer d’échec. Avec ce marqueur, pip échoue clairement. N’exécutez jamais
`pip install foundry-local`: ce nom est un espace réservé sans lien avec un paquet tiers.
Installez depuis la source de paquets approuvée par votre organisation. Le précontrôle est
plus strict que le contrôle de `==`pip : une version préliminaire, postérieure ou locale telle que
`2.4.1+cpu` est `sdk_outside_pin`.

Les tests de fumée enregistrés au moment du choix de la version épinglée ont montré que le flux de l’outil météo officiel
répondait correctement avec `qwen2.5-0.5b` sur les versions 2.2.1, 2.3.0, 2.3.1, 2.4.0
et 2.4.1 du SDK, tandis que le SDK 2.5.0 le refusait. Exécutez la sonde en direct avant de modifier la
version épinglée.

### Sonde en direct

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Avec `--live` et sans fichiers de catalogue, les listes d’alias et de variantes proviennent du
SDK installé. Lorsque les deux fichiers de catalogue sont présents, ils fournissent le catalogue et le SDK
sert uniquement à la sonde. `--cache-dir` pointe le SDK vers un cache de modèles.

- La variante doit déjà se trouver dans le cache local. Une variante absente du cache est
  ignorée ((NOT EXECUTED) `probe_skipped`) et n’est jamais téléchargée.
- Une leçon de conversation réussit avec une réponse de 1 à 40 mots.
- Une leçon avec agent réussit l’aller-retour avec un outil en lecture seule,
  `lookup_course_topic`: le modèle doit appeler l’outil, utiliser le bon nom et fournir des
  arguments valides, la recherche doit trouver le sujet et la réponse finale doit
  utiliser le résultat.
- Le texte d’erreur de la sonde est tronqué à 500 caractères. Il peut contenir des chemins locaux ;
  lisez-le avant de le partager.
- Le précontrôle n’appelle jamais les fonctions du SDK qui téléchargent un modèle ou des
  fournisseurs d’exécution, inscrivent un modèle ou démarrent un service web. Un test échoue si
  l’un de ces noms apparaît dans le code.
- Le chemin d’exécution en direct n’a pas été testé avec un véritable SDK. Voir la fin de ce fichier.

### Cycle de vie des modèles locaux

Aucune politique de cycle de vie ou de retrait de Foundry Local n’a été trouvée. Consignez « aucun avis
trouvé » avec la date et les sources consultées dans la demande de tirage, puis
vérifiez à nouveau avant la publication et tous les mois. Le précontrôle ne peut pas le faire
à votre place. Il peut seulement détecter qu’un alias a disparu du catalogue (`alias_missing`).

Un alias `phi-3` ajoute l’avertissement `older_family`: privilégiez une famille plus récente dans les nouveaux
exemples. Il s’agit d’une préférence de fraîcheur, et non d’un avis de retrait ; un avertissement
ne modifie jamais la décision.

## Règles et tests associés

Chaque règle, raison NOT EXECUTED et avertissement possède un test nommé `test_` ainsi que son
code. Un test de garde dans `tests/test_guards.py` échoue lorsque ces tableaux et le
code ne concordent pas.

### Règles de cycle de vie

| Règle | Type | Signification | Test |
|---|---|---|---|
| `inventory_incomplete` | non vérifié | Le chemin de l’exemple, le modèle, l’emplacement ou le type de déploiement est manquant. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | non vérifié | La version est vide, « latest », « default » ou « auto », et non la version exacte vérifiée. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | exclu | La version du déploiement diffère de celle qui a été vérifiée. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | exclu | La stratégie de mise à niveau peut faire passer le déploiement à une autre version. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | non vérifié | Aucune stratégie de mise à niveau n’est enregistrée. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | non vérifié | Il n’existe aucune fiche de cycle de vie pour le modèle et la version. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | non vérifié | Les fiches concernent un autre emplacement ; rien n’est donc attesté pour celui-ci. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | non vérifié | Les fiches concernent un autre type de déploiement ; rien n’est donc attesté pour celui-ci. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | non vérifié | Deux fiches portant sur le même tuple ne concordent pas sur l’étape ou les dates. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | exclu | L’étape est une préversion. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | exclu | L’étape est ancienne. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | exclu | L’étape est en cours de dépréciation, obsolète ou retirée. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | non vérifié | L’étape n’est pas en disponibilité générale et ne fait pas partie des étapes connues du précontrôle (par exemple Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | non vérifié | La date de dépréciation est manquante ou n’est pas une date. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | non vérifié | La date de retrait est manquante ou n’est pas une date. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | exclu | La dépréciation a lieu à la date limite ou avant celle-ci (non vérifié lorsque la date est une borne inférieure). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | exclu | Le retrait a lieu à la date limite ou avant celle-ci (non vérifié lorsque la date est une borne inférieure). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | non vérifié | Une borne inférieure n’est valide que pour le cloud public et un modèle qui n’a pas été ajusté. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | non vérifié | Aucune preuve textuelle n’indique l’origine de la date d’une étape importante. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | non vérifié | La fiche ne répertorie aucune source. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | non vérifié | La date de vérification UTC est manquante, invalide ou postérieure à la date de référence. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | non vérifié | La vérification date de plus d’un mois civil avant la date de référence. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | exclu, ou non vérifié lorsque la dépendance est | Une dépendance cachée (évaluateur, modèle d’outil, définition d’agent, routeur) a échoué aux mêmes règles. | `LifecycleRuleTests.test_ineligible_dependency` |

### Cycle de vie : NOT EXECUTED

| Motif | Type | Signification | Test |
|---|---|---|---|
| `no_inventory` | non exécuté | L’inventaire ne répertorie aucun exemple distribué ; rien n’a donc été vérifié. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | non exécuté | Il n’existe aucune fiche de cycle de vie ; rien ne peut donc être attesté. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | non exécuté | Les données du cycle de vie ont été exportées sans connexion ; elles ne constituent pas une preuve. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | non exécuté | Un fichier de données est manquant, n’est pas au format JSON UTF-8 ou a une structure incorrecte. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Règles de Foundry Local

| Règle | Type | Signification | Test |
|---|---|---|---|
| `python_version_unsupported` | rejeté | Python n’est pas dans la plage 3.11 à 3.14 couverte par le SDK épinglé. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | rejeté | La version installée de foundry-local-sdk n’est pas exactement la version épinglée. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | rejeté | L’alias ne figure pas dans le catalogue. Aucun autre modèle n’est substitué. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | rejeté | La fiche de l’alias ou sa variante CPU ne provient pas de la source Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | rejeté | La licence est manquante ou n’est ni apache-2.0 ni MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | rejeté | L’alias n’a pas de variante CPU. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | rejeté | La variante CPU n’indique pas de taille de téléchargement. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | rejeté | Une leçon d’agent nécessite l’appel d’outils et l’indicateur du catalogue est faux. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | rejeté | Une leçon d’agent nécessite l’appel d’outils et le catalogue ne comporte aucun indicateur. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | rejeté | La sonde a été exécutée et le modèle ne l’a pas réussie, quelle que soit la valeur de l’indicateur. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local : NON EXÉCUTÉ

| Motif | Type | Signification | Test |
|---|---|---|---|
| `sdk_not_installed` | non exécuté | foundry-local-sdk n’est pas installé : Foundry Local n’est donc pas disponible ici. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | non exécuté | Aucune donnée de catalogue n’a été fournie. Indiquez les deux fichiers de catalogue ou utilisez --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | non exécuté | Un fichier de catalogue est manquant, n’est pas un JSON UTF-8 ou n’a pas la structure attendue. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | non exécuté | Aucune sonde en direct n’a été demandée. Indiquez --live avec la variante mise en cache. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | non exécuté | La variante ne se trouve pas dans le cache de modèles local ; cette vérification préalable ne télécharge rien. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | non exécuté | Impossible d’ouvrir l’environnement d’exécution en direct. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local : avertissements

| Avertissement | Type | Signification | Test |
|---|---|---|---|
| `older_family` | avertissement | La famille phi-3 est ancienne ; les nouveaux exemples devraient privilégier une famille plus récente. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | avertissement | La sonde s’est terminée, mais la fermeture du SDK a échoué. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Autres cas et leurs tests

| Cas | Test |
|---|---|
| Un tuple admissible étayé par des preuves et dont les deux jalons sont ultérieurs est accepté | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Un jalon à la date limite est rejeté | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Une borne inférieure située un jour après la date limite est acceptée | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Un échantillon est rejeté si l’un ou l’autre des jalons se situe dans la période | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| La date limite est ramenée au dernier jour du mois | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` version du 2025-12-11 retirée le 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` version du 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Une dépréciation indiquée uniquement dans une note de bas de page | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Chaque fixture de rejet déclenche sa propre règle | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Un échantillon est rejeté si son évaluateur est déjà déprécié | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Un export sans authentification est NON EXÉCUTÉ | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Chaque résultat du cycle de vie indique zéro appel réseau | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Une leçon de clavardage n’est acceptée qu’après la réussite d’une sonde | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Une leçon d’agent n’est acceptée qu’après un aller-retour d’outil réussi | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Une machine sans Foundry Local affiche NON EXÉCUTÉ et aucun élément n’est ouvert | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Une exécution en direct laisse intacte une variante non mise en cache | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Données de test

Toutes les données de test sont des fichiers JSON hors ligne avec un `description`. Aucun ne contient de locataire,
d’abonnement, de nom de déploiement, de clé ou de point de terminaison.

| Fixture | Contenu |
|---|---|
| `lifecycle/records.json` | Enregistrements du cycle de vie. Les `gpt-5.2`, `gpt-4o-mini` et `mistral-document-ai-2512` enregistrements contiennent des valeurs lues dans la liste régionale des modèles et le calendrier de retrait, le 2026-12-11 (la `gpt-5.2` dépréciation constitue une borne inférieure). Chaque `example-*` enregistrement est SYNTHÉTIQUE. |
| `lifecycle/records_unauthenticated.json` | Un export tenté sans connexion. |
| `lifecycle/inventory_eligible.json` | Échantillons SYNTHÉTIQUES acceptés le 2026-12-11. |
| `lifecycle/inventory_regression.json` | Les trois échantillons de régression, tous rejetés le 2026-12-11. |
| `lifecycle/inventory_rejections.json` | Échantillons SYNTHÉTIQUES qui déclenchent chacun une règle. |
| `lifecycle/inventory_empty.json` | Aucun échantillon : NON EXÉCUTÉ. |
| `foundry_local/aliases.json` | La structure de `foundry model list -o json`: neuf enregistrements copiés d’un export réel et trois `example-*` enregistrements SYNTHÉTIQUES pour les règles relatives à la source, à la licence et à la taille. |
| `foundry_local/variants.json` | La structure de `foundry model list --variants -o json`, avec la même répartition entre données réelles et SYNTHÉTIQUES. |
| `foundry_local/environments.json` | Combinaisons Python et SDK nommées, notamment Python 3.15 et les SDK 2.5.0 et 1.2.4. Il s’agit de descriptions, et non d’interpréteurs réels. |
| `foundry_local/probe_results.json` | Résultats de sonde utilisés comme doublures de test. Les deux échecs sont tirés des enregistrements du SDK 2.5.0 ; les formes correspondant à la réussite et à l’absence de mise en cache sont construites. |

Les chemins indiqués dans les inventaires sont des espaces réservés, et non des fichiers de ce dépôt.
Les dates des enregistrements réels ont été relevées le 2026-12-11 et deviendront obsolètes : actualisez
les à partir des sources avant de vous y fier pour prendre une nouvelle décision.

## Ce qui n’a pas été vérifié

- La sonde Foundry Local en direct n’a pas été exécutée avec un SDK réel. Les tests
  ne la font fonctionner qu’avec un faux SDK (`tests/_fake_sdk.py`).
- Il n’a pas été vérifié si l’initialisation du SDK ou l’énumération de son catalogue génère
  des requêtes réseau. Considérez `--live` que cela peut utiliser le réseau.
- La façon dont le catalogue du SDK correspond à la source `Public` n’a pas été vérifiée. Lors d’une
  exécution consignée, le SDK a répertorié 52 alias alors que la CLI en répertoriait 53, sans
  `deepseek-r1-1.5b`. Un catalogue en direct indique cet alias comme `alias_missing` et un export
  de la CLI comme `no_cpu_variant`. Les deux rejettent l’échantillon.
- Les formats de sortie de `az cognitiveservices model list` et d’une commande qui
  répertorie les déploiements n’ont pas été vérifiés.
- Les échecs consignés utilisent le SDK 2.5.0, et non la version épinglée 2.4.1. La
  `lookup_course_topic` sonde n’a pas été exécutée avec la version 2.4.1.
- On suppose qu’il n’existe qu’une variante CPU par alias : la première répertoriée.
- Une date et une heure sans décalage horaire sont interprétées comme étant en UTC.
- Les tests de garde sont des mécanismes d’alerte, pas des preuves. Ils examinent les imports et les noms, et
  ne peuvent pas démontrer qu’aucun chemin de code n’accède au réseau.
- Les tests ont été exécutés uniquement sous Windows, avec Python 3.10 à 3.15.2. Le cas Python 3.15
  de la vérification préalable Foundry Local est contrôlé dans un environnement décrit,
  et non avec un SDK sur un interpréteur Python 3.15 réel, car le SDK épinglé ne
  prend pas en charge la version 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->