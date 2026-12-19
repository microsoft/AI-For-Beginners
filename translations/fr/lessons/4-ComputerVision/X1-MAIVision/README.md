# Facultatif : générer et modifier des images avec un modèle d’image MAI

> **État : testé en direct sur un modèle, avec des limites.** Le 2026-12-11, les `generate` et `edit` opérations, la connexion avec Microsoft Entra ID, les vérifications de taille, le budget d’images et les messages d’erreur pour un nom de déploiement incorrect et pour un nombre excessif de requêtes (429) ont été exécutés sur un déploiement de test privé d’un modèle d’image MAI. La connexion par clé API, les erreurs de filtre de contenu, les redirections, les modifications JPEG et multi-images, ainsi que les tailles supérieures à 1 048 576 pixels n’ont pas été **été** testées en direct (seules certaines ont été testées avec un faux serveur local). Ce modèle de test sera retiré le 2027-05-01 ; il ne respecte donc pas la règle des six mois de ce cours. Ce labo ne nomme aucun modèle par défaut et n’en recommande aucun. Voir [Avant de commencer](#before-you-start).

Il s’agit d’un labo hébergé **facultatif** . Le reste des leçons sur la vision s’exécute sur votre ordinateur. Celui-ci appelle un modèle hébergé dans le cloud ; il nécessite donc un compte Azure et un modèle déployé, et chaque image vous est facturée.

## Ce que vous allez apprendre

- Comment demander à un modèle d’image de **générer** une image à partir d’un texte.
- Comment lui demander de **modifier** une image que vous lui fournissez.
- Comment limiter le coût et la taille d’un labo grâce à un budget d’images intégré.
- Comment utiliser les images générées de manière responsable.

## Ce que les modèles d’image MAI peuvent et ne peuvent pas faire

Les modèles d’image MAI prennent en entrée **du texte et des images, et produisent une image en sortie**. Ils créent et modifient des images.

En revanche, ils ne **peuvent pas** examiner une image et vous dire ce qu’elle contient. D’après les pages Microsoft Learn que nous avons consultées le 2026-12-11, aucun modèle MAI ne fait de classification d’images, de détection d’objets ou de segmentation. C’est pourquoi les leçons sur la classification, la détection et la segmentation de cette section restent inchangées. Le but de ces leçons est d’apprendre le fonctionnement de ces modèles.

## Avant de commencer

### Vérifiez d’abord le cycle de vie du modèle

La disponibilité des modèles évolue rapidement. Le **2026-12-11** nous avons constaté ce qui suit :

| Famille de modèles | Informations indiquées par Microsoft Learn |
|---|---|
| MAI-Image-2.5, 2.5-Flash, 2.5-Pro | Préversion, **retirés le 2026-11-24** |
| MAI-Image-2.6, 2.6-Flash | Indiqués comme étant en disponibilité générale dans le [calendrier de retrait](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) avec un retrait prévu le **2027-05-01**. La page des [modèles](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure) les indique comme étant en préversion. Learn se contredit ici. |
| MAI-Image-2.7, 2.7-Flash | Préversion. Aucune ligne ne les mentionne encore dans le calendrier de retrait. |

Ainsi, **aucun modèle d’image MAI n’était à la fois en disponibilité générale et suffisamment éloigné de sa date de retrait** au moment de la rédaction de cette leçon. Consultez le calendrier de retrait, choisissez un modèle toujours disponible et utilisez le nom de son déploiement là où cette leçon indique `<your-deployment-name>`. Le calendrier est la source de référence, pas ce tableau.

### Coût

Chaque image est payante. Nous n’avons pas pu lire le prix actuel, car (la page de tarification Azure charge ses chiffres à l’aide de scripts). Consultez la [page de tarification Azure](https://azure.microsoft.com/pricing/) avant de commencer. Un exemple de Microsoft indiquait $0.05 par image pour MAI-Image-2.5, qui est retiré ; ne vous fiez donc pas à ce prix.

Le notebook utilise **5 images** et s’arrête à **10**. Ne modifiez le budget que si vous comprenez le coût.

### Limites de débit

Les nouveaux comptes peuvent être soumis à des limites basses. Learn indique, pour les modèles 2.6, une limite de niveau 1 de 6 requêtes par minute, et de 2 par minute pour les modèles 2.5 ; le niveau 0 (gratuit) est à 0. Si vous obtenez une erreur « too many requests » (HTTP 429, code `RateLimitReached`), attendez le délai indiqué par le service dans l’ `retry-after-ms` en-tête (le message l’indique en secondes) puis réessayez. Un déploiement de très faible capacité renvoie souvent cette erreur, même pour des requêtes uniques consécutives. Le code ne réessaie pas à votre place, volontairement, afin que vous ne payiez jamais pour une nouvelle tentative cachée. Une erreur 429 ne produit aucune image et ne compte donc pas dans votre budget d’images.

Deux autres observations faites lors du test en direct : un nom de déploiement incorrect renvoie une erreur HTTP 404 avec le code `DeploymentNotFound`, et une modification renvoie un PNG dont les dimensions ne correspondent pas toujours à celles de l’image d’entrée (une image d’entrée de 768 x 768 a été renvoyée en 1024 x 1024). Lisez donc les dimensions du résultat au lieu de les supposer identiques.

### Ce dont vous avez besoin

- Un abonnement Azure et une ressource Microsoft Foundry.
- Un modèle d’image MAI déployé. Le déploiement nécessite un rôle tel que Contributeur aux services Cognitive Services.
- L’autorisation d’appeler le modèle. Nous n’avons pas pu déterminer quel rôle de plan de données est nécessaire dans Entra ID ; demandez au propriétaire de la ressource.
- Python 3 (les tests hors ligne ont été exécutés avec la version 3.13).

## Configuration

```bash
cd lessons/4-ComputerVision/X1-MAIVision
pip install -r requirements.txt
```

Définissez ces variables d’environnement. Le notebook les lit sans jamais les afficher.

| Variable | Signification |
|---|---|
| `MAI_ENDPOINT` | L’adresse de votre ressource, par exemple `https://<resource>.services.ai.azure.com` (sans chemin à la fin) |
| `MAI_IMAGE_DEPLOYMENT` | Le nom que vous avez donné à votre déploiement. Il n’y a pas de valeur par défaut. |
| `MAI_API_KEY` | Facultatif. Si cette variable n’est pas définie, le code se connecte avec Microsoft Entra ID. |

**Privilégiez Microsoft Entra ID.** Cette méthode utilise votre propre connexion (par exemple après `az login`) et aucun secret ne risque de fuiter. N’utilisez une clé que si nécessaire, conservez-la dans une variable d’environnement et ne la collez jamais dans un notebook ni ne la validez dans un dépôt.

## Exécuter le labo

Ouvrez [MAIImageFoundry.ipynb](MAIImageFoundry.ipynb) et exécutez les cellules une par une. Le notebook va :

1. Se connecter et vérifier vos paramètres avant d’envoyer quoi que ce soit.
2. Générer une image d’une tasse.
3. Modifier cette image.
4. Dessiner une esquisse sommaire avec Pillow et la transformer en image.
5. Comparer une invite vague à une invite précise.
6. Montrer le budget restant.

[mai_image_client.py](../../../../../lessons/4-ComputerVision/X1-MAIVision/mai_image_client.py) est un petit client que vous pouvez lire. Il vérifie les dimensions des images **avant** l’envoi : chaque côté doit mesurer au moins 768 pixels et le total ne doit pas dépasser 1 048 576 pixels par défaut (la limite documentée la plus stricte, ce qui garantit son fonctionnement partout). Certains modèles acceptent des valeurs plus élevées ; la fiche du modèle MAI Image 2.7 indique 4 194 304. Vous pouvez transmettre des valeurs plus grandes `Limits` si votre modèle le permet.

Pour exécuter les tests hors ligne (aucun compte Azure n’est nécessaire):

```bash
python -m unittest discover -s tests -v
```

## Utiliser les images de manière responsable

Les modèles d’image peuvent tout de même produire des images préjudiciables ou injustes, même avec les filtres de sécurité de Microsoft. Learn cite la violence, le contenu sexuel, les personnalités publiques et les marques déposées parmi les domaines à risque.

- **Ne** générez ni ne modifiez des images de personnes réelles sans leur consentement, et ne les utilisez pas pour imiter quelqu’un.
- **Ne** modifiez pas les photos d’enfants. Les modifications photoréalistes de personnes mineures sont bloquées par défaut.
- **N’** utilisez pas de données personnelles sensibles dans les invites ou les images d’entrée.
- Les personnes générées peuvent refléter les biais des données d’entraînement. Examinez l’ensemble des résultats, pas une seule image.
- **Précisez qu’il s’agit d’une image générée par l’IA** lorsque vous la partagez. Nous n’avons trouvé aucune description de métadonnées de provenance ou de filigrane intégrées dans l’article consulté ; ne supposez donc pas que le fichier l’indique de lui-même.

Si une requête est bloquée par un filtre, le code déclenche `MAIContentFilterError`. Le format réel de l’erreur n’est pas documenté ; le code la détecte donc en examinant le message. Considérez cela comme une estimation.

## Pour en savoir plus

- [Déployer et utiliser des modèles d’image MAI dans Microsoft Foundry](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/use-foundry-models-mai-image)
- [Calendrier de retrait des modèles](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
- [Exemples Microsoft AI](https://github.com/microsoft-foundry/microsoft-ai-samples) (recherchez les dossiers `mai-image` folders)
- Leçons associées : [GAN](../10-GANs/README.md) et [Réseaux multimodaux](../../X-Extras/X1-MultiModal/README.md)

## Devoir

Faites le [devoir](assignment.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->