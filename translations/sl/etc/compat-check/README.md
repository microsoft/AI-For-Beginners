# Preverjevalnik združljivosti Pythona

To mapo uporabite za odgovor na eno vprašanje, preden spremenite različico Pythona v
tečaju: **ali je mogoče vsako datoteko z zahtevami v naboru namestiti iz paketov wheel za
ta Python?**

Preverjevalnik poizve pri razreševalniku pip. Nikoli ne namesti paketa, ne prevede
ničesar iz izvorne kode in ne zažene kode zvezkov. Prenosnik z eno različico Pythona
lahko zato preveri Python 3.11, 3.12, 3.13, 3.14 in 3.15 v sistemih Windows in
Linux. Ciljni Python je samo številka, ki jo podamo pipu.

> **Osnutek za pregled vzdrževalca.** V tej mapi se nič ne izvaja v CI. Potek dela
> v `ci-draft/` je namenoma shranjen zunaj `.github/` .

## Kaj je v tej mapi

| Pot | Namen |
|---|---|
| `check_lane.py` | Preverjevalnik. Uporablja samo standardno knjižnico Pythona. |
| `lanes.json` | Definicije naborov, nizi zahtev, platforme in seznam pričakovanih neuspehov. |
| `fixtures/` | Zabeleženi zagoni razreševalnika, da lahko testi in `--from-fixtures` delujejo brez povezave. |
| `tests/` | Enotni testi brez povezave. Nikoli ne zaženejo pip. |
| `ci-draft/lane-checks.yml` | Osnutek poteka dela GitHub Actions, ki ni aktiven. |

## Zaženite nabor

1. V korenski mapi repozitorija ustvarite majhno okolje za preverjevalnik. Uporabite
   Python 3.10 ali novejši: enotni testi delujejo v različicah 3.10, 3.11, 3.12, 3.13, 3.14
   in 3.15, starejše različice pa niso bile preizkušene. Pythona za nabor ni treba
   namestiti.

   ```powershell
   python -m venv .venv-compat
   ```

   V Linuxu ali macOS uporabite `python3 -m venv .venv-compat`, nato zaženite
   `./.venv-compat/bin/python` povsod, kjer spodnji ukazi navajajo
   `.\.venv-compat\Scripts\python.exe`. Preverjevalnik potrebuje možnost `--report`
   in je bil preizkušen samo s pip 26.1 in 26.3, zato uporabite pip 26 ali novejši.

2. Preverite en nabor ali vse:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Za vsako datoteko z zahtevami preberite vrstico stanja ((glejte spodnjo tabelo)). Izhodna
   koda je `0` če se razrešijo vse datoteke ali gre za pričakovani neuspeh, `1`
   če preverjanje nabora ni uspelo, in `2` če je kaj narobe z orodjem,
   indeksom ali `lanes.json`. `2` ni dokaz o naboru: zaženite znova.

pip bere indeks paketov iz **vaše konfiguracije pip**. Preverjevalnik
ne sprejema možnosti za indeks, nikoli ne izpiše naslova indeksa in ga nikoli
ne zapiše v datoteko. Naslova indeksa, žetona ali poverilnice ne dodajajte v nobeno
datoteko v tej mapi.

## Branje rezultatov

| Stanje | Pomen |
|---|---|
| `RESOLVES` | pip je za to različico Pythona in platformo našel paket wheel za vsak paket. |
| `NO WHEEL FOR <platform>` | Vsaj ena zahteva nima namestljivega paketa wheel. Vrstice z razlogi za blokado navajajo ime paketa, različico in razlog (na primer `Requires-Python`, za to oznako ni paketa wheel ali pa je na voljo samo predizdajna različica). |
| `CONFLICT` | Vsak paket ima paket wheel, vendar vseh določenih različic ni mogoče zadovoljiti hkrati. Navedeni so paketi, ki si nasprotujejo. |
| `EXPECTED-FAIL` | Nabor ne uspe, kot `lanes.json` naj bi, razlog pa je izpisan. |
| `UNEXPECTED-PASS` | Nabor, naveden kot pričakovani neuspeh, se zdaj razreši. Odstranite ga iz `expected_fail` in proslavite. |
| `ERROR` | Prišlo je do težave z orodjem ali indeksom (časovna omejitev, napaka HTTP). Poskusite znova. |

