# Connexions aux modèles : déploiement natif ou connexion à un autre modèle ?

> **Validé en direct par rapport à un projet Foundry avec un déploiement GlobalStandard gpt-5.4-mini, le 2026-12-11**, pour la partie B uniquement : le script d’inventaire a été exécuté une fois en conditions réelles. **Non validé en direct:** Partie A (le guide de l’instructeur et les étapes du portail), une connexion réelle au projet, et Foundry User comme seul rôle. Voir [README.md](README.md) pour l’exercice complet, et la fin de ce guide pour savoir ce qui reste non vérifié.

Bienvenue! Chaque laboratoire de ce dossier envoie du texte à un **modèle** qui s’exécute dans le cloud. Votre code ne dit jamais « utiliser ce fichier de modèle ». Il désigne quelque chose qui existe dans votre projet Foundry, et le projet se charge du reste. Ce guide explique les deux types de noms que vous pouvez utiliser et vous aide à déterminer lequel est sûr pour un cours.

Il comporte deux parties :

* **La partie A** s’adresse à l’ *instructeur*: la personne qui prépare le projet Foundry et décide des modèles que la classe peut utiliser.
* **La partie B** s’adresse à l’ *apprenant*: un court exercice en **lecture seule** . Il répertorie ce que contient votre projet afin que vous puissiez distinguer les deux types de noms. Il ne modifie rien.

Vous pouvez lire la partie B sans faire la partie A, et vous n’avez pas besoin d’exécuter de script pour profiter de cette page.

## Deux façons pour un modèle d’être accessible à votre code

Quelques termes utilisés dans ce guide :

| Terme | Signification ici |
|---|---|
| **déploiement** | une copie nommée et prête à l’emploi d’un modèle dans la ressource Foundry de votre projet. Votre code utilise le *nom*, du déploiement, choisi par quelqu’un, et non le nom propre du modèle |
| **connexion** | un lien enregistré dans votre projet vers un élément externe, par exemple un modèle déjà déployé dans une autre ressource Foundry, dans une ressource Azure OpenAI ou derrière une passerelle. Le projet conserve l’adresse et les informations de connexion, de sorte que votre code n’a pas à |
| **portée** | qui peut utiliser une connexion : un seul projet (*portée du projet*)ou tous les projets de la même ressource (*portée de la ressource*) |
| **service dorsal** | le service qui exécute réellement le modèle derrière un nom |
| **passerelle** | service placé devant un ou plusieurs services dorsaux et leur fournissant une adresse unique. Azure API Management en est un exemple |
| **alias** | nom attribué par une passerelle à un modèle vers lequel elle achemine les requêtes. Derrière un alias, la passerelle décide quel service dorsal répond |
| **identité managée** | identité qu’Azure attribue à votre projet pour qu’il puisse appeler d’autres services Azure sans mot de passe ni clé |
| **lecture seule** | consulte les informations et ne modifie rien |

Cet exercice présente deux parcours côte à côte :

