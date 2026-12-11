# Mga Pagsusulit

Ang mga pagsusulit na ito ang mga pagsusulit bago at pagkatapos ng lektura para sa kurikulum ng AI sa https://aka.ms/ai-beginners

## Pagdaragdag ng isinaling hanay ng mga pagsusulit

Magdagdag ng salin ng mga pagsusulit sa pamamagitan ng paglikha ng katugmang mga istruktura ng pagsusulit sa `assets/translations` na mga folder. Nasa `assets/translations/en`ang mga orihinal na pagsusulit. Hinati-hati ang mga pagsusulit sa ilang pangkat ayon sa aralin. Tiyaking itugma ang pagnunumero sa tamang seksiyon ng pagsusulit. May kabuuang 40 pagsusulit sa kurikulum na ito, at nagsisimula sa 0 ang bilang.

Pagkatapos i-edit ang mga salin, i-edit ang index.js file sa folder ng pagsasalin upang i-import ang lahat ng file ayon sa mga kumbensiyong nasa `en`.

I-edit ang `index.js` file sa `assets/translations` upang i-import ang mga bagong isinaling file.

Pagkatapos, i-edit ang dropdown sa `App.vue` sa app na ito upang idagdag ang iyong wika. Itugma ang pinaikling anyong naka-localize sa pangalan ng folder para sa iyong wika.

Panghuli, i-edit ang lahat ng link papunta sa mga pagsusulit sa mga isinaling aralin, kung mayroon, upang isama ang lokalisasyong ito bilang query parameter: `?loc=fr` halimbawa.

## Pagse-set up ng proyekto

Gumamit ng Node.js 24 LTS. Vue 3 at Vite ang ginagamit ng app. Nananatili ang teksto ng pagsusulit sa
mga kasalukuyang file ng pagsasalin; hindi kailangan ang Vue I18n para piliin ang mga file na ito.

```
npm ci
```

### Nagko-compile at awtomatikong nagre-reload habang ginagawa ang development

```
npm run serve
```

### Nagko-compile at pinapasimple para sa production

```
npm run build
```

### Sinusuri ang code

```
npm run lint
```

Para ilapat ang mga available na pag-aayos, patakbuhin ang `npm run lint -- --fix`.

### Sinusubukan ang production app

```
npx playwright install chromium
npm run build
npm test
```

Saklaw ng mga browser test ang pag-navigate sa pagsusulit, pagmamarka, pagpili ng wika, at
mga hindi sinusuportahang parameter ng wika. Patakbuhin ang `npm audit --audit-level=low` upang suriin ang
mga dependency sa runtime at development para sa mga kilalang kahinaan sa seguridad.

### I-customize ang configuration

Tingnan ang [sanggunian sa configuration ng Vite](https://vite.dev/config/).

Mga Pasasalamat: Salamat sa orihinal na bersiyon ng app na ito para sa mga pagsusulit: https://github.com/arpan45/simple-quiz-vue

## Pag-deploy sa Azure

Narito ang sunod-sunod na gabay upang makapagsimula ka:

1. I-fork ang isang GitHub repository
Tiyaking nasa iyong GitHub repository ang code ng iyong static web app. I-fork ang repository na ito.

2. Gumawa ng Azure Static Web App
- Gumawa ng [Azure account](http://azure.microsoft.com)
- Pumunta sa [Azure portal](https://portal.azure.com) 
- I-click ang “Create a resource” at hanapin ang “Static Web App”.
- I-click ang “Create”.

3. I-configure ang Static Web App
- Mga Pangunahing Kaalaman: Subscription: Piliin ang iyong Azure subscription.
- Resource Group: Gumawa ng bagong resource group o gumamit ng dati nang resource group.
- Pangalan: Magbigay ng pangalan para sa iyong static web app.
- Rehiyon: Piliin ang rehiyong pinakamalapit sa iyong mga user.

- #### Mga Detalye ng Deployment:
- Pinagmulan: Piliin ang “GitHub”.
- GitHub Account: Pahintulutan ang Azure na i-access ang iyong GitHub account.
- Organisasyon: Piliin ang iyong organisasyon sa GitHub.
- Repository: Piliin ang repository na naglalaman ng iyong static web app.
- Branch: Piliin ang branch na gagamitin mo sa pag-deploy.

- #### Mga Detalye ng Build:
- Mga Build Preset: Piliin ang framework na ginamit sa pagbuo ng iyong app (hal., React, Angular, Vue, atbp.).
- Lokasyon ng App: Tukuyin ang folder na naglalaman ng code ng iyong app (hal., / kung nasa root ito).
- Lokasyon ng API: Kung mayroon kang API, tukuyin ang lokasyon nito (opsyonal).
- Lokasyon ng Output: Tukuyin ang folder kung saan nalilikha ang output ng build (hal., build o dist).

4. Suriin at Gumawa
Suriin ang iyong mga setting at i-click ang “Create”. Ihahanda ng Azure ang mga kinakailangang resource at gagawa ito ng GitHub Actions workflow sa iyong repository.

5. GitHub Actions Workflow
Awtomatikong gagawa ang Azure ng GitHub Actions workflow file sa iyong repository (.github/workflows/azure-static-web-apps-<name>.yml). Pangangasiwaan ng workflow na ito ang proseso ng pagbuo at pag-deploy.

6. Subaybayan ang Deployment
Pumunta sa tab na “Actions” sa iyong GitHub repository.
Dapat ay may workflow na tumatakbo. Bubuuin at ide-deploy ng workflow na ito ang iyong static web app sa Azure.
Kapag nakumpleto na ang workflow, magiging live na ang iyong app sa ibinigay na Azure URL.

### Halimbawang Workflow File

Narito ang isang halimbawa ng maaaring maging hitsura ng GitHub Actions workflow file:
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

### Mga Karagdagang Mapagkukunan
- [Dokumentasyon ng Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentasyon ng GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->