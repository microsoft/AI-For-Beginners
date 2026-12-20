# Tagasuri ng pagiging tugma ng Python

Gamitin ang folder na ito para sagutin ang isang tanong bago ka magpalit ng bersyon ng Python sa
kurso: **maaari bang mai-install mula sa mga wheel gamit ang
Python na iyon ang bawat requirement file sa isang lane?**

Itinatanong ng tagasuri sa resolver ng pip. Hindi ito kailanman nag-i-install ng package, nagbu-build
ng anuman mula sa source, o nagpapatakbo ng code ng notebook. Kaya kayang suriin ng laptop na iisa lang ang Python
ang Python 3.11, 3.12, 3.13, 3.14 at 3.15 sa Windows at
Linux. Numero lang ang target na Python na ipinapaalam sa pip.

> **Burador para sa pagsusuri ng maintainer.** Walang anumang nasa folder na ito ang tumatakbo sa CI. Ang
> workflow sa `ci-draft/` ay sadyang inilagay sa labas ng `.github/` .

## Mga laman ng folder na ito

| Path | Layunin |
|---|---|
| `check_lane.py` | Ang tagasuri. Python standard library lang ang ginagamit nito. |
| `lanes.json` | Mga depinisyon ng lane, set ng requirement, platform, at listahan ng inaasahang mabibigo. |
| `fixtures/` | Mga naitalang run ng resolver, para makapag-offline ang mga test at `--from-fixtures` gumana offline. |
| `tests/` | Mga offline na unit test. Hindi kailanman nila pinapatakbo ang pip. |
| `ci-draft/lane-checks.yml` | Burador ng GitHub Actions workflow, hindi aktibo. |

## Magpatakbo ng lane

1. Mula sa root ng repository, gumawa ng maliit na environment para sa tagasuri. Gumamit ng
   Python 3.10 o mas bago: pumapasa ang mga unit test sa 3.10, 3.11, 3.12, 3.13, 3.14
   at 3.15; hindi pa nasubukan ang mga mas lumang bersyon. Hindi kailangang
   naka-install ang Python ng lane.

   ```powershell
   python -m venv .venv-compat
   ```

   Sa Linux o macOS, gamitin ang `python3 -m venv .venv-compat`, at patakbuhin ang
   `./.venv-compat/bin/python` saanman ipinapakita ng mga utos sa ibaba ang
   `.\.venv-compat\Scripts\python.exe`. Kailangan ng tagasuri ang opsyong `--report`
   at sinubukan lang ito gamit ang pip 26.1 at 26.3, kaya gumamit ng pip 26 o mas bago.

2. Suriin ang isang lane o ang lahat ng lane:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Basahin ang status line para sa bawat requirement file ((tingnan ang talahanayan sa ibaba)). Ang
   exit code ay `0` kapag nalutas ang bawat file o isa itong inaasahang pagkabigo, `1`
   kapag pumalya ang pagsusuri ng lane, at `2` kapag may problema sa tool,
   sa index o `lanes.json`. Ang `2` ay hindi ebidensiya tungkol sa lane: patakbuhin itong muli.

Binabasa ng pip ang package index mula sa **sarili mong configuration ng pip**. Hindi tumatanggap ang tagasuri ng
opsyon para sa index, hindi nito kailanman ipinapakita ang address ng index at hindi
rin ito nagsusulat nito sa file. Huwag magdagdag ng address ng index, token o kredensyal sa anumang
file sa folder na ito.

## Basahin ang resulta

| Status | Kahulugan |
|---|---|
| `RESOLVES` | Nakahanap ang pip ng wheel para sa bawat package sa Python at platform na ito. |
| `NO WHEEL FOR <platform>` | Walang mai-install na wheel para sa kahit isang requirement. Nakasaad sa mga linya ng blocker ang pangalan ng package, bersyon at dahilan (halimbawa `Requires-Python`, walang wheel para sa tag na ito, o release candidate lang ang mayroon). |
| `CONFLICT` | May wheel ang bawat package, pero hindi matutupad nang sabay-sabay ang lahat ng pin. Nakasaad ang mga package na nagkakasalungatan. |
| `EXPECTED-FAIL` | Nabibigo ang set ayon sa `lanes.json` dapat nitong gawin, at ipinapakita ang dahilan. |
| `UNEXPECTED-PASS` | Nalulutas na ngayon ang isang set na nakalista bilang inaasahang mabibigo. Alisin ito sa `expected_fail` at magdiwang. |
| `ERROR` | Nagkaroon ng problema ang tool o ang index (nag-timeout, nagkaroon ng HTTP error). Patakbuhin muli. |

