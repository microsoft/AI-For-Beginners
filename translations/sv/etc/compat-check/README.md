# Python-kompatibilitetskontroll

Använd den här mappen för att besvara en fråga innan du ändrar en Python-version i
kursen: **kan alla kravfiler i ett körningsspår installeras från hjul på
den Python-versionen?**

Kontrollprogrammet frågar pip:s resolver. Det installerar aldrig ett paket, bygger aldrig
något från källkod och kör aldrig notebook-kod. En bärbar dator med en enda Python-version
kan därför utvärdera Python 3.11, 3.12, 3.13, 3.14 och 3.15 på Windows och
Linux. Målversionen av Python är bara ett tal som pip får som indata.

> **Utkast för granskning av underhållsansvarig.** Ingenting i den här mappen körs i CI. Arbetsflödet
> i `ci-draft/` hålls avsiktligt utanför `.github/` .

## Innehåll i den här mappen

| Sökväg | Syfte |
|---|---|
| `check_lane.py` | Kontrollprogrammet. Det använder endast Pythons standardbibliotek. |
| `lanes.json` | Definitioner av körningsspår, kravuppsättningar, plattformar och listan över förväntade fel. |
| `fixtures/` | Sparade resolverkörningar, så att testerna och `--from-fixtures` fungerar offline. |
| `tests/` | Offlineenhetstester. De startar aldrig pip. |
| `ci-draft/lane-checks.yml` | Utkast till GitHub Actions-arbetsflöde, inte aktivt. |

## Kör ett körningsspår

1. Gå till lagringsplatsens rot och skapa en liten miljö för kontrollprogrammet. Använd
   Python 3.10 eller senare: enhetstesterna fungerar med 3.10, 3.11, 3.12, 3.13, 3.14
   och 3.15, och äldre versioner har inte testats. Python-versionen för körningsspåret behöver inte
   vara installerad.

   ```powershell
   python -m venv .venv-compat
   ```

   På Linux eller macOS använder du `python3 -m venv .venv-compat`, och kör
   `./.venv-compat/bin/python` där kommandona nedan visar
   `.\.venv-compat\Scripts\python.exe`. Kontrollprogrammet behöver pip:s `--report`
   alternativ och har testats endast med pip 26.1 och 26.3, så använd pip 26 eller senare.

2. Kontrollera ett körningsspår eller alla:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Läs statusraden för varje kravfil (se tabellen nedan).
   Avslutningskoden är `0` när varje fil går att lösa eller är ett förväntat fel, `1`
   när en kontroll av ett körningsspår misslyckades, och `2` när något är fel med verktyget,
   indexet eller `lanes.json`. En `2` är inte något belägg om körningsspåret: kör den igen.

pip läser paketindexet från **din egen pip-konfiguration**. Kontrollprogrammet
godtar inte något indexalternativ, skriver aldrig ut indexadressen och sparar den aldrig i en fil. Lägg inte till någon indexadress, token eller autentiseringsuppgift i någon
fil i den här mappen.
fil i den här mappen.

## Läs resultatet

| Status | Betydelse |
|---|---|
| `RESOLVES` | pip hittade ett hjul för varje paket för den här Python-versionen och plattformen. |
| `NO WHEEL FOR <platform>` | Minst ett krav saknar ett installerbart hjul. Raderna med blockerare anger paketet, versionen och orsaken (till exempel `Requires-Python`, inget hjul för den här taggen eller endast en förhandsversion). |
| `CONFLICT` | Alla paket har ett hjul, men versionslåsningarna kan inte uppfyllas samtidigt. De motstridiga paketen anges. |
| `EXPECTED-FAIL` | Uppsättningen misslyckas som `lanes.json` den ska, och orsaken skrivs ut. |
| `UNEXPECTED-PASS` | En uppsättning som anges som ett förväntat fel går nu att lösa. Ta bort den från `expected_fail` och fira. |
| `ERROR` | Verktyget eller indexet hade ett problem (tidsgräns överskreds, HTTP-fel). Försök igen. |

Pakettabellen listar varje löst paket med dess version och hjultagg.
En `*` markerar ett paket som anges i kravfilen. De andra hämtades in
som beroenden.

En blockerare märkt `(needed by <package>)` är ett beroende som pip löste via
ett annat paket. pip:s kommentar om överhoppade versioner anger inte vilket projekt varje
version hör till, så kontrollprogrammet använder inte den kommentaren för en sådan blockerare
eller för någon blockerare som hittas vid en körning med flera krav. Det rapporterar
`no-wheel` om inte pip självt anger att paketet kräver en annan
Python-version. Kontrollprogrammet använder kommentaren endast när det frågar pip om ett enda krav
separat. Därför `--no-diagnose`, som hoppar över sådana körningar med ett enda krav,
visar ett paket vars senaste version kräver en annan Python-version som `no-wheel`.

För att få hela bilden för en Python-version kontrollerar du en kravfil direkt:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

För att fylla i en matris med flera Python-versioner och plattformar (det tar en stund;
`--record` sparar varje cell, och `--reuse` hoppar över celler som redan har sparats):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Använd `--list` för att se varje kravuppsättning, plattform och körningsspår.

## Så fungerar det

För varje cell (en kravuppsättning, en Python-version, en plattform) kör kontrollprogrammet

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

och läser JSON-rapporten från pip:s utdata. Ingenting installeras, och
rapporten (som innehåller nedladdningsadresser) rensas i minnet, så dessa
adresser hamnar aldrig i en fil.

