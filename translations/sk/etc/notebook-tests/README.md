# Reprodukovateľné spúšťanie notebookov

Tento runner pomáha prispievateľom zistiť, ktoré bunky notebooku sa skutočne vykonali a
s ktorou revíziou zdrojového kódu a v ktorom prostredí Python. Ukladá kópie vykonaných notebookov
a správu JSON bez nahradenia zdrojových notebookov.

Úspešné vykonanie nedokazuje kvalitu modelu. Posúďte ciele učenia,
metódu hodnotenia a namerané výsledky, ako aj správu o vykonaní.
Priečinky s prekladmi sú vždy vylúčené.

## Pripravte izolované prostredie

Použite verziu Pythonu podporovanú lekciou, ktorú kontrolujete. Virtuálne
prostredie udržiava jej balíky oddelené od balíkov ostatných lekcií a od systémového
Pythonu. Najprv nainštalujte kompatibilné závislosti lekcie a potom nástroje
harnessu z tohto priečinka.

Napríklad z koreňového priečinka repozitára v PowerShelli:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Pri inštalácii používajte zdroj balíkov alebo smerovací wrapper schválený vašou organizáciou.
Do súborov requirements nevkladajte adresy interných zdrojov balíkov ani prihlasovacie údaje.
Runner za vás neinštaluje balíky ani nesťahuje kód PR.

Nástroje harnessu neobsahujú PyTorch, TensorFlow, súbory údajov ani váhy modelov.
Pre každý nekompatibilný zásobník závislostí použite samostatné prostredie. Nemiešajte
prostredia lekcií TensorFlow a PyTorch len preto, aby ste spustili všetky sady jedným
príkazom.

## Spustite celý notebook

Najprv skontrolujte kód notebooku: jeho vykonanie môže stiahnuť údaje, vytvoriť súbory v
priečinku lekcie a pristupovať k vášmu prostrediu. Runner nie je sandbox.
Každý notebook dostane nové jadro, ktoré používa ten istý spustiteľný súbor Pythonu, aký spúšťa
runner, bez ohľadu na názov jadra uložený v notebooku.

Koreňový priečinok zdrojového kódu môže byť táto pracovná kópia alebo samostatná pracovná kópia presnej
revízie PR. Vyberte nový priečinok na ukladanie dôkazov **mimo** tejto pracovnej kópie:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Použite `--notebook` viackrát na spustenie niekoľkých notebookov. Prípadne vyberte
jednu preddefinovanú sadu:

