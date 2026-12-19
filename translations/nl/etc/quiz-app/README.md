# Quizzen

Deze quizzen zijn de quizzen vóór en na het college voor het AI-curriculum op https://aka.ms/ai-beginners

## Een vertaalde quizset toevoegen

Voeg een vertaling van de quiz toe door overeenkomstige quizstructuren aan te maken in de `assets/translations` mappen. De canonieke quizzen staan in `assets/translations/en`. De quizzen zijn per les in verschillende groepen verdeeld. Zorg dat de nummering overeenkomt met de juiste quizsectie. Dit curriculum bevat 48 quizzen: een quiz vóór en een quiz na het college voor elk van de 24 lessen.

Bewerk na het aanpassen van de vertalingen het bestand index.js in de vertaalmap om alle bestanden volgens de conventies in `en`.

Bewerk het `index.js` bestand in `assets/translations` om de nieuw vertaalde bestanden te importeren.

Bewerk vervolgens de vervolgkeuzelijst in `App.vue` in deze app om je taal toe te voegen. Laat de gelokaliseerde afkorting overeenkomen met de mapnaam van je taal.

Pas tot slot, indien aanwezig, alle quizlinks in de vertaalde lessen aan door deze lokalisatie als queryparameter toe te voegen: `?loc=fr` bijvoorbeeld.

## Project instellen

Gebruik Node.js 24 LTS. De app gebruikt Vue 3 en Vite. De quiztekst blijft in de
bestaande vertaalbestanden staan; Vue I18n is niet nodig om deze bestanden te selecteren.

```
npm ci
```

### Compileert en voert hot-reload uit voor ontwikkeling

```
npm run serve
```

### Compileert en verkleint de bestanden voor productie

```
npm run build
```

### Controleert de code

```
npm run lint
```

Voer het volgende uit om beschikbare oplossingen toe te passen: `npm run lint -- --fix`.

### Test de productie-app

```
npx playwright install chromium
npm run build
npm test
```

De browsertests controleren de quiznavigatie, scoreberekening, taalselectie en
niet-ondersteunde taalparameters. Voer `npm audit --audit-level=low` uit om te controleren op bekende kwetsbaarheden in zowel de runtime- als ontwikkelingsafhankelijkheden.
bekende kwetsbaarheden in zowel de runtime- als ontwikkelingsafhankelijkheden.

### Configuratie aanpassen

Zie de [naslaginformatie over de Vite-configuratie](https://vite.dev/config/).

Credits: Bedankt aan de makers van de oorspronkelijke versie van deze quiz-app: https://github.com/arpan45/simple-quiz-vue

## Implementeren op Azure

Hier volgt een stapsgewijze handleiding om je op weg te helpen:

1. Fork de GitHub-repository
Zorg ervoor dat de code van je statische web-app in je GitHub-repository staat. Fork deze repository.

2. Een Azure Static Web App maken
- Maak een [Azure-account aan](http://azure.microsoft.com)
- Ga naar de [Azure-portal](https://portal.azure.com) 
- Klik op ‘Een resource maken’ en zoek naar ‘Static Web App’.
- Klik op ‘Maken’.

3. De Static Web App configureren
- Basisbeginselen: Abonnement: Selecteer je Azure-abonnement.
- Resourcegroep: Maak een nieuwe resourcegroep aan of gebruik een bestaande.
- Naam: Geef je statische web-app een naam.
- Regio: Kies de regio die het dichtst bij je gebruikers ligt.

- #### Implementatiegegevens:
- Bron: Selecteer ‘GitHub’.
- GitHub-account: Geef Azure toestemming om toegang te krijgen tot je GitHub-account.
- Organisatie: Selecteer je GitHub-organisatie.
- Repository: Kies de repository met je statische web-app.
- Branch: Selecteer de branch van waaruit je wilt implementeren.

- #### Buildgegevens:
- Build-voorinstellingen: Kies het framework waarmee je app is gebouwd (bijvoorbeeld React, Angular, Vue, enz.).
- App-locatie: Geef de map op die de code van je app bevat (bijvoorbeeld / als deze zich in de hoofdmap bevindt).
- API-locatie: Geef de locatie op als je een API hebt (optioneel).
- Uitvoermap: Geef de map op waarin de builduitvoer wordt gegenereerd (bijvoorbeeld build of dist).

4. Controleren en maken
Controleer je instellingen en klik op ‘Maken’. Azure stelt de benodigde resources in en maakt een GitHub Actions-workflow aan in je repository.

5. GitHub Actions-workflow
Azure maakt automatisch een GitHub Actions-workflowbestand aan in je repository (.github/workflows/azure-static-web-apps-<name>.yml). Deze workflow verzorgt het build- en implementatieproces.

6. De implementatie volgen
Ga naar het tabblad ‘Actions’ in je GitHub-repository.
Je zou een workflow moeten zien die wordt uitgevoerd. Deze workflow bouwt je statische web-app en implementeert deze op Azure.
Zodra de workflow is voltooid, is je app beschikbaar op de opgegeven Azure-URL.

### Voorbeeld van een workflowbestand

Zo zou het GitHub Actions-workflowbestand eruit kunnen zien:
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

### Aanvullende bronnen
- [Documentatie van Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Documentatie van GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->