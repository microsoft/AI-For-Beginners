# Majaribio

Majaribio haya ni ya kabla na baada ya mihadhara katika mtaala wa AI unaopatikana kwenye https://aka.ms/ai-beginners

## Kuongeza seti ya majaribio iliyotafsiriwa

Ongeza tafsiri ya majaribio kwa kuunda miundo inayolingana ya majaribio katika folda za `assets/translations` Majaribio sanifu yako kwenye `assets/translations/en`. Majaribio yamegawanywa katika makundi kadhaa kulingana na somo. Hakikisha nambari zinalingana na sehemu sahihi ya majaribio. Kuna majaribio 48 katika mtaala huu: jaribio moja kabla ya mhadhara na moja baada ya mhadhara kwa kila somo kati ya masomo 24.

Baada ya kuhariri tafsiri, hariri faili ya index.js katika folda ya tafsiri ili kuleta faili zote kwa kufuata kanuni zilizotumika katika `en`.

Hariri faili ya `index.js` katika `assets/translations` ili kuleta faili mpya zilizotafsiriwa.

Kisha, hariri menyu kunjuzi katika `App.vue` ya programu hii ili kuongeza lugha yako. Linganisha kifupisho kilichowekwa kwa lugha yako na jina la folda yake.

Hatimaye, hariri viungo vyote vya majaribio katika masomo yaliyotafsiriwa, ikiwa vipo, ili vijumuishe ujanibishaji huu kama kigezo cha swali: `?loc=fr` kwa mfano.

## Usanidi wa mradi

Tumia Node.js 24 LTS. Programu hii hutumia Vue 3 na Vite. Maandishi ya majaribio hubaki katika
faili zilizopo za tafsiri; Vue I18n haihitajiki ili kuchagua faili hizi.

```
npm ci
```

### Hukusanya na kupakia upya kiotomatiki kwa ajili ya uundaji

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

Ili kutumia marekebisho yanayopatikana, endesha `npm run lint -- --fix`.

### Hujaribu programu ya uzalishaji

```
npx playwright install chromium
npm run build
npm test
```

Majaribio ya kivinjari hukagua urambazaji wa majaribio, ukadiriaji, uteuzi wa lugha na
vigezo vya lugha visivyotumika. Endesha `npm audit --audit-level=low` ili kukagua
vitegemezi vya wakati wa utekelezaji na vya uendelezaji ili kubaini udhaifu unaojulikana.

### Geuza usanidi upendavyo

Tazama [marejeleo ya usanidi wa Vite](https://vite.dev/config/).

Shukrani: Asante kwa watengenezaji wa toleo asili la programu hii ya majaribio: https://github.com/arpan45/simple-quiz-vue

## Kusambaza kwenye Azure

Huu hapa mwongozo wa hatua kwa hatua wa kukusaidia kuanza:

1. Tengeneza nakala ya hazina ya GitHub
Hakikisha msimbo wa programu yako tuli ya wavuti upo kwenye hazina yako ya GitHub. Tengeneza nakala ya hazina hii.

2. Unda Azure Static Web App
- Fungua na [akaunti ya Azure](http://azure.microsoft.com)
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
- Akaunti ya GitHub: Iidhinishe Azure kufikia akaunti yako ya GitHub.
- Shirika: Chagua shirika lako la GitHub.
- Hazina: Chagua hazina iliyo na programu yako tuli ya wavuti.
- Tawi: Chagua tawi unalotaka kusambaza kutoka kwake.

- #### Maelezo ya uundaji:
- Mipangilio ya awali ya uundaji: Chagua mfumo ambao programu yako imejengwa nao (k.m., React, Angular, Vue, n.k.).
- Mahali pa programu: Bainisha folda iliyo na msimbo wa programu yako (k.m., / ikiwa iko kwenye folda kuu).
- Mahali pa API: Ikiwa una API, bainisha mahali ilipo (si lazima).
- Mahali pa matokeo: Bainisha folda ambamo matokeo ya uundaji yanatengenezwa (k.m., build au dist).

4. Kagua na Uunde
Kagua mipangilio yako na ubofye “Create”. Azure itasanidi rasilimali zinazohitajika na kuunda mtiririko wa kazi wa GitHub Actions katika hazina yako.

5. Mtiririko wa Kazi wa GitHub Actions
Azure itaunda kiotomatiki faili ya mtiririko wa kazi wa GitHub Actions katika hazina yako (.github/workflows/azure-static-web-apps-<name>.yml). Mtiririko huu wa kazi utashughulikia mchakato wa uundaji na usambazaji.

6. Fuatilia Usambazaji
Nenda kwenye kichupo cha “Actions” katika hazina yako ya GitHub.
Unapaswa kuona mtiririko wa kazi ukiendeshwa. Mtiririko huu wa kazi utaunda na kusambaza programu yako tuli ya wavuti kwenye Azure.
Mtiririko wa kazi ukikamilika, programu yako itakuwa hewani kwenye URL ya Azure uliyopewa.

### Mfano wa Faili ya Mtiririko wa Kazi

Huu hapa mfano wa jinsi faili ya mtiririko wa kazi wa GitHub Actions inavyoweza kuonekana:
name: CI ya Azure Static Web Apps/CD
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

### Nyenzo za Ziada
- [Nyaraka za Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Nyaraka za GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Kionyozo**:
Hati hii imetafsiriwa kwa kutumia huduma ya tafsiri ya AI [Co-op Translator](https://github.com/Azure/co-op-translator). Ingawa tunajitahidi kupata usahihi, tafadhali fahamu kwamba tafsiri za kiotomatiki zinaweza kuwa na makosa au upungufu wa usahihi. Hati ya asili katika lugha yake halisi inapaswa kuchukuliwa kama chanzo cha mamlaka. Kwa taarifa muhimu, tafsiri ya kitaalamu inayofanywa na binadamu inapendekezwa. Hatutojibu kwa kuelewa vibaya au tafsiri potofu zinazotokea kutokana na matumizi ya tafsiri hii.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->