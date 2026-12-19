# Kvízy

Tyto kvízy jsou kvízy před přednáškou a po přednášce pro kurikulum AI na https://aka.ms/ai-beginners

## Přidání přeložené sady kvízů

Překlad kvízů přidáte vytvořením odpovídajících struktur kvízů ve `assets/translations` složkách. Původní kvízy jsou v `assets/translations/en`. Kvízy jsou rozděleny do několika skupin podle lekcí. Číslování slaďte s příslušnou částí kvízu. V tomto kurikulu je 48 kvízů: kvíz před přednáškou a kvíz po přednášce pro každou z 24 lekcí.

Po úpravě překladů upravte soubor index.js ve složce s překlady a importujte všechny soubory podle konvencí uvedených v `en`.

Upravte soubor `index.js` ve složce `assets/translations` a importujte nové přeložené soubory.

Poté upravte rozevírací seznam v `App.vue` této aplikaci a přidejte svůj jazyk. Lokalizovanou zkratku slaďte s názvem složky pro váš jazyk.

Nakonec upravte všechny odkazy na kvízy v přeložených lekcích, pokud tam jsou, a přidejte jako parametr dotazu tuto lokalizaci: `?loc=fr` například.

## Nastavení projektu

Použijte Node.js 24 LTS. Aplikace používá Vue 3 a Vite. Text kvízů zůstává v
stávajících souborech překladů; k výběru těchto souborů není potřeba Vue I18n.

```
npm ci
```

### Sestaví aplikaci a zapne automatické načítání změn pro vývoj

```
npm run serve
```

### Sestaví a minifikuje aplikaci pro produkční prostředí

```
npm run build
```

### Kontroluje kód

```
npm run lint
```

Chcete-li použít dostupné opravy, spusťte `npm run lint -- --fix`.

### Testuje produkční aplikaci

```
npx playwright install chromium
npm run build
npm test
```

Testy v prohlížeči pokrývají navigaci v kvízech, bodování, výběr jazyka a
nepodporované parametry jazyka. Spuštěním `npm audit --audit-level=low` zkontrolujete
známá zranitelnost v běhových i vývojových závislostech.

### Přizpůsobení konfigurace

Viz [referenční příručka konfigurace Vite](https://vite.dev/config/).

Poděkování: Děkujeme autorům původní verze této aplikace s kvízy: https://github.com/arpan45/simple-quiz-vue

## Nasazení do Azure

Tento podrobný návod vám pomůže začít:

1. Vytvořte fork repozitáře na GitHubu
Ujistěte se, že je kód vaší statické webové aplikace v repozitáři na GitHubu. Vytvořte fork tohoto repozitáře.

2. Vytvoření statické webové aplikace Azure
- Vytvořte si [účet Azure](http://azure.microsoft.com)
- Přejděte na [portál Azure](https://portal.azure.com) 
- Klikněte na „Vytvořit prostředek“ a vyhledejte „Statická webová aplikace“.
- Klikněte na „Vytvořit“.

3. Konfigurace statické webové aplikace
- Základy: Předplatné: Vyberte své předplatné Azure.
- Skupina prostředků: Vytvořte novou skupinu prostředků nebo použijte existující.
- Název: Zadejte název své statické webové aplikace.
- Oblast: Vyberte oblast, která je nejblíže vašim uživatelům.

- #### Podrobnosti o nasazení:
- Zdroj: Vyberte „GitHub“.
- Účet GitHub: Povolte Azure přístup ke svému účtu GitHub.
- Organizace: Vyberte svou organizaci na GitHubu.
- Repozitář: Vyberte repozitář obsahující vaši statickou webovou aplikaci.
- Větev: Vyberte větev, ze které chcete nasazovat.

- #### Podrobnosti o sestavení:
- Předvolby sestavení: Vyberte framework, ve kterém je aplikace vytvořena (např. React, Angular, Vue atd.).
- Umístění aplikace: Zadejte složku obsahující kód aplikace (např. / pokud je v kořenové složce).
- Umístění rozhraní API: Pokud máte rozhraní API, zadejte jeho umístění (volitelné).
- Umístění výstupu: Zadejte složku, do které se ukládá výstup sestavení (např. build nebo dist).

4. Kontrola a vytvoření
Zkontrolujte nastavení a klikněte na „Vytvořit“. Azure nastaví potřebné prostředky a ve vašem repozitáři vytvoří pracovní postup GitHub Actions.

5. Pracovní postup GitHub Actions
Azure ve vašem repozitáři automaticky vytvoří soubor pracovního postupu GitHub Actions (.github/workflows/azure-static-web-apps-<name>.yml). Tento pracovní postup zajistí sestavení a nasazení.

6. Sledování nasazení
Přejděte na kartu „Actions“ ve svém repozitáři GitHub.
Měli byste vidět spuštěný pracovní postup. Ten sestaví a nasadí vaši statickou webovou aplikaci do Azure.
Po dokončení pracovního postupu bude vaše aplikace dostupná na uvedené adrese URL Azure.

### Ukázkový soubor pracovního postupu

Takto může vypadat soubor pracovního postupu GitHub Actions:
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

### Další zdroje
- [Dokumentace ke statickým webovým aplikacím Azure](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentace ke GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->