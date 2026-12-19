# Python-kompatibilitás ellenőrzője

A mappában található eszközzel egy kérdésre kaphat választ, mielőtt módosítja a Python verzióját
a kurzusban: **telepíthető-e egy sáv összes követelményfájlja wheel-csomagokból
az adott Python-verzión?**

Az ellenőrző a pip függőségfeloldóját használja. Soha nem telepít csomagot, nem fordít
semmit forrásból, és nem futtat notebookkódot. Így egyetlen Python-verzióval rendelkező laptopról is
ellenőrizhető a Python 3.11, 3.12, 3.13, 3.14 és 3.15 Windows és
Linux rendszeren. A célzott Python-verzió csupán egy szám, amelyet a pip megkap.

> **Tervezet a karbantartói felülvizsgálathoz.** Ebben a mappában semmi sem fut a CI-ben. A
> következő helyen lévő munkafolyamatot: `ci-draft/` szándékosan ezen kívül tartjuk: `.github/` .

## A mappa tartalma

| Útvonal | Cél |
|---|---|
| `check_lane.py` | Az ellenőrző. Csak a Python szabványos könyvtárát használja. |
| `lanes.json` | Sávdefiníciók, követelményhalmazok, platformok és a várt hibák listája. |
| `fixtures/` | Rögzített függőségfeloldási futások, hogy a tesztek és a `--from-fixtures` offline is működjenek. |
| `tests/` | Offline egységtesztek. Soha nem indítják el a pipet. |
| `ci-draft/lane-checks.yml` | Tervezett, nem aktív GitHub Actions-munkafolyamat. |

## Sáv ellenőrzése

1. A tároló gyökérkönyvtárából hozzon létre egy kis környezetet az ellenőrzőnek. Használjon
   Python 3.10-et vagy újabbat: az egységtesztek 3.10, 3.11, 3.12, 3.13, 3.14
   és 3.15 alatt sikeresek, régebbi verziókat nem próbáltunk. A sáv Python-verzióját nem kell
   telepíteni.

   ```powershell
   python -m venv .venv-compat
   ```

   Linuxon vagy macOS-en használja ezt: `python3 -m venv .venv-compat`, és futtassa ezt:
   `./.venv-compat/bin/python` mindenütt, ahol az alábbi parancsok ezt mutatják:
   `.\.venv-compat\Scripts\python.exe`. Az ellenőrzőnek szüksége van a pip `--report`
   opciójára, és csak a pip 26.1 és 26.3 verziójával teszteltük, ezért használjon pip 26-ot vagy újabbat.

2. Ellenőrizzen egy sávot vagy az összeset:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Olvassa el az egyes követelményfájlok állapotsorát (lásd az alábbi táblázatot). A
   kilépési kód `0` , ha minden fájl feloldható, vagy várt hibáról van szó, `1`
   , ha egy sáv ellenőrzése sikertelen, és `2` , ha probléma van az eszközzel,
   az indexszel vagy ezzel: `lanes.json`. A `2` nem bizonyít semmit a sávról: futtassa újra az ellenőrzést.

A pip a csomagindexet innen olvassa: **a saját pip-konfigurációja**. Az ellenőrző
nem fogad el indexopciót, soha nem írja ki az index címét, és soha
nem menti fájlba. Ne adjon indexcímet, tokent vagy hitelesítő adatot
a mappa egyetlen fájljához sem.

## Az eredmény értelmezése

| Állapot | Jelentés |
|---|---|
| `RESOLVES` | A pip minden csomaghoz talált wheel-csomagot ezen a Python-verzión és platformon. |
| `NO WHEEL FOR <platform>` | Legalább egy követelményhez nincs telepíthető wheel-csomag. Az akadályokat jelző sorok megnevezik a csomagot, a verziót és az okot (például `Requires-Python`, nincs wheel ehhez a címkéhez, vagy csak kiadásra jelölt verzió érhető el). |
| `CONFLICT` | Minden csomaghoz van wheel, de a rögzített verziók nem teljesíthetők egyszerre. Az ütköző csomagok meg vannak nevezve. |
| `EXPECTED-FAIL` | A halmaz sikertelen, ahogy azt a `lanes.json` előírja, és az ok is megjelenik. |
| `UNEXPECTED-PASS` | Egy várt hibaként felsorolt halmaz most feloldható. Távolítsa el innen: `expected_fail` , és ünnepeljen. |
| `ERROR` | Probléma lépett fel az eszközzel vagy az indexszel (időtúllépés, HTTP-hiba). Futtassa újra. |

