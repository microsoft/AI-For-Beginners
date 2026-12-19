# Python suderinamumo tikrintuvas

Naudokite šį aplanką, kad prieš keisdami Python versiją
kurse atsakytumėte į vieną klausimą: **ar galima įdiegti kiekvieną scenarijaus reikalavimų failą iš wheel paketų naudojant
tą Python versiją?**

Tikrintuvas klausia pip priklausomybių sprendiklio. Jis nieko neįdiegia, nieko
nekompiliuoja iš šaltinio kodo ir nevykdo užrašinės kodo. Todėl kompiuteryje, kuriame įdiegta viena Python
versija, galima patikrinti Python 3.11, 3.12, 3.13, 3.14 ir 3.15 sistemose Windows ir
Linux. Tikslinė Python versija tėra skaičius, perduodamas pip.

> **Juodraštis prižiūrėtojo peržiūrai.** Šiame aplanke esantis turinys neveikia CI aplinkoje. Darbo eiga
> esančiame faile `ci-draft/` sąmoningai laikoma atskirai nuo `.github/` .

## Kas yra šiame aplanke

| Kelias | Paskirtis |
|---|---|
| `check_lane.py` | Tikrintuvas. Naudoja tik standartinę Python biblioteką. |
| `lanes.json` | Scenarijų apibrėžtys, reikalavimų rinkiniai, platformos ir tikėtinų nesėkmių sąrašas. |
| `fixtures/` | Įrašytos sprendiklio vykdymo sesijos, todėl testai ir `--from-fixtures` veikia neprisijungus prie tinklo. |
| `tests/` | Vienetų testai neprisijungus prie tinklo. Jie niekada nepaleidžia pip. |
| `ci-draft/lane-checks.yml` | Juodraštinė GitHub Actions darbo eiga, neaktyvi. |

## Paleisti scenarijų

1. Iš saugyklos šakninio aplanko sukurkite nedidelę aplinką tikrintuvui. Naudokite
   Python 3.10 arba naujesnę versiją: vienetų testai sėkmingai veikia su 3.10, 3.11, 3.12, 3.13, 3.14
   ir 3.15 versijomis, o senesnės versijos nebuvo išbandytos. Scenarijaus Python versijos nereikia
   įdiegti.

   ```powershell
   python -m venv .venv-compat
   ```

   Linux arba macOS sistemoje naudokite `python3 -m venv .venv-compat`, o komandas paleiskite
   `./.venv-compat/bin/python` visur, kur toliau nurodyta
   `.\.venv-compat\Scripts\python.exe`. Tikrintuvui reikia pip parinkties `--report`
   ; jis išbandytas tik su pip 26.1 ir 26.3, todėl naudokite pip 26 arba naujesnę versiją.

2. Patikrinkite vieną arba visus scenarijus:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Perskaitykite kiekvieno reikalavimų failo būsenos eilutę (žr. toliau pateiktą lentelę).
   išėjimo kodas yra `0` kai kiekvienas failas išsprendžiamas arba yra tikėtina nesėkmė, `1`
   kai scenarijaus patikra nepavyko, o `2` kai kažkas negerai su įrankiu,
   paketų indeksu arba `lanes.json`. `2` nėra scenarijaus būsenos įrodymas: paleiskite dar kartą.

pip nuskaito paketų indeksą iš **jūsų pip konfigūracijos**. Tikrintuvas
nepriima indekso parinkties, niekada nespausdina indekso adreso ir niekada
neįrašo jo į failą. Neįtraukite į jokį šio aplanko failą indekso adreso, prieigos rakto ar prisijungimo duomenų.
failą šiame aplanke.

## Skaityti rezultatą

| Būsena | Reikšmė |
|---|---|
| `RESOLVES` | pip rado kiekvieno paketo wheel paketą šiai Python versijai ir platformai. |
| `NO WHEEL FOR <platform>` | Bent vienas reikalavimas neturi įdiegiamo wheel paketo. Blokavimo eilutėse nurodomas paketas, versija ir priežastis (pavyzdžiui `Requires-Python`, nėra šiai žymai tinkamo wheel paketo arba yra tik kandidatinė laida). |
| `CONFLICT` | Visi paketai turi wheel paketus, bet visų versijų apribojimų kartu laikytis neįmanoma. Nurodomi nesuderinami paketai. |
| `EXPECTED-FAIL` | Rinkinys nepavyksta taip, kaip `lanes.json` numatyta, o priežastis išspausdinama. |
| `UNEXPECTED-PASS` | Rinkinys, kuris įtrauktas į tikėtinų nesėkmių sąrašą, dabar išsprendžiamas. Pašalinkite jį iš `expected_fail` sąrašo ir pasidžiaukite. |
| `ERROR` | Kilo įrankio arba indekso problema (laiko limitas, HTTP klaida). Bandykite dar kartą. |

