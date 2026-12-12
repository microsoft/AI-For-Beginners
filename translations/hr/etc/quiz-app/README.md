# Kvizovi

Ovi kvizovi služe kao kvizovi prije i nakon predavanja za kurikulum umjetne inteligencije na https://aka.ms/ai-beginners

## Dodavanje prevedenog skupa kvizova

Dodajte prijevod kviza stvaranjem odgovarajućih struktura kviza u `assets/translations` mapama. Kanonski kvizovi nalaze se u `assets/translations/en`. Kvizovi su podijeljeni u nekoliko skupina prema lekcijama. Pazite da numeriranje odgovara odgovarajućem odjeljku kviza. U ovom kurikulumu ukupno su 40 kvizova, a brojanje počinje od 0.

Nakon uređivanja prijevoda uredite datoteku index.js u mapi prijevoda kako biste uvezli sve datoteke prema konvencijama u `en`.

Uredite datoteku `index.js` u `assets/translations` kako biste uvezli nove prevedene datoteke.

Zatim uredite padajući izbornik u `App.vue` u ovoj aplikaciji da biste dodali svoj jezik. Lokalizirana kratica mora odgovarati nazivu mape za vaš jezik.

Naposljetku, uredite sve poveznice na kvizove u prevedenim lekcijama, ako postoje, tako da kao parametar upita uključuju ovu lokalizaciju: `?loc=fr` na primjer.

## Postavljanje projekta

Upotrijebite Node.js 24 LTS. Aplikacija koristi Vue 3 i Vite. Tekst kvizova ostaje u
postojećim datotekama prijevoda; za odabir tih datoteka nije potreban Vue I18n.

```
npm ci
```

### Kompilira i ponovno učitava promjene uživo za razvoj

```
npm run serve
```

### Kompilira i minimizira za produkciju

```
npm run build
```

### Provjerava kôd

```
npm run lint
```

Da biste primijenili dostupne popravke, pokrenite `npm run lint -- --fix`.

### Testira produkcijsku aplikaciju

```
npx playwright install chromium
npm run build
npm test
```

Testovi u pregledniku obuhvaćaju navigaciju kvizovima, bodovanje, odabir jezika i
nepodržane parametre jezika. Pokrenite `npm audit --audit-level=low` kako biste provjerili
ima li poznatih ranjivosti u ovisnostima aplikacije i razvojnim ovisnostima.

### Prilagodba konfiguracije

Pogledajte [referencu za konfiguraciju Vitea](https://vite.dev/config/).

Zahvale: Hvala izvornim autorima ove aplikacije za kvizove: https://github.com/arpan45/simple-quiz-vue

## Implementacija na Azureu

Evo vodiča korak po korak koji će vam pomoći da započnete:

1. Izradite fork GitHubova repozitorija
Provjerite nalazi li se kôd vaše statične web-aplikacije u vašem GitHubovu repozitoriju. Izradite fork ovog repozitorija.

2. Izradite Azure Static Web App
- Izradite [Azure račun](http://azure.microsoft.com)
- Idite na [portal Azure](https://portal.azure.com) 
- Kliknite „Create a resource” i potražite „Static Web App”.
- Kliknite „Create”.

3. Konfigurirajte Static Web App
- Osnove: Pretplata: Odaberite svoju pretplatu na Azure.
- Grupa resursa: Izradite novu grupu resursa ili upotrijebite postojeću.
- Naziv: Unesite naziv svoje statične web-aplikacije.
- Regija: Odaberite regiju koja je najbliža vašim korisnicima.

- #### Pojedinosti o implementaciji:
- Izvor: Odaberite „GitHub”.
- GitHub račun: Ovlastite Azure za pristup vašem GitHub računu.
- Organizacija: Odaberite svoju GitHubovu organizaciju.
- Repozitorij: Odaberite repozitorij koji sadrži vašu statičnu web-aplikaciju.
- Grana: Odaberite granu iz koje želite izvršiti implementaciju.

- #### Pojedinosti o izgradnji:
- Unaprijed postavljene konfiguracije izgradnje: Odaberite okvir na kojem je izrađena vaša aplikacija (npr. React, Angular, Vue itd.).
- Lokacija aplikacije: Navedite mapu koja sadrži kôd vaše aplikacije (npr. / ako se nalazi u korijenskoj mapi).
- Lokacija API-ja: Ako imate API, navedite njegovu lokaciju (neobavezno).
- Lokacija izlazne mape: Navedite mapu u koju se generira izlazna datoteka izgradnje (npr. build ili dist).

4. Pregled i izrada
Pregledajte postavke i kliknite „Create”. Azure će postaviti potrebne resurse i izraditi tijek rada GitHub Actions u vašem repozitoriju.

5. Tijek rada GitHub Actions
Azure će automatski izraditi datoteku tijeka rada GitHub Actions u vašem repozitoriju (.github/workflows/azure-static-web-apps-<name>.yml). Taj će tijek rada upravljati postupkom izgradnje i implementacije.

6. Praćenje implementacije
Otvorite karticu „Actions” u svom GitHubovu repozitoriju.
Trebali biste vidjeti pokrenut tijek rada. Taj će tijek rada izgraditi i implementirati vašu statičnu web-aplikaciju na Azureu.
Kada se tijek rada dovrši, vaša će aplikacija biti dostupna na navedenom URL-u Azurea.

### Primjer datoteke tijeka rada

Evo primjera kako bi mogla izgledati datoteka tijeka rada GitHub Actions:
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