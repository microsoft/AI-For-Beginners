# Python-kompatibilitetskontrol

Brug denne mappe til at besvare ét spørgsmål, før du ændrer en Python-version i
kurset: **kan alle kravfiler i en lane installeres fra wheels på
den pågældende Python-version?**

Kontrollen spørger pips resolver. Den installerer aldrig en pakke, bygger aldrig
noget fra kildekode og kører aldrig notebook-kode. En computer med én Python-version
kan derfor kontrollere Python 3.11, 3.12, 3.13, 3.14 og 3.15 på Windows og
Linux. Målversionen af Python er blot et tal, som pip får besked på at bruge.

> **Udkast til gennemgang for vedligeholder.** Intet i denne mappe køres i CI. Den
> arbejdsgang i `ci-draft/` holdes bevidst uden for `.github/` .

## Indhold i denne mappe

| Sti | Formål |
|---|---|
| `check_lane.py` | Kontrollen. Den bruger kun Pythons standardbibliotek. |
| `lanes.json` | Lane-definitioner, kravsæt, platforme og listen over forventede fejl. |
| `fixtures/` | Gemte resolver-kørsler, så testene og `--from-fixtures` fungerer offline. |
| `tests/` | Offlineenhedstests. De starter aldrig pip. |
| `ci-draft/lane-checks.yml` | Udkast til GitHub Actions-arbejdsgang, ikke aktiv. |

## Kør en lane

1. Opret et lille miljø til kontrollen fra roden af repository'et. Brug
   Python 3.10 eller nyere: enhedstestene består med 3.10, 3.11, 3.12, 3.13, 3.14
   og 3.15, og ældre versioner er ikke afprøvet. Det er ikke nødvendigt at have
   lane-versionen af Python installeret.

   ```powershell
   python -m venv .venv-compat
   ```

   På Linux eller macOS skal du bruge `python3 -m venv .venv-compat`, og kør
   `./.venv-compat/bin/python` der, hvor kommandoerne nedenfor viser
   `.\.venv-compat\Scripts\python.exe`. Kontrollen kræver pips `--report`
   mulighed og er kun testet med pip 26.1 og 26.3, så brug pip 26 eller nyere.

2. Kontrollér én lane eller dem alle:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Læs statuslinjen for hver kravfil (se tabellen nedenfor).
   afslutningskoden er `0` når alle filer kan løses, eller når fejlen er forventet, `1`
   når en lane-kontrol fejlede, og `2` når der er noget galt med værktøjet,
   indekset eller `lanes.json`. En `2` er ikke tegn på noget om lanen: kør den igen.

pip læser pakkeindekset fra **din egen pip-konfiguration**. Kontrollen
accepterer ikke en indeksmulighed, udskriver aldrig indeksadressen og skriver den aldrig
til en fil. Tilføj ikke en indeksadresse, et token eller en legitimationsoplysning til nogen
fil i denne mappe.

## Læs resultatet

| Status | Betydning |
|---|---|
| `RESOLVES` | pip fandt et wheel til hver pakke på denne Python-version og platform. |
| `NO WHEEL FOR <platform>` | Mindst ét krav har intet installerbart wheel. Blokeringerne angiver pakken, versionen og årsagen (for eksempel `Requires-Python`, intet wheel til dette tag eller kun en release candidate). |
| `CONFLICT` | Alle pakker har et wheel, men versionsfastlåsningerne kan ikke alle opfyldes samtidig. De modstridende pakker angives. |
| `EXPECTED-FAIL` | Sættet fejler, som `lanes.json` det skal, og årsagen vises. |
| `UNEXPECTED-PASS` | Et sæt, der er angivet som en forventet fejl, kan nu løses. Fjern det fra `expected_fail` og fejr det. |
| `ERROR` | Der opstod et problem med værktøjet eller indekset (timeout, HTTP-fejl). Kør igen. |

Pakketabellen viser hver løst pakke med dens version og wheel-tag.
Et `*` markerer en pakke, der står i kravfilen. De øvrige blev
hentet ind som afhængigheder.

En blokering markeret `(needed by <package>)` er en afhængighed, som pip fandt via
en anden pakke. Pips bemærkning om udeladte udgivelser angiver ikke, hvilket projekt
hver udgivelse tilhører, så kontrollen bruger ikke den bemærkning til en sådan blokering
eller til nogen blokering, den finder ved en kørsel med flere krav. Den rapporterer
`no-wheel` medmindre pip selv siger, at pakken kræver en anden
Python-version. Kontrollen bruger kun bemærkningen, når den spørger pip om ét krav
alene. Derfor `--no-diagnose`, som springer disse kørsler med enkeltkrav over,
viser en pakke, hvis nyeste udgivelse kræver en anden Python-version, som `no-wheel`.

Hvis du vil have det fulde overblik for én Python-version, skal du kontrollere en kravfil direkte:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Hvis du vil udfylde en matrix med flere Python-versioner og platforme (tager det et stykke tid;
`--record` gemmer hver celle, og `--reuse` springer celler over, der allerede er gemt):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Brug `--list` for at se alle kravsæt, platforme og lanes.

## Sådan fungerer det

For hver celle (ét kravsæt, én Python-version, én platform) kører kontrollen

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

og læser JSON-rapporten fra pips output. Intet installeres, og
rapporten (som indeholder downloadadresser) trimmes i hukommelsen, så disse
adresser aldrig ender i en fil.