| | Déploiement natif | Connexion de projet |
|---|---|---|
| Définition | un modèle déployé dans la ressource Foundry de votre projet | un lien vers un modèle déjà déployé ailleurs |
| Élément défini dans `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Pour une passerelle, `<model-name>` est l’alias sélectionné pour la connexion |
| `01_first_response.py` | recherche le déploiement (en lecture seule), affiche son modèle, sa version et son type de déploiement, puis pose une question | affiche un message, ignore la recherche et pose quand même la question. Si le service la refuse, le script s’arrête en affichant cette réponse |
| `03_prompt_agent.py` et `04_agent_framework.py` | enregistre le nom dans l’agent et le relit : « utilise le déploiement de modèle ‘…’ » | enregistre la référence et la relit : « utilise la connexion de projet ‘…’ » (modèle « … »)" |
| Responsable de tout le cycle de vie du modèle | le propriétaire de votre ressource Foundry | le propriétaire de la destination, qui peut être une autre personne ou une équipe |
| Éléments susceptibles de changer sans intervention de votre part | le quota et la date de retrait du modèle | ces deux éléments, ainsi qu’une clé renouvelée, une autorisation révoquée, un déploiement supprimé ou un alias qui pointe désormais vers un autre modèle |

Learn appelle le second parcours un modèle *connecté* (auparavant, le terme était *modèle connecté par un administrateur*). Il existe d’autres types de connexions, par exemple une connexion à un service de recherche, mais elles n’ont rien à voir avec ce guide.

## Partie A : guide de l’instructeur

Lisez cette partie avant de demander à une classe d’utiliser une connexion. Si vous souhaitez uniquement suivre le parcours natif, passez à la partie B.

### A1. Commencer par le déploiement natif

Utilisez un déploiement natif, sauf raison contraire. Une connexion vaut les efforts supplémentaires lorsque le modèle dont vous avez besoin est *déjà* déployé ailleurs, par exemple dans une ressource Azure OpenAI déjà exploitée par votre organisation ou derrière une passerelle contrôlée par votre organisation. Un déploiement natif est plus simple et vous permet de gérer l’ensemble du cycle de vie.

### A2. Créer la connexion (Instructeurs uniquement)

**Un script d’apprenant ne doit jamais créer ni modifier une connexion**, et un bloc-notes de classe ne doit jamais configurer une infrastructure partagée. Les connexions relèvent des personnes qui gèrent le projet et la destination. Créez-en une dans le portail Foundry (les noms des menus changent ; si les vôtres diffèrent, suivez la page Learn indiquée dans les références):

1. Connectez-vous à <https://ai.azure.com> et vérifiez que l’option **Nouveau Foundry** est activée.
2. Ouvrez votre projet et sélectionnez **Connexions**. (**Modèles > Connexions** affiche les connexions de modèles.)
3. Sélectionnez **Ajouter une connexion**, puis **Modèle**.
4. Choisissez la source. Pour une classe, **Microsoft Foundry**, **Azure OpenAI** et **AI Gateway** sont les sources abordées dans ce guide. La source **OpenAI** — (une adresse compatible avec OpenAI, accompagnée d’une clé —) et la source **Serverless Model (en préversion)** ne sont pas utilisées par défaut ici.
5. Choisissez la **portée minimale**. Utilisez la *portée du projet*, afin que seul le projet de la classe puisse utiliser la connexion. Une connexion à *portée de la ressource* est disponible pour tous les projets de cette ressource, qui peuvent inclure d’autres classes.
6. Sélectionnez **uniquement les modèles ou les alias dont la classe a besoin.** Learn demande « au moins un modèle ou un alias prenant en charge le protocole et les outils de votre agent ». Dans cet exercice, cela signifie le protocole Responses et l’appel de fonctions (de fonction) .
7. Accordez à l’identité managée de votre projet l’accès à la destination. Demandez au propriétaire de la destination le **rôle de privilège minimal qui autorise uniquement l’appel du modèle**, jamais Owner ou Contributor. La page Learn ne précise pas de rôle pour cette étape ; ce guide n’en indique donc aucun non plus.

Si vous avez le choix, privilégiez Microsoft Entra ID (l’identité managée du projet) plutôt qu’une clé. Une clé contourne les vérifications de rôle et constitue un secret supplémentaire à protéger. Si la connexion contient une clé, laissez-la à sa place : ne la copiez pas dans un script, un bloc-notes, un `.env` fichier ou ce dépôt.

### A3. Décider si la connexion est acceptable

Vérifiez chaque ligne. Si l’un des contrôles échoue, **rejetez la connexion**.

| Contrôle | La rejeter lorsque | Comment le vérifier |
|---|---|---|
| Portée | elle est plus large que celle de la classe (une connexion à portée de la ressource que d’autres projets de cette ressource peuvent utiliser), ou si elle se trouve dans un projet différent de celui des apprenants | le portail affiche la portée. Ouvrez la connexion depuis le projet des apprenants |
| Cible | le projet ne peut pas joindre la destination ou le propriétaire de la destination n’a pas accordé l’accès à l’identité managée | l’invite de test de la section A4 échoue avec une réponse indiquant un problème de connexion, d’autorisation ou une ressource introuvable. Ne tentez pas de « résoudre » le problème à l’aide d’une clé que vous n’avez pas reçue |
| Protocole | le modèle ou l’alias sélectionné ne prend pas en charge le protocole **Responses** utilisé par les laboratoires, ou ne prend pas en charge l’appel d’outils | Vérification proposée par Learn : envoyer une invite simple, puis tester l’appel d’outils (A4). Pour une passerelle, l’URL de base se termine par `/openai/v1`, sans nom de déploiement dans le chemin ni `api-version` |
| Service dorsal | vous ne pouvez pas déterminer le modèle, la version et la région réels qui se trouvent derrière, ou son propriétaire ne s’engage pas à le maintenir disponible pendant au moins six mois après le cours | demandez une confirmation écrite au propriétaire de la destination. Un alias, ou une clé qui est renouvelée, peut modifier le modèle qui répond sans que votre projet change |
| Routage | la passerelle choisit le service dorsal à votre place (routage opaque) ou bascule vers un autre modèle en cas de défaillance | demandez les règles de routage. Si un service dorsal que vous ne pouvez pas vérifier est susceptible d’être utilisé, rejetez la connexion |
| Évaluateur | un **évaluateur fondé sur un modèle** (modèle qui évalue les réponses d’un autre modèle) que vous ajoutez à l’exercice d’évaluation est lui-même accessible par une connexion qui ne satisfait pas ces contrôles | le score de cet exercice est calculé en Python standard (une correspondance exacte) et aucun évaluateur n’est nécessaire. Si vous en ajoutez un, il doit rester disponible aussi longtemps que le modèle qu’il évalue, soit six mois |
| Fonctionnalités | une étape du laboratoire nécessite la mémoire de l’agent, des garde-fous, Foundry IQ, l’optimisation de l’agent, la génération de données synthétiques, l’audio en temps réel ou un modèle de décision visuelle | Learn indique que ces fonctionnalités ne sont pas prises en charge avec les modèles connectés. Ne les incluez pas dans le cours |

> **Une connexion fonctionnelle ne signifie pas à elle seule que le modèle est approuvé.** Une connexion montre que votre projet peut joindre un service. Elle ne vous indique pas quel modèle répond, si ce modèle existera encore dans six mois, qui le paie ni quel quota s’applique. Ce guide n’a pas vérifié la facturation d’un modèle connecté ; renseignez-vous auprès du propriétaire de la destination.

### A4. Tester séparément une invite, puis un outil

Définissez les deux variables d’environnement comme indiqué dans [README.md](README.md), à l’étape 3, mais utilisez la référence de connexion comme modèle :

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Examinez la sortie en deux parties distinctes :

1. **Une invite.** La ligne `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` indique que l’agent a enregistré votre référence et que le projet la lui a renvoyée. Les lignes suivantes affichent la question étiquetée, par exemple `The agent answered 'setup', which counts as: setup`. Il s’agit d’une réponse à une invite envoyée par l’intermédiaire de la connexion.
2. **Le contrat de l’outil.** Les lignes `Tool call: lookup_lesson(...)` et `The answer contains the lesson path the tool returned: yes` indiquent que le modèle a demandé l’appel de la fonction, que votre code a vérifié les arguments et exécuté la fonction, puis que le modèle a utilisé le résultat. Un modèle peut répondre à une invite simple tout en échouant à appeler des outils ; il s’agit donc d’une vérification distincte.

Si l’une ou l’autre partie échoue, la connexion n’est pas prête pour la classe. Le script envoie environ trois requêtes au modèle. Learn recommande également Agent Playground dans le portail pour effectuer ces deux mêmes vérifications.

### A5. En cas de problème, arrêtez-vous

Les scripts affichent un court message et s’arrêtent. Le message se termine par « Aucun autre modèle, aucune autre connexion ni aucun autre point de terminaison n’a été essayé. » Faites de même : corrigez la connexion ou choisissez un autre parcours approuvé, puis informez les apprenants. Ne faites jamais ceci :

* diriger un script vers l’adresse propre du service dorsal, car cela contourne la passerelle et toutes les mesures qu’elle applique ;
* copier une clé de la destination dans un script, un bloc-notes ou une variable d’environnement ;
* transmettre le jeton de connexion d’un apprenant à un modèle connecté ou à une passerelle (Learn met en garde contre cette pratique pour les outils qui agissent au nom d’un utilisateur, et aucun des scripts présentés ici ne le fait);
* laisser le code essayer discrètement un autre modèle en cas d’échec.

La réponse réelle du service lorsqu’une connexion est supprimée ou inaccessible n’a pas été vérifiée. Les scripts répondent aux codes 400, 401, 403, 404 et 429 par une indication précise, et à tout autre code d’état HTTP par « Le service a répondu avec HTTP… » suivi de la même phrase de clôture.

### A6. Passerelles et apport de votre propre modèle : extensions réservées aux instructeurs

Une passerelle, ou le fait d’ **apporter votre propre modèle** (en utilisant un modèle hébergé par quelqu’un d’autre), ne fait pas partie du parcours des apprenants. Si vous en ajoutez une :

* **Vérifiez chaque service dorsal** que la passerelle peut utiliser : son modèle, sa version et sa région, la prise en charge du protocole Responses et des appels d’outils. Refusez le routage opaque, le basculement automatique et tout alias que vous ne pouvez pas associer à un service dorsal identifié.
* Envoyez l’adresse d’exécution complète de la passerelle, jamais celle du service dorsal. Pour Responses, Learn indique d’utiliser une URL de base qui se termine par `/openai/v1`, sans nom de déploiement dans le chemin et sans `api-version`.
* Écartez les connexions **Serverless Model** , qui sont en préversion, du cours, sauf si votre équipe a accepté ce risque.
* Ne fondez pas les étapes du laboratoire sur une fonctionnalité qui n’est pas prise en charge par les modèles connectés (voir la dernière ligne de la section A3).

### A7. Éléments à consigner

Conservez une courte trace **en dehors du dépôt**: de la date, du nom du projet (et non de son point de terminaison), du nom, de la source et de la portée de la connexion, du propriétaire de la destination, du modèle dorsal, de sa version et de sa région *tels qu’indiqués par le propriétaire*, de la date de retrait, du protocole testé, du résultat de `03_prompt_agent.py`, et des éléments que vous n’avez pas vérifiés. Ne consignez jamais de clés, de jetons, de points de terminaison, d’identifiants de locataire ou d’abonnement, ni de vrais messages d’apprenants.

## Partie B : exercice pour les apprenants (Lecture seule)

Dans cet exercice, vous répertoriez le contenu de votre projet et déterminez quels modèles sont *natifs* et lesquels sont accessibles par une *connexion*. Vous avez besoin de la configuration décrite dans [README.md](README.md), étapes 1 à 3 (les packages, la connexion et les variables d’environnement). Ce script ne fait que lire les données `FOUNDRY_PROJECT_ENDPOINT`, il fonctionne donc même avant que vous ayez choisi un déploiement.

### B1. Enregistrer le script

Enregistrez ceci sous `list_models.py` dans ce dossier, à côté de `foundry_common.py`:

```python
from itertools import islice

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from foundry_common import ENDPOINT_VARIABLE, explain_failure, printable, require_env

