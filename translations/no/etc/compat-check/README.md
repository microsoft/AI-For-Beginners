# Kontroll av Python-kompatibilitet

Bruk denne mappen til å svare på ett spørsmål før du endrer en Python-versjon i
kurset: **kan alle kravfilene i en lane installeres fra wheels med
den Python-versjonen?**

Kontrollen spør pip sin resolver. Den installerer aldri en pakke, bygger aldri
noe fra kildekode og kjører aldri notebook-kode. En bærbar PC med én Python-versjon
kan derfor vurdere Python 3.11, 3.12, 3.13, 3.14 og 3.15 på Windows og
Linux. Målversjonen av Python er bare et tall som pip får oppgitt.

> **Utkast til gjennomgang for vedlikeholder.** Ingenting i denne mappen kjøres i CI.
> Arbeidsflyten i `ci-draft/` holdes utenfor `.github/` med vilje.

## Innholdet i denne mappen

| Sti | Formål |
|---|---|
| `check_lane.py` | Kontrollen. Den bruker bare Pythons standardbibliotek. |
| `lanes.json` | Lane-definisjoner, kravsett, plattformer og listen over forventede feil. |
| `fixtures/` | Registrerte resolver-kjøringer, slik at testene og `--from-fixtures` fungerer uten nett. |
| `tests/` | Enhetstester uten nett. De starter aldri pip. |
| `ci-draft/lane-checks.yml` | Utkast til GitHub Actions-arbeidsflyt, ikke aktiv. |

## Kjør en lane

1. Fra rotmappen til repositoriet lager du et lite miljø for kontrollen. Bruk
   Python 3.10 eller nyere: enhetstestene består på 3.10, 3.11, 3.12, 3.13, 3.14
   og 3.15, og eldre versjoner er ikke prøvd. Python-versjonen for lanen trenger ikke
   å være installert.

   ```powershell
   python -m venv .venv-compat
   ```

   På Linux eller macOS bruker du `python3 -m venv .venv-compat`, og kjører
   `./.venv-compat/bin/python` der kommandoene nedenfor viser
   `.\.venv-compat\Scripts\python.exe`. Kontrollen trenger pip- `--report`
   valget og er bare testet med pip 26.1 og 26.3, så bruk pip 26 eller nyere.

2. Kontroller én lane eller alle:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Les statuslinjen for hver kravfil (se tabellen nedenfor).
   er `0` når alle filene løses eller er forventede feil, `1`
   når en lane-kontroll mislyktes, og `2` når noe er galt med verktøyet,
   indeksen eller `lanes.json`en annen feil `2` er ikke bevis på noe om lanen: kjør den på nytt.

pip leser pakkeindeksen fra **din egen pip-konfigurasjon**. Kontrollen
godtar ikke et indeksvalg, skriver aldri ut indeksadressen og
lagrer den aldri i en fil. Ikke legg til en indeksadresse, token eller legitimasjon i noen
fil i denne mappen.

## Les resultatet

| Status | Betydning |
|---|---|
| `RESOLVES` | pip fant en wheel for hver pakke på denne Python-versjonen og plattformen. |
| `NO WHEEL FOR <platform>` | Minst ett krav har ingen installerbar wheel. Linjene om hindringer angir pakken, versjonen og årsaken (for eksempel `Requires-Python`, ingen wheel for denne taggen eller bare en release candidate). |
| `CONFLICT` | Alle pakker har en wheel, men versjonsbindingene kan ikke oppfylles samtidig. De motstridende pakkene er navngitt. |
| `EXPECTED-FAIL` | Settet feiler slik `lanes.json` det skal, og årsaken skrives ut. |
| `UNEXPECTED-PASS` | Et sett som er oppført som forventet feil, løses nå. Fjern det fra `expected_fail` og feir. |
| `ERROR` | Verktøyet eller indeksen hadde et problem (tidsavbrudd, HTTP-feil). Kjør på nytt. |

Pakketabellen viser hver løste pakke med versjonen og wheel-taggen.
En `*` markerer en pakke som er oppført i kravfilen. De andre ble
hentet inn som avhengigheter.

En blokkering merket `(needed by <package>)` er en avhengighet som pip oppdaget gjennom
en annen pakke. pip-merknaden om utelatte utgivelser angir ikke hvilket prosjekt
hver utgivelse tilhører, så kontrollen bruker ikke denne merknaden for en slik blokkering,
eller for noen blokkering den finner i en kjøring med flere krav. Den rapporterer
`no-wheel` med mindre pip selv sier at pakken krever en annen
Python. Kontrollen bruker merknaden bare når den spør pip om ett krav
alene. Derfor `--no-diagnose`, som hopper over slike kjøringer med ett enkelt krav,
viser en pakke der den nyeste utgivelsen krever en annen Python som `no-wheel`.

For å få hele bildet for én Python-versjon kontrollerer du en kravfil direkte:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

For å fylle ut en matrise med flere Python-versjoner og plattformer (dette tar en stund;
`--record` lagrer hver celle, og `--reuse` hopper over celler som allerede er lagret):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Bruk `--list` for å se hvert kravsett, hver plattform og hver lane.

## Slik fungerer det

For hver celle (ett kravsett, én Python-versjon, én plattform) kjører kontrollen

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

og leser JSON-rapporten fra pip-utdataene. Ingenting installeres, og
rapporten (som inneholder nedlastingsadresser) trimmes i minnet, slik at disse
adressene aldri havner i en fil.

