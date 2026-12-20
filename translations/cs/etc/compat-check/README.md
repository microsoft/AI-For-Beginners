# Kontrola kompatibility Pythonu

Tento adresář slouží k zodpovězení jedné otázky před změnou verze Pythonu v
kurzu: **lze každý soubor požadavků v jedné větvi nainstalovat z wheelů pro
danou verzi Pythonu?**

Kontrola se dotazuje resolveru pipu. Nikdy nic neinstaluje, nic nevytváří
ze zdrojového kódu a nespouští kód notebooků. Počítač s jedinou verzí Pythonu
tak může posoudit Python 3.11, 3.12, 3.13, 3.14 a 3.15 v systému Windows a
Linuxu. Cílová verze Pythonu je pouze číslo, které se předá pipu.

> **Návrh k revizi správcem.** V tomto adresáři se nic nespouští v CI. Soubor
> workflow v `ci-draft/` je záměrně umístěn mimo `.github/` .

## Obsah adresáře

| Cesta | Účel |
|---|---|
| `check_lane.py` | Kontrolní nástroj. Používá pouze standardní knihovnu Pythonu. |
| `lanes.json` | Definice větví, sady požadavků, platformy a seznam očekávaných selhání. |
| `fixtures/` | Zaznamenaná spuštění resolveru, díky kterým testy a `--from-fixtures` fungují offline. |
| `tests/` | Offline testy jednotek. Nikdy nespouštějí pip. |
| `ci-draft/lane-checks.yml` | Návrh workflow GitHub Actions, není aktivní. |

## Spuštění větve

1. V kořenovém adresáři repozitáře vytvořte malé prostředí pro kontrolní nástroj. Použijte
   Python 3.10 nebo novější: testy jednotek procházejí v Pythonu 3.10, 3.11, 3.12, 3.13, 3.14
   a 3.15; starší verze nebyly vyzkoušeny. Python dané větve nemusí být
   nainstalován.

   ```powershell
   python -m venv .venv-compat
   ```

   V systému Linux nebo macOS použijte `python3 -m venv .venv-compat`a spusťte
   `./.venv-compat/bin/python` všude tam, kde níže uvedené příkazy obsahují
   `.\.venv-compat\Scripts\python.exe`. Kontrolní nástroj potřebuje volbu pipu `--report`
   a byl testován pouze s pipem 26.1 a 26.3, proto použijte pip 26 nebo novější.

2. Zkontrolujte jednu větev nebo všechny:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. U každého souboru požadavků si přečtěte stavový řádek (viz tabulka níže).
   Návratový kód je `0` pokud se vyřeší všechny soubory nebo jde o očekávané selhání, `1`
   pokud kontrola větve selhala, a `2` pokud je něco v nepořádku s nástrojem,
   indexem nebo `lanes.json`. `2` Není důkazem o dané větvi: spusťte kontrolu znovu.

pip čte index balíčků z **vlastní konfigurace pipu**. Kontrolní nástroj
nepřijímá volbu indexu, nikdy nevypisuje adresu indexu a nikdy ji
nezapisuje do souboru. Do žádného souboru v tomto adresáři nepřidávejte adresu indexu, token ani přihlašovací údaje.
Do žádného souboru v tomto adresáři nepřidávejte adresu indexu, token ani přihlašovací údaje.

## Čtení výsledku

| Stav | Význam |
|---|---|
| `RESOLVES` | pip našel wheel pro každý balíček v této verzi Pythonu a na této platformě. |
| `NO WHEEL FOR <platform>` | Alespoň jeden požadavek nemá instalovatelný wheel. Řádky blokujících balíčků uvádějí název balíčku, verzi a důvod (například `Requires-Python`, pro tento tag není k dispozici wheel nebo je dostupné pouze předběžné vydání). |
| `CONFLICT` | Každý balíček má wheel, ale nelze současně splnit všechny připnuté verze. Konfliktní balíčky jsou uvedeny. |
| `EXPECTED-FAIL` | Sada selhává tak, jak `lanes.json` má, a důvod je vypsán. |
| `UNEXPECTED-PASS` | Sadu, která je uvedena jako očekávané selhání, lze nyní vyřešit. Odeberte ji z `expected_fail` a oslavte to. |
| `ERROR` | Došlo k problému s nástrojem nebo indexem (vypršení časového limitu, chyba HTTP). Spusťte kontrolu znovu. |

