# Přispívání do kurzu AI pro začátečníky

Děkujeme, že pomáháte novým studentům. Můžete vylepšit lekci, opravit notebook, opravit odkaz nebo srozumitelněji vysvětlit obsah. Tento průvodce vysvětluje, jak navrhnout změnu a na co se zaměřují recenzenti. Agenti pro kódování s AI by se také měli řídit [AGENTS.md](./AGENTS.md).

## Než začnete

**Licenční smlouva přispěvatele (CLA).** Většina příspěvků vyžaduje CLA, která potvrzuje, že máte právo udělit nám práva k použití svého příspěvku a že nám je udělujete. Podrobnosti najdete na <https://cla.opensource.microsoft.com>. Když otevřete žádost o začlenění změn (pull request), bot ověří, zda potřebujete smlouvu podepsat, a sdělí vám, co máte udělat. Smlouvu podepisujete pouze jednou pro všechna úložiště, která používají Microsoft CLA.

**Kodex chování.** Tento projekt se řídí [Kodexem chování pro open source od Microsoftu](./CODE_OF_CONDUCT.md). Dotazy nebo připomínky posílejte na [opencode@microsoft.com](mailto:opencode@microsoft.com).

**Dotazy a nápověda.** Viz [SUPPORT.md](./SUPPORT.md). Bezpečnostní zranitelnost nahlaste soukromě, jak popisuje soubor [SECURITY.md](./SECURITY.md) . Nezakládejte kvůli ní veřejný issue.

## Překlady se generují automaticky

> **Neupravujte přeložené soubory.** Veškeré překlady se automaticky vytvářejí pomocí nástroje [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) z anglického zdroje. Ruční změny překladů nejsou přijímány a překladač je přepíše.

- Nepřidávejte, neupravujte, nepřejmenovávejte ani nemažte nic v `translations/`, `translated_images/` ani v žádné jiné složce s názvem `translations`.
- Chcete-li opravit chybu, která se objevuje ve všech jazycích, opravte anglický soubor v tomto úložišti. Překlady se aktualizují automaticky.
- Chcete-li nahlásit problém v jednom jazyce, například nesprávné znění, chybné formátování nebo nepřeložený text, nebo požádat o nový jazyk, založte issue v [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- Žádost o začlenění změn, která upravuje přeložené soubory, bude uzavřena s odkazem na tuto část.

Další podrobnosti najdete v souboru [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## Čím přispět

Užitečné příspěvky:

- Opravte překlepy, gramatiku a nefunkční nebo přesunuté odkazy.
- Opravte kód, který přestal fungovat kvůli změně knihovny, vyřazení modelu nebo přesunutí datové sady.
- Vysvětlete koncept srozumitelněji nebo doplňte alternativní text, výstižný text odkazů a popisky.
- Vyberte si téma ze seznamu „Hledáme příspěvky“ v souboru [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

Než začnete pracovat na nové lekci či projektu, nové závislosti nebo nástroji, změně webu, sestavení či CI nebo přepsání několika lekcí, založte issue a počkejte na odpověď správce.

## Pokyny

### Udržujte změny malé a vysvětlete jejich důvod

V každé žádosti o začlenění změn proveďte jednu logickou změnu. Popište, co se změnilo a proč („odkaz vrátil chybu 404“, „notebook nefungoval s aktuální verzí Keras“). Recenzenti si nejprve přečtou popis. Přidejte odkaz na související issue.

### Zajistěte, aby kód fungoval

Každý upravený notebook nebo skript spusťte od začátku do konce v čistém prostředí a v žádosti o začlenění změn uveďte, co jste spustili. Použijte Python 3.11 nebo 3.12 (viz [troubleshoot.md](./troubleshoot.md)). U každé kontroly uveďte `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` nebo `NOT RUN`, pojmenujte příkaz a prostředí a nevydávejte zkušební spuštění za úplné spuštění. [AGENTS.md](./AGENTS.md) definuje štítky a [etc/notebook-tests](./etc/notebook-tests/README.md) dokáže spustit notebook a uložit záznam o výsledku.

### Používejte aktuální a podporované modely

Žádný model, jehož použití se od studentů vyžaduje v ukázce, cvičení nebo laboratorní úloze, nesmí být zastaralý, vyřazený, původní ani ve fázi preview. V ideálním případě by měl mít alespoň šest měsíců zbývající zveřejněné dostupnosti.

Pokud najdete zastaralý model, nahraďte ho. Poté znovu spusťte a opravte všechny ukázky kódu a cvičení, které ho používaly, a aktualizujte text, výstupy, snímky obrazovky a kvízové otázky, které ho zmiňují. Spusťte kontrolu [model preflight](./etc/model-preflight/README.md) a vložte její záznam do žádosti o začlenění změn. Historické zmínky, například „GPT-3 se objevil v roce 2020“, ponechte beze změny. Úplná pravidla najdete v souboru [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### Připněte a synchronizujte závislosti

Připněte balíčky ke konkrétním verzím ve veřejných registrech (PyPI a npm). Udržujte `requirements.txt` a `.devcontainer/requirements.txt` shodné. Binder má vlastní soubor `binder/requirements.txt`. V žádosti o začlenění změn vysvětlete každou novou závislost a nikdy neukládejte přihlašovací údaje ani adresy URL soukromých zdrojů balíčků.

### Kvízy

Upravujte anglický zdrojový soubor kvízu, `etc/quiz-src/questions-en.txt`. Neupravujte vygenerovaný JSON v souboru `etc/quiz-app/src/assets/translations/`. V žádosti o začlenění změn uveďte, že jste změnili zdrojový soubor kvízu, aby správce mohl znovu vygenerovat JSON. Než změníte aplikaci kvízů, spusťte `npm run lint` v `etc/quiz-app`.

### Odkazy, obrázky a přístupnost

V úložišti používejte relativní odkazy a výstižný text odkazů. Ověřte, že všechny přidané nebo ponechané odkazy stále fungují. Ke každému obrázku přidejte alternativní text popisující, co zobrazuje.

### Žádná tajemství ani osobní údaje

Neukládejte klíče, tokeny, koncové body, osobní údaje ani adresy URL soukromých zdrojů balíčků a ověřte, že je neobsahují ani výstupy notebooků.

## Kontrolní seznam žádosti o začlenění změn

Stejný seznam obsahuje také [šablona žádosti o začlenění změn](./.github/PULL_REQUEST_TEMPLATE.md) .

- [ ] Jedna logická změna a popis vysvětluje její důvod.
- [ ] Pouze anglické soubory. Žádné změny ve složce `translations/`, `translated_images/` ani v žádné jiné složce s názvem `translations`.
- [ ] Spustil(a) jsem každý upravený notebook nebo skript a uvedl(a), co se spustilo a co ne.
- [ ] Všechny modely v upravených ukázkách jsou aktuální. Pokud jsem některý nahradil(a), znovu jsem spustil(a) vše, co ho používalo, a přiložil(a) záznam z předběžné kontroly.
- [ ] Odkazy fungují a obrázky mají alternativní text.
- [ ] Závislosti jsou připnuté a oba soubory s požadavky se shodují.
- [ ] Žádná tajemství, koncové body ani osobní údaje.
- [ ] Přidal(a) jsem řádek do souboru [changelog.md](./changelog.md) pokud si změny studenti všimnou.

## Redakční rozsah a produkty třetích stran

Tento kurz učí myšlenky, nikoli produkty. Lekce zmiňuje nástroj, knihovnu, model nebo službu, pokud to studentům pomůže pochopit koncept nebo dokončit cvičení, a odkazuje na oficiální dokumentaci. Žádosti o začlenění změn, které propagují produkt, službu, kurz, newsletter nebo osobní projekt, jež lekce nepotřebuje, jsou mimo rozsah, pokud s nimi správce předem nesouhlasil v issue. Nepřidávejte partnerské ani sledovací odkazy.

## Kontrola a automatizované ověřování

Každou žádost o začlenění změn kontroluje správce. Automatizované kontroly zahrnují CodeQL, bezpečnostní kontrolu notebooků a bezpečnostní a prohlížečové testy aplikace kvízů. Dependabot navrhuje aktualizace závislostí. Změny ve složce `.github/`, stejně jako změny v souborech `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` a `CODE_OF_CONDUCT.md`, vždy vyžadují kontrolu správcem.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->