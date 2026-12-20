# Python-compatibiliteitschecker

Gebruik deze map om één vraag te beantwoorden voordat je een Python-versie wijzigt in
de cursus: **kunnen alle requirementsbestanden in een traject worden geïnstalleerd vanuit wheels op
die Python-versie?**

De checker vraagt de resolver van pip. Er wordt nooit een pakket geïnstalleerd, er wordt nooit iets vanaf de broncode gebouwd
en er wordt geen notebookcode uitgevoerd. Een laptop met één Python-versie
kan daarom Python 3.11, 3.12, 3.13, 3.14 en 3.15 beoordelen op Windows en
Linux. De doelversie van Python is alleen een getal dat aan pip wordt doorgegeven.

> **Concept voor beoordeling door de beheerders.** Niets in deze map wordt uitgevoerd in CI. De
> workflow in `ci-draft/` wordt bewust buiten `.github/` gehouden.

## Wat staat er in deze map

| Pad | Doel |
|---|---|
| `check_lane.py` | De checker. Deze gebruikt alleen de standaardbibliotheek van Python. |
| `lanes.json` | Trajectdefinities, requirementsets, platforms en de lijst met verwachte fouten. |
| `fixtures/` | Opgenomen resolveruitvoeringen, zodat de tests en `--from-fixtures` offline werken. |
| `tests/` | Offline unittests. Deze starten pip nooit op. |
| `ci-draft/lane-checks.yml` | Conceptworkflow voor GitHub Actions, niet actief. |

## Een traject uitvoeren

1. Maak vanuit de hoofdmap van de repository een kleine omgeving voor de checker. Gebruik
   Python 3.10 of nieuwer: de unittests slagen op 3.10, 3.11, 3.12, 3.13, 3.14
   en 3.15; oudere versies zijn niet getest. De Python-versie van het traject hoeft
   niet geïnstalleerd te zijn.

   ```powershell
   python -m venv .venv-compat
   ```

   Gebruik op Linux of macOS `python3 -m venv .venv-compat`, en voer
   `./.venv-compat/bin/python` uit waar hieronder de opdrachten
   `.\.venv-compat\Scripts\python.exe`staan. De checker heeft pip's `--report`
   optie nodig en is alleen getest met pip 26.1 en 26.3; gebruik daarom pip 26 of nieuwer.

2. Controleer één traject of ze allemaal:

   ```powershell
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane A
   .\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --jobs 3
   ```

3. Lees de statusregel voor elk requirementsbestand (zie de tabel hieronder). De
   afsluitcode is `0` als elk bestand wordt opgelost of een verwachte fout oplevert, `1`
   als een trajectcontrole is mislukt en `2` als er iets mis is met de tool,
   de index of `lanes.json`. Een `2` is geen bewijs over het traject: voer de opdracht opnieuw uit.

pip leest de pakketindex uit **je eigen pip-configuratie**. De checker
accepteert geen indexoptie, drukt het indexadres nooit af en schrijft het nooit
naar een bestand. Voeg geen indexadres, token of inloggegevens toe aan een
bestand in deze map.

## Het resultaat lezen

| Status | Betekenis |
|---|---|
| `RESOLVES` | pip heeft voor elk pakket een wheel gevonden voor deze Python-versie en dit platform. |
| `NO WHEEL FOR <platform>` | Ten minste één requirement heeft geen installeerbare wheel. De blokkerende regels vermelden het pakket, de versie en de reden (bijvoorbeeld `Requires-Python`, geen wheel voor deze tag, of alleen een release candidate). |
| `CONFLICT` | Elk pakket heeft een wheel, maar niet aan alle vastgepinde versies kan tegelijk worden voldaan. De conflicterende pakketten worden genoemd. |
| `EXPECTED-FAIL` | De set mislukt zoals `lanes.json` aangeeft dat dit zou moeten, en de reden wordt weergegeven. |
| `UNEXPECTED-PASS` | Een set die als verwachte fout is vermeld, kan nu wel worden opgelost. Verwijder deze uit `expected_fail` en vier het. |
| `ERROR` | Er was een probleem met de tool of de index (time-out, HTTP-fout). Voer de opdracht opnieuw uit. |

De pakkettabel vermeldt elk opgelost pakket met de versie en wheel-tag.
Een `*` geeft aan dat een pakket is opgenomen in het requirementsbestand. De overige pakketten zijn
als afhankelijkheden opgehaald.