Tabulka balíčků uvádí každý vyřešený balíček včetně verze a tagu wheelu.
Značka `*` označuje balíček uvedený v souboru požadavků. Ostatní balíčky byly
načteny jako závislosti.

Blokující položka označená `(needed by <package>)` je závislost, kterou pip splnil prostřednictvím
jiného balíčku. Poznámka pipu o přeskočených vydáních neuvádí projekt, ke kterému
jednotlivá vydání patří, proto kontrolní nástroj tuto poznámku nepoužívá pro takovou blokující položku
ani pro žádnou blokující položku nalezenou při kontrole několika požadavků. Uvádí
`no-wheel` pokud pip sám neřekne, že balíček vyžaduje jinou
verzi Pythonu. Kontrolní nástroj používá tuto poznámku pouze tehdy, když se pipu dotazuje na jediný požadavek
samostatně. Proto `--no-diagnose`, která tyto kontroly jednotlivých požadavků vynechává,
zobrazuje balíček, jehož nejnovější vydání vyžaduje jinou verzi Pythonu, jako `no-wheel`.

Chcete-li získat úplný přehled pro jednu verzi Pythonu, zkontrolujte soubor požadavků přímo:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Chcete-li vyplnit matici několika verzí Pythonu a platforem (chvíli to trvá;
`--record` uloží každou buňku a `--reuse` přeskočí již uložené buňky):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Pomocí `--list` zobrazíte všechny sady požadavků, platformy a větve.

## Jak to funguje

Pro každou buňku (jednu sadu požadavků, jednu verzi Pythonu a jednu platformu) kontrolní nástroj spustí

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

a načte JSON report z výstupu pipu. Nic se neinstaluje a
report (který obsahuje adresy ke stažení) se v paměti ořízne, takže tyto
adresy se nikdy nedostanou do souboru.

- **Proč je to nenáročné:** index poskytuje metadata balíčků, takže pip nemusí při řešení
  stahovat velké wheely.
- **Proč `--only-binary=:all:`:** by kurz neměl na počítači
  studujícího kompilovat balíčky. Balíček, který má pouze zdrojové vydání, se počítá jako „bez wheelu“.
- **Značky prostředí:** Kontrolní nástroj předá pipu hodnoty `sys_platform`,
  `os_name` a podobné hodnoty, které platí pro cílovou platformu. Přepsat lze pouze značky
  uvedené v `allowed_marker_overrides` .
- **Přeskočené řádky:** Pokud je vlastní značka řádku pro cílovou verzi Pythonu nepravdivá (například
  příklad `foundry-local-sdk>=2.5.0; python_version < "3.15"` zkontrolovaný v Pythonu 3.15),
  pip řádek bez chyby přeskočí. Kontrolní nástroj vypíše `note:` pro každý
  přeskočený řádek, takže značka nemůže náhodou skrýt chybějící wheel. Aby
  pip selhal s jasnou chybou, ponechte dolní mez bez podmínky a značku vynechte.
- **Hledání příčiny:** Pokud selže celý soubor, kontrolní nástroj otestuje každý
  požadavek samostatně, odebere ty, které selžou, a znovu vyřeší zbytek.
  Tak může jedno spuštění větve uvést několik blokujících položek (a skutečný konflikt
  odlišit od chybějícího wheelu).
- **Předběžná vydání:** Pokud lze nainstalovat pouze předběžné vydání, stav
  je `NO WHEEL` pokud sada nepožaduje `pre` v `lanes.json`.

### Platformy

| Název v `lanes.json` | Význam |
|---|---|
| `win_amd64` | Windows pro x86-64. |
| `manylinux2014_x86_64` | Linux s nejstarším běžným tagem wheelu. |
| `manylinux_2_28_x86_64` | Linux s aktuální verzí glibc. Použijte tuto možnost pro linuxové větve: NumPy 2.3 a novější vydávají pouze wheely `manylinux_2_27` a `manylinux_2_28` takže `manylinux2014_x86_64` zobrazuje chybné výsledky „bez wheelu“. |
| `macosx_14_0_arm64` | macOS na Apple Silicon. |

