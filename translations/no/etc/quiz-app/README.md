# Quizzer

Disse quizene er quizene før og etter forelesning for AI-læreplanen på https://aka.ms/ai-beginners

## Legge til et oversatt quizsett

Legg til en oversettelse av quizene ved å opprette tilsvarende quizstrukturer i `assets/translations` mappene. De kanoniske quizene ligger i `assets/translations/en`. Quizene er delt inn i flere grupper etter leksjon. Sørg for at nummereringen samsvarer med riktig quizdel. Det er 48 quizzer i denne læreplanen: én quiz før og én quiz etter forelesningen for hver av de 24 leksjonene.

Når du har redigert oversettelsene, redigerer du index.js-filen i oversettelsesmappen for å importere alle filene i samsvar med konvensjonene i `en`.

Rediger `index.js` -filen i `assets/translations` for å importere de nye oversatte filene.

Rediger deretter rullegardinmenyen i `App.vue` i denne appen for å legge til språket ditt. Sørg for at den lokaliserte forkortelsen samsvarer med mappenavnet for språket ditt.

Til slutt redigerer du alle quizlenkene i de oversatte leksjonene, hvis de finnes, slik at de inkluderer denne lokaliseringen som en spørringsparameter: `?loc=fr` for eksempel.

## Prosjektoppsett

Bruk Node.js 24 LTS. Appen bruker Vue 3 og Vite. Quizteksten ligger i de
eksisterende oversettelsesfilene; Vue I18n er ikke nødvendig for å velge disse filene.

```
npm ci
```

### Kompilerer og laster inn endringer automatisk under utvikling

```
npm run serve
```

### Kompilerer og minifiserer for produksjon

```
npm run build
```

### Kontrollerer koden

```
npm run lint
```

Kjør `npm run lint -- --fix`.

### Tester produksjonsappen

```
npx playwright install chromium
npm run build
npm test
```

Nettlesertestene dekker navigering i quizene, poengberegning, språkvalg og
språkparametere som ikke støttes. Kjør `npm audit --audit-level=low` for å kontrollere
både kjøretids- og utviklingsavhengigheter for kjente sårbarheter.

### Tilpass konfigurasjonen

Se [referansen for Vite-konfigurasjon](https://vite.dev/config/).

Takk til den opprinnelige versjonen av denne quizappen: https://github.com/arpan45/simple-quiz-vue

## Distribuere til Azure

Her er en trinnvis veiledning som hjelper deg med å komme i gang:

1. Opprett en fork av et GitHub-repositorium
Sørg for at koden til den statiske nettappen ligger i GitHub-repositoriet ditt. Opprett en fork av dette repositoriet.

2. Opprett en Azure Static Web App
- Opprett en [Azure-konto](http://azure.microsoft.com)
- Gå til [Azure-portalen](https://portal.azure.com) 
- Klikk på «Opprett en ressurs» og søk etter «Static Web App».
- Klikk på «Opprett».

3. Konfigurer Static Web App
- Grunnleggende: Abonnement: Velg Azure-abonnementet ditt.
- Ressursgruppe: Opprett en ny ressursgruppe eller bruk en eksisterende.
- Navn: Angi et navn for den statiske nettappen din.
- Område: Velg området som ligger nærmest brukerne dine.

- #### Distribusjonsdetaljer:
- Kilde: Velg «GitHub».
- GitHub-konto: Gi Azure tilgang til GitHub-kontoen din.
- Organisasjon: Velg GitHub-organisasjonen din.
- Repositorium: Velg repositoriet som inneholder den statiske nettappen din.
- Gren: Velg grenen du vil distribuere fra.

- #### Byggdetaljer:
- Forhåndsinnstillinger for bygg: Velg rammeverket appen din er bygget med (f.eks. React, Angular, Vue osv.).
- Appplassering: Angi mappen som inneholder appkoden din (f.eks. / hvis den ligger i rotmappen).
- API-plassering: Hvis du har et API, angir du plasseringen (valgfritt).
- Utdataplassering: Angi mappen der byggresultatet opprettes (f.eks. build eller dist).

4. Se gjennom og opprett
Se gjennom innstillingene og klikk på «Opprett». Azure konfigurerer de nødvendige ressursene og oppretter en GitHub Actions-arbeidsflyt i repositoriet ditt.

5. GitHub Actions-arbeidsflyt
Azure oppretter automatisk en GitHub Actions-arbeidsflytfil i repositoriet ditt (.github/workflows/azure-static-web-apps-<name>.yml). Denne arbeidsflyten håndterer byggingen og distribusjonen.

6. Overvåk distribusjonen
Gå til fanen «Actions» i GitHub-repositoriet ditt.
Du skal se en arbeidsflyt som kjører. Denne arbeidsflyten bygger og distribuerer den statiske nettappen din til Azure.
Når arbeidsflyten er fullført, blir appen tilgjengelig på den angitte Azure-nettadressen.

### Eksempelfil for arbeidsflyt

Her er et eksempel på hvordan GitHub Actions-arbeidsflytfilen kan se ut:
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

### Flere ressurser
- [Dokumentasjon for Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentasjon for GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->