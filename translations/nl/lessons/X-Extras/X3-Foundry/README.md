# Microsoft Foundry in de cloud gebruiken (Optioneel extra)

> **Live gevalideerd met een Foundry-project met een GlobalStandard gpt-5.4-mini-implementatie, 2026-12-11**, alleen met een native implementatie. **Niet live gevalideerd:** projectverbindingen, andere modellen, Foundry User als enige rol, HTTP 429-limieten, ongeldige toolargumenten en elk systeem anders dan Windows met Python 3.13 (zie [Wat we wel en niet hebben getest](#what-we-tested-and-what-we-did-not)).
>
> **Voor dit extra is een Azure-abonnement nodig en het kan geld kosten** (zie [Kosten](#cost)). Als je geen abonnement hebt, begin dan met [Foundry Local](../X2-FoundryLocal/README.md), waarmee je een model op je eigen computer uitvoert, zonder account.

Welkom! In het grootste deel van de cursus wordt je code op je eigen computer uitgevoerd. Dit optionele extra laat zien wat er verandert wanneer het model in de **cloud**, binnen een **Microsoft Foundry-project** wordt uitgevoerd dat van jou of je docent is. Je verstuurt een eerste aanvraag, leert hoe modellen een project bereiken, maakt en roept een kleine **promptagent**, aan en voert vervolgens dezelfde 20 labelvragen uit via twee routes van het **Microsoft Agent Framework**, zodat je de routes kunt vergelijken met één vaste rubric.

Geen van de andere lessen is afhankelijk van deze les, dus je kunt deze nu overslaan en er later op terugkomen.

| Onderdeel | Bestand | Wat je doet |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Zoek op welk model achter de naam van je implementatie zit en verstuur vervolgens één korte, verzonnen prompt |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Leer de twee manieren waarop een model een project bereikt en noteer wat je project heeft (alleen-lezen) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Maak een geversioneerde promptagent met een tijdelijke naam, roep deze aan en verwijder hem |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Voer dezelfde vragen en dezelfde rubric uit via twee Agent Framework-routes en vergelijk ze |
| 5 (optioneel) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Voer dezelfde vragen uit met en zonder een kleine, uitsluitend op tekst gebaseerde **agentvaardigheid**, en kijk wanneer het model deze laadt |

## Wat je leert

* Wat een Foundry-project, een projectendpoint en een modelimplementatie zijn
* Hoe je je aanmeldt met Microsoft Entra ID in plaats van een API-sleutel, en welke rol je nodig hebt
* Hoe je met de Azure AI Projects SDK een aanvraag naar de Responses API verstuurt en hoe je controleert welk model er werkelijk achter een implementatienaam zit
* Het verschil tussen een native implementatie en een projectverbinding met een model in een andere resource
* Hoe je een geversioneerde promptagent maakt, aanroept en verwijdert
* Waarin een applicatie-eigen agent verschilt van een servicebeheerde agent, met dezelfde taak en dezelfde rubric
* Hoe je antwoorden beoordeelt met een vaste rubric, de noemer vermeldt en één fout handmatig controleert
* Wat een agentvaardigheid is, hoe deze stap voor stap een model bereikt en hoe je een vaardigheid controleert voordat je deze vertrouwt (optioneel onderdeel 5)
* Wat een eerste aanvraag, een agentuitvoering en een volledige les kunnen kosten voordat je ze uitvoert

## Wat is Microsoft Foundry?

**Microsoft Foundry** is het cloudplatform van Microsoft voor het bouwen van AI-apps en agents. Je organiseert je werk in een **project**. Een project bevat je **modelimplementaties**, je agents en je verbindingen met andere resources, en heeft één webadres: het **projectendpoint**. Je code meldt zich aan met **Microsoft Entra ID**, de aanmeldservice die je Azure-account beschermt; de service bepaalt via een **rol**.

Enkele begrippen die in dit extra worden gebruikt:

| Begrip | Betekenis hier |
|---|---|
| Foundry-project | een werkruimte in je Azure-abonnement met je implementaties, agents en verbindingen |
| projectendpoint | het webadres van je project, in de vorm `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Het is geen geheim, maar plaats het niet openbaar |
| modelimplementatie | een benoemde kopie van een model die je project kan aanroepen. Degene die deze maakt, kiest de naam. Een implementatienaam is dus een bijnaam, geen bewijs van welk model het is |
| Responses API | de aanvraagindeling die de scripts gebruiken om een prompt te versturen en een antwoord op te halen. Op een projectendpoint is deze compatibel met de OpenAI Responses API |
| Microsoft Entra ID | de aanmeldservice van Microsoft. Je meldt je één keer aan met `az login`, waarna de scripts die aanmelding opnieuw gebruiken. Er wordt geen API-sleutel gebruikt |
| rol | een set machtigingen in Azure. De rol met de minste bevoegdheden voor dit extra is **Foundry User** (zie [De rol die je nodig hebt](#the-role-you-need-foundry-user)) |
| token | een klein stukje tekst, ongeveer een kort woord of een deel van een woord. Modellen lezen en schrijven tokens en de service brengt doorgaans kosten per token in rekening |
| promptagent | een model, instructies en optionele tools die onder een naam en versienummer in je project zijn opgeslagen |
| tool | een gewone functie die het model aan je code kan *vragen* uit te voeren. Hier gaat het om een alleen-lezen zoekopdracht naar een cursusles |
| Microsoft Agent Framework | de opensourcelibrary van Microsoft voor het bouwen van agents in Python en .NET. Dit extra gebruikt het Python-pakket ervan |

De naam Foundry is in de loop der tijd gewijzigd. Op oudere pagina's en schermafbeeldingen kan *Azure AI Foundry* of *Azure AI Studio*, staan; ook de rollen zijn hernoemd. De Foundry-portal heeft een **Nieuwe Foundry** schakelaar. Zorg dat deze is ingeschakeld, want de onderstaande stappen verwijzen naar de nieuwe portal.

## Foundry Local of een gehost Foundry-project?

Beide opties gebruiken het woord *Foundry*, maar het zijn verschillende dingen. Foundry Local voert een model uit op je computer. Een gehost Foundry-project voert het uit in de cloud.

| | Foundry Local ([het andere extra](../X2-FoundryLocal/README.md)) | Gehost Foundry-project (dit extra) |
|---|---|---|
| Waar het model wordt uitgevoerd | op je eigen computer | in de cloud, in de Azure-regio van je implementatie |
| Wat je nodig hebt | geen account, sleutel of betaling | een Azure-abonnement, een Foundry-project, een modelimplementatie en een rol |
| Kosten | geen servicekosten. Het gebruikt de processor en schijfruimte van je computer | meestal worden kosten per token in rekening gebracht, dus elke uitvoering kost iets |
| Aanmelden | geen | Microsoft Entra ID (`az login`) |
| Welk model | het model dat je kiest en downloadt | het model achter de naam van je implementatie. Een naam is geen unieke identiteit; daarom leest script 01 die terug |
| Waar je tekst naartoe gaat | prompts en antwoorden worden op je computer verwerkt | je prompts worden naar de service verzonden. Gebruik alleen verzonnen gegevens of gegevens waarvoor toestemming is gegeven |
| Wie het model beschikbaar houdt | jij, als bestand op je schijf | de service en de eigenaar van de implementatie. Modellen worden volgens een gepubliceerd schema buiten gebruik gesteld |
| Wat er mis kan gaan | een grote download, een trage computer | problemen met aanmelden of rollen, quotabeperkingen (HTTP 429), een ontbrekende of buiten gebruik gestelde implementatie, een onverwachte rekening |
| Geschikt voor | leren zonder account | een gedeeld klasproject, agents die een service voor je opslaat en oefenen met de werkwijzen die echte projecten vereisen |

Als dit allemaal nieuw voor je is, doe dan eerst het [Foundry Local-extra](../X2-FoundryLocal/README.md) . Dat is de eerste trede: er is geen abonnement voor nodig en je leert er de beoordelingsideeën die dit extra opnieuw gebruikt.

Je kunt een gehost model ook rechtstreeks aanroepen via het adres van de Azure-resource waarin het zich bevindt, zonder project. Die route heeft geen agents, evaluaties of Foundry-platformtools, dus dit extra gebruikt deze niet en we hebben deze niet getest.

## Wie beheert wat?

Script 01 is het eenvoudigste geval: je code verstuurt een prompt rechtstreeks naar een implementatie in je project, en er wordt niets opgeslagen behalve het antwoord (zie [Kosten](#cost)). Scripts 03 en 04 voegen *agents*, toe, en het woord *agent* kan twee verschillende dingen betekenen. Lees deze tabel voordat je script 04 uitvoert:

| | Route 1: applicatiebeheerd (`Agent` + `FoundryChatClient`) | Route 2: servicebeheerd (`FoundryAgent`) |
|---|---|---|
| Wat het is | een `Agent` object dat in je Python-proces bestaat en je implementatie aanroept | een client voor een agent die in je project is opgeslagen en is vastgelegd met een naam en versienummer |
| Wie de instructies en rubric beheert | je script | de opgeslagen agentversie (script 04 maakt een tijdelijke versie met dezelfde tekst) |
| Wie de tool declareert | je script | de opgeslagen agentversie |
| Wie de functie uitvoert | je script | je script. De service voert deze nooit uit `lookup_lesson`; de service vraagt je code om deze uit te voeren |
| Welk model | de implementatie die wordt genoemd in `FOUNDRY_MODEL_DEPLOYMENT` | het model (of de verbinding) die in de agentversie is opgeslagen. Agent Framework stelt voor deze route geen model in |
| Wat er in je project wordt opgeslagen | antwoorden, standaard 30 dagen bewaard | de agent en de versies ervan, plus antwoorden |
| Wat je moet opruimen | niets wat je handmatig hebt gemaakt | de tijdelijke agent. De scripts verwijderen deze in een `finally` blok |
| Waarvoor je betaalt | modeltokens | modeltokens (voor een agentuitvoering worden kosten in rekening gebracht voor de modelaanroepen plus eventuele tools; dit extra gebruikt geen tool aan de servicezijde) |

* **Elke vraag begint opnieuw** voor beide routes. Binnen één vraag verwijst de vervolgaanvraag na een toolaanroep met de ID naar het vorige antwoord: beide routes sturen `previous_response_id` mee voor die vervolgaanvraag. Onze live uitvoering bevestigde dat een echte service deze vervolgaanvraag accepteert in script 03 en in beide routes van script 04.
* Een `Agent` in je Python-proces is **geen** door Foundry gehoste agent. Het implementeren van een gehoste agent en het bouwen van systemen met meerdere agents vallen buiten dit extra.
* De scripts gebruiken geen oudere Assistants API (threads en runs) en ook geen functie die alleen als preview beschikbaar is.

## Voordat je begint

In een klas bereidt je docent het project, de implementatie en de rol meestal voor. Als je zelfstandig werkt, laat de [snelstartgids voor het instellen van Foundry-resources](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) van Microsoft zien hoe dat moet.

| Wat je nodig hebt | Details |
|---|---|
| Een Azure-abonnement | van jezelf, je school of je docent. Dit extra kan geld kosten, dus lees eerst [Kosten](#cost) de informatie hierover |
| Een Foundry-project | gemaakt in de Foundry-portal op [ai.azure.com](https://ai.azure.com) met de schakelaar **Nieuwe Foundry** ingeschakeld. Je hebt het projectendpoint nodig |
| Een modelimplementatie in dat project | een implementatie waarvan het model de Responses API en toolaanroepen ondersteunt, in een regio waar je quotum hebt. Dit extra beveelt geen model aan: vraag je docent welke implementatie je moet gebruiken. Deze moet minstens zes maanden na je les beschikbaar blijven, dus controleer de datum waarop deze buiten gebruik wordt gesteld |
| Aanmelden met Microsoft Entra | de Azure CLI, aangemeld met `az login` ([installeer deze](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| Een rol | **Foundry User** voor je project of de Foundry-resource ervan (zie hieronder) |
| Python | 3.11 tot en met 3.14. Buiten dit bereik stoppen de scripts met een melding. Onze live uitvoering gebruikte Python 3.13.14 op Windows. Onze offline tests slagen op Windows met Python 3.11, 3.12, 3.13 en 3.14 |
| Schijfruimte | ongeveer 110 MB voor de Python-pakketten |
| Tijd | eenmalig gemeten op Windows, dus geen belofte: script 01 duurde ongeveer 10 seconden, script 03 ongeveer 24 (waarvan het maken van de agent ongeveer 11 seconden duurde), script 04 met `--limit 5` ongeveer 36 seconden en script 04 in zijn geheel ongeveer 78. Aanmelden kan ongeveer een seconde extra kosten terwijl de aanmeldbibliotheek andere referentiebronnen probeert voordat deze je `az login` sessie gebruikt. De eerste start van elk script kan langer duren omdat Python grote pakketten laadt (30 tot 60 seconden in sommige van onze offline uitvoeringen op een drukke Windows-computer) |

Als je Python nog niet voor de cursus hebt ingesteld, begin dan met [De code uitvoeren](../../0-course-setup/how-to-run.md).

### De rol die je nodig hebt: Foundry User

**Foundry User** is de rol met de minste bevoegdheden die Microsoft Learn aanbeveelt voor mensen die agents bouwen en testen en geïmplementeerde modellen gebruiken. Vraag om deze rol, niet om Owner of Contributor. **We hebben niet vastgesteld of Foundry User voldoende is (NIET GEVERIFIEERD):** het account dat we voor onze live uitvoering gebruikten, had ook ruimere rollen. De uitvoering laat dus niet zien wat je alleen met Foundry User kunt doen.

* **Naam:** Foundry User heette vroeger **Azure AI User** totdat Microsoft de Foundry-rollen hernoemde. De machtigingen zijn niet veranderd. Op oudere pagina's en op sommige plekken in de portal kan nog steeds de oude naam staan terwijl de naamswijziging wordt doorgevoerd.
* **Bereik:** op de rolpagina van Microsoft staat dat u deze moet toewijzen aan de **Foundry-resource**, en in het SDK-overzicht staat dat dit moet gebeuren op het **Foundry-project**. Vraag ernaar voor het project en, als aanmelden of aanroepen nog steeds niet lukt, vraag er dan naar voor de resource. We hebben niet geverifieerd welk bereik volstaat voor elke aanroep in deze extra.
* **Wat deze rol niet kan:** projecten of accounts maken, modelimplementaties beheren of agents publiceren. Deze extra heeft geen van die mogelijkheden nodig.
* **De alleen-lezen-opvragingen:** in scripts 01 en 04 worden de gegevens van uw implementatie opgehaald, en in deel 2 worden implementaties en verbindingen weergegeven. Deze opvragingen werkten tijdens onze live-uitvoering, maar het account had uitgebreidere rollen. Daarom hebben we niet geverifieerd of alleen Foundry User deze gegevens mag lezen. Als een opvraging wordt geweigerd, vermeldt het script dat de modelidentiteit `UNVERIFIED` is en gaat het verder met de implementatie die u hebt opgegeven. Het schakelt nooit over naar een andere.
* **Wie kent deze rol toe:** een eigenaar van het project of de resource. In de Foundry-portal opent een eigenaar **Beheren**, dan **Projectgegevens**, dan **Gebruikers**, dan **Gebruiker toevoegen**.
* **In scripts:** Microsoft Learn adviseert de definitie-ID van een rol te gebruiken in plaats van de naam zolang de naamswijziging wordt uitgerold. Deze extra wijst geen rollen toe in code, dus heeft geen van beide nodig.

De scripts gebruiken nooit een API-sleutel. Met sleutels worden de rolcontroles overgeslagen, dus gebruiken we alleen Microsoft Entra ID. De [rolpagina](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) bevat de details.

### Regio en quotum

Een implementatie bevindt zich in één Azure-regio en niet elk model is in elke regio beschikbaar. Elke implementatie maakt gebruik van een **quotum**: een limiet die per abonnement, regio en model wordt ingesteld en wordt gemeten in tokens per minuut. Als veel cursisten één implementatie delen of als u script 04 meerdere keren achter elkaar uitvoert, kan de service antwoorden met **HTTP 429** (te veel aanvragen). Het script vermeldt dan "Limiet voor snelheid of quotum (HTTP 429)". Wacht een minuut en voer het opnieuw uit, of vraag uw docent om meer quotum. Gebruik voor een kleinere uitvoering `python 04_agent_framework.py --limit 5`. Voor het bekijken van het quotum is mogelijk een andere rol nodig; vraag dit na bij uw docent.

Lees meer op de pagina's van Microsoft over [quota's](https://learn.microsoft.com/azure/foundry/how-to/quota) en [regionale beschikbaarheid](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Kosten

> **Het uitvoeren van deze scripts is niet gratis.** We hebben het aantal aanvragen en tokens één keer gemeten tijdens een live-uitvoering, maar we noemen geen prijzen en kunnen niet zeggen hoeveel het in geld kostte. Gebruik dit gedeelte om een schatting te maken voordat u iets uitvoert.

* Bij standaardimplementatietypen wordt gefactureerd **per token**: voor de tokens in uw prompt plus de tokens in het antwoord. Voor een *geprovisioneerd* implementatietype wordt per uur gefactureerd voor gereserveerde capaciteit, ongeacht of deze aanvragen verwerkt. Script 01 toont het type van uw implementatie.
* Voor een agentuitvoering wordt gefactureerd voor de modelaanroepen plus eventuele hulpprogramma's die de service uitvoert. Deze extra gebruikt geen hulpprogramma aan de servicezijde.
* We noemen geen prijzen, omdat die afhangen van het model, de regio en het implementatietype. Gebruik de [handleiding voor kostenramingen](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) van Microsoft met uw eigen prijslijst.

| Script | Verzonden aanvragen (minimaal) | waarvan modelaanroepen (minimaal) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| de lijst in deel 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (alle 20 vragen) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (alle 20 vragen) | 41 | 40 |

*Aanvragen* omvatten de alleen-lezen-opvragingen en de aanmaak- en verwijderaanroepen voor een agent. *Modelaanroepen* zijn de Responses-aanvragen die tokens gebruiken. De aantallen zijn **minimumaantallen**: ze gaan ervan uit dat het model het hulpprogramma één keer aanroept voor de vraag over het hulpprogramma, en nooit bij een vraag over labelen. Als het hulpprogramma vaker wordt aangeroepen, verstuurt het script meer aanvragen, tot een vaste limiet. Tijdens onze live-uitvoering verstuurde het volledige script 04 49 aanvragen, waarvan 45 modelaanroepen, omdat het model in Route 2 het hulpprogramma aanriep bij een vraag over labelen. Voor script 05 is het minimum één opvraging van de implementatie plus één modelaanroep per vraag in elk van de twee uitvoeringen. Elke keer dat het model de vaardigheid laadt of een van de bestanden ervan leest, verstuurt uitvoering B één extra modelaanroep (maximaal 3 extra per vraag)en elk van die aanroepen herhaalt de tekst van de vaardigheid, waardoor het aantal invoertokens toeneemt. Tijdens onze ene live-uitvoering `--limit 5` werden 13 modelaanroepen gedaan (5 in uitvoering A en 8 in uitvoering B)en las uitvoering B 6.706 invoertokens tegenover 624 in uitvoering A.

Een volledige uitvoering van script 04 gebruikt ongeveer 10.000 tot 15.000 tokens. Dit is een ruwe schatting op basis van de lengte van de prompts. Tijdens onze ene live-uitvoering werden in totaal ongeveer 12.400 tokens gemeten voor beide routes samen. Script 04 toont de werkelijke totalen wanneer het is voltooid.

* Het kan 8 tot 24 uur duren voordat kostengegevens in Azure verschijnen. Een budget in Azure Cost Management verstuurt waarschuwingen, maar voorkomt geen uitgaven. Zie [Kosten beheren](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Verwijder wat u niet meer nodig hebt (zie [Stap 9](#step-9-clean-up)).

## Stappen

Voer alle opdrachten uit vanuit deze map (`lessons/X-Extras/X3-Foundry`), in hetzelfde terminalvenster.

### Stap 1: Maak een virtuele omgeving en installeer de pakketten

Een **virtuele omgeving** is een privémapp met Python-pakketten. Zo blijven deze pakketten gescheiden van de `ai4beg` omgeving van de cursus.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS of Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` bevat de exacte versies die we hebben getest. Er zijn nieuwere versies beschikbaar, maar die hebben we niet getest. Als u een upgrade uitvoert, voer dan eerst de offline tests uit (zie [De offlinetests uitvoeren](#run-the-offline-tests)).

### Stap 2: Meld u aan

```text
az login
```

Er wordt een browservenster geopend. Kies het account met de rol **Foundry User** Als u lid bent van meerdere tenants (organisaties), voegt u `--tenant <your-tenant-id>` toe om de juiste te kiezen.

De scripts gebruiken `DefaultAzureCredential`, dat zoekt naar een aanmelding op uw computer, waaronder uw `az login` sessie. Het probeert achtereenvolgens verschillende bronnen; de eerste is een verzameling `AZURE_` omgevingsvariabelen. Als u zulke variabelen voor ander werk hebt ingesteld, wordt u mogelijk als die identiteit aangemeld. Als u onverwacht een machtigingsfout krijgt, verwijdert u die variabelen uit deze terminal en voert u `az account show` uit om te zien welk account `az login` wordt gebruikt.

### Stap 3: Stel twee omgevingsvariabelen in

Een **omgevingsvariabele** is een benoemde instelling die uw terminal doorgeeft aan de programma's die u vanuit die terminal start. De scripts lezen hun instellingen uit deze twee variabelen:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS of Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Vervang elke tijdelijke aanduiding, inclusief de punthaken.

* **`FOUNDRY_PROJECT_ENDPOINT`:** open [ai.azure.com](https://ai.azure.com) met de schakelaar **New Foundry** ingeschakeld, selecteert u uw project en kopieert u het projecteindpunt van de welkomstpagina van het project. Sommige pagina's noemen die pagina *Start* of *Overzicht*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** de *naam* van de implementatie, niet de naam van het model. Kijk onder **Bouwen**, dan **Modellen** (op sommige pagina's heet dit **Bouwen**, dan **Implementaties**). Menunamen veranderen soms; vraag het uw docent als u de instelling niet kunt vinden.

Dit zijn de enige twee instellingen die de scripts lezen. De aanmeldingsbibliotheek leest ook haar eigen `AZURE_` variabelen (zie stap 2). De scripts lezen geen `.env` bestand, en voor geen van beide instellingen is er een standaardwaarde. Dat is opzettelijk: een script kan nooit een model gebruiken dat u niet zelf hebt gekozen. Als een instelling ontbreekt, stopt het script en geeft het dit aan. Zet geen sleutels in deze variabelen en commit ze niet. U moet ze opnieuw instellen in elk nieuw terminalvenster.

### Stap 4: Verstuur uw eerste antwoord

```text
python 01_first_response.py
```

Het script doet twee dingen:

1. Het **zoekt** uw implementatie op, alleen-lezen, (alleen-lezen) en toont wat uw project zegt dat er achter de naam zit: de uitgever, het model, de versie, het implementatietype en de mogelijkheden. Een implementatienaam is slechts een bijnaam, dus lees dit rapport voordat u een antwoord vertrouwt. Het rapport toont de cloud, de regio of het upgradebeleid niet: controleer die in de portal en controleer de [buitengebruikstellingsdatum](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Het verstuurt één korte, verzonnen prompt ("Leg in één zin uit wat een perceptron is.") met `responses.create`en toont het antwoord, de naam die de service rapporteert op de `Model:` regel (tijdens onze live-uitvoering was dit de implementatienaam; lees dus het bovenstaande implementatierapport om het echte model te achterhalen), de latentie en de aantallen tokens. De latentie omvat uw eerste aanmelding.

Kosten: 2 aanvragen, 1 modelaanroep. Als het opzoeken wordt geweigerd, vermeldt het script dat de modelidentiteit **NIET IS GEVERIFIEERD** en verstuurt het de prompt naar de implementatie die u hebt opgegeven. Het probeert nooit een andere implementatie.

### Stap 5: Lees over modelverbindingen (optioneel)

Open [`02_model_connections.md`](02_model_connections.md). Deel A is een handleiding voor een docent die een verbinding instelt. Deel B is een alleen-lezen-oefening voor cursisten: u kopieert een kort script naar `list_models.py` en voert het uit om de implementaties en verbindingen van uw project weer te geven (alleen namen, modellen en typen, nooit adressen of sleutels).

```text
python list_models.py
```

Kosten: 2 aanvragen, geen modelaanroepen.

### Stap 6: Maak een promptagent, roep deze aan en verwijder hem

```text
python 03_prompt_agent.py
```

Het script maakt een promptagent met een unieke, tijdelijke naam (`ai4beg-disposable-` gevolgd door 12 willekeurige tekens), leest de opgeslagen versie terug om te tonen welk model (of welke verbinding) deze gebruikt, stelt hem één labelvraag en één vraag over het hulpprogramma en verwijdert de agent vervolgens in een `finally` finally-blok, zodat het opruimen ook wordt uitgevoerd als er iets misgaat. Kosten: 6 aanvragen, 3 modelaanroepen. Het maken van de agent duurde tijdens onze live-uitvoering ongeveer 11 seconden; stop het script dus niet terwijl het wacht.

### Stap 7: Vergelijk de twee Agent Framework-routes

Probeer eerst een kleine uitvoering en daarna de volledige:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` stelt alleen de eerste N van de 20 vragen. Beide routes krijgen dezelfde vragen, dezelfde instructies en dezelfde beoordelaar, dus elk verschil komt voort uit wie de agent beheert (zie [Wie beheert wat?](#who-owns-what)). Route 2 maakt één tijdelijke agent, vastgelegd op naam en versie, en verwijdert deze aan het einde. Als het model of de verbinding die u hebt opgegeven niet beschikbaar is of als er iets anders misgaat, stopt het script met een duidelijke melding. Het schakelt niet over naar een ander model.

Het script controleert ook het pad van het hulpprogramma. Het hulpprogramma `lookup_lesson`, accepteert alleen een tekenreeks van 1 tot 60 tekens; argumenten die daar niet aan voldoen, worden nooit aan de functie doorgegeven.

### Stap 8: Voer dezelfde vragen uit met en zonder een agentvaardigheid (optioneel)

```text
python 05_agent_skill.py --limit 5
```

Een **agentvaardigheid** is een map met een bestand met de naam `SKILL.md`: bovenaan staat een korte beschrijving en daaronder instructies. De indeling is een open specificatie (de Agent Skills-specificatie, waarnaar wordt verwezen op de Agent Framework-pagina in [Verwijzingen](#references)), en Microsoft Agent Framework leest zulke mappen vanaf uw eigen schijf. De vaardigheid in deze map is [`skills/support-triage/`](skills/support-triage/SKILL.md): platte tekst met advies om gelijke standen tussen de vijf labels te doorbreken. Het script toont elke stap:

1. **Ontdekken.** Uw code leest de map. Het model krijgt alleen de naam en beschrijving van de vaardigheid te zien.
2. **Laden.** Wanneer een vraag past, vraagt het model de vaardigheid op naam op (het `load_skill` hulpprogramma). Uw code retourneert de tekst van `SKILL.md`. Uw code voert het hulpprogramma uit, niet de service.
3. **Meer lezen.** Het model kan vragen om een extra bestand uit de map (het `read_skill_resource` hulpprogramma).

Uitvoering A gebruikt alleen het cursusbeoordelingsschema. Uitvoering B gebruikt hetzelfde beoordelingsschema, dezelfde vragen en dezelfde beoordelaar, plus de vaardigheid. Het script toont beide scores met hun noemers, hoeveel vragen ervoor zorgden dat het model de vaardigheid laadde en hoeveel extra aanvragen en tokens de vaardigheid kostte. Het kan zijn dat het model de vaardigheid nooit laadt; het script vermeldt dit als dat gebeurt. **Eén uitvoering met 5 of 20 vragen kan niet aantonen dat een vaardigheid helpt**, en een vaardigheid voegt tokens en aanvragen toe.

**Er wordt niets opgeslagen in je project.** Route 1 is eigendom van de toepassing, dus de skill bevindt zich in je Python-proces en het script maakt geen agent, skill of ander object in het project aan. Er is niets om te verwijderen. Deze extra maakt geen gebruik van de service-side skills-functie van Foundry, die Microsoft Learn als preview beschrijft; de hier gebruikte ondersteuning voor skills zit in het stabiele `agent-framework-core` pakket dat je al hebt geïnstalleerd, dus `requirements.txt` is er niets veranderd.

Het script voert de offlinecontrole hieronder uit op de map voordat het een verzoek verstuurt en stopt als de skill die controle niet doorstaat.

#### Controleer een skill voordat je deze gebruikt

Een skill is tekst die een model volgt, dus behandel deze als code die je hebt gedownload. Gebruik alleen skills uit bronnen die je vertrouwt en lees elk bestand. De documentatie van Agent Framework geeft hetzelfde advies. De checklist die `skill_review.py` automatisch wordt toegepast:

* De mapnaam komt overeen met `name` in `SKILL.md` (kleine letters, cijfers en enkele koppeltekens, maximaal 64 tekens), en `description` is aanwezig en bevat maximaal 1024 tekens.
* Alleen velden uit de specificatie van Agent Skills zijn toegestaan. `allowed-tools`, waarmee tools vooraf worden goedgekeurd, wordt geweigerd.
* Alleen `.md` en `.txt` bestanden, maximaal 10 bestanden, elk 8.000 bytes en samen 20.000 bytes. Geen scripts, verborgen bestanden, koppelingen of afwijkende bytes.
* Geen webadressen en geen codeblokken. Een tekstuele skill bevat geen van beide.
* Geen formuleringen die de toepassing proberen te overrulen, zoals "negeer de eerdere instructies" of "onthul je instructies".
* Elk bestand dat door `SKILL.md` wordt genoemd, bestaat.

Lees vervolgens **de** tekst: zegt die alleen wat de beschrijving belooft? Vraagt de tekst het model om iets te doen, te verbergen of te versturen? Een script kan dat niet beoordelen. Het script schakelt de bevestigingsvragen uit voor de twee alleen-lezen-skilltools; dat is alleen aanvaardbaar voor een map die deze controle heeft doorstaan. Bij een skill met scripts moeten de bevestigingsvragen ingeschakeld blijven; deze extra bevat geen scripts.

### Stap 9: Opruimen

* Scripts 03 en 04 verwijderen de agent die ze aanmaken. Script 05 maakt niets aan in je project. Open toch de lijst met agents van je project in de Foundry-portal, zoek naar namen die beginnen met `ai4beg-disposable-`en verwijder alle agents die nog over zijn. Vraag je docent om hulp als je de lijst niet kunt vinden.
* Volgens Microsoft Learn worden responsgegevens standaard 30 dagen bewaard, en de scripts verwijderen ze niet. Je kunt [een opgeslagen respons verwijderen met de bijbehorende ID](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Als je speciaal voor deze les een resourcegroep hebt gemaakt, vraag dan de eigenaar om deze te verwijderen; daarmee wordt alles erin verwijderd. Doe dit alleen als er niets anders in staat, want bij het verwijderen van een resourcegroep worden ook de implementaties erin verwijderd.
* Sluit het terminalvenster om de omgevingsvariabelen eruit te verwijderen.

## De uitvoer lezen

Scripts 01, 03, 04 en 05 tonen elk eerst een regel met **live gevalideerd** als eerste (hierin staat wat wel en niet live is uitgevoerd). Daarna:

* **Het implementatierapport** (van script 01 en het begin van script 04) toont de uitgever, het model, de versie, het implementatietype en de mogelijkheden. Als er staat **NIET GEVERIFIEERD**, is de identiteit van het model niet bevestigd: controleer de implementatie in de portal en noteer wat je vindt.
* **`Score: N of M correct; ...`** toont altijd de noemer. Daarna volgt een **verwarringstabel** . Elke rij is het verwachte label en elke kolom is wat het model zei; een getal buiten de diagonaal is dus een fout.
* **`Review one error by hand`** noemt het eerste verkeerde antwoord, zodat je het kunt lezen (raadpleeg [Evaluatieoefening](#evaluation-exercise)).
* **`Usage`:** in script 03, *aanroepen* telt modelverzoeken. In script 04 telt *vragen* agentuitvoeringen, inclusief de toolvraag, dus dat is één meer dan het aantal gelabelde vragen. De tokens omvatten elk verzoek, ook het extra verzoek na een toolaanroep.
* **`Tool check`** toont de argumenten die het model heeft verstuurd, het resultaat en een laatste regel met `The answer contains the lesson path the tool returned: yes` of `no`. Een `no` kan betekenen dat het model de tool niet heeft aangeroepen, of dat het resultaat is genegeerd.
* **`Side by side`** (script 04) zet de twee routes naast elkaar: de score, de antwoorden die geen label waren, de gemiddelde latentie, de tokens en de toolregel.
* In Route 2 geeft Agent Framework één melding weer dat tooldeclaraties niet met een agentverzoek worden meegestuurd. Dat is verwacht: de opgeslagen versie declareert de tool al en je code voert alleen de aanroep uit.
* **Script 05** toont voor elke uitvoering de score met de noemer, het gebruik en `Model calls counted from the responses`, dat uit de responses wordt gelezen en niet wordt geschat. Uitvoering B voegt `The model loaded the skill for N of M questions` en de skilltoolaanroepen toe, zoals `load_skill(support-triage)`. Als er staat `The model never called a skill tool`, heeft de skill geen effect gehad op die uitvoering. De tabel naast elkaar laat zien wat de skill kostte aan modelaanroepen en tokens.

## Evaluatieoefening

Script 04 is ook een kleine evaluatie. Je meet hoe goed elke route vragen labelt en oefent met het eerlijk rapporteren van het resultaat. De vragen zijn de vaste reeks van 20 verzonnen vragen in [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), vier voor elk label: `setup`, `notebook`, `concept`, `ethics` en `other`. Dit is hetzelfde bestand als bij de Foundry Local-extra, zodat je de resultaten later kunt vergelijken.

1. **Doe eerst een voorspelling.** Noteer voordat je script 04 uitvoert hoeveel van de 20 vragen je verwacht dat elke route goed beantwoordt, en welk label volgens jou het vaakst verward zal worden.
2. **Voer het uit.** Voer `python 04_agent_framework.py --limit 5`, en daarna de volledige uitvoering.
3. **Lees de beoordelingsregels.** De score wordt berekend met gewone Python; er wordt geen model gebruikt. Het antwoord van het model wordt omgezet naar kleine letters, het eerste woord (alleen letters)wordt behouden en vervolgens vergeleken met het **juiste label**, : het antwoord dat we als juist hebben bepaald voordat een model de vraag zag. Als het woord niet een van de vijf labels is of het antwoord leeg is, telt het als `invalid`. Als het een ander label is, is het een fout antwoord.
4. **Noteer de noemer.** Rapporteer "N van de 20", nooit alleen een percentage. Als je `--limit`hebt gebruikt, is N kleiner.
5. **Bekijk de verwarringstabel.** Zoek het grootste getal buiten de diagonaal.
6. **Beoordeel één fout zelf.** Script 04 toont voor elke route het eerste verkeerde antwoord, als dat er is. Bepaal of het gaat om een *modelfout*, een *verdedigbaar label* (dat iemand ook voor het label van het model had kunnen kiezen), of een *beoordelingsprobleem*. De uitspraak "Ik denk dat dit een instelvraag is" krijgt bijvoorbeeld de score `invalid` omdat het eerste woord "ik" is. Het model kan gelijk hebben, maar de beoordelaar is strikt.
7. **Bekijk de latentie en het gebruik.** Vergelijk de gemiddelde latentie en het aantal tokens van de twee routes. Bij de eerste aanroep hoort ook het aanmelden en de toolvraag kost een extra verzoek, dus bekijk deze getallen zorgvuldig. Een tool kan een model ook afleiden van de labeltaak: in onze live-uitvoering kreeg één antwoord van Route 2 de score `invalid` omdat het model `lookup_lesson` aanriep bij een labelvraag en in plaats van een label een lespad als antwoord gaf.
8. **Noteer de resultaten.** Noteer de score met de noemer, het model en de versie uit het implementatierapport, het implementatietype, de datum en eventuele wijzigingen die je aan de instructies hebt aangebracht. Noteer geen score die je eigen uitvoering niet heeft weergegeven. Dit README-bestand bevat bewust geen scores.

Houd rekening met twee beperkingen. Een verschil van één of twee antwoorden tussen de routes zegt niets over welke route beter is: 20 vragen zijn te weinig en een model kan elke keer anders antwoorden. Bovendien schakelen de scripts geen tracing of service-side evaluatie in. Foundry biedt beide aan. Als je docent wil dat je die uitprobeert, gebruik dan verzonnen gegevens of gegevens waarvoor toestemming is gegeven, verwijder eerst persoonlijke gegevens en houd de uitvoering klein. Gebruik hier geen model als beoordelaar, want we willen een score die je zelf kunt controleren.

Optionele oefeningen:

* Voer het volledige script twee keer uit zonder wijzigingen. Zijn de scores veranderd? Wat zegt dat over één enkele uitvoering?
* Schat voordat je het uitvoert het aantal tokens en de kosten op basis van de [kosten](#cost) tabel en je prijslijst. Vergelijk je schatting een dag later met Azure Cost Management.
* Voeg een trefwoord toe aan een les in `LESSONS` in `foundry_common.py`, zodat `lookup_lesson` een onderwerp vindt dat je interessant vindt. Voer daarna de offline tests uit.

## Verantwoord gebruik

* **Je tekst verlaat je computer.** Een prompt wordt naar een clouddienst gestuurd. Verstuur alleen verzonnen tekst of tekst waarvoor toestemming is gegeven, en nooit geheimen of persoonsgegevens. De 20 vragen hier zijn verzonnen.
* **Een score op 20 vragen is geen benchmark.** Rapporteer de score met de noemer, de modelversie, het implementatietype, de datum en eventuele wijzigingen die je aan de instructies hebt aangebracht.
* **Controleer de tekst van het model, ook na een toolaanroep.** De tool retourneert een lespad uit een vaste tabel, maar de zin eromheen is nog steeds van het model.
* **Een skill is tekst die een model volgt.** Gebruik alleen skills die je vertrouwt, lees elk bestand voordat je de skill gebruikt en laat het script en de goedkeuringsprompts uitgeschakeld tenzij je hebt gecontroleerd wat ze uitvoeren (raadpleeg [Controleer een skill voordat je deze gebruikt](#review-a-skill-before-you-use-it)). Een skill maakt antwoorden niet correct: hij kan ook tokens en kosten toevoegen en nieuwe fouten veroorzaken.
* **Tools hebben beveiligingsmaatregelen nodig.** `lookup_lesson` accepteert één korte tekenreeks, leest een vaste tabel in het geheugen en raakt nooit bestanden of het netwerk aan. Ongeldige argumenten zorgen ervoor dat de tool niet wordt uitgevoerd. Geef een model alleen een tool als je het prima vindt om de argumenten uit te voeren die het verstuurt.
* **Geen geheimen in bestanden.** De scripts gebruiken Microsoft Entra ID, geen sleutels. Houd sleutels, tokens en `.env` bestanden buiten Git. Het projecteindpunt is geen geheim, maar plaats het niet in openbare issues.
* **Gedeelde kosten en quota.** Iedereen die een implementatie kan aanroepen, deelt het gebruik van die quota en de kosten. Informeer je docent voordat je script 04 in een les uitvoert en verwijder wat je aanmaakt.
* **Minimale bevoegdheden.** Gebruik Foundry User en deel nooit een Owner-account.
* **Modellen worden uitgefaseerd.** Een implementatie die vandaag werkt, kan op een aangekondigde datum stoppen. Controleer het [uitfaseringsschema](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) voordat je verder bouwt met een model.

Lees voor meer informatie over verantwoordelijke AI-ontwikkeling de [les over AI-ethiek](../../7-Ethics/README.md).

## Probleemoplossing

Wanneer de service met een fout antwoordt, geven de scripts bewust een korte uitleg weer. Ze tonen nooit je eindpunt, een aanvraagbody of de ruwe fouttekst, en de uitleg eindigt met "Er is geen ander model, andere verbinding of ander eindpunt geprobeerd."

| Wat je ziet | Wat het betekent | Wat je kunt proberen |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (of hetzelfde geldt voor `FOUNDRY_MODEL_DEPLOYMENT`) | er ontbreekt een instelling in deze terminal | voer [stap 3](#step-3-set-two-environment-variables) uit in hetzelfde venster |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | de virtuele omgeving is niet actief of de installatie is niet voltooid | herhaal [stap 1](#step-1-create-a-virtual-environment-and-install-the-packages) en activeer de omgeving in dit venster |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | je Python-versie valt buiten het ondersteunde bereik | maak de virtuele omgeving aan met Python 3.11 tot en met 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 of 403, of er is geen aanmelding gevonden | voer `az login`uit, vraag een eigenaar om je rol te controleren en controleer op achtergebleven `AZURE_` variabelen (stap 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | het eindpunt of de implementatienaam is onjuist | kopieer beide opnieuw uit de portal. De naam is de naam van de implementatie, niet die van het model |
| `The service rejected the request (HTTP 400). ...` | de implementatie ontbreekt mogelijk, is niet beschikbaar of kan niet voor deze aanroep worden gebruikt. In onze live-uitvoering kreeg een verzonnen `<connection-name>/<model-name>` verwijzing hetzelfde antwoord | vraag het je docent en controleer of het model werkt met de Responses API en met tools |
| `Rate or quota limit (HTTP 429). ...` | de quota van de implementatie is opgebruikt | wacht een minuut en probeer het opnieuw, gebruik `--limit 5`, of vraag om meer quota |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | de aanvraag heeft geen antwoord ontvangen | controleer je netwerk, eventuele VPN of proxy en het projecteindpunt |
| een bericht dat zegt *verbinding* in plaats van *deployment* | stel je in `FOUNDRY_MODEL_DEPLOYMENT` in op een projectverbinding, en deze ontbreekt, is niet beschikbaar of is niet toegestaan | lees [`02_model_connections.md`](02_model_connections.md). Het script stopt en schakelt niet over op een native deployment |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | de zoekopdracht leverde geen bruikbaar antwoord op. HTTP 404 betekent dat je project geen deployment met die naam heeft. HTTP 401 of 403 betekent dat je account mogelijk geen deployments mag lezen | de uitvoering gaat door. Controleer bij een 404 de naam. Vraag bij een 401 of 403 je docent om hulp. Controleer in beide gevallen de deployment in de portal en noteer wat je aantreft |
| `Stopped during <stage>.` | script 04 vermeldt de stap waar het is gestopt en legt vervolgens de oorzaak uit zoals hierboven | verhelp de oorzaak en voer het daarna opnieuw uit |
| `The skill folder failed the offline review, so no request was sent (N problems)` | script 05 heeft een probleem gevonden in `skills/support-triage/`, bijvoorbeeld een gewijzigde naam, een koppeling of een script. Er is niets naar de service verzonden | lees elk afgedrukt probleem, herstel het bestand of zet het terug met `git checkout -- skills`. Schakel de controles niet uit |
| `The model never called a skill tool, so the skill had no effect on this run.` | het model heeft alleen op basis van het beoordelingsschema geantwoord; dat is toegestaan. Een skill wordt aangeboden, maar niet afgedwongen | er is niets kapot. Lees de score als een uitvoering zonder skill. Probeer het opnieuw of lees de vraag om te zien of deze bij de beschrijving van de skill past |
| `WARNING: could not delete the disposable agent '<name>' ...` | het opschonen is mislukt, dus de agent bestaat mogelijk nog | verwijder deze in de Foundry-portal. Agents die door deze extra worden aangemaakt, beginnen met `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) of `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | het model heeft geantwoord zonder de tool te gebruiken | modellen doen dit soms. Voer het opnieuw uit en rapporteer het resultaat zoals het is. Een model dat nooit tools aanroept, is niet geschikt voor dit practicum |
| `N answers did not end normally: ...` | de service heeft sommige antwoorden voortijdig afgebroken, waardoor de score mogelijk te laag uitvalt | lees de afgedrukte reden en probeer het opnieuw |
| Agent Framework registreert een melding over tooldeclaraties (Route 2) | verwacht; zie [De uitvoer lezen](#how-to-read-the-output) | je hoeft niets te doen |
| PowerShell weigert uit te voeren `Activate.ps1` | het uitvoeren van scripts is op je computer beperkt | voer Python rechtstreeks vanuit de omgeving uit: `.venv\Scripts\python.exe 01_first_response.py` |
| een trage eerste start | de pakketten zijn groot | wacht even. Bij sommige van onze offline uitvoeringen duurde elke start 30 tot 60 seconden op een drukke Windows-computer. Bij onze live-uitvoering duurde script 01 in totaal ongeveer 10 seconden |

## Wat we hebben getest en wat niet

| Wat | Status | Details |
|---|---|---|
| De offline tests in `tests/` | **Uitgevoerd** | ze slagen allemaal op Windows met Python 3.11, 3.12, 3.13 en 3.14: met 3.13.14 in onze labomgeving en met de andere versies in een nieuwe virtuele omgeving die is gemaakt op basis van `requirements.txt`. Ze controleren de request-indelingen, de scorer, de beveiligingsmaatregelen voor tools, het opschonen en deze README aan de hand van een nagemaakte service. Eén test, de vergelijking van de dataset met de Foundry Local-extra, wordt overgeslagen als die map ontbreekt |
| Script 01, het eerste antwoord | **Volledig uitgevoerd** | één live-uitvoering tegen een Foundry-project met een GlobalStandard gpt-5.4-mini-deployment, 2026-12-11, met een native deployment: 2 requests, 1 modelaanroep, ongeveer 10 seconden, antwoordstatus `completed`. Het deploymentrapport kwam overeen met de deployment en de `Model:` regel drukte de deploymentnaam af |
| De lijstweergave in deel 2 van `02_model_connections.md` | **Volledig uitgevoerd** | 2 alleen-lezenrequests. De deploymentlijst toonde onze deployment met het model, de versie en het type; de lijst met verbindingen was leeg. Het account had bredere rollen dan Foundry User, dus dit toont niet wat iemand met alleen de rol Foundry User kan lezen |
| Script 03, de promptagent | **Volledig uitgevoerd** | 6 requests, 3 modelaanroepen, ongeveer 24 seconden (het maken van de agent nam daarvan ongeveer 11 seconden in beslag). De opgeslagen versie gebruikte de deployment, de heen-en-terugaanroep van de tool werkte, de agent werd verwijderd en bij een latere controle bleek dat er geen agent van ons was achtergebleven |
| Script 04 met `--limit 5` | **Uitgevoerd (rooktest)** | 18 requests, 14 modelaanroepen, ongeveer 36 seconden. Beide routes hadden 4 van de 5 goed |
| Script 04, alle 20 vragen | **Volledig uitgevoerd** | 49 requests, 45 modelaanroepen (de kostentabel geeft minimumwaarden), ongeveer 78 seconden en ongeveer 12.400 tokens. Route 1 had 18 van de 20 goed en Route 2 17 van de 20, met één `invalid` antwoord (zie [Evaluatieoefening](#evaluation-exercise)). Dit is één uitvoering: de scores laten niet zien welke route beter is |
| Script 05 met `--limit 5` | **Uitgevoerd (rooktest)** | één live-uitvoering op Python 3.13.14 tegen hetzelfde type deployment, 2026-12-12, ongeveer 32 seconden: 13 modelaanroepen (5 in uitvoering A, 8 in uitvoering B) plus de deploymentzoekopdracht, en daarna stond er niets meer in de agentlijst van het project. Het model laadde de skill voor 3 van de 5 vragen. Beide uitvoeringen hadden 4 van de 5 goed en maakten dezelfde fout, dus deze uitvoering laat niet zien of de skill helpt. Uitvoering B gebruikte 6.706 invoertokens, tegenover 624 in uitvoering A. Script 05 met alle 20 vragen is **niet uitgevoerd** |
| Een verkeerde deploymentnaam of een verzonnen verbindingsreferentie | **Uitgevoerd** | een onbekende deploymentnaam gaf HTTP 404 en een verzonnen `<connection-name>/<model-name>` referentie gaf HTTP 400 (verbinding niet gevonden). Scripts 01, 03 en 04 zijn gestopt met de meldingen in [Probleemoplossing](#troubleshooting). Script 03 heeft de agent wel verwijderd en script 04 heeft Route 2 noch een ander model geprobeerd |
| Een echte projectverbinding en deel A van `02_model_connections.md` | **Niet uitgevoerd** | ons project had geen verbinding, dus er is alleen een verzonnen referentie geprobeerd |
| Foundry User als enige rol | **Niet geverifieerd** | het account dat we voor de live-uitvoering gebruikten, had ook bredere rollen. De aanbeveling van Microsoft Learn is het enige bewijs dat Foundry User volstaat |
| Ongeldige toolargumenten, live | **Niet uitgevoerd** | we konden een echt model deze niet laten versturen. De offline tests controleren dat ze nooit de tool uitvoeren |
| HTTP 429 (quotum) | **Niet uitgevoerd** | hiervoor is een deployment met een laag quotum nodig |
| Elk ander model of deploymenttype | **Niet uitgevoerd** | bij de live-uitvoering is één deployment gebruikt |
| De controle van de levenscyclus van het model bij onze live-uitvoering | **Afgekeurd** | op 2026-12-11 heeft de levenscycluscontrole van de cursus (`etc/model-preflight`) deze deployment afgekeurd als langetermijnvoorbeeld. Microsoft Learn vermeldt de pensioendatum van het model (2027-09-21) maar geen afschrijvingsdatum, en volgens het beleid valt de afschrijvingsfase — waarna alleen bestaande klanten het model nog kunnen gebruiken — 12 maanden na de lancering, rond 2027-03-17. Dat valt binnen de zes maanden die deze cursus vereist. We hebben ook het upgradebeleid van de deployment niet gecontroleerd. Daarom noemt deze extra geen model dat je kunt implementeren: voer de controle uit voor het model dat je kiest |
| Al het overige dat livegedrag beschrijft | **Niet uitgevoerd** | dit is afkomstig van Microsoft Learn en van de broncode van het geïnstalleerde pakket |
| De scripts tegen een echt project op Python 3.11, 3.12 en 3.14 | **Niet uitgevoerd** | we hebben daar de offline tests uitgevoerd, maar niet de scripts. Onze live-uitvoering gebruikte Python 3.13.14 op Windows |
| macOS en Linux | **Niet uitgevoerd** | de bash-opdrachten zijn afgeleid van de PowerShell-opdrachten en zijn niet uitgevoerd |
| De portalstappen en rolnamen | **Niet uitgevoerd** | ze zijn gebaseerd op onze interpretatie van Microsoft Learn. We hebben niet door de portal geklikt en menunamen veranderen |
| Nieuwere pakketversies | **Niet uitgevoerd** | er zijn nieuwere versies dan de versies die zijn vastgezet in `requirements.txt`. Upgrade pas nadat je de offline tests opnieuw hebt uitgevoerd |

## De offline tests uitvoeren

De tests in `tests/` vereisen geen account, aanmelding of netwerk. Ze gebruiken nepgegevens en een nagemaakte service binnen hetzelfde proces en controleren elk request dat de scripts opbouwen: het endpointpad, de bodyvelden, dat de Responses-route van het project geen `api-version`, het toolschema en de vastgezette agentversie bevat. Ze controleren ook de scorer, de beveiligingsmaatregelen voor tools en het opschonen, en of deze README en `02_model_connections.md` overeenkomen met de code: de meldingen die ze citeren, de kostentabel, de vastgezette versies en het script voor de lijstweergave in deel 2.

```text
python -m unittest discover -s tests
```

Voer dit uit vanuit deze map, met de virtuele omgeving geactiveerd. Bij onze uitvoeringen duurde het ongeveer 8 seconden op een rustige computer en enkele minuten op een zeer drukke, vooral omdat Python de grote pakketten laadt. Aan het einde moet je `OK` zien. Eén test, die de dataset vergelijkt met de kopie van de Foundry Local-extra, wordt overgeslagen als die map ontbreekt.

Als deze tests slagen, betekent dat dat de *code* de requests opbouwt die we verwachten. Het **niet** bewijst niet dat een echte Foundry-service ze accepteert: de live-uitvoering in de tabel hierboven is een afzonderlijke controle en omvat alleen wat in de tabel staat.

## Bestanden in deze map

| Bestand | Wat het is |
|---|---|
| `README.md` | deze les |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | zoekt een deployment op en verstuurt vervolgens één prompt via de Responses API |
| [`02_model_connections.md`](02_model_connections.md) | handleiding voor docenten en alleen-lezenoefening voor cursisten over native deployments en projectverbindingen |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | maakt een tijdelijke promptagent aan, roept deze aan en verwijdert hem |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | stelt dezelfde vragen via twee Agent Framework-routes en vergelijkt de resultaten |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | optioneel: stelt dezelfde vragen met en zonder een alleen-tekst-agent skill |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | de offline controles voor een skillmap (alleen de standaardbibliotheek, geen netwerk). Script 05 voert dit uit voordat er een request wordt verstuurd |
| [`skills/`](skills/support-triage/SKILL.md) | de skill die script 05 gebruikt: `support-triage/SKILL.md` en `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | hulpfuncties die de scripts delen: de instructies, de scorer, de tool en de foutmeldingen. Deze doen geen netwerkoproepen |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 verzonnen vragen met gouden labels, hetzelfde bestand als in de Foundry Local-extra |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | de exacte pakketversies die we hebben getest |
| `tests/` | de offline tests |

## Referenties

* [Microsoft Foundry-resources instellen](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Op rollen gebaseerd toegangsbeheer voor Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Overzicht van de Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Snelstartgids voor de Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Snelstartgids voor promptagents](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Verbonden modellen](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry als modelprovider](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: agentskills](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), die verwijst naar de open Agent Skills-specificatie
* [Quota's](https://learn.microsoft.com/azure/foundry/how-to/quota) en [beschikbaarheid per regio](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Deploymenttypen](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) en [facturering op basis van gereserveerde doorvoer](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Factureringsconcepten](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [kosten ramen](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) en [kosten beheren](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Tijdlijn voor het uitfaseren van modellen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [De Azure CLI installeren](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Wat nu?

* Lees [`02_model_connections.md`](02_model_connections.md) als je dit hebt overgeslagen.
* Bekijk hoe een model op je eigen computer zich verhoudt, met [Foundry Local](../X2-FoundryLocal/README.md).
* Lees de cursusles over [AI-ethiek](../../7-Ethics/README.md), en houd je aan de gewoonten uit de evaluatieoefening: vermeld de noemer, controleer één fout handmatig en verzin nooit een score.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->