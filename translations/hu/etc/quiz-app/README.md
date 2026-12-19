# Kvízek

Ezek a kvízek az AI-tanterv előadásai előtti és utáni kvízei itt: https://aka.ms/ai-beginners

## Lefordított kvízkészlet hozzáadása

Kvízfordítás hozzáadásához hozz létre a `assets/translations` mappákban található kvízekkel megegyező struktúrákat. Az eredeti kvízek itt találhatók: `assets/translations/en`. A kvízek leckénként több csoportba vannak rendezve. Ügyelj arra, hogy a számozás a megfelelő kvízszakaszhoz igazodjon. Ebben a tantervben 48 kvíz található: mind a 24 leckéhez egy-egy előadás előtti és utáni kvíz.

A fordítások szerkesztése után szerkeszd a fordítási mappában található index.js fájlt, és importáld az összes fájlt a `en`.

Szerkeszd a `index.js` fájlt a(z) `assets/translations` mappában az új lefordított fájlok importálásához.

Ezután szerkeszd az `App.vue` ebben az alkalmazásban található legördülő listát a nyelved hozzáadásához. A honosított rövidítés egyezzen meg a nyelved mappájának nevével.

Végül szerkeszd a lefordított leckékben található összes kvízhivatkozást, ha vannak ilyenek, hogy lokalizációs lekérdezési paraméterként tartalmazzák ezt: `?loc=fr` például.

## A projekt beállítása

Használd a Node.js 24 LTS-verzióját. Az alkalmazás Vue 3-at és Vite-ot használ. A kvíz szövege a
meglévő fordítási fájlokban marad; ezek kiválasztásához nincs szükség a Vue I18n-re.

```
npm ci
```

### Fordítás és automatikus újratöltés fejlesztéshez

```
npm run serve
```

### Fordítás és tömörítés éles használatra

```
npm run build
```

### Kód ellenőrzése

```
npm run lint
```

Az elérhető javítások alkalmazásához futtasd ezt: `npm run lint -- --fix`.

### Az éles alkalmazás tesztelése

```
npx playwright install chromium
npm run build
npm test
```

A böngészőtesztek a kvíznavigációt, a pontozást, a nyelvválasztást és a
nem támogatott nyelvi paramétereket fedik le. Futtasd ezt: `npm audit --audit-level=low` az ellenőrzéshez
az ismert biztonsági réseket mind a futásidejű, mind a fejlesztési függőségekben.

### Konfiguráció testreszabása

Lásd a [Vite konfigurációs útmutatóját](https://vite.dev/config/).

Köszönetnyilvánítás: köszönjük a kvízalkalmazás eredeti változatának készítőinek: https://github.com/arpan45/simple-quiz-vue

## Üzembe helyezés az Azure-ban

Íme egy lépésről lépésre követhető útmutató a kezdéshez:

1. Forkold a GitHub-repozitóriumot
Győződj meg róla, hogy a statikus webalkalmazás kódja a GitHub-repozitóriumodban van. Forkold ezt a repozitóriumot.

2. Azure Static Web App létrehozása
- Hozz létre egy [Azure-fiókot](http://azure.microsoft.com)
- Lépj az [Azure Portalra](https://portal.azure.com) 
- Kattints az „Erőforrás létrehozása” lehetőségre, majd keress rá a „Static Web App” kifejezésre.
- Kattints a „Létrehozás” gombra.

3. A Static Web App konfigurálása
- Alapadatok: Előfizetés: Válaszd ki az Azure-előfizetésedet.
- Erőforráscsoport: Hozz létre egy új erőforráscsoportot, vagy használj egy meglévőt.
- Név: Adj nevet a statikus webalkalmazásodnak.
- Régió: Válaszd a felhasználóidhoz legközelebbi régiót.

- #### Üzembe helyezés részletei:
- Forrás: Válaszd a „GitHub” lehetőséget.
- GitHub-fiók: Engedélyezd az Azure számára a GitHub-fiókodhoz való hozzáférést.
- Szervezet: Válaszd ki a GitHub-szervezetedet.
- Repository: Válaszd ki a statikus webalkalmazást tartalmazó repozitóriumot.
- Ág: Válaszd ki azt az ágat, amelyből üzembe szeretnéd helyezni az alkalmazást.

- #### Build részletei:
- Build-előbeállítások: Válaszd ki, hogy milyen keretrendszerrel készült az alkalmazásod (például React, Angular, Vue stb.).
- Alkalmazás helye: Add meg az alkalmazás kódját tartalmazó mappát (például / ha a gyökérmappában van).
- API helye: Ha van API-d, add meg annak helyét (nem kötelező).
- Kimeneti hely: Add meg azt a mappát, amelyben a build kimenete létrejön (például build vagy dist).

4. Áttekintés és létrehozás
Ellenőrizd a beállításokat, majd kattints a „Létrehozás” gombra. Az Azure létrehozza a szükséges erőforrásokat, valamint egy GitHub Actions-munkafolyamatot a repozitóriumodban.

5. GitHub Actions-munkafolyamat
Az Azure automatikusan létrehoz egy GitHub Actions-munkafolyamatfájlt a repozitóriumodban (.github/workflows/azure-static-web-apps-<name>.yml). Ez a munkafolyamat kezeli majd a buildelési és üzembe helyezési folyamatot.

6. Az üzembe helyezés nyomon követése
Lépj a GitHub-repozitóriumod „Actions” lapjára.
Látnod kell egy futó munkafolyamatot. Ez a munkafolyamat buildeli és üzembe helyezi a statikus webalkalmazásodat az Azure-ban.
A munkafolyamat befejeződése után az alkalmazásod elérhető lesz a megadott Azure-URL-en.

### Példa munkafolyamatfájl

Íme egy példa arra, hogyan nézhet ki a GitHub Actions-munkafolyamatfájl:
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

### További források
- [Az Azure Static Web Apps dokumentációja](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [A GitHub Actions dokumentációja](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->