| Sada | Pokrytie zdrojového kódu | Súvisiaci PR |
|---|---|---|
| `nlp` | Sedem notebookov NLP v PyTorch vrátane GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | NER v PyTorch | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Úvod do Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Vektory Gensim | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Tieto sady určujú cesty, nie schválené ani zlúčené implementácie. Notebook, ktorý
vo vybranej pracovnej kópii chýba, spôsobí explicitné zlyhanie namiesto preskočenia.
Nasmerujte `--root` na príslušnú skontrolovanú pracovnú kópiu PR pri testovaní pridaného obsahu.
Ponechajte skript harnessu na tejto vetve a spustite ho nad touto samostatnou zdrojovou kópiou:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` je limit v sekundách **na bunku**, vrátane trénovania/sťahovania
buniek. Chyba alebo prekročenie časového limitu spôsobí nenulový návratový kód príkazu a zachová
čiastočne vykonaný notebook. Existujúce priečinky s dôkazmi sa nikdy neprepíšu.
Značky notebooku, ako napríklad `skip-execution` alebo `raises-exception` neskrývajú zlyhania.

## Výsledky rýchlej kontroly interpretujte poctivo

Rýchla kontrola vykoná iba niekoľko prvých neprázdnych buniek s kódom. Môže rýchlo odhaliť
chybu pri importe alebo nastavovaní prostredia, ale nedokazuje, že trénovanie,
hodnotenie alebo neskoršie cvičenia fungujú.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Správa uvádza `smoke_passed`, nikdy `passed`, a to ani vtedy, ak je notebook kratší
než limit rýchlej kontroly. Úplné spustenie nikdy neprijme `--max-cells`. Ani jeden režim
potichu neupravuje modely, neznižuje počet epoch ani nenahrádza nedostupné zdroje.

## Interpretujte dôkazy

Prečítajte si `report.json` spolu s vykonanými notebookmi v `notebooks/`.
Správy obsahujú revíziu Gitu a príznak zmien, zdrojové kontrolné súčty SHA-256,
spustiteľný súbor Pythonu,/verzie, nainštalované verzie balíkov, požadované počiatočné číslo/a zariadenie, počty buniek,
uplynutý čas, konzistentnosť závislostí a chyby pri vykonávaní.

Runner pred vykonaním vymaže uložené výstupy, vyžaduje úspešné dokončenie `pip check` a
štandardne používa nastavenia CUDA viditeľné pre CPU a pred každým notebookom nastavuje počiatočné hodnoty pre Python a všetky nainštalované balíky
NumPy a/PyTorch. Použite `--device auto` na zachovanie viditeľnosti GPU vo vašom
prostredí a `--seed` na zmenu počiatočného čísla. Kód notebooku
môže tieto nastavenia prepísať; zdokumentujte jeho správanie. Samotné náhodné počiatočné hodnoty
nezaručujú identické výsledky na rôznom hardvéri, s rôznymi verziami balíkov alebo súbormi údajov.

Na zabezpečenie reprodukovateľnosti použite čistú pracovnú kópiu a uchovajte špecifikáciu kompatibilného prostredia
aj inventár verzií. Príznak zmien upozorňuje, že
zdrojový kód nemožno reprodukovať iba z revízie; zachovajte aj skontrolovanú opravu.
Inventáre balíkov obsahujú názvy/a verzie, nie adresy súkromných registrov.
Vykonané výstupy a chybové hlásenia môžu stále obsahovať citlivé informácie;
pred zdieľaním artefakty skontrolujte.

Pri kontrolovaných príspevkoch vykonajte aj tieto dodatočné kontroly:

| Oblasť | Dôkazy, ktoré treba skontrolovať nad rámec úspešného vykonania |
|---|---|
| Závislosti NLP | Podporovaná verzia Pythonu, čisté vyriešenie závislostí, skutočne použité modely a prípadné vynechané stiahnutia vopred natrénovaných vektorov. Upravené alebo čiastočné spustenie nie je nezmeneným úplným spustením. |
| DQN | Trénovanie,/odmeny pri hodnotení, počet epizód, počiatočné číslo a nameraný čas vykonávania na CPU. Nevyvodzujte záver o konvergencii len z toho, že sa nevyskytli výnimky. |
| NER | Konzistentné spracovanie neplatných/alebo osirelých značiek BIO medzi dekodérom entít a hodnotením; malý explicitný príklad a skóre na úrovni entít pre odloženú vzorku. |
| Lightning | Skutočné volania cyklov trénovania, validácie a testovania; výstup/zapisovača a vykresľovania. `trainer.fit(...)` nespúšťa testovací cyklus. |
| Gensim | Články obsahujúce iba neznáme slová, dávkovanie prázdnych vstupov a nezávislé počiatočné vektory pre každé porovnanie. |

Runner zaznamenáva, čo sa stalo; automaticky nepotvrdzuje tieto
vedecké kontroly ani nevyhlasuje nepodporované kombinácie balíkov za bezpečné.

## Otestujte harness

Testy runnera spúšťajú malé vygenerované notebooky v dočasných repozitároch Git.
Ďalšie testy logiky lekcií načítavajú skutočné definície z úvodnej lekcie PyTorch
a notebookov o genetických algoritmoch, pričom v prípade potreby používajú odľahčené náhrady tenzorov.
Potrebujú závislosti harnessu, ale nie balíky strojového učenia,
súbory údajov ani sťahovanie modelov.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Testy pokrývajú zachovanie zdrojového kódu, výber pracovného priečinka/interpreta,
nové jadrá, viditeľné zlyhania buniek a prekročenia časového limitu, chýbajúce notebooky, explicitné
vykazovanie rýchlych kontrol, konflikty závislostí a vylúčené cesty.
Kontroly lekcií pokrývajú aktualizácie gradientov/parametrov, spätné prehľadávanie pre problém N-Queens a
výstup segmentačných modelov PyTorch. V poslednom prípade načítajú zdrojový kód
notebooku a kontrolujú, či modely vracajú nespracované skóre, ako očakávajú funkcia straty a
prahová hodnota masky. Tieto testy nepotvrdzujú skutočné vykonanie PyTorch ani
konvergenciu pri trénovaní.

Regresné testy pomocných funkcií NLP a NER navyše vyžadujú NumPy zo závislostí lekcie,
ale nie PyTorch, TensorFlow, súbory údajov ani sťahovanie modelov:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Načítajú skutočné pomocné funkcie a bunky prípravy/a hodnotenia
notebooku. Odľahčené náhrady frameworkov kontrolujú straty vážené podľa počtu vzoriek, neznáme
tokeny, rozdelenie viet na trénovaciu a odloženú vzorku a masky dopĺňania; vykonanie celého frameworku
zostáva samostatným krokom validácie.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->