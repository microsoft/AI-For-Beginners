# Reproduserbar kjøring av notatbøker

Denne kjøreren hjelper bidragsytere med å vise hvilke celler i notatboken som faktisk ble kjørt, ved å oppgi
hvilken kildeversjon og hvilket Python-miljø som ble brukt. Den lagrer kopier av kjørte notatbøker
og en JSON-rapport uten å erstatte kilde-notatbøkene.

En vellykket kjøring er ikke et bevis på modellkvalitet. Vurder læringsmålene,
evalueringsmetoden og de målte resultatene i tillegg til kjøringsrapporten.
Oversettelsesmapper utelates alltid.

## Klargjør et isolert miljø

Bruk den Python-versjonen som støttes av leksjonen du gjennomgår. Et virtuelt
miljø holder pakkene adskilt fra andre leksjoner og fra systemets
Python. Installer først avhengighetene som er kompatible med leksjonen, og deretter kjørerverktøyene
fra denne mappen.

For eksempel fra rotmappen til depotet i PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Bruk organisasjonens godkjente pakkekilde eller rutingsomslag for installasjoner.
Ikke legg interne URL-er til pakkekilder eller påloggingsinformasjon i requirements-filer.
Kjøreren installerer ikke pakker eller laster ned PR-kode for deg.

Kjørerverktøyene inkluderer ikke PyTorch, TensorFlow, datasett eller modellvekter.
Bruk et eget miljø for hver inkompatible avhengighetsstakk. Ikke bland
TensorFlow- og PyTorch-miljøene for leksjonene bare for å kjøre alle testseriene med én
kommando.

## Kjør en hel notatbok

Gå først gjennom koden i notatboken: kjøring kan laste ned data, opprette filer i
leksjonsmappen og få tilgang til miljøet ditt. Kjøreren er ikke en sandkasse.
Hver notatbok får en ny kjerne som bruker den samme Python-kjørbare filen som starter
kjøreren, uavhengig av det lagrede kjernenavnet i notatboken.

Kilderoten kan være denne utsjekkingen eller en separat utsjekking av den nøyaktige PR-
versjonen. Velg en ny mappe for bevismateriale **utenfor** den utsjekkingen:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Bruk `--notebook` flere ganger for å kjøre flere notatbøker. Du kan også velge
én forhåndsdefinert testserie:

| Testserie | Kildeomfang | Relatert PR |
|---|---|---|
| `nlp` | Sju NLP-notatbøker med PyTorch, inkludert GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Introduksjon til Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim-innbygginger | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Disse testseriene angir filbaner, ikke godkjente eller sammenslåtte implementasjoner. En notatbok
som mangler i den valgte utsjekkingen, gir en eksplisitt feil i stedet for å bli hoppet over.
Pek `--root` på den aktuelle gjennomgåtte PR-utsjekkingen når du tester et tillegg.
Behold skriptet for kjøreren på denne grenen, og kjør det mot den separate kilden:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` er en grense i sekunder **per celle**, inkludert trening/nedlasting
celler. En feil eller tidsavbrudd gjør at kommandoen avsluttes med en status som ikke er null, og bevarer den
delvis kjørte notatboken. Eksisterende mapper for bevismateriale overskrives aldri.
Notatboktagger som `skip-execution` eller `raises-exception` skjuler ikke feil.

## Bruk røyketestresultater på en redelig måte

En røyketest kjører bare de første få ikke-tomme kodecellene. Den kan raskt avdekke en
import- eller oppstartsfeil, men beviser ikke at trening,
evaluering eller senere øvelser fungerer.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Rapporten angir `smoke_passed`, aldri `passed`, selv om notatboken er kortere
enn grensen for røyketesten. En full kjøring godtar aldri `--max-cells`. Ingen av modusene
skriver modeller om i det stille, reduserer antall epoker eller erstatter utilgjengelige ressurser.

## Tolk bevismaterialet

Les `report.json` sammen med de kjørte notatbøkene under `notebooks/`.
Rapportene inneholder Git-versjonen og et flagg for lokale endringer, SHA-256-hasher for kilden, den kjørbare
filens/versjon, installerte pakkeversjoner, ønsket seed/enhet, antall celler
medgått tid, konsistens i avhengighetene og kjøringsfeil.

Kjøreren fjerner lagrede resultater før kjøring, krever at `pip check` bestås,
bruker som standard CUDA-innstillinger som gjør CPU-en synlig, og setter seed for Python og eventuelle installerte
NumPy-/og PyTorch-pakker før hver notatbok. Bruk `--device auto` for å beholde
miljøets GPU-synlighet, og `--seed` for å endre startverdien for seed. Koden i notatboken
kan overstyre disse innstillingene; dokumenter hvordan den oppfører seg. Tilfeldige seed alene
garanterer ikke identiske resultater på tvers av maskinvare, pakkeversjoner eller datasett.

For reproduserbarhet bør du bruke en ren utsjekking og ta vare på spesifikasjonen for det kompatible miljøet
i tillegg til versjonsoversikten. Et flagg for lokale endringer varsler om at
innsjekkingen alene ikke kan gjenskape kilden: ta også vare på den gjennomgåtte oppdateringen.
Pakkeoversikter inneholder navn/og versjoner, ikke URL-er til private registre.
Kjørte resultater og feilmeldinger kan fortsatt inneholde sensitiv informasjon;
gå gjennom artefaktene før du deler dem.

Bruk disse tilleggskontrollene for bidragene som er gjennomgått:

| Område | Bevismateriale som bør undersøkes i tillegg til vellykket kjøring |
|---|---|
| NLP-avhengigheter | Støttet Python-versjon, konfliktfri avhengighetsløsning, faktiske modeller som ble brukt, og eventuelle utelatte nedlastinger av forhåndstrente vektorer. En endret eller delvis kjøring er ikke en uendret full kjøring. |
| DQN | Trening/evalueringsbelønninger, antall episoder, seed og målt kjøretid på CPU. Ikke trekk slutninger om konvergens ut fra at det ikke oppstår unntak. |
| NER | Konsekvent håndtering av ugyldige/eller foreldreløse BIO-tagger mellom entitetsdekoderen og evalueringen; et lite, eksplisitt eksempel samt resultater på entitetsnivå for data som holdes tilbake. |
| Lightning | Faktiske kall til trenings-, validerings- og testsløyfene; logger/plotteutdata. `trainer.fit(...)` utøver ikke testsløyfen. |
| Gensim | Artikler som bare inneholder ukjente ord, tom bunting og uavhengige startinnbygginger for hver sammenligning. |

Kjøreren registrerer hva som skjedde; den sertifiserer ikke automatisk disse
vitenskapelige kontrollene eller erklærer usikre kombinasjoner av pakker som trygge.

## Test kjøreren

Kjørertestene kjører små, genererte notatbøker i midlertidige Git-repositorier.
Ytterligere tester av leksjonslogikk laster inn faktiske definisjoner fra PyTorch-
introduksjonsnotatboken og notatbøkene om genetiske algoritmer, ved hjelp av lette tensor-dobler
der det er nødvendig. De trenger avhengighetene til kjøreren, men ingen ML-pakker,
datasett eller nedlastinger av modeller.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Testene dekker bevaring av kilden, valg av arbeidsmappe for/tolken,
nye kjerner, synlige cellefeil og tidsavbrudd, manglende notatbøker, eksplisitt rapportering av
røyketester, avhengighetskonflikter og utelatte baner.
Leksjonskontrollene dekker parameter-/gradientoppdateringer, tilbakesporing for N-dronninger og
utdataene fra PyTorch-segmenteringsmodellene. For den siste sjekker de kilden til
notatboken og kontrollerer at modellene returnerer rå skårer, slik tapsfunksjonen og
masketerskelen forventer. De dokumenterer ikke faktisk kjøring med PyTorch eller
konvergens i treningen.

NLP-hjelperen og NER-regresjonstestene krever i tillegg NumPy fra leksjonens
avhengigheter, men ikke PyTorch, TensorFlow, datasett eller nedlastinger av modeller:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Disse laster inn de faktiske hjelpefunksjonene og forberedelses-/og evalueringscellene i notatboken.
Lette rammeverksdobler kontrollerer tap vektet etter utvalgsstørrelse, ukjente
tokener, setningsinndelinger for data som holdes tilbake og utfyllingsmasker; full kjøring av rammeverket
er fortsatt et eget valideringstrinn.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->