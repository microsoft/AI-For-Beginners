# Kwiz dem

Dis quiz dem na quiz wey dem dey do before and after lecture for AI curriculum wey dey https://aka.ms/ai-beginners

## How to add translated quiz set

Add translation for quiz by creating matching quiz structures inside the `assets/translations` folders. The original quizzes dey inside `assets/translations/en`. Dem divide quiz dem into different groups by lesson. Make sure say numbering match the correct quiz section. E get 40 quizzes altogether for dis curriculum, and counting start from 0.

After you don edit the translations, edit the index.js file for the translation folder to import all the files according to the rules for `en`.

Edit the `index.js` file for `assets/translations` to import the new translated files.

Den, edit the dropdown inside `App.vue` for dis app to add your language. Make the localized abbreviation match your language folder name.

At last, edit all the quiz links for the translated lessons, if dem dey, make dem include dis localization as query parameter: `?loc=fr` for example.

## Project setup

Use Node.js 24 LTS. The app dey use Vue 3 and Vite. Quiz text dey inside the
existing translation files; no need Vue I18n to choose dese files.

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

To use the fixes wey dey available, run `npm run lint -- --fix`.

### Test the production app

```
npx playwright install chromium
npm run build
npm test
```

The browser tests check quiz navigation, scoring, language selection, and
language parameters wey no dey supported. Run `npm audit --audit-level=low` to check
both runtime and development dependencies for vulnerabilities wey people don know about.

### Customize configuration

See the [Vite configuration reference](https://vite.dev/config/).

Credits: We thank the original version of dis quiz app: https://github.com/arpan45/simple-quiz-vue

## Deploy to Azure

Na step-by-step guide to help you get started:

1. Fork one GitHub repository
Make sure say the code for your static web app dey inside your GitHub repository. Fork dis repository.

2. Create Azure Static Web App
- Create and [Azure account](http://azure.microsoft.com)
- Go to the [Azure portal](https://portal.azure.com) 
- Click “Create a resource” and search for “Static Web App”.
- Click “Create”.

3. Configure the Static Web App
- Basics: Subscription: Choose your Azure subscription.
- Resource Group: Create new resource group or use one wey don already dey.
- Name: Give your static web app one name.
- Region: Choose the region wey near your users pass.

- #### Deployment Details:
- Source: Choose “GitHub”.
- GitHub Account: Give Azure permission to access your GitHub account.
- Organization: Choose your GitHub organization.
- Repository: Choose the repository wey get your static web app.
- Branch: Choose the branch wey you wan deploy from.

- #### Build Details:
- Build Presets: Choose the framework wey you use build your app (for example, React, Angular, Vue, and so on.).
- App Location: Specify the folder wey get your app code (for example, / if e dey for the root).
- API Location: If you get API, specify where e dey (optional).
- Output Location: Specify the folder wey dem generate the build output inside (for example, build or dist).

4. Review and Create
Check your settings and click “Create”. Azure go set up the resources wey e need and create GitHub Actions workflow inside your repository.

5. GitHub Actions Workflow
Azure go automatically create GitHub Actions workflow file inside your repository (.github/workflows/azure-static-web-apps-<name>.yml). Dis workflow go handle the build and deployment process.

6. Monitor the Deployment
Go to the “Actions” tab inside your GitHub repository.
You suppose see workflow wey dey run. Dis workflow go build and deploy your static web app to Azure.
When the workflow don finish, your app go dey live for the Azure URL wey dem provide.

### Example Workflow File

Na example of how the GitHub Actions workflow file fit look:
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