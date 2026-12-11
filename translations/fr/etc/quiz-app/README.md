# Quiz

Ces quiz sont les quiz avant et après les cours du programme d’études sur l’IA disponible sur https://aka.ms/ai-beginners

## Ajouter un ensemble de quiz traduit

Ajoutez une traduction des quiz en créant des structures de quiz correspondantes dans les dossiers `assets/translations` Les quiz de référence se trouvent dans les dossiers `assets/translations/en`. Les quiz sont répartis en plusieurs groupes selon les leçons. Veillez à utiliser la numérotation correspondant à la bonne section de quiz. Ce programme comprend 40 quiz au total, en commençant à 0.

Après avoir modifié les traductions, modifiez le fichier index.js dans le dossier de traduction afin d’importer tous les fichiers conformément aux conventions de `en`.

Modifiez le fichier `index.js` dans `assets/translations` pour importer les nouveaux fichiers traduits.

Ensuite, modifiez le menu déroulant dans `App.vue` de cette application pour ajouter votre langue. Faites correspondre l’abréviation localisée au nom du dossier de votre langue.

Enfin, modifiez tous les liens vers les quiz dans les leçons traduites, le cas échéant, afin d’y inclure cette localisation comme paramètre de requête : `?loc=fr` par exemple.

## Configuration du projet

Utilisez Node.js 24 LTS. L’application utilise Vue 3 et Vite. Le texte des quiz reste dans les fichiers de traduction
existants ; Vue I18n n’est pas nécessaire pour sélectionner ces fichiers.

```
npm ci
```

### Compile et recharge à chaud l’application pour le développement

```
npm run serve
```

### Compile et réduit la taille de l’application pour la production

```
npm run build
```

### Vérifie le code

```
npm run lint
```

Pour appliquer les corrections disponibles, exécutez `npm run lint -- --fix`.

### Teste l’application de production

```
npx playwright install chromium
npm run build
npm test
```

Les tests dans le navigateur couvrent la navigation dans les quiz, le calcul des scores, la sélection de la langue et les paramètres de langue
Exécutez `npm audit --audit-level=low` pour vérifier
les dépendances d’exécution et de développement afin de détecter les vulnérabilités connues.

### Personnaliser la configuration

Consultez la [documentation de référence sur la configuration de Vite](https://vite.dev/config/).

Remerciements : merci aux auteurs de la version originale de cette application de quiz : https://github.com/arpan45/simple-quiz-vue

## Déployer sur Azure

Voici un guide étape par étape pour vous aider à démarrer :

1. Forkez un dépôt GitHub
Assurez-vous que le code de votre application web statique se trouve dans votre dépôt GitHub. Forkez ce dépôt.

2. Créer une application web statique Azure
- Créez un [compte Azure](http://azure.microsoft.com)
- Rendez-vous sur le [portail Azure](https://portal.azure.com) 
- Cliquez sur « Créer une ressource » et recherchez « Application web statique ».
- Cliquez sur « Créer ».

3. Configurer l’application web statique
- Informations de base : Abonnement : sélectionnez votre abonnement Azure.
- Groupe de ressources : créez un groupe de ressources ou utilisez-en un existant.
- Nom : attribuez un nom à votre application web statique.
- Région : choisissez la région la plus proche de vos utilisateurs.

- #### Détails du déploiement :
- Source : sélectionnez « GitHub ».
- Compte GitHub : autorisez Azure à accéder à votre compte GitHub.
- Organisation : sélectionnez votre organisation GitHub.
- Dépôt : choisissez le dépôt contenant votre application web statique.
- Branche : sélectionnez la branche à partir de laquelle vous souhaitez effectuer le déploiement.

- #### Détails de la compilation :
- Paramètres prédéfinis de compilation : choisissez le framework utilisé pour créer votre application (par exemple React, Angular, Vue, etc.).
- Emplacement de l’application : indiquez le dossier contenant le code de votre application (par exemple, / s’il se trouve à la racine).
- Emplacement de l’API : si vous disposez d’une API, indiquez son emplacement (facultatif).
- Emplacement de sortie : indiquez le dossier dans lequel les fichiers compilés sont générés (par exemple, build ou dist).

4. Vérifier et créer
Vérifiez vos paramètres et cliquez sur « Créer ». Azure configurera les ressources nécessaires et créera un workflow GitHub Actions dans votre dépôt.

5. Workflow GitHub Actions
Azure créera automatiquement un fichier de workflow GitHub Actions dans votre dépôt (.github/workflows/azure-static-web-apps-<name>.yml). Ce workflow gérera le processus de compilation et de déploiement.

6. Surveiller le déploiement
Accédez à l’onglet « Actions » de votre dépôt GitHub.
Un workflow devrait être en cours d’exécution. Il compilera et déploiera votre application web statique sur Azure.
Une fois le workflow terminé, votre application sera accessible à l’URL Azure fournie.

### Exemple de fichier de workflow

Voici à quoi pourrait ressembler le fichier de workflow GitHub Actions :
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "etc/quiz-app # App source code path"
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### Ressources supplémentaires
- [Documentation Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Documentation GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->