- **Varför det går snabbt:** indexet tillhandahåller paketmetadata, så pip behöver inte
  ladda ned stora hjul för att lösa beroendena.
- **Varför `--only-binary=:all:`:** kursen inte ska kompilera paket på en
  deltagares dator. Ett paket som bara finns som källkodsversion räknas som ”inget hjul”.
- **Miljömarkörer:** kontrollprogrammet anger för pip vilka `sys_platform`,
  `os_name` och liknande värden som gäller för målplattformen. Endast de markörer
  som anges i `allowed_marker_overrides` kan åsidosättas.
- **Överhoppade rader:** om en rads egen markör är falsk för målversionen av Python (till exempel
  exempel `foundry-local-sdk>=2.5.0; python_version < "3.15"` kontrollerad på 3.15),
  hoppar pip över raden utan fel. Kontrollprogrammet skriver ut en `note:` för varje
  överhoppad rad, så en markör kan inte råka dölja ett hjul som saknas. Om du vill få pip att misslyckas tydligt
  ska du behålla en enkel lägsta versionsgräns och inte ange någon markör.
- **Hitta boven:** när en hel fil misslyckas testar kontrollprogrammet varje
  krav separat, tar bort de som misslyckas och löser resten igen.
  Det är så en körning av ett körningsspår kan ange flera blockerare (och skilja en verklig konflikt
  från ett saknat hjul.).
- **Förhandsversioner:** om endast en förhandsversion går att installera är statusen
  är `NO WHEEL` om inte uppsättningen begär `pre` i `lanes.json`.

### Plattformar

| Namn i `lanes.json` | Vad det står för |
|---|---|
| `win_amd64` | Windows på x86-64. |
| `manylinux2014_x86_64` | Linux med den äldsta vanliga hjultaggen. |
| `manylinux_2_28_x86_64` | Linux med aktuell glibc. Använd den här för Linux-körningsspår: NumPy 2.3 och senare publicerar endast `manylinux_2_27` och `manylinux_2_28` hjul, så `manylinux2014_x86_64` ger falska resultat av typen ”inget hjul” för dem. |
| `macosx_14_0_arm64` | macOS på Apple Silicon. |

## Ändra ett körningsspår

Allt finns i `lanes.json`.

1. Om du vill lägga till en kravuppsättning lägger du till en post under `requirement_sets`. Ange dess
   till en fil (`"file": "requirements.txt"`), till `pip:` listan från en conda-fil
   (`"file": "environment.yml", "section": "pip"`)eller lista raderna direkt
   (`"inline": ["numpy>=2"]`).
2. Om du vill använda den i ett körningsspår lägger du till dess namn i körningsspårets `sets`. Dessa uppsättningar måste gå att lösa.
3. Om du vill dokumentera ett känt problem flyttar du uppsättningen till `expected_fail` med de
   berörda paketen och en förklaring på minst en mening:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Kör körningsspåret igen. När en blockerare har försvunnit visas `UNEXPECTED-PASS`,
   vilket signalerar att du ska uppdatera `lanes.json` och planen.

## Spara körningarna för testerna

Testfixturerna är resolverns svar med alla adresser borttagna. För varje pip-
körning behåller en fixtur kravraderna, avslutningskoden, pip:s feltext och
en rensad rapport: paketnamn, version, hjulfilens namn och om paketet var
begärt, återkallat eller begränsat av `Requires-Python`. Den sparar aldrig någon nedladdnings-
adress, filhash, indexadress eller lokal sökväg. Skapa dem på nytt
när du ändrar `lanes.json` eller en kravfil:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Spela upp utan pip eller nätverk:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

En fixtur är ”inaktuell” när kravraderna, Python-versionen,
plattformen eller marköråsidosättningarna har ändrats. Kontrollprogrammet säger till i stället för att
gissa.

## Kör testerna

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Testerna körs offline. De kontrollerar också att ingen distribuerad fil innehåller en URL, en
nedladdningslänk, en filhash eller en lokal sökväg.

## Vad kontrollprogrammet inte kan säga

- **Conda-paket.** `pytorch`, `torchvision` och `opencv` i conda-filerna
  är inte pip-paket och kontrolleras inte. Uppsättningen
  `conda-pins-proxy` frågar bara pip om samma versionslåsningar
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` och så vidare). Conda-
  byggena är separata, så betrakta uppsättningen som en fingervisning, inte som ett bevis.
- **Om koden körs.** En löst uppsättning kan ändå misslyckas vid import eller när den körs
  vid körning. Använd `etc/notebook-tests` för att köra notebook-filer.
- **Verkligheten uppströms.** Resultatet beskriver det paketindex som din pip
  är konfigurerad att använda. Ett nyare hjul kan finnas på ett annat index, och ett index
  kan ligga efter det offentliga registret.
- **Offentlig CI.** GitHub-värdbaserade körmiljöer använder det offentliga registret. En godkänd körning
  där visar vad det offentliga registret tillhandahåller. Den bevisar inte att indexet
  på din egen dator tillhandahåller samma filer.
- **Paket som installeras från Git.** Kravrader med URL:er eller sökvägar
  avvisas avsiktligt, så en kravfil kan inte skicka kontrollprogrammet till ett annat index.

Om du avbryter en körning i förtid tar du bort mappen `.compat-check-work` som den lämnar efter sig
eller väljer en annan plats med `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->