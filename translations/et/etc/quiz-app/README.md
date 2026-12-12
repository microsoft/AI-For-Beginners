# Viktoriinid

Need viktoriinid on tehisintellekti õppekava loengueelsed ja -järgsed viktoriinid, mis asuvad https://aka.ms/ai-beginners

## Tõlgitud viktoriinikomplekti lisamine

Lisa viktoriini tõlge, luues kaustas `assets/translations` kaustades vastava struktuuriga viktoriinid. Algupärased viktoriinid asuvad failis `assets/translations/en`. Viktoriinid on jaotatud õppetundide kaupa rühmadesse. Veendu, et numeratsioon vastaks õigele viktoriinide jaotisele. Õppekavas on kokku 40 viktoriini, numeratsioon algab 0-st.

Pärast tõlgete muutmist muuda tõlkekaustas faili index.js, et importida kõik failid, järgides juhiseid failis `en`.

Muuda faili `index.js` failis `assets/translations` , et importida uued tõlgitud failid.

Seejärel muuda selles rakenduses rippmenüüd failis `App.vue` , et lisada oma keel. Vii keele lokaliseeritud lühend vastavusse selle keele kausta nimega.

Lõpuks muuda kõiki tõlgitud õppetundides olevaid viktoriinilinke, kui neid on, nii et need sisaldaksid lokaliseerimist päringuparameetrina: `?loc=fr` näiteks.

## Projekti seadistamine

Kasuta Node.js 24 LTS-i. Rakendus kasutab Vue 3 ja Vite'i. Viktoriinitekst asub
olemasolevates tõlkefailides; nende failide valimiseks pole Vue I18n-i vaja.

```
npm ci
```

### Kompileerib ja laadib arenduseks kuumalt uuesti

```
npm run serve
```

### Kompileerib ja minimeerib tootmiskeskkonna jaoks

```
npm run build
```

### Kontrollib koodi

```
npm run lint
```

Saadaolevate paranduste rakendamiseks käivita `npm run lint -- --fix`.

### Testib tootmisrakendust

```
npx playwright install chromium
npm run build
npm test
```

Brauseritestid hõlmavad viktoriinis navigeerimist, punktiarvestust, keele valimist ja
toetamata keele parameetreid. Käivita `npm audit --audit-level=low` , et kontrollida, kas
käitusaja- ja arendussõltuvustes on teadaolevaid turvaauke.

### Konfiguratsiooni kohandamine

Vaata [Vite'i konfiguratsiooni juhendit](https://vite.dev/config/).

Tänusõnad: täname selle viktoriinirakenduse algse versiooni loojaid: https://github.com/arpan45/simple-quiz-vue

## Azure'i juurutamine

Siin on alustamiseks samm-sammuline juhend:

1. Tee GitHubi hoidlast fork
Veendu, et staatilise veebirakenduse kood oleks sinu GitHubi hoidlas. Tee sellest hoidlast fork.

2. Loo Azure Static Web App
- Loo ja [Azure'i konto](http://azure.microsoft.com)
- Ava [Azure'i portaal](https://portal.azure.com) 
- Klõpsa „Create a resource” ja otsi „Static Web App”.
- Klõpsa „Create”.

3. Seadista Static Web App
- Põhiteave: tellimus: vali oma Azure'i tellimus.
- Ressursirühm: loo uus ressursirühm või kasuta olemasolevat.
- Nimi: sisesta staatilise veebirakenduse nimi.
- Piirkond: vali kasutajatele lähim piirkond.

- #### Juurutamise üksikasjad:
- Allikas: vali „GitHub”.
- GitHubi konto: anna Azure'ile luba oma GitHubi kontole juurdepääsuks.
- Organisatsioon: vali oma GitHubi organisatsioon.
- Hoidla: vali staatilist veebirakendust sisaldav hoidla.
- Haru: vali haru, kust soovid juurutada.

- #### Järgu üksikasjad:
- Järgu eelseaded: vali raamistik, millega sinu rakendus on loodud (nt React, Angular, Vue jne.).
- Rakenduse asukoht: määra rakenduse koodi sisaldav kaust (nt / kui see asub juurkaustas).
- API asukoht: kui sul on API, määra selle asukoht (valikuline).
- Väljundi asukoht: määra kaust, kuhu järgukoostu väljund luuakse (nt build või dist).

4. Vaata üle ja loo
Vaata seaded üle ja klõpsa „Create”. Azure seadistab vajalikud ressursid ja loob sinu hoidlasse GitHub Actionsi töövoo.

5. GitHub Actionsi töövoog
Azure loob automaatselt sinu hoidlasse GitHub Actionsi töövoo faili (.github/workflows/azure-static-web-apps-<name>.yml). See töövoog korraldab järgu koostamise ja juurutamise.

6. Jälgi juurutamist
Ava oma GitHubi hoidlas vahekaart „Actions”.
Seal peaks töötama töövoog. See koostab ja juurutab sinu staatilise veebirakenduse Azure'i.
Kui töövoog on lõpule jõudnud, on sinu rakendus etteantud Azure'i URL-il kättesaadav.

### Töövoofaili näide

Siin on näide sellest, milline võiks GitHub Actionsi töövoofail välja näha:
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

### Lisaressursid
- [Azure Static Web Appsi dokumentatsioon](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actionsi dokumentatsioon](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->