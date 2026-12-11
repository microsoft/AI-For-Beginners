# Kvízy

Tyto kvízy jsou kvízy před přednáškou a po ní pro kurikulum AI na https://aka.ms/ai-beginners

## Přidání přeložené sady kvízů

Přidejte překlad kvízu vytvořením odpovídajících struktur kvízů ve `assets/translations` složkách. Kanonické kvízy jsou v `assets/translations/en`. Kvízy jsou rozděleny do několika skupin podle lekcí. Dbejte na správné přiřazení číslování k příslušné části kvízu. V tomto kurikulu je celkem 40 kvízů, počítání začíná od 0.

Po úpravě překladů upravte soubor index.js ve složce s překlady a importujte všechny soubory podle konvencí uvedených v `en`.

Upravte soubor `index.js` v `assets/translations` a importujte nové přeložené soubory.

Poté upravte rozevírací nabídku v `App.vue` této aplikaci a přidejte svůj jazyk. Lokalizovanou zkratku slaďte s názvem složky pro svůj jazyk.

Nakonec upravte všechny odkazy na kvízy v přeložených lekcích, pokud nějaké jsou, a přidejte do nich jako parametr dotazu tuto lokalizaci: `?loc=fr` například.

## Nastavení projektu

Použijte Node.js 24 LTS. Aplikace využívá Vue 3 a Vite. Texty kvízů jsou uloženy v
stávajících překladových souborech; k výběru těchto souborů není potřeba Vue I18n.

```
npm ci
```

### Zkompiluje a znovu načte změny za běhu při vývoji

```
npm run serve
```

### Zkompiluje a minifikuje pro produkční nasazení

```
npm run build
```

### Kontroluje kód

```
npm run lint
```

Chcete-li použít dostupné opravy, spusťte `npm run lint -- --fix`.

### Otestuje produkční aplikaci

```
npx playwright install chromium
npm run build
npm test
```

Testy v prohlížeči pokrývají navigaci v kvízu, bodování, výběr jazyka a
nepodporované jazykové parametry. Spusťte `npm audit --audit-level=low` a zkontrolujte
známé zranitelnosti v závislostech za běhu i při vývoji.

### Přizpůsobení konfigurace

Viz [referenční příručka konfigurace Vite](https://vite.dev/config/).

Poděkování: Děkujeme původním autorům této aplikace s kvízy: https://github.com/arpan45/simple-quiz-vue

## Nasazení do Azure

Zde je podrobný návod, který vám pomůže začít:

1. Vytvořte fork repozitáře GitHub
Ujistěte se, že je kód vaší statické webové aplikace v repozitáři GitHub. Vytvořte fork tohoto repozitáře.

2. Vytvořte statickou webovou aplikaci Azure
- Vytvořte si [účet Azure](http://azure.microsoft.com)
- Přejděte na [portál Azure](https://portal.azure.com) 
- Klikněte na „Vytvořit prostředek“ a vyhledejte „Static Web App“.
- Klikněte na „Vytvořit“.

3. Nakonfigurujte statickou webovou aplikaci
- Základy: Předplatné: Vyberte své předplatné Azure.
- Skupina prostředků: Vytvořte novou skupinu prostředků nebo použijte existující.
- Název: Zadejte název své statické webové aplikace.
- Oblast: Vyberte oblast nejbližší svým uživatelům.

- #### Podrobnosti nasazení:
- Zdroj: Vyberte „GitHub“.
- Účet GitHub: Povolte Azure přístup ke svému účtu GitHub.
- Organizace: Vyberte svou organizaci GitHub.
- Repozitář: Vyberte repozitář obsahující vaši statickou webovou aplikaci.
- Větev: Vyberte větev, ze které chcete nasazovat.

- #### Podrobnosti sestavení:
- Předvolby sestavení: Vyberte framework, ve kterém je vaše aplikace vytvořena (např. React, Angular, Vue atd.).
- Umístění aplikace: Zadejte složku obsahující kód aplikace (např. / pokud je v kořenové složce).
- Umístění API: Pokud máte API, zadejte jeho umístění (volitelné).
- Umístění výstupu: Zadejte složku, do které se generuje výstup sestavení (např. build nebo dist).

4. Zkontrolujte a vytvořte
Zkontrolujte svá nastavení a klikněte na „Vytvořit“. Azure nastaví potřebné prostředky a vytvoří v repozitáři pracovní postup GitHub Actions.

5. Pracovní postup GitHub Actions
Azure automaticky vytvoří v repozitáři soubor pracovního postupu GitHub Actions (.github/workflows/azure-static-web-apps-<name>.yml). Tento pracovní postup se postará o sestavení a nasazení.

6. Sledujte průběh nasazení
Přejděte na kartu „Actions“ ve svém repozitáři GitHub.
Měli byste vidět spuštěný pracovní postup. Ten sestaví a nasadí vaši statickou webovou aplikaci do Azure.
Po dokončení pracovního postupu bude vaše aplikace dostupná na zadané adrese URL Azure.

### Ukázkový soubor pracovního postupu

Zde je příklad toho, jak by mohl vypadat soubor pracovního postupu GitHub Actions:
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
- [Dokumentace ke službě Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentace ke GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->