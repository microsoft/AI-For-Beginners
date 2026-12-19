# Voer een klein taalmodel uit op je eigen computer met Foundry Local

Welkom! Deze optionele extra laat zien hoe je een **taalmodel** (een programma dat tekst leest en tekst schrijft) volledig **op je eigen computer**. Voor de vereiste route heb je geen account, sleutel of betaling nodig. Er wordt pas een model gedownload als je daar toestemming voor geeft.

Je geeft het model twee kleine opdrachten. Eerst deelt het 20 verzonnen vragen over cursusondersteuning in vijf labels in, en jij **beoordeelt** de antwoorden met gewone Python-regels. Daarna beantwoordt het een vraag door een kleine, alleen-lezen-opzoekfunctie te gebruiken (een **tool**) die aangeeft welke les een onderwerp behandelt. Een heel klein model maakt veel fouten, en dat is precies de bedoeling van deze les: je meet de fouten, bekijkt er zelf een paar en bepaalt in hoeverre je het model kunt vertrouwen.

Geen van de andere lessen is afhankelijk van deze les, dus je kunt die nu overslaan en er later naar terugkeren wanneer je wilt.

## Wat je leert

* Wat Foundry Local is en hoe je een model uitvoert met de Python-SDK
* Hoe je de feiten over een model kunt bekijken (grootte, licentie, apparaat) *voordat* je ermee instemt het te downloaden
* Hoe je één chatbericht verstuurt en het antwoord, de tokentellingen en de timing leest
* Hoe je een model beoordeelt aan de hand van 20 gelabelde vragen, en waarom een score een *noemer* ("6 van de 20" nodig heeft, en niet alleen een percentage)
* Hoe je één verkeerd antwoord zelf beoordeelt en bepaalt of het een modelfout, een betwistbaar label of een probleem met de beoordelaar is
* Hoe een model een tool veilig kan aanroepen: controleer de argumenten, voer een alleen-lezenfunctie uit en stuur het resultaat terug

## Wat is Foundry Local?

**Foundry Local** is een Microsoft-runtime om AI-modellen op je eigen apparaat uit te voeren. Het biedt een Python- **SDK** (software development kit: een pakket waarmee je code er gebruik van kan maken), een catalogus met modellen die zijn voorbereid voor gewone computers en automatisch gebruik van je hardware, met de CPU als terugvaloptie. Elk model kan in verschillende *varianten*. Een variant is een versie van een model, gebouwd voor een bepaald soort hardware: de processor (CPU)een grafische kaart (GPU) of een neurale verwerkingseenheid (NPU). In deze les wordt altijd om de CPU-variant gevraagd, zodat elke cursist hetzelfde soort uitvoering krijgt.

Met de SDK draait het model **binnen je eigen Python-programma**, zodat je geen aparte server hoeft te starten. Foundry Local heeft ook een opdrachtregelprogramma (dat nog in preview is) en een optionele lokale webserver. Deze les gebruikt geen van beide.

Is het privé? Volgens de documentatie van Microsoft worden prompts en antwoorden op het apparaat verwerkt. Foundry Local kan nog steeds het netwerk gebruiken om modellen en onderdelen te downloaden en voor optionele diagnostiek. Je hebt geen Azure-abonnement nodig. Als je lokaal uitvoert, blijven je teksten op je computer, maar dat maakt een model niet correct of onschadelijk. Lees daarom het gedeelte Verantwoord gebruik voordat je een model voor iets uit de echte wereld gebruikt.

Een paar woorden die in deze les worden gebruikt:

| Woord | Wat het hier betekent |
|---|---|
| model | het grote bestand met getallen dat je tekst omzet in een antwoord |
| alias | de korte naam van een model in de catalogus, zoals `qwen2.5-0.5b` (de `0.5b` betekent ongeveer een half miljard aanpasbare getallen. Dat is piepklein vergeleken met de modellen achter gehoste chatdiensten) |
| token | een klein stukje tekst, ongeveer een kort woord of een deel van een woord |
| gouden label | het antwoord dat we als juist hebben vastgesteld *voordat* een model de vraag heeft gezien |
| noemer | het totaal waarop een score is gebaseerd: bij "6 van de 20" is de noemer 20 |
| tool | een gewone functie die het model je *kan vragen* in je code uit te voeren |

## Voordat je begint

