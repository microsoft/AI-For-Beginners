# Modelverbindingen: een native implementatie of een verbinding met een ander model?

> **Live gevalideerd met een Foundry-project met een GlobalStandard gpt-5.4-mini-implementatie, 2026-12-11**, alleen voor deel B: het inventarisatiescript is één keer echt uitgevoerd. **Niet live gevalideerd:** Deel A (de docentenhandleiding en de portalstappen), een echte projectverbinding en Foundry User als enige rol. Zie [README.md](README.md) voor de volledige extra en het einde van deze handleiding voor wat niet is geverifieerd.

Welkom! Elk practicum in deze map stuurt tekst naar een **model** dat in de cloud draait. Je code zegt nooit 'gebruik dit modelbestand'. De code verwijst naar iets dat in je Foundry-project bestaat, en het project regelt de rest. Deze handleiding legt de twee soorten namen uit die je kunt gebruiken en helpt je bepalen welke veilig is voor een les.

De handleiding bestaat uit twee delen:

* **Deel A** is bedoeld voor de *docent*: de persoon die het Foundry-project voorbereidt en bepaalt welke modellen de klas mag gebruiken.
* **Deel B** is bedoeld voor de *cursist*: een korte, **alleen-lezen** oefening. Je ziet wat er in je project staat, zodat je de twee soorten namen uit elkaar kunt houden. Er wordt niets gewijzigd.

Je kunt deel B lezen zonder deel A te doen, en je hoeft geen script uit te voeren om iets van deze pagina te leren.

## Twee manieren waarop een model je code bereikt

Een paar woorden die in deze handleiding worden gebruikt:

| Begrip | Betekenis hier |
|---|---|
| **implementatie** | een benoemde, direct bruikbare kopie van een model in de Foundry-resource van je project. Je code gebruikt de *naam*, die iemand heeft gekozen, niet de eigen naam van het model |
| **verbinding** | een koppeling in je project naar iets externs, bijvoorbeeld een model dat al is geïmplementeerd in een andere Foundry-resource, in een Azure OpenAI-resource of achter een gateway. Het project bewaart het adres en de aanmeldgegevens, zodat je code niet |
| **bereik** | wie een verbinding kan gebruiken: slechts één project (*projectbereik*), of elk project in dezelfde resource (*resourcebereik*) |
| **backend** | de service die het model achter een naam daadwerkelijk uitvoert |
| **gateway** | een service vóór een of meer backends die deze één adres geeft. Azure API Management is een voorbeeld |
| **alias** | een naam die een gateway geeft aan een model waarnaar deze verkeer doorstuurt. Achter een alias bepaalt de gateway welke backend antwoordt |
| **beheerde identiteit** | een identiteit die Azure aan je project geeft, zodat het andere Azure-services kan aanroepen zonder wachtwoord of sleutel |
| **alleen-lezen** | leest informatie en wijzigt niets |

Deze extra behandelt twee paden naast elkaar:

| | Native implementatie | Projectverbinding |
|---|---|---|
| Wat het is | een model dat is geïmplementeerd in de Foundry-resource van je project | een koppeling naar een model dat al ergens anders is geïmplementeerd |
| Wat je instelt in `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. Voor een gateway is `<model-name>` de alias die voor de verbinding is geselecteerd |
| `01_first_response.py` | zoekt de implementatie op (alleen-lezen), toont het model, de versie en het implementatietype en stelt daarna één vraag | toont een melding, slaat het opzoeken over en stelt toch de vraag. Als de service het verzoek weigert, stopt het script met dat antwoord |
| `03_prompt_agent.py` en `04_agent_framework.py` | slaat de naam op in de agent en leest deze terug: 'gebruikt de modelimplementatie '...'' | slaat de verwijzing op en leest deze terug: 'gebruikt de projectverbinding '...'' (model '...')" |
| Wie de volledige levenscyclus van het model beheert | de eigenaar van je Foundry-resource | de eigenaar van de bestemming, mogelijk een andere persoon of een ander team |
| Wat er kan veranderen zonder dat jij iets doet | quota en de datum waarop het model wordt uitgefaseerd | die twee, plus een vernieuwde sleutel, ingetrokken toestemming, een verwijderde implementatie of een alias die nu naar een ander model verwijst |

Learn noemt het tweede pad een *verbonden model* (voorheen stond er *door een beheerder verbonden model*). Er bestaan ook andere soorten verbindingen, bijvoorbeeld met een zoekservice, maar die hebben niets met deze handleiding te maken.

## Deel A: Handleiding voor docenten

Lees dit deel voordat je een klas vertelt een verbinding te gebruiken. Als je alleen het native pad wilt gebruiken, ga dan naar deel B.

### A1. Begin met de native implementatie

Gebruik een native implementatie, tenzij je daar een reden voor hebt. Een verbinding is het extra werk waard wanneer het model dat je nodig hebt *al* ergens anders is geïmplementeerd, bijvoorbeeld in een Azure OpenAI-resource die je organisatie al beheert, of achter een gateway die je organisatie beheert. Een native implementatie is eenvoudiger en je beheert de volledige levenscyclus ervan.

### A2. De verbinding maken (Alleen voor docenten)

**Een cursistenscript mag nooit een verbinding maken of wijzigen**, en een lesnotebook mag nooit gedeelde infrastructuur configureren. Verbindingen zijn de verantwoordelijkheid van de mensen die het project en de bestemming beheren. Maak er een in de Foundry-portal (menunamen veranderen; raadpleeg de Learn-pagina in de verwijzingen als die van jou afwijken):

1. Meld je aan bij <https://ai.azure.com> en zorg dat de schakelaar **New Foundry** aanstaat.
2. Open je project en kies **Verbindingen**. (**Modellen > Verbindingen** toont de modelverbindingen.)
3. Kies **Verbinding toevoegen**, en vervolgens **Model**.
4. Kies de bron. Voor een klas zijn **Microsoft Foundry**, **Azure OpenAI** en **AI Gateway** de bronnen die in deze handleiding worden behandeld. De bron **OpenAI** — (een OpenAI-compatibel adres plus een sleutel—) en de bron **Serverless Model (preview)** zijn hier geen standaardkeuzes.
5. Kies het **minimale bereik**. Gebruik *projectbereik*, zodat alleen het project van de klas de verbinding kan gebruiken. Een verbinding met *resourcebereik* is beschikbaar voor elk project in die resource, mogelijk ook voor andere klassen.
6. Selecteer **alleen de modellen of aliassen die de klas nodig heeft.** Learn vraagt om 'ten minste één model of alias dat het protocol en de tools van je agent ondersteunt'. Voor deze extra betekent dat het Responses-protocol en het aanroepen van (functies) .
7. Geef de beheerde identiteit van je project toegang tot de bestemming. Vraag de eigenaar van de bestemming om de **rol met de minste bevoegdheden waarmee alleen het model kan worden aangeroepen**, nooit Owner of Contributor. De Learn-pagina noemt voor deze stap geen rol, dus deze handleiding doet dat ook niet.

Geef waar mogelijk de voorkeur aan Microsoft Entra ID (de beheerde identiteit van het project) in plaats van een sleutel. Met een sleutel worden de rolcontroles omzeild en heb je nog een geheim dat je moet beschermen. Als de verbinding een sleutel bevat, laat die dan staan waar die is: kopieer deze niet naar een script, notebook, `.env` bestand of deze repository.

### A3. Bepalen of je de verbinding accepteert

Controleer elke rij. Als een controle niet slaagt, **wijs de verbinding dan af**.

| Controle | Wijs de verbinding af wanneer | Zo kom je daarachter |
|---|---|---|
| Bereik | het ruimer is dan nodig voor de klas (een verbinding met resourcebereik die andere projecten in de resource kunnen gebruiken), of als de verbinding zich in een ander project bevindt dan dat van de cursisten | de portal toont het bereik. Open de verbinding vanuit het project van de cursisten |
| Doel | het project de bestemming niet kan bereiken, of de eigenaar van de bestemming de beheerde identiteit geen toegang heeft gegeven | de testprompt in A4 mislukt met een aanmeld-, machtigings- of niet-gevonden-antwoord. Probeer het niet 'op te lossen' met een sleutel die je niet hebt gekregen |
| Protocol | het geselecteerde model of de alias het **Responses** protocol dat de practica gebruiken niet ondersteunt, of geen toolaanroepen ondersteunt | De eigen controle van Learn: stuur een eenvoudige prompt en test daarna toolaanroepen (A4). Voor een gateway eindigt de basis-URL op `/openai/v1`, zonder implementatienaam in het pad en zonder `api-version` |
| Backend | je de echte modelnaam, versie en regio erachter niet kunt achterhalen, of de eigenaar niet garandeert dat deze ten minste zes maanden na de les beschikbaar blijft | vraag de eigenaar van de bestemming er schriftelijk naar. Een alias of een sleutel die wordt vernieuwd, kan veranderen welk model antwoordt zonder dat er iets in je project verandert |
| Routering | de gateway kiest de backend voor je (ondoorzichtige routering) of schakelt bij een storing over op een ander model | vraag naar de routeringsregels. Als een backend die je niet kunt controleren mogelijk is, wijs de verbinding dan af |
| Beoordelaar | een **modelgebaseerde beoordelaar** (een model dat de antwoorden van een ander model beoordeelt) die je aan de evaluatieoefening toevoegt, wordt zelf bereikt via een verbinding die niet aan deze controles voldoet | de score van deze extra zelf wordt met gewone Python berekend (een exacte overeenkomst) en er is geen beoordelaar voor nodig. Als je er een toevoegt, moet deze net zo lang beschikbaar blijven als het model dat hij beoordeelt: zes maanden |
| Functies | een practicumstap vereist agentgeheugen, guardrails, Foundry IQ, agentoptimalisatie, synthetische gegevensgeneratie, realtime audio of een vision-beslissingsmodel | Learn vermeldt dat deze functies niet worden ondersteund met verbonden modellen. Neem ze niet op in de les |

> **Een geslaagde verbinding betekent niet automatisch dat het model is goedgekeurd.** Een verbinding toont aan dat je project iets kan bereiken. Je weet daardoor niet welk model antwoordt, of dat model over zes maanden nog bestaat, wie ervoor betaalt of welk quotum van toepassing is. In deze handleiding is niet gecontroleerd hoe het gebruik van een verbonden model wordt gefactureerd; vraag dit dus aan de eigenaar van de bestemming.

### A4. Test afzonderlijk één prompt en daarna de tool

Stel de twee omgevingsvariabelen in zoals beschreven in [README.md](README.md), stap 3, maar gebruik de verbindingsverwijzing als model:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Bekijk de uitvoer in twee afzonderlijke delen:

1. **Eén prompt.** De regel `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` toont dat de agent je verwijzing heeft opgeslagen en het project deze heeft teruggegeven. De volgende regels tonen de vraag met label, bijvoorbeeld `The agent answered 'setup', which counts as: setup`. Dat is één prompt die via de verbinding is beantwoord.
2. **Het toolcontract.** De regels `Tool call: lookup_lesson(...)` en `The answer contains the lesson path the tool returned: yes` tonen dat het model de functie heeft opgevraagd, je code de argumenten heeft gecontroleerd en uitgevoerd, en het model het resultaat heeft gebruikt. Een model kan een gewone prompt beantwoorden en toch mislukken bij toolaanroepen; daarom is dit een afzonderlijke controle.

Als een van beide onderdelen mislukt, is de verbinding nog niet klaar voor de klas. Het script verstuurt ongeveer drie modelverzoeken. Learn raadt voor dezelfde twee controles ook de Agent Playground in de portal aan.

### A5. Stop als er iets misgaat

De scripts tonen één korte melding en stoppen. De melding eindigt met 'Er is geen ander model, andere verbinding of ander eindpunt geprobeerd.' Doe hetzelfde: herstel de verbinding of kies een ander goedgekeurd pad en laat het de cursisten weten. Doe nooit het volgende:

* een script naar het adres van de backend zelf laten verwijzen, want daarmee omzeil je de gateway en alles wat deze afdwingt;
* een sleutel van de bestemming kopiëren naar een script, notebook of omgevingsvariabele;
* het aanmeldtoken van een cursist doorgeven aan een verbonden model of gateway (Learn waarschuwt hiervoor bij tools die namens een gebruiker handelen; geen van de scripts hier doet dat);
* code stilzwijgend een ander model laten proberen als er een mislukt.

Er is niet gecontroleerd wat de echte service retourneert voor een verwijderde of onbereikbare verbinding. De scripts geven voor 400, 401, 403, 404 en 429 een specifieke tip, en voor elke andere HTTP-status de melding 'De service antwoordde met HTTP ...' gevolgd door dezelfde afsluitende zin.

### A6. Gateways en Bring-Your-Own-Model: alleen uitbreidingen voor docenten

Een gateway of **je eigen model meenemen** (een model gebruiken dat door iemand anders wordt gehost), maakt geen deel uit van het cursistenpad. Als je er een toevoegt:

* **Controleer elke backend** die de gateway mogelijk gebruikt: het model, de versie en de regio, of deze het Responses-protocol ondersteunt en of toolaanroepen mogelijk zijn. Wijs ondoorzichtige routering, automatische terugval en elke alias die je niet aan een benoemde backend kunt koppelen af.
* Gebruik het volledige runtime-adres van de gateway, nooit dat van de backend. Voor Responses adviseert Learn een basis-URL die eindigt op `/openai/v1`, zonder de implementatienaam in het pad en zonder `api-version`.
* Houd **Serverless Model** -verbindingen, die in preview zijn, buiten de les, tenzij je team met dat risico heeft ingestemd.
* Bouw geen practicumstappen op basis van functies die niet door verbonden modellen worden ondersteund (zie de laatste rij van A3).

### A7. Wat je moet noteren

Houd een korte registratie bij **buiten de repository**: met de datum, de naam van het project (niet het eindpunt), de naam, bron en het bereik van de verbinding, de eigenaar van de bestemming, het backendmodel, de versie en de regio *zoals opgegeven door de eigenaar*, de uitfaseringsdatum, het geteste protocol, de uitvoer van `03_prompt_agent.py`, en wat je niet hebt gecontroleerd. Noteer nooit sleutels, tokens, eindpunten, tenant- of abonnements-ID's of echte berichten van cursisten.

## Deel B: Oefening voor cursisten (Alleen-lezen)

In deze oefening inventariseer je wat er in je project staat en bepaal je welke modellen *native zijn* en welke via een *verbinding*. Je hebt de configuratie uit [README.md](README.md), stappen 1 tot en met 3 (de pakketten, de aanmelding en de omgevingsvariabelen)nodig. Dit script leest alleen `FOUNDRY_PROJECT_ENDPOINT`, dus het werkt ook voordat je een implementatie hebt gekozen.

### B1. Het script opslaan

Sla dit op als `list_models.py` in deze map, naast `foundry_common.py`:

```python
from itertools import islice

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from foundry_common import ENDPOINT_VARIABLE, explain_failure, printable, require_env

