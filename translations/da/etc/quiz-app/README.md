# Quizzer

Disse quizzer er quizzerne før og efter forelæsningen i AI-pensummet på https://aka.ms/ai-beginners

## Tilføjelse af et oversat quizsæt

Tilføj en oversættelse af quizzerne ved at oprette tilsvarende quizstrukturer i `assets/translations` mapperne. De kanoniske quizzer findes i `assets/translations/en`. Quizzerne er opdelt i flere grupper efter lektion. Sørg for, at nummereringen passer til det korrekte quizafsnit. Der er 48 quizzer i dette pensum: en quiz før og en quiz efter forelæsningen for hver af de 24 lektioner.

Når du har redigeret oversættelserne, skal du redigere filen index.js i oversættelsesmappen for at importere alle filerne i overensstemmelse med konventionerne i `en`.

Rediger filen `index.js` i `assets/translations` for at importere de nye oversatte filer.

Rediger derefter rullemenuen i `App.vue` i denne app for at tilføje dit sprog. Sørg for, at den lokaliserede forkortelse svarer til mappenavnet for dit sprog.

Rediger til sidst alle quizlinks i de oversatte lektioner, hvis de findes, så de inkluderer denne lokalisering som en forespørgselsparameter: `?loc=fr` for eksempel.

## Projektopsætning

Brug Node.js 24 LTS. Appen bruger Vue 3 og Vite. Quizteksten forbliver i de
eksisterende oversættelsesfiler; Vue I18n er ikke nødvendig for at vælge disse filer.

```
npm ci
```

### Kompilerer og genindlæser automatisk under udvikling

```
npm run serve
```

### Kompilerer og minificerer til produktion

```
npm run build
```

### Kontrollerer koden

```
npm run lint
```

Kør for at anvende de tilgængelige rettelser `npm run lint -- --fix`.

### Tester produktionsappen

```
npx playwright install chromium
npm run build
npm test
```

Browsertestene dækker quiznavigation, pointberegning, sprogvalg og
parametre for sprog, der ikke understøttes. Kør `npm audit --audit-level=low` for at kontrollere
både runtime- og udviklingsafhængigheder for kendte sårbarheder.

### Tilpas konfigurationen

Se [referencen til Vite-konfiguration](https://vite.dev/config/).

Tak til den oprindelige version af denne quizapp: https://github.com/arpan45/simple-quiz-vue

## Udrulning til Azure

Her er en trinvis vejledning, der hjælper dig med at komme i gang:

1. Opret en fork af et GitHub-arkiv
Sørg for, at koden til din statiske webapp ligger i dit GitHub-arkiv. Opret en fork af dette arkiv.

2. Opret en Azure Static Web App
- Opret en [Azure-konto](http://azure.microsoft.com)
- Gå til [Azure-portalen](https://portal.azure.com) 
- Klik på “Create a resource”, og søg efter “Static Web App”.
- Klik på “Create”.

3. Konfigurer Static Web App
- Grundlæggende: Abonnement: Vælg dit Azure-abonnement.
- Ressourcegruppe: Opret en ny ressourcegruppe, eller brug en eksisterende.
- Navn: Angiv et navn til din statiske webapp.
- Område: Vælg det område, der er tættest på dine brugere.

- #### Udrulningsoplysninger:
- Kilde: Vælg “GitHub”.
- GitHub-konto: Giv Azure tilladelse til at få adgang til din GitHub-konto.
- Organisation: Vælg din GitHub-organisation.
- Arkiv: Vælg det arkiv, der indeholder din statiske webapp.
- Gren: Vælg den gren, du vil udrulle fra.

- #### Buildoplysninger:
- Forudindstillinger for build: Vælg det framework, som din app er bygget med (f.eks. React, Angular, Vue osv.).
- Appplacering: Angiv mappen, der indeholder din appkode (f.eks. / hvis den ligger i roden).
- API-placering: Hvis du har en API, skal du angive dens placering (valgfrit).
- Outputplacering: Angiv mappen, hvor buildoutputtet genereres (f.eks. build eller dist).

4. Gennemgå og opret
Gennemgå dine indstillinger, og klik på “Create”. Azure konfigurerer de nødvendige ressourcer og opretter et GitHub Actions-workflow i dit arkiv.

5. GitHub Actions-workflow
Azure opretter automatisk en GitHub Actions-workflowfil i dit arkiv (.github/workflows/azure-static-web-apps-<name>.yml). Dette workflow håndterer build- og udrulningsprocessen.

6. Overvåg udrulningen
Gå til fanen “Actions” i dit GitHub-arkiv.
Du bør kunne se et workflow, der kører. Dette workflow bygger og udruller din statiske webapp til Azure.
Når workflowet er færdigt, vil din app være tilgængelig på den angivne Azure-URL.

### Eksempelfil til workflow

Her er et eksempel på, hvordan GitHub Actions-workflowfilen kan se ud:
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

### Yderligere ressourcer
- [Dokumentation til Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentation til GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->