Inililista sa talahanayan ng package ang bawat nalutas na package, kasama ang bersyon at wheel tag nito.
Tinutukoy ng `*` ang package na nakasulat sa requirement file. Mga dependency naman ang iba pang package.
isinama bilang mga dependency.

Ang blocker na may markang `(needed by <package>)` ay isang dependency na nakuha ng pip sa pamamagitan ng
ibang package. Hindi tinutukoy sa tala ng pip tungkol sa mga nilaktawang release kung saang proyekto kabilang
ang bawat release, kaya hindi ginagamit ng tagasuri ang talang iyon para sa ganoong blocker,
o para sa anumang blocker na makita nito sa run na may maraming requirement. Iniuulat nito ang
`no-wheel` maliban kung sinasabi mismo ng pip na kailangan ng package ng ibang
Python. Ginagamit lang ng tagasuri ang tala kapag iisang requirement lang ang ipinapasuri nito sa pip
nang mag-isa. Kaya `--no-diagnose`, na lumalaktaw sa mga run para sa iisang requirement na iyon,
ay nagpapakita ng package na nangangailangan ng ibang Python ang pinakabagong release nito bilang `no-wheel`.

Para makita ang buong larawan para sa isang Python, direktang suriin ang isang requirement file:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Para punan ang matrix ng ilang Python at platform (matatagalan ito;
`--record` sine-save ang bawat cell, at `--reuse` nilalaktawan ang mga cell na na-save na):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Gamitin ang `--list` para makita ang bawat set ng requirement, platform at lane.

## Paano ito gumagana

Para sa bawat cell (isang set ng requirement, isang Python, isang platform) pinapatakbo ng tagasuri ang

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

at binabasa ang JSON report mula sa output ng pip. Walang ini-install, at ang
report (na naglalaman ng mga address ng download) ay pinuputol sa memorya, kaya hindi napupunta sa file ang mga
address na iyon.

- **Bakit mabilis ito:** metadata ng package ang inihahatid ng index, kaya hindi
  nagda-download ang pip ng malalaking wheel para malutas ang mga ito.
- **Bakit `--only-binary=:all:`:** hindi dapat mag-compile ng mga package ang kurso sa
  laptop ng mag-aaral. Itinuturing na “walang wheel” ang package kung source release lang ang mayroon.
- **Mga environment marker:** sinasabi ng tagasuri sa pip kung aling `sys_platform`,
  `os_name` at mga kahalintulad na value ang naaangkop sa target na platform. Ang mga marker lang na
  nakalista sa `allowed_marker_overrides` ang maaaring i-override.
- **Mga nilaktawang linya:** kapag false ang sariling marker ng isang linya sa target na Python (halimbawa
  halimbawa `foundry-local-sdk>=2.5.0; python_version < "3.15"` sinuri sa 3.15),
  nilalaktawan ng pip ang linya nang walang anumang error. Nagpi-print ang tagasuri ng `note:` para sa bawat
  nilaktawang linya, kaya hindi aksidenteng maitatago ng marker ang kawalan ng wheel. Para pilitin ang
  pip na maglabas ng error, magpanatili ng payak na minimum na bersyon at huwag lagyan ito ng marker.
- **Paghahanap sa sanhi:** kapag pumalya ang isang buong file, isa-isang sinusuri ng tagasuri ang bawat
  requirement, inaalis ang mga pumapalya, at muling nilulutas ang natitira.
  Dahil dito, kayang tukuyin ng isang lane run ang ilang blocker (at maihiwalay ang totoong salungatan
  sa kawalan ng wheel).
- **Mga release candidate:** kung pre-release lang ang maaaring i-install, ang status
  ay `NO WHEEL` maliban kung hinihingi ng set ang `pre` sa `lanes.json`.

### Mga platform

