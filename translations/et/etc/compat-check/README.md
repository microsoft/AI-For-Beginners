# Pythoni ühilduvuse kontrollija

Kasuta seda kausta, et vastata ühele küsimusele enne Pythoni versiooni muutmist
kursusel: **kas raja iga nõuete faili saab wheel-pakettidest installida, kui kasutatakse
seda Pythoni versiooni??**

Kontrollija kasutab pipi sõltuvuste lahendajat. See ei installi kunagi pakette, ei ehita
midagi lähtekoodist ega käivita märkmikufailide koodi. Seega saab ka ainult ühe Pythoniga sülearvuti
kontrollida Windowsis ja Linuxis Pythoni versioone 3.11, 3.12, 3.13, 3.14 ja
3.15. Siht-Python on lihtsalt number, millest pipile teada antakse.

> **Mustand hooldaja ülevaatuseks.** Miski selles kaustas ei käivitu CI-s. Töövoog
> failis `ci-draft/` hoitakse teadlikult väljaspool `.github/` seda.

## Selle kausta sisu

| Tee | Eesmärk |
|---|---|
| `check_lane.py` | Kontrollija. See kasutab ainult Pythoni standardteeki. |
| `lanes.json` | Radade määratlused, nõuete kogumid, platvormid ja eeldatavate tõrgete loend. |
| `fixtures/` | Salvestatud sõltuvuste lahendamise käivitused, et testid ja `--from-fixtures` töötaksid võrguühenduseta. |
| `tests/` | Võrguühenduseta ühiktestid. Need ei käivita kunagi pipi. |
| `ci-draft/lane-checks.yml` | GitHub Actionsi töövoo mustand, pole aktiivne. |

## Raja käivitamine

1. Loo hoidla juurkaustas kontrollija jaoks väike keskkond. Kasuta
   Pythonit 3.10 või uuemat: ühiktestid läbivad versioonides 3.10, 3.11, 3.12, 3.13, 3.14
   ja 3.15; vanemaid versioone pole proovitud. Raja Pythonit ei pea olema
   installitud.

   ```powershell
   python -m venv .venv-compat
   ```

   Linuxis või macOS-is kasuta `python3 -m venv .venv-compat`ja käivita
   `./.venv-compat/bin/python` seal, kus allolevates käskudes on
   `.\.venv-compat\Scripts\python.exe`. Kontrollija vajab pipi `--report`
   suvandit ja seda on testitud ainult pipi versioonidega 26.1 ja 26.3, seega kasuta pipi versiooni 26 või uuemat.

2. Kontrolli üht rada või neid kõiki:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Vaata iga nõuete faili olekurida (vaata allolevat tabelit). Väljumiskood on
   kui `0` kõik failid lahenevad või on oodatud tõrked, `1`
   kui raja kontroll ebaõnnestus, ja `2` kui tööriistaga on midagi valesti,
   registriga või `lanes.json`. Kood `2` ei tõenda raja kohta midagi: käivita kontroll uuesti.

pip loeb paketiregistrit **sinu enda pipi seadistusest**. Kontrollija
ei aktsepteeri registri suvandit, ei väljasta kunagi registri aadressi ega kirjuta seda
faili. Ära lisa sellesse kausta ühtegi registri aadressi, luba ega autentimisandmeid.
faili.

## Tulemuse lugemine

| Olek | Tähendus |
|---|---|
| `RESOLVES` | pip leidis selle Pythoni ja platvormi jaoks igale paketile wheel-paketi. |
| `NO WHEEL FOR <platform>` | Vähemalt ühel nõudel puudub installitav wheel-pakett. Blokeerija ridadel on kirjas pakett, versioon ja põhjus (näiteks `Requires-Python`, sellele märgendile vastava wheel-paketi puudumine või ainult väljalaskekandidaadi olemasolu). |
| `CONFLICT` | Kõigil pakettidel on wheel-pakett, kuid kõiki fikseeritud versioone ei saa korraga täita. Vastuolulised paketid nimetatakse. |
| `EXPECTED-FAIL` | Kogum ebaõnnestub, nagu `lanes.json` ütleb, ning põhjus kuvatakse. |
| `UNEXPECTED-PASS` | Kogum, mis on loetletud oodatava tõrkena, lahendub nüüd edukalt. Eemalda see `expected_fail` loendist ja tähista seda. |
| `ERROR` | Tööriista või paketiregistriga oli probleem (ajalõpp, HTTP-tõrge). Käivita uuesti. |

