# Modellanslutningar: en inbyggd distribution eller en anslutning till en annan modell?

> **Livevaliderat mot ett Foundry-projekt med en GlobalStandard gpt-5.4-mini-distribution, 2026-12-11**, endast för del B: listningsskriptet kördes på riktigt en gång. **Inte livevaliderat:** Del A (instruktörsguiden och portalstegen), en riktig projektanslutning och Foundry User som enda roll. Se [README.md](README.md) för hela tillägget och slutet av den här guiden för det som inte har verifierats.

Välkommen! Varje labb i den här mappen skickar text till en **modell** som körs i molnet. Koden anger aldrig ”använd den här modellfilen”. Den anger något som finns i ditt Foundry-projekt, och projektet sköter resten. Den här guiden förklarar de två typerna av namn som du kan använda och hjälper dig att avgöra vilket som är säkert för en kurs.

Den har två delar:

* **Del A** är för *instruktören*: personen som förbereder Foundry-projektet och avgör vilka modeller kursen får använda.
* **Del B** är för *kursdeltagaren*: en kort, **skrivskyddad** övning. Den visar vad projektet innehåller, så att du kan skilja de två typerna av namn åt. Den ändrar ingenting.

Du kan läsa del B utan att göra del A, och du behöver inte köra något skript för att lära dig av den här sidan.

## Två sätt för en modell att nå din kod

Några ord som används i den här guiden:

| Ord | Vad det betyder här |
|---|---|
| **distribution** | en namngiven, färdig modellkopia i Foundry-resursen för projektet. Koden använder distributionens *namn*, som någon har valt, inte modellens eget namn |
| **anslutning** | en länk som lagras i projektet till något externt, till exempel en modell som redan har distribuerats i en annan Foundry-resurs, i en Azure OpenAI-resurs eller bakom en gateway. Projektet lagrar adressen och inloggningsuppgifterna, så att koden inte |
| **omfattning** | vem som får använda en anslutning: endast ett projekt (*projektomfattning*), eller alla projekt i samma resurs (*resursomfattning*) |
| **backend** | tjänsten som faktiskt kör modellen bakom ett namn |
| **gateway** | en tjänst framför en eller flera backends som ger dem en gemensam adress. Azure API Management är ett exempel |
| **alias** | ett namn som en gateway ger en modell som den dirigerar trafik till. Bakom ett alias avgör gatewayen vilken backend som svarar |
| **hanterad identitet** | en identitet som Azure tilldelar projektet, så att det kan anropa andra Azure-tjänster utan lösenord eller nyckel |
| **skrivskyddad** | läser information och ändrar ingenting |

Det här tillägget lär ut två vägar sida vid sida:

