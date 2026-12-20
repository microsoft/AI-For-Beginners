# Contribuer à AI for Beginners

Merci d’aider les nouveaux apprenants. Vous pouvez améliorer une leçon, corriger un notebook, réparer un lien ou clarifier une explication. Ce guide explique comment proposer une modification et ce que les réviseurs recherchent. Les agents de codage IA doivent également suivre [AGENTS.md](./AGENTS.md).

## Avant de commencer

**Accord de licence de contributeur (CLA).** La plupart des contributions nécessitent un CLA qui indique que vous avez le droit de nous accorder, et que vous nous accordez, les droits d’utiliser votre contribution. Pour plus de détails, consultez <https://cla.opensource.microsoft.com>. Lorsque vous ouvrez une demande de tirage, un bot vérifie si vous devez signer et vous indique la marche à suivre. Vous ne signez qu’une seule fois pour tous les dépôts qui utilisent le CLA de Microsoft.

**Code de conduite.** Ce projet suit le [Code de conduite Microsoft pour l’open source](./CODE_OF_CONDUCT.md). Adressez vos questions ou préoccupations à [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Questions et aide.** Consultez [SUPPORT.md](./SUPPORT.md). Signalez une vulnérabilité de sécurité en privé, comme le décrit [SECURITY.md](./SECURITY.md) N’ouvrez pas de ticket public à ce sujet.

## Les traductions sont générées automatiquement

> **Veuillez ne pas modifier les fichiers traduits.** Toutes les traductions sont effectuées automatiquement par [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) à partir de la source anglaise. Les modifications manuelles des traductions ne sont pas acceptées, et le traducteur les écrase.

- N’ajoutez, ne modifiez, ne renommez ni ne supprimez quoi que ce soit dans `translations/`, `translated_images/` ou tout autre dossier nommé `translations`.
- Pour corriger une erreur qui apparaît dans toutes les langues, corrigez le fichier anglais de ce dépôt. Les traductions sont mises à jour automatiquement.
- Pour signaler un problème dans une langue, par exemple une formulation incorrecte, une mise en forme défectueuse ou du texte non traduit, ou pour demander une nouvelle langue, ouvrez un ticket dans [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Une pull request qui modifie des fichiers traduits est fermée avec un renvoi vers cette section.

Plus de détails dans [etc./TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Comment contribuer

Bonnes contributions :

- Corrigez les fautes de frappe et de grammaire, ainsi que les liens brisés ou déplacés.
- Réparez le code qui ne fonctionne plus parce qu’une bibliothèque a changé, qu’un modèle a été abandonné ou qu’un jeu de données a été déplacé.
- Expliquez un concept plus clairement, ou ajoutez un texte alternatif, des liens descriptifs et des légendes.
- Choisissez un sujet dans la liste « À la recherche de contributions » dans [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Veuillez ouvrir un ticket et attendre la réponse d’un responsable de maintenance avant de commencer une nouvelle leçon ou un nouveau projet, d’ajouter une nouvelle dépendance ou un nouvel outil, de modifier le site, la compilation ou l’intégration continue, ou de réécrire plusieurs leçons.

## Directives

### Restez concis et expliquez pourquoi

Effectuez une seule modification logique par pull request. Indiquez ce qui a changé et pourquoi (« le lien renvoyait une erreur 404 », « le notebook échouait avec la version actuelle de Keras »). Les personnes chargées de la revue lisent d’abord la description. Ajoutez un lien vers le ticket associé.

### Faites fonctionner le code

Exécutez chaque notebook ou script que vous modifiez, de haut en bas, dans un environnement vierge, et indiquez dans la pull request ce que vous avez exécuté. Utilisez Python 3.11 ou 3.12 (voir [troubleshoot.md](./troubleshoot.md)). Étiquetez chaque vérification `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` ou `NOT RUN`, indiquez la commande et l’environnement, et ne présentez pas un test rapide comme une exécution complète. [AGENTS.md](./AGENTS.md) définit les étiquettes, et [etc./notebook-tests](./etc/notebook-tests/README.md) peut exécuter un notebook et enregistrer les éléments probants.

### Utilisez des modèles actuels et pris en charge

Tous les modèles qu’un exemple, un exercice ou un laboratoire demande à l’apprenant d’utiliser ne doivent être ni obsolètes, ni retirés, ni anciens, ni en préversion. Idéalement, ils doivent encore être disponibles pendant au moins six mois.

Si vous trouvez un modèle obsolète, remplacez-le. Relancez ensuite et corrigez chaque exemple de code et exercice qui l’utilisait, puis mettez à jour le texte, les résultats, les captures d’écran et les questions de quiz qui le mentionnent. Exécutez le [contrôle préalable du modèle](./etc/model-preflight/README.md) et collez son compte rendu dans la pull request. Les mentions historiques, comme « GPT-3 est apparu en 2020 », conservent leurs noms d’origine. Les règles complètes se trouvent dans [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Épingler et synchroniser les dépendances

Épinglez les paquets à des versions exactes dans les registres publics (PyPI et npm). Maintenez `requirements.txt` et `.devcontainer/requirements.txt` identiques. Binder a son propre `binder/requirements.txt`. Expliquez toute nouvelle dépendance dans la pull request et ne validez jamais d’identifiants ni d’URL de sources de paquets privées.

### Quiz

Modifiez la source anglaise du quiz, `etc/quiz-src/questions-en.txt`. Ne modifiez pas le JSON généré dans `etc/quiz-app/src/assets/translations/`. Précisez dans la pull request que la source du quiz a changé, afin qu’un responsable puisse régénérer le JSON. Avant de modifier l’application du quiz, exécutez `npm run lint` dans `etc/quiz-app`.

### Liens, images et accessibilité

Utilisez des liens relatifs à l’intérieur du dépôt et un texte descriptif pour les liens. Vérifiez que chaque lien ajouté ou conservé fonctionne toujours. Ajoutez à chaque image un texte alternatif décrivant ce qu’elle représente.

### Aucun secret ni donnée personnelle

Ne validez pas de clés, de jetons, de points de terminaison, de données personnelles ou d’URL privées de sources de packages, et vérifiez également que les sorties des notebooks n’en contiennent pas.

## Liste de contrôle des demandes de fusion

Le [modèle de demande de fusion](./.github/PULL_REQUEST_TEMPLATE.md) contient la même liste.

- [ ] Un seul changement logique, et la description explique pourquoi.
- [ ] Fichiers en anglais uniquement. Aucune modification sous `translations/`, `translated_images/` ni dans aucun autre dossier nommé `translations`.
- [ ] J’ai exécuté chaque notebook ou script modifié, et j’indique ce qui a été exécuté et ce qui ne l’a pas été.
- [ ] Tous les modèles des exemples modifiés sont à jour. Lorsque j’en ai remplacé un, j’ai tout réexécuté là où il était utilisé et joint le rapport de pré-vérification.
- [ ] Les liens fonctionnent et les images ont un texte alternatif.
- [ ] Les dépendances sont épinglées et les deux fichiers requirements correspondent.
- [ ] Aucun secret, point de terminaison ni donnée personnelle.
- [ ] J’ai ajouté une ligne à [changelog.md](./changelog.md) si les apprenants sont susceptibles de remarquer le changement.

## Périmètre éditorial et produits tiers

Ce cours enseigne des idées, pas des produits. Une leçon cite un outil, une bibliothèque, un modèle ou un service lorsqu’il aide les apprenants à comprendre un concept ou à terminer un exercice, et renvoie vers la documentation officielle. Les demandes de fusion qui font la promotion d’un produit, d’un service, d’un cours, d’une newsletter ou d’un projet personnel dont une leçon n’a pas besoin sont hors sujet, sauf si un responsable les a approuvées au préalable dans une issue. N’ajoutez pas de liens d’affiliation ou de suivi.

## Révision et vérifications automatisées

Un responsable examine chaque demande de fusion. Les vérifications automatisées incluent CodeQL, une analyse de sécurité des notebooks, ainsi que des tests de sécurité et de navigateur pour l’application de quiz. Dependabot propose des mises à jour des dépendances. Les modifications dans `.github/`, ainsi que celles apportées à `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` et `CODE_OF_CONDUCT.md`, nécessitent toujours l’examen d’un responsable.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->