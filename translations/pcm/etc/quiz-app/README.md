# Kwiz

Dis kwiz na di kwiz wey dem dey do before and after lecture for AI curriculum wey dey https://aka.ms/ai-beginners

## How to add translated kwiz set

Add translation for kwiz by creating kwiz structures wey match inside di `assets/translations` folders. Di original kwiz dey inside `assets/translations/en`. Dem arrange di kwiz into different groups according to lesson. Make sure say di numbering match di correct kwiz section. Dis curriculum get 48 kwiz: one before-lecture kwiz and one after-lecture kwiz for each of di 24 lessons.

After you don edit di translations, edit di index.js file inside di translation folder make e import all di files according to di conventions wey dey for `en`.

Edit di `index.js` file wey dey inside `assets/translations` make e import di new translated files.

Next, edit di dropdown wey dey inside `App.vue` for dis app make you add your language. Make di localized abbreviation match di folder name for your language.

Last, edit all di kwiz links for di translated lessons, if dem dey, make dem include dis localization as query parameter: `?loc=fr` for example.

## Project setup

Use Node.js 24 LTS. Di app dey use Vue 3 and Vite. Kwiz text dey inside di
translation files wey don already dey; Vue I18n no dey needed to choose dem.

```
npm ci
```

### Compile am and hot-reload am for development

```
npm run serve
```

### Compile am and minify am for production

```
npm run build
```

### Check code

```
npm run lint
```

To apply di fixes wey dey available, run `npm run lint -- --fix`.

### Test di production app

```
npx playwright install chromium
npm run build
npm test
```

Di browser tests dey cover kwiz navigation, scoring, language selection, and
language parameters wey no dey supported. Run `npm audit --audit-level=low` make you check
both runtime and development dependencies for vulnerabilities wey dem don know about.

### Customize configuration

See di [Vite configuration reference](https://vite.dev/config/).

Credits: Thanks to di original version of dis kwiz app: https://github.com/arpan45/simple-quiz-vue

## Deploy am to Azure

Na step-by-step guide be dis to help you start:

1. Fork di GitHub repository
Make sure say di code for your static web app dey inside your GitHub repository. Fork dis repository.

2. Create Azure Static Web App
- Create and [Azure account](http://azure.microsoft.com)
- Go to di [Azure portal](https://portal.azure.com) 
- Click “Create a resource” and search for “Static Web App”.
- Click “Create”.

3. Set up di Static Web App
- Basics: Subscription: Choose your Azure subscription.
- Resource Group: Create new resource group or use one wey don already dey.
- Name: Give your static web app a name.
- Region: Choose di region wey dey closest to your users.

- #### Deployment Details:
- Source: Choose “GitHub”.
- GitHub Account: Authorize Azure make e fit access your GitHub account.
- Organization: Choose your GitHub organization.
- Repository: Choose di repository wey get your static web app.
- Branch: Choose di branch wey you wan deploy from.

- #### Build Details:
- Build Presets: Choose di framework wey dem use build your app (for example, React, Angular, Vue, and others.).
- App Location: Show di folder wey get your app code (for example, / if e dey di root).
- API Location: If you get API, show where e dey (optional).
- Output Location: Show di folder wey dem dey generate di build output (for example, build or dist).

4. Check am and Create
Check your settings and click “Create”. Azure go set up di resources wey you need and create GitHub Actions workflow inside your repository.

5. GitHub Actions Workflow
Azure go automatically create GitHub Actions workflow file inside your repository (.github/workflows/azure-static-web-apps-<name>.yml). Dis workflow go handle di build and deployment process.

6. Monitor di Deployment
Go to di “Actions” tab inside your GitHub repository.
You suppose see workflow wey dey run. Dis workflow go build and deploy your static web app to Azure.
When di workflow don finish, your app go dey live for di Azure URL wey dem provide.

### Example Workflow File

Na example be dis of how di GitHub Actions workflow file fit look:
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

### Other Resources
- [Azure Static Web Apps Documentation](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions Documentation](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->