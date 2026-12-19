# Kontrolór kompatibility Pythonu

Tento priečinok použite na zodpovedanie jednej otázky pred zmenou verzie Pythonu v
kurze: **možno každý súbor požiadaviek v sade nainštalovať z wheelov v
tomto Pythone?**

Kontrolór sa pýta resolvera pipu. Nikdy neinštaluje balík, nič nezostavuje
zo zdrojového kódu a nespúšťa kód notebooku. Na počítači s jedným Pythonom
možno teda posúdiť Python 3.11, 3.12, 3.13, 3.14 a 3.15 vo Windows a
Linuxe. Cieľový Python je iba číslo, ktoré dostane pip.

> **Návrh na kontrolu správcom.** Nič v tomto priečinku sa nespúšťa v CI. Súbor
> workflow v `ci-draft/` je zámerne mimo `.github/` tohto priečinka.

## Obsah priečinka

| Cesta | Účel |
|---|---|
| `check_lane.py` | Kontrolór. Používa iba štandardnú knižnicu Pythonu. |
| `lanes.json` | Definície sád, súbory požiadaviek, platformy a zoznam očakávaných zlyhaní. |
| `fixtures/` | Zaznamenané spustenia resolvera, aby testy a `--from-fixtures` fungovali offline. |
| `tests/` | Offline unit testy. Nikdy nespúšťajú pip. |
| `ci-draft/lane-checks.yml` | Návrh workflowu GitHub Actions, nie je aktívny. |

## Spustenie sady

1. V koreňovom priečinku repozitára vytvorte malé prostredie pre kontrolór. Použite
   Python 3.10 alebo novší: unit testy prechádzajú vo verziách 3.10, 3.11, 3.12, 3.13, 3.14
   a 3.15; staršie verzie sme neskúšali. Python danej sady nemusí byť
   nainštalovaný.

   ```powershell
   python -m venv .venv-compat
   ```

   V Linuxe alebo macOS použite `python3 -m venv .venv-compat`a spustite
   `./.venv-compat/bin/python` všade tam, kde sa v príkazoch nižšie uvádza
   `.\.venv-compat\Scripts\python.exe`. Kontrolór potrebuje možnosť `--report`
   a bol testovaný iba s pip 26.1 a 26.3, preto použite pip 26 alebo novší.

2. Skontrolujte jednu sadu alebo všetky:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Prečítajte si stavový riadok každého súboru požiadaviek ((pozrite tabuľku nižšie)). Návratový
   kód je `0` ak sa vyriešia všetky súbory alebo ide o očakávané zlyhania, `1`
   ak kontrola sady zlyhá a `2` ak sa vyskytne problém s nástrojom,
   indexom alebo `lanes.json`. Chybový `2` kód nie je dôkazom o stave sady: spustite ju znova.

pip číta index balíkov z **vašej vlastnej konfigurácie pipu**. Kontrolór
neprijíma možnosť určenia indexu, nikdy nevypisuje jeho adresu a nikdy
ju nezapisuje do súboru. Do žiadneho súboru v tomto priečinku nepridávajte adresu indexu, token ani prihlasovacie údaje.
súboru v tomto priečinku.

## Prečítanie výsledku

| Stav | Význam |
|---|---|
| `RESOLVES` | pip našiel wheel pre každý balík pre tento Python a platformu. |
| `NO WHEEL FOR <platform>` | Aspoň jedna požiadavka nemá inštalovateľný wheel. Riadky s blokujúcimi položkami uvádzajú názov a verziu balíka a dôvod (napríklad `Requires-Python`, pre tento tag nie je dostupný wheel alebo existuje iba kandidátske predbežné vydanie). |
| `CONFLICT` | Každý balík má wheel, ale požiadavky na verzie nemožno splniť súčasne. Konfliktné balíky sú uvedené. |
| `EXPECTED-FAIL` | Sada zlyháva tak, ako `lanes.json` sa očakáva, a dôvod je vypísaný. |
| `UNEXPECTED-PASS` | Sada uvedená ako očakávané zlyhanie sa teraz vyrieši. Odstráňte ju z `expected_fail` a oslávte to. |
| `ERROR` | Vyskytol sa problém s nástrojom alebo indexom ((časový limit, chyba HTTP)). Skúste znova. |