Pakettide tabelis on loetletud iga lahendatud pakett koos versiooni ja wheel-märgisega.
Märge `*` tähistab paketti, mis on nõuete failis kirjas. Ülejäänud paketid
lisati sõltuvustena.

Märkega `(needed by <package>)` tähistatud blokeerija on sõltuvus, mille pip leidis
mõne teise paketi kaudu. Pipi märkus vahele jäetud väljalasete kohta ei nimeta projekti, mille juurde
iga väljalase kuulub, seega ei kasuta kontrollija seda märkust sellise blokeerija puhul
ega ka ühegi blokeerija puhul, mille ta leiab mitme nõudega käivitamisel. Ta teatab
`no-wheel` sellest, välja arvatud juhul, kui pip ise ütleb, et pakett vajab teistsugust
Pythonit. Kontrollija kasutab seda märkust ainult siis, kui küsib pipilt ühe nõude kohta
eraldi. Seetõttu `--no-diagnose`, mis jätab need ühe nõudega käivitused vahele,
näitab paketi uusimat väljalaset, mis vajab teist Pythonit, olekuga `no-wheel`.

Ühe Pythoni kohta täieliku pildi saamiseks kontrolli nõuete faili otse:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Mitme Pythoni ja platvormi maatriksi täitmiseks (see võtab veidi aega;
`--record` salvestab iga lahtri ning `--reuse` jätab juba salvestatud lahtrid vahele):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Kasuta `--list` et näha kõiki nõuete kogumeid, platvorme ja radu.

## Kuidas see töötab

Iga lahtri puhul (üks nõuete kogum, üks Python, üks platvorm) käivitab kontrollija käsu

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

ja loeb pipi väljundist JSON-aruande. Midagi ei installita ning
aruanne (mis sisaldab allalaadimisaadresse) kärbitakse mälus, nii et need
aadressid ei jõua kunagi faili.

- **Miks see on soodne:** paketiregister pakub pakettide metaandmeid, nii et pip ei pea nende lahendamiseks
  suuri wheel-pakette alla laadima.
- **Miks `--only-binary=:all:`:** kursus ei tohiks pakette õppija
  sülearvutis kompileerida. Pakett, millel on ainult lähtekoodiga väljalase, loetakse „wheel-paketi puudumiseks“.
- **Keskkonnamarkerid:** kontrollija annab pipile teada, millised sihtplatvormi `sys_platform`,
  `os_name` ja muud sarnased väärtused kehtivad. Üle kirjutada saab ainult markerid, mis on
  loetletud failis `allowed_marker_overrides` .
- **Vahele jäetud read:** kui rea enda marker on siht-Pythoni puhul väär (näiteks
  kui `foundry-local-sdk>=2.5.0; python_version < "3.15"` kontrollitakse versiooni 3.15 puhul),
  jätab pip rea veata vahele. Kontrollija väljastab iga `note:` vahele jäetud rea kohta
  hoiatuse, nii et marker ei saa kogemata puuduolevat wheel-paketti varjata. Selleks et
  pip annaks vea, jäta lihtne alampiir ja ära kasuta markerit.
- **Süüdlase leidmine:** kui terve fail ebaõnnestub, kontrollib kontrollija iga
  nõuet eraldi, eemaldab ebaõnnestunud nõuded ja lahendab ülejäänud uuesti.
  Nii saab ühe raja käivitamisega nimetada mitu blokeerijat (ning päris vastuolu
  puuduolevast wheel-paketist eristada).
- **Väljalaskekandidaadid:** kui installida saab ainult eelväljalaske, on olek
  olek `NO WHEEL` välja arvatud juhul, kui kogum nõuab `pre` seda failis `lanes.json`.

### Platvormid