| | Inbyggd distribution | Projektanslutning |
|---|---|---|
| Vad det är | en modell som distribuerats i Foundry-resursen för projektet | en länk till en modell som redan har distribuerats någon annanstans |
| Vad du anger i `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. För en gateway är `<model-name>` det alias som valdes för anslutningen |
| `01_first_response.py` | slår upp distributionen (skrivskyddat), skriver ut modell, version och distributionstyp och ställer sedan en fråga | skriver ut en notering, hoppar över uppslagningen och ställer ändå frågan. Om tjänsten avvisar den avslutas skriptet med det svaret |
| `03_prompt_agent.py` och `04_agent_framework.py` | lagra namnet i agenten och läsa tillbaka det: ”använder modelldistributionen ’...’” | lagra referensen och läsa tillbaka den: ”använder projektanslutningen ’...’” (modellen ’...’)" |
| Vem som ansvarar för modellens hela livscykel | ägaren till din Foundry-resurs | ägaren till målet, som kan vara en annan person eller ett annat team |
| Vad som kan ändras utan att du gör något | kvoten och modellens avvecklingsdatum | dessa två samt en roterad nyckel, en indragen behörighet, en borttagen distribution eller ett alias som nu pekar på en annan modell |

Learn kallar den andra vägen för en *ansluten modell* (tidigare kallades den *administratörsansluten modell*). Det finns andra typer av anslutningar, till exempel en anslutning till en söktjänst, men de har inget med den här guiden att göra.

## Del A: Instruktörsguide

Läs den här delen innan du ber kursdeltagarna att använda en anslutning. Om du bara vill använda den inbyggda vägen kan du hoppa till del B.

### A1. Börja med den inbyggda distributionen

Använd en inbyggd distribution om du inte har skäl att låta bli. En anslutning är värd det extra arbetet när modellen du behöver redan är *redan* distribuerad någon annanstans, till exempel i en Azure OpenAI-resurs som organisationen redan använder eller bakom en gateway som organisationen kontrollerar. En inbyggd distribution är enklare, och du styr hela dess livscykel.

### A2. Skapa anslutningen (Endast för instruktörer)

**Ett kursdeltagarskript får aldrig skapa eller ändra en anslutning**, och en kursanteckningsbok får aldrig konfigurera delad infrastruktur. Anslutningar hanteras av personerna som ansvarar för projektet och målet. Skapa en i Foundry-portalen (menynamn ändras, så följ Learn-sidan i referenserna om dina menyer ser annorlunda ut):

1. Logga in på <https://ai.azure.com> och kontrollera att växlingsknappen **New Foundry** är på.
2. Öppna projektet och välj **Anslutningar**. (**Modeller > Anslutningar** visar modellanslutningarna.)
3. Välj **Lägg till anslutning**, och sedan **Modell**.
4. Välj källa. För en kurs omfattar den här guiden **Microsoft Foundry**, **Azure OpenAI** och **AI Gateway** . Källan **OpenAI** (en (OpenAI-kompatibel adress plus en nyckel) ) och källan **Serverless Model ((förhandsversion))** är inte standardval här.
5. Välj den **minsta omfattningen**. Använd *projektomfattning*, så att endast kursens projekt kan använda anslutningen. En anslutning med *resursomfattning* är tillgänglig för alla projekt i resursen, vilket kan omfatta andra kurser.
6. Välj **endast de modeller eller alias som kursen behöver.** Learn kräver ”minst en modell eller ett alias som stöder agentens protokoll och verktyg”. I det här tillägget innebär det Responses-protokollet och verktygs (funktions) anrop.
7. Ge projektets hanterade identitet åtkomst till målet. Be målets ägare om rollen med **minsta möjliga behörighet, som endast tillåter anrop till modellen**, aldrig Owner eller Contributor. Learn-sidan anger inte någon roll för det här steget, så det gör inte den här guiden heller.

Om du kan välja föredrar du Microsoft Entra ID (projektets hanterade identitet) framför en nyckel. En nyckel kringgår rollkontrollerna och är ytterligare en hemlighet att skydda. Om anslutningen innehåller en nyckel ska du låta den vara där den är: kopiera den inte till ett skript, en anteckningsbok, en `.env` fil eller det här kodförrådet.

### A3. Avgör om du ska godkänna den

Kontrollera varje rad. Om en enda kontroll misslyckas ska du **avvisa anslutningen**.

| Kontroll | Avvisa den när | Så tar du reda på det |
|---|---|---|
| Omfattning | den är större än vad kursen behöver (en anslutning med resursomfattning som andra projekt i resursen kan använda), eller om den finns i ett annat projekt än kursdeltagarnas projekt | portalen visar omfattningen. Öppna anslutningen från kursdeltagarnas projekt |
| Mål | projektet kan inte nå målet, eller målets ägare har inte gett den hanterade identiteten åtkomst | testfrågan i A4 misslyckas med ett inloggnings-, behörighets- eller ”hittades inte”-svar. Försök inte ”åtgärda” det med en nyckel som du inte fått |
| Protokoll | den valda modellen eller aliaset stöder inte **Responses** protokollet som labbarna använder, eller inte stöder verktygsanrop | Learns egen kontroll: skicka en enkel fråga och testa sedan verktygsanrop (A4). För en gateway slutar bas-URL:en med `/openai/v1`, utan distributionsnamn i sökvägen och utan `api-version` |
| Backend | du kan inte ange den faktiska modellen, versionen och regionen bakom den, eller så kommer dess ägare inte att se till att den är tillgänglig i minst sex månader efter kursen | fråga målets ägare skriftligen. Ett alias eller en nyckel som roteras kan ändra vad som svarar utan att något ändras i projektet |
| Dirigering | gatewayen väljer backend åt dig (opak dirigering) eller växlar till en annan modell när en modell inte fungerar | be om dirigeringsreglerna. Om någon backend som du inte kan verifiera är möjlig ska du avvisa anslutningen |
| Utvärderare | en **modellbaserad utvärderare** (en modell som poängsätter en annan modells svar) som du lägger till i utvärderingsövningen nås själv via en anslutning som inte klarar de här kontrollerna | poängsättningen i det här tillägget görs med vanlig Python (en exakt matchning) och behöver ingen utvärderare. Om du lägger till en måste den vara tillgänglig under samma sex månader som modellen den utvärderar |
| Funktioner | ett labbsteg kräver agentminne, skyddsräcken, Foundry IQ, agentoptimering, syntetisk datagenerering, realtidsljud eller en visuell beslutsmodell | Learn anger att dessa inte stöds med anslutna modeller. Ta inte med dem i kursen |

> **En fungerande anslutning innebär inte i sig att modellen är godkänd.** En anslutning visar att projektet kan nå något. Den talar inte om vilken modell som svarar, om den modellen fortfarande finns om sex månader, vem som betalar för den eller vilken kvot som gäller. Den här guiden har inte verifierat hur en ansluten modell faktureras, så fråga målets ägare.

### A4. Testa en fråga och sedan verktyget separat

Ange de två miljövariablerna enligt [README.md](README.md), steg 3, men använd anslutningsreferensen som modell:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Titta på utdata i två separata delar:

1. **En fråga.** Raden `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` visar att agenten lagrade referensen och att projektet skickade tillbaka den. De följande raderna visar den märkta frågan, till exempel `The agent answered 'setup', which counts as: setup`. Det är en fråga som besvarats via anslutningen.
2. **Verktygskontraktet.** Raderna `Tool call: lookup_lesson(...)` och `The answer contains the lesson path the tool returned: yes` visar att modellen begärde funktionen, att koden kontrollerade argumenten och körde den och att modellen använde resultatet. En modell kan besvara en vanlig fråga men ändå misslyckas med verktygsanrop, så det här är en separat kontroll.

Om någon av delarna misslyckas är anslutningen inte redo för kursen. Skriptet skickar ungefär tre modellförfrågningar. Learn föreslår också Agent Playground i portalen för samma två kontroller.

### A5. Avbryt när något inte fungerar

Skripten skriver ut ett kort meddelande och avslutas. Meddelandet slutar med ”Ingen annan modell, anslutning eller slutpunkt har testats.” Du bör göra likadant: åtgärda anslutningen eller välj en annan godkänd väg och informera kursdeltagarna. Gör aldrig följande:

* rikta ett skript mot backendens egen adress, eftersom det kringgår gatewayen och allt den upprätthåller;
* kopiera en nyckel från målet till ett skript, en anteckningsbok eller en miljövariabel;
* vidarebefordra en kursdeltagares egen inloggningstoken till en ansluten modell eller gateway (Learn varnar för detta när det gäller verktyg som agerar på en användares vägnar, och inget av skripten här gör det);
* låta koden tyst prova en annan modell när en modell inte fungerar.

Det har inte kontrollerats vad den riktiga tjänsten returnerar för en borttagen eller oåtkomlig anslutning. Skripten ger en specifik vägledning för svaren 400, 401, 403, 404 och 429, och för alla andra HTTP-statusar meddelandet ”Tjänsten svarade med HTTP ...” följt av samma avslutande mening.

### A6. Gateways och egna modeller: endast instruktörstillägg

En gateway eller **ta med en egen modell** (använda en modell som någon annan är värd för), ingår inte i kursdeltagarnas väg. Om du lägger till en sådan:

* **Verifiera varje backend** som gatewayen kan använda: modell, version och region, om den stöder Responses-protokollet och om den stöder verktygsanrop. Avvisa opak dirigering, automatisk reservväxling och alla alias som du inte kan koppla till en namngiven backend.
* Använd gatewayens fullständiga körningsadress, aldrig backendens. För Responses säger Learn att du ska använda en bas-URL som slutar med `/openai/v1`, utan distributionsnamnet i sökvägen och utan `api-version`.
* Låt **Serverless Model** -anslutningar, som är i förhandsversion, vara utanför kursen om inte teamet har godkänt den risken.
* Bygg inte labbsteg på funktioner som anslutna modeller inte stöder (se den sista raden i A3).

### A7. Vad du ska dokumentera

För en kort dokumentation **utanför kodförrådet**: datumet, projektets namn (inte dess slutpunkt), anslutningens namn, källa och omfattning, målets ägare, backendmodell, version och region *så som ägaren uppger dem*, avvecklingsdatumet, protokollet du testade, resultatet av `03_prompt_agent.py`och vad du inte kontrollerade. Dokumentera aldrig nycklar, token, slutpunkter, klient- eller prenumerations-ID:n eller kursdeltagarnas riktiga meddelanden.

## Del B: Kursdeltagarövning (Skrivskyddad)

I den här övningen tar du reda på vad projektet innehåller och räknar ut vilka modeller som är *inbyggda* och vilka som nås via en *anslutning*. Du behöver konfigurationen från [README.md](README.md), steg 1 till 3 (paketen, inloggningen och miljövariablerna). Det här skriptet läser endast `FOUNDRY_PROJECT_ENDPOINT`, så det fungerar även innan du har valt en distribution.

### B1. Spara skriptet

Spara detta som `list_models.py` i den här mappen, bredvid `foundry_common.py`:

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

Vad skriptet gör, beskrivet med ord: det loggar in med `DefaultAzureCredential` (din `az login` session), öppnar projektet och gör två **läs** begäranden, en för distributioner och en för anslutningar. Varje lista finns i sin egen `try`, så om åtkomst nekas till en lista kan du ändå se den andra. Det skriver ut anslutningarnas namn och typer och *inget annat om dem*: en anslutnings adress, autentiseringsuppgifter och metadata kan innehålla hemligheter, och skriptet frågar aldrig tjänsten efter autentiseringsuppgifter.

Vi körde det här skriptet en gång mot ett verkligt projekt. Det skickade två `GET` begäranden och skrev ut båda listorna. Offline-testerna kör det också mot en falsk tjänst och kontrollerar att det bara skickar `GET` begäranden och aldrig skriver ut någon hemlighet.

### B2. Kör det

```powershell
python list_models.py
```

Utdata nedan kommer från den falska offline-tjänsten i `tests/`. Namnen är påhittade för testet och kommer inte från ett verkligt projekt. I vår körning mot en aktiv tjänst hade den verkliga listan samma kolumner: en inbyggd distribution med dess modell, version och `GlobalStandard` typ samt en tom anslutningslista.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Läs utdata

* **namn** är det som din kod anger i `FOUNDRY_MODEL_DEPLOYMENT` för en inbyggd distribution.
* **modell** och **version** är det som projektet anger finns bakom det namnet. `not reported` betyder att projektet inte angav något, vilket inte är samma sak som ”ingenting”.
* **distributionstyp** anger hur distributionen hanteras och faktureras. `Standard` och `GlobalStandard` är exempel.
* **anslutning** är `none (native)` för en inbyggd distribution. Ett namn betyder att distributionen går via den anslutningen.
* **Anslutningar** visar bara ett namn och en typ. Listan visar inte vilka modeller en anslutning exponerar. Fråga din lärare eller öppna **Modeller > Anslutningar** i portalen.

Två resultat är giltiga och inte misstag:

* `could not list: Sign-in or permission problem ...` betyder att din roll kanske inte får läsa den listan. Skriv ”åtkomst nekad” i tabellen nedan och gå vidare. (Båda listorna fungerade i vår körning mot en aktiv tjänst, men kontot hade bredare roller än Foundry User, så vilka roller som får lista distributioner eller anslutningar är INTE VERIFIERAT.)
* En tom anslutningslista betyder att projektet inte har några anslutningar.

Varje tjänstefel som de här skripten förklarar avslutas med meningen `No other model, connection or endpoint was tried.` En del av de meddelandena nämner `FOUNDRY_MODEL_DEPLOYMENT`, vilket det här skriptet inte använder. Bortse från den delen här.

### B4. Fyll i tabellen och besvara frågorna

Kopiera den här tabellen och fyll i en rad för varje distribution du såg:

| Namn | Inbyggd eller ansluten? | Vad jag skulle ange i `FOUNDRY_MODEL_DEPLOYMENT` | Vem äger modellen? |
|---|---|---|---|
| | | | |

Besvara sedan följande med egna ord:

1. Vilka distributioner är inbyggda, och hur kan du avgöra det?
2. Anger någon distribution ett anslutningsnamn? Vad säger det om var modellen körs?
3. Vilken exakt sträng skulle du ange för var och en av de två sökvägarna i `FOUNDRY_MODEL_DEPLOYMENT`, och varifrån skulle du hämta respektive del?
4. Vem äger modellen bakom en anslutning? Nämn två saker som ägaren skulle kunna göra utan att du märker det från din sida.

### B5. Förutsäg – kör inte

Du anger `FOUNDRY_MODEL_DEPLOYMENT` som en anslutningsreferens och kör sedan `01_first_response.py`. Vad skriver skriptet ut *innan* det skickar prompten? Vilken begäran **skickar det inte** ? Vad händer om tjänsten avvisar referensen? Skriv ned din förutsägelse och kontrollera den sedan mot facit.

### Facit för lärare

| Fråga | Svar |
|---|---|
| B4.1 | De rader där anslutningskolumnen visar `none (native)` |
| B4.2 | Ett angivet anslutningsnamn betyder att distributionen går via den anslutningen, så modellen körs på målet, inte i din resurs. Ett tomt resultat bevisar ingenting: vi har inte verifierat att tjänsten listar anslutna modeller på det här sättet |
| B4.3 | Inbyggd: `<your-deployment-name>`. Anslutning: `<connection-name>/<model-name>`. Modellnamnet, eller gatewayens alias, får du från läraren eller från **Modeller > Anslutningar** i portalen, eftersom listan inte visar det |
| B4.4 | Ägaren till målet. Hen kan ta bort distributionen, byta nyckel, återkalla projektets åtkomst, flytta ett alias till en annan modell eller avveckla modellen. En avvisad begäran visas som ett fel, men ett alias som i tysthet pekar på en annan modell gör det inte. Därför ber A3 om att få backend-informationen skriftligt |
| B5 | Den skriver ut meddelandet ”`FOUNDRY_MODEL_DEPLOYMENT` ser ut som en projektanslutning ('<connection-name>/<model-name>'), inte ett distributionsnamn, så skriptet slår inte upp det ...”. Det skickar **ingen** uppslagning av distributionen. Sedan skickar det prompten med referensen som modell. Om tjänsten avvisar den skriver skriptet ut det förklarade felet och avslutas, och anger att ingen annan modell, anslutning eller slutpunkt testades. I vår körning mot en aktiv tjänst avvisades en påhittad referens med HTTP 400 (anslutningen hittades inte), vilket visar att tjänsten läser delen före snedstrecket som ett anslutningsnamn. En verklig anslutning testades inte |

## Vad den här guiden inte verifierade

| Inte verifierat | Varför det spelar roll |
|---|---|
| Att Responses-rutten på projektets slutpunkt godtar en verklig `<connection-name>/<model-name>` när du anropar den direkt (`01_first_response.py`) | vårt projekt hade ingen anslutning. En påhittad referens lästes som ett anslutningsnamn och avvisades (HTTP 400), både via den här direkta rutten och när en agent anropades (`03_prompt_agent.py`). `03_prompt_agent.py` och `04_agent_framework.py` lagrar referensen i en agent, vilket är den dokumenterade användningen |
| Att en distribution som går via en anslutning anger anslutningens namn i listan | SDK:t har ett `connection_name` fält, men den verkliga listan vi såg innehöll ingen ansluten distribution |
| Den verkliga statuskoden för en borttagen eller oåtkomlig anslutning | en påhittad anslutning gav HTTP 400. Skripten hanterar en verklig anslutning som har tagits bort eller inte går att nå på ett säkert sätt, men den exakta vägledningen kan skilja sig |
| Vilka roller som får lista distributioner och anslutningar | Del B kan visa `could not list` |
| Hur användning av en ansluten modell faktureras och vilken kvot som gäller | fråga målets ägare |
| Vilken roll målet måste bevilja projektets hanterade identitet | Learn-sidan anger ingen |

## Referenser

* [Anslutna modeller för agenter (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Rollbaserad åtkomstkontroll för Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Schema för avveckling av modeller (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Vilket SDK och vilken slutpunkt du ska använda (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Tillbaka till README-filen för extramaterialet](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->