Tabuľka balíkov uvádza každý vyriešený balík s jeho verziou a tagom wheelu.
Značka `*` označuje balík uvedený v súbore požiadaviek. Ostatné balíky boli
pridané ako závislosti.

Blokujúca položka označená značkou `(needed by <package>)` je závislosť, na ktorú pip narazil cez
iný balík. Poznámka pipu o preskočených vydaniach neuvádza, ku ktorému projektu
patrí každé vydanie, preto kontrolór túto poznámku nepoužíva pri takej blokujúcej položke
ani pri žiadnej blokujúcej položke nájdenej pri spustení s viacerými požiadavkami. Uvádza
`no-wheel` túto informáciu, pokiaľ pip sám neoznámi, že balík vyžaduje inú
verziu Pythonu. Kontrolór použije poznámku iba vtedy, keď sa pipu pýta na jednu požiadavku
samostatne. Preto `--no-diagnose`, ktorá vynecháva tieto spustenia s jednou požiadavkou,
zobrazuje balík, ktorého najnovšie vydanie vyžaduje iný Python, ako `no-wheel`.

Ak chcete získať úplný obraz pre jeden Python, skontrolujte súbor požiadaviek priamo:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Ak chcete vyplniť maticu viacerých verzií Pythonu a platforiem ((trvá to chvíľu;
`--record` uloží každú bunku a `--reuse` preskočí už uložené bunky):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Použite `--list` na zobrazenie všetkých sád požiadaviek, platforiem a konfigurácií.

## Ako to funguje

Pre každú bunku ((jedna sada požiadaviek, jeden Python, jedna platforma)) kontrolór spustí

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

a prečíta JSON report z výstupu pipu. Nič sa neinštaluje a
report ((ktorý obsahuje adresy na stiahnutie)) sa skráti v pamäti, takže tieto
adresy sa nikdy nezapíšu do súboru.

- **Prečo je to lacné:** index poskytuje metadáta balíkov, takže pip nemusí
  sťahovať veľké wheely, aby ich mohol vyriešiť.
- **Prečo `--only-binary=:all:`:** kurz nemá kompilovať balíky na
  počítači študenta. Balík, ktorý má iba zdrojové vydanie, sa počíta ako „bez wheelu“.
- **Značky prostredia:** kontrolór oznámi pipu, ktoré `sys_platform`,
  `os_name` a podobné hodnoty platia pre cieľovú platformu. Prepísať možno iba značky
  uvedené v `allowed_marker_overrides` .
- **Preskočené riadky:** ak je vlastná značka riadka pre cieľový Python nepravdivá (napríklad
  pri `foundry-local-sdk>=2.5.0; python_version < "3.15"` kontrole vo verzii 3.15),
  pip preskočí riadok bez akejkoľvek chyby. Kontrolór vypíše upozornenie `note:` pre každý
  preskočený riadok, takže značka nemôže náhodou skryť chýbajúci wheel. Ak chcete, aby
  pip zlyhal s jasnou chybou, ponechajte jednoduchú minimálnu verziu a značku vynechajte.
- **Hľadanie vinníka:** keď zlyhá celý súbor, kontrolór otestuje každú
  požiadavku samostatne, odstráni tie, ktoré zlyhajú, a znova vyrieši zvyšné.
  Tak môže jedno spustenie sady uviesť viacero blokujúcich položiek (a skutočný konflikt
  odlíšiť od chýbajúceho wheelu).
- **Predbežné vydania:** ak možno nainštalovať iba predbežné vydanie, stav
  je `NO WHEEL` pokiaľ sada nepožaduje `pre` vo `lanes.json`.

### Platformy

| Názov v `lanes.json` | Význam |
|---|---|
| `win_amd64` | Windows na x86-64. |
| `manylinux2014_x86_64` | Linux so značkou wheelu pre najstaršiu bežnú verziu. |
| `manylinux_2_28_x86_64` | Linux s aktuálnym glibc. Použite túto platformu pre linuxové sady: NumPy 2.3 a novšie vydávajú iba `manylinux_2_27` a `manylinux_2_28` wheely, preto `manylinux2014_x86_64` pre ne zobrazuje nesprávny výsledok „bez wheelu“. |
| `macosx_14_0_arm64` | macOS na Apple silicon. |

## Zmena sady

Všetko sa nachádza v `lanes.json`.

1. Ak chcete pridať sadu požiadaviek, pridajte záznam pod `requirement_sets`. Nasmerujte ho
   na súbor (`"file": "requirements.txt"`), na `pip:` zoznam z conda súboru
   (`"file": "environment.yml", "section": "pip"`)alebo uveďte riadky priamo
   (`"inline": ["numpy>=2"]`).
2. Ak ju chcete použiť v sade, pridajte jej názov do `sets`. Tieto sady sa musia vyriešiť.
3. Ak chcete zaznamenať známy problém, presuňte sadu do `expected_fail` spolu s
   balíkmi a dôvodom v rozsahu aspoň jednej vety:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Znova spustite sadu. Keď sa blokujúca položka vyrieši, zobrazí sa `UNEXPECTED-PASS`,
   čo je signál na aktualizáciu `lanes.json` a plánu.

## Zaznamenanie spustení pre testy

Fixtures obsahujú odpovede resolvera so všetkými odstránenými adresami. Pri každom spustení pipu
fixture uchováva riadky požiadaviek, návratový kód, chybový text pipu a
skrátený report: názov balíka, verziu, názov súboru wheelu a informáciu, či bol balík
požadovaný, stiahnutý alebo obmedzený značkou `Requires-Python`. Nikdy neuchováva adresu na stiahnutie,
hash súboru, adresu indexu ani lokálnu cestu. Zaznamenajte ich znova
po zmene `lanes.json` alebo súboru požiadaviek:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Opätovné prehratie bez pipu alebo pripojenia k sieti:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Fixture je „zastaraný“, keď sa zmenili riadky požiadaviek, verzia Pythonu,
platforma alebo prepísané značky. Kontrolór to oznámi namiesto toho, aby
hádat.

## Spustenie testov

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Testy fungujú offline. Kontrolujú aj to, či žiadny distribuovaný súbor neobsahuje URL,
odkaz na stiahnutie, hash súboru ani lokálnu cestu.

## Čo vám kontrolór nedokáže povedať

- **Balíky Conda.** `pytorch`, `torchvision` a `opencv` v conda súboroch
  nie sú balíkmi pipu a nekontrolujú sa. Sada
  `conda-pins-proxy` iba zisťuje, či pip dokáže vyriešiť tie isté pripnuté verzie
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` a podobne). Zostavenia conda
  sú oddelené, preto považujte túto sadu za vodidlo, nie za dôkaz.
- **Či kód funguje.** Vyriešená sada môže napriek tomu zlyhať pri importe alebo počas
  behu. Použite `etc/notebook-tests` na spustenie notebookov.
- **Pôvodný zdroj.** Výsledok opisuje index balíkov, ktorý je nastavený vo vašom
  pipu. Na inom indexe môže existovať novší wheel a index môže zaostávať
  za verejným registrom.
- **Verejné CI.** Runneri hostovaní GitHubom používajú verejný register. Úspešné spustenie
  tam ukazuje, čo poskytuje verejný register. Nedokazuje však, že index
  vo vašom počítači poskytuje tie isté súbory.
- **Balíky inštalované z Gitu.** Riadky požiadaviek s URL alebo cestami sú
  zámerne odmietnuté, aby súbor požiadaviek nemohol presmerovať kontrolór na iný index.

Ak spustenie predčasne zastavíte, odstráňte priečinok `.compat-check-work` , ktorý po ňom zostane,
alebo vyberte iné umiestnenie s `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vyhlásenie o zodpovednosti**:
Tento dokument bol preložený pomocou AI prekladateľskej služby [Co-op Translator](https://github.com/Azure/co-op-translator). Hoci sa snažíme o presnosť, vezmite prosím na vedomie, že automatické preklady môžu obsahovať chyby alebo nepresnosti. Pôvodný dokument v jeho natívnom jazyku by mal byť považovaný za autoritatívny zdroj. Pre kritické informácie sa odporúča profesionálny ľudský preklad. Nie sme zodpovední za žiadne nedorozumenia alebo nesprávne interpretácie vyplývajúce z použitia tohto prekladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->