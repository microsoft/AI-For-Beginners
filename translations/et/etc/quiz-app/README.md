# Viktoriinid

Need on tehisintellekti õppekava loengueelsed ja -järgsed viktoriinid aadressil https://aka.ms/ai-beginners

## Tõlgitud viktoriinikomplekti lisamine

Lisa viktoriini tõlge, luues vastavad viktoriinistruktuurid kaustadesse `assets/translations` kaustades. Algupärased viktoriinid asuvad `assets/translations/en`. Viktoriinid on jaotatud õppetundide kaupa mitmesse rühma. Veendu, et nummerdus vastaks õigele viktoriinijaotisele. Selles õppekavas on 48 viktoriini: iga 24 õppetunni kohta üks loengueelne ja üks loengujärgne viktoriin.

Pärast tõlgete muutmist muuda tõlkekaustas faili index.js, et importida kõik failid, järgides siin toodud tavasid `en`.

Muuda faili `index.js` failis `assets/translations` uute tõlgitud failide importimiseks.

Seejärel muuda selle rakenduse `App.vue` rippmenüüd, et lisada oma keel. Vii lokaliseeritud lühend vastavusse oma keele kausta nimega.

Lõpuks muuda kõiki tõlgitud õppetundides olevaid viktoriinilinke, kui neid leidub, et lisada lokaliseerimine päringuparameetrina: `?loc=fr` näiteks.

## Projekti seadistamine

Kasuta Node.js 24 LTS-i. Rakendus kasutab Vue 3 ja Vite'i. Viktoriinide tekst asub
olemasolevates tõlkefailides; nende failide valimiseks pole Vue I18n vajalik.

```
npm ci
```

### Kompileerib ja laadib arenduse ajal muudatused kohe uuesti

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

Brauseritestid hõlmavad viktoriinis navigeerimist, punktiarvestust, keelevalikut ja
toetamata keeleparameetreid. Käivita `npm audit --audit-level=low` et kontrollida
nii käitusaja- kui ka arendussõltuvusi teadaolevate turvanõrkuste suhtes.

### Konfiguratsiooni kohandamine

Vaata [Vite'i konfiguratsiooni viitejuhendit](https://vite.dev/config/).

Tänuavaldused: täname selle viktoriinirakenduse algversiooni loojaid: https://github.com/arpan45/simple-quiz-vue

## Azure'i juurutamine

Siin on samm-sammuline juhend alustamiseks:

1. Tee GitHubi hoidlast fork
Veendu, et staatilise veebirakenduse kood asuks sinu GitHubi hoidlas. Tee sellest hoidlast fork.

2. Loo Azure'i staatiline veebirakendus
- Loo [Azure'i konto](http://azure.microsoft.com)
- Mine [Azure'i portaali](https://portal.azure.com) 
- Klõpsa „Create a resource” ja otsi „Static Web App”.
- Klõpsa „Create”.

3. Seadista staatiline veebirakendus
- Põhiteave: tellimus: vali oma Azure'i tellimus.
- Ressursirühm: loo uus ressursirühm või kasuta olemasolevat.
- Nimi: määra staatilisele veebirakendusele nimi.
- Piirkond: vali kasutajatele lähim piirkond.

- #### Juurutuse üksikasjad:
- Allikas: vali „GitHub”.
- GitHubi konto: anna Azure'ile luba oma GitHubi kontole juurde pääseda.
- Organisatsioon: vali oma GitHubi organisatsioon.
- Hoidla: vali staatilist veebirakendust sisaldav hoidla.
- Haru: vali haru, millelt soovid juurutada.

- #### Koostamise üksikasjad:
- Koostamise eelseadistused: vali raamistik, millega rakendus on loodud (nt React, Angular, Vue jne.).
- Rakenduse asukoht: määra kaust, mis sisaldab rakenduse koodi (nt / kui see asub juurkaustas).
- API asukoht: kui sul on API, määra selle asukoht (valikuline).
- Väljundi asukoht: määra kaust, kuhu koostamise väljund luuakse (nt build või dist).

4. Vaata üle ja loo
Vaata seaded üle ja klõpsa „Create”. Azure seadistab vajalikud ressursid ja loob sinu hoidlasse GitHub Actionsi töövoo.

5. GitHub Actionsi töövoog
Azure loob sinu hoidlasse automaatselt GitHub Actionsi töövoofaili (.github/workflows/azure-static-web-apps-<name>.yml). See töövoog haldab koostamist ja juurutamist.

6. Jälgi juurutamist
Mine oma GitHubi hoidlas vahekaardile „Actions”.
Seal peaks töötama töövoog. See töövoog koostab sinu staatilise veebirakenduse ja juurutab selle Azure'i.
Kui töövoog on lõpule jõudnud, on sinu rakendus etteantud Azure'i URL-il saadaval.

### Töövoofaili näide

Siin on näide sellest, milline GitHub Actionsi töövoofail võib välja näha:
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
- [Azure'i staatiliste veebirakenduste dokumentatsioon](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actionsi dokumentatsioon](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->