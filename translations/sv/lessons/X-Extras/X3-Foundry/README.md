# Använd Microsoft Foundry i molnet (Valfritt tillägg)

> **Livevaliderat mot ett Foundry-projekt med en GlobalStandard gpt-5.4-mini-distribution, 2026-12-11**, endast med en inbyggd distribution. **Inte livevaliderat:** projektanslutningar, andra modeller, Foundry User som enda roll, HTTP 429-begränsningar, felaktiga verktygsargument och andra system än Windows med Python 3.13 (se [Vad vi testade och inte testade](#what-we-tested-and-what-we-did-not)).
>
> **Det här tillägget kräver en Azure-prenumeration och kan kosta pengar** (se [Kostnad](#cost)). Om du inte har en prenumeration kan du börja med [Foundry Local](../X2-FoundryLocal/README.md), som kör en modell på din egen dator utan konto.

Välkommen! I de flesta delar av kursen körs koden på din egen dator. Det här valfria tillägget visar vad som förändras när modellen körs i **molnet**, i ett **Microsoft Foundry-projekt** som du eller din lärare äger. Du skickar en första förfrågan, lär dig hur modeller ansluts till ett projekt, skapar och anropar en liten **promptagent**, och kör sedan samma 20 märkningsfrågor genom två vägar i **Microsoft Agent Framework**, så att du kan jämföra vägarna med en och samma fasta bedömningsmatris.

Ingen av de andra lektionerna är beroende av den här, så du kan hoppa över den nu och komma tillbaka när du vill.

| Del | Fil | Vad du gör |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Ta reda på vilken modell som ligger bakom distributionsnamnet och skicka sedan en kort, påhittad prompt |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Lär dig de två sätten som en modell kan anslutas till ett projekt på, och ta reda på vad ditt projekt har (skrivskyddad) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Skapa en versionshanterad promptagent med ett namn som bara används tillfälligt, anropa den och ta bort den |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Kör samma frågor och bedömningsmatris genom två Agent Framework-vägar och jämför resultaten |
| 5 (valfritt) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Kör samma frågor med och utan en liten textbaserad **agentfärdighet**, och se när modellen läser in den |

## Det här får du lära dig

* Vad ett Foundry-projekt, en projektändpunkt och en modelldistribution är
* Hur du loggar in med Microsoft Entra ID i stället för en API-nyckel, och vilken roll du behöver
* Hur du skickar en förfrågan till Responses API med Azure AI Projects SDK och kontrollerar vilken modell som faktiskt ligger bakom ett distributionsnamn
* Skillnaden mellan en inbyggd distribution och en projektanslutning till en modell i en annan resurs
* Hur du skapar, anropar och tar bort en versionshanterad promptagent
* Hur en programägd agent skiljer sig från en tjänstehanterad agent, med samma uppgift och samma bedömningsmatris
* Hur du poängsätter svar med en fast bedömningsmatris, anger nämnaren och granskar ett fel manuellt
* Vad en agentfärdighet är, hur den når en modell steg för steg och hur du granskar en färdighet innan du litar på den (valfri del 5)
* Vad en första förfrågan, en agentkörning och en hel lektion kan kosta innan du kör dem

## Vad är Microsoft Foundry?

**Microsoft Foundry** är Microsofts molnplattform för att skapa AI-appar och agenter. Du organiserar arbetet i ett **projekt**. Ett projekt innehåller dina **modelldistributioner**, dina agenter och dina anslutningar till andra resurser. Det har en webbadress som kallas **projektändpunkt**. Din kod loggar in med **Microsoft Entra ID**, inloggningstjänsten som skyddar ditt Azure-konto. Tjänsten avgör vad ditt konto får göra med hjälp av en **roll**.

Här följer några ord som används i det här tillägget:

| Ord | Vad det betyder här |
|---|---|
| Foundry-projekt | en arbetsyta i din Azure-prenumeration som innehåller dina distributioner, agenter och anslutningar |
| projektändpunkt | webbadressen till ditt projekt, i formatet `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Den är inte hemlig, men publicera den inte |
| modelldistribution | en namngiven kopia av en modell som projektet kan anropa. Den som skapar distributionen väljer dess namn, så ett distributionsnamn är ett smeknamn, inte ett bevis på vilken modell det är |
| Responses API | formatet som skripten använder för att skicka en prompt och få ett svar. På en projektändpunkt är det kompatibelt med OpenAI Responses API |
| Microsoft Entra ID | Microsofts inloggningstjänst. Du loggar in en gång med `az login`, och skripten återanvänder den inloggningen. Ingen API-nyckel används |
| roll | en uppsättning behörigheter i Azure. Rollen med minsta möjliga behörighet för det här tillägget är **Foundry User** (se [Vilken roll du behöver](#the-role-you-need-foundry-user)) |
| token | en liten textbit, ungefär ett kort ord eller en del av ett ord. Modeller läser och skriver token, och tjänsten debiterar vanligtvis per token |
| promptagent | en modell, instruktioner och valfria verktyg som sparas i projektet under ett namn och ett versionsnummer |
| verktyg | en vanlig funktion som modellen kan *be* din kod att köra. Här är det en skrivskyddad sökning i en kurslektion |
| Microsoft Agent Framework | Microsofts bibliotek med öppen källkod för att skapa agenter i Python och .NET. Det här tillägget använder Python-paketet |

Foundry har bytt namn med tiden. Äldre sidor och skärmbilder kan visa *Azure AI Foundry* eller *Azure AI Studio*, och även rollerna har bytt namn. Foundry-portalen har en **New Foundry** växlingsknapp. Se till att den är aktiverad, eftersom stegen nedan gäller den nya portalen.

## Foundry Local eller ett värdbaserat Foundry-projekt?

Båda alternativen använder ordet *Foundry*, men det handlar om olika saker. Foundry Local kör en modell på din dator. Ett värdbaserat Foundry-projekt kör den i molnet.

| | Foundry Local ([det andra tillägget](../X2-FoundryLocal/README.md)) | Värdbaserat Foundry-projekt (det här tillägget) |
|---|---|---|
| Var modellen körs | på din egen dator | i molnet, i Azure-regionen för din distribution |
| Vad du behöver | inget konto, ingen nyckel och ingen betalning | en Azure-prenumeration, ett Foundry-projekt, en modelldistribution och en roll |
| Kostnad | ingen för tjänsten. Den använder datorns processor och lagringsutrymme | vanligtvis debiteras du per token, så varje körning kostar något |
| Inloggning | ingen | Microsoft Entra ID (`az login`) |
| Vilken modell | den du väljer och laddar ned | den som ligger bakom distributionsnamnet. Ett namn är inte en identitet, så skript 01 läser tillbaka modellnamnet |
| Vart din text skickas | prompter och svar behandlas på din dator | dina prompter skickas till tjänsten. Använd endast påhittade data eller data som du har samtycke till att använda |
| Vem som ser till att modellen är tillgänglig | du, som en fil på din disk | tjänsten och ägaren av distributionen. Modeller tas ur bruk enligt ett publicerat schema |
| Vad som kan gå fel | en stor nedladdning, en långsam dator | problem med inloggning eller roller, kvotbegränsningar (HTTP 429), en saknad eller avvecklad distribution, en oväntad faktura |
| Passar bra för | att lära sig utan konto | ett gemensamt klassprojekt, agenter som en tjänst lagrar åt dig och övning i de arbetssätt som riktiga projekt kräver |

Om allt det här är nytt för dig kan du börja med [Foundry Local-tillägget](../X2-FoundryLocal/README.md) först. Det är det första steget: det kräver ingen prenumeration och lär ut bedömningsidéerna som återanvänds i det här tillägget.

En värdbaserad modell kan också anropas direkt via adressen till Azure-resursen som innehåller den, utan ett projekt. Det alternativet saknar agenter, utvärderingar och verktyg från Foundry-plattformen, så det används inte i det här tillägget och vi har inte testat det.

## Vem äger vad?

Skript 01 är det enklaste fallet: koden skickar en prompt direkt till en distribution i projektet, och inget sparas förutom svaret (se [Kostnad](#cost)). Skript 03 och 04 lägger till *agenter*, och ordet *agent* kan betyda två olika saker. Läs den här tabellen innan du kör skript 04:

| | Väg 1: programägd (`Agent` + `FoundryChatClient`) | Väg 2: tjänstehanterad (`FoundryAgent`) |
|---|---|---|
| Vad det är | ett `Agent` objekt som finns i Python-processen och anropar distributionen | en klient för en agent som lagras i projektet och är knuten till ett namn och ett versionsnummer |
| Vem som äger instruktionerna och bedömningsmatrisen | ditt skript | den lagrade agentversionen (skript 04 skapar en tillfällig agent utifrån samma text) |
| Vem som deklarerar verktyget | ditt skript | den lagrade agentversionen |
| Vem som kör funktionen | ditt skript | ditt skript. Tjänsten kör aldrig `lookup_lesson`; den ber koden att köra den |
| Vilken modell | distributionen som anges i `FOUNDRY_MODEL_DEPLOYMENT` | modellen (eller anslutningen) som lagras i agentversionen. Agent Framework anger ingen modellinställning för den här vägen |
| Vad som lagras i projektet | svar, som sparas i 30 dagar som standard | agenten och dess versioner samt svar |
| Vad du måste rensa bort | inget som du har skapat manuellt | den tillfälliga agenten. Skripten tar bort den i ett `finally` block |
| Vad du betalar för | modelltoken | modelltoken (en agentkörning debiteras för modellens anrop samt eventuella verktyg; det här tillägget använder inga verktyg på tjänstesidan) |

* **Varje fråga börjar från början** i båda vägarna. Inom en fråga hänvisar uppföljningsförfrågan efter ett verktygsanrop till föregående svar med dess ID: båda vägarna skickar `previous_response_id` för den uppföljningen. Vår livekörning bekräftade att den riktiga tjänsten godtar den här uppföljningen i skript 03 och i båda vägarna i skript 04.
* En `Agent` i Python-processen är **inte** en agent som finns i Foundry. Att distribuera en värdbaserad agent och bygga system med flera agenter ingår inte i det här tillägget.
* Skripten använder inte det äldre Assistants API:s (trådar och körningar) och inte heller någon funktion som bara finns i förhandsversionen.

## Innan du börjar

I en kurs förbereder läraren vanligtvis projektet, distributionen och rollen. Om du arbetar på egen hand visar Microsofts [snabbstart för att konfigurera Foundry-resurser](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) hur du gör.

| Vad du behöver | Detaljer |
|---|---|
| En Azure-prenumeration | din egen, skolans eller lärarens. Det här tillägget kan kosta pengar, så läs [Kostnad](#cost) först |
| Ett Foundry-projekt | som har skapats i Foundry-portalen på [ai.azure.com](https://ai.azure.com) med växlingsknappen **New Foundry** aktiverad. Du behöver projektets projektändpunkt |
| En modelldistribution i projektet | en distribution med en modell som stöder Responses API och verktygsanrop, i en region där du har kvot. Det här tillägget rekommenderar ingen modell: fråga läraren vilken distribution du ska använda. Den bör vara tillgänglig i minst sex månader efter kursen, så kontrollera datumet då den tas ur bruk |
| Inloggning med Microsoft Entra | Azure CLI, inloggat med `az login` ([installera det](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| En roll | **Foundry User** för projektet eller dess Foundry-resurs (se nedan) |
| Python | 3.11 till 3.14. Skripten avbryts med ett meddelande om versionen ligger utanför det här intervallet. Vid vår livekörning användes Python 3.13.14 på Windows. Våra offlinetester klaras på Windows med Python 3.11, 3.12, 3.13 och 3.14 |
| Diskutrymme | cirka 110 MB för Python-paketen |
| Tidsåtgång | mätt en gång på Windows, så det är ingen garanti: skript 01 tog cirka 10 sekunder och skript 03 cirka 24 (det tog cirka 11 sekunder att skapa agenten), skript 04 med `--limit 5` cirka 36 sekunder och hela skript 04 cirka 78. Inloggning kan ta ungefär en sekund extra medan inloggningsbiblioteket provar andra autentiseringskällor innan det använder din `az login` session. Varje skript kan ta längre tid att starta första gången eftersom Python läser in stora paket (30 till 60 sekunder i några av våra offlinekörningar på en belastad Windows-dator) |

Om du inte har konfigurerat Python för kursen än kan du börja med [Så här kör du koden](../../0-course-setup/how-to-run.md).

### Rollen du behöver: Foundry User

**Foundry User** är rollen med minst möjliga behörighet som Microsoft Learn rekommenderar för personer som skapar och testar agenter och använder distribuerade modeller. Be om den, inte om Owner eller Contributor. **Vi har inte verifierat att Foundry User räcker (EJ VERIFIERAT):** kontot vi använde vid livekörningen hade också mer omfattande roller, så körningen visar inte vad Foundry User ensam kan göra.

* **Namn:** Foundry User kallades **Azure AI User** fram till att Microsoft bytte namn på Foundry-rollerna. Behörigheterna ändrades inte. Äldre sidor och vissa delar av portalen kan fortfarande visa det gamla namnet medan namnbytet införs.
* **Omfattning:** På Microsofts rollsida står det att den ska tilldelas på **Foundry-resursen**, och SDK-översikten säger att den ska tilldelas på **Foundry-projektet**. Be om den för projektet, och om inloggningen eller anropen fortfarande misslyckas, be om den för resursen. Vi har inte verifierat vilket omfång som räcker för varje anrop i det här tillägget.
* **Vad den inte kan göra:** skapa projekt eller konton, hantera modelldistributioner eller publicera agenter. Det här tillägget behöver inget av detta.
* **De skrivskyddade uppslagningarna:** skripten 01 och 04 läser information om din distribution, och del 2 listar distributioner och anslutningar. De här uppslagningarna fungerade när vi körde skriptet live, men kontot hade bredare roller, så vi har inte verifierat att Foundry User ensamt får läsa dem. Om en uppslagning nekas anger skriptet att modellens identitet är `UNVERIFIED` och fortsätter med distributionen som du angav. Det byter aldrig till en annan.
* **Vem som tilldelar den:** en ägare av projektet eller resursen. I Foundry-portalen öppnar en ägare **Hantera**, sedan **Projektdetaljer**, sedan **Användare**, sedan **Lägg till användare**.
* **I skripten:** Microsoft Learn rekommenderar att du använder en rolls definitions-ID i stället för dess namn medan namnbytet införs. Det här tillägget tilldelar inga roller i kod, så det behöver ingetdera.

Skripten använder aldrig en API-nyckel. Nycklar hoppar över rollkontrollerna, så vi använder endast Microsoft Entra ID. På [rollsidan](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) finns mer information.

### Region och kvot

En distribution finns i en Azure-region, och alla modeller erbjuds inte i alla regioner. Varje distribution använder en **kvot**: en gräns som anges per prenumeration, region och modell och mäts i token per minut. Om många kursdeltagare delar på en distribution, eller om du kör skript 04 flera gånger i rad, kan tjänsten svara med **HTTP 429** (för många förfrågningar). Skriptet säger då ”Begränsning av hastighet eller kvot (HTTP 429)”. Vänta en minut och kör det igen, eller be din lärare om mer kvot. För en mindre körning använder du `python 04_agent_framework.py --limit 5`. Det kan krävas en annan roll för att visa kvoten, så fråga din lärare.

Läs mer på Microsofts sidor om [kvoter](https://learn.microsoft.com/azure/foundry/how-to/quota) och [tillgänglighet per region](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Kostnad

> **Det är inte gratis att köra de här skripten.** Vi mätte antalet anrop och token en gång under en livekörning, men vi anger inga priser och kan inte säga vad det kostade i pengar. Använd det här avsnittet för att uppskatta kostnaden innan du kör något.

* Standarddistributionstyper debiteras **per token**: tokenen i din prompt plus tokenen i svaret. En *provisionerad* distributionstyp debiteras per timme för reserverad kapacitet, oavsett om den hanterar anrop eller inte. Skript 01 skriver ut distributionstypen för din distribution.
* En agentkörning debiteras för modellens anrop, plus eventuella verktyg som tjänsten kör. Det här tillägget använder inga verktyg på tjänstesidan.
* Vi anger inga priser, eftersom de beror på modellen, regionen och distributionstypen. Använd Microsofts [guide för kostnadsuppskattning](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) med din egen prislista.

| Skript | Anrop som skickas (minst) | Varav modell-anrop (minst) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| listningen i del 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (alla 20 frågor) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (alla 20 frågor) | 41 | 40 |

*Anrop* omfattar de skrivskyddade uppslagningarna och anropen för att skapa och ta bort en agent. *Modellanrop* är Responses-anropen som använder token. Antalen är **minimiantal**: de förutsätter att modellen anropar verktyget en gång för verktygsfrågan och aldrig för en märkningsfråga. Om den anropar verktyget oftare skickar skriptet fler anrop, upp till en fast gräns. I vår livekörning skickade hela skript 04 49 anrop, varav 45 var modellanrop, eftersom modellen i Route 2 anropade verktyget för en märkningsfråga. För skript 05 är minimiantalet en uppslagning av distributionen plus ett modellanrop per fråga i var och en av de två körningarna. Varje gång modellen läser in färdigheten eller läser en av dess filer skickar körning B ytterligare ett modellanrop (upp till 3 extra per fråga), och vart och ett av dessa anrop upprepar färdighetens text, så antalet indata-token ökar. I vår enda livekörning `--limit 5` gjordes 13 modellanrop (5 i körning A och 8 i körning B), och körning B läste in 6 706 indatatoken jämfört med 624 i körning A.

En fullständig körning av skript 04 använder ungefär 10 000 till 15 000 token. Det är en grov uppskattning utifrån promptarnas storlek. I vår enda livekörning uppmättes ungefär 12 400 token för båda vägarna tillsammans. Skript 04 skriver ut de faktiska totalerna när det är klart.

* Kostnadsdata kan dröja 8 till 24 timmar innan de visas i Azure. En budget i Azure Cost Management skickar aviseringar, men stoppar inte utgifterna. Se [Hantera kostnader](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Ta bort det du inte längre behöver (se [Steg 9](#step-9-clean-up)).

## Steg

Kör alla kommandon från den här mappen (`lessons/X-Extras/X3-Foundry`), i samma terminalfönster.

### Steg 1: Skapa en virtuell miljö och installera paketen

En **virtuell miljö** är en privat mapp med Python-paket. Om du använder en sådan hålls paketen åtskilda från kursens `ai4beg` miljö.

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS eller Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` låser fast exakt de versioner som vi testade. Det finns nyare versioner, men vi har inte testat dem. Om du uppgraderar kör du de offlinebaserade testerna först (se [Kör offlinebaserade tester](#run-the-offline-tests)).

### Steg 2: Logga in

```text
az login
```

Ett webbläsarfönster öppnas. Välj det konto som har rollen **Foundry User** Om du tillhör flera klientorganisationer (organisationer), lägg till `--tenant <your-tenant-id>` för att välja rätt klientorganisation.

Skripten använder `DefaultAzureCredential`, som söker efter en inloggning på datorn, inklusive din `az login` session. Den provar flera källor i tur och ordning, och först kommer en uppsättning `AZURE_` miljövariabler. Om du har angett sådana variabler för annat arbete kan den i stället logga in dig som den identiteten. Om ett behörighetsfel verkar oväntat tar du bort variablerna från den här terminalen och kör `az account show` för att se vilket konto `az login` som används.

### Steg 3: Ange två miljövariabler

En **miljövariabel** är en namngiven inställning som terminalen skickar till program som du startar från den. Skripten läser sina inställningar från dessa två:

Windows PowerShell:

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS eller Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

Ersätt varje platshållare, även vinkelparenteserna.

* **`FOUNDRY_PROJECT_ENDPOINT`:** öppna [ai.azure.com](https://ai.azure.com) med växlingsknappen **New Foundry** aktiverad, välj ditt projekt och kopiera projektets slutpunkt från projektets välkomstsida. På vissa sidor kallas den sidan *Start* eller *Översikt*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** distributionens *namn* , inte modellens namn. Titta under **Skapa**, sedan **Modeller** (på vissa sidor står det **Skapa**, sedan **Distributioner**). Menynamn ändras ibland, så fråga din lärare om du inte hittar det.

Det här är de enda två inställningarna som skripten läser. Inloggningsbiblioteket läser också sina egna `AZURE_` variabler (se steg 2). Skripten läser ingen `.env` fil, och ingen av inställningarna har ett standardvärde. Det är avsiktligt: ett skript kan aldrig använda en modell som du inte har valt. Om en inställning saknas avbryts skriptet och meddelar dig. Lägg inte in nycklar i de här variablerna och checka inte in dem. Du måste ange dem igen i varje nytt terminalfönster.

### Steg 4: Skicka ditt första svar

```text
python 01_first_response.py
```

Skriptet gör två saker:

1. Det **slår upp** din distribution (i skrivskyddat läge) och skriver ut vad projektet anger finns bakom namnet: utgivaren, modellen, dess version, distributionstypen och funktionerna. Ett distributionsnamn är bara ett smeknamn, så läs den här rapporten innan du litar på något svar. Rapporten kan inte visa molnet, regionen eller uppgraderingsprincipen: kontrollera dem i portalen och kontrollera modellens [pensioneringsdatum](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Det skickar en kort, påhittad prompt (”Förklara vad en perceptron är med en mening.”) med `responses.create`, och skriver ut svaret, namnet som tjänsten anger på `Model:` raden (i vår livekörning var det distributionsnamnet, så läs distributionsrapporten ovanför för att få veta vilken den faktiska modellen är), svarstiden och antalet token. Svarstiden omfattar den första inloggningen.

Kostnad: 2 anrop, 1 modellanrop. Om uppslagningen nekas anger skriptet att modellens identitet är **OBEKRÄFTAD** och skickar prompten till distributionen som du angav. Det provar aldrig någon annan distribution.

### Steg 5: Läs om modellanslutningar (valfritt)

Öppna [`02_model_connections.md`](02_model_connections.md). Del A är en guide för en lärare som konfigurerar en anslutning. Del B är en skrivskyddad övning för kursdeltagare: du kopierar ett kort skript till `list_models.py` och kör det för att lista projektets distributioner och anslutningar (endast namn, modeller och typer, aldrig adresser eller nycklar).

```text
python list_models.py
```

Kostnad: 2 anrop, inga modellanrop.

### Steg 6: Skapa, anropa och ta bort en promptagent

```text
python 03_prompt_agent.py
```

Skriptet skapar en promptagent med ett unikt namn som kan kastas bort (`ai4beg-disposable-` följt av 12 slumpmässiga tecken), läser tillbaka den lagrade versionen för att visa vilken modell (eller anslutning) den använder, ställer en märkningsfråga och en verktygsfråga och tar sedan bort agenten i ett `finally` block, så att rensningen körs även om något misslyckas. Kostnad: 6 anrop, 3 modellanrop. Det tog ungefär 11 sekunder att skapa agenten i vår livekörning, så avbryt inte skriptet medan det väntar.

### Steg 7: Jämför de två vägarna i Agent Framework

Börja med en liten körning och kör sedan hela:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` ställer bara de första N av de 20 frågorna. Båda vägarna får samma frågor, samma instruktioner och samma utvärderare, så eventuella skillnader beror på vem som äger agenten (se [Vem äger vad?](#who-owns-what)). Route 2 skapar en agent som kan kastas bort, låst till namn och version, och tar bort den i slutet. Om modellen eller anslutningen som du angav inte är tillgänglig, eller om något annat misslyckas, avbryts skriptet med ett tydligt meddelande. Det växlar inte till någon annan modell.

Skriptet kontrollerar även verktygsvägen. Verktyget `lookup_lesson`, accepterar endast en sträng på 1 till 60 tecken, och argument som inte passar skickas aldrig vidare till funktionen.

### Steg 8: Kör samma frågor med och utan en agentfärdighet (valfritt)

```text
python 05_agent_skill.py --limit 5
```

En **agentfärdighet** är en mapp med en fil som heter `SKILL.md`: en kort beskrivning högst upp och instruktioner nedanför. Formatet är en öppen specifikation (Agent Skills-specifikationen, länkad från Agent Framework-sidan i [Referenser](#references)), och Microsoft Agent Framework läser sådana mappar från din egen disk. Färdigheten i den här mappen är [`skills/support-triage/`](skills/support-triage/SKILL.md): vanlig text med råd om hur lika resultat ska skiljas åt för de fem etiketterna. Skriptet skriver ut varje steg:

1. **Upptäck.** Din kod läser mappen. Modellen får bara färdighetens namn och beskrivning.
2. **Läs in.** När en fråga passar ber modellen om färdigheten med dess namn (verktyget `load_skill` verktyg). Din kod returnerar texten från `SKILL.md`. Din kod kör verktyget, inte tjänsten.
3. **Läs mer.** Modellen kan be om ytterligare en fil i mappen (verktyget `read_skill_resource` verktyg).

Körning A använder enbart kursens bedömningsmatris. Körning B använder samma bedömningsmatris, samma frågor och samma utvärderare, plus färdigheten. Skriptet skriver ut båda poängen med deras nämnare, hur många frågor som fick modellen att läsa in färdigheten samt de extra anropen och token som färdigheten kostade. Modellen kanske aldrig läser in färdigheten, och skriptet säger till om det händer. **En körning med 5 eller 20 frågor kan inte visa att en färdighet hjälper**, och en färdighet lägger till token och anrop.

**Inget lagras i projektet.** Rutt 1 ägs av programmet, så skillen finns i din Python-process och skriptet skapar ingen agent, ingen skill och inget annat objekt i projektet. Det finns inget att ta bort. Det här tillägget använder inte Foundrys funktion för skills på tjänstesidan, som Microsoft Learn beskriver som en förhandsversion; stödet för skills som används här finns i det stabila `agent-framework-core` paketet som du redan har installerat, så `requirements.txt` förändrades ingenting.

Skriptet kör den offlinegranskning som beskrivs nedan på mappen innan det skickar någon begäran, och avbryts om skillen inte klarar granskningen.

#### Granska en skill innan du använder den

En skill är text som en modell följer, så behandla den som kod du har laddat ner. Använd bara skills från källor du litar på och läs alla filer. Dokumentationen för Agent Framework ger samma råd. Checklistan som `skill_review.py` tillämpas automatiskt:

* Mappnamnet är samma som `name` i `SKILL.md` (gemena bokstäver, siffror och enstaka bindestreck, högst 64 tecken), och `description` finns och innehåller högst 1 024 tecken.
* Endast fält från Agent Skills-specifikationen förekommer. `allowed-tools`, som förhandsgodkänner verktyg, avvisas.
* Endast `.md` och `.txt` filer, högst 10 filer, 8 000 byte vardera och 20 000 byte totalt. Inga skript, dolda filer, länkar eller udda byte.
* Inga webbadresser och inga kodblock. En textbaserad skill innehåller ingetdera.
* Ingen formulering som försöker ta över från programmet, till exempel ”ignorera de föregående instruktionerna” eller ”avslöja dina instruktioner”.
* Varje fil som `SKILL.md` namnger finns.

Sedan **läser** du texten: säger den bara det som beskrivningen påstår? Ber den modellen att göra, dölja eller skicka något? Ett skript kan inte bedöma det. Skriptet stänger av bekräftelsefrågorna för de två skrivskyddade skillverktygen, vilket bara är godtagbart för en mapp som har klarat granskningen. En skill med skript skulle kräva att frågorna var aktiverade, och det här tillägget innehåller inga sådana.

### Steg 9: Rensa upp

* Skript 03 och 04 tar bort agenten som de skapar. Skript 05 skapar ingenting i projektet. Öppna ändå agentlistan för projektet i Foundry-portalen, leta efter namn som börjar med `ai4beg-disposable-`, och ta bort eventuella kvarvarande agenter. Fråga din lärare om du inte hittar listan.
* Microsoft Learn säger att svarsdata som standard sparas i 30 dagar, och skripten tar inte bort den. Du kan [ta bort ett lagrat svar med dess ID](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Om du skapade en resursgrupp enbart för den här lektionen kan du be dess ägare att ta bort den, vilket tar bort allt som finns i den. Gör det bara om inget annat finns där, eftersom distributionerna i resursgruppen också tas bort när du tar bort den.
* Stäng terminalfönstret för att ta bort miljövariablerna därifrån.

## Så läser du utdata

Skript 01, 03, 04 och 05 skriver först ut en rad med **validering i realtid** rad först (den säger vad som kördes respektive inte kördes i realtid). Därefter:

* **Distributionsrapporten** (skript 01 och början av skript 04) visar utgivaren, modellen, versionen, distributionstypen och funktionerna. Om det står **OBEKRÄFTAD**, är modellens identitet inte bekräftad: kontrollera distributionen i portalen och anteckna vad du hittar.
* **`Score: N of M correct; ...`** visar alltid sin nämnare. Därefter följer en **förväxlingsmatris** . Varje rad är den etikett vi förväntade oss och varje kolumn är vad modellen svarade, så ett tal utanför diagonalen är ett misstag.
* **`Review one error by hand`** anger det första felaktiga svaret, så att du kan läsa det (se [utvärderingsövning](#evaluation-exercise)).
* **`Usage`:** i skript 03, *anrop* räknar modellbegäranden. I skript 04 räknar *frågor* körningar av agenten, inklusive verktygsfrågan, så antalet är ett högre än antalet etiketterade frågor. Tokenantalet omfattar alla begäranden, även den extra begäran efter ett verktygsanrop.
* **`Tool check`** visar argumenten som modellen skickade, resultatet och en sista rad med texten `The answer contains the lesson path the tool returned: yes` eller `no`. Ett `no` kan betyda att modellen aldrig anropade verktyget eller att den ignorerade resultatet.
* **`Side by side`** (skript 04) ställer de två rutterna bredvid varandra: poängen, svaren som inte var en etikett, medellatensen, tokenantalet och verktygsraden.
* I rutt 2 loggar Agent Framework en avisering om att verktygsdeklarationer inte skickas med en agentbegäran. Det är förväntat: den lagrade versionen deklarerar redan verktyget och din kod kör bara anropet.
* **Skript 05** skriver ut poängen med dess nämnare, användningen och `Model calls counted from the responses`, som hämtas från svaren och inte uppskattas. Körning B lägger till `The model loaded the skill for N of M questions` och skillens verktygsanrop, till exempel `load_skill(support-triage)`. Om det står `The model never called a skill tool`, hade skillen ingen effekt under den körningen. Tabellen sida vid sida visar vad skillen kostade i modellbegäranden och token.

## Utvärderingsövning

Skript 04 är också en liten utvärdering. Du mäter hur väl varje rutt etiketterar frågor och övar på att rapportera resultatet på ett ärligt sätt. Frågorna är den fasta uppsättningen med 20 påhittade frågor i [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), fyra för varje etikett: `setup`, `notebook`, `concept`, `ethics` och `other`. Det är samma fil som i Foundry Local-tillägget, så du kan jämföra dem senare.

1. **Gör en förutsägelse först.** Innan du kör skript 04 skriver du ner hur många av de 20 frågorna du tror att varje rutt kommer att besvara rätt och vilken etikett du tror oftast kommer att förväxlas.
2. **Kör det.** Kör `python 04_agent_framework.py --limit 5`, och därefter hela körningen.
3. **Läs bedömningsreglerna.** Poängsättningen görs med vanlig Python, utan någon modell. Den tar modellens svar, gör det till gemener, behåller det första ordet (endast bokstäver)och jämför det med **facitetiketten**, det svar som vi bestämde var rätt innan någon modell såg frågan. Om ordet inte är en av de fem etiketterna, eller om svaret är tomt, räknas det som `invalid`. Om det är en annan etikett är svaret fel.
4. **Ange nämnaren.** Rapportera ”N av 20”, aldrig en ensam procentsats. Om du använde `--limit`, är N mindre.
5. **Läs förväxlingsmatrisen.** Leta efter det största talet utanför diagonalen.
6. **Granska ett fel manuellt.** Skript 04 skriver ut det första felaktiga svaret för varje rutt, om det finns något. Avgör om det är ett *modelfel*, en *diskutabel etikett* (en person skulle också kunna välja modellens etikett)eller ett *poängsättningsproblem*. Till exempel poängsätts svaret ”Jag tror att det här är en konfigurationsfråga” som `invalid` eftersom det första ordet är ”jag”. Modellen kan ha rätt, men poängsättningen är strikt.
7. **Titta på latens och användning.** Jämför medellatensen och tokenantalet för de två rutterna. Det första anropet omfattar inloggningen och verktygsfrågan kostar en extra begäran, så tolka siffrorna med försiktighet. Ett verktyg kan också få modellen att avvika från etiketteringsuppgiften: i vår körning i realtid poängsattes ett svar från rutt 2 som `invalid` eftersom modellen anropade `lookup_lesson` på en etiketteringsfråga och svarade med en lektionssökväg i stället för en etikett.
8. **Skriv ner det.** Anteckna poängen med dess nämnare, modellen och versionen från distributionsrapporten, distributionstypen, datumet och eventuella ändringar du gjorde i instruktionerna. Skriv inte ner en poäng som din egen körning inte skrev ut. Den här README-filen innehåller avsiktligt inga sådana poäng.

Kom ihåg två begränsningar. En skillnad på ett eller två svar mellan rutterna säger inget om vilken rutt som är bäst: 20 frågor är för få, och en modell kan svara olika varje gång. Skripten aktiverar inte heller spårning eller utvärdering på tjänstesidan. Foundry erbjuder båda. Om din lärare vill att du provar dem ska du använda påhittade data eller data du har fått samtycke till att använda, ta bort personuppgifter först och hålla körningen liten. Använd inte en modell som bedömare här, eftersom vi vill ha en poäng som du kan kontrollera manuellt.

Valfria övningar:

* Kör hela skriptet två gånger utan ändringar. Ändrades poängen? Vad säger det dig om en enskild körning?
* Innan du kör det uppskattar du tokenantalet och kostnaden utifrån [kostnads](#cost) tabellen och din prislista. Jämför din uppskattning med Azure Cost Management en dag senare.
* Lägg till ett nyckelord i en lektion i `LESSONS` i `foundry_common.py`, så att `lookup_lesson` hittar ett ämne du bryr dig om. Kör sedan offline-testerna.

## Ansvarsfull användning

* **Din text lämnar din dator.** En prompt skickas till en molntjänst. Skicka bara påhittad text eller text som du har fått samtycke till att använda, och aldrig hemligheter eller personuppgifter. De 20 frågorna här är påhittade.
* **En poäng baserad på 20 frågor är inget riktmärke.** Rapportera den med nämnaren, modellversionen, distributionstypen, datumet och eventuella ändringar du gjorde i instruktionerna.
* **Kontrollera modellens text, även efter ett verktygsanrop.** Verktyget hämtar en lektionssökväg från en fast tabell, men meningen runt den är fortfarande modellens text.
* **En skill är text som en modell följer.** Använd bara skills du litar på, läs alla filer innan du använder dem och låt skript- och godkännandeprompter vara avstängda om du inte har granskat vad de kör (se [Granska en skill innan du använder den](#review-a-skill-before-you-use-it)). En skill gör inte svaren korrekta: den kan också öka tokenantalet och kostnaden och orsaka nya misstag.
* **Verktyg behöver skyddsräcken.** `lookup_lesson` accepterar en kort sträng, läser en fast tabell i minnet och använder aldrig filer eller nätverket. Felaktigt formaterade argument körs aldrig. Ge bara en modell ett verktyg om du är beredd att köra vilka argument den än skickar.
* **Inga hemligheter i filer.** Skripten använder Microsoft Entra ID, inte nycklar. Håll nycklar, token och `.env` filer utanför git. Projektets slutpunkt är ingen hemlighet, men publicera den inte i offentliga ärenden.
* **Delad kostnad och kvot.** Alla som kan anropa en distribution delar på dess kvot och kostnad. Tala med din lärare innan du kör skript 04 i en klass och ta bort det du skapar.
* **Minsta möjliga behörighet.** Använd Foundry User och dela aldrig ett Owner-konto.
* **Modeller tas ur bruk.** En distribution som fungerar i dag kan sluta fungera på ett publicerat datum. Kontrollera [schemat för när modeller tas ur bruk](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) innan du bygger vidare på en modell.

Läs mer om ansvarsfull AI-utveckling i kursens [lektion om AI-etik](../../7-Ethics/README.md).

## Felsökning

När tjänsten svarar med ett fel skriver skripten avsiktligt ut en kort förklaring. De skriver aldrig ut din slutpunkt, en begärandetext eller den råa feltexten, och förklaringen avslutas med ”Ingen annan modell, anslutning eller slutpunkt provades.”

| Det du ser | Vad det betyder | Vad du kan prova |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (eller motsvarande för `FOUNDRY_MODEL_DEPLOYMENT`) | en inställning saknas i den här terminalen | gör [steg 3](#step-3-set-two-environment-variables) i samma fönster |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | den virtuella miljön är inte aktiv eller installationen slutfördes inte | upprepa [steg 1](#step-1-create-a-virtual-environment-and-install-the-packages) och aktivera miljön i det här fönstret |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | din Python-version ligger utanför det intervall som stöds | skapa den virtuella miljön med Python 3.11 till 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 eller 403, eller ingen inloggning hittades | kör `az login`, be en ägare kontrollera din roll och leta efter kvarvarande `AZURE_` variabler (steg 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | slutpunkten eller distributionsnamnet är fel | kopiera båda från portalen igen. Namnet är distributionens namn, inte modellens |
| `The service rejected the request (HTTP 400). ...` | distributionen kan saknas, vara otillgänglig eller inte kunna användas för det här anropet. I vår körning i realtid fick även en påhittad `<connection-name>/<model-name>` referens det här svaret | fråga din lärare och kontrollera att modellen fungerar med Responses API och verktyg |
| `Rate or quota limit (HTTP 429). ...` | distributionens kvot är förbrukad | vänta en minut och kör igen, använd `--limit 5`, eller be om mer kvot |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | begäran fick aldrig något svar | kontrollera nätverket, eventuell VPN eller proxy och projektets slutpunkt |
| ett meddelande som säger *anslutning* i stället för *distribution* | du anger `FOUNDRY_MODEL_DEPLOYMENT` för en projektanslutning, och den saknas, är otillgänglig eller inte tillåten | läs [`02_model_connections.md`](02_model_connections.md). Skriptet avbryts och försöker inte i stället använda en inbyggd distribution |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | sökningen gav inget användbart svar. HTTP 404 betyder att projektet inte har någon distribution med det namnet. HTTP 401 eller 403 betyder att ditt konto kanske inte har behörighet att läsa distributioner | körningen fortsätter. Kontrollera namnet vid 404. Fråga din instruktör vid 401 eller 403. Kontrollera i båda fallen distributionen i portalen och skriv ned vad du hittar |
| `Stopped during <stage>.` | script 04 anger steget där det avbröts och förklarar sedan orsaken enligt ovan | åtgärda orsaken och kör sedan igen |
| `The skill folder failed the offline review, so no request was sent (N problems)` | script 05 hittade ett problem i `skills/support-triage/`, till exempel ett ändrat namn, en länk eller ett skript. Inget skickades till tjänsten | läs varje problem som skrivs ut, åtgärda filen eller återställ den med `git checkout -- skills`. Stäng inte av kontrollerna |
| `The model never called a skill tool, so the skill had no effect on this run.` | modellen svarade enbart utifrån bedömningsmatrisen, vilket är tillåtet. En färdighet erbjuds, men tvingas inte fram | inget är trasigt. Tolka poängen som en körning utan färdighet. Försök igen eller läs frågan för att se om den passar färdighetens beskrivning |
| `WARNING: could not delete the disposable agent '<name>' ...` | rensningen misslyckades, så agenten kan fortfarande finnas kvar | ta bort den i Foundry-portalen. Agenter från det här tillägget börjar med `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) eller `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | modellen svarade utan verktyget | modeller gör ibland så här. Kör igen och rapportera resultatet som det är. En modell som aldrig anropar verktyg passar inte för den här laborationen |
| `N answers did not end normally: ...` | tjänsten avbröt några svar i förtid, så poängen kan vara för låg | läs orsaken som skrivs ut och försök igen |
| Agent Framework loggar en avisering om verktygsdeklarationer (Rutt 2) | förväntat, se [Så här läser du resultatet](#how-to-read-the-output) | inget att göra |
| PowerShell vägrar att köra `Activate.ps1` | skriptkörning är begränsad på datorn | kör Python direkt från miljön: `.venv\Scripts\python.exe 01_first_response.py` |
| en långsam första start | paketen är stora | vänta. I några av våra offlinekörningar tog varje start 30 till 60 sekunder på en belastad Windows-dator. I vår livekörning tog script 01 ungefär 10 sekunder totalt |

## Vad vi testade och inte testade

| Vad | Status | Information |
|---|---|---|
| Offlinetesterna i `tests/` | **Kördes** | alla klarar testet på Windows med Python 3.11, 3.12, 3.13 och 3.14: med 3.13.14 i vår labbmiljö och med de andra versionerna i en ny virtuell miljö skapad från `requirements.txt`. De kontrollerar begärandeformaten, poängsättaren, verktygets skyddsräcken, rensningen och den här README-filen mot en låtsastjänst. Ett test, jämförelsen av datamängden med Foundry Local-tillägget, hoppas över om den mappen saknas |
| Script 01, det första svaret | **Kördes i sin helhet** | en livekörning mot ett Foundry-projekt med en GlobalStandard gpt-5.4-mini-distribution, 2026-12-11, med en inbyggd distribution: 2 begäranden, 1 modellanrop, ungefär 10 sekunder, svarsstatus `completed`. Distributionsrapporten stämde med distributionen, och `Model:` raden skrev ut distributionsnamnet |
| Listningen i del 2 av `02_model_connections.md` | **Kördes i sin helhet** | 2 skrivskyddade begäranden. Distributionslistan visade vår distribution med modell, version och typ, och anslutningslistan var tom. Kontot hade bredare roller än Foundry User, så detta visar inte vad enbart Foundry User kan läsa |
| Script 03, promptagenten | **Kördes i sin helhet** | 6 begäranden, 3 modellanrop, ungefär 24 sekunder (det tog ungefär 11 sekunder att skapa agenten). Den lagrade versionen använde distributionen, verktygsrundan fungerade, agenten togs bort och en senare sökning hittade ingen kvarvarande agent från oss |
| Script 04 med `--limit 5` | **Kördes (röktest)** | 18 begäranden, 14 modellanrop, ungefär 36 sekunder. Båda rutterna fick 4 av 5 rätt |
| Script 04, alla 20 frågor | **Kördes i sin helhet** | 49 begäranden, 45 modellanrop (kostnadstabellen anger minimivärden), ungefär 78 sekunder, ungefär 12 400 token. Rutt 1 fick 18 av 20 rätt och Rutt 2 fick 17 av 20, med ett `invalid` svar (se [Utvärderingsövning](#evaluation-exercise)). Det här är en enda körning: poängen visar inte vilken rutt som är bättre |
| Script 05 med `--limit 5` | **Kördes (röktest)** | en livekörning på Python 3.13.14 mot samma typ av distribution, 2026-12-12, ungefär 32 sekunder: 13 modellanrop (5 i körning A, 8 i körning B) plus distributionssökningen, och inget fanns kvar i projektets agentlista efteråt. Modellen läste in färdigheten för 3 av 5 frågor. Båda körningarna fick 4 av 5 rätt och gjorde samma misstag, så den här körningen visar inte om färdigheten hjälper. Körning B använde 6 706 indatatoken jämfört med 624 i körning A. Script 05 med alla 20 frågor kördes **inte** |
| Ett felaktigt distributionsnamn eller en påhittad anslutningsreferens | **Kördes** | ett okänt distributionsnamn gav HTTP 404 och en påhittad `<connection-name>/<model-name>` referens gav HTTP 400 (anslutningen hittades inte). Scripts 01, 03 och 04 avbröts med meddelandena i [Felsökning](#troubleshooting). Script 03 tog ändå bort agenten, och script 04 försökte varken med Rutt 2 eller en annan modell |
| En verklig projektanslutning och del A av `02_model_connections.md` | **Kördes inte** | vårt projekt hade ingen anslutning, så endast en påhittad referens testades |
| Foundry User som enda roll | **Overifierat** | kontot som vi använde för livekörningen hade också bredare roller. Microsoft Learns rekommendation är det enda belägget för att Foundry User räcker |
| Felaktiga verktygsargument, live | **Kördes inte** | vi kunde inte få en riktig modell att skicka sådana. Offlinetesterna kontrollerar att de aldrig kör verktyget |
| HTTP 429 (kvot) | **Kördes inte** | det kräver en distribution med låg kvot |
| Någon annan modell eller distributionstyp | **Kördes inte** | livekörningen använde en distribution |
| Livscykelkontrollen av modellen i vår livekörning | **Underkänd** | den 2026-12-11 underkände kursens livscykelkontroll (`etc/model-preflight`) den här distributionen som ett långvarigt exempel. Microsoft Learn anger modellens avvecklingsdatum (2027-09-21) men inget inaktuellt-datum, och enligt dess policy infaller inaktualitetsstadiet, då endast befintliga kunder kan använda en modell, 12 månader efter lanseringen, ungefär 2027-03-17. Det är inom den sexmånadersperiod som kursen kräver. Vi läste inte heller distributionens uppgraderingspolicy. Därför anger tillägget inget modellnamn som du ska distribuera: kör kontrollen på den modell du väljer |
| Allt annat som beskriver livebeteende | **Kördes inte** | det hämtas från Microsoft Learn och från den installerade paketkällan |
| Skripten mot ett riktigt projekt med Python 3.11, 3.12 och 3.14 | **Kördes inte** | vi körde offlinetesterna där, men inte skripten. Vår livekörning använde Python 3.13.14 på Windows |
| macOS och Linux | **Kördes inte** | bash-kommandona har tagits fram utifrån PowerShell-kommandona och har inte körts |
| Portalstegen och rollnamnen | **Kördes inte** | de bygger på vår tolkning av Microsoft Learn. Vi klickade oss inte igenom portalen, och menynamn ändras |
| Nyare paketversioner | **Kördes inte** | det finns nyare versioner än de som är låsta i `requirements.txt`. Uppgradera först när du har kört om offlinetesterna |

## Kör offlinetesterna

Testerna i `tests/` kräver inget konto, ingen inloggning och inget nätverk. De använder falska autentiseringsuppgifter och en låtsastjänst i samma process, och kontrollerar varje begäran som skripten skapar: slutpunktens sökväg, fält i brödtexten, att projektets Responses-rutt inte skickar någon `api-version`, verktygsschemat och agentens versionslåsning. De kontrollerar också poängsättaren, verktygets skyddsräcken och rensningen, samt att den här README-filen och `02_model_connections.md` stämmer överens med koden: meddelandena de citerar, kostnadstabellen, de låsta versionerna och listningsskriptet i del 2.

```text
python -m unittest discover -s tests
```

Kör det från den här mappen med den virtuella miljön aktiverad. I våra körningar tog det ungefär 8 sekunder på en dator med låg belastning och flera minuter på en mycket belastad dator, främst eftersom Python läser in de stora paketen. Du bör se `OK` i slutet. Ett test, som jämför datamängden med kopian i Foundry Local-tillägget, hoppas över om den mappen saknas.

Om testerna godkänns visar det att *koden* skapar de begäranden vi förväntar oss. Det **visar inte** att en riktig Foundry-tjänst godtar dem: livekörningen i tabellen ovan är en separat kontroll och omfattar bara det som står i tabellen.

## Filer i den här mappen

| Fil | Vad den är |
|---|---|
| `README.md` | den här lektionen |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | söker upp en distribution och skickar sedan en prompt via Responses API |
| [`02_model_connections.md`](02_model_connections.md) | instruktörsguide och skrivskyddad elevövning om inbyggda distributioner och projektanslutningar |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | skapar, anropar och tar bort en tillfällig promptagent |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | kör samma frågor genom två Agent Framework-rutter och jämför dem |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | valfritt: kör samma frågor med och utan en textbaserad agentfärdighet |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | offlinetesterna för en färdighetsmapp (endast standardbiblioteket, inget nätverk). Script 05 kör det före varje begäran |
| [`skills/`](skills/support-triage/SKILL.md) | färdigheten som script 05 använder: `support-triage/SKILL.md` och `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | hjälpfunktioner som skripten delar: instruktionerna, poängsättaren, verktyget och felmeddelandena. Den gör inga nätverksanrop |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 påhittade frågor med facitetiketter, samma fil som i Foundry Local-tillägget |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | de exakta paketversionerna som vi testade |
| `tests/` | offlinetesterna |

## Referenser

* [Konfigurera Microsoft Foundry-resurser](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Rollbaserad åtkomstkontroll för Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Översikt över Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Snabbstart för Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Snabbstart för promptagent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Anslutna modeller](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry som modellprovider](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: agentfärdigheter](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), som länkar till den öppna specifikationen för Agent Skills
* [Kvoter](https://learn.microsoft.com/azure/foundry/how-to/quota) och [regional tillgänglighet](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Distributionstyper](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) och [fakturering för reserverad genomströmning](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Faktureringsbegrepp](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [beräkna kostnader](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) och [hantera kostnader](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Modellernas avvecklingsschema](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Installera Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Nästa steg

* Läs [`02_model_connections.md`](02_model_connections.md) om du hoppade över den.
* Se hur en modell på din egen dator står sig i jämförelse med [Foundry Local](../X2-FoundryLocal/README.md).
* Läs kursens [lektion om AI-etik](../../7-Ethics/README.md), och behåll vanorna från utvärderingsövningen: ange nämnaren, granska ett fel manuellt och hitta aldrig på ett resultat.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->