## Změna větve

Vše je uloženo v `lanes.json`.

1. Chcete-li přidat sadu požadavků, přidejte položku pod `requirement_sets`. Odkazujte ji
   na soubor (`"file": "requirements.txt"`), na `pip:` seznam v souboru conda
   (`"file": "environment.yml", "section": "pip"`)nebo vypište řádky přímo
   (`"inline": ["numpy>=2"]`).
2. Chcete-li ji použít ve větvi, přidejte její název do `sets`větve. Tyto sady se musí dát vyřešit.
3. Chcete-li zaznamenat známý problém, přesuňte sadu do `expected_fail` spolu s
   balíčky a důvodem o délce alespoň jedné věty:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Spusťte větev znovu. Když se blokující položka vyřeší, zobrazí se `UNEXPECTED-PASS`,
   což je signál k aktualizaci `lanes.json` a plánu.

## Záznam spuštění pro testy

Testovací případy obsahují odpovědi resolveru se všemi odstraněnými adresami. Pro každé spuštění pipu
testovací případ uchovává řádky požadavků, návratový kód, chybový text pipu a
oříznutý report: název balíčku, verzi, název souboru wheelu a informaci, zda byl
vyžádán, stažen z distribuce nebo omezen značkou `Requires-Python`. Nikdy neuchovává adresu ke stažení,
hash souboru, adresu indexu ani místní cestu. Po změně
nebo souboru požadavků `lanes.json` záznamy pořiďte znovu:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Přehrání bez pipu a sítě:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Testovací případ je „zastaralý“, pokud se změnily řádky požadavků, verze
Pythonu, platforma nebo přepsané značky. Kontrolní nástroj to oznámí místo toho, aby
hádat.

## Spuštění testů

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Testy fungují offline. Ověřují také, že žádný distribuovaný soubor neobsahuje URL,
odkaz ke stažení, hash souboru ani místní cestu.

## Co vám kontrolní nástroj neřekne

- **Balíčky Conda.** `pytorch`, `torchvision` a `opencv` v souborech conda
  nejsou balíčky pipu, a proto se nekontrolují. Sada
  `conda-pins-proxy` pouze ověřuje u pipu stejné připnuté verze
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` a podobně). Sestavení conda
  jsou samostatná, proto tuto sadu považujte za vodítko, nikoli za důkaz.
- **Zda kód funguje.** Vyřešená sada může přesto selhat při importu nebo za běhu
  . Použijte `etc/notebook-tests` ke spuštění notebooků.
- **Skutečnost u upstreamu.** Výsledek popisuje index balíčků, který má pip
  nastavený. Na jiném indexu může být dostupný novější wheel a index
  může zaostávat za veřejným registrem.
- **Veřejné CI.** Běhová prostředí hostovaná GitHubem používají veřejný registr. Úspěšné spuštění
  tam ukazuje, co poskytuje veřejný registr. Nedokazuje, že index
  ve vašem počítači poskytuje stejné soubory.
- **Balíčky instalované z Gitu.** Řádky požadavků s URL nebo cestami jsou
  záměrně odmítnuty, takže soubor požadavků nemůže přesměrovat kontrolní nástroj na jiný index.

Pokud běh předčasně zastavíte, odstraňte adresář `.compat-check-work` který po sobě zanechá,
nebo zvolte jiné umístění pomocí `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Prohlášení o omezení odpovědnosti**:
Tento dokument byl přeložen pomocí AI překladatelské služby [Co-op Translator](https://github.com/Azure/co-op-translator). Přestože usilujeme o co největší přesnost, mějte prosím na paměti, že automatizované překlady mohou obsahovat chyby nebo nepřesnosti. Originální dokument v jeho mateřském jazyce by měl být považován za autoritativní zdroj. Pro kritické informace se doporučuje profesionální lidský překlad. Nejsme odpovědní za jakékoli nedorozumění nebo nesprávné interpretace vzniklé použitím tohoto překladu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->