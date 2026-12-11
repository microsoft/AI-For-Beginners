# Maswali ya majaribio

Maswali haya ya majaribio ni ya kabla na baada ya mihadhara kwa mtaala wa AI katika https://aka.ms/ai-beginners

## Kuongeza seti ya maswali ya jaribio yaliyotafsiriwa

Ongeza tafsiri ya maswali ya jaribio kwa kuunda miundo inayolingana ya maswali katika `assets/translations` folda. Maswali ya jaribio ya msingi yako katika `assets/translations/en`. Maswali ya jaribio yamegawanywa katika makundi kadhaa kulingana na somo. Hakikisha nambari zinaendana na sehemu sahihi ya maswali ya jaribio. Kuna maswali 40 ya jaribio kwa jumla katika mtaala huu, na kuhesabu huanza na 0.

Baada ya kuhariri tafsiri, hariri faili ya index.js katika folda ya tafsiri ili kuleta faili zote kwa kufuata kanuni zilizo katika `en`.

Hariri faili ya `index.js` katika `assets/translations` ili kuleta faili mpya zilizotafsiriwa.

Kisha, hariri menyu kunjuzi katika `App.vue` katika programu hii ili kuongeza lugha yako. Linganisha kifupisho kilichorekebishwa na folda ya lugha yako.

Hatimaye, hariri viungo vyote vya maswali ya jaribio katika masomo yaliyotafsiriwa, ikiwa vipo, ili kujumuisha ujanibishaji huu kama kigezo cha hoja: `?loc=fr` kwa mfano.

## Usanidi wa mradi

Tumia Node.js 24 LTS. Programu hii hutumia Vue 3 na Vite. Maandishi ya maswali ya jaribio yanabaki katika
faili zilizopo za tafsiri; Vue I18n haihitajiki ili kuchagua faili hizi.

```
npm ci
```

### Hukusanya na kupakia upya kiotomatiki kwa ajili ya uendelezaji

```
npm run serve
```

### Hukusanya na kupunguza ukubwa kwa ajili ya uzalishaji

```
npm run build
```

### Hukagua msimbo

```
npm run lint
```

Ili kutumia marekebisho yaliyopo, endesha `npm run lint -- --fix`.

### Hujaribu programu ya uzalishaji

```
npx playwright install chromium
npm run build
npm test
```

Majaribio ya kivinjari hushughulikia urambazaji wa maswali ya jaribio, ukokotoaji wa alama, uteuzi wa lugha na
vigezo vya lugha visivyotumika. Endesha `npm audit --audit-level=low` ili kukagua
vitegemezi vya wakati wa utekelezaji na vya uendelezaji ili kubaini udhaifu unaojulikana.

### Geuza usanidi upendavyo

Tazama [marejeleo ya usanidi wa Vite](https://vite.dev/config/).

Shukrani: Asante kwa toleo la awali la programu hii ya maswali ya jaribio: https://github.com/arpan45/simple-quiz-vue

## Kusambaza kwenye Azure

Huu hapa mwongozo wa hatua kwa hatua wa kukusaidia kuanza:

1. Tengeneza nakala ya hazina ya GitHub
Hakikisha msimbo wa programu yako tuli ya wavuti uko kwenye hazina yako ya GitHub. Tengeneza nakala ya hazina hii.

2. Unda Azure Static Web App
- Unda na [akaunti ya Azure](http://azure.microsoft.com)
- Nenda kwenye [Azure portal](https://portal.azure.com) 
- Bofya “Create a resource” na utafute “Static Web App”.
- Bofya “Create”.

3. Sanidi Static Web App
- Misingi: Usajili: Chagua usajili wako wa Azure.
- Kikundi cha rasilimali: Unda kikundi kipya cha rasilimali au tumia kilichopo.
- Jina: Weka jina la programu yako tuli ya wavuti.
- Eneo: Chagua eneo lililo karibu zaidi na watumiaji wako.

- #### Maelezo ya usambazaji:
- Chanzo: Chagua “GitHub”.
- Akaunti ya GitHub: Iidhinishe Azure ifikie akaunti yako ya GitHub.
- Shirika: Chagua shirika lako la GitHub.
- Hazina: Chagua hazina iliyo na programu yako tuli ya wavuti.
- Tawi: Chagua tawi unalotaka kusambaza kutoka humo.

- #### Maelezo ya ujenzi:
- Mipangilio ya awali ya ujenzi: Chagua mfumo ambao programu yako imejengwa nao (k.m., React, Angular, Vue, n.k.).
- Mahali pa programu: Bainisha folda iliyo na msimbo wa programu yako (k.m., / ikiwa iko kwenye mzizi).
- Mahali pa API: Ikiwa una API, bainisha mahali ilipo (si lazima).
- Mahali pa matokeo: Bainisha folda ambamo matokeo ya ujenzi yanatengenezwa (k.m., build au dist).

4. Kagua na uunde
Kagua mipangilio yako na ubofye “Create”. Azure itasanidi rasilimali zinazohitajika na kuunda mtiririko wa kazi wa GitHub Actions katika hazina yako.

5. Mtiririko wa kazi wa GitHub Actions
Azure itaunda kiotomatiki faili ya mtiririko wa kazi wa GitHub Actions katika hazina yako (.github/workflows/azure-static-web-apps-<name>.yml). Mtiririko huu wa kazi utashughulikia mchakato wa ujenzi na usambazaji.

6. Fuatilia usambazaji
Nenda kwenye kichupo cha “Actions” katika hazina yako ya GitHub.
Unapaswa kuona mtiririko wa kazi ukiendelea. Mtiririko huu wa kazi utaunda na kusambaza programu yako tuli ya wavuti kwenye Azure.
Mtiririko wa kazi utakapokamilika, programu yako itakuwa hewani kwenye URL ya Azure iliyotolewa.

### Mfano wa faili ya mtiririko wa kazi

Huu hapa mfano wa jinsi faili ya mtiririko wa kazi wa GitHub Actions inavyoweza kuonekana:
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

### Nyenzo za ziada
- [Hati za Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Hati za GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->