A csomagtáblázat minden feloldott csomagot felsorol a verziójával és wheel-címkéjével együtt.
A `*` jelöli a követelményfájlban szereplő csomagokat. A többi
függőségként került be.

A `(needed by <package>)` jelölésű akadály olyan függőség, amellyel a pip
egy másik csomagon keresztül találkozott. A pip kihagyott kiadásokról szóló megjegyzése nem nevezi meg,
hogy az egyes kiadások melyik projekthez tartoznak, ezért az ellenőrző nem használja ezt a megjegyzést ilyen akadálynál,
sem akkor, ha az akadályt több követelmény együttes futtatásakor találja. Ilyenkor
`no-wheel` értéket jelent, kivéve, ha maga a pip jelzi, hogy a csomag másik
Python-verziót igényel. Az ellenőrző csak akkor használja a megjegyzést, ha a pipet
egyetlen követelményről kérdezi. Ezért a `--no-diagnose`, amely kihagyja ezeket az egykövetelményes futásokat,
így jeleníti meg azt a csomagot, amelynek legújabb kiadása másik Python-verziót igényel: `no-wheel`.

Egy Python-verzió teljes képéhez ellenőrizzen közvetlenül egy követelményfájlt:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Több Python-verzió és platform mátrixának kitöltéséhez (ez eltart egy ideig; a
`--record` minden cellát ment, a `--reuse` pedig kihagyja a már mentett cellákat):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Használja ezt: `--list` az összes követelményhalmaz, platform és sáv megtekintéséhez.

## Működés

Az ellenőrző minden cellához (egy követelményhalmaz, egy Python-verzió, egy platform) futtatja a következőt:

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

majd beolvassa a JSON-jelentést a pip kimenetéből. Semmi sem települ, és a
jelentést (amely letöltési címeket tartalmaz) a memóriában szűkíti le, így ezek
a címek soha nem kerülnek fájlba.

- **Miért erőforrás-takarékos:** az index kiszolgálja a csomagok metaadatait, így a pipnek nem kell
  nagy wheel-csomagokat letöltenie a függőségfeloldáshoz.
- **Miért `--only-binary=:all:`:** a kurzus során nem szabad csomagokat fordítani a
  tanuló laptopján. Az a csomag, amelynek csak forráskiadása van, wheel nélkülinek számít.
- **Környezeti markerek:** az ellenőrző közli a pippel, hogy a `sys_platform`,
  `os_name` és a hasonló értékek közül melyek érvényesek a célplatformra. Csak az itt
  felsorolt markerek bírálhatók `allowed_marker_overrides` felül:
- **Kihagyott sorok:** ha egy sor saját markere hamis a célzott Python-verzión (például
  a `foundry-local-sdk>=2.5.0; python_version < "3.15"` 3.15-ön ellenőrizve),
  a pip hiba nélkül kihagyja a sort. Az ellenőrző minden `note:` kihagyott sorhoz kiír egy
  jelzést, így egy marker nem rejtheti el véletlenül a hiányzó wheelt. Ahhoz, hogy
  a pip egyértelmű hibát adjon, tartson meg egy egyszerű alsó verziókorlátot, és hagyja el a markert.
- **A probléma forrásának megtalálása:** ha egy teljes fájl ellenőrzése sikertelen, az ellenőrző minden
  követelményt külön tesztel, eltávolítja a sikerteleneket, majd újra feloldja a többit.
  Így nevezhet meg egyetlen sávellenőrzés több akadályt (és így különíthető el egy valódi ütközés
  a hiányzó wheeltől).
- **Kiadásra jelölt verziók:** ha csak előzetes kiadás telepíthető, az állapot
  lesz, kivéve, ha a halmaz `NO WHEEL` értéket kér itt: `pre` a következőben: `lanes.json`.

### Platformok

| Név itt: `lanes.json` | Jelentése |
|---|---|
| `win_amd64` | Windows x86-64 architektúrán. |
| `manylinux2014_x86_64` | Linux a legrégebbi általános wheel-címkével. |
| `manylinux_2_28_x86_64` | Linux aktuális glibc-verzióval. Linux-sávokhoz ezt használja: a NumPy 2.3 és újabb verziói csak `manylinux_2_27` és `manylinux_2_28` wheel-csomagokat tesznek közzé, így a `manylinux2014_x86_64` tévesen hiányzó wheelt jelez ezeknél. |
| `macosx_14_0_arm64` | macOS Apple silicon architektúrán. |

## Sáv módosítása