V tabeli paketov so navedeni vsi razrešeni paketi z njihovo različico in oznako wheel.
Oznaka `*` označuje paket, ki je naveden v datoteki z zahtevami. Ostali paketi so bili
dodani kot odvisnosti.

Blokator, označen z `(needed by <package>)` , je odvisnost, ki jo je pip določil prek
drugega paketa. Pipova opomba o preskočenih izdajah ne navaja, kateremu projektu pripada posamezna izdaja, zato preverjevalnik te opombe ne uporablja za tak blokator ali za kateri koli blokator, ki ga najde pri preverjanju več zahtev. Poročilo izpiše
za tak blokator ali za kateri koli blokator, ki ga najde pri preverjanju več zahtev. Poročilo izpiše
razen če pip sam pove, da paket potrebuje drugo različico
`no-wheel` Pythona. Preverjevalnik uporabi opombo samo, ko pri pipu preverja eno samo zahtevo
posamično. Zato
prikaže paket, katerega najnovejša izdaja potrebuje drugo različico Pythona, kot `--no-diagnose`ki preskoči te zagone z eno samo zahtevo,
kaže paket, katerega najnovejša izdaja potrebuje drugo različico Pythona, kot `no-wheel`.

Za popolno sliko za eno različico Pythona neposredno preverite datoteko z zahtevami:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Če želite izpolniti matriko z več različicami Pythona in platformami ((to traja nekaj časa;
`--record` shrani vsako celico, `--reuse` preskoči pa že shranjene celice):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Uporabite `--list` za prikaz vseh naborov zahtev, platform in konfiguracij.

## Kako deluje

Za vsako celico ((en nabor zahtev, ena različica Pythona, ena platforma)) preverjevalnik zažene

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

in iz izhoda pip prebere poročilo JSON. Nič se ne namesti,
poročilo ((ki vsebuje naslove za prenos)) pa se obreže v pomnilniku, zato ti
naslovi nikoli ne pridejo v datoteko.

- **Zakaj je poceni:** indeks ponuja metapodatke paketov, zato pip za njihovo razreševanje ne
  prenaša velikih paketov wheel.
- **Zakaj `--only-binary=:all:`:** tečaj ne bi smel prevajati paketov na
  prenosniku udeleženca. Paket, ki je na voljo samo kot izvorna izdaja, se šteje kot »ni paketa wheel«.
- **Označevalniki okolja:** preverjevalnik pove pipu, katere `sys_platform`,
  `os_name` in podobne vrednosti veljajo za ciljno platformo. Preglasiti je mogoče samo označevalnike,
  navedene v `allowed_marker_overrides` .
- **Preskočene vrstice:** Če je lastni označevalnik vrstice za ciljno različico Pythona neresničen ((na primer
  pri preverjanju `foundry-local-sdk>=2.5.0; python_version < "3.15"` različice 3.15)),
  , pip vrstico preskoči brez napake. Preverjevalnik izpiše sporočilo `note:` za vsako
  preskočeno vrstico, zato označevalnik po pomoti ne more prikriti manjkajočega paketa wheel. Če želite, da pip glasno opozori na napako, ohranite navadno spodnjo omejitev in označevalnika ne dodajajte.
  Če želite, da pip glasno opozori na napako, ohranite navadno spodnjo omejitev in označevalnika ne dodajajte.
- **Iskanje krivca:** Če odpove celotna datoteka, preverjevalnik preveri vsako
  zahtevo posebej, odstrani tiste, ki ne uspejo, in znova razreši preostale.
  Tako lahko en zagon nabora navede več blokatorjev (in kako se resnično nasprotje
  loči od manjkajočega paketa wheel.).
- **Predizdajne različice:** Če je mogoče namestiti samo predizdajno različico, je stanje
  razen `NO WHEEL` če nabor zahteva `pre` v `lanes.json`.

### Platforme

| Ime v `lanes.json` | Pomen |
|---|---|
| `win_amd64` | Windows na arhitekturi x86-64. |
| `manylinux2014_x86_64` | Linux z najstarejšo običajno oznako wheel. |
| `manylinux_2_28_x86_64` | Linux z aktualno različico glibc. To uporabite za nabore Linux: NumPy 2.3 in novejši objavljajo samo `manylinux_2_27` in `manylinux_2_28` pakete wheel, zato `manylinux2014_x86_64` prikazuje napačne rezultate »ni paketa wheel«. |
| `macosx_14_0_arm64` | macOS na računalnikih Apple silicon. |

## Spreminjanje nabora

Vse je v `lanes.json`.

1. Če želite dodati nabor zahtev, dodajte vnos pod `requirement_sets`. Usmerite ga
   na datoteko (`"file": "requirements.txt"`), na `pip:` seznamu datoteke conda
   (`"file": "environment.yml", "section": "pip"`)ali pa vrstice navedite neposredno.
   (`"inline": ["numpy>=2"]`).
2. Če ga želite uporabiti v naboru, dodajte njegovo ime v `sets`. Ti nabori se morajo razrešiti.
3. Če želite zabeležiti znano težavo, premaknite nabor v `expected_fail` z
   paketi in razlogom, dolgim vsaj en stavek:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Znova zaženite nabor. Ko blokator izgine, boste videli `UNEXPECTED-PASS`,
   , kar je znak, da je treba posodobiti `lanes.json` in načrt.

## Zabeležite zagone za teste

Testni primeri so odgovori razreševalnika z odstranjenimi vsemi naslovi. Za vsak zagon pip
testni primer vsebuje vrstice zahtev, izhodno kodo, besedilo napake pip in
obrezano poročilo: ime paketa, različico, ime datoteke wheel ter podatek, ali je bil paket
zahtevan, umaknjen ali omejen z `Requires-Python`. Nikoli ne vsebuje naslova za prenos,
zgoščene vrednosti datoteke, naslova indeksa ali lokalne poti. Po spremembi jih znova zabeležite
po spremembi `lanes.json` ali datoteke z zahtevami:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Ponovite brez pip ali omrežne povezave:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Testni primer je »zastarel«, če so se spremenile vrstice zahtev, različica Pythona,
platforma ali preglasitve označevalnikov. Preverjevalnik to pove, namesto da bi ugibal.
platforma ali preglasitve označevalnikov. Preverjevalnik to pove, namesto da bi ugibal.

## Zagon testov

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Testi delujejo brez povezave. Preverijo tudi, da nobena priložena datoteka ne vsebuje URL-ja,
povezave za prenos, zgoščene vrednosti datoteke ali lokalne poti.

## Česa preverjevalnik ne more povedati

- **Paketi Conda.** `pytorch`, `torchvision` in `opencv` v datotekah conda
  niso paketi pip in se ne preverjajo. Nabor
  `conda-pins-proxy` preverja samo iste določene različice paketov
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` in podobno). Zgradbe conda
  so ločene, zato ta nabor obravnavajte kot namig, ne kot dokaz.
- **Ali koda deluje.** Razrešen nabor lahko še vedno odpove pri uvozu ali med izvajanjem
  . Uporabite `etc/notebook-tests` za zagon zvezkov.
- **Resnica pri viru.** Rezultat opisuje indeks paketov, ki ga je pip
  nastavljen uporabljati. Novejši paket wheel je morda na voljo na drugem indeksu, indeks
  pa lahko zaostaja za javnim registrom.
- **Javni CI.** Izvajalniki na gostovanju GitHub uporabljajo javni register. Uspešen zagon
  tam pokaže, kaj ponuja javni register. Ne dokazuje pa, da indeks
  na vašem računalniku ponuja iste datoteke.
- **Paketi, ki se namestijo iz Git.** Vrstice zahtev z URL-ji ali potmi so
  namerno zavrnjene, zato datoteka z zahtevami preverjevalnika ne more usmeriti na drug indeks.

Če predčasno ustavite zagon, izbrišite mapo `.compat-check-work` ki jo pusti
za seboj, ali izberite drugo mesto z `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Omejitev odgovornosti**:
Ta dokument je bil preveden z uporabo AI prevajalske storitve [Co-op Translator](https://github.com/Azure/co-op-translator). Čeprav si prizadevamo za natančnost, vas prosimo, da upoštevate, da avtomatizirani prevodi lahko vsebujejo napake ali netočnosti. Izvirni dokument v njegovem izvirnem jeziku je treba obravnavati kot avtoritativni vir. Za kritične informacije je priporočljiv strokovni človeški prevod. Ne odgovarjamo za morebitna nesporazume ali napačne interpretacije, ki izhajajo iz uporabe tega prevoda.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->