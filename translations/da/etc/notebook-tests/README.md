# Reproducerbar notebook-kørsel

Denne runner hjælper bidragydere med at vise, hvilke notebook-celler der faktisk blev kørt, ved hjælp af
hvilken kildekoderevision og hvilket Python-miljø. Den gemmer kopier af notebooks med udført kode
og en JSON-rapport uden at erstatte kilde-notebooksene.

En vellykket kørsel er ikke et bevis på modellens kvalitet. Gennemgå læringsmålene,
evalueringsmetoden og de målte resultater såvel som kørselens
rapport. Oversættelsesmapper udelades altid.

## Klargør et isoleret miljø

Brug den Python-version, der understøttes af den lektion, du gennemgår. Et virtuelt
miljø holder pakkernes installationer adskilt fra andre lektioner og fra din systems
Python. Installér først lektionens kompatible afhængigheder og derefter runnerens
værktøjer fra denne mappe.

For eksempel fra arkivets rodmappe i PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Brug din organisations godkendte pakkekilde eller routing-wrapper til installationer.
Indsæt ikke interne URL'er til pakkekilder eller legitimationsoplysninger i requirements-filer.
Runneren installerer ikke pakker eller downloader PR-kode for dig.

Værktøjerne omfatter ikke PyTorch, TensorFlow, datasæt eller modelvægte.
Brug et separat miljø til hver inkompatibel afhængighedsstak. Bland ikke
TensorFlow- og PyTorch-lektionsmiljøerne blot for at køre alle testpakker med én
kommando.

## Kør en hel notebook

Gennemgå først notebookens kode: Kørsel af den kan downloade data, oprette filer i
lektionsmappen og få adgang til dit miljø. Runneren er ikke en sandkasse.
Hver notebook får en ny kerne, der bruger den samme Python-eksekverbare fil, som starter
runneren, uanset notebookens gemte kernenavn.

Kilderoden kan være denne checkout eller en separat checkout af den nøjagtige PR-
revision. Vælg en ny evidensmappe **uden for** den checkout:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Brug `--notebook` flere gange for at køre flere notebooks. Alternativt kan du vælge
én foruddefineret testpakke:

| Testpakke | Kildedækning | Relateret PR |
|---|---|---|
| `nlp` | Syv NLP-notebooks med PyTorch, herunder GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | NER med PyTorch | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Introduktion til Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim-indlejringer | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Disse testpakker angiver stier, ikke godkendte eller flettede implementeringer. En notebook,
der mangler i den valgte checkout, giver en eksplicit fejl i stedet for at blive sprunget over.
Peg `--root` på den relevante gennemgåede PR-checkout, når du tester en tilføjelse.
Behold harness-scriptet på denne gren, og kør det mod den separate kilde:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` er en grænse i sekunder **pr. celle**, inklusive trænings-/og download-
celler. En fejl eller timeout får kommandoen til at afslutte med en status, der angiver fejl, og bevarer den
delvist udførte notebook. Eksisterende evidensmapper overskrives aldrig.
Notebook-tags som `skip-execution` eller `raises-exception` skjuler ikke fejl.

## Brug smoke-testresultater ærligt

En smoke-testkørsel udfører kun de første få ikke-tomme kodeceller. Den kan hurtigt afsløre en
import- eller opsætningsfejl, men den fastslår ikke, at træning,
evaluering eller senere øvelser fungerer.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

Rapporten angiver `smoke_passed`, aldrig `passed`, selv hvis notebooken er kortere
end smoke-testgrænsen. En fuld kørsel accepterer aldrig `--max-cells`. Ingen af tilstandene
omskriver stiltiende modeller, reducerer antal epoker eller erstatter utilgængelige aktiver.

## Fortolk evidensen

Læs `report.json` sammen med de udførte notebooks under `notebooks/`.
Rapporterne indeholder Git-revisionen og dirty-flaget, SHA-256-hashværdier for kilden, Python-
fortolkerens/version, installerede pakkeversioner, ønsket seed/enhed, antal celler
forløbet tid, konsistens mellem afhængigheder og kørselsfejl.

Runneren rydder gemte output før kørslen, kræver, at `pip check` består,
bruger som standard CUDA-indstillinger, der kun gør CPU'en synlig, og angiver seed for Python og eventuelle installerede
NumPy/-/PyTorch-pakker før hver notebook. Brug `--device auto` for at bevare dit
miljøs GPU-synlighed, og brug `--seed` for at ændre den indledende seed. Notebook-
kode kan tilsidesætte disse indstillinger; dokumentér dens adfærd. Tilfældige seeds alene
garanterer ikke identiske resultater på tværs af hardware, pakkeversioner eller datasæt.

Brug en ren checkout for at sikre reproducerbarhed, og gem den kompatible miljøspecifikation
sammen med versionsoversigten. Et dirty-flag advarer om, at
committet alene ikke kan reproducere kilden: Bevar også den gennemgåede patch.
Pakkeoversigter indeholder navne/og versioner i stedet for private URL'er til pakkeregistre.
Udførte output og fejlmeddelelser kan stadig indeholde følsomme oplysninger;
gennemgå artefakterne, før du deler dem.

Brug disse yderligere kontroller for de gennemgåede bidrag:

| Område | Evidens, der skal undersøges ud over vellykket kørsel |
|---|---|
| NLP-afhængigheder | Understøttet Python-version, ren løsning af afhængigheder, de modeller, der faktisk bruges, og eventuelle udeladte downloads af forudtrænede vektorer. En ændret eller delvis kørsel er ikke en uændret fuld kørsel. |
| DQN | Trænings-/og evalueringsbelønninger, antal episoder, seed og målt CPU-kørselstid. Udled ikke konvergens af, at der ikke opstod undtagelser. |
| NER | Ensartet håndtering af ugyldige/eller forældreløse BIO-tags mellem entitetsafkoderen og evalueringen; et lille eksplicit eksempel samt entitetsresultater på holdte data. |
| Lightning | Faktiske kald til trænings-, validerings- og testsløjfer; logger-/og plotningsoutput. `trainer.fit(...)` afprøver ikke testsløjfen. |
| Gensim | Artikler, der kun indeholder ukendte ord, tom batching og uafhængige startindlejringer for hver sammenligning. |

Runneren registrerer, hvad der skete; den certificerer ikke automatisk disse
videnskabelige kontroller og erklærer heller ikke kombinationer af pakker uden understøttelse for sikre.

## Test harnesset

Runnerens tests kører små, genererede notebooks i midlertidige Git-arkiver.
Yderligere tests af lektionslogik indlæser faktiske definitioner fra introduktionsnotebooken til PyTorch
og notebooken om genetiske algoritmer, og bruger letvægts-tensorerstatninger
hvor det er nødvendigt. De kræver harness-afhængighederne, men ingen ML-pakker,
datasæt eller modeldownloads.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

Testene dækker kildebevarelse, valg af/fortolkerens arbejdsmappe,
nye kerner, synlige cellefejl og timeouts, manglende notebooks, eksplicit
smoke-testrapportering, afhængighedskonflikter og udeladte stier.
Lektionskontrollerne dækker parameter-/og gradientopdateringer, backtracking for N dronninger og
outputtet fra PyTorch-segmenteringsmodellerne. For den sidste kontrol læser de
notebookens kildekode og kontrollerer, at modellerne returnerer rå scores, sådan som loss-funktionen og
masketærsklen forventer. De dokumenterer ikke faktisk PyTorch-kørsel eller
konvergens i træningen.

NLP-hjælperen og NER-regressionstestene kræver desuden NumPy fra lektionens
afhængigheder, men ikke PyTorch, TensorFlow, datasæt eller modeldownloads:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Disse indlæser de faktiske hjælpefunktioner og notebookens forberedelses-/og evaluerings-
celler. Letvægts-erstatninger for frameworks kontrollerer tab vægtet efter prøvestørrelse, ukendte
tokens, opdelinger af holdte sætninger og udfyldningsmasker; fuld kørsel af frameworket
er fortsat et separat valideringstrin.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->