Paketų lentelėje pateikiami visi išspręsti paketai, jų versijos ir wheel žymos.
Žyma `*` nurodo paketą, įrašytą reikalavimų faile. Kiti paketai buvo
įtraukti kaip priklausomybės.

Žyma pažymėtas blokatorius `(needed by <package>)` yra priklausomybė, kurią pip pasiekė per
kitą paketą. pip pastaboje apie praleistas laidas nenurodoma, kuriam projektui
priklauso kiekviena laida, todėl tikrintuvas šios pastabos nenaudoja tokiam blokatoriui
arba bet kuriam blokatoriui, aptiktam tikrinant kelis reikalavimus. Jis pateikia
`no-wheel` nebent pats pip nurodo, kad paketui reikia kitos
Python versijos. Pastabą tikrintuvas naudoja tik tada, kai pip tikrina vieną reikalavimą
atskirai. Todėl `--no-diagnose`, kuri praleidžia tokius vieno reikalavimo tikrinimus,
rodo paketą, kurio naujausiai laidai reikia kitos Python versijos, kaip `no-wheel`.

Norėdami susidaryti išsamų vaizdą apie vieną Python versiją, patikrinkite reikalavimų failą tiesiogiai:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Norėdami užpildyti kelių Python versijų ir platformų matricą (tai užtrunka;
`--record` išsaugo kiekvieną langelį, o `--reuse` praleidžia jau išsaugotus langelius):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Naudokite `--list` norėdami peržiūrėti visus reikalavimų rinkinius, platformas ir scenarijus.

## Kaip tai veikia

Kiekvienam langeliui (vienam reikalavimų rinkiniui, vienai Python versijai ir vienai platformai) tikrintuvas paleidžia

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

ir nuskaito JSON ataskaitą iš pip išvesties. Nieko neįdiegiama, o
ataskaita (kurioje yra atsisiuntimo adresai) apkarpoma atmintyje, todėl šie
adresai niekada neįrašomi į failą.

- **Kodėl tai nebrangu:** indeksas pateikia paketų metaduomenis, todėl pip jų sprendimui
  neatsisiunčia didelių wheel paketų.
- **Kodėl `--only-binary=:all:`:** kursuose nereikėtų versti paketų iš šaltinio kodo besimokančiojo
  kompiuteryje. Paketas, kurio laida pateikiama tik su šaltinio kodu, laikomas neturinčiu wheel paketo.
- **Aplinkos žymekliai:** tikrintuvas nurodo pip, kurios `sys_platform`,
  `os_name` ir panašios reikšmės taikomos tikslinei platformai. Galima nepaisyti tik žymeklių,
  išvardytų faile `allowed_marker_overrides` .
- **Praleistos eilutės:** jei eilutės žymeklis tikrinamoje Python versijoje yra klaidingas (pavyzdžiui,
  nagrinėjama `foundry-local-sdk>=2.5.0; python_version < "3.15"` 3.15 versijoje),
  pip praleidžia eilutę be klaidos. Tikrintuvas pateikia `note:` kiekvienai praleistai eilutei, todėl žymeklis negali netyčia paslėpti trūkstamo wheel paketo. Kad
  pip aiškiai praneštų apie klaidą, nurodykite paprastą apatinę versijos ribą ir nenaudokite žymeklio.
  pip klaidas pateiktų aiškiai, nurodykite paprastą apatinę versijos ribą ir nenaudokite žymeklio.
- **Kaltininko paieška:** kai nepavyksta išspręsti viso failo, tikrintuvas kiekvieną
  reikalavimą patikrina atskirai, pašalina tuos, kurių patikrinti nepavyko, ir dar kartą išsprendžia likusius.
  Taip vieno scenarijaus vykdymo metu galima įvardyti kelis blokatorius (ir atskirti tikrą konfliktą
  nuo trūkstamo wheel paketo).
- **Kandidatinės laidos:** jei galima įdiegti tik išankstinę laidą, būsena
  yra `NO WHEEL` nebent rinkinyje prašoma `pre` šiame faile `lanes.json`.

### Platformos

