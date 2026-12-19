# Uitvoering van notebooks reproduceerbaar maken

Deze runner helpt bijdragers te laten zien welke notebookcellen daadwerkelijk zijn uitgevoerd, met
welke bronrevisie en Python-omgeving. Hij slaat kopieën van uitgevoerde notebooks
en een JSON-rapport op zonder de bronnotebooks te vervangen.

Een geslaagde uitvoering is geen bewijs van de kwaliteit van het model. Beoordeel de leerdoelen,
de evaluatiemethode en de gemeten resultaten naast het uitvoeringsrapport.
Vertaalmappen worden altijd uitgesloten.

## Een geïsoleerde omgeving voorbereiden

Gebruik de Python-versie die wordt ondersteund door de les die je beoordeelt. Een virtuele
omgeving houdt de pakketten gescheiden van andere lessen en van de Python-installatie
op je systeem. Installeer eerst de compatibele afhankelijkheden van de les en daarna de
hulpmiddelen van deze map.

Bijvoorbeeld, vanuit de hoofdmap van de repository in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Gebruik voor installaties de door je organisatie goedgekeurde pakketbron of routeringswrapper.
Zet geen interne URL's van pakketfeeds of inloggegevens in requirements-bestanden.
De runner installeert geen pakketten en downloadt geen PR-code voor je.

De hulpmiddelen bevatten geen PyTorch, TensorFlow, datasets of modelgewichten.
Gebruik een aparte omgeving voor elke incompatibele afhankelijkheidsstack. Combineer de
TensorFlow- en PyTorch-omgevingen voor lessen niet alleen om alle suites in één
opdracht uit te voeren.

## Een volledig notebook uitvoeren

Beoordeel eerst de notebookcode: uitvoering ervan kan gegevens downloaden, bestanden aanmaken in
de lesmap en toegang krijgen tot je omgeving. De runner is geen sandbox.
Elk notebook krijgt een nieuwe kernel met dezelfde Python-interpreter waarmee
de runner wordt gestart, ongeacht de opgeslagen kernelnaam van het notebook.

De bronhoofdmap kan deze checkout zijn of een aparte checkout van de exacte
PR-revisie. Kies een nieuwe map voor bewijsmateriaal **buiten** die checkout:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Gebruik `--notebook` meer dan één keer om meerdere notebooks uit te voeren. Je kunt ook
een vooraf gedefinieerde suite selecteren:

| Suite | Brondekking | Gerelateerde PR |
|---|---|---|
| `nlp` | Zeven NLP-notebooks voor PyTorch, waaronder GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | NER met PyTorch | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Inleiding tot Lightning | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim-embeddings | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Deze suites geven paden aan, geen goedgekeurde of samengevoegde implementaties. Een notebook
dat niet aanwezig is in de geselecteerde checkout, mislukt expliciet in plaats van te worden overgeslagen.
Richt `--root` op de juiste beoordeelde PR-checkout wanneer je een toevoeging test.
Houd het harness-script op deze branch en voer het uit tegen die aparte bron:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` is een limiet in seconden **per cel**, inclusief trainings-/en download-
cellen. Een fout of time-out zorgt ervoor dat de opdracht eindigt met een niet-nulstatus en dat het
gedeeltelijk uitgevoerde notebook behouden blijft. Bestaande mappen met bewijsmateriaal worden nooit overschreven.
Notebooktags zoals `skip-execution` of `raises-exception` verbergen geen fouten.

## Ga eerlijk om met smoke-resultaten

Een smoke-run voert alleen de eerste paar niet-lege codecellen uit. Hiermee kan snel een
import- of instelfout aan het licht komen, maar het bewijst niet dat training,
evaluatie of latere oefeningen werken.

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

In het rapport staat `smoke_passed`, nooit `passed`, zelfs niet als het notebook korter is
dan de smoke-limiet. Een volledige run accepteert nooit `--max-cells`. Geen van beide modi
past stilzwijgend modellen aan, vermindert het aantal epochs of vervangt niet-beschikbare assets.

## Interpreteer het bewijsmateriaal

Lees `report.json` samen met de uitgevoerde notebooks in `notebooks/`.
Rapporten bevatten de Git-revisie en de dirty-flag, SHA-256-hashes van de bron, de
Python-interpreter,/versies van geïnstalleerde pakketten, de opgegeven seed,/het apparaat, aantallen
cellen, verstreken tijd, consistentie van afhankelijkheden en uitvoeringsfouten.

De runner wist opgeslagen uitvoer vóór de uitvoering, vereist dat `pip check` slaagt,
gebruikt standaard CUDA-instellingen waarbij de CPU zichtbaar is en stelt de seed in voor Python en alle geïnstalleerde
NumPy- en/PyTorch-pakketten vóór elk notebook. Gebruik `--device auto` om de GPU-zichtbaarheid van je
omgeving te behouden en `--seed` om de beginwaarde van de seed te wijzigen. Notebook-
code kan deze instellingen overschrijven; documenteer het gedrag. Alleen willekeurige seeds zorgen niet
voor identieke resultaten op verschillende hardware, met verschillende pakketversies of datasets.

Gebruik voor reproduceerbaarheid een schone checkout en bewaar de compatibele omgevings
specificatie naast het versieoverzicht. Een dirty-flag waarschuwt dat
alleen de commit de bron niet reproduceerbaar maakt: bewaar ook de beoordeelde patch.
Pakketoverzichten bevatten namen en/versies, geen URL's van privéregisters.
Uitgevoerde uitvoer en foutmeldingen kunnen nog steeds gevoelige informatie bevatten;
beoordeel de artefacten voordat je ze deelt.

Gebruik deze aanvullende controles voor de beoordeelde bijdragen:

| Gebied | Bewijsmateriaal dat je naast een geslaagde uitvoering moet controleren |
|---|---|
| NLP-afhankelijkheden | Ondersteunde Python-versie, probleemloze afhankelijkheidsresolutie, de daadwerkelijk gebruikte modellen en eventuele overgeslagen downloads van vooraf getrainde vectoren. Een aangepaste of gedeeltelijke run is geen ongewijzigde volledige run. |
| DQN | Trainings-/en evaluatierewards, aantal episodes, seed en gemeten CPU-uitvoeringstijd. Leid convergentie niet af uit het ontbreken van uitzonderingen. |
| NER | Consistente afhandeling van ongeldige/of verweesde BIO-tags tussen de entiteitsdecoder en de evaluatie; een klein expliciet voorbeeld plus scores op entiteitsniveau voor achtergehouden gegevens. |
| Lightning | Daadwerkelijke aanroepen van de trainings-, validatie- en testlussen; logger-/en plotuitvoer. `trainer.fit(...)` oefent de testlus niet uit. |
| Gensim | Artikelen met alleen onbekende woorden, lege batches en onafhankelijke initiële embeddings voor elke vergelijking. |

De runner registreert wat er is gebeurd; hij certificeert deze wetenschappelijke
controles niet automatisch en verklaart niet dat niet-ondersteunde pakketcombinaties veilig zijn.

## Het harness testen

De tests van de runner voeren kleine, gegenereerde notebooks uit in tijdelijke Git-repositories.
Aanvullende tests van de leslogica laden daadwerkelijke definities uit de notebooks voor de
inleiding tot PyTorch en genetische algoritmen, met waar nodig lichte tensor-doubles.
Ze hebben de afhankelijkheden van het harness nodig, maar geen ML-pakketten,
datasets of modeldownloads.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

De tests controleren bronbehoud, selectie van de/werkmap van de interpreter,
nieuwe kernels, zichtbare celfouten en time-outs, ontbrekende notebooks, expliciete
smoke-rapportage, conflicten tussen afhankelijkheden en uitgesloten paden.
De lescontroles behandelen parameter-/gradiëntupdates, backtracking voor het n-damprobleem en
de uitvoer van de PyTorch-segmentatiemodellen. Voor dat laatste lezen ze de
notebookbron en controleren ze dat de modellen ruwe scores retourneren, zoals de loss en
de drempelwaarde van het masker vereisen. Ze bewijzen geen echte uitvoering van PyTorch of
convergentie van de training.

Voor de NLP-helper- en NER-regressietests is ook NumPy nodig uit de lesafhankelijkheden,
maar geen PyTorch, TensorFlow, datasets of modeldownloads:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Deze laden de daadwerkelijke helperfuncties en de voorbereidings-/en evaluatie-
cellen van notebooks. Lichte framework-doubles controleren verliesfuncties gewogen naar het aantal voorbeelden, onbekende
tokens, achtergehouden zinsplitsingen en paddingmaskers; uitvoering met het volledige framework
blijft een afzonderlijke validatiestap.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->