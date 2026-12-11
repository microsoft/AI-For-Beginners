# Testai

Šie testai yra AI mokymo programos testai, skirti atlikti prieš paskaitas ir po jų, adresu https://aka.ms/ai-beginners

## Išversto testų rinkinio pridėjimas

Pridėkite testo vertimą sukurdami atitinkamas testų struktūras `assets/translations` aplankuose. Originalūs testai yra `assets/translations/en`. Testai suskirstyti į kelias pamokų grupes. Įsitikinkite, kad numeracija atitinka tinkamą testų skyrių. Iš viso šioje mokymo programoje yra 40 testų, numeruojamų nuo 0.

Išvertę tekstus, redaguokite vertimo aplanke esantį failą index.js, kad importuotumėte visus failus pagal `en`.

Redaguokite failą `index.js` aplanke `assets/translations` , kad importuotumėte naujus išverstus failus.

Tada redaguokite išskleidžiamąjį sąrašą faile `App.vue` šioje programoje ir pridėkite savo kalbą. Lokalizuota santrumpa turi atitikti jūsų kalbos aplanko pavadinimą.

Galiausiai, jei išverstose pamokose yra testų nuorodų, redaguokite jas visas, kad prie jų būtų pridėtas šis lokalės parametras: `?loc=fr` pavyzdžiui.

## Projekto sąranka

Naudokite Node.js 24 LTS. Programoje naudojami Vue 3 ir Vite. Testų tekstas lieka
esamuose vertimo failuose; šiems failams pasirinkti Vue I18n nereikia.

```
npm ci
```

### Sukompiliuoja ir iš naujo įkelia pakeitimus kūrimo aplinkoje

```
npm run serve
```

### Sukompiliuoja ir sumažina failų dydį produkcinėje aplinkoje

```
npm run build
```

### Tikrina kodą

```
npm run lint
```

Norėdami pritaikyti galimus pataisymus, vykdykite `npm run lint -- --fix`.

### Išbando produkcinę programą

```
npx playwright install chromium
npm run build
npm test
```

Naršyklės testai apima testų naršymą, rezultatų skaičiavimą, kalbos pasirinkimą ir
nepalaikomus kalbos parametrus. Vykdykite `npm audit --audit-level=low` kad patikrintumėte
ar nėra žinomų pažeidžiamumų tiek vykdymo, tiek kūrimo priklausomybėse.

### Konfigūracijos tinkinimas

Žr. [Vite konfigūracijos nuorodą](https://vite.dev/config/).

Padėka: dėkojame už originalią šios testų programos versiją: https://github.com/arpan45/simple-quiz-vue

## Diegimas „Azure“ platformoje

Šis nuoseklus vadovas padės jums pradėti:

1. Sukurkite „GitHub“ saugyklos šaką
Įsitikinkite, kad statinės žiniatinklio programos kodas yra jūsų „GitHub“ saugykloje. Sukurkite šios saugyklos šaką.

2. Sukurkite „Azure Static Web App“
- Sukurkite [„Azure“ paskyrą](http://azure.microsoft.com)
- Eikite į [„Azure“ portalą](https://portal.azure.com) 
- Spustelėkite „Create a resource“ ir ieškokite „Static Web App“.
- Spustelėkite „Create“.

3. Konfigūruokite „Static Web App“
- Pagrindai: prenumerata: pasirinkite savo „Azure“ prenumeratą.
- Išteklių grupė: sukurkite naują išteklių grupę arba naudokite esamą.
- Pavadinimas: nurodykite statinės žiniatinklio programos pavadinimą.
- Regionas: pasirinkite arčiausiai jūsų naudotojų esantį regioną.

- #### Diegimo informacija:
- Šaltinis: pasirinkite „GitHub“.
- „GitHub“ paskyra: suteikite „Azure“ prieigą prie savo „GitHub“ paskyros.
- Organizacija: pasirinkite savo „GitHub“ organizaciją.
- Saugykla: pasirinkite saugyklą, kurioje yra statinės žiniatinklio programos kodas.
- Šaka: pasirinkite šaką, iš kurios norite diegti.

- #### Kompiliavimo informacija:
- Kompiliavimo nustatymai: pasirinkite karkasą, su kuriuo sukurta jūsų programa (pvz., „React“, „Angular“, „Vue“ ir kt.).
- Programos vieta: nurodykite aplanką, kuriame yra programos kodas (pvz., / jei jis yra šakniniame aplanke).
- API vieta: jei turite API, nurodykite jos vietą (pasirinktinai).
- Išvesties vieta: nurodykite aplanką, kuriame sukuriama kompiliavimo išvestis (pvz., build arba dist).

4. Peržiūrėkite ir sukurkite
Peržiūrėkite nustatymus ir spustelėkite „Create“. „Azure“ nustatys reikiamus išteklius ir jūsų saugykloje sukurs „GitHub Actions“ darbo eigą.

5. „GitHub Actions“ darbo eiga
„Azure“ jūsų saugykloje automatiškai sukurs „GitHub Actions“ darbo eigos failą (.github/workflows/azure-static-web-apps-<name>.yml). Ši darbo eiga atliks kompiliavimą ir diegimą.

6. Stebėkite diegimą
Eikite į savo „GitHub“ saugyklos skirtuką „Actions“.
Turėtumėte matyti vykdomą darbo eigą. Ji sukompiliuos ir įdiegs jūsų statinę žiniatinklio programą „Azure“ platformoje.
Pasibaigus darbo eigai, jūsų programa bus pasiekiama nurodytu „Azure“ URL adresu.

### Darbo eigos failo pavyzdys

Štai kaip galėtų atrodyti „GitHub Actions“ darbo eigos failas:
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

### Papildomi ištekliai
- [„Azure Static Web Apps“ dokumentacija](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [„GitHub Actions“ dokumentacija](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->