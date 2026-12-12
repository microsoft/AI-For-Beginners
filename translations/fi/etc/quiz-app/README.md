# Tietovisat

Nämä tietovisat ovat tekoälyn opetussuunnitelman luentoja edeltävät ja niiden jälkeiset tietovisat osoitteessa https://aka.ms/ai-beginners

## Käännetyn tietovisakokoelman lisääminen

Lisää tietovisan käännös luomalla vastaavat tietovisarakenteet seuraaviin `assets/translations` kansioihin. Alkuperäiset tietovisat ovat kansiossa `assets/translations/en`. Tietovisat on jaettu useisiin oppituntikohtaisiin ryhmiin. Varmista, että numerointi vastaa oikeaa tietovisaosiota. Opetussuunnitelmassa on yhteensä 40 tietovisaa, ja numerointi alkaa nollasta.

Kun olet muokannut käännöksiä, muokkaa käännöskansion index.js-tiedostoa ja tuo kaikki tiedostot käytäntöjen mukaisesti tiedostosta `en`.

Muokkaa `index.js` tiedostoa kansiossa `assets/translations` tuodaksesi uudet käännetyt tiedostot.

Muokkaa sitten tämän sovelluksen avattavaa valikkoa tiedostossa `App.vue` ja lisää kielesi. Varmista, että lokalisoitu lyhenne vastaa kielesi kansion nimeä.

Muokkaa lopuksi käännettyjen oppituntien kaikkia tietovisalinkkejä, jos niitä on, lisäämällä niihin tämä lokalisointi kyselyparametrina: `?loc=fr` esimerkiksi.

## Projektin määritys

Käytä Node.js 24 LTS:ää. Sovellus käyttää Vue 3:a ja Viteä. Tietovisan tekstit ovat
olemassa olevissa käännöstiedostoissa; näiden tiedostojen valintaan ei tarvita Vue I18n:ää.

```
npm ci
```

### Kääntää ja lataa muutokset automaattisesti kehitystä varten

```
npm run serve
```

### Kääntää ja pienentää tuotantokäyttöä varten

```
npm run build
```

### Tarkistaa koodin

```
npm run lint
```

Suorita saatavilla olevat korjaukset komennolla `npm run lint -- --fix`.

### Testaa tuotantosovelluksen

```
npx playwright install chromium
npm run build
npm test
```

Selaintestit kattavat tietovisassa siirtymisen, pisteytyksen, kielivalinnan ja
ei-tuetut kieliparametrit. Suorita komento `npm audit --audit-level=low` tarkistaaksesi
tunnetut haavoittuvuudet sekä ajonaikaisista että kehitysriippuvuuksista.

### Mukauta määrityksiä

Katso [Viten määritysopas](https://vite.dev/config/).

Kiitokset: kiitos tämän tietovisäsovelluksen alkuperäisestä versiosta: https://github.com/arpan45/simple-quiz-vue

## Käyttöönotto Azuressa

Tässä on vaiheittainen opas, jonka avulla pääset alkuun:

1. Tee fork GitHub-tietovarastosta
Varmista, että staattisen verkkosovelluksesi koodi on GitHub-tietovarastossasi. Tee fork tästä tietovarastosta.

2. Luo Azure Static Web App
- Luo [Azure-tili](http://azure.microsoft.com)
- Siirry [Azure-portaaliin](https://portal.azure.com) 
- Valitse ”Luo resurssi” ja hae ”Static Web App”.
- Valitse ”Luo”.

3. Määritä Static Web App
- Perustiedot: Tilaus: Valitse Azure-tilauksesi.
- Resurssiryhmä: Luo uusi resurssiryhmä tai käytä olemassa olevaa.
- Nimi: Anna staattiselle verkkosovelluksellesi nimi.
- Alue: Valitse käyttäjiäsi lähinnä oleva alue.

- #### Käyttöönoton tiedot:
- Lähde: Valitse ”GitHub”.
- GitHub-tili: Anna Azurelle valtuutus käyttää GitHub-tiliäsi.
- Organisaatio: Valitse GitHub-organisaatiosi.
- Tietovarasto: Valitse tietovarasto, joka sisältää staattisen verkkosovelluksesi.
- Haara: Valitse haara, josta haluat ottaa sovelluksen käyttöön.

- #### Koontiversion tiedot:
- Koontiversion esiasetukset: Valitse sovelluksesi käyttämä kehys (esim. React, Angular, Vue jne.).
- Sovelluksen sijainti: Määritä sovelluskoodisi sisältävä kansio (esim. / jos se on juurikansiossa).
- API:n sijainti: Jos käytössäsi on API, määritä sen sijainti (valinnainen).
- Tulosteen sijainti: Määritä kansio, johon koontiversion tuloste luodaan (esim. build tai dist).

4. Tarkista ja luo
Tarkista asetuksesi ja valitse ”Luo”. Azure määrittää tarvittavat resurssit ja luo GitHub Actions -työnkulun tietovarastoosi.

5. GitHub Actions -työnkulku
Azure luo automaattisesti GitHub Actions -työnkulkutiedoston tietovarastoosi (.github/workflows/azure-static-web-apps-<name>.yml). Tämä työnkulku hoitaa koontiversion luomisen ja käyttöönoton.

6. Seuraa käyttöönottoa
Siirry GitHub-tietovarastosi ”Actions”-välilehdelle.
Näet käynnissä olevan työnkulun. Tämä työnkulku luo staattisen verkkosovelluksesi koontiversion ja ottaa sen käyttöön Azuressa.
Kun työnkulku on valmis, sovelluksesi on käytettävissä annetussa Azure-URL-osoitteessa.

### Esimerkki työnkulkutiedostosta

Tässä on esimerkki siitä, miltä GitHub Actions -työnkulkutiedosto voisi näyttää:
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

### Lisäresurssit
- [Azure Static Web Apps -dokumentaatio](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions -dokumentaatio](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->