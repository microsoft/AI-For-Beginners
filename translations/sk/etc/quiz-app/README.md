# Kvízy

Tieto kvízy sú kvízy pred prednáškou a po nej v učebných osnovách AI na https://aka.ms/ai-beginners

## Pridanie preloženého súboru kvízov

Preklad kvízu pridáte vytvorením zodpovedajúcich štruktúr kvízov v `assets/translations` priečinkoch. Kanonické kvízy sa nachádzajú v `assets/translations/en`. Kvízy sú rozdelené do niekoľkých skupín podľa lekcií. Dbajte na to, aby číslovanie zodpovedalo správnej časti kvízu. V týchto učebných osnovách je 48 kvízov: kvíz pred prednáškou a kvíz po prednáške pre každú z 24 lekcií.

Po úprave prekladov upravte súbor index.js v priečinku prekladov a importujte všetky súbory podľa konvencií uvedených v `en`.

Upravte súbor `index.js` v súbore `assets/translations` a importujte nové preložené súbory.

Potom upravte rozbaľovaciu ponuku v `App.vue` tejto aplikácii a pridajte svoj jazyk. Lokalizovaná skratka musí zodpovedať názvu priečinka vášho jazyka.

Nakoniec upravte všetky odkazy na kvízy v preložených lekciách, ak sa tam nachádzajú, aby ako parameter dopytu obsahovali toto lokalizačné označenie: `?loc=fr` napríklad.

## Nastavenie projektu

Používajte Node.js 24 LTS. Aplikácia využíva Vue 3 a Vite. Texty kvízov zostávajú v
existujúcich prekladových súboroch; na výber týchto súborov nie je potrebný Vue I18n.

```
npm ci
```

### Kompiluje a automaticky znovu načítava zmeny počas vývoja

```
npm run serve
```

### Kompiluje a minimalizuje pre produkčné prostredie

```
npm run build
```

### Kontroluje kód

```
npm run lint
```

Ak chcete použiť dostupné opravy, spustite `npm run lint -- --fix`.

### Testuje produkčnú aplikáciu

```
npx playwright install chromium
npm run build
npm test
```

Testy v prehliadači pokrývajú navigáciu v kvíze, bodovanie, výber jazyka a
nepodporované parametre jazyka. Spustite `npm audit --audit-level=low` a skontrolujte
známe zraniteľnosti v závislostiach pre beh aj vývoj.

### Prispôsobenie konfigurácie

Pozrite si [referenčnú príručku ku konfigurácii Vite](https://vite.dev/config/).

Poďakovanie: Ďakujeme autorom pôvodnej verzie tejto kvízovej aplikácie: https://github.com/arpan45/simple-quiz-vue

## Nasadenie do Azure

Tu je podrobný návod, ktorý vám pomôže začať:

1. Vytvorte fork úložiska GitHub
Uistite sa, že kód statickej webovej aplikácie máte vo svojom úložisku GitHub. Vytvorte fork tohto úložiska.

2. Vytvorte statickú webovú aplikáciu Azure
- Vytvorte si [konto Azure](http://azure.microsoft.com)
- Prejdite na [portál Azure](https://portal.azure.com) 
- Kliknite na položku „Vytvoriť prostriedok“ a vyhľadajte „Static Web App“.
- Kliknite na „Vytvoriť“.

3. Nakonfigurujte statickú webovú aplikáciu
- Základy: Predplatné: Vyberte svoje predplatné Azure.
- Skupina prostriedkov: Vytvorte novú skupinu prostriedkov alebo použite existujúcu.
- Názov: Zadajte názov svojej statickej webovej aplikácie.
- Oblasť: Vyberte oblasť, ktorá je najbližšie k vašim používateľom.

- #### Podrobnosti o nasadení:
- Zdroj: Vyberte „GitHub“.
- Konto GitHub: Povoľte Azure prístup k svojmu kontu GitHub.
- Organizácia: Vyberte svoju organizáciu GitHub.
- Úložisko: Vyberte úložisko obsahujúce vašu statickú webovú aplikáciu.
- Vetva: Vyberte vetvu, z ktorej chcete nasadzovať.

- #### Podrobnosti zostavenia:
- Predvoľby zostavenia: Vyberte framework, v ktorom je vaša aplikácia vytvorená (napr. React, Angular, Vue atď.).
- Umiestnenie aplikácie: Zadajte priečinok obsahujúci kód aplikácie (napr. / ak sa nachádza v koreňovom priečinku).
- Umiestnenie API: Ak máte API, zadajte jeho umiestnenie (voliteľné).
- Umiestnenie výstupu: Zadajte priečinok, do ktorého sa generuje výstup zostavenia (napr. build alebo dist).

4. Skontrolujte a vytvorte
Skontrolujte nastavenia a kliknite na „Vytvoriť“. Azure nastaví potrebné prostriedky a vytvorí vo vašom úložisku pracovný postup GitHub Actions.

5. Pracovný postup GitHub Actions
Azure automaticky vytvorí vo vašom úložisku súbor pracovného postupu GitHub Actions (.github/workflows/azure-static-web-apps-<name>.yml). Tento pracovný postup zabezpečí zostavenie a nasadenie.

6. Monitorovanie nasadenia
Prejdite na kartu „Actions“ vo svojom úložisku GitHub.
Mali by ste vidieť spustený pracovný postup. Zostaví a nasadí vašu statickú webovú aplikáciu do Azure.
Po dokončení pracovného postupu bude vaša aplikácia dostupná na zadanej URL adrese Azure.

### Ukážkový súbor pracovného postupu

Tu je príklad toho, ako môže vyzerať súbor pracovného postupu GitHub Actions:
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

### Ďalšie zdroje
- [Dokumentácia k Azure Static Web Apps](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [Dokumentácia k GitHub Actions](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->