| Nimetus failis `lanes.json` | Mida see tähistab |
|---|---|
| `win_amd64` | Windows x86-64 arhitektuuril. |
| `manylinux2014_x86_64` | Linux vanima levinud wheel-märgisega. |
| `manylinux_2_28_x86_64` | Linux praeguse glibc-ga. Kasuta seda Linuxi radade jaoks: NumPy 2.3 ja uuemad avaldavad ainult `manylinux_2_27` ja `manylinux_2_28` wheel-pakette, seega `manylinux2014_x86_64` annab nende puhul ekslikult tulemuse „wheel-pakett puudub“. |
| `macosx_14_0_arm64` | macOS Apple’i kiibiga arvutites. |

## Raja muutmine

Kõik asub failis `lanes.json`.

1. Nõuete kogumi lisamiseks lisa kirje jaotisse `requirement_sets`. Suuna see
   failile (`"file": "requirements.txt"`), conda-faili `pip:` loendile või lisa read otse
   (`"file": "environment.yml", "section": "pip"`)loendina.
   (`"inline": ["numpy>=2"]`).
2. Selle kasutamiseks rajal lisa selle nimi raja `sets`loendisse. Need kogumid peavad lahenduma.
3. Teadaoleva probleemi kirjapanekuks tõsta kogum jaotisse `expected_fail` koos
   pakettide ja vähemalt ühe lause pikkuse põhjendusega:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Käivita rada uuesti. Kui blokeerija kaob, näed märget `UNEXPECTED-PASS`,
   mis on märguanne uuendada `lanes.json` ja plaani.

## Käivituste salvestamine testide jaoks

Testandmed on sõltuvuste lahendaja vastused, millest kõik aadressid on eemaldatud. Iga pipi
käivituse testandmed sisaldavad nõuete ridu, väljumiskoodi, pipi veateksti ja
kärbitud aruannet: paketi nime, versiooni, wheel-faili nime ja teavet selle kohta, kas pakett oli
nõutud, tagasi võetud või piiratud märgisega `Requires-Python`. Allalaadimise
aadressi, faili räsi, registri aadressi ega kohalikku teed ei salvestata. Salvesta need uuesti
pärast muudatust `lanes.json` või nõuete faili muutmist:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Käivita testandmed uuesti ilma pipi või võrguühenduseta:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Testandmed on „aegunud“, kui nõuete read, Pythoni versioon,
platvorm või markerite ülekirjutused on muutunud. Kontrollija annab sellest teada, selle asemel et
oletada.

## Testide käivitamine

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Testid töötavad võrguühenduseta. Samuti kontrollitakse, et ükski kaasasolev fail ei sisaldaks URL-i,
allalaadimislinki, faili räsi ega kohalikku teed.

## Mida kontrollija ei saa öelda

- **Conda paketid.** `pytorch`, `torchvision` ja `opencv` conda-failides
  ei ole pipi paketid ja neid ei kontrollita. See
  `conda-pins-proxy` kogum küsib pipilt ainult samu fikseeritud versioone
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` ja muud sellist). Conda
  järgud on eraldi, seega käsitle seda kogumit vihjena, mitte tõendina.
- **Kas kood töötab.** Lahendatud kogum võib siiski importimisel või käivitamisel
  tõrkuda. Kasuta `etc/notebook-tests` märkmikufailide käivitamiseks.
- **Algallika tegelikkus.** Tulemus kirjeldab paketiregistrit, mida pip
  on seadistatud kasutama. Mõnes teises registris võib olla uuem wheel-pakett ning register
  võib avalikust registrist maha jääda.
- **Avalik CI.** GitHubi majutatud käituskeskkonnad kasutavad avalikku registrit. Edukas käivitus
  seal näitab, mida avalik register pakub. See ei tõesta, et sinu arvutis kasutatav register
  pakub samu faile.
- **Gitist installitavad paketid.** URL-e või teid sisaldavad nõuete read
  lükatakse teadlikult tagasi, nii et nõuete fail ei saa suunata kontrollijat teise registrisse.

Kui katkestad käivituse enne lõppu, kustuta selle jäetud `.compat-check-work` kaust
või vali mõni muu asukoht, kus `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->