MAX_ROWS = 25  # a project can hold many entries; this keeps the output short


def show(cells) -> str:
    return " | ".join(printable("not reported" if cell in (None, "") else cell, 60) for cell in cells)


def deployment_cells(item):
    return (
        item.name,
        getattr(item, "model_name", None),
        getattr(item, "model_version", None),
        getattr(getattr(item, "sku", None), "name", None),
        getattr(item, "connection_name", None) or "none (native)",
    )


def connection_cells(item):
    # Only the name and the type. Never print the address, the credentials or the metadata.
    return (item.name, getattr(item.type, "value", item.type))


with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=require_env(ENDPOINT_VARIABLE), credential=credential) as project,
):
    for title, listing, cells in (
        ("Deployments (name | model | version | deployment type | connection)", project.deployments.list, deployment_cells),
        ("Connections (name | type)", project.connections.list, connection_cells),
    ):
        print(title)
        try:
            rows = list(islice(listing(), MAX_ROWS + 1))
            for item in rows[:MAX_ROWS]:
                print("  " + show(cells(item)))
            if len(rows) > MAX_ROWS:
                print(f"  ... only the first {MAX_ROWS} are shown")
        except Exception as error:
            print("  could not list: " + explain_failure(error))
```

Ce que fait le script, en termes simples : il se connecte avec `DefaultAzureCredential` (votre `az login` session), ouvre votre projet et effectue deux **de lecture** requêtes, une pour les déploiements et une pour les connexions. Chaque liste se trouve dans son propre `try`, de sorte que si l’accès à l’une des listes est refusé, vous pouvez quand même voir l’autre. Le script affiche les noms et les types des connexions et *rien d’autre à leur sujet*: : l’adresse, les identifiants et les métadonnées d’une connexion peuvent contenir des secrets, et le script ne demande jamais les identifiants au service.

Nous avons exécuté ce script une fois sur un vrai projet. Il a envoyé deux `GET` requêtes et affiché les deux listes. Les tests hors ligne l’exécutent également sur un faux service et vérifient qu’il n’envoie que `GET` requêtes et n’affiche jamais de secret.

### B2. Exécutez-le

```powershell
python list_models.py
```

La sortie ci-dessous provient du faux service hors ligne dans `tests/`. Les noms sont fictifs et ont été créés pour le test ; ils ne proviennent pas d’un vrai projet. Lors de notre exécution réelle, la liste réelle comportait les mêmes colonnes : un déploiement natif avec son modèle, sa version et son `GlobalStandard` type, et une liste de connexions vide.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Lire la sortie

* **nom** correspond à la valeur que votre code indique dans `FOUNDRY_MODEL_DEPLOYMENT` pour un déploiement natif.
* **modèle** et **version** correspondent à ce que votre projet indique comme étant associé à ce nom. `not reported` signifie que le projet n’a rien indiqué, ce qui n’équivaut pas à « rien ».
* **type de déploiement** indique comment le déploiement est hébergé et facturé. `Standard` et `GlobalStandard` en sont des exemples.
* **connexion** est `none (native)` pour un déploiement natif. Un nom signifie que le déploiement passe par cette connexion.
* **Les connexions** n’affichent qu’un nom et un type. La liste n’indique pas quels modèles une connexion expose. Demandez à votre formateur ou ouvrez **Modèles > Connexions** dans le portail.

Deux résultats sont valides et ne sont pas des erreurs :

* `could not list: Sign-in or permission problem ...` signifie que votre rôle ne vous autorise peut-être pas à lire cette liste. Inscrivez « accès refusé » dans le tableau ci-dessous et continuez. (Les deux listes ont fonctionné lors de notre exécution réelle, mais le compte disposait de rôles plus étendus que Foundry User ; les rôles qui permettent de répertorier les déploiements ou les connexions sont donc NON VÉRIFIÉS.)
* Une liste de connexions vide signifie que votre projet n’a aucune connexion.

Chaque erreur de service expliquée par ces scripts se termine par la phrase `No other model, connection or endpoint was tried.` Certains de ces messages mentionnent `FOUNDRY_MODEL_DEPLOYMENT`, qui n’est pas utilisé par ce script. Ignorez cette partie ici.

### B4. Remplir le tableau et répondre

Copiez ce tableau et remplissez une ligne pour chaque déploiement observé :

| Nom | Natif ou connecté ? | Valeur à indiquer dans `FOUNDRY_MODEL_DEPLOYMENT` | Qui est propriétaire du modèle ? |
|---|---|---|---|
| | | | |

Répondez ensuite avec vos propres mots :

1. Quels déploiements sont natifs et comment pouvez-vous le savoir ?
2. Un déploiement indique-t-il une connexion ? Qu’est-ce que cela révèle sur l’endroit où s’exécute son modèle ?
3. Pour chacun des deux chemins, quelle chaîne exacte indiqueriez-vous dans `FOUNDRY_MODEL_DEPLOYMENT`, et où trouveriez-vous chaque partie ?
4. Qui est propriétaire du modèle associé à une connexion ? Citez deux choses que ce propriétaire pourrait faire sans que vous le remarquiez de votre côté.

### B5. Prédire, ne pas exécuter

Vous définissez `FOUNDRY_MODEL_DEPLOYMENT` sur une référence de connexion, puis exécutez `01_first_response.py`. Qu’affiche le script *avant* d’envoyer l’invite ? Quelle requête n’ **envoie** -t-il pas ? Que se passe-t-il si le service refuse la référence ? Notez votre prédiction, puis vérifiez-la à l’aide du corrigé.

### Corrigé à l’intention des formateurs

| Question | Réponse |
|---|---|
| B4.1 | Les lignes où la colonne de connexion indique `none (native)` |
| B4.2 | Un nom de connexion indique que le déploiement passe par cette connexion ; le modèle s’exécute donc dans la destination, et non dans votre ressource. Un résultat vide ne prouve rien : nous n’avons pas vérifié que le service répertorie ainsi les modèles connectés. |
| B4.3 | Natif : `<your-deployment-name>`. Connexion : `<connection-name>/<model-name>`. Le nom du modèle, ou l’alias de la passerelle, est fourni par le formateur ou se trouve dans **Modèles > Connexions** dans le portail, car la liste ne l’indique pas. |
| B4.4 | Le propriétaire de la destination. Il pourrait supprimer le déploiement, renouveler une clé, retirer l’accès du projet, faire pointer un alias vers un autre modèle ou retirer le modèle. Une requête refusée apparaît sous forme d’erreur, contrairement à un alias qui pointe silencieusement vers un autre modèle ; c’est pourquoi A3 demande de faire préciser par écrit le système dorsal. |
| B5 | Il affiche la remarque «`FOUNDRY_MODEL_DEPLOYMENT` ressemble à une connexion de projet ('<connection-name>/<model-name>')et non à un nom de déploiement ; ce script ne la recherche donc pas… ». Il envoie **aucune** recherche de déploiement. Il envoie ensuite l’invite en utilisant la référence comme modèle. Si le service la refuse, le script affiche l’erreur expliquée, s’arrête et indique qu’il n’a essayé aucun autre modèle, aucune autre connexion ni aucun autre point de terminaison. Lors de notre exécution réelle, une référence inventée a été refusée avec le code HTTP 400 (connexion introuvable), ce qui montre que le service interprète la partie située avant la barre oblique comme un nom de connexion. Une vraie connexion n’a pas été testée. |

## Ce que ce guide n’a pas vérifié

| Non vérifié | Pourquoi c’est important |
|---|---|
| Que la route Responses sur le point de terminaison du projet accepte une vraie `<connection-name>/<model-name>` lors d’un appel direct (`01_first_response.py`) | notre projet n’avait aucune connexion. Une référence inventée a été interprétée comme un nom de connexion et refusée (HTTP 400), à la fois sur cette route directe et lors de l’appel d’un agent (`03_prompt_agent.py`). `03_prompt_agent.py` et `04_agent_framework.py` stockent la référence dans un agent, ce qui constitue l’utilisation documentée |
| Qu’un déploiement passant par une connexion indique le nom de cette connexion dans la liste | le SDK comporte un champ `connection_name` , mais la liste réelle que nous avons consultée ne contenait aucun déploiement connecté |
| Le véritable code d’état pour une connexion supprimée ou inaccessible | une connexion inventée a renvoyé HTTP 400. Pour une vraie connexion supprimée ou inaccessible, les scripts gèrent la situation de manière sûre, mais le message précis peut différer |
| Les rôles qui permettent de répertorier les déploiements et les connexions | La partie B peut afficher `could not list` |
| Comment est facturée l’utilisation d’un modèle connecté et quel quota s’applique | adressez-vous au propriétaire de la destination |
| Le rôle que la destination doit accorder à l’identité managée du projet | la page Learn n’en indique aucun |

## Références

* [Modèles connectés pour les agents (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Contrôle d’accès en fonction du rôle pour Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Calendrier de retrait des modèles (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Quel SDK et quel point de terminaison utiliser (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Retour au fichier README du supplément](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->