# Chestionare

Aceste chestionare sunt chestionarele de dinaintea și de după prelegere pentru programa de studii AI de la https://aka.ms/ai-beginners

## Adăugarea unui set de chestionare tradus

Adăugați o traducere a chestionarului creând structuri de chestionar corespunzătoare în `assets/translations` foldere. Chestionarele canonice se află în `assets/translations/en`. Chestionarele sunt împărțite în mai multe grupuri, în funcție de lecție. Asigurați-vă că numerotarea corespunde secțiunii de chestionar potrivite. În această programă sunt 48 de chestionare: unul înaintea și unul după fiecare dintre cele 24 de lecții.

După ce editați traducerile, editați fișierul index.js din folderul traducerii pentru a importa toate fișierele, respectând convențiile din `en`.

Editați fișierul `index.js` din `assets/translations` pentru a importa fișierele traduse noi.

Apoi, editați meniul derulant din `App.vue` această aplicație pentru a adăuga limba dvs. Potriviți abrevierea localizată cu numele folderului limbii dvs.

În cele din urmă, editați toate linkurile către chestionare din lecțiile traduse, dacă există, pentru a include această localizare ca parametru de interogare: `?loc=fr` de exemplu.

## Configurarea proiectului

Folosiți Node.js 24 LTS. Aplicația utilizează Vue 3 și Vite. Textul chestionarelor rămâne în fișierele de traducere
existente; Vue I18n nu este necesar pentru a selecta aceste fișiere.

```
npm ci
```

### Compilează și reîncarcă automat pentru dezvoltare

```
npm run serve
```

### Compilează și minifică pentru producție

```
npm run build
```

### Verifică codul

```
npm run lint
```

Pentru a aplica remedierile disponibile, rulați `npm run lint -- --fix`.

### Testează aplicația de producție

```
npx playwright install chromium
npm run build
npm test
```

Testele în browser acoperă navigarea prin chestionare, punctajul, selectarea limbii și parametrii de limbă
nesuportați. Rulați `npm audit --audit-level=low` pentru a verifica
dependențele de rulare și cele de dezvoltare pentru vulnerabilități cunoscute.

### Personalizarea configurației

Consultați [referința de configurare Vite](https://vite.dev/config/).

Mulțumiri: mulțumim autorului versiunii originale a acestei aplicații de chestionare: https://github.com/arpan45/simple-quiz-vue

## Implementarea în Azure

Iată un ghid pas cu pas care vă va ajuta să începeți:

1. Creați un fork al unui depozit GitHub
Asigurați-vă că codul aplicației web statice se află în depozitul dvs. GitHub. Creați un fork al acestui depozit.

2. Creați o aplicație web statică Azure
- Creați un cont [Azure](http://azure.microsoft.com)
- Accesați [portalul Azure](https://portal.azure.com) 
- Faceți clic pe „Create a resource” și căutați „Static Web App”.
- Faceți clic pe „Create”.

3. Configurați aplicația web statică
- Elemente de bază: Abonament: Selectați abonamentul Azure.
- Grup de resurse: Creați un grup de resurse nou sau folosiți unul existent.
- Nume: Introduceți un nume pentru aplicația web statică.
- Regiune: Alegeți regiunea cea mai apropiată de utilizatori.

- #### Detalii de implementare:
- Sursă: Selectați „GitHub”.
- Cont GitHub: Autorizați Azure să vă acceseze contul GitHub.
- Organizație: Selectați organizația GitHub.
- Depozit: Alegeți depozitul care conține aplicația web statică.
- Ramură: Selectați ramura din care doriți să faceți implementarea.

- #### Detalii de compilare:
- Presetări de compilare: Alegeți cadrul de dezvoltare cu care este construită aplicația (de ex., React, Angular, Vue etc.).
- Locația aplicației: Specificați folderul care conține codul aplicației (de ex., / dacă se află în rădăcină).
- Locația API-ului: Dacă aveți un API, specificați locația acestuia (opțional).
- Locația rezultatului: Specificați folderul în care este generat rezultatul compilării (de ex., build sau dist).

4. Revizuiți și creați
Revizuiți setările și faceți clic pe „Create”. Azure va configura resursele necesare și va crea un flux de lucru GitHub Actions în depozitul dvs.

5. Flux de lucru GitHub Actions
Azure va crea automat un fișier de flux de lucru GitHub Actions în depozitul dvs. (.github/workflows/azure-static-web-apps-<name>.yml). Acest flux de lucru va gestiona procesul de compilare și implementare.

6. Monitorizați implementarea
Accesați fila „Actions” din depozitul dvs. GitHub.
Ar trebui să vedeți un flux de lucru în execuție. Acesta va compila și implementa aplicația web statică în Azure.
După finalizarea fluxului de lucru, aplicația dvs. va fi disponibilă la adresa URL Azure furnizată.

### Exemplu de fișier de flux de lucru

Iată un exemplu al modului în care ar putea arăta fișierul fluxului de lucru GitHub Actions:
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

### Resurse suplimentare
- [Documentația Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Documentația GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->