- **Hvorfor det er billigt:** indekset leverer pakkemetadata, så pip
  henter ikke store wheels ned for at løse afhængighederne.
- **Hvorfor `--only-binary=:all:`:** kurset ikke bør kompilere pakker på en
  kursists computer. En pakke, der kun findes som kildeudgivelse, tæller som "intet wheel".
- **Miljømarkører:** kontrollen fortæller pip, hvilke `sys_platform`,
  `os_name` og lignende værdier der gælder for målplatformen. Kun de markører, der
  er angivet i `allowed_marker_overrides` kan tilsidesættes.
- **Udeladte linjer:** hvis en linjes egen markør er falsk for målversionen af Python (for
  eksempel `foundry-local-sdk>=2.5.0; python_version < "3.15"` kontrolleret på 3.15),
  springer pip linjen over uden fejl. Kontrollen udskriver en `note:` for hver
  udeladt linje, så en markør ikke ved et uheld kan skjule et manglende wheel. Hvis du vil have
  pip til at fejle tydeligt, skal du beholde en nedre grænse uden markør.
- **Find synderen:** når en hel fil fejler, tester kontrollen hvert
  krav for sig, fjerner dem, der fejler, og løser resten igen.
  Sådan kan én kørsel af en lane angive flere blokeringer (og skelne mellem en reel konflikt
  og et manglende wheel).
- **Release candidates:** hvis kun en forhåndsudgivelse kan installeres, er status
  lig med `NO WHEEL` medmindre sættet anmoder om `pre` i `lanes.json`.

### Platforme

| Navn i `lanes.json` | Beskrivelse |
|---|---|
| `win_amd64` | Windows på x86-64. |
| `manylinux2014_x86_64` | Linux med det ældste almindelige wheel-tag. |
| `manylinux_2_28_x86_64` | Linux med en aktuel glibc. Brug denne til Linux-lanes: NumPy 2.3 og nyere udgiver kun `manylinux_2_27` og `manylinux_2_28` wheels, så `manylinux2014_x86_64` giver fejlagtigt resultaterne "intet wheel" for dem. |
| `macosx_14_0_arm64` | macOS på Apple Silicon. |

## Ændr en lane

Alt findes i `lanes.json`.

1. Hvis du vil tilføje et kravsæt, skal du tilføje en post under `requirement_sets`. Angiv
   en fil (`"file": "requirements.txt"`), `pip:` listen over linjer fra en conda-fil
   (`"file": "environment.yml", "section": "pip"`)eller angiv linjerne direkte
   (`"inline": ["numpy>=2"]`).
2. Hvis du vil bruge det i en lane, skal du tilføje dets navn til lanes `sets`. Disse sæt skal kunne løses.
3. Hvis du vil registrere et kendt problem, skal du flytte sættet til `expected_fail` med
   pakkerne og en begrundelse på mindst én sætning:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Kør lanen igen. Når en blokering forsvinder, vises `UNEXPECTED-PASS`,
   som er signalet til at opdatere `lanes.json` og planen.

## Gem kørslerne til testene

Fixtures er resolverens svar, hvor alle adresser er fjernet. For hver pip
kørsel gemmer en fixture kravlinjerne, afslutningskoden, pips fejltekst og
en trimmet rapport: pakkenavn, version, wheel-filnavn og om pakken var
anmodet, trukket tilbage eller begrænset af `Requires-Python`. Den gemmer aldrig en download
adresse, en filhash, indeksadressen eller en lokal sti. Registrér dem igen
efter at du har ændret `lanes.json` eller en kravfil:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Afspil uden pip eller netværksforbindelse:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

En fixture er "forældet", når kravlinjerne, Python-versionen,
platformen eller tilsidesættelserne af markører er ændret. Kontrollen siger det i stedet for at
gætte.

## Kør testene

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Testene kører offline. De kontrollerer også, at ingen distribueret fil indeholder en URL, et
downloadlink, en filhash eller en lokal sti.

## Hvad kontrollen ikke kan fortælle dig

- **Conda-pakker.** `pytorch`, `torchvision` og `opencv` i conda-filerne
  er ikke pip-pakker og kontrolleres ikke. Det
  `conda-pins-proxy` sæt spørger kun pip om de samme versionsfastlåsninger
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` og så videre). Conda
  bygningerne er separate, så betragt det sæt som et fingerpeg, ikke som et bevis.
- **Om koden kører.** Et løst sæt kan stadig fejle ved import eller under kørsel
  . Brug `etc/notebook-tests` til at køre notebooks.
- **Sandheden hos upstream.** Resultatet beskriver det pakkeindeks, som din pip
  er konfigureret til at bruge. Der findes muligvis et nyere wheel på et andet indeks, og et indeks
  kan være bagefter det offentlige register.
- **Offentlig CI.** GitHub-hostede runners bruger det offentlige register. En grøn kørsel
  dér viser, hvad det offentlige register leverer. Den beviser ikke, at indekset
  på din egen computer leverer de samme filer.
- **Pakker, der installeres fra Git.** Kravlinjer med URL'er eller stier
  afvises med vilje, så en kravfil ikke kan sende kontrollen til et andet indeks.

Hvis du stopper en kørsel før tid, skal du slette `.compat-check-work` den mappe, den efterlader,
eller vælge en anden placering med `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->