- **Hvorfor det er rimelig:** indeksen leverer pakkemetadata, så pip
  laster ikke ned store wheels for å løse avhengighetene.
- **Hvorfor `--only-binary=:all:`:** kurset ikke bør kompilere pakker på en
  elevs bærbare PC. En pakke som bare har en kildeutgivelse, regnes som «ingen wheel».
- **Miljømarkører:** kontrollen forteller pip hvilke `sys_platform`,
  `os_name` og lignende verdier som gjelder for målplattformen. Bare markørene
  som er oppført i `allowed_marker_overrides` kan overstyres.
- **Hoppede over linjer:** hvis en linjes egen markør er usann for målversjonen av Python (for
  eksempel `foundry-local-sdk>=2.5.0; python_version < "3.15"` kontrollert på 3.15),
  hopper pip over linjen uten noen feil. Kontrollen skriver ut en `note:` for hver
  linje som hoppes over, slik at en markør ikke ved et uhell kan skjule en manglende wheel. For å få
  pip til å feile tydelig, behold en vanlig nedre versjonsgrense og utelat markøren.
- **Finne årsaken:** når en hel fil feiler, tester kontrollen hvert
  krav alene, fjerner dem som feiler og løser resten på nytt.
  Slik kan én lane-kjøring navngi flere hindringer (og hvordan en faktisk konflikt
  skilles fra en manglende wheel).
- **Releasekandidater:** hvis bare en forhåndsutgivelse kan installeres, er statusen
  er `NO WHEEL` med mindre settet ber om `pre` i `lanes.json`.

### Plattformer

| Navn i `lanes.json` | Betydning |
|---|---|
| `win_amd64` | Windows på x86-64. |
| `manylinux2014_x86_64` | Linux med den eldste vanlige wheel-taggen. |
| `manylinux_2_28_x86_64` | Linux med en aktuell glibc. Bruk denne for Linux-lanes: NumPy 2.3 og nyere publiserer bare `manylinux_2_27` og `manylinux_2_28` wheels, så `manylinux2014_x86_64` gir feilaktige «ingen wheel»-resultater for dem. |
| `macosx_14_0_arm64` | macOS på Apple Silicon. |

## Endre en lane

Alt ligger i `lanes.json`.

1. Hvis du vil legge til et kravsett, legger du til en oppføring under `requirement_sets`. Pek den
   mot en fil (`"file": "requirements.txt"`), mot `pip:` listen i en conda-fil
   (`"file": "environment.yml", "section": "pip"`), eller list linjene inline
   (`"inline": ["numpy>=2"]`).
2. Hvis du vil bruke den i en lane, legger du til navnet i lanens `sets`. Disse settene må løses.
3. Hvis du vil registrere et kjent problem, flytter du settet til `expected_fail` med
   pakkene og en begrunnelse på minst én setning:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Kjør lanen på nytt. Når en blokkering opphører, ser du `UNEXPECTED-PASS`,
   , som er signalet om å oppdatere `lanes.json` og planen.

## Registrer kjøringene for testene

Fixture-filene er resolverens svar med alle adresser fjernet. For hver pip-
kjøring beholder en fixture kravlinjene, avslutningskoden, pip-feilteksten og
en trimmet rapport: pakkenavn, versjon, wheel-filnavn og om den var
forespurt, trukket tilbake eller begrenset av `Requires-Python`. Den beholder aldri en nedlastings-
adresse, en filhash, indeksadressen eller en lokal sti. Registrer dem på nytt
etter at du endrer `lanes.json` eller en kravfil:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Spill av på nytt uten pip eller nettverk:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

En fixture er «foreldet» når kravlinjene, Python-versjonen,
plattformen eller markøroverstyringene er endret. Kontrollen sier fra i stedet for
å gjette.

## Kjør testene

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

Testene fungerer uten nett. De kontrollerer også at ingen distribuert fil inneholder en URL, en
nedlastingslenke, filhash eller lokal sti.

## Hva kontrollen ikke kan fortelle deg

- **Conda-pakker.** `pytorch`, `torchvision` og `opencv` i conda-filene
  er ikke pip-pakker og kontrolleres ikke. Det
  `conda-pins-proxy` settet spør bare pip om de samme versjonsbindingene
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` og så videre). Conda-
  byggene er separate, så betrakt dette settet som en pekepinn, ikke som et bevis.
- **Om koden kjører.** Et løst sett kan fortsatt feile ved import eller under
  kjøring. Bruk `etc/notebook-tests` til å kjøre notebooks.
- **Hva som faktisk finnes oppstrøms.** Resultatet beskriver pakkeindeksen som pip
  er konfigurert til å bruke. En nyere wheel kan finnes på en annen indeks, og en indeks
  kan ligge etter det offentlige registeret.
- **Offentlig CI.** GitHub-hostede runners bruker det offentlige registeret. En grønn kjøring
  der viser hva det offentlige registeret tilbyr. Det beviser ikke at indeksen
  på din egen maskin tilbyr de samme filene.
- **Pakker som installeres fra Git.** Kravlinjer med URL-er eller stier blir
  avvist med vilje, slik at en kravfil ikke kan sende kontrollen til en annen indeks.

Hvis du stopper en kjøring tidlig, slett `.compat-check-work` mappen den etterlater
seg, eller velg et annet sted med `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->