Minden itt található: `lanes.json`.

1. Követelményhalmaz hozzáadásához hozzon létre egy bejegyzést itt: `requirement_sets`. Mutasson vele
   egy fájlra (`"file": "requirements.txt"`), egy conda-fájl `pip:` listájára
   (`"file": "environment.yml", "section": "pip"`), vagy sorolja fel közvetlenül a sorokat
   (`"inline": ["numpy>=2"]`).
2. Ha egy sávban használni szeretné, adja hozzá a nevét a sáv következő eleméhez: `sets`. Ezeknek a halmazoknak feloldhatónak kell lenniük.
3. Ismert probléma rögzítéséhez helyezze át a halmazt ide: `expected_fail` , megadva az
   érintett csomagokat és a legalább egy mondatos indoklást:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Futtassa újra a sáv ellenőrzését. Amikor egy akadály megszűnik, ez jelenik meg: `UNEXPECTED-PASS`,
   ami azt jelzi, hogy frissíteni kell ezt: `lanes.json` és a tervet.

## Futások rögzítése a tesztekhez

A tesztadatok a függőségfeloldó válaszai az összes cím eltávolítása után. Minden pip-
futáshoz megőrzik a követelménysorokat, a kilépési kódot, a pip hibaüzenetét és
egy szűkített jelentést: a csomag nevét, verzióját, a wheel fájlnevét, valamint azt, hogy
kérték-e, visszavonták-e, vagy korlátozza-e a `Requires-Python`. Soha nem őriznek meg letöltési
címet, fájlkivonatot, indexcímet vagy helyi elérési utat. Rögzítse őket újra
ennek módosítása után: `lanes.json` vagy egy követelményfájl módosítása után:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Visszajátszás pip és hálózat nélkül:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

A tesztadat elavult, ha a követelménysorok, a Python-verzió, a
platform vagy a markerek felülbírálása megváltozott. Az ellenőrző ezt jelzi ahelyett, hogy
találgatna.

## A tesztek futtatása

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

A tesztek offline futnak. Azt is ellenőrzik, hogy a mellékelt fájlok egyike sem tartalmaz URL-t,
letöltési hivatkozást, fájlkivonatot vagy helyi elérési utat.

## Amit az ellenőrző nem tud megállapítani

- **Conda-csomagok.** `pytorch`, `torchvision` és `opencv` a conda-fájlokban
  nem pip-csomagok, ezért az ellenőrző nem vizsgálja őket. A
  `conda-pins-proxy` halmaz csak ugyanazokról a rögzített verziókról kérdezi a pipet
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` és így tovább). A conda
  buildjei különállók, ezért ezt a halmazt támpontnak tekintse, ne bizonyítéknak.
- **Fut-e a kód.** Egy feloldott halmaz importáláskor vagy futás
  közben még meghiúsulhat. Használja ezt: `etc/notebook-tests` a notebookok futtatásához.
- **A forrásnál elérhető tényleges állapot.** Az eredmény azt a csomagindexet írja le, amelynek használatára a pip
  konfigurálva van. Másik indexen újabb wheel is létezhet, és egy index
  lemaradhat a nyilvános csomagjegyzékhez képest.
- **Nyilvános CI.** A GitHub által üzemeltetett futtatók a nyilvános csomagjegyzéket használják. Az ottani sikeres futás
  azt mutatja, hogy mit szolgál ki a nyilvános csomagjegyzék. Nem bizonyítja, hogy
  a saját gépén használt index ugyanazokat a fájlokat szolgálja ki.
- **Gitből települő csomagok.** Az URL-t vagy elérési utat tartalmazó követelménysorokat az eszköz
  szándékosan elutasítja, így egy követelményfájl nem küldheti az ellenőrzőt másik indexre.

Ha idő előtt leállít egy futást, törölje az általa hátrahagyott `.compat-check-work` mappát,
vagy válasszon másik helyet ezzel: `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Jogi nyilatkozat**:
Ez a dokumentum az AI fordítási szolgáltatás, a [Co-op Translator](https://github.com/Azure/co-op-translator) segítségével készült. Bár az pontosságra törekszünk, kérjük, vegye figyelembe, hogy az automatikus fordítások hibákat vagy pontatlanságokat tartalmazhatnak. Az eredeti dokumentum az anyanyelvén tekintendő hiteles forrásnak. Fontos információk esetén professzionális emberi fordítást javasolunk. Nem vállalunk felelősséget semmilyen félreértésért vagy téves értelmezésért, amely ebből a fordításból ered.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->