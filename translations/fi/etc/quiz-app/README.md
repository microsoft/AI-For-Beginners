# Tietovisat

Nämä tietovisat ovat tekoälyn opetussuunnitelman luentoa edeltävät ja luennon jälkeiset tietovisat osoitteessa https://aka.ms/ai-beginners

## Käännetyn tietovisakokonaisuuden lisääminen

Lisää tietovisan käännös luomalla vastaavat tietovisarakenteet `assets/translations` kansioihin. Alkuperäiset tietovisat ovat hakemistossa `assets/translations/en`. Tietovisat on jaettu useisiin oppituntikohtaisiin ryhmiin. Varmista, että numerointi vastaa oikeaa tietovisaosiota. Tässä opetussuunnitelmassa on 48 tietovisaa: yksi luentoa edeltävä ja yksi luennon jälkeinen tietovisa jokaiselle 24 oppitunnille.

Kun olet muokannut käännöksiä, muokkaa käännöskansion index.js-tiedostoa ja tuo kaikki tiedostot käytäntöjen mukaisesti tiedostosta `en`.

Muokkaa `index.js` -tiedostoa hakemistossa `assets/translations` tuodaksesi uudet käännetyt tiedostot.

Muokkaa sitten tiedostossa `App.vue` olevaa tämän sovelluksen pudotusvalikkoa lisätäksesi kielesi. Yhdistä lokalisoitu lyhenne kielesi kansion nimeen.

Muokkaa lopuksi kaikkia käännettyjen oppituntien tietovisalinkkejä, jos niitä on, lisäämällä tämä kieliversio kyselyparametriksi: `?loc=fr` esimerkiksi.

## Projektin määritys

Käytä Node.js 24 LTS:ää. Sovellus käyttää Vue 3:a ja Viteä. Tietovisojen tekstit ovat
nykyisissä käännöstiedostoissa; Vue I18n -kirjastoa ei tarvita näiden tiedostojen valitsemiseen.

```
npm ci
```

### Kääntää ja lataa muutokset automaattisesti kehitystä varten

```
npm run serve
```

### Kääntää ja pienentää tuotantoversiota varten

```
npm run build
```

### Tarkistaa koodin

```
npm run lint
```

Voit ottaa saatavilla olevat korjaukset käyttöön suorittamalla `npm run lint -- --fix`.

### Testaa tuotantosovelluksen

```
npx playwright install chromium
npm run build
npm test
```

Selaintestit kattavat tietovisoissa siirtymisen, pisteytyksen, kielivalinnan ja
ei-tuetut kieliparametrit. Suorita `npm audit --audit-level=low` tarkistaaksesi
tunnetut haavoittuvuudet sekä suorituksen aikaisista että kehityksen riippuvuuksista.

### Mukauta asetuksia

Katso [Viten asetusten määrityksen ohje](https://vite.dev/config/).

Kiitokset: Kiitos tämän tietovisasovelluksen alkuperäisen version tekijöille: https://github.com/arpan45/simple-quiz-vue

## Käyttöönotto Azuressa

Tässä on vaiheittainen opas alkuun pääsemiseksi:

1. Haarauta GitHub-tietovarasto
Varmista, että staattisen verkkosovelluksesi koodi on GitHub-tietovarastossasi. Haarauta tämä tietovarasto.

2. Luo Azure Static Web App
- Luo [Azure-tili](http://azure.microsoft.com)
- Siirry [Azure-portaaliin](https://portal.azure.com) 
- Valitse ”Luo resurssi” ja etsi ”Static Web App”.
- Valitse ”Luo”.

3. Määritä Static Web App
- Perustiedot: Tilaus: Valitse Azure-tilauksesi.
- Resurssiryhmä: Luo uusi resurssiryhmä tai käytä olemassa olevaa.
- Nimi: Anna staattiselle verkkosovelluksellesi nimi.
- Alue: Valitse käyttäjiäsi lähinnä oleva alue.

- #### Käyttöönoton tiedot:
- Lähde: Valitse ”GitHub”.
- GitHub-tili: Valtuuta Azure käyttämään GitHub-tiliäsi.
- Organisaatio: Valitse GitHub-organisaatiosi.
- Tietovarasto: Valitse tietovarasto, joka sisältää staattisen verkkosovelluksesi.
- Haara: Valitse haara, josta haluat ottaa sovelluksen käyttöön.

- #### Koontiversion tiedot:
- Koontiasetukset: Valitse sovelluksesi käyttämä kehys (esim. React, Angular, Vue jne.).
- Sovelluksen sijainti: Määritä sovelluskoodisi sisältävä kansio (esim. / jos se on juurihakemistossa).
- API:n sijainti: Jos sinulla on API, määritä sen sijainti (valinnainen).
- Tulosteen sijainti: Määritä kansio, johon koontiversion tuloste luodaan (esim. build tai dist).

4. Tarkista ja luo
Tarkista asetuksesi ja valitse ”Luo”. Azure määrittää tarvittavat resurssit ja luo GitHub Actions -työnkulun tietovarastoosi.

5. GitHub Actions -työnkulku
Azure luo automaattisesti GitHub Actions -työnkulkutiedoston tietovarastoosi (.github/workflows/azure-static-web-apps-<name>.yml). Tämä työnkulku hoitaa koontiversion luomisen ja käyttöönoton.

6. Seuraa käyttöönottoa
Siirry GitHub-tietovarastosi ”Actions”-välilehdelle.
Sinun pitäisi nähdä käynnissä oleva työnkulku. Tämä työnkulku luo staattisen verkkosovelluksesi koontiversion ja ottaa sen käyttöön Azuressa.
Kun työnkulku on suoritettu, sovelluksesi on käytettävissä annetussa Azure-URL-osoitteessa.

### Esimerkki työnkulkutiedostosta

Tässä on esimerkki siitä, miltä GitHub Actions -työnkulkutiedosto voi näyttää:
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