| Pavadinimas faile `lanes.json` | Ką reiškia |
|---|---|
| `win_amd64` | Windows x86-64 architektūroje. |
| `manylinux2014_x86_64` | Linux su seniausia bendra wheel žyma. |
| `manylinux_2_28_x86_64` | Linux su dabartine glibc. Naudokite šią Linux scenarijams: NumPy 2.3 ir naujesnės versijos pateikia tik `manylinux_2_27` ir `manylinux_2_28` wheel paketus, todėl `manylinux2014_x86_64` ji klaidingai rodo, kad šiems paketams nėra wheel paketų. |
| `macosx_14_0_arm64` | macOS su Apple silicio procesoriumi. |

## Keisti scenarijų

Viskas yra faile `lanes.json`.

1. Norėdami pridėti reikalavimų rinkinį, įtraukite įrašą į `requirement_sets`. Nurodykite jame
   failą (`"file": "requirements.txt"`), `pip:` conda failo sąrašą
   (`"file": "environment.yml", "section": "pip"`)arba įterpkite eilutes tiesiogiai
   (`"inline": ["numpy>=2"]`).
2. Norėdami jį naudoti scenarijuje, įtraukite jo pavadinimą į scenarijaus `sets`sąrašą. Šie rinkiniai turi būti išsprendžiami.
3. Norėdami užregistruoti žinomą problemą, perkelkite rinkinį į `expected_fail` su nurodytais
   paketais ir bent vieno sakinio ilgio paaiškinimu:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Dar kartą paleiskite scenarijų. Kai blokatorius pašalinamas, pamatysite `UNEXPECTED-PASS`,
   — tai ženklas atnaujinti `lanes.json` ir planą.

## Įrašyti vykdymo sesijas testams

Testiniai duomenys – tai sprendiklio atsakymai, iš kurių pašalinti visi adresai. Kiekvienam pip
vykdymui testiniuose duomenyse išsaugomos reikalavimų eilutės, išėjimo kodas, pip klaidos tekstas ir
apkarpyta ataskaita: paketo pavadinimas, versija, wheel failo pavadinimas ir tai, ar paketas buvo
tiesiogiai nurodytas, pašalintas iš platinimo arba apribotas `Requires-Python`. Atsisiuntimo
adresas, failo maiša, indekso adresas ar vietinis kelias niekada neišsaugomi. Užregistruokite juos iš naujo
pakeitę `lanes.json` arba reikalavimų failą:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Pakartokite vykdymą be pip ir tinklo ryšio:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Testiniai duomenys yra „pasenę“, jei pasikeitė reikalavimų eilutės, Python versija,
platforma arba žymeklių pakeitimai. Užuot spėliojęs, tikrintuvas apie tai praneša.
platforma arba žymeklių pakeitimai. Užuot spėliojęs, tikrintuvas apie tai praneša.

## Paleisti testus

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Testai vykdomi neprisijungus prie tinklo. Jie taip pat tikrina, ar jokiuose platinamuose failuose nėra URL,
atsisiuntimo nuorodos, failo maišos ar vietinio kelio.

## Ko tikrintuvas negali pasakyti

- **Conda paketai.** `pytorch`, `torchvision` ir `opencv` conda failuose
  nėra pip paketai ir netikrinami. Rinkinys
  `conda-pins-proxy` tikrina, ar pip galima įdiegti tas pačias užfiksuotas versijas
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` ir panašiai). Conda
  kompiliavimo variantai yra atskiri, todėl laikykite šį rinkinį užuomina, o ne įrodymu.
- **Ar kodas veikia.** Išspręstas rinkinys vis tiek gali nepavykti importavimo ar vykdymo
  metu. Naudokite `etc/notebook-tests` užrašinėms paleisti.
- **Tikroji padėtis aukščiau.** Rezultatas apibūdina paketų indeksą, kurį pip
  sukonfigūruotas naudoti. Naujesnis wheel paketas gali būti kitame indekse, o indeksas
  gali vėluoti, palyginti su viešuoju registru.
- **Viešasis CI.** GitHub priglobiamose vykdymo aplinkose naudojamas viešasis registras. Sėkmingas vykdymas
  rodo, ką pateikia viešasis registras. Tai neįrodo, kad indeksas
  jūsų kompiuteryje pateikia tuos pačius failus.
- **Paketai, įdiegiami iš Git.** Reikalavimų eilutės su URL arba keliais
  sąmoningai atmetamos, todėl reikalavimų failas negali nukreipti tikrintuvo į kitą indeksą.

Jei vykdymą sustabdote anksčiau, ištrinkite likusį aplanką `.compat-check-work` aplinką, kurią jis palieka,
arba pasirinkite kitą vietą su `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->