| Wat je nodig hebt | Details |
|---|---|
| Python | 3.11 tot en met 3.14, het bereik dat de vastgezette SDK declareert. We hebben de les met het echte model uitgevoerd op Python 3.13.14 en de unittests op elke versie binnen het bereik (zie [Wat we wel en niet hebben getest](#what-we-tested-and-what-we-did-not)) |
| Schijfruimte | ongeveer 300 MB voor de Python-pakketten, plus 822 MB voor het model dat we hebben getest, zodra je toestemming geeft om het te downloaden |
| Geheugen | het script gebruikte tijdens onze tests maximaal ongeveer 1,6 GB |
| Tijd | reken op een paar minuten. Tijdens onze tests had de SDK 20 tot 36 seconden nodig om te starten en duurde de hele les 97 seconden (onze snelste uitvoering van het script) tot 213 seconden (de uitvoering van het notebook) op een drukke computer |
| Account, sleutel of betaling | geen |
| Getest op | Een Windows 11 x64-laptop, met het model uitgevoerd op de CPU (zie Platformverschillen) |

Als je Python nog niet voor de cursus hebt ingesteld, begin dan met [De code uitvoeren](../../0-course-setup/how-to-run.md).

## Installeren

Open een terminal in deze map (`lessons/X-Extras/X2-FoundryLocal`) en maak een **virtuele omgeving**. Dat is een privémap voor pakketten, zodat deze les je andere Python-omgevingen niet verandert.

Op Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

Op macOS of Linux (we hebben alleen de Windows-opdrachten getest):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` moet een versie van 3.11 tot en met 3.14 weergeven. Als je in plaats daarvan de conda-omgeving van de cursus gebruikt, voer dan `python --version` daar uit, want deze SDK kan niet op oudere of nieuwere versies worden geïnstalleerd. `pip install -r requirements.txt` installeert vervolgens de SDK en de benodigde onderdelen; dit is de enige installatiestap. Je hoeft het Foundry Local-opdrachtregelprogramma niet te installeren.

Het script heeft verder niets nodig. Om het **notebook** vanuit een nieuwe virtuele omgeving uit te voeren, heeft die omgeving ook een notebookkernel nodig: voer `pip install ipykernel` daar uit (we hebben het notebook uitgevoerd met `ipykernel` 7.4.0), of gebruik de conda-omgeving van de cursus, waarin dit al is opgenomen.

### Waarom precies deze versie van de SDK?

`requirements.txt` bevat één regel: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** zet opzettelijk één versie vast. We kozen de nieuwste versie die onze controles doorstond, en niet de nieuwste bestaande versie: op 2026-12-11 was 2.5.0 de nieuwste versie op de pakketindex die we gebruikten. In een kleine tooltest die geen deel uitmaakt van deze map (één weertool, gevolgd door een tweede verzoek dat het resultaat van de tool terugstuurt), gebruikte 2.4.1 het resultaat in zijn antwoord, maar deed 2.5.0 dezelfde toolaanroep en antwoordde daarna: "Sorry, maar ik kan niet helpen met dat verzoek." We hebben die test op 2026-12-11 uitgevoerd met 2.4.1 en 2.5.0. Eerdere controles met 2.2.1, 2.3.0, 2.3.1 en 2.4.0 gaven ook een juist antwoord; die hebben we niet herhaald. Gewone chat werkte met 2.5.0. De test gebruikte één heel klein model, dus we kunnen niet zeggen of grotere modellen ook worden beïnvloed. We hebben het eigen script van deze les ook niet met 2.5.0 uitgevoerd. We zetten 2.4.1 vast. Als je later een nieuwere SDK wilt gebruiken, voer dan de unittests en de toolstap opnieuw uit voordat je erop vertrouwt.
* **`; python_version < "3.15"`** is een *markering*. Die vertelt pip deze regel alleen te gebruiken met Python-versies ouder dan 3.15, omdat de eigen metadata van de SDK vermeldt dat Python 3.11 tot en met 3.14 wordt ondersteund. Op Python 3.15 geeft pip `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` weer en installeert het niets; het script stopt dan met een duidelijke melding (zie Problemen oplossen).
* Het pakket heet **`foundry-local-sdk`**. Een pakket met de naam `foundry-local` (zonder `-sdk`) is niet deze SDK, dus installeer het niet.

### Controleer de installatie (Er wordt geen model gedownload)

```powershell
python foundry_local_labeller.py --list
```

Hiermee wordt Foundry Local gestart, worden de modellen weergegeven die deze les kan gebruiken en wordt er geen model gedownload. Tijdens onze tests duurde de eerste start 20 tot 36 seconden. De lijst is bewust beperkt: een model moet aangeven dat de licentie `apache-2.0` of `mit`is, een CPU-variant hebben en een tekstmodel voor chat of programmeren zijn.

*Voorbeelduitvoer op 2026-12-11, Windows 11 x64-laptop, Python 3.13.14, SDK 2.4.1 (fragment: drie regels uit de echte uitvoer van de `--list` opdracht, de overige regels zijn weggelaten):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Elke regel toont de alias, de downloadgrootte, of de SDK het model heeft gevonden in de map waarin hij heeft gezocht (`downloaded`), en of de catalogus aangeeft dat het model toolaanroepen ondersteunt. Dat laatste is de bewering van de uitgever, geen bewijs. Daarom test deze les dit met een echte heen-en-terugaanroep in het gedeelte "Een tool laten aanroepen door het model". We hebben alleen `qwen2.5-0.5b`getest. De andere regels zijn opgenomen zodat je kunt zien wat je eigen catalogus aanbiedt.

Hier `downloaded=no` werd weergegeven, hoewel het model al op die computer stond, omdat we het script niet hadden verteld waar de modellen stonden. In de gedeelten "Kijk voordat je downloadt" en Problemen oplossen wordt uitgelegd waarom.

## Kijk voordat je downloadt

Een model is een groot bestand, dus een les mag het nooit stiekem downloaden. Deze les doet dat nooit. Als het model ontbreekt, geeft het script eerst de feiten weer en stopt het. Het downloadt het model alleen als je `--consent-download` (toevoegt in het notebook, als je `I_CONSENT_TO_DOWNLOAD` verandert in `True`).

| Situatie | Wat er gebeurt |
|---|---|
| Het model staat al op je computer | Er hoeft niets te worden gedownload en de les gaat verder |
| Het model ontbreekt en je hebt geen toestemming gegeven | Het script geeft de feiten weer, meldt dat er niets is gedownload en stopt met afsluitcode 2 |
| Het model ontbreekt en je hebt `--consent-download` | toegevoegd |

Het script downloadt het model, geeft voor elke 10 procent één regel weer en gaat verder

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Voorbeelduitvoer op 2026-12-11, Windows 11 x64-laptop, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (echte uitvoer, afsluitcode 2, er is niets gedownload):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Lees deze feiten voordat je toestemming geeft. Controleer of je voldoende schijfruimte hebt en of je een verbinding wilt gebruiken. Lees ook de licentie van het model. De vermelde licentie is de bewering van de uitgever, dus lees de echte licentie voordat je iets met het model bouwt. Geef als volgt toestemming:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

We hebben de download zelf niet uitgevoerd, omdat het model al op de computer stond die we gebruikten. Daarom is er geen echte downloaduitvoer om te tonen. De beslislogica wordt behandeld door de unittests, die een nepmodule gebruiken.

Als je al modellen hebt gedownload met het Foundry Local-opdrachtregelprogramma, zoekt de SDK mogelijk in een andere map dan het programma. Dat was ook zo op onze computer: de SDK gaf aan `cached: False` totdat we `--cache-dir <folder with your downloaded models>`toevoegden. De `foundry cache location` van het opdrachtregelprogramma toont de map.

## ✍️ Voorbeeld: [Vragen labelen en een tool aanroepen met Foundry Local](X2-FoundryLocal.ipynb)

Open het [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) notebook en voer de cellen één voor één uit. Selecteer de kernel (de Python-omgeving) waarin je `pip install -r requirements.txt`hebt uitgevoerd. Het notebook legt elke stap uit terwijl je die doorloopt en bevat de opgeslagen uitvoer van een echte uitvoering, zodat je jouw resultaten kunt vergelijken. Er wordt geen model gedownload tenzij je `I_CONSENT_TO_DOWNLOAD`.

Liever een terminal? Voer dezelfde les als script uit vanuit deze map:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Optie | Wat de optie doet |
|---|---|
| `--alias` | De te gebruiken modelalias. Deze is vereist en heeft geen standaardwaarde. `qwen2.5-0.5b` is de alias die we *hebben getest*, geen aanbeveling |
| `--list` | Geeft de modellen weer die deze les kan gebruiken en stopt daarna |
| `--cache-dir` | De map met je gedownloade modellen. Laat dit weg om de standaardmap van de SDK te gebruiken |
| `--consent-download` | Geeft toestemming om het model te downloaden als het ontbreekt |
| `--system-prompt-file` | Gebruikt je eigen systeemprompt uit een tekstbestand in plaats van de ingebouwde prompt |
| `--limit N` | Gebruikt alleen de eerste N vragen. De score gebruikt dan N als noemer |
| `--skip-tool` | Slaat de heen-en-terugaanroep van de tool over |
| `--results-json` | Slaat de ruwe antwoorden, tijden en score op in een JSON-bestand |
| `--questions` | Gebruikt een ander bestand met gelabelde vragen |

Het script wordt afgesloten met 0 wanneer het klaar is, 1 wanneer er iets misgaat en 2 wanneer het iets overslaat (bijvoorbeeld een alias die niet in de catalogus staat, of een model dat niet is gedownload en waarvoor geen toestemming is gegeven).

`qwen2.5-0.5b` is een heel klein model uit een oudere modelserie. Een nieuwer klein model presteert mogelijk beter, maar we hebben geen ander model getest. Voor elk nieuw model moet bovendien apart toestemming worden gegeven voor de download en moeten eigen controles worden uitgevoerd.

De onderstaande uitvoer komt uit onze uitvoeringen van het script en het notebook. Alles is echt en er is niets aangepast, behalve waar bij een blok 'fragment' staat.

> **Voorbeeld van een uitvoering op 2026-12-11, Windows 11 x64-laptop (Intel Core Ultra 9 285H, 63 GB geheugen; het model draaide op de CPU; gedeeld met andere programma's en op dat moment druk in gebruik), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** Het model stond al op deze computer en we hebben `--cache-dir` ernaar verwezen. Uw tijden zullen verschillen.

## Eén chatcompletion

Een **chatcompletion** is één vraag en één antwoord. Het script laadt het model in het geheugen (9,2 seconden tijdens de notebookuitvoering) en vraagt het om een perceptron in één zin uit te leggen, met een limiet van 80 tokens voor het antwoord, zodat een trage computer niet lang hoeft te wachten op een uitgebreid essay.

*Voorbeeld van een uitvoering op 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (scriptrun, fragment):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Let op het volgende:

* Het antwoord stopt midden in een zin. `finish: length` geeft aan dat onze limiet van 80 tokens het antwoord heeft afgebroken, niet het model. `finish: stop` zou betekenen dat het model zelf klaar was.
* We vroegen om *één* zin en kregen er meerdere. Kleine modellen negeren instructies over de lengte vaak.
* Vloeiend betekent niet hetzelfde als correct. 'Binaire classificatie' betekent twee klassen, maar het antwoord zegt 'twee of meer groepen'. Vlotte tekst kan een fout verhullen. Daarom beoordelen we in de rest van de les de antwoorden in plaats van erop af te gaan hoe ze klinken.
* De temperatuur is 0, wat betekent dat het model telkens het meest waarschijnlijke volgende token kiest. Dezelfde vraag zou dus steeds hetzelfde antwoord moeten opleveren. Daardoor zijn de resultaten *reproduceerbaar*. Dat maakt ze niet juist.

## De vragen labelen en de antwoorden beoordelen

`support_questions.json` bevat 20 **verzonnen** vragen die een cursist bij deze cursus zou kunnen stellen, zonder echte gegevens van cursisten. Elke vraag heeft een gouden label. Er zijn vijf labels (`setup`, `notebook`, `concept`, `ethics` en `other`) en vier vragen per label. Een programma dat altijd het *zelfde* label zou raden, zou er 4 van de 20 goed hebben. Gemiddeld zou dat ook gelden voor willekeurig raden (één op de vijf). Dat is de score die het model moet overtreffen om te laten zien dat het iets nuttigs doet.

De **systeemprompt** is de instructie die het model vóór elke vraag leest. Dit is de ingebouwde prompt:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Elke vraag wordt naar het model gestuurd als `Question: <the question>` gevolgd door `Label:`, in een nieuwe chatsessie, zodat een vraag nooit informatie uit een andere vraag krijgt. Elk antwoord heeft een limiet van 16 tokens.

Modellen antwoorden niet altijd met één duidelijk woord, dus de beoordelaar is streng en eenvoudig. `normalise_answer` verwijdert spaties aan beide uiteinden, zet het antwoord om naar kleine letters en houdt de **eerste reeks letters**. Zo `Setup.` en `**Setup**` worden `setup`, en `I think this is about ethics` wordt `i`, wat geen label is. Een leeg antwoord of een antwoord dat niet overeenkomt met een van de vijf labels telt als **ongeldig**. Het is fout en telt nog steeds mee in het totaal van 20. U kunt het met deze regel oneens zijn. Het is een regel die *we* hebben opgesteld; een andere regel zou een andere score opleveren.

`score_labels` vergelijkt de genormaliseerde antwoorden met de gouden labels. De functie geeft het aantal goede antwoorden, het totaal (de noemer), het aantal ongeldige antwoorden en een **verwarringstabel**: met één rij per gouden label en één kolom per antwoord, zodat de goede antwoorden op de diagonaal staan. Er wordt geen percentage afgedrukt, omdat een percentage op basis van 20 vragen nauwkeuriger lijkt dan het is.

*Voorbeeld van een uitvoering op 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (scriptrun met de ingebouwde prompt, fragment):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Zo leest u dit:

* Het model had **6 van de 20** goed, tegenover 4 van de 20 als het altijd één label zou raden. Twee vragen beter is **geen** bewijs van een goede classifier, en bij slechts 20 vragen kunnen één of twee antwoorden de uitslag veranderen.
* Het model heeft **nooit** geantwoord met `concept` of `other`. Het antwoordde `notebook` 8 keer en `ethics` 7 keer, dus 15 van de 20 antwoorden bestonden uit slechts die twee woorden.
* 3 van de 20 antwoorden waren **ongeldig**: `activation`, `convolutions` en `language` zijn woorden die uit de vraag zijn overgenomen, geen labels.
* De antwoorden zijn kort (37 completion-tokens voor alle 20 antwoorden), maar de instructies en de vraag worden bij elke aanroep opnieuw verstuurd. Daar komen de 2636 prompttokens vandaan.
* De tijden zijn gemeten op een drukke computer die met anderen werd gedeeld. In deze scriptrun duurde het beantwoorden van dezelfde 20 vragen 70,21 seconden en in de notebookrun 84,74 seconden; die leverde ook dezelfde 20 ruwe antwoorden op.

### Een eerlijk verslag van één promptwijziging

Na de eerste uitvoering probeerden we **één** wijziging aan de prompt: de laatste regel, `Reply with the label only: one lowercase word and nothing else.`, werd `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Dit zijn alle uitvoeringen die we hebben gedaan:

| Uitvoering (script of notebook) | Prompt | Goed | Ongeldig | Tijd voor 20 aanroepen |
|---|---|---|---|---|
| Script | Ingebouwd | 6 van de 20 | 3 van de 20 | 70,21 s |
| Notebook | Ingebouwd | 6 van de 20 | 3 van de 20 | 84,74 s |
| Script | Laatste regel gewijzigd | 7 van de 20 | 4 van de 20 | 47,83 s |

* De gewijzigde regel veranderde **15 van de 20 antwoorden** (na normalisatie bleven er slechts 5 hetzelfde), maar de score veranderde met één vraag (van 6 naar 7 van de 20) en het aantal ongeldige antwoorden steeg van 3 naar 4. Een wijziging die de score met één vraag op 20 verandert, is ruis, geen vooruitgang.
* Het blinde vlek van het model verschoof. Met de ingebouwde prompt antwoordde het nooit met `concept` of `other`. Met de gewijzigde regel antwoordde het nooit met `setup` of `notebook`.
* We hebben de prompt aangepast *nadat we* de fouten van het model op diezelfde 20 vragen hadden bekeken. De score van 7 op 20 is dus **geen eerlijke schatting** van hoe de gewijzigde prompt het op nieuwe vragen zou doen. De vragen en de prompt hebben bovendien dezelfde auteurs. Beschouw al deze cijfers als een klassikale oefening, niet als een benchmark.

## Beoordeel één fout met de hand

Een score verhult *waarom* een antwoord fout was. Daarom sluit het script het labelen af met een lijst van alle vragen die het niet als goed heeft beoordeeld (14 van de 20 in de bovenstaande uitvoering), met het ruwe antwoord. Het is aan u om er zelf een paar te lezen. Hier volgt een stap-voor-stapbespreking van één vraag.

*Voorbeeld van een uitvoering op 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (scriptrun, fragment: 2 van de 14 vermeldingen):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Uitgewerkte beoordeling van q17**

1. **Lees de vraag.** Er wordt een specifiek lesnotebook en een cel daarin genoemd. Volgens de prompt betekent `notebook` 'een probleem of vraag over het uitvoeren van een specifiek lesnotebook', dus volgt het gouden label uit de prompt.
2. **Lees de andere definities in de prompt.** `setup` is 'software, omgevingen, kernels, hardware of cloudwerkruimten installeren of configureren'. Daarin worden *kernels*, genoemd. Een kernel die tijdens het laden van afbeeldingen steeds opnieuw opstart, kan een geheugenprobleem hebben, wat een hardwarekwestie is. De prompt wijst dus in beide richtingen.
3. **Geef een oordeel.** Dit is een **betwistbaar gouden label** naast definities van labels die elkaar overlappen. Dit is geen duidelijke fout van het model: een tweede lezer zou redelijkerwijs kunnen kiezen voor `setup`.
4. **Beslis wat u doet.** Behoud het gouden label zoals het is opgeschreven. Een label aanpassen nadat u het antwoord van het model hebt gezien, zou de score om de verkeerde reden verhogen. Als u een label of definitie wilt aanpassen, doe dat dan *vóór* een uitvoering en beoordeel daarna alle 20 vragen opnieuw.

**Niet elke fout is zoals deze.** Lees q03: 'Wat is het verschil tussen overfitting en underfitting?', waarop het antwoord `ethics`was. Geen enkele interpretatie van die vraag maakt `ethics` juist, dus dat is een gewone modelfout. Als u de fouten per soort indeelt, leert u meer dan van alleen de score. En als het gouden label van q17 `setup`was, zou de eerste uitvoering 7 van de 20 scoren in plaats van 6: één betwistbaar label kan de score met een hele vraag veranderen. Dat laat zien hoe weinig 20 vragen u kunnen vertellen.

## Laat het model een tool aanroepen

Een **tool** (ook wel een *functieaanroep*) is een gewone Python-functie die het model uw code kan vragen uit te voeren. Het model voert zelf nooit iets uit: het schrijft de naam van een tool en een aantal argumenten, en **uw code beslist** of de tool wordt uitgevoerd. De tool in deze les is `lookup_lesson(topic)`. Deze is bewust klein en veilig: hij leest alleen een tabel die in `foundry_local_labeller.py`is opgenomen, opent geen bestanden, gebruikt geen netwerk en retourneert de titel en het pad van een les, of een `error`.

De heen-en-terugronde bestaat uit vier stappen:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Vertrouw argumenten van een model nooit.** Ze komen binnen als tekst, en die tekst kan leeg zijn, te lang, van het verkeerde type of zelfs geen JSON zijn. `run_tool_call` controleert de toolnaam en de argumenten *voordat* de zoekactie wordt uitgevoerd: precies één sleutel, `topic`, met een tekenreeks van 1 tot 60 tekens. Deze aanroepen hebben we zelf bedacht (het zijn geen modeluitvoer):

*Voorbeeld van een uitvoering op 2026-12-11, SDK 2.4.1 (notebookuitvoering; bij dit blok wordt geen model gebruikt):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Nu volgt de echte heen-en-terugronde met het model. We *dwingen* de eerste stap af met `ToolChoice.REQUIRED`, zodat in de demo altijd een toolaanroep wordt getoond.

*Voorbeeld van een uitvoering op 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (scriptrun):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

Let op het volgende:

* **De heen-en-terugronde is gelukt.** Het model schreef `{"topic":"perceptron"}`, onze code controleerde dit, voerde de zoekactie uit en stuurde het resultaat terug. Omdat we de eerste stap hebben afgedwongen, vertelt deze uitvoering ons niet of het model uit zichzelf voor de tool zou hebben gekozen. Dat hebben we niet getest.
* **Vergelijk de uiteindelijke tekst met het toolresultaat.** De eerste zin komt overeen met de titel `Perceptron` en de map `lessons/3-NeuralNetworks/03-Perceptron/` (het model liet de bestandsnaam weg `README.md`). De tweede zin kwam **niet** uit de tool, die alleen een titel en een pad teruggaf. Het model heeft de zin toegevoegd en die zegt niet veel. Een toolresultaat kan een deel van een antwoord ondersteunen zonder het hele antwoord te onderbouwen.
* **`True` op de laatste regel is een zwakke controle.** Er staat alleen dat het antwoord de lesmap of het pad noemt. Er staat niet dat elke bewering in het antwoord wordt onderbouwd.

## Oefeningen

Voor elke oefening hebt u alleen het notebook, het script en deze map nodig; u hoeft niets extra's te downloaden.

1. **Beoordeel één fout met de hand.** Kies één vraag uit uw foutenlijst die niet *q17 is. Noteer de vraag, het gouden label, het ruwe antwoord en uw oordeel:* modelfout *betwistbaar gouden label*, *beoordelaar te streng*, *of* onduidelijke prompt *Als u 'betwistbaar gouden label' kiest, vermeld dan welk label u zou geven en waarom. Een sjabloon:*. Een sjabloon:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Versla de baseline?** Vergelijk de score van het model met de score van 4 op 20 bij 'altijd één label raden'. Is het verschil bij slechts 20 vragen groot genoeg om betekenisvol te zijn? Wat zou u moeten uitzoeken?
3. **Wijzig de prompt en controleer eerlijk.** Kopieer de systeemprompt naar je eigen tekstbestand, wijzig de formulering en voer het script uit met `--system-prompt-file`. Houd bij welke formuleringen je probeert. Als je de formulering bijstelt terwijl je naar deze 20 vragen kijkt, is de nieuwe score geen eerlijke schatting meer. Schrijf 5 tot 10 **nieuwe** vragen met gouden labels *voordat* je ze uitvoert, en rapporteer beide scores met hun noemers.
4. **Leer de tool een nieuw woord.** De tool kent het woord "neuron" nog niet, dus `lookup_lesson("neuron")` geeft een foutmelding. Voeg in `foundry_local_labeller.py`, toe `"neuron"` aan de trefwoorden van de Perceptron-vermelding in de `LESSONS` tabel, roep `lookup_lesson("neuron")` aan en controleer of deze nu de Perceptron-les retourneert. Voer vervolgens de unittests vanuit deze map uit: `python -m unittest discover -s tests`. Ze hebben geen SDK en geen model nodig. Wijzig ten slotte je trefwoord in `"Neuron"` met een hoofdletter en voer de tests opnieuw uit. Welke test mislukt en waarom mislukt het opzoeken ook? (Hint: bij het opzoeken wordt het onderwerp omgezet naar kleine letters voordat het wordt vergeleken.)

## Verantwoord gebruik

* **Een model met een half miljard parameters is geen goede classifier.** De score hierboven is daar een bewijs van. Het is ook een score op 20 verzonnen vragen, geschreven door dezelfde auteurs als de prompt. Beschouw dit daarom als een oefening voor in de les en niet als een benchmark. Gebruik een model als dit niet om beslissingen te nemen over echte mensen, waaronder berichten van echte cursisten.
* **Controleer wat het model zegt, ook na een toolaanroep.** De uiteindelijke tekst in "Laat het model een tool aanroepen" bevat een bewering die de tool nooit heeft teruggegeven. Vergelijk een antwoord met het resultaat van de tool voordat je het herhaalt.
* **Gebruik verzonnen gegevens of gegevens waarvoor toestemming is gegeven.** Plak geen berichten van echte cursisten, persoonsgegevens of vertrouwelijke informatie in een model, tenzij je daartoe bevoegd bent en weet waar de tekst terechtkomt. Als je het model lokaal uitvoert, blijft het *model* op je computer. De les instrueert de SDK om geen niet-essentiële telemetrie te verzenden, maar we hebben het netwerkverkeer niet gecontroleerd, dus we kunnen niet beloven dat er niets van je computer af gaat. Voor het downloaden van een model is wel netwerktoegang nodig.
* **Beperk de mogelijkheden van tools.** Valideer wat het model verstuurt, stel alleen beschikbaar wat nodig is, houd tools alleen-lezen tenzij iemand toestemming geeft, en leg vast wat er is uitgevoerd. `lookup_lesson` leest een vaste tabel en doet verder niets.
* **Controleer de licentie.** De les accepteert alleen modellen waarvan de metadata vermeldt `apache-2.0` of `mit`. Metadata is de bewering van de uitgever, dus lees de licentie van elk model voordat je erop voortbouwt.
* **Geef aan wat je hebt gemeten.** Vermeld altijd een score met de noemer, het model, de SDK-versie en de prompt, en geef aan of de prompt is gewijzigd nadat je de fouten hebt gezien.

## Probleemoplossing

Alles hieronder is normaal wanneer je iets nieuws probeert, en niets ervan is jouw fout.

| Wat je ziet | Waarom dit gebeurt | Wat je kunt doen |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Of pip geeft `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Je Python-versie is nieuwer dan het bereik dat de SDK ondersteunt | Maak een nieuwe virtuele omgeving met Python 3.11 tot en met 3.14 en installeer opnieuw |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | De SDK ontbreekt in de omgeving waarin de code wordt uitgevoerd. In een notebook is dat de omgeving van de kernel, niet die van je terminal | Installeer de vereisten in die omgeving en start de kernel opnieuw |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | De alias is verkeerd gespeld, of je catalogus bevat deze niet | Voer `--list` uit en kopieer een alias daaruit. Er is geen model gedownload |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Dit is de toestemmingsstap, geen fout | Ga akkoord met `--consent-download`, of lees de volgende rij |
| `cached: False` of `downloaded=no`, maar je hebt het model al gedownload | De SDK heeft in een andere map gezocht dan waar het model staat | Voeg `--cache-dir <folder with your downloaded models>` (toe aan de notebook, stel in `CACHE_DIR`) |
| Je hebt gewijzigd `CACHE_DIR` in de notebook, maar er is niets veranderd | De SDK draait al in deze kernel en behoudt de eerste instelling | Start de kernel opnieuw op en voer de cellen opnieuw uit vanaf het begin |
| De eerste start duurt lang, of de hele uitvoering duurt minuten | Het opstarten van de SDK duurde in onze tests 20 tot 36 seconden, en een drukke computer is langzamer | Wacht en sluit programma's die je niet nodig hebt. Het script gebruikte in onze tests op het hoogtepunt ongeveer 1,6 GB geheugen |
| Een antwoord stopt midden in een zin en toont `finish: length` | De tokenlimiet heeft het afgebroken | Verhoog `max_output_tokens`, of accepteer het, zoals de labelstap bewust doet |
| Je scores wijken af van de voorbeelden hier | Een andere SDK-versie, modelbestanden, hardware of prompt levert andere antwoorden op | Vergelijk de getallen *met hun noemers*, en vergelijk de soorten fouten, niet de exacte score |
| Na zelf een upgrade van de SDK te hebben uitgevoerd, antwoordt de toolstap: "Het spijt me, maar ik kan niet helpen met dat verzoek." | Dat zagen we op SDK 2.5.0 in een kleine tooltest (zie "Waarom precies deze SDK-versie?") | Ga terug naar de vastgezette versie, of voer de toolstap en de unittests opnieuw uit voordat je de nieuwe versie vertrouwt |
| De toolstap stopt met een foutmelding waarin `multi-call assistant turn` (het script afdrukt `FAILED: FoundryLocalException: ...`) | Het model vroeg om twee toolaanroepen in één antwoord, maar `ask_with_tool` stuurt alleen een resultaat voor de eerste aanroep terug, terwijl de SDK voor elke aanroep een resultaat verwacht. We hebben dit niet gezien in onze drie uitvoeringen van deze les (twee scriptuitvoeringen en één notebookuitvoering) | Sla de stap over met `--skip-tool`, of wijzig `ask_with_tool` zodat elke aanroep wordt beantwoord: één `ToolResultItem` voor elke aanroep-ID, allemaal in hetzelfde vervolgaanvraag |

## Platformverschillen

Foundry Local ondersteunt volgens de documentatie van Microsoft Windows, macOS (Apple silicon) en Linux. **We hebben deze les uitgevoerd op een Windows 11 x64-laptop, waarbij het model op de CPU draaide.** De laptop heeft ook grafische processors (GPU's) en een neurale verwerkingseenheid (NPU), maar we hebben die niet gebruikt. We hebben de les niet op macOS of Linux uitgevoerd, dus we kunnen niet zeggen of de vastgezette SDK daar wordt geïnstalleerd, of dat dezelfde alias en CPU-variant in je catalogus beschikbaar zijn. Voer uit `--list` om te zien wat je computer aanbiedt. Als een alias ontbreekt, stopt het script met een duidelijke melding en wordt er niets gedownload.

De les vraagt bewust om de **CPU-variant** van een model, zodat elke cursist hetzelfde type uitvoering krijgt. Een catalogus kan ook GPU- en NPU-varianten aanbieden. We hebben die niet getest; ze kunnen sneller zijn of zich anders gedragen. De opdrachten om een virtuele omgeving te maken en te activeren verschillen tussen Windows en macOS of Linux (zie Installeren), en de standaardmap voor gedownloade modellen hangt af van je systeem. Voeg daarom `--cache-dir` toe als het script een model dat je al hebt gedownload niet kan vinden.

## Wat we wel en niet hebben getest

| Wat | Hoe | Status |
|---|---|---|
| Scorer, opzoektool, argumentcontroles, normalisatie van antwoorden, toestemmingsbeslissingen | 62 unittests met een nagebootst model, zonder SDK en model: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Uitgevoerd |
| Dezelfde 62 unittests op de andere versies binnen het bereik | Dezelfde opdracht op Windows 11 x64 met Python 3.11.18, 3.12.16, 3.14.10 en 3.15.2, in omgevingen zonder de SDK (de tests hebben die niet nodig) | Uitgevoerd |
| De SDK installeren op Python 3.14 | In een nieuwe virtuele omgeving op Python 3.14.10 is `pip install -r requirements.txt` geïnstalleerd `foundry-local-sdk` 2.4.1 en `onnxruntime` 1.31.0, en beide zijn geïmporteerd. Ook daar slaagden de 62 tests. Er is geen model geladen | Uitgevoerd (rooktest) |
| Chatcompletion, het labelen van 20 vragen en een toolronde heen en terug met het echte model | Het script, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (twee uitvoeringen, één met een gewijzigde prompt) | Uitgevoerd |
| De notebook | Eén keer van begin tot eind uitvoeren in een nieuwe kernel, met het model al op de computer | Uitgevoerd |
| De toestemmingsvertakking | Het script op een computer waarop de standaardmap van de SDK geen model bevatte | Uitgevoerd |
| Berichten overslaan | Een alias die niet bestaat (Python 3.13.14) en Python 3.15.2 (een pip-dry-run en het script, zonder de SDK) | Uitgevoerd |
| De download zelf | | **Niet uitgevoerd** (het model stond al op de computer) |
| Het script met een echt model op Python 3.11, 3.12 en 3.14, en de SDK installeren op 3.11 en 3.12 | | **Niet uitgevoerd** |
| macOS, Linux, GPU- en NPU-varianten | | **Niet uitgevoerd** |
| Elk ander model dan `qwen2.5-0.5b`; het model zelf de tool laten kiezen | | **Niet uitgevoerd** |
| Een kleine tooltest op SDK 2.4.1 en 2.5.0, geen onderdeel van deze map | Eén weertool, gevolgd door een tweede verzoek dat het resultaat terugstuurt: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Uitgevoerd |
| SDK 2.5.0 met het eigen script van deze les | | **Niet uitgevoerd** (zie "Waarom precies deze SDK-versie?") |

## Wat je hierna kunt doen

Als je in plaats daarvan een gehost model wilt proberen, bekijk dan de [Microsoft Foundry-aanvulling](../X3-Foundry/README.md). Hiervoor is een Azure-abonnement nodig en het kan geld kosten; deze les is er niet van afhankelijk. Probeer de [embeddings-aanvulling](../X4-Embeddings/README.md).

## Bestanden in deze map

| Bestand | Wat het is |
|---|---|
| `README.md` | Deze les |
| `X2-FoundryLocal.ipynb` | De notebook, met daarin opgeslagen de uitvoer van één echte uitvoering |
| `foundry_local_labeller.py` | De hulpprogrammacode en het opdrachtregelscript: de scorer, de opzoektool en de Foundry Local-adapter |
| `support_questions.json` | De 20 verzonnen vragen met hun gouden labels |
| `requirements.txt` | De vastgezette SDK |
| `tests/test_scorer.py` | De offline unittests |

## Bronnen

* [Wat is Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Aan de slag met Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Foundry Local SDK-referentie](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Foundry Local CLI-referentie](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (de opdrachtregeltool is in preview)
* [Foundry Local op GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->