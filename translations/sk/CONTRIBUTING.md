# Prispievanie do AI for Beginners

Ďakujeme, že pomáhate novým študentom. Môžete vylepšiť lekciu, opraviť notebook alebo odkaz, prípadne objasniť vysvetlenie. Táto príručka vysvetľuje, ako navrhnúť zmenu a na čo sa zameriavajú kontrolujúci. Agenti na programovanie s AI by sa mali riadiť aj [AGENTS.md](./AGENTS.md).

## Skôr než začnete

**Dohoda o licencii prispievateľa (CLA).** Na väčšinu príspevkov sa vzťahuje CLA, v ktorej potvrdzujete, že máte právo udeliť nám práva na používanie svojho príspevku, a zároveň nám ich udeľujete. Podrobnosti nájdete na <https://cla.opensource.microsoft.com>. Keď otvoríte žiadosť o zlúčenie, bot skontroluje, či ju musíte podpísať, a oznámi vám, čo máte urobiť. Dohodu podpíšete iba raz pre všetky úložiská, ktoré používajú Microsoft CLA.

**Kódex správania.** Tento projekt sa riadi [Kódexom správania pre open source projekty Microsoftu](./CODE_OF_CONDUCT.md). Otázky alebo obavy posielajte na adresu [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Otázky a pomoc.** Pozrite si [SUPPORT.md](./SUPPORT.md)Bezpečnostnú zraniteľnosť nahláste súkromne, ako je uvedené v súbore [SECURITY.md](./SECURITY.md) . Neotvárajte kvôli nej verejný problém.

## Preklady sa generujú automaticky

> **Neupravujte preložené súbory.** Všetky preklady automaticky vytvára [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) z anglického zdroja. Ručné úpravy prekladov sa neprijímajú a prekladač ich prepíše.

- Nepridávajte, neupravujte, nepremenúvajte ani neodstraňujte nič v priečinku `translations/`, `translated_images/` ani v žiadnom inom priečinku s názvom `translations`.
- Ak chcete opraviť chybu, ktorá sa vyskytuje vo všetkých jazykoch, opravte anglický súbor v tomto úložisku. Preklady sa aktualizujú automaticky.
- Ak chcete nahlásiť problém v jednom jazyku, napríklad nesprávne znenie, pokazené formátovanie alebo nepreložený text, prípadne požiadať o nový jazyk, otvorte problém v [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Žiadosť o zlúčenie, ktorá mení preložené súbory, sa zatvorí a odkáže na túto časť.

Ďalšie podrobnosti nájdete v súbore [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Čím môžete prispieť

Užitočné príspevky:

- Oprava preklepov, gramatiky a nefunkčných alebo presunutých odkazov.
- Oprava kódu, ktorý už nefunguje, pretože sa zmenila knižnica, model bol vyradený alebo sa presunula množina údajov.
- Jasnejšie vysvetlenie konceptu alebo doplnenie alternatívneho textu, výstižného textu odkazov a popisov.
- Vyberte si tému zo zoznamu „Hľadáme príspevky“ v súbore [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Skôr než začnete pracovať na novej lekcii alebo projekte, novej závislosti či nástroji, zmene webu, zostavenia alebo CI, prípadne na prepise zahŕňajúcom viacero lekcií, otvorte problém a počkajte na odpoveď správcu.

## Pokyny

### Zmeny udržiavajte malé a vysvetlite ich dôvod

V každej žiadosti o zlúčenie vykonajte jednu logickú zmenu. Uveďte, čo sa zmenilo a prečo („odkaz vracal chybu 404“, „notebook zlyhal v aktuálnej verzii Kerasu“). Kontrolujúci si najprv prečítajú opis. Pridajte odkaz na súvisiaci problém.

### Zabezpečte, aby kód fungoval

Každý zmenený notebook alebo skript spustite celý od začiatku do konca v čistom prostredí a v žiadosti o zlúčenie uveďte, čo ste spustili. Používajte Python 3.11 alebo 3.12 (pozrite si [troubleshoot.md](./troubleshoot.md)). Označte každú kontrolu `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` alebo `NOT RUN`, uveďte príkaz a prostredie a nevydávajte skúšobné spustenie za úplné spustenie. [AGENTS.md](./AGENTS.md) definuje označenia a [etc/notebook-tests](./etc/notebook-tests/README.md) dokáže spustiť notebook a uložiť dôkazy.

### Používajte aktuálne podporované modely

Žiadny model, ktorý má študent použiť vo vzorke, cvičení alebo laboratórnej úlohe, nesmie byť zastaraný, vyradený, starší ani v skúšobnej verzii. V ideálnom prípade by jeho dostupnosť mala byť zverejnená ešte aspoň na šesť mesiacov.

Ak nájdete zastaraný model, nahraďte ho. Potom znova spustite a opravte každú ukážku kódu a cvičenie, v ktorých sa používal, a aktualizujte text, výstupy, snímky obrazovky aj kvízové otázky, ktoré ho spomínajú. Spustite [model preflight](./etc/model-preflight/README.md) a vložte jeho záznam do žiadosti o zlúčenie. Spomenutia v historickom kontexte, napríklad „GPT-3 sa objavil v roku 2020“, ponechajte v pôvodnom znení. Úplné pravidlá nájdete v súbore [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Uzamknite verzie závislostí a synchronizujte ich

Uzamknite balíky na presné verzie vo verejných registroch (PyPI a npm). Udržujte súbory `requirements.txt` a `.devcontainer/requirements.txt` v rovnakom stave. Binder má vlastný súbor `binder/requirements.txt`. Vysvetlite každú novú závislosť v žiadosti o zlúčenie a nikdy neukladajte prihlasovacie údaje ani súkromné adresy zdrojov balíkov.

### Kvízy

Upravujte anglický zdrojový súbor kvízu, `etc/quiz-src/questions-en.txt`. Neupravujte vygenerovaný JSON v súbore `etc/quiz-app/src/assets/translations/`. V žiadosti o zlúčenie uveďte, že ste zmenili zdrojový súbor kvízu, aby správca mohol JSON znova vygenerovať. Pred zmenou aplikácie kvízu spustite `npm run lint` v `etc/quiz-app`.

### Odkazy, obrázky a prístupnosť

V úložisku používajte relatívne odkazy a výstižný text odkazov. Skontrolujte, či všetky pridané alebo ponechané odkazy stále fungujú. Ku každému obrázku pridajte alternatívny text opisujúci, čo zobrazuje.

### Žiadne tajomstvá ani osobné údaje

Neukladajte kľúče, tokeny, koncové body, osobné údaje ani súkromné adresy zdrojov balíkov. Skontrolujte tiež, či sa nenachádzajú vo výstupoch notebookov.

## Kontrolný zoznam žiadosti o zlúčenie

Rovnaký zoznam obsahuje aj [šablóna žiadosti o zlúčenie](./.github/PULL_REQUEST_TEMPLATE.md) .

- [ ] Jedna logická zmena a vysvetlenie jej dôvodu v opise.
- [ ] Iba anglické súbory. Žiadne zmeny v priečinku `translations/`, `translated_images/` ani v žiadnom inom priečinku s názvom `translations`.
- [ ] Spustil som každý zmenený notebook alebo skript a uviedol som, čo sa spustilo a čo nie.
- [ ] Všetky modely v zmenených ukážkach sú aktuálne. Ak som niektorý model nahradil, znova som spustil všetko, čo ho používalo, a priložil som záznam z kontroly pred spustením.
- [ ] Odkazy fungujú a obrázky majú alternatívny text.
- [ ] Verzie závislostí sú uzamknuté a oba súbory requirements sa zhodujú.
- [ ] Žiadne tajomstvá, koncové body ani osobné údaje.
- [ ] Pridal som riadok do súboru [changelog.md](./changelog.md) ak si študenti zmenu všimnú.

## Redakčný rozsah a produkty tretích strán

Tento kurz učí koncepty, nie produkty. Lekcia uvádza nástroj, knižnicu, model alebo službu vtedy, keď to študentom pomáha pochopiť koncept alebo dokončiť cvičenie, a odkazuje na oficiálnu dokumentáciu. Žiadosti o zlúčenie propagujúce produkt, službu, kurz, informačný bulletin alebo osobný projekt, ktorý lekcia nepotrebuje, nespadajú do rozsahu, pokiaľ s nimi správca vopred nesúhlasil v rámci problému. Nepridávajte partnerské ani sledovacie odkazy.

## Kontrola a automatizované testy

Každú žiadosť o zlúčenie kontroluje správca. Automatizované kontroly zahŕňajú CodeQL, bezpečnostnú kontrolu notebookov a bezpečnostné testy a testy v prehliadači pre aplikáciu kvízu. Dependabot navrhuje aktualizácie závislostí. Zmeny v súbore `.github/`, ako aj zmeny v `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` a `CODE_OF_CONDUCT.md`, vždy vyžadujú kontrolu správcu.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->