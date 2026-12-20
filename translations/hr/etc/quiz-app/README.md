# Kvizovi

Ovi su kvizovi kvizovi prije i nakon predavanja za kurikulum umjetne inteligencije na https://aka.ms/ai-beginners

## Dodavanje prevedenog skupa kvizova

Dodajte prijevod kvizova tako da izradite odgovarajuće strukture kvizova u mapama `assets/translations` mape. Kanonski kvizovi nalaze se u `assets/translations/en`. Kvizovi su podijeljeni u nekoliko skupina prema lekcijama. Pazite da numeracija odgovara odgovarajućem odjeljku kvizova. U ovom kurikulumu ima 48 kvizova: kviz prije predavanja i kviz nakon predavanja za svaku od 24 lekcije.

Nakon uređivanja prijevoda uredite datoteku index.js u mapi prijevoda kako biste uvezli sve datoteke prema konvencijama u `en`.

Uredite datoteku `index.js` u `assets/translations` kako biste uvezli nove prevedene datoteke.

Zatim uredite padajući izbornik u `App.vue` u ovoj aplikaciji da biste dodali svoj jezik. Uskladite lokaliziranu kraticu s nazivom mape za svoj jezik.

Naposljetku uredite sve poveznice na kvizove u prevedenim lekcijama, ako postoje, tako da uključuju ovu lokalizaciju kao parametar upita: `?loc=fr` na primjer.

## Postavljanje projekta

Upotrijebite Node.js 24 LTS. Aplikacija koristi Vue 3 i Vite. Tekstovi kvizova nalaze se u
postojećim datotekama prijevoda; za odabir tih datoteka nije potreban Vue I18n.

```
npm ci
```

### Kompilira i ponovno učitava tijekom razvoja

```
npm run serve
```

### Kompilira i minimizira za produkciju

```
npm run build
```

### Provjerava kod

```
npm run lint
```

Da biste primijenili dostupne ispravke, pokrenite `npm run lint -- --fix`.

### Testira produkcijsku aplikaciju

```
npx playwright install chromium
npm run build
npm test
```

Testovi u pregledniku obuhvaćaju navigaciju kvizovima, bodovanje, odabir jezika i
nepodržane parametre jezika. Pokrenite `npm audit --audit-level=low` da biste provjerili
poznate ranjivosti u ovisnostima za vrijeme izvođenja i ovisnostima za razvoj.

### Prilagodba konfiguracije

Pogledajte [referentni vodič za konfiguraciju Vitea](https://vite.dev/config/).

Zahvale: hvala autorima izvorne verzije ove aplikacije za kvizove: https://github.com/arpan45/simple-quiz-vue

## Implementacija na Azureu

Evo vodiča korak po korak koji će vam pomoći da započnete:

1. Izradite fork GitHub repozitorija
Provjerite je li kod vaše statične web-aplikacije u GitHub repozitoriju. Izradite fork ovog repozitorija.

2. Izradite Azure Static Web App
- Izradite i [Azure račun](http://azure.microsoft.com)
- Idite na [portal Azure](https://portal.azure.com) 
- Kliknite „Create a resource” i potražite „Static Web App”.
- Kliknite „Create”.

3. Konfigurirajte Static Web App
- Osnovno: Pretplata: odaberite svoju pretplatu za Azure.
- Grupa resursa: izradite novu grupu resursa ili upotrijebite postojeću.
- Naziv: navedite naziv svoje statične web-aplikacije.
- Regija: odaberite regiju najbližu svojim korisnicima.

- #### Pojedinosti implementacije:
- Izvor: odaberite „GitHub”.
- GitHub račun: autorizirajte Azure za pristup svojem GitHub računu.
- Organizacija: odaberite svoju GitHub organizaciju.
- Repozitorij: odaberite repozitorij koji sadrži vašu statičnu web-aplikaciju.
- Grana: odaberite granu iz koje želite implementirati aplikaciju.

- #### Pojedinosti o izgradnji:
- Unaprijed postavljene konfiguracije izgradnje: odaberite okvir s kojim je izrađena vaša aplikacija (npr. React, Angular, Vue itd.).
- Lokacija aplikacije: navedite mapu koja sadrži kod vaše aplikacije (npr. / ako se nalazi u korijenskoj mapi).
- Lokacija API-ja: ako imate API, navedite njegovu lokaciju (neobavezno).
- Lokacija izlaza: navedite mapu u koju se generira izlaz izgradnje (npr. build ili dist).

4. Pregled i izrada
Pregledajte postavke i kliknite „Create”. Azure će postaviti potrebne resurse i izraditi tijek rada GitHub Actions u vašem repozitoriju.

5. Tijek rada GitHub Actions
Azure će automatski izraditi datoteku tijeka rada GitHub Actions u vašem repozitoriju (.github/workflows/azure-static-web-apps-<name>.yml). Taj će tijek rada upravljati postupkom izgradnje i implementacije.

6. Praćenje implementacije
Otvorite karticu „Actions” u svojem GitHub repozitoriju.
Trebali biste vidjeti tijek rada koji je u tijeku. Taj će tijek rada izgraditi i implementirati vašu statičnu web-aplikaciju na Azure.
Kada tijek rada završi, vaša će aplikacija biti dostupna na navedenom Azure URL-u.

### Primjer datoteke tijeka rada

Evo primjera kako bi datoteka tijeka rada GitHub Actions mogla izgledati:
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

### Dodatni resursi
- [Dokumentacija za Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentacija za GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Napomena**:
Ovaj dokument je preveden korištenjem AI prevoditeljskog servisa [Co-op Translator](https://github.com/Azure/co-op-translator). Iako težimo točnosti, imajte na umu da automatski prijevodi mogu sadržavati greške ili netočnosti. Izvorni dokument na izvornom jeziku treba smatrati autoritativnim izvorom. Za važne informacije preporuča se profesionalni ljudski prijevod. Nismo odgovorni za bilo kakva nesporazumevanja ili pogrešne interpretacije koje proizlaze iz korištenja ovog prijevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->