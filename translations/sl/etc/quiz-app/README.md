# Kvizi

Ti kvizi so kvizi pred predavanjem in po njem za učni načrt AI na https://aka.ms/ai-beginners

## Dodajanje prevedenega nabora kvizov

Prevod kviza dodajte tako, da ustvarite ustrezne strukture kvizov v `assets/translations` mapah. Kanonični kvizi so v `assets/translations/en`. Kvizi so razdeljeni v več skupin glede na lekcije. Poskrbite, da se oštevilčenje ujema z ustreznim razdelkom kviza. V tem učnem načrtu je 48 kvizov: kviz pred predavanjem in kviz po njem za vsako od 24 lekcij.

Po urejanju prevodov uredite datoteko index.js v mapi s prevodom, da uvozite vse datoteke v skladu s konvencijami v `en`.

Uredite `index.js` datoteko v `assets/translations` in uvozite nove prevedene datoteke.

Nato uredite spustni seznam v `App.vue` v tej aplikaciji, da dodate svoj jezik. Lokalizirano kratico uskladite z imenom mape za svoj jezik.

Na koncu uredite vse povezave do kvizov v prevedenih lekcijah, če obstajajo, tako da kot parameter poizvedbe vključujejo to lokalizacijo: `?loc=fr` na primer.

## Nastavitev projekta

Uporabite Node.js 24 LTS. Aplikacija uporablja Vue 3 in Vite. Besedilo kvizov ostane v
obstoječih prevodnih datotekah; Vue I18n ni potreben za izbiro teh datotek.

```
npm ci
```

### Prevede in omogoča ponovno nalaganje med razvojem

```
npm run serve
```

### Prevede in pomanjša za produkcijo

```
npm run build
```

### Preveri kodo

```
npm run lint
```

Če želite uporabiti razpoložljive popravke, zaženite `npm run lint -- --fix`.

### Preizkusi produkcijsko aplikacijo

```
npx playwright install chromium
npm run build
npm test
```

Preizkusi v brskalniku pokrivajo navigacijo po kvizih, točkovanje, izbiro jezika in
nepodprte jezikovne parametre. Zaženite `npm audit --audit-level=low` za preverjanje
obeh vrst odvisnosti, izvajalnih in razvojnih, glede znanih ranljivosti.

### Prilagajanje konfiguracije

Glejte [referenco za konfiguracijo Vite](https://vite.dev/config/).

Zahvale: hvala za izvirno različico te aplikacije za kvize: https://github.com/arpan45/simple-quiz-vue

## Uvajanje v Azure

Tukaj je vodnik po korakih, ki vam bo pomagal začeti:

1. Razveji GitHubovo skladišče
Prepričajte se, da je koda vaše statične spletne aplikacije v vašem GitHubovem skladišču. Razveji to skladišče.

2. Ustvarite statično spletno aplikacijo Azure
- Ustvarite [račun Azure](http://azure.microsoft.com)
- Pojdite na [portal Azure](https://portal.azure.com) 
- Kliknite »Ustvari vir« in poiščite »Static Web App«.
- Kliknite »Ustvari«.

3. Konfigurirajte statično spletno aplikacijo
- Osnovno: Naročnina: izberite svojo naročnino na Azure.
- Skupina virov: ustvarite novo skupino virov ali uporabite obstoječo.
- Ime: določite ime za svojo statično spletno aplikacijo.
- Regija: izberite regijo, ki je najbližje vašim uporabnikom.

- #### Podrobnosti uvajanja:
- Vir: izberite »GitHub«.
- Račun GitHub: pooblastite Azure za dostop do svojega računa GitHub.
- Organizacija: izberite svojo organizacijo GitHub.
- Skladišče: izberite skladišče, ki vsebuje vašo statično spletno aplikacijo.
- Veja: izberite vejo, iz katere želite uvajati.

- #### Podrobnosti gradnje:
- Prednastavitve gradnje: izberite ogrodje, s katerim je zgrajena vaša aplikacija (npr. React, Angular, Vue itd.).
- Lokacija aplikacije: določite mapo, ki vsebuje kodo vaše aplikacije (npr. / če je v korenski mapi).
- Lokacija API-ja: če imate API, določite njegovo lokacijo (izbirno).
- Lokacija izhoda: določite mapo, v kateri se ustvari izhod gradnje (npr. build ali dist).

4. Preglejte in ustvarite
Preglejte nastavitve in kliknite »Ustvari«. Azure bo nastavil potrebne vire in v vašem skladišču ustvaril potek dela GitHub Actions.

5. Potek dela GitHub Actions
Azure bo v vašem skladišču samodejno ustvaril datoteko poteka dela GitHub Actions (.github/workflows/azure-static-web-apps-<name>.yml). Ta potek dela bo poskrbel za gradnjo in uvajanje.

6. Spremljajte uvajanje
Pojdite na zavihek »Actions« v svojem skladišču GitHub.
Videti bi morali, da se izvaja potek dela. Ta potek dela bo zgradil in uvedel vašo statično spletno aplikacijo v Azure.
Ko se potek dela zaključi, bo vaša aplikacija na voljo na navedenem URL-ju Azure.

### Primer datoteke poteka dela

Tako bi lahko bila videti datoteka poteka dela GitHub Actions:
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

### Dodatni viri
- [Dokumentacija za Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentacija za GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->