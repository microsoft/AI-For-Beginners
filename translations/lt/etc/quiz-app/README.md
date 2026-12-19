# Viktorinos

Šios viktorinos – tai paskaitų prieš ir po jų vykdomos AI mokymo programos viktorinos, kurias rasite adresu https://aka.ms/ai-beginners

## Išversto viktorinų rinkinio pridėjimas

Pridėkite viktorinos vertimą sukurdami atitinkamas viktorinų struktūras `assets/translations` aplankuose. Pagrindinės viktorinos yra faile `assets/translations/en`. Šios viktorinos suskirstytos į kelias grupes pagal pamokas. Būtinai suderinkite numeraciją su atitinkama viktorinų dalimi. Šioje mokymo programoje yra 48 viktorinos: po vieną prieš paskaitą ir po jos kiekvienai iš 24 pamokų.

Išvertę tekstus, redaguokite vertimų aplanke esantį failą index.js, kad importuotumėte visus failus pagal `en`.

Redaguokite failą `index.js` aplanke `assets/translations` , kad importuotumėte naujus išverstus failus.

Tada redaguokite šiame programėlės `App.vue` išskleidžiamajame sąraše esantį meniu ir pridėkite savo kalbą. Lokalizuotą santrumpą suderinkite su savo kalbos aplanko pavadinimu.

Galiausiai, jei išverstose pamokose yra viktorinų nuorodų, redaguokite jas visas, kad įtrauktumėte šią lokalę kaip užklausos parametrą: `?loc=fr` pavyzdžiui.

## Projekto sąranka

Naudokite Node.js 24 LTS. Programėlėje naudojami Vue 3 ir Vite. Viktorinos tekstas lieka
esamuose vertimų failuose; šiems failams pasirinkti Vue I18n nereikia.

```
npm ci
```

### Sukompiliuoja ir įjungia tiesioginį perkrovimą kūrimo aplinkoje

```
npm run serve
```

### Sukompiliuoja ir sumažina kodą produkcinei aplinkai

```
npm run build
```

### Patikrina kodą

```
npm run lint
```

Norėdami pritaikyti galimus pataisymus, paleiskite `npm run lint -- --fix`.

### Išbando produkcinę programėlę

```
npx playwright install chromium
npm run build
npm test
```

Naršyklės testai apima naršymą tarp viktorinų, vertinimą, kalbos pasirinkimą ir
nepalaikomus kalbos parametrus. Paleiskite `npm audit --audit-level=low` kad patikrintumėte
abi vykdymo ir kūrimo priklausomybes dėl žinomų pažeidžiamumų.

### Konfigūracijos tinkinimas

Žr. [Vite konfigūracijos žinyną](https://vite.dev/config/).

Padėka: dėkojame už pradinę šios viktorinų programėlės versiją: https://github.com/arpan45/simple-quiz-vue

## Diegimas į Azure

Štai nuoseklus vadovas, padėsiantis pradėti:

1. Sukurkite GitHub saugyklos kopiją
Įsitikinkite, kad jūsų statinės žiniatinklio programėlės kodas yra GitHub saugykloje. Sukurkite šios saugyklos kopiją.

2. Sukurkite Azure statinę žiniatinklio programėlę
- Sukurkite [Azure paskyrą](http://azure.microsoft.com)
- Eikite į [Azure portalą](https://portal.azure.com) 
- Spustelėkite „Create a resource“ ir ieškokite „Static Web App“.
- Spustelėkite „Create“.

3. Sukonfigūruokite statinę žiniatinklio programėlę
- Pagrindiniai parametrai: Prenumerata: pasirinkite savo Azure prenumeratą.
- Išteklių grupė: sukurkite naują išteklių grupę arba naudokite esamą.
- Pavadinimas: nurodykite statinės žiniatinklio programėlės pavadinimą.
- Regionas: pasirinkite regioną, esantį arčiausiai jūsų naudotojų.

- #### Diegimo informacija:
- Šaltinis: pasirinkite „GitHub“.
- GitHub paskyra: suteikite Azure prieigą prie savo GitHub paskyros.
- Organizacija: pasirinkite savo GitHub organizaciją.
- Saugykla: pasirinkite saugyklą, kurioje yra statinė žiniatinklio programėlė.
- Šaka: pasirinkite šaką, iš kurios norite diegti.

- #### Kūrimo parametrai:
- Kūrimo išankstiniai nustatymai: pasirinkite karkasą, su kuriuo sukurta jūsų programėlė (pvz., React, Angular, Vue ir kt.).
- Programėlės vieta: nurodykite aplanką, kuriame yra programėlės kodas (pvz., / jei jis yra šakniniame aplanke).
- API vieta: jei turite API, nurodykite jos vietą (pasirenkama).
- Ivesties vieta: nurodykite aplanką, kuriame sukuriami kompiliavimo rezultatai (pvz., build arba dist).

4. Peržiūrėkite ir sukurkite
Peržiūrėkite nustatymus ir spustelėkite „Create“. Azure nustatys reikiamus išteklius ir jūsų saugykloje sukurs GitHub Actions darbo eigą.

5. GitHub Actions darbo eiga
Azure automatiškai sukurs GitHub Actions darbo eigos failą jūsų saugykloje (.github/workflows/azure-static-web-apps-<name>.yml). Ši darbo eiga atliks kūrimo ir diegimo procesą.

6. Stebėkite diegimą
Eikite į savo GitHub saugyklos skirtuką „Actions“.
Turėtumėte matyti vykdomą darbo eigą. Ji sukurs ir įdiegs jūsų statinę žiniatinklio programėlę Azure aplinkoje.
Kai darbo eiga bus baigta, jūsų programėlė bus pasiekiama nurodytu Azure URL adresu.

### Darbo eigos failo pavyzdys

Štai, kaip galėtų atrodyti GitHub Actions darbo eigos failas:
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
- [Azure Static Web Apps dokumentacija](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions dokumentacija](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->