Een blokkerend pakket met de markering `(needed by <package>)` is een afhankelijkheid waaraan pip heeft voldaan via
een ander pakket. De notitie van pip over overgeslagen releases vermeldt niet bij welk project
elke release hoort. Daarom gebruikt de checker die notitie niet voor zo'n blokkerend pakket,
of voor een blokkerend pakket dat wordt gevonden bij een controle van meerdere requirements. De checker meldt
`no-wheel` tenzij pip zelf zegt dat het pakket een andere Python-
versie nodig heeft. De checker gebruikt de notitie alleen wanneer pip wordt bevraagd over één requirement
afzonderlijk. Daarom `--no-diagnose`, die zulke controles met één requirement overslaat,
toont `no-wheel`.

als een pakket waarvan de nieuwste release een andere Python-versie nodig heeft. Voer deze opdracht uit om het volledige beeld voor één Python-versie te krijgen:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --set root-requirements --python 3.15.3 --platform win_amd64
```

Vul een matrix met meerdere Python-versies en platforms in (dit duurt even;
`--record` slaat elke cel op en `--reuse` slaat cellen over die al zijn opgeslagen):

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --matrix `
  --python 3.14 --python 3.15.3 --platform win_amd64 `
  --jobs 3 --max-pip 4 --record .\matrix-records --reuse --markdown matrix.md
```

Gebruik `--list` om alle requirementsets, platforms en trajecten te zien.

## Hoe het werkt

Voor elke cel (één requirementset, één Python-versie, één platform) voert de checker

```text
python -m pip install --dry-run --ignore-installed --only-binary=:all:
    --python-version <X.Y[.Z]> --implementation cp --platform <tag>
    --target <scratch folder> --report - -r <requirement lines>
```

uit en leest het JSON-rapport uit de uitvoer van pip. Er wordt niets geïnstalleerd en het
rapport (waarin downloadadressen staan) wordt in het geheugen opgeschoond, zodat die
adressen nooit in een bestand terechtkomen.

- **Waarom dit weinig kost:** de index levert pakketmetadata, zodat pip geen
  grote wheels hoeft te downloaden om ze op te lossen.
- **Waarom `--only-binary=:all:`:** de cursus geen pakketten op de laptop van een cursist moet compileren. Een pakket dat alleen als broncode beschikbaar is, geldt als 'geen wheel'.
  op de laptop van de cursist. Een pakket dat alleen als broncode beschikbaar is, geldt als 'geen wheel'.
- **Omgevingsmarkers:** de checker geeft pip door welke `sys_platform`,
  `os_name` en vergelijkbare waarden gelden voor het doelplatform. Alleen de markers
  die zijn vermeld in `allowed_marker_overrides` kunnen worden overschreven.
- **Overgeslagen regels:** als de eigen marker van een regel onwaar is voor de doelversie van Python (bijvoorbeeld
  bijvoorbeeld `foundry-local-sdk>=2.5.0; python_version < "3.15"` gecontroleerd op 3.15),
  slaat pip de regel zonder fout over. De checker toont een `note:` voor elke
  overgeslagen regel, zodat een marker niet per ongeluk een ontbrekende wheel kan verbergen. Laat een gewone ondergrens staan en laat de marker weg om
  pip luid en duidelijk te laten falen.
- **De boosdoener vinden:** als een volledig bestand mislukt, controleert de checker elke
  requirement afzonderlijk, verwijdert de requirements die mislukken en lost de rest opnieuw op.
  Zo kan één uitvoering van een traject meerdere blokkerende pakketten benoemen (en kan een echt conflict
  worden onderscheiden van een ontbrekende wheel).
- **Release candidates:** als alleen een prerelease kan worden geïnstalleerd, is de status
  dan `NO WHEEL` tenzij de set vraagt om `pre` in `lanes.json`.

### Platforms

| Naam in `lanes.json` | Waar dit voor staat |
|---|---|
| `win_amd64` | Windows op x86-64. |
| `manylinux2014_x86_64` | Linux met de oudste gangbare wheel-tag. |
| `manylinux_2_28_x86_64` | Linux met een actuele glibc. Gebruik deze voor Linux-trajecten: NumPy 2.3 en nieuwer publiceren alleen `manylinux_2_27` en `manylinux_2_28` wheels, dus `manylinux2014_x86_64` levert daarvoor ten onrechte 'geen wheel'-resultaten op. |
| `macosx_14_0_arm64` | macOS op Apple silicon. |

