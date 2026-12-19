# Utiliser Microsoft Foundry dans le cloud (Supplément facultatif)

> **Validé en direct avec un projet Foundry doté d’un déploiement GlobalStandard gpt-5.4-mini, le 2026-12-11**, avec un déploiement natif uniquement. **Non validé en direct:** les connexions de projet, les autres modèles, Foundry User comme seul rôle, les limites HTTP 429, les arguments d’outil mal formés et tout système autre que Windows avec Python 3.13 (voir [Ce que nous avons testé et ce que nous n’avons pas testé](#what-we-tested-and-what-we-did-not)).
>
> **Ce supplément nécessite un abonnement Azure et peut entraîner des frais** (voir [Coût](#cost)). Si vous n’avez pas d’abonnement, commencez par [Foundry Local](../X2-FoundryLocal/README.md), qui exécute un modèle sur votre propre ordinateur, sans compte.

Bienvenue! Dans la plupart des leçons du cours, votre code s’exécute sur votre propre ordinateur. Ce supplément facultatif montre ce qui change lorsque le modèle s’exécute dans le **cloud**, au sein d’un **projet Microsoft Foundry** qui vous appartient, à vous ou à votre formateur. Vous enverrez une première requête, découvrirez comment les modèles accèdent à un projet, créerez et appellerez un petit **agent de prompt**, puis exécuterez les mêmes 20 questions d’étiquetage avec deux méthodes du **Microsoft Agent Framework**, afin de comparer ces méthodes à l’aide d’une grille d’évaluation fixe.

Aucune autre leçon ne dépend de celle-ci : vous pouvez donc la passer pour le moment et y revenir quand vous le souhaitez.

| Partie | Fichier | Ce que vous faites |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Rechercher quel modèle se trouve derrière le nom de votre déploiement, puis envoyer une courte invite fictive |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Découvrir les deux façons dont un modèle accède à un projet et répertorier les éléments de votre projet qui sont en (lecture seule) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Créer un agent de prompt versionné sous un nom temporaire, l’appeler, puis le supprimer |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Exécuter les mêmes questions et la même grille d’évaluation avec deux méthodes d’Agent Framework, puis les comparer |
| 5 (facultatif) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Exécuter les mêmes questions avec et sans une petite **compétence d’agent**, textuelle, et voir quand le modèle la charge |

## Ce que vous apprendrez

* Ce qu’est un projet Foundry, un point de terminaison de projet et un déploiement de modèle
* Comment se connecter avec Microsoft Entra ID plutôt qu’avec une clé API, et de quel rôle vous avez besoin
* Comment envoyer une requête à l’API Responses avec le SDK Azure AI Projects, et comment vérifier quel modèle se trouve réellement derrière un nom de déploiement
* La différence entre un déploiement natif et une connexion de projet à un modèle hébergé dans une autre ressource
* Comment créer, appeler et supprimer un agent de prompt versionné
* En quoi un agent géré par une application diffère d’un agent géré par le service, en utilisant la même tâche et la même grille d’évaluation
* Comment noter les réponses à l’aide d’une grille d’évaluation fixe, indiquer le dénominateur et examiner manuellement une erreur
* Ce qu’est une compétence d’agent, comment elle parvient au modèle étape par étape et comment l’examiner avant de lui faire confiance (partie facultative 5)
* Ce que peuvent coûter une première requête, une exécution d’agent et une leçon complète avant de les lancer

## Qu’est-ce que Microsoft Foundry ?

**Microsoft Foundry** est la plateforme cloud de Microsoft pour créer des applications et des agents d’IA. Vous organisez votre travail dans un **projet**. Un projet contient vos **déploiements de modèles**, vos agents et vos connexions à d’autres ressources. Il possède une adresse Web unique, le **point de terminaison du projet**. Votre code se connecte avec **Microsoft Entra ID**, le service de connexion qui protège votre compte Azure. Le service détermine ce que votre compte peut faire au moyen d’un **rôle**.

Voici quelques termes utilisés dans ce supplément :

| Terme | Signification ici |
|---|---|
| Projet Foundry | un espace de travail dans votre abonnement Azure qui contient vos déploiements, agents et connexions |
| point de terminaison du projet | l’adresse Web de votre projet, sous la forme `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Ce n’est pas un secret, mais ne la publiez pas |
| déploiement de modèle | une instance nommée d’un modèle que votre projet peut appeler. La personne qui le crée choisit son nom : le nom d’un déploiement est donc un surnom, et non la preuve de l’identité du modèle |
| API Responses | le format de requête utilisé par les scripts pour envoyer une invite et obtenir une réponse. Sur un point de terminaison de projet, il est compatible avec l’API OpenAI Responses |
| Microsoft Entra ID | le service de connexion de Microsoft. Vous vous connectez une fois avec `az login`, et les scripts réutilisent cette connexion. Aucune clé API n’est utilisée |
| rôle | un ensemble d’autorisations dans Azure. Le rôle de moindre privilège nécessaire pour ce supplément est **Foundry User** (voir [Le rôle dont vous avez besoin](#the-role-you-need-foundry-user)) |
| jeton | un petit élément de texte, correspondant à peu près à un mot court ou à une partie de mot. Les modèles lisent et écrivent des jetons, et le service facture généralement à l’utilisation des jetons |
| agent de prompt | un modèle, des instructions et des outils facultatifs enregistrés dans votre projet sous un nom et un numéro de version |
| outil | une fonction ordinaire que le modèle peut *demander* à votre code d’exécuter. Ici, il s’agit d’une recherche en lecture seule dans une leçon du cours |
| Microsoft Agent Framework | la bibliothèque open source de Microsoft pour créer des agents en Python et .NET. Ce supplément utilise son package Python |

Le nom Foundry a changé au fil du temps. Les pages et captures d’écran plus anciennes peuvent indiquer *Azure AI Foundry* ou *Azure AI Studio*, et les rôles ont eux aussi été renommés. Le portail Foundry comporte une **nouvelle interface Foundry** bascule. Vérifiez qu’elle est activée, car les étapes ci-dessous font référence au nouveau portail.

## Foundry Local ou un projet Foundry hébergé ?

Les deux méthodes utilisent le terme *Foundry*, mais désignent des choses différentes. Foundry Local exécute un modèle sur votre ordinateur. Un projet Foundry hébergé l’exécute dans le cloud.

| | Foundry Local ([l’autre supplément](../X2-FoundryLocal/README.md)) | Projet Foundry hébergé (ce supplément) |
|---|---|---|
| Où le modèle s’exécute | sur votre propre ordinateur | dans le cloud, dans la région Azure de votre déploiement |
| Ce dont vous avez besoin | aucun compte, aucune clé ni aucun paiement | un abonnement Azure, un projet Foundry, un déploiement de modèle et un rôle |
| Coût | aucun pour le service. Il utilise le processeur et le disque de votre ordinateur | généralement facturé à l’utilisation des jetons, chaque exécution a donc un coût |
| Connexion | aucune | Microsoft Entra ID (`az login`) |
| Quel modèle | celui que vous choisissez et téléchargez | celui qui se trouve derrière le nom de votre déploiement. Un nom n’est pas une identité, alors le script 01 le récupère pour le vérifier |
| Où va votre texte | les invites et les réponses sont traitées sur votre ordinateur | vos invites sont envoyées au service. Utilisez uniquement des données fictives ou pour lesquelles vous avez obtenu le consentement nécessaire |
| Qui maintient le modèle disponible | vous, sous la forme d’un fichier sur votre disque | le service et le propriétaire du déploiement. Les modèles sont retirés selon un calendrier publié |
| Quels problèmes peuvent survenir | un téléchargement volumineux, un ordinateur lent | des problèmes de connexion ou de rôle, des limites de quota (HTTP 429), un déploiement manquant ou retiré, une facture inattendue |
| Utile pour | apprendre sans compte | un projet de classe partagé, des agents que le service stocke pour vous et la pratique des habitudes nécessaires aux projets réels |

Si tout cela est nouveau pour vous, commencez par le [supplément Foundry Local](../X2-FoundryLocal/README.md) d’abord. C’est le premier échelon : il ne nécessite aucun abonnement et vous apprend les principes de notation réutilisés dans ce supplément.

Un modèle hébergé peut également être appelé directement à l’aide de l’adresse de la ressource Azure qui le contient, sans passer par un projet. Cette méthode ne dispose ni d’agents, ni d’évaluations, ni des outils de la plateforme Foundry ; ce supplément ne l’utilise donc pas et nous ne l’avons pas testée.

## À qui appartient quoi ?

Le script 01 illustre le cas le plus simple : votre code envoie une invite directement à un déploiement de votre projet, et rien n’est enregistré à part la réponse (voir [Coût](#cost)). Les scripts 03 et 04 ajoutent des *agents*, et le mot *agent* peut avoir deux sens différents. Lisez ce tableau avant d’exécuter le script 04 :

| | Méthode 1 : gérée par l’application (`Agent` + `FoundryChatClient`) | Méthode 2 : gérée par le service (`FoundryAgent`) |
|---|---|---|
| De quoi s’agit-il ? | un `Agent` objet qui existe dans votre processus Python et appelle votre déploiement | un client pour un agent stocké dans votre projet et associé à un nom et à un numéro de version |
| Qui possède les instructions et la grille d’évaluation ? | votre script | la version de l’agent stockée (le script 04 en crée une temporaire à partir du même texte) |
| Qui déclare l’outil ? | votre script | la version de l’agent stockée |
| Qui exécute la fonction ? | votre script | votre script. Le service n’exécute jamais `lookup_lesson`; il demande à votre code de l’exécuter |
| Quel modèle | le déploiement nommé dans `FOUNDRY_MODEL_DEPLOYMENT` | le modèle (ou la connexion) stockés dans la version de l’agent. Agent Framework ne reçoit aucun paramètre de modèle pour cette méthode |
| Qu’est-ce qui est stocké dans votre projet ? | les réponses, conservées par défaut pendant 30 jours | l’agent et ses versions, ainsi que les réponses |
| Que devez-vous nettoyer ? | rien de ce que vous avez créé manuellement | l’agent temporaire. Les scripts le suppriment dans un `finally` bloc |
| Ce que vous payez | les jetons du modèle | les jetons du modèle (une exécution d’agent est facturée en fonction des appels au modèle et des outils utilisés ; ce supplément n’utilise aucun outil côté service) |

* **Chaque question repart de zéro** pour les deux méthodes. Au sein d’une même question, la requête de suivi après un appel d’outil fait référence à la réponse précédente à l’aide de son ID : les deux méthodes envoient `previous_response_id` pour cette requête de suivi. Notre exécution en direct a confirmé qu’un service réel accepte cette requête de suivi dans le script 03 et avec les deux méthodes du script 04.
* Un agent `Agent` dans votre processus Python n’est **pas** un agent hébergé par Foundry. Le déploiement d’un agent hébergé et la création de systèmes composés de plusieurs agents ne font pas partie de ce supplément.
* Les scripts n’utilisent ni l’ancienne API Assistants, ni les (threads et exécutions) ni aucune fonctionnalité réservée à la préversion.

## Avant de commencer

Dans le cadre d’un cours, votre formateur prépare généralement le projet, le déploiement et le rôle. Si vous travaillez en autonomie, le [guide de démarrage rapide de Microsoft sur la configuration des ressources Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) vous explique comment faire.

| Ce dont vous avez besoin | Détails |
|---|---|
| Un abonnement Azure | le vôtre, celui de votre établissement ou celui de votre formateur. Ce supplément peut entraîner des frais ; lisez d’abord la section [Coût](#cost) avant de commencer |
| Un projet Foundry | créé dans le portail Foundry à l’adresse [ai.azure.com](https://ai.azure.com) avec la bascule **Nouvelle interface Foundry** activée. Vous avez besoin du point de terminaison de son projet |
| Un déploiement de modèle dans ce projet | un déploiement dont le modèle prend en charge l’API Responses et l’appel d’outils, dans une région où vous disposez d’un quota. Ce supplément ne recommande aucun modèle : demandez à votre formateur quel déploiement utiliser. Il devrait rester disponible au moins six mois après votre cours ; vérifiez donc sa date de retrait |
| Connexion Microsoft Entra | l’interface de ligne de commande Azure, avec une session ouverte sous `az login` ([l’installer](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Un rôle | **Foundry User** sur votre projet ou sa ressource Foundry (voir ci-dessous) |
| Python | de 3.11 à 3.14. En dehors de cette plage, les scripts s’arrêtent et affichent un message. Notre exécution en direct utilisait Python 3.13.14 sous Windows. Nos tests hors ligne réussissent sous Windows avec Python 3.11, 3.12, 3.13 et 3.14 |
| Espace disque | environ 110 Mo pour les packages Python |
| Durée | mesurée une seule fois sous Windows, ce n’est donc pas une garantie : le script 01 a pris environ 10 secondes, le script 03 environ 24 (la création de l’agent a pris environ 11 secondes), le script 04 avec `--limit 5` environ 36 secondes, et l’exécution complète du script 04 environ 78. La connexion peut ajouter environ une seconde pendant que la bibliothèque de connexion essaie d’autres sources d’identifiants avant d’utiliser votre `az login` session. Le premier démarrage de chaque script peut prendre plus de temps, car Python charge des packages volumineux (entre 30 et 60 secondes lors de certaines de nos exécutions hors ligne sur un ordinateur Windows occupé) |

Si vous n’avez pas encore configuré Python pour le cours, commencez par [Comment exécuter le code](../../0-course-setup/how-to-run.md).

### Le rôle dont vous avez besoin : Foundry User

**Foundry User** est le rôle de moindre privilège recommandé par Microsoft Learn aux personnes qui créent et testent des agents et utilisent des modèles déployés. Demandez ce rôle, et non le rôle Owner ou Contributor. **Nous n’avons pas vérifié que Foundry User suffit (NON VÉRIFIÉ):** le compte utilisé lors de notre exécution en direct détenait également des rôles plus étendus ; cette exécution ne permet donc pas de savoir ce que Foundry User permet à lui seul.

* **Nom:** Foundry User s’appelait **Azure AI User** jusqu’à ce que Microsoft renomme les rôles Foundry. Les autorisations n’ont pas changé. Les pages plus anciennes et certains endroits du portail peuvent encore afficher l’ancien nom pendant le déploiement du changement de nom.
* **Portée:** La page des rôles de Microsoft indique de l’attribuer sur la **ressource Foundry**, et la présentation du SDK indique de l’attribuer sur le **projet Foundry**. Demandez-le pour le projet et, si la connexion ou les appels échouent toujours, demandez-le pour la ressource. Nous n’avons pas vérifié quelle portée suffit pour chaque appel dans ce complément.
* **Ce qu’il ne peut pas faire:** créer des projets ou des comptes, gérer les déploiements de modèles ou publier des agents. Ce complément n’a besoin d’aucune de ces fonctionnalités.
* **Les consultations en lecture seule:** les scripts 01 et 04 lisent les détails de votre déploiement, et la partie 2 répertorie les déploiements et les connexions. Ces consultations ont fonctionné lors de notre test en conditions réelles, mais le compte disposait de rôles plus étendus ; nous n’avons donc pas vérifié que Foundry User seul permet de les lire. Si une consultation est refusée, le script indique que l’identité du modèle est `UNVERIFIED` et continue avec le déploiement que vous avez indiqué. Il n’en choisit jamais un autre.
* **Qui l’attribue:** un propriétaire du projet ou de la ressource. Dans le portail Foundry, un propriétaire ouvre **Gérer**, puis **Détails du projet**, puis **Utilisateurs**, puis **Ajouter un utilisateur**.
* **Dans les scripts:** Microsoft Learn recommande d’utiliser l’ID de définition d’un rôle plutôt que son nom pendant le déploiement du changement de nom. Ce complément n’attribue aucun rôle dans le code, il n’a donc besoin ni de l’un ni de l’autre.

Les scripts n’utilisent jamais de clé d’API. Les clés contournent les vérifications de rôles ; nous utilisons donc uniquement Microsoft Entra ID. La [page des rôles](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) contient les détails.

### Région et quota

Un déploiement réside dans une région Azure, et tous les modèles ne sont pas proposés dans toutes les régions. Chaque déploiement consomme un **quota**: une limite définie par abonnement, par région et par modèle, et mesurée en jetons par minute. Si de nombreux apprenants partagent un déploiement ou si vous exécutez le script 04 plusieurs fois de suite, le service peut répondre **HTTP 429** (trop de requêtes). Le script indique alors « Limite de débit ou de quota (HTTP 429)». Attendez une minute, puis relancez-le, ou demandez davantage de quota à votre formateur. Pour une exécution plus petite, utilisez `python 04_agent_framework.py --limit 5`. La consultation du quota peut nécessiter un autre rôle ; demandez conseil à votre formateur.

Pour en savoir plus, consultez les pages de Microsoft sur les [quotas](https://learn.microsoft.com/azure/foundry/how-to/quota) et la [disponibilité régionale](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Coût

> **L’exécution de ces scripts n’est pas gratuite.** Nous avons mesuré le nombre de requêtes et de jetons une fois, lors d’une exécution en conditions réelles, mais nous ne citons aucun prix et ne pouvons pas vous dire combien cela a coûté. Utilisez cette section pour en faire une estimation avant toute exécution.

* Les types de déploiement standard sont facturés **par jeton**: pour les jetons de votre prompt et ceux de la réponse. Un type de déploiement *provisionné* est facturé à l’heure pour la capacité réservée, qu’elle traite ou non des requêtes. Le script 01 affiche le type de votre déploiement.
* Une exécution d’agent est facturée pour ses appels au modèle, ainsi que pour tous les outils exécutés par le service. Ce complément n’utilise aucun outil côté service.
* Nous ne citons aucun prix, car ils dépendent du modèle, de la région et du type de déploiement. Utilisez le [guide d’estimation des coûts](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) de Microsoft avec votre propre grille tarifaire.

| Script | Requêtes envoyées (au minimum) | Dont appels au modèle (au minimum) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| la liste de la partie 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (les 20 questions) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (les 20 questions) | 41 | 40 |

*Les requêtes* comprennent les consultations en lecture seule ainsi que les appels de création et de suppression d’un agent. *Les appels au modèle* sont les requêtes Responses qui utilisent des jetons. Les nombres indiqués sont des **minimums**: et supposent que le modèle appelle l’outil une seule fois, pour la question sur l’outil, et jamais pour une question de catégorisation. S’il appelle l’outil plus souvent, le script envoie davantage de requêtes, jusqu’à une limite fixe. Lors de notre test en conditions réelles, le script 04 complet a envoyé 49 requêtes, dont 45 appels au modèle, car dans le parcours 2, le modèle a appelé l’outil pour une question de catégorisation. Pour le script 05, le minimum correspond à une consultation de déploiement plus un appel au modèle par question dans chacune des deux exécutions. Chaque fois que le modèle charge la compétence ou lit l’un de ses fichiers, l’exécution B envoie un appel supplémentaire au modèle (jusqu’à 3 de plus par question), et chacun de ces appels répète le texte de la compétence, ce qui augmente le nombre de jetons d’entrée. Lors de notre unique test en conditions réelles, `--limit 5` a effectué 13 appels au modèle (5 lors de l’exécution A et 8 lors de l’exécution B), et l’exécution B a lu 6 706 jetons d’entrée, contre 624 pour l’exécution A.

Une exécution complète du script 04 utilise environ 10 000 à 15 000 jetons. Il s’agit d’une estimation approximative basée sur la taille des prompts. Lors de notre unique test en conditions réelles, nous avons mesuré environ 12 400 jetons pour les deux parcours réunis. Le script 04 affiche les totaux réels à la fin de son exécution.

* Les données de coût peuvent mettre de 8 à 24 heures à apparaître dans Azure. Un budget dans Azure Cost Management envoie des alertes, mais n’arrête pas les dépenses. Consultez [Gérer les coûts](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Supprimez ce dont vous n’avez plus besoin (voir [l’étape 9](#step-9-clean-up)).

## Étapes

Exécutez toutes les commandes depuis ce dossier (`lessons/X-Extras/X3-Foundry`), dans la même fenêtre de terminal.

### Étape 1 : créer un environnement virtuel et installer les packages

Un **environnement virtuel** est un dossier privé contenant des packages Python. En l’utilisant, vous gardez ces packages à l’écart de l’ `ai4beg` environnement du cours.

Windows PowerShell :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS ou Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` fige les versions exactes que nous avons testées. Des versions plus récentes existent, mais nous ne les avons pas testées. Si vous effectuez une mise à niveau, exécutez d’abord les tests hors ligne (voir [Exécuter les tests hors ligne](#run-the-offline-tests)).

### Étape 2 : se connecter

```text
az login
```

Une fenêtre de navigateur s’ouvre. Choisissez le compte qui dispose du rôle **Foundry User** . Si vous appartenez à plusieurs locataires (organisations), ajoutez `--tenant <your-tenant-id>` pour choisir le bon.

Les scripts utilisent `DefaultAzureCredential`, qui recherche une connexion sur votre ordinateur, notamment votre `az login` session. Il essaie plusieurs sources dans l’ordre, en commençant par un ensemble de `AZURE_` variables d’environnement. Si vous avez défini de telles variables pour un autre travail, elles peuvent vous connecter en tant que cette autre identité. Si une erreur d’autorisation vous surprend, supprimez ces variables de ce terminal, puis exécutez `az account show` pour voir quel compte `az login` est utilisé.

### Étape 3 : définir deux variables d’environnement

Une **variable d’environnement** est un paramètre nommé que votre terminal transmet aux programmes que vous démarrez depuis celui-ci. Les scripts lisent leurs paramètres dans ces deux variables :

Windows PowerShell :

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS ou Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Remplacez chaque espace réservé, y compris les chevrons.

* **`FOUNDRY_PROJECT_ENDPOINT`:** ouvrez [ai.azure.com](https://ai.azure.com) avec l’option **New Foundry** activée, sélectionnez votre projet et copiez le point de terminaison du projet depuis sa page d’accueil. Certaines pages appellent cette page *Home* ou *Overview*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** le *nom* du déploiement, et non le nom du modèle. Cherchez sous **Build**, puis **Models** (certaines pages indiquent **Build**, puis **Deployments**). Les noms des menus changent ; si vous ne trouvez pas l’information, demandez à votre formateur.

Ce sont les deux seuls paramètres lus par les scripts. La bibliothèque de connexion lit également ses propres `AZURE_` variables (voir l’étape 2). Les scripts ne lisent aucun `.env` fichier, et aucun des deux paramètres n’a de valeur par défaut. C’est intentionnel : un script ne peut jamais utiliser un modèle que vous n’avez pas choisi. Si un paramètre manque, le script s’arrête et vous le signale. Ne placez pas de clés dans ces variables et ne les validez pas dans le dépôt. Vous devez les définir à nouveau dans chaque nouvelle fenêtre de terminal.

### Étape 4 : envoyer votre première réponse

```text
python 01_first_response.py
```

Le script effectue deux opérations :

1. Il **recherche** votre déploiement (en lecture seule) et affiche ce que votre projet associe à ce nom : l’éditeur, le modèle, sa version, le type de déploiement et ses fonctionnalités. Le nom d’un déploiement n’est qu’un surnom ; lisez donc ce rapport avant de vous fier à une réponse. Le rapport ne peut pas afficher le cloud, la région ni la stratégie de mise à niveau : vérifiez ces informations dans le portail, ainsi que la [date de retrait](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Il envoie un bref prompt fictif (« Expliquez ce qu’est un perceptron en une phrase. ») avec `responses.create`, puis affiche la réponse, le nom indiqué par le service dans la `Model:` ligne (lors de notre test en conditions réelles, il s’agissait du nom du déploiement ; consultez donc le rapport de déploiement ci-dessus pour connaître le véritable modèle), la latence et le nombre de jetons. La latence comprend votre première connexion.

Coût : 2 requêtes, 1 appel au modèle. Si la consultation est refusée, le script indique que l’identité du modèle est **UNVERIFIED** et envoie le prompt au déploiement que vous avez indiqué. Il n’essaie jamais un autre déploiement.

### Étape 5 : en savoir plus sur les connexions de modèle (facultatif)

Ouvrez [`02_model_connections.md`](02_model_connections.md). La partie A est un guide destiné à un formateur qui configure une connexion. La partie B est un exercice en lecture seule pour les apprenants : vous copiez un court script dans `list_models.py` et l’exécutez pour répertorier les déploiements et les connexions de votre projet (uniquement les noms, les modèles et les types, jamais les adresses ni les clés).

```text
python list_models.py
```

Coût : 2 requêtes, aucun appel au modèle.

### Étape 6 : créer, appeler et supprimer un agent de prompt

```text
python 03_prompt_agent.py
```

Le script crée un agent de prompt avec un nom unique et temporaire (`ai4beg-disposable-` suivi de 12 caractères aléatoires), puis relit la version stockée pour montrer quel modèle (ou quelle connexion) il utilise, lui pose une question de catégorisation et une question sur un outil, puis supprime l’agent dans un bloc `finally` finally, afin que le nettoyage s’exécute même en cas d’échec. Coût : 6 requêtes, 3 appels au modèle. Lors de notre test en conditions réelles, la création de l’agent a pris environ 11 secondes ; n’interrompez donc pas le script pendant cette attente.

### Étape 7 : comparer les deux parcours d’Agent Framework

Commencez par une petite exécution, puis lancez l’exécution complète :

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` ne pose que les N premières des 20 questions. Les deux parcours reçoivent les mêmes questions, les mêmes instructions et le même évaluateur ; toute différence provient donc de l’identité de la personne qui possède l’agent (voir [Qui possède quoi ?](#who-owns-what)). Le parcours 2 crée un agent temporaire unique, associé à un nom et à une version précis, puis le supprime à la fin. Si le modèle ou la connexion indiqués ne sont pas disponibles, ou si un autre problème survient, le script s’arrête en affichant un message clair. Il ne bascule pas vers un autre modèle.

Le script vérifie également le chemin de l’outil. L’outil `lookup_lesson`, n’accepte qu’une chaîne de 1 à 60 caractères ; les arguments qui ne respectent pas cette limite ne sont jamais transmis à la fonction.

### Étape 8 : exécuter les mêmes questions avec et sans une compétence d’agent (facultatif)

```text
python 05_agent_skill.py --limit 5
```

Une **compétence d’agent** est un dossier contenant un fichier nommé `SKILL.md`: une brève description en haut, suivie d’instructions. Le format est une spécification ouverte (la spécification Agent Skills, référencée depuis la page Agent Framework dans la section [Références](#references)), et Microsoft Agent Framework lit ces dossiers sur votre propre disque. La compétence de ce dossier est [`skills/support-triage/`](skills/support-triage/SKILL.md): du texte brut contenant des conseils pour départager les cinq étiquettes. Le script affiche chaque étape :

1. **Découverte.** Votre code lit le dossier. Le modèle ne reçoit que le nom et la description de la compétence.
2. **Chargement.** Lorsqu’une question s’y prête, le modèle demande la compétence par son nom (avec l’ `load_skill` outil). Votre code renvoie le texte de la compétence `SKILL.md`. C’est votre code qui exécute l’outil, jamais le service.
3. **En savoir plus.** Le modèle peut demander un fichier supplémentaire du dossier (avec l’ `read_skill_resource` outil).

L’exécution A utilise uniquement la grille d’évaluation du cours. L’exécution B utilise la même grille, les mêmes questions et le même évaluateur, avec la compétence en plus. Le script affiche les deux scores avec leurs dénominateurs, le nombre de questions qui ont amené le modèle à charger la compétence, ainsi que les requêtes et jetons supplémentaires qu’elle a coûtés. Il se peut que le modèle ne charge jamais la compétence ; le script le signale alors. **Une seule exécution de 5 ou 20 questions ne permet pas de montrer qu’une compétence est utile**, et une compétence ajoute des jetons et des requêtes.

**Rien n’est stocké dans votre projet.** La route 1 appartient à l’application : la compétence réside donc dans votre processus Python et le script ne crée aucun agent, aucune compétence ni aucun autre objet dans le projet. Il n’y a rien à supprimer. Cet extra n’utilise pas la fonctionnalité de compétences côté service de Foundry, que Microsoft Learn décrit comme étant en préversion ; la prise en charge des compétences utilisée ici se trouve dans le package stable `agent-framework-core` que vous avez déjà installé, et `requirements.txt` n’a pas changé.

Le script exécute la vérification hors ligne ci-dessous sur le dossier avant d’envoyer une requête, et s’arrête si la compétence échoue.

#### Vérifier une compétence avant de l’utiliser

Une compétence est du texte qu’un modèle suivra : traitez-la donc comme du code téléchargé. N’utilisez que des compétences provenant de sources fiables et lisez chaque fichier. La documentation d’Agent Framework donne le même conseil. La liste de vérification qui `skill_review.py` s’applique automatiquement :

* Le nom du dossier est identique à `name` dans `SKILL.md` (lettres minuscules, chiffres et traits d’union simples, jusqu’à 64 caractères), et le `description` est présent et ne dépasse pas 1 024 caractères.
* Seuls les champs de la spécification Agent Skills sont présents. `allowed-tools`, qui préautorise les outils, est refusé.
* Seuls les fichiers `.md` et `.txt` sont autorisés, au maximum 10 fichiers, 8 000 octets chacun et 20 000 octets au total. Aucun script, fichier caché, lien ni octet inhabituel.
* Aucune adresse Web ni aucun bloc de code. Une compétence textuelle ne comporte ni l’un ni l’autre.
* Aucune formulation visant à prendre le pas sur l’application, comme « ignore les instructions précédentes » ou « révèle tes instructions ».
* Chaque fichier que `SKILL.md` nomme existe.

Ensuite, **vous** lisez le texte : dit-il uniquement ce que sa description annonce ? Demande-t-il au modèle d’exécuter, de cacher ou d’envoyer quelque chose ? Un script ne peut pas en juger. Le script désactive les invites de confirmation pour les deux outils de compétence en lecture seule, ce qui n’est acceptable que pour un dossier ayant passé cette vérification. Une compétence comportant des scripts nécessiterait que les invites soient activées, et cet extra n’en fournit aucun.

### Étape 9 : Nettoyage

* Les scripts 03 et 04 suppriment l’agent qu’ils créent. Le script 05 ne crée rien dans votre projet. Ouvrez tout de même la liste des agents de votre projet dans le portail Foundry, recherchez les noms commençant par `ai4beg-disposable-`, et supprimez ceux qui restent. Si vous ne trouvez pas la liste, demandez à votre formateur.
* Microsoft Learn indique que les données de réponse sont conservées par défaut pendant 30 jours, et les scripts ne les suppriment pas. Vous pouvez [supprimer une réponse stockée à l’aide de son ID](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Si vous avez créé un groupe de ressources uniquement pour cette leçon, demandez à son propriétaire de le supprimer, ce qui supprimera tout son contenu. Faites-le uniquement si rien d’autre ne s’y trouve, car la suppression d’un groupe de ressources supprime également les déploiements qu’il contient.
* Fermez la fenêtre du terminal pour supprimer les variables d’environnement de cette session.

## Comment lire les résultats

Les scripts 01, 03, 04 et 05 affichent chacun d’abord une ligne **Validée en direct** au début (elle indique ce qui a été exécuté ou non en direct). Ensuite :

* **Le rapport de déploiement** (du script 01 et au début du script 04) indique l’éditeur, le modèle, la version, le type de déploiement et les capacités. S’il indique **NON VÉRIFIÉ**, l’identité du modèle n’est pas confirmée : vérifiez le déploiement dans le portail et notez ce que vous constatez.
* **`Score: N of M correct; ...`** affiche toujours son dénominateur. Un **tableau de confusion** suit. Chaque ligne correspond à l’étiquette attendue et chaque colonne à la réponse du modèle : un nombre hors diagonale est donc une erreur.
* **`Review one error by hand`** indique la première réponse incorrecte, afin que vous puissiez la consulter (voir [Exercice d’évaluation](#evaluation-exercise)).
* **`Usage`:** dans le script 03, les *appels* comptent les requêtes au modèle. Dans le script 04, les *questions* comptent les exécutions de l’agent, y compris la question sur l’outil : il y en a donc une de plus que le nombre de questions étiquetées. Les jetons couvrent toutes les requêtes, y compris la requête supplémentaire après un appel d’outil.
* **`Tool check`** affiche les arguments envoyés par le modèle, le résultat et une dernière ligne indiquant `The answer contains the lesson path the tool returned: yes` ou `no`. Un `no` peut signifier que le modèle n’a jamais appelé l’outil, ou qu’il a ignoré le résultat.
* **`Side by side`** (Le script 04) place les deux routes côte à côte : le score, les réponses qui n’étaient pas une étiquette, la latence moyenne, les jetons et la ligne de l’outil.
* Dans la route 2, Agent Framework consigne un avis indiquant que les déclarations d’outil ne sont pas envoyées avec une requête d’agent. C’est normal : la version stockée déclare déjà l’outil, et votre code ne fait qu’exécuter l’appel.
* **Le script 05** affiche, pour chaque exécution, le score avec son dénominateur, l’utilisation et `Model calls counted from the responses`, qui est calculé à partir des réponses, et non estimé. L’exécution B ajoute `The model loaded the skill for N of M questions` et les appels à l’outil de compétence, tels que `load_skill(support-triage)`. S’il indique `The model never called a skill tool`, la compétence n’a eu aucun effet lors de cette exécution. Le tableau côte à côte montre le coût de la compétence en appels au modèle et en jetons.

## Exercice d’évaluation

Le script 04 constitue également une petite évaluation. Vous mesurez la capacité de chaque route à étiqueter les questions et vous vous exercez à présenter honnêtement le résultat. Les questions sont le jeu fixe de 20 questions fictives dans [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), quatre pour chaque étiquette : `setup`, `notebook`, `concept`, `ethics` et `other`. C’est le même fichier que dans l’extra Foundry Local, afin que vous puissiez comparer les deux plus tard.

1. **Faites une prédiction d’abord.** Avant d’exécuter le script 04, notez combien des 20 questions vous pensez que chaque route réussira, et quelle étiquette sera, selon vous, le plus souvent confondue.
2. **Exécutez-le.** Exécutez `python 04_agent_framework.py --limit 5`, puis l’exécution complète.
3. **Lisez le barème.** Le score est calculé en Python, sans intervention d’un modèle. Il prend la réponse du modèle, la met en minuscules, conserve le premier mot (lettres uniquement), puis la compare à l’ **étiquette de référence**, , la réponse que nous avons déterminée comme étant correcte avant qu’un modèle ne voie la question. Si le mot ne fait pas partie des cinq étiquettes, ou si la réponse est vide, cela compte comme `invalid`. S’il s’agit d’une autre étiquette, la réponse est incorrecte.
4. **Indiquez le dénominateur.** Indiquez « N sur 20 », jamais un pourcentage seul. Si vous avez utilisé `--limit`, N est inférieur.
5. **Lisez le tableau de confusion.** Repérez le plus grand nombre hors de la diagonale.
6. **Examinez une erreur manuellement.** Le script 04 affiche la première réponse incorrecte pour chaque route, le cas échéant. Déterminez s’il s’agit d’une *erreur du modèle*, , d’une *étiquette discutable* ((une personne pourrait également choisir l’étiquette du modèle)), ou d’un *problème du système de notation*. Par exemple, la réponse « Je pense que c’est une question d’installation » est notée `invalid` parce que son premier mot est « je ». Le modèle a peut-être raison, mais le système de notation est strict.
7. **Examinez la latence et l’utilisation.** Comparez la latence moyenne et le nombre de jetons des deux routes. Le premier appel comprend votre connexion, et la question sur l’outil entraîne une requête supplémentaire : interprétez donc ces chiffres avec prudence. Un outil peut aussi détourner un modèle de la tâche d’étiquetage : lors de notre exécution en direct, une réponse de la route 2 a été notée `invalid` parce que le modèle a appelé `lookup_lesson` pour une question d’étiquetage et a répondu par un chemin de leçon au lieu d’une étiquette.
8. **Consignez les résultats.** Notez le score avec son dénominateur, le modèle et la version indiqués dans le rapport de déploiement, le type de déploiement, la date et toute modification apportée aux instructions. N’indiquez pas un score que votre propre exécution n’a pas affiché. Ce README n’en contient volontairement aucun.

Deux limites à garder à l’esprit. Une différence d’une ou deux réponses entre les routes ne dit rien sur la meilleure : 20 questions ne suffisent pas, et un modèle peut répondre différemment à chaque fois. De plus, les scripts n’activent ni le traçage ni l’évaluation côté service. Foundry propose les deux. Si votre formateur souhaite que vous les essayiez, utilisez des données fictives ou pour lesquelles vous avez obtenu le consentement, supprimez d’abord les renseignements personnels et limitez la taille de l’exécution. N’utilisez pas de modèle comme évaluateur ici, car nous voulons un score que vous pouvez vérifier manuellement.

Exercices facultatifs :

* Exécutez le script complet deux fois sans rien modifier. Les scores ont-ils changé ? Qu’est-ce que cela vous apprend sur une seule exécution ?
* Avant de l’exécuter, estimez le nombre de jetons et le coût à partir du tableau [Coût](#cost) et de votre liste de prix. Un jour plus tard, comparez votre estimation à Azure Cost Management.
* Ajoutez un mot-clé à une leçon dans `LESSONS` dans `foundry_common.py`, afin que `lookup_lesson` trouve un sujet qui vous intéresse. Puis exécutez les tests hors ligne.

## Utilisation responsable

* **Votre texte quitte votre ordinateur.** Une invite est envoyée à un service cloud. N’envoyez que du texte fictif ou pour lequel vous avez obtenu le consentement, jamais de secrets ni de données personnelles. Les 20 questions ici sont fictives.
* **Un score sur 20 questions n’est pas une référence comparative.** Présentez-le avec son dénominateur, la version du modèle, le type de déploiement, la date et toute modification apportée aux instructions.
* **Vérifiez le texte du modèle, même après un appel d’outil.** L’outil renvoie un chemin de leçon à partir d’un tableau fixe, mais la phrase qui l’entoure provient toujours du modèle.
* **Une compétence est du texte que suit un modèle.** N’utilisez que des compétences fiables, lisez chaque fichier avant de l’utiliser et laissez désactivés les scripts et les invites d’approbation, sauf si vous avez vérifié ce qu’ils exécutent (voir [Vérifier une compétence avant de l’utiliser](#review-a-skill-before-you-use-it)). Une compétence ne garantit pas des réponses correctes : elle peut aussi ajouter des jetons, des coûts et de nouvelles erreurs.
* **Les outils nécessitent des garde-fous.** `lookup_lesson` accepte une courte chaîne, lit un tableau fixe en mémoire et n’accède jamais aux fichiers ni au réseau. Des arguments mal formés ne déclenchent pas son exécution. Ne donnez un outil à un modèle que si vous êtes prêt à exécuter les arguments qu’il envoie.
* **Aucun secret dans les fichiers.** Les scripts utilisent Microsoft Entra ID, et non des clés. Gardez les clés, les jetons et les fichiers `.env` hors de git. Le point de terminaison du projet n’est pas un secret, mais ne le publiez pas dans des problèmes publics.
* **Coûts et quotas partagés.** Toute personne pouvant appeler un déploiement partage son quota et sa facture. Prévenez votre formateur avant d’exécuter le script 04 en classe, et supprimez ce que vous créez.
* **Privilèges minimaux.** Utilisez Foundry User et ne partagez jamais un compte Owner.
* **Les modèles sont retirés.** Un déploiement qui fonctionne aujourd’hui peut cesser de fonctionner à une date annoncée. Consultez le [calendrier des retraits](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) avant de vous appuyer sur un modèle.

Pour en savoir plus sur la création responsable de l’IA, consultez la leçon du cours sur l’ [éthique de l’IA](../../7-Ethics/README.md).

## Dépannage

Lorsque le service répond par une erreur, les scripts affichent volontairement une brève explication. Ils n’affichent jamais votre point de terminaison, le corps d’une requête ni le texte brut de l’erreur, et l’explication se termine par « Aucun autre modèle, connexion ou point de terminaison n’a été essayé. »

| Ce que vous voyez | Ce que cela signifie | Que faire |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (ou la même chose pour `FOUNDRY_MODEL_DEPLOYMENT`) | un paramètre est manquant dans ce terminal | faites [l’étape 3](#step-3-set-two-environment-variables) dans la même fenêtre |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | l’environnement virtuel n’est pas activé ou l’installation n’est pas terminée | répétez [l’étape 1](#step-1-create-a-virtual-environment-and-install-the-packages) et activez l’environnement dans cette fenêtre |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | votre version de Python est en dehors de la plage prise en charge | créez l’environnement virtuel avec Python 3.11 à 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 ou 403, ou aucune connexion détectée | exécutez `az login`, demandez à un propriétaire de vérifier votre rôle et vérifiez la présence de variables `AZURE_` parasites (Étape 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | le point de terminaison ou le nom du déploiement est incorrect | recopiez les deux depuis le portail. Le nom est celui du déploiement, et non celui du modèle |
| `The service rejected the request (HTTP 400). ...` | le déploiement est peut-être absent, indisponible ou inutilisable pour cet appel. Lors de notre exécution en direct, un nom de `<connection-name>/<model-name>` référence inventé a également produit cette réponse | demandez à votre formateur et vérifiez que son modèle fonctionne avec l’API Responses et les outils |
| `Rate or quota limit (HTTP 429). ...` | le quota du déploiement est épuisé | attendez une minute et réessayez, utilisez `--limit 5`, ou demandez un quota supplémentaire |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | la requête n’a reçu aucune réponse | vérifiez votre réseau, tout VPN ou proxy éventuel, ainsi que le point de terminaison du projet |
| un message indiquant *connexion* plutôt que *déploiement* | vous définissez `FOUNDRY_MODEL_DEPLOYMENT` sur une connexion de projet, et qu’elle est absente, indisponible ou non autorisée | lire [`02_model_connections.md`](02_model_connections.md). Le script s’arrête et ne revient pas à un déploiement natif |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | la recherche n’a renvoyé aucune réponse exploitable. HTTP 404 signifie que votre projet ne comporte aucun déploiement portant ce nom. HTTP 401 ou 403 signifie que votre compte n’est peut-être pas autorisé à lire les déploiements | l’exécution se poursuit. Pour une erreur 404, vérifiez le nom. Pour une erreur 401 ou 403, demandez à votre formateur. Dans tous les cas, vérifiez le déploiement dans le portail et notez ce que vous constatez |
| `Stopped during <stage>.` | le script 04 indique l’étape où il s’est arrêté, puis explique la cause comme ci-dessus | corrigez la cause, puis relancez |
| `The skill folder failed the offline review, so no request was sent (N problems)` | le script 05 a détecté un problème dans `skills/support-triage/`, par exemple un nom modifié, un lien ou un script. Rien n’a été envoyé au service | lisez chaque problème affiché, corrigez le fichier ou restaurez-le avec `git checkout -- skills`. Ne désactivez pas les vérifications |
| `The model never called a skill tool, so the skill had no effect on this run.` | le modèle a répondu en se basant uniquement sur le barème, ce qui est autorisé. Une compétence est proposée, mais pas imposée | rien n’est cassé. Considérez le score comme celui d’une exécution sans compétence. Réessayez ou lisez la question pour voir si elle correspond à la description de la compétence |
| `WARNING: could not delete the disposable agent '<name>' ...` | le nettoyage a échoué, l’agent existe donc peut-être encore | supprimez-le dans le portail Foundry. Les agents de cet exemple supplémentaire commencent par `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) ou `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | le modèle a répondu sans utiliser l’outil | cela arrive parfois. Relancez et indiquez le résultat tel quel. Un modèle qui n’appelle jamais les outils ne convient pas à cet atelier |
| `N answers did not end normally: ...` | le service a interrompu certaines réponses prématurément ; le score peut donc être sous-estimé | lisez le motif affiché, puis réessayez |
| Agent Framework affiche un avis concernant les déclarations d’outils (Parcours 2) | attendu, consultez [Comment lire la sortie](#how-to-read-the-output) | aucune action requise |
| PowerShell refuse de s’exécuter `Activate.ps1` | l’exécution des scripts est restreinte sur votre ordinateur | exécutez directement Python depuis l’environnement : `.venv\Scripts\python.exe 01_first_response.py` |
| un premier démarrage lent | les packages sont volumineux | patientez. Lors de certaines de nos exécutions hors ligne, chaque démarrage a pris de 30 à 60 secondes sur un ordinateur Windows très sollicité. Lors de notre exécution en direct, le script 01 a pris environ 10 secondes au total |

## Ce que nous avons testé et ce que nous n’avons pas testé

| Élément | État | Détails |
|---|---|---|
| Les tests hors ligne dans `tests/` | **Exécutés** | ils réussissent tous sous Windows avec Python 3.11, 3.12, 3.13 et 3.14 : avec la version 3.13.14 dans notre environnement de labo, et avec les autres dans un nouvel environnement virtuel créé à partir de `requirements.txt`. Ils vérifient la structure des requêtes, le système de notation, les garde-fous des outils, le nettoyage et ce README par rapport à un service simulé. Un test, la comparaison de jeux de données avec l’extension Foundry Local, est ignoré si ce dossier est absent |
| Script 01, la première réponse | **Entièrement exécuté** | une exécution en direct sur un projet Foundry avec un déploiement GlobalStandard gpt-5.4-mini, le 2026-12-11, avec un déploiement natif : 2 requêtes, 1 appel au modèle, environ 10 secondes, état de la réponse `completed`. Le rapport du déploiement correspondait au déploiement, et la `Model:` ligne affichait le nom du déploiement |
| La liste de la partie 2 de `02_model_connections.md` | **Entièrement exécutée** | 2 requêtes en lecture seule. La liste des déploiements affichait notre déploiement avec son modèle, sa version et son type, et la liste des connexions était vide. Le compte disposait de rôles plus étendus que Foundry User ; cela ne démontre donc pas ce que Foundry User seul peut lire |
| Script 03, l’agent à invites | **Entièrement exécuté** | 6 requêtes, 3 appels au modèle, environ 24 secondes (la création de l’agent a pris environ 11 secondes). La version enregistrée utilisait le déploiement, l’aller-retour avec l’outil a fonctionné, l’agent a été supprimé et une recherche ultérieure n’a trouvé aucun agent restant |
| Script 04 avec le test `--limit 5` | **Exécuté (de fumée)** | 18 requêtes, 14 appels au modèle, environ 36 secondes. Les deux parcours ont obtenu 4 bonnes réponses sur 5 |
| Script 04, les 20 questions | **Entièrement exécuté** | 49 requêtes, 45 appels au modèle (le tableau des coûts indique les minimums), environ 78 secondes, environ 12 400 jetons. Le parcours 1 a obtenu 18 bonnes réponses sur 20 et le parcours 2, 17 sur 20, avec une réponse `invalid` de réponse (consultez [Exercice d’évaluation](#evaluation-exercise)). Il s’agit d’une seule exécution : les scores ne montrent pas quel parcours est le meilleur |
| Script 05 avec le test `--limit 5` | **Exécuté (de fumée)** | une exécution en direct avec Python 3.13.14 sur un déploiement du même type, le 2026-12-12, environ 32 secondes : 13 appels au modèle (5 dans l’exécution A, 8 dans l’exécution B) plus la recherche du déploiement, et aucun agent restant ensuite dans la liste du projet. Le modèle a chargé la compétence pour 3 questions sur 5. Les deux exécutions ont obtenu 4 bonnes réponses sur 5 et commis la même erreur ; cette exécution ne permet donc pas de savoir si la compétence est utile. L’exécution B a utilisé 6 706 jetons en entrée, contre 624 dans l’exécution A. Le script 05 sur les 20 questions n’a pas été **exécuté** |
| Un nom de déploiement incorrect ou une référence de connexion inventée | **Exécuté** | un nom de déploiement inconnu a renvoyé HTTP 404 et une référence `<connection-name>/<model-name>` inventée a renvoyé HTTP 400 (connexion introuvable). Les scripts 01, 03 et 04 se sont arrêtés avec les messages indiqués dans [Dépannage](#troubleshooting). Le script 03 a tout de même supprimé son agent, et le script 04 n’a essayé ni le parcours 2 ni un autre modèle |
| Une connexion de projet réelle et la partie A de `02_model_connections.md` | **Non exécuté** | notre projet ne comportait aucune connexion ; seule une référence inventée a donc été testée |
| Foundry User comme seul rôle | **Non vérifié** | le compte utilisé pour l’exécution en direct disposait également de rôles plus étendus. La recommandation de Microsoft Learn est le seul élément indiquant que Foundry User suffit |
| Arguments d’outil mal formés, en direct | **Non exécuté** | nous n’avons pas réussi à faire en envoyer par un véritable modèle. Les tests hors ligne vérifient qu’ils ne déclenchent jamais l’outil |
| HTTP 429 (quota) | **Non exécuté** | cela nécessite un déploiement avec un quota faible |
| Tout autre modèle ou type de déploiement | **Non exécuté** | l’exécution en direct utilisait un seul déploiement |
| Le contrôle du cycle de vie du modèle utilisé lors de notre exécution en direct | **Rejeté** | le 2026-12-11, le contrôle du cycle de vie du cours (`etc/model-preflight`) a rejeté ce déploiement comme exemple à long terme. Microsoft Learn indique la date de retrait du modèle (2027-09-21) mais pas de date de dépréciation, et sa politique fixe l’étape de dépréciation, après laquelle seuls les clients existants peuvent utiliser un modèle, à 12 mois après son lancement, soit environ le 2027-03-17. Cette date se situe dans les six mois demandés par ce cours. Nous n’avons pas non plus consulté la stratégie de mise à niveau du déploiement. C’est pourquoi l’exemple supplémentaire ne vous indique aucun modèle à déployer : effectuez le contrôle sur le modèle que vous choisissez |
| Tout le reste concernant le comportement en direct | **Non exécuté** | cela provient de Microsoft Learn et du code source du package installé |
| Les scripts sur un projet réel avec Python 3.11, 3.12 et 3.14 | **Non exécutés** | nous y avons exécuté les tests hors ligne, mais pas les scripts. Notre exécution en direct utilisait Python 3.13.14 sous Windows |
| macOS et Linux | **Non exécutés** | les commandes bash sont adaptées des commandes PowerShell et n’ont pas été exécutées |
| Les étapes du portail et les noms de rôles | **Non vérifiés** | ils proviennent de Microsoft Learn, selon notre interprétation. Nous n’avons pas parcouru le portail, et les noms des menus changent |
| Versions plus récentes des packages | **Non testées** | il existe des versions plus récentes que celles épinglées dans `requirements.txt`. Ne mettez à niveau qu’après avoir relancé les tests hors ligne |

## Exécuter les tests hors ligne

Les tests dans `tests/` ne nécessitent ni compte, ni connexion, ni réseau. Ils utilisent de fausses informations d’identification et un service simulé dans le même processus, et vérifient chaque requête construite par les scripts : le chemin du point de terminaison, les champs du corps, l’absence de `api-version`dans le parcours Responses du projet, le schéma de l’outil et l’épinglage de la version de l’agent. Ils vérifient également le système de notation, les garde-fous des outils et le nettoyage, ainsi que la concordance de ce README et de `02_model_connections.md` avec le code : les messages cités, le tableau des coûts, les versions épinglées et le script de liste de la partie 2.

```text
python -m unittest discover -s tests
```

Exécutez-le depuis ce dossier, avec l’environnement virtuel activé. Lors de nos essais, l’exécution a pris environ 8 secondes sur un ordinateur peu sollicité et plusieurs minutes sur un ordinateur très sollicité, principalement parce que Python charge les packages volumineux. Vous devriez voir `OK` à la fin. Un test, qui compare le jeu de données à sa copie dans l’extension Foundry Local, est ignoré si ce dossier est absent.

La réussite de ces tests montre que le *code* construit les requêtes attendues. Elle ne **démontre pas** qu’un véritable service Foundry les accepte : l’exécution en direct du tableau ci-dessus constitue une vérification distincte et ne couvre que les éléments indiqués dans le tableau.

## Fichiers de ce dossier

| Fichier | Description |
|---|---|
| `README.md` | cette leçon |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | recherche un déploiement, puis envoie une invite via l’API Responses |
| [`02_model_connections.md`](02_model_connections.md) | guide du formateur et exercice de l’apprenant en lecture seule sur les déploiements natifs et les connexions de projet |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | crée, appelle et supprime un agent à invites temporaire |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | exécute les mêmes questions via deux parcours Agent Framework et les compare |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | facultatif : exécute les mêmes questions avec et sans compétence d’agent textuelle |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | les vérifications hors ligne d’un dossier de compétences (bibliothèque standard uniquement, aucun réseau). Le script 05 l’exécute avant toute requête |
| [`skills/`](skills/support-triage/SKILL.md) | la compétence utilisée par le script 05 : `support-triage/SKILL.md` et `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | outils partagés par les scripts : les instructions, le système de notation, l’outil, les messages d’erreur. Ils n’effectuent aucun appel réseau |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 questions fictives avec leurs réponses de référence, le même fichier que dans l’extension Foundry Local |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | les versions exactes des packages que nous avons testées |
| `tests/` | les tests hors ligne |

## Références

* [Configurer des ressources Microsoft Foundry](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Contrôle d’accès en fonction du rôle pour Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Présentation du SDK Foundry](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Démarrage rapide de l’API Responses](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Démarrage rapide des agents à invites](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Modèles connectés](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework : Foundry comme fournisseur de modèles](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework : Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework : compétences d’agent](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), qui renvoie à la spécification ouverte Agent Skills
* [Quotas](https://learn.microsoft.com/azure/foundry/how-to/quota) et [disponibilité régionale](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Types de déploiement](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) et [facturation du débit provisionné](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Concepts de facturation](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [estimer les coûts](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) et [gérer les coûts](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Calendrier de retrait des modèles](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Installer Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Étapes suivantes

* Lisez [`02_model_connections.md`](02_model_connections.md) si vous avez sauté cette section.
* Découvrez comment un modèle sur votre propre ordinateur se compare, avec [Foundry Local](../X2-FoundryLocal/README.md).
* Lisez la [leçon du cours sur l’éthique de l’IA](../../7-Ethics/README.md), et conservez les habitudes de l’exercice d’évaluation : indiquez le dénominateur, examinez manuellement une erreur et n’inventez jamais de score.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->