MAX_ROWS = 25  # a project can hold many entries; this keeps the output short


def show(cells) -> str:
    return " | ".join(printable("not reported" if cell in (None, "") else cell, 60) for cell in cells)


def deployment_cells(item):
    return (
        item.name,
        getattr(item, "model_name", None),
        getattr(item, "model_version", None),
        getattr(getattr(item, "sku", None), "name", None),
        getattr(item, "connection_name", None) or "none (native)",
    )


def connection_cells(item):
    # Only the name and the type. Never print the address, the credentials or the metadata.
    return (item.name, getattr(item.type, "value", item.type))


with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=require_env(ENDPOINT_VARIABLE), credential=credential) as project,
):
    for title, listing, cells in (
        ("Deployments (name | model | version | deployment type | connection)", project.deployments.list, deployment_cells),
        ("Connections (name | type)", project.connections.list, connection_cells),
    ):
        print(title)
        try:
            rows = list(islice(listing(), MAX_ROWS + 1))
            for item in rows[:MAX_ROWS]:
                print("  " + show(cells(item)))
            if len(rows) > MAX_ROWS:
                print(f"  ... only the first {MAX_ROWS} are shown")
        except Exception as error:
            print("  could not list: " + explain_failure(error))
```

Wat het script doet, in gewone woorden: het meldt zich aan met `DefaultAzureCredential` (je `az login` sessie), opent je project en doet twee **lees** verzoeken, één voor implementaties en één voor verbindingen. Elke lijst staat in een eigen `try`, zodat je de andere nog steeds ziet als je geen toegang hebt tot een van de lijsten. Het toont de namen en typen van de verbindingen en *niets anders daarover*: het adres, de referenties en de metadata van een verbinding kunnen geheimen bevatten, en het script vraagt de service nooit om referenties.

We hebben dit script eenmaal uitgevoerd tegen een echt project. Het deed twee `GET` verzoeken en toonde beide lijsten. De offline tests voeren het ook uit tegen een nepservice en controleren dat het alleen `GET` verzoeken doet en nooit een geheim toont.

### B2. Uitvoeren

```powershell
python list_models.py
```

De onderstaande uitvoer is afkomstig van de offline nepservice in `tests/`. De namen zijn voor de test verzonnen en zijn niet afkomstig uit een echt project. Bij onze live-uitvoering had de echte lijst dezelfde kolommen: één native implementatie met het model, de versie en het `GlobalStandard` type, en een lege lijst met verbindingen.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. De uitvoer lezen

* **naam** is wat je code invult bij `FOUNDRY_MODEL_DEPLOYMENT` voor een native implementatie.
* **model** en **versie** geven aan wat je project zegt dat achter die naam zit. `not reported` betekent dat het project dit niet heeft vermeld, wat niet hetzelfde is als 'niets'.
* **implementatietype** geeft aan hoe de implementatie wordt gehost en gefactureerd. `Standard` en `GlobalStandard` zijn voorbeelden.
* **verbinding** is `none (native)` voor een native implementatie. Een naam betekent dat de implementatie via die verbinding beschikbaar is.
* **Verbindingen** tonen alleen een naam en een type. De lijst laat niet zien welke modellen een verbinding beschikbaar stelt. Vraag het aan je docent of open **Models > Connections** in de portal.

Twee resultaten zijn geldig en geen fouten:

* `could not list: Sign-in or permission problem ...` betekent dat je rol die lijst mogelijk niet mag lezen. Schrijf 'niet toegestaan' in de onderstaande tabel en ga verder. (Beide lijsten werkten tijdens onze live-uitvoering, maar het account had uitgebreidere rollen dan Foundry User. Daarom is NIET GEVERIFIEERD welke rollen implementaties of verbindingen mogen weergeven.)
* Een lege lijst met verbindingen betekent dat je project geen verbindingen heeft.

Elke servicefout die deze scripts toelichten, eindigt met de zin `No other model, connection or endpoint was tried.` Sommige van die berichten vermelden `FOUNDRY_MODEL_DEPLOYMENT`, wat dit script niet gebruikt. Negeer dat deel hier.

### B4. Vul de tabel in en beantwoord de vragen

Kopieer deze tabel en vul één rij in voor elke implementatie die je hebt gezien:

| Naam | Native of verbonden? | Wat ik zou invullen bij `FOUNDRY_MODEL_DEPLOYMENT` | Wie is eigenaar van het model? |
|---|---|---|---|
| | | | |

Beantwoord daarna in je eigen woorden:

1. Welke implementaties zijn native, en hoe kun je dat zien?
2. Vermeldt een implementatie een verbinding? Wat zegt dat je over waar het model wordt uitgevoerd?
3. Welke exacte tekenreeks zou je voor elk van de twee paden instellen in `FOUNDRY_MODEL_DEPLOYMENT`, en waar zou je elk deel vandaan halen?
4. Wie is eigenaar van het model achter een verbinding? Noem twee dingen die die eigenaar kan doen zonder dat jij dat aan jouw kant merkt.

### B5. Voorspel, voer niet uit

Je stelt `FOUNDRY_MODEL_DEPLOYMENT` in op een verbindingsreferentie en voert vervolgens uit `01_first_response.py`. Wat toont het script *voordat* het de prompt verstuurt? Welk verzoek **niet** versturen? Noteer je voorspelling en controleer die vervolgens aan de hand van het antwoordmodel.

### Antwoordmodel voor docenten

| Vraag | Antwoord |
|---|---|
| B4.1 | De rijen waarbij in de kolom voor de verbinding staat `none (native)` |
| B4.2 | Een genoemde verbinding betekent dat de implementatie via die verbinding beschikbaar is, dus het model wordt uitgevoerd op de bestemming en niet in jouw resource. Een leeg resultaat bewijst niets: we hebben niet geverifieerd of de service verbonden modellen op deze manier vermeldt |
| B4.3 | Native: `<your-deployment-name>`. Verbinding: `<connection-name>/<model-name>`. De modelnaam of de alias van de gateway krijg je van de docent of via **Models > Connections** in de portal, omdat de lijst dit niet toont |
| B4.4 | De eigenaar van de bestemming. Die kan de implementatie verwijderen, een sleutel rouleren, de toegang van het project intrekken, een alias naar een ander model laten verwijzen of het model buiten gebruik stellen. Een geweigerd verzoek verschijnt als fout, maar een alias die stilzwijgend naar een ander model verwijst niet. Daarom vraagt A3 om de backend schriftelijk vast te leggen |
| B5 | Het toont de melding "`FOUNDRY_MODEL_DEPLOYMENT` looks like a project connection ('<connection-name>/<model-name>')", geen implementatienaam, dus dit script zoekt deze niet op ...". Het verstuurt **geen** opzoekverzoek voor een implementatie. Vervolgens verstuurt het de prompt met de referentie als model. Als de service deze weigert, toont het script de toegelichte foutmelding en stopt het. Het meldt dat er geen ander model, andere verbinding of ander endpoint is geprobeerd. Tijdens onze live-uitvoering werd een verzonnen referentie geweigerd met HTTP 400 (connection not found), waaruit blijkt dat de service het deel vóór de slash leest als een verbindingsnaam. Een echte verbinding is niet getest |

## Wat deze handleiding niet heeft geverifieerd

| Niet geverifieerd | Waarom dit belangrijk is |
|---|---|
| Dat de Responses-route op het projectendpoint een echte `<connection-name>/<model-name>` accepteert wanneer je deze rechtstreeks aanroept (`01_first_response.py`) | ons project had geen verbinding. Een verzonnen referentie werd gelezen als een verbindingsnaam en geweigerd (HTTP 400), zowel op deze rechtstreekse route als bij het aanroepen van een agent (`03_prompt_agent.py`). `03_prompt_agent.py` en `04_agent_framework.py` de referentie in een agent opslaan, wat het gedocumenteerde gebruik is |
| Dat een implementatie die via een verbinding beschikbaar is, de naam van die verbinding in de lijst vermeldt | de SDK heeft een `connection_name` veld, maar de echte lijst die we zagen bevatte geen verbonden implementatie |
| De echte statuscode voor een verwijderde of onbereikbare verbinding | een verzonnen verbinding gaf HTTP 400. Voor een echte verbinding die is verwijderd of niet bereikbaar is, handelen de scripts dit veilig af, maar de exacte melding kan verschillen |
| Welke rollen implementaties en verbindingen mogen weergeven | Deel B kan `could not list` |
| Hoe gebruik van een verbonden model wordt gefactureerd en welk quotum van toepassing is | vraag het de eigenaar van de bestemming |
| Welke rol de bestemming moet toekennen aan de beheerde identiteit van het project | de Learn-pagina noemt er geen |

## Referenties

* [Verbonden modellen voor agents (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Op rollen gebaseerde toegangscontrole voor Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Schema voor buitengebruikstelling van modellen (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Welke SDK en welk endpoint je moet gebruiken (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Terug naar de README van de extra](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->