| Pangalan sa `lanes.json` | Kahulugan |
|---|---|
| `win_amd64` | Windows sa x86-64. |
| `manylinux2014_x86_64` | Linux na may pinakalumang karaniwang wheel tag. |
| `manylinux_2_28_x86_64` | Linux na may kasalukuyang glibc. Gamitin ito para sa mga Linux lane: tanging `manylinux_2_27` at `manylinux_2_28` wheel lang ang inilalathala ng NumPy 2.3 at mas bago, kaya `manylinux2014_x86_64` nagpapakita ito ng maling resultang “walang wheel” para sa mga iyon. |
| `macosx_14_0_arm64` | macOS sa Apple silicon. |

## Magpalit ng lane

Nasa `lanes.json`.

1. ang lahat ng ito. Para magdagdag ng set ng requirement, magdagdag ng entry sa ilalim ng `requirement_sets`. Ituro ito
   sa isang file (`"file": "requirements.txt"`), sa `pip:` listahan ng isang conda file
   (`"file": "environment.yml", "section": "pip"`), o ilista ang mga linya nang direkta
   (`"inline": ["numpy>=2"]`).
2. Para gamitin ito sa isang lane, idagdag ang pangalan nito sa `sets`ng lane. Kailangang malutas ang mga set na iyon.
3. Para itala ang isang kilalang problema, ilipat ang set sa `expected_fail` kasama ang mga
   package at paliwanag na hindi bababa sa isang pangungusap:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Patakbuhin muli ang lane. Kapag nawala na ang isang blocker, makikita mo ang `UNEXPECTED-PASS`,
   na siyang hudyat para i-update ang `lanes.json` at ang plano.

## Itala ang mga run para sa mga test

Mga sagot ng resolver ang mga fixture na inalisan ng lahat ng address. Para sa bawat run ng pip,
iniingatan ng fixture ang mga linya ng requirement, exit code, text ng error ng pip at
pinaikling report: pangalan ng package, bersyon, pangalan ng wheel file, at kung ito ay
hiniling, inalis, o nilimitahan ng `Requires-Python`. Hindi nito kailanman iniingatan ang address ng download,
hash ng file, address ng index o lokal na path. Itala muli ang mga ito
pagkatapos mong baguhin ang `lanes.json` o isang requirement file:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Muling patakbuhin nang walang pip o network:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

“luma na” ang isang fixture kapag nagbago ang mga linya ng requirement, bersyon ng
Python, platform o mga override ng marker. Sinasabi ito ng tagasuri sa halip na
manghula.

## Patakbuhin ang mga test

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Offline ang mga test. Sinusuri rin ng mga ito na walang URL,
link ng download, hash ng file o lokal na path sa alinmang inilabas na file.

## Mga hindi masasabi ng tagasuri

- **Mga Conda package.** `pytorch`, `torchvision` at `opencv` sa mga conda file
  ay hindi mga pip package at hindi sinusuri. Ang
  `conda-pins-proxy` set lang ang nagtatanong sa pip tungkol sa parehong mga pin ng bersyon,
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` at iba pa). Hiwalay ang mga Conda
  build, kaya ituring na gabay lang ang set na iyon, hindi patunay.
- **Kung tumatakbo ang code.** Maaari pa ring pumalya ang isang nalutas na set sa pag-import o habang tumatakbo
  ang code. Gamitin ang `etc/notebook-tests` para patakbuhin ang mga notebook.
- **Ang aktuwal na nasa upstream.** Inilalarawan ng resulta ang package index na naka-configure na gamitin ng iyong pip.
  Maaaring may mas bagong wheel sa ibang index, at maaaring mas huli ang laman ng isang index
  kaysa sa pampublikong registry.
- **Pampublikong CI.** Gumagamit ng pampublikong registry ang mga runner na hino-host ng GitHub. Ipinapakita ng matagumpay na run
  doon kung ano ang inihahatid ng pampublikong registry. Hindi nito pinatutunayang pareho ang mga file na inihahatid ng index
  sa sarili mong makina.
- **Mga package na ini-install mula sa Git.** Sadyang tinatanggihan ang mga linya ng requirement na may URL o path,
  kaya hindi maididirekta ng requirement file ang tagasuri sa ibang index.

Kung ihihinto mo nang maaga ang isang run, burahin ang `.compat-check-work` folder na naiwan nito
o pumili ng ibang lokasyon na may `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->