## Een traject wijzigen

Alles staat in `lanes.json`.

1. Voeg een item toe onder `requirement_sets`. Verwijs het
   naar een bestand (`"file": "requirements.txt"`), naar de `pip:` lijst van een conda-bestand
   (`"file": "environment.yml", "section": "pip"`)of geef de regels inline op
   (`"inline": ["numpy>=2"]`).
2. Voeg de naam toe aan de `sets`van het traject om de set daarin te gebruiken. Deze sets moeten kunnen worden opgelost.
3. Verplaats de set naar `expected_fail` om een bekend probleem vast te leggen, met de
   pakketten en een reden van ten minste één zin:

   ```json
   {"set": "tensorflow-datasets", "packages": ["promise"], "reason": "tensorflow-datasets 4.9.6 needs promise, which is published only as a source release."}
   ```

4. Voer het traject opnieuw uit. Wanneer een blokkerend pakket niet langer blokkeert, zie je `UNEXPECTED-PASS`,
   wat het signaal is om `lanes.json` en het plan bij te werken.

## Uitvoeringen vastleggen voor de tests

Fixtures bevatten de antwoorden van de resolver, met alle adressen verwijderd. Voor elke uitvoering van pip
bevat een fixture de requirementregels, de afsluitcode, de fouttekst van pip en
een opgeschoond rapport: pakketnaam, versie, wheel-bestandsnaam en of het pakket
rechtstreeks is aangevraagd, ingetrokken of beperkt door `Requires-Python`. Een downloadadres
een bestands-hash, het indexadres of een lokaal pad wordt nooit opgeslagen. Leg de gegevens opnieuw vast
nadat je `lanes.json` of een requirementsbestand hebt gewijzigd:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --record etc\compat-check\fixtures
```

Speel de uitvoering opnieuw af zonder pip of netwerk:

```powershell
.\.venv-compat\Scripts\python.exe etc\compat-check\check_lane.py --lane all --from-fixtures etc\compat-check\fixtures
```

Een fixture is 'verouderd' wanneer de requirementregels, de Python-versie, het
platform of de markeroverrides zijn gewijzigd. De checker meldt dit in plaats van
een gok te doen.

## De tests uitvoeren

```powershell
python -m unittest discover -s etc/compat-check/tests -v
```

De tests werken offline. Ze controleren ook dat geen geleverd bestand een URL, een
downloadlink, een bestands-hash of een lokaal pad bevat.

## Wat de checker je niet kan vertellen

- **Conda-pakketten.** `pytorch`, `torchvision` en `opencv` in de conda-bestanden
  zijn geen pip-pakketten en worden niet gecontroleerd. De
  `conda-pins-proxy` set vraagt pip alleen naar dezelfde vastgepinde versies
  (`numpy==1.26.*`, `scipy==1.13.*`, `matplotlib==3.9.*` enzovoort). De conda-
  builds staan los hiervan, dus beschouw die set als een aanwijzing en niet als bewijs.
- **Of de code werkt.** Een opgeloste set kan bij het importeren of uitvoeren nog steeds fouten geven
  tijdens runtime. Gebruik `etc/notebook-tests` om notebooks uit te voeren.
- **De waarheid bij de upstream-bron.** Het resultaat beschrijft de pakketindex die je pip
  hebt ingesteld. Mogelijk bestaat er een nieuwere wheel op een andere index, en een index
  kan achterlopen op het openbare register.
- **Openbare CI.** GitHub-runners gebruiken het openbare register. Een geslaagde uitvoering
  daar laat zien wat het openbare register aanbiedt. Dit bewijst niet dat de index
  op je eigen machine dezelfde bestanden aanbiedt.
- **Pakketten die vanuit Git worden geïnstalleerd.** Requirementregels met URL's of paden worden
  bewust geweigerd, zodat een requirementsbestand de checker niet naar een andere index kan sturen.

Verwijder de map die een uitvoering achterlaat `.compat-check-work` als je de uitvoering voortijdig stopt,
of kies een andere locatie met `--work-dir`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->