# Porovnanie vektorových reprezentácií pomocou lokálneho modelu

Vitajte! Tento voliteľný doplnok patrí k lekcii [14: Vektorové reprezentácie](../../5-NLP/14-Embeddings/README.md). Umožňuje vám vyskúšať si **model na tvorbu vektorových reprezentácií** (model, ktorý prevádza vetu na zoznam čísel) na vlastnom počítači pomocou Foundry Local. Na tento postup nepotrebujete účet, kľúč ani nič platiť a žiadny model sa nestiahne, kým to nepotvrdíte.

Porovnáte dva spôsoby merania podobnosti dvoch viet. Prvým je jednoduchý **model založený na množine slov** , ktorý počíta iba spoločné slová. Druhým je skutočný model na tvorbu vektorových reprezentácií. Oba sa vyhodnotia na rovnakej sade 20 vymyslených otázok na podporu pri kurze, aby ste sami videli, v čom každý z nich zlyháva.

Od tejto lekcie nezávisí žiadna z ostatných, takže ju pokojne preskočte a vráťte sa k nej, kedykoľvek budete chcieť.

## Čo sa naučíte

* Ako previesť text na vektory pomocou lokálneho modelu na tvorbu vektorových reprezentácií a ako vyzerá vektor s 1024 číslami
* Ako merať podobnosť dvoch textov pomocou **kosínusovej podobnosti**
* Ako v niekoľkých riadkoch Pythonu vytvoriť základný model založený na množine slov, s ktorým sa dá porovnať model na tvorbu vektorových reprezentácií
* Ako vyhodnotiť metódu pomocou **najbližšieho suseda a vynechania jednej položky**, a prečo skóre potrebuje svojho *menovateľa* („15 z 20“, nie iba percentuálny údaj)
* Ako ručne preskúmať jednu nesprávnu odpoveď a rozhodnúť, kto urobil chybu: metóda, označenie alebo údaje

## Niekoľko pojmov

| Pojem | Čo tu znamená |
|---|---|
| vektorová reprezentácia | zoznam čísel predstavujúci význam textu, ktorý vytvorí model |
| vektor | ľubovoľný zoznam čísel; tu 1024 čísel pre vektorovú reprezentáciu a 232 početností slov pre model založený na množine slov |
| kosínusová podobnosť | číslo od -1 do 1, ktoré vyjadruje, ako veľmi dva vektory smerujú rovnakým smerom; vyššia hodnota znamená väčšiu podobnosť |
| model založený na množine slov | počítanie, ako často sa objaví každé slovo, bez ohľadu na poradie |
| najbližší sused | najpodobnejšia *iná* položka |
| vynechanie jednej položky | každá otázka sa porovná s ostatnými 19, nikdy nie sama so sebou |
| správne označenie | odpoveď, ktorú sme určili za správnu ešte predtým, než metóda uvidela otázku |
| menovateľ | celkový počet, z ktorého sa počíta skóre: v „15 z 20“ je menovateľ 20 |
| alias | skrátený názov modelu v katalógu Foundry Local |

## Skôr než začnete

| Čo potrebujete | Podrobnosti |
|---|---|
| Python | 3.11 až 3.14, rozsah uvedený v pripnutej verzii SDK |
| Miesto na disku | približne 300 MB pre balíky Pythonu a ďalších 495 MB na stiahnutie modelu (pri našom spustení zaberal na disku 511 MB) |
| Pamäť | skript pri našom spustení v najvyššom bode využíval približne 1,6 GB (1556 MB) |
| Čas | vyhraďte si niekoľko minút. Pri našich spusteniach trvalo vytvorenie vektorových reprezentácií 36 viet na CPU 32 až 53 sekúnd a celý skript 37 až 58 sekúnd, keď už bol model stiahnutý |
| Účet, kľúč alebo platba | nič z toho |
| Testované na | notebooku s Windows 11 x64, pričom model bežal na CPU (pozrite si časť Rozdiely medzi platformami) |

Ak ste ešte nenastavili Python pre kurz, začnite tu: [Ako spustiť kód](../../0-course-setup/how-to-run.md).

## Inštalácia

Otvorte terminál v tomto priečinku (`lessons/X-Extras/X4-Embeddings`) a vytvorte **virtuálne prostredie**, súkromný priečinok s balíkmi.

V systéme Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

V systéme macOS alebo Linux (testovali sme iba príkazy pre Windows):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` obsahuje jeden riadok: `foundry-local-sdk==2.4.1; python_version < "3.15"`. Zámerne `==` pripína jednu verziu: je to verzia, ktorú sme testovali, a [lekcia X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) vysvetľuje, prečo novšia verzia nemusí byť automaticky lepšia. Toto praktické cvičenie sme neskúšali so SDK 2.5.0. Značka `python_version < "3.15"` zastaví pip v prípade Pythonu, ktorý SDK nepodporuje, a skript sa potom zastaví s jasnou správou. Balík je `foundry-local-sdk`; balík s názvom `foundry-local` je niečo iné.

## Pred stiahnutím si to overte

Model je veľký súbor, preto toto cvičenie ho nikdy nestiahne bez vášho vedomia. Najprv si pozrite, čo ponúka váš katalóg (týmto sa nič nestiahne):

```powershell
python 01_compare_embeddings.py --list
```

*Ukážkové spustenie z 12. 12. 2026, notebook s Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Použite menší model. Model 8b je viac než desaťkrát väčší a nespúšťali sme ho. Zámerne nie je nastavený žiadny predvolený alias: model si vyberiete sami.

Potom spustite skript s aliasom. Ak model chýba a nedali ste súhlas, skript vypíše informácie, oznámi, že sa nič nestiahlo, a skončí s kódom ukončenia 2:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Ak chcete povoliť stiahnutie, pridajte príznak. Stiahnutie sa uskutoční raz:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### Poznámka ku kontrole modelov v kurze

Kurz obsahuje [predbežnú kontrolu modelu](../../../etc/model-preflight/README.md) ktorá model overí ešte predtým, než ho použije lekcia. Pre `qwen3-embedding-0.6b` prijala informácie z katalógu (variant pre CPU, 495 MB, `apache-2.0`, verejný zdroj), ale jej živé testy dokážu overiť iba konverzačný model alebo model, ktorý dokáže používať nástroje. Model na tvorbu vektorových reprezentácií otestovať nedokázala a nikdy nič nesťahuje. Živým testom pre toto cvičenie je teda samotné cvičenie: tento skript odmietne model, ktorého úlohou nie je `embeddings` alebo ktorého licencia nie je `apache-2.0` alebo `mit`, a raz sme ho spustili so skutočným modelom (pozrite si časť Čo sme testovali).

## Krok 1: Najprv odhadnite

Otvorte `support_questions.json`. Obsahuje 20 vymyslených otázok, každá so správnym označením: `setup`, `notebook`, `concept`, `ethics` alebo `other`. Napríklad otázka „Aký je rozdiel medzi preučením a nedostatočným naučením?“ má označenie `concept`.

Skôr než čokoľvek spustíte, zapíšte si odhad: koľko z 20 otázok bude mať najbližšieho suseda s *rovnakým* označením pre model založený na množine slov a pre model na tvorbu vektorových reprezentácií? Potom spustite cvičenie a porovnajte výsledky.

## Krok 2: Spustite ho

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Skript vykoná päť úkonov v tomto poradí:

1. vypíše informácie o modeli a overí ich;
2. vytvorí vektorové reprezentácie 20 otázok a 16 viet z `pairs.json` v rámci jednej požiadavky a vypíše rozmery a čas;
3. vytvorí vektory založené na množine slov pre tie isté texty (slovník s 232 slovami);
4. pre každú otázku nájde jej najpodobnejšiu *inú* otázku podľa každej metódy a overí správne označenia;
5. vypíše skóre každej metódy, tabuľku dvojíc a otázky, ktoré treba preskúmať.

Užitočné možnosti: `--limit 10` použije iba prvých 10 otázok (skóre sa potom počíta z 10), a `--results-json out.json` uloží skóre a časy, ale nie vektory.

*Ukážkové spustenie (úryvok), notebook s Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

V štyroch spusteniach na tom istom počítači boli obe skóre rovnaké (7 z 20 a 15 z 20); zmenili sa iba časy. Ide o **jeden** malý experiment: pozrite si časť Úprimné obmedzenia.

## Krok 3: Rovnaký význam alebo rovnaké slová?

`pairs.json` obsahuje 8 vymyslených dvojíc viet. Štyri majú podobný význam a málo spoločných slov (`same_meaning`), ďalšie štyri majú spoločné slová, ale nie význam (`shared_words`). Skript vypíše kosínusovú podobnosť každej dvojice pre obe metódy:

| Dvojica | Typ | Model založený na množine slov | Vektorová reprezentácia |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

Pri štyroch `same_meaning` dvojiciach model na tvorbu vektorových reprezentácií vždy dosiahol vyššiu hodnotu než model založený na množine slov. Pri p05 a p06 dosiahol vyššiu hodnotu model založený na množine slov, hoci sa významy líšia. Pozorne si prezrite p07 a p08: model na tvorbu vektorových reprezentácií priradil p07 hodnotu 0.964, čo je vysoká hodnota pre dvojicu, ktorú sme označili ako *bez* spoločného významu. Je to výsledok, ktorý stojí za preskúmanie, nie za zamlčanie: otvorte `pairs.json` a rozhodnite, či je na vine dvojica, naše označenie alebo model. Všimnite si tiež, že kosínusové hodnoty rôznych modelov majú rôzne rozsahy, takže hodnota 0.6 z jedného modelu neznamená to isté ako 0.6 z iného.

## Krok 4: Ručne preskúmajte jednu chybu

V našom spustení mala metóda založená na vektorových reprezentáciách 5 chýb: q03↔q04, q06, q08 a q10. Napríklad q03 („Aký je rozdiel medzi preučením a nedostatočným naučením?“, správne označenie `concept`) mala ako najbližšieho suseda q04 („Ako môže tréningová množina, v ktorej sú niektoré skupiny zastúpené nedostatočne, viesť k nespravodlivým výsledkom?“, správne označenie `ethics`) s kosínusovou hodnotou 0.581 a q04 zasa ukázala na q03. Obe otázky sa týkajú toho, ako sa model učí z údajov, takže o ich označení sa dá polemizovať.

Vyberte si jednu vlastnú chybu a položte si tri otázky: Je *model* nesprávny, je *označenie* diskutabilné alebo sú *údaje* príliš obmedzené na to, aby metóda našla lepšieho suseda? Ku každej otázke napíšte jednu vetu. Iba prvý prípad predstavuje chybu modelu.

## Ako čítať výstup

* **Skóre je počet vzhľadom na menovateľa.** „15 z 20“ znamená, že 15 z 20 otázok malo najbližšieho suseda s rovnakým označením.
* **Každý `ERR` riadok** zobrazuje otázku, jej najbližšieho suseda a kosínusovú hodnotu. Skontrolujte správne označenie suseda.
* **Skript sa zámerne končí upozornením:** ide o jedno spustenie na malej množine a neukazuje, ktorá metóda je lepšia.

## Cvičenia

1. **Upravte slovník.** V súbore `embedding_tools.py`vyhľadajte `tokenize` a upravte ho tak, aby vypúšťal slová `the`, `a`, `is`, `how` a `i`. Spustite offline testy a potom aj cvičenie. Zmenilo sa skóre modelu založeného na množine slov? Uveďte ho aj s menovateľom.
2. **Napíšte novú dvojicu.** Pridajte do `pairs.json` deviatu dvojicu, pri ktorej očakávate, že model založený na množine slov sa pomýli a model na tvorbu vektorových reprezentácií odpovie správne. Spustite cvičenie. Bol váš odhad správny?
3. **Pokazte označenie.** Skopírujte `support_questions.json` do nového súboru, zmeňte jedno správne označenie, o ktorom si myslíte, že je diskutabilné, a spustite skript s `--questions your-file.json`. Ako sa zmenilo skóre a čo vám to hovorí o skóre vypočítanom z 20 položiek?
4. **Použite `--limit`.** Spustite s `--limit 10`. Prečo sa skóre z 10 nedá porovnávať so skóre z 20?
5. **Vyskúšajte druhý model.** Ak máte na disku miesto na 5773 MB, spustite `--list` a potom alias 8b pomocou `--consent-download`. Porovnajte *typy* chýb. Nikdy neporovnávajte vektor z jedného modelu s vektorom z iného.

## Úprimné obmedzenia

* **20 otázok je na vytvorenie benchmarku príliš málo.** Jedna správna odpoveď navyše alebo menej mení skóre o 5 percentuálnych bodov. Otázky aj označenia vytvorili tí istí autori.
* **Jedno spustenie nič nedokazuje o tom, ktorá metóda je lepšia.** Výsledok platí pre tento model, tieto údaje a tento počítač.
* **Použitý model založený na množine slov je čo najjednoduchšia základná metóda.** Lepšia základná metóda (napríklad taká, ktorá prisudzuje väčšiu váhu zriedkavým slovám,) by mohla dosiahnuť lepší výsledok, no žiadnu takú sme netestovali.
* **Vektory z rôznych modelov sa nedajú porovnávať** navzájom, pretože čísla vyjadrujú rôzne veci.
* **Iba vymyslené údaje.** Do modelu nevkladajte správy skutočných študentov ani nič dôverné, pokiaľ na to nemáte oprávnenie. Výzvy zostávajú vo vašom počítači, pretože skript na vkladanie textu do vektorov nepoužíva žiadne sieťové volanie. Stiahnutie modelu využíva sieť a súprava SDK môže naďalej kontaktovať sieť kvôli svojim vlastným komponentom. Sieťovú prevádzku sme nekontrolovali.
* **Skontrolujte licenciu.** Laboratórium prijíma iba modely, ktorých metadáta uvádzajú `apache-2.0` alebo `mit`. Metadáta sú tvrdením vydavateľa.

## Náklady a bezpečnosť

| Položka | Čo môžete očakávať |
|---|---|
| Peniaze | žiadne. Bez účtu, kľúča či hostovanej služby |
| Stiahnutie | raz, približne 495 MB pre `qwen3-embedding-0.6b` (v našom behu približne 511 MB na disku) |
| Pamäť | v našom behu v špičke približne 1,6 GB |
| Čas procesora | 32 až 53 sekúnd na vloženie 36 viet do vektorov v našich štyroch behoch |
| Umiestnenie modelu | v priečinku vyrovnávacej pamäte pomenovanom podľa laboratória: `.ai-for-beginners-x4` vo vašom používateľskom priečinku, ak nezadáte `--cache-dir` |
| Ako ho odstrániť | zatvorte všetky programy, ktoré ho používajú, a potom odstráňte daný priečinok. V systéme Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. V systéme macOS alebo Linux: `rm -rf ~/.ai-for-beginners-x4`. Najprv skontrolujte cestu, pretože odstránenie sa nedá vrátiť späť |

## Riešenie problémov

| Čo vidíte | Prečo sa to deje | Čo robiť |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Alebo pip vypíše `Ignoring foundry-local-sdk: markers ...` | Vaša verzia Pythonu je novšia, než podporuje súprava SDK | Vytvorte virtuálne prostredie s Pythonom 3.11 až 3.14 a znova vykonajte inštaláciu |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | V prostredí, v ktorom sa spúšťa skript, chýba súprava SDK | Nainštalujte požiadavky do daného prostredia |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Alias je nesprávne napísaný alebo ho váš katalóg neuvádza | Spustite `--list` a skopírujte z neho alias. Nič sa nestiahlo |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Toto je krok súhlasu, nie chyba | Vyjadrite súhlas s `--consent-download` |
| `cached: False` hoci ste už model stiahli | Súprava SDK hľadala v inom priečinku | Pridajte `--cache-dir <folder with your downloaded models>` |
| Spustenie trvá minútu alebo dlhšie | Vkladanie do vektorov na procesore je pomalé a vyťažený počítač je ešte pomalší | Počkajte a zatvorte programy, ktoré nepotrebujete |
| Vaše skóre sa líši od príkladov | Iná verzia súpravy SDK, súbory modelu alebo hardvér | Porovnajte čísla *s ich menovateľmi* a typmi chýb |

## Rozdiely medzi platformami

Foundry Local podporuje Windows, macOS (s čipmi Apple) a Linux, podľa dokumentácie spoločnosti Microsoft. **Toto laboratórium sme spustili na notebooku so systémom Windows 11 x64 a modelom bežiacim na procesore.** Nespúšťali sme ho v systéme macOS ani Linux a nepoužili sme varianty pre GPU ani NPU. Laboratórium zámerne vyžaduje variant pre procesor, aby každý študent dosiahol rovnaký typ výsledku.

Stránka Microsoft Learn s názvom „Generovanie textových vektorových reprezentácií pomocou Foundry Local“ ukazuje novší spôsob čítania vektorovej reprezentácie (vlastnosť `embedding.dimensions` vlastnosť). Táto vlastnosť v pripnutej verzii SDK 2.4.1 neexistuje, preto toto laboratórium dekóduje nespracované čísla samo, v `01_compare_embeddings.py`. Ak prejdete na novšiu verziu SDK, znova spustite offline testy aj laboratórium.

## Čo sme testovali a čo nie

| Čo | Ako | Stav |
|---|---|---|
| Matematika, vrecové modely slov, najbližší sused, hodnotenie, formátovanie, adaptér SDK s falošnou súpravou SDK, postup získania súhlasu, dokumenty | Offline testy bez súpravy SDK a modelu: `python -W error -m unittest discover -s tests`, v systéme Windows 11 x64 | Vykonané: 70 testov úspešne prešlo v Pythone 3.11.18, 3.12.16, 3.13.14 a 3.14.10 |
| Skutočný model | Skript, Windows 11 x64, procesor, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: štyri behy, prvý zahŕňal stiahnutie | Vykonané |
| `--list`, neznámy alias a vetva so súhlasom (prázdny priečinok vyrovnávacej pamäte, nič sa nestiahlo) | Python 3.13.14 | Vykonané |
| Model 8b | | **Nespustené** |
| macOS, Linux, GPU a NPU | | **Nespustené** |
| SDK 2.5.0 | | **Nespustené** |
| Príkazy bash v tomto súbore README | | **Nespustené** |
| Predbežné kontroly kurzu pre tento model | Kontroly katalógu prešli; živé kontroly sa na model na tvorbu vektorových reprezentácií nevzťahujú (pozrite si poznámku vyššie) | Čiastočne spustené |

## Spustenie offline testov

```powershell
python -W error -m unittest discover -s tests
```

Nepotrebujú súpravu SDK ani model a trvajú menej než sekundu.

## Čo ďalej

Ak chcete namiesto toho vyskúšať hostovaný model, pozrite si [doplnok Microsoft Foundry](../X3-Foundry/README.md). Táto možnosť vyžaduje predplatné Azure a môže byť spoplatnená; toto laboratórium od nej nezávisí. Ak chcete lokálne spustiť malý konverzačný model, pozrite si [doplnok Foundry Local](../X2-FoundryLocal/README.md).

## Súbory v tomto priečinku

| Súbor | Čo obsahuje |
|---|---|
| `README.md` | Toto laboratórium |
| `01_compare_embeddings.py` | Skript príkazového riadka a adaptér Foundry Local |
| `embedding_tools.py` | Pomocný kód: kosínus, vrecové modely slov, najbližší sused, hodnotenie, formátovanie |
| `support_questions.json` | 20 vymyslených otázok s ich správnymi štítkami (rovnaký súbor ako v X2) |
| `pairs.json` | 8 vymyslených dvojíc viet |
| `requirements.txt` | Pripnutá verzia súpravy SDK |
| `tests/test_tools.py` | Offline testy pomocného kódu a údajov |
| `tests/test_lab.py` | Offline testy skriptu s falošnou súpravou SDK |
| `tests/test_docs.py` | Offline testy, ktoré zabezpečujú súlad tohto súboru README s kódom |

## Referencie

* [Generovanie textových vektorových reprezentácií pomocou Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Čo je Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Referencia k súprave SDK Foundry Local](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lekcia 14: Vektorové reprezentácie](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->