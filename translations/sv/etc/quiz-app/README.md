# Frågesporter

Dessa frågesporter är frågesporterna före och efter föreläsningen för AI-kursplanen på https://aka.ms/ai-beginners

## Lägga till en översatt frågesportsuppsättning

Lägg till en översättning av frågesporterna genom att skapa motsvarande frågesportsstrukturer i `assets/translations` mapparna. De kanoniska frågesporterna finns i `assets/translations/en`. Frågesporterna är indelade i flera grupper efter lektion. Se till att numreringen stämmer överens med rätt frågesportsavsnitt. Det finns 48 frågesporter i den här kursplanen: en frågesport före och en efter föreläsningen för var och en av de 24 lektionerna.

När du har redigerat översättningarna redigerar du filen index.js i översättningsmappen för att importera alla filer enligt konventionerna i `en`.

Redigera `index.js` filen i `assets/translations` för att importera de nya översatta filerna.

Redigera sedan rullgardinsmenyn i `App.vue` i den här appen för att lägga till ditt språk. Se till att den lokaliserade förkortningen motsvarar mappnamnet för ditt språk.

Redigera slutligen alla frågesportslänkar i de översatta lektionerna, om sådana finns, så att de inkluderar den här lokaliseringen som en frågeparameter: `?loc=fr` till exempel.

## Projektkonfiguration

Använd Node.js 24 LTS. Appen använder Vue 3 och Vite. Frågesportstexterna finns kvar i de
befintliga översättningsfilerna; Vue I18n behövs inte för att välja dessa filer.

```
npm ci
```

### Kompilerar och laddar om automatiskt under utveckling

```
npm run serve
```

### Kompilerar och minifierar för produktion

```
npm run build
```

### Kontrollerar koden

```
npm run lint
```

Kör följande för att tillämpa tillgängliga korrigeringar `npm run lint -- --fix`.

### Testar produktionsappen

```
npx playwright install chromium
npm run build
npm test
```

Webbläsartesterna täcker navigering i frågesporter, poängsättning, språkval och
parametrar för språk som inte stöds. Kör `npm audit --audit-level=low` för att kontrollera
både körnings- och utvecklingsberoenden efter kända sårbarheter.

### Anpassa konfigurationen

Se [referensen för Vite-konfiguration](https://vite.dev/config/).

Tack: Tack till den ursprungliga versionen av den här frågesportsappen: https://github.com/arpan45/simple-quiz-vue

## Distribuera till Azure

Här är en stegvis guide som hjälper dig att komma igång:

1. Skapa en fork av ett GitHub-repository
Se till att koden för din statiska webbapp finns i ditt GitHub-repository. Skapa en fork av det här repositoryt.

2. Skapa en Azure Static Web App
- Skapa ett [Azure-konto](http://azure.microsoft.com)
- Gå till [Azure-portalen](https://portal.azure.com) 
- Klicka på ”Skapa en resurs” och sök efter ”Static Web App”.
- Klicka på ”Skapa”.

3. Konfigurera Static Web App
- Grundläggande: Prenumeration: Välj din Azure-prenumeration.
- Resursgrupp: Skapa en ny resursgrupp eller använd en befintlig.
- Namn: Ange ett namn för din statiska webbapp.
- Region: Välj den region som ligger närmast dina användare.

- #### Distributionsinformation:
- Källa: Välj ”GitHub”.
- GitHub-konto: Ge Azure behörighet att komma åt ditt GitHub-konto.
- Organisation: Välj din GitHub-organisation.
- Repository: Välj det repository som innehåller din statiska webbapp.
- Gren: Välj den gren som du vill distribuera från.

- #### Bygginformation:
- Förinställningar för bygge: Välj det ramverk som appen är byggd med (t.ex. React, Angular, Vue osv.).
- Appens plats: Ange mappen som innehåller appkoden (t.ex. / om den ligger i roten).
- API-plats: Om du har ett API anger du dess plats (valfritt).
- Utdataplats: Ange mappen där byggutdata genereras (t.ex. build eller dist).

4. Granska och skapa
Granska inställningarna och klicka på ”Skapa”. Azure konfigurerar de nödvändiga resurserna och skapar ett GitHub Actions-arbetsflöde i ditt repository.

5. GitHub Actions-arbetsflöde
Azure skapar automatiskt en GitHub Actions-arbetsflödesfil i ditt repository (.github/workflows/azure-static-web-apps-<name>.yml). Det här arbetsflödet hanterar bygg- och distributionsprocessen.

6. Övervaka distributionen
Gå till fliken ”Actions” i ditt GitHub-repository.
Du bör se ett arbetsflöde som körs. Det här arbetsflödet bygger och distribuerar din statiska webbapp till Azure.
När arbetsflödet har slutförts är appen tillgänglig via den angivna Azure-URL:en.

### Exempel på arbetsflödesfil

Här är ett exempel på hur GitHub Actions-arbetsflödesfilen kan se ut:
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

### Ytterligare resurser
- [Dokumentation för Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentation för GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->