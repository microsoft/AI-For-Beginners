# Kvízy

Tieto kvízy sú kvízy pred prednáškou a po nej pre učebné osnovy AI na https://aka.ms/ai-beginners

## Pridanie preloženej sady kvízov

Preložte kvízy vytvorením zodpovedajúcich štruktúr kvízov v `assets/translations` priečinkoch. Pôvodné kvízy sa nachádzajú v `assets/translations/en`. Kvízy sú rozdelené do niekoľkých skupín podľa lekcií. Dbajte na to, aby číslovanie zodpovedalo správnej časti kvízov. V týchto učebných osnovách je celkovo 40 kvízov a číslovanie sa začína od 0.

Po úprave prekladov upravte súbor index.js v priečinku s prekladmi a importujte doň všetky súbory podľa konvencií uvedených v `en`.

Upravte súbor `index.js` v priečinku `assets/translations` a importujte nové preložené súbory.

Potom upravte rozbaľovaciu ponuku v `App.vue` v tejto aplikácii a pridajte svoj jazyk. Lokalizovanú skratku zosúlaďte s názvom priečinka pre svoj jazyk.

Nakoniec upravte všetky odkazy na kvízy v preložených lekciách, ak sa v nich nachádzajú, a pridajte do nich túto lokalizáciu ako parameter dopytu: `?loc=fr` napríklad.

## Nastavenie projektu

Používajte Node.js 24 LTS. Aplikácia využíva Vue 3 a Vite. Texty kvízov zostávajú v
existujúcich súboroch prekladov; na výber týchto súborov nie je potrebný Vue I18n.

```
npm ci
```

### Zostaví aplikáciu a pri vývoji automaticky obnovuje zmeny

```
npm run serve
```

### Zostaví a minimalizuje aplikáciu na produkčné nasadenie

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

Testy v prehliadači pokrývajú navigáciu v kvízoch, bodovanie, výber jazyka a
parametre nepodporovaných jazykov. Spustite `npm audit --audit-level=low` a skontrolujte
obe závislosti, runtime aj vývojové, či neobsahujú známe zraniteľnosti.

### Prispôsobenie konfigurácie

Pozrite si [referenčnú príručku ku konfigurácii Vite](https://vite.dev/config/).

Poďakovanie: Ďakujeme pôvodnej verzii tejto aplikácie s kvízmi: https://github.com/arpan45/simple-quiz-vue

## Nasadenie do Azure

Tu je podrobný návod, ktorý vám pomôže začať:

1. Vytvorte si forknutú kópiu repozitára GitHub
Skontrolujte, či sa kód vašej statickej webovej aplikácie nachádza v repozitári GitHub. Vytvorte fork tohto repozitára.

2. Vytvorenie statickej webovej aplikácie Azure
- Vytvorte si [konto Azure](http://azure.microsoft.com)
- Prejdite na [portál Azure](https://portal.azure.com) 
- Kliknite na „Vytvoriť prostriedok“ a vyhľadajte „Static Web App“.
- Kliknite na „Vytvoriť“.

3. Konfigurácia statickej webovej aplikácie
- Základy: Predplatné: Vyberte svoje predplatné Azure.
- Skupina prostriedkov: Vytvorte novú skupinu prostriedkov alebo použite existujúcu.
- Názov: Zadajte názov svojej statickej webovej aplikácie.
- Oblasť: Vyberte oblasť, ktorá je najbližšie k vašim používateľom.

- #### Podrobnosti nasadenia:
- Zdroj: Vyberte „GitHub“.
- Konto GitHub: Povoľte Azure prístup k svojmu kontu GitHub.
- Organizácia: Vyberte svoju organizáciu GitHub.
- Repozitár: Vyberte repozitár obsahujúci vašu statickú webovú aplikáciu.
- Vetva: Vyberte vetvu, z ktorej chcete nasadzovať.

- #### Podrobnosti zostavenia:
- Predvoľby zostavenia: Vyberte framework, pomocou ktorého je vaša aplikácia vytvorená (napr. React, Angular, Vue atď.).
- Umiestnenie aplikácie: Zadajte priečinok obsahujúci kód aplikácie (napr. / ak sa nachádza v koreňovom priečinku).
- Umiestnenie rozhrania API: Ak máte rozhranie API, zadajte jeho umiestnenie (voliteľné).
- Umiestnenie výstupu: Zadajte priečinok, do ktorého sa generuje výstup zostavenia (napr. build alebo dist).

4. Kontrola a vytvorenie
Skontrolujte nastavenia a kliknite na „Vytvoriť“. Azure nastaví potrebné prostriedky a vytvorí v repozitári pracovný postup GitHub Actions.

5. Pracovný postup GitHub Actions
Azure automaticky vytvorí v repozitári súbor pracovného postupu GitHub Actions (.github/workflows/azure-static-web-apps-<name>.yml). Tento pracovný postup zabezpečí zostavenie a nasadenie.

6. Monitorovanie nasadenia
Prejdite na kartu „Actions“ v repozitári GitHub.
Mal by sa spustiť pracovný postup. Zostaví a nasadí vašu statickú webovú aplikáciu do Azure.
Po dokončení pracovného postupu bude vaša aplikácia dostupná na poskytnutej URL adrese Azure.

### Ukážkový súbor pracovného postupu

Takto môže vyzerať súbor pracovného postupu GitHub Actions:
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