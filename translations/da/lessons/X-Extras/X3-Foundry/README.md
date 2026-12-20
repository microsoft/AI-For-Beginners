# Brug Microsoft Foundry i skyen (Valgfrit ekstra)

> **Livevalideret mod et Foundry-projekt med en GlobalStandard gpt-5.4-mini-udrulning den 2026-12-11**, med kun en native udrulning. **Ikke livevalideret:** projektforbindelser, andre modeller, Foundry User som eneste rolle, HTTP 429-begrænsninger, ugyldige værktøjsargumenter og andre systemer end Windows med Python 3.13 (se [Hvad vi testede, og hvad vi ikke testede](#what-we-tested-and-what-we-did-not)).
>
> **Dette ekstra kræver et Azure-abonnement og kan koste penge** (se [Omkostninger](#cost)). Hvis du ikke har et abonnement, kan du starte med [Foundry Local](../X2-FoundryLocal/README.md), som kører en model på din egen computer uden en konto.

Velkommen! I det meste af kurset kører din kode på din egen computer. Dette valgfrie ekstra viser, hvad der ændrer sig, når modellen kører i **skyen**, i et **Microsoft Foundry-projekt** som du eller din underviser ejer. Du sender en første anmodning, lærer, hvordan modeller får adgang til et projekt, opretter og kalder en lille **promptagent**, og kører derefter de samme 20 mærkningsspørgsmål gennem to ruter i **Microsoft Agent Framework**, så du kan sammenligne ruterne med én fast rubric.

Ingen af de andre lektioner afhænger af denne, så du kan springe den over nu og vende tilbage, når du har lyst.

| Del | Fil | Det gør du |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Find ud af, hvilken model der ligger bag navnet på din udrulning, og send derefter en kort, opdigtet prompt |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Lær de to måder, en model får adgang til et projekt på, og se, hvad dit projekt indeholder (skrivebeskyttet) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Opret en versioneret promptagent med et midlertidigt navn, kald den, og slet den |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Kør de samme spørgsmål og den samme rubric gennem to Agent Framework-ruter, og sammenlign dem |
| 5 (valgfrit) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Kør de samme spørgsmål med og uden en lille, kun tekstbaseret **agentfærdighed**, og se, hvornår modellen indlæser den |

## Det lærer du

* Hvad et Foundry-projekt, et projektslutpunkt og en modeludrulning er
* Hvordan du logger ind med Microsoft Entra ID i stedet for en API-nøgle, og hvilken rolle du skal have
* Hvordan du sender en anmodning til Responses API med Azure AI Projects SDK, og hvordan du kontrollerer, hvilken model der faktisk ligger bag et udrulningsnavn
* Forskellen på en native udrulning og en projektforbindelse til en model i en anden ressource
* Hvordan du opretter, kalder og sletter en versioneret promptagent
* Hvordan en applikationsejet agent adskiller sig fra en tjenestestyret agent, når de bruger samme opgave og rubric
* Hvordan du bedømmer svar med en fast rubric, angiver nævneren og gennemgår én fejl manuelt
* Hvad en agentfærdighed er, hvordan den når frem til en model trin for trin, og hvordan du gennemgår en færdighed, før du stoler på den (valgfri del 5)
* Hvad en første anmodning, en agentkørsel og en hel lektion kan koste, før du kører dem

## Hvad er Microsoft Foundry?

**Microsoft Foundry** er Microsofts cloudplatform til at bygge AI-apps og agenter. Du organiserer dit arbejde i et **projekt**. Et projekt indeholder dine **modeludrulninger**, dine agenter og dine forbindelser til andre ressourcer, og det har én webadresse, **projektslutpunktet**. Din kode logger ind med **Microsoft Entra ID**, loginservicen, der beskytter din Azure-konto, og tjenesten afgør, hvad din konto må gøre via en **rolle**.

Nogle få udtryk, der bruges i dette ekstra:

| Udtryk | Betydning her |
|---|---|
| Foundry-projekt | et arbejdsområde i dit Azure-abonnement, der indeholder dine udrulninger, agenter og forbindelser |
| projektslutpunkt | webadressen til dit projekt i formatet `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Den er ikke en hemmelighed, men offentliggør den ikke |
| modeludrulning | en navngivet kopi af en model, som dit projekt kan kalde. Den, der opretter den, vælger navnet, så et udrulningsnavn er et kaldenavn, ikke et bevis på, hvilken model det er |
| Responses API | anmodningsformatet, som scripts bruger til at sende en prompt og få et svar. På et projektslutpunkt er det kompatibelt med OpenAI Responses API |
| Microsoft Entra ID | Microsofts loginservice. Du logger ind én gang med `az login`, og scripts genbruger dette login. Der bruges ingen API-nøgle |
| rolle | et sæt tilladelser i Azure. Rollen med færrest rettigheder til dette ekstra er **Foundry User** (se [Den rolle, du skal have](#the-role-you-need-foundry-user)) |
| token | et lille stykke tekst, omtrent et kort ord eller en del af et ord. Modeller læser og skriver tokens, og tjenesten opkræver som regel betaling pr. token |
| promptagent | en model, instruktioner og valgfrie værktøjer, der gemmes i dit projekt under et navn og et versionsnummer |
| værktøj | en almindelig funktion, som modellen kan *bede* din kode om at køre. Her er det et skrivebeskyttet opslag i en kursuslektion |
| Microsoft Agent Framework | Microsofts open source-bibliotek til at bygge agenter i Python og .NET. Dette ekstra bruger Python-pakken |

Foundry har skiftet navn med tiden. Ældre sider og skærmbilleder kan vise *Azure AI Foundry* eller *Azure AI Studio*, og rollerne blev også omdøbt. Foundry-portalen har en **Nyt Foundry** skifteknap. Sørg for, at den er slået til, for trinnene nedenfor henviser til den nye portal.

## Foundry Local eller et hostet Foundry-projekt?

Begge muligheder bruger ordet *Foundry*, men de er forskellige ting. Foundry Local kører en model på din computer. Et hostet Foundry-projekt kører den i skyen.

| | Foundry Local ([det andet ekstra](../X2-FoundryLocal/README.md)) | Hostet Foundry-projekt (dette ekstra) |
|---|---|---|
| Hvor modellen kører | på din egen computer | i skyen, i Azure-området for din udrulning |
| Hvad du skal bruge | ingen konto, nøgle eller betaling | et Azure-abonnement, et Foundry-projekt, en modeludrulning og en rolle |
| Omkostninger | ingen for tjenesten. Den bruger din computers processor og disk | der betales normalt pr. token, så hver kørsel koster noget |
| Login | ingen | Microsoft Entra ID (`az login`) |
| Hvilken model | den, du vælger og downloader | den, der ligger bag navnet på din udrulning. Et navn er ikke en identitet, så script 01 læser den tilbage |
| Hvor din tekst sendes hen | prompter og svar behandles på din computer | dine prompter sendes til tjenesten. Brug kun opdigtede data eller data, du har samtykke til at bruge |
| Hvem sørger for, at modellen er tilgængelig | dig, som en fil på din disk | tjenesten og ejeren af udrulningen. Modeller udfases efter en offentliggjort tidsplan |
| Hvad kan gå galt | en stor download, en langsom computer | problemer med login eller roller, kvotebegrænsninger (HTTP 429), en manglende eller udfaset udrulning, en uventet regning |
| Godt til | at lære uden en konto | et fælles klasseprojekt, agenter som en tjeneste gemmer for dig, og øvelse i de vaner, virkelige projekter kræver |

Hvis alt dette er nyt for dig, så tag først det ekstra om [Foundry Local](../X2-FoundryLocal/README.md) . Det er det første trin: Det kræver intet abonnement og lærer dig de bedømmelsesidéer, som dette ekstra genbruger.

En hostet model kan også kaldes direkte via adressen på den Azure-ressource, der indeholder den, uden et projekt. Den mulighed har ingen agenter, evalueringer eller Foundry-platformværktøjer, så dette ekstra bruger den ikke, og vi har ikke testet den.

## Hvem ejer hvad?

Script 01 er det enkleste tilfælde: Din kode sender en prompt direkte til en udrulning i dit projekt, og intet gemmes bortset fra svaret (se [Omkostninger](#cost)). Script 03 og 04 tilføjer *agenter*, og ordet *agent* kan betyde to forskellige ting. Læs denne tabel, før du kører script 04:

| | Rute 1: applikationsejet (`Agent` + `FoundryChatClient`) | Rute 2: tjenestestyret (`FoundryAgent`) |
|---|---|---|
| Hvad det er | et `Agent` objekt, der findes i din Python-proces og kalder din udrulning | en klient til en agent, der er gemt i dit projekt og knyttet til et navn og et versionsnummer |
| Hvem ejer instruktionerne og rubricen | dit script | den gemte agentversion (script 04 opretter en midlertidig agent ud fra den samme tekst) |
| Hvem erklærer værktøjet | dit script | den gemte agentversion |
| Hvem kører funktionen | dit script | dit script. Tjenesten kører aldrig `lookup_lesson`; den beder din kode om at køre den |
| Hvilken model | udrulningen, der er angivet i `FOUNDRY_MODEL_DEPLOYMENT` | modellen (eller forbindelsen) gemt i agentversionen. Agent Framework angiver ingen modelindstilling for denne rute |
| Hvad der gemmes i dit projekt | svar, som som standard gemmes i 30 dage | agenten og dens versioner samt svar |
| Hvad du skal rydde op efter | intet, du selv har oprettet | den midlertidige agent. Scripts sletter den i en `finally` blok |
| Hvad du betaler for | modeltokens | modeltokens (en agentkørsel faktureres for dens modelkald samt eventuelle værktøjer; dette ekstra bruger ikke værktøjer på tjenestesiden) |

* **Hvert spørgsmål starter forfra** i begge ruter. Inden for ét spørgsmål henviser opfølgningsanmodningen efter et værktøjskald til det forrige svar via dets ID: begge ruter sender `previous_response_id` til denne opfølgning. Vores livekørsel bekræftede, at en rigtig tjeneste accepterer denne opfølgning i script 03 og i begge ruter i script 04.
* En `Agent` i din Python-proces er **ikke** en agent, der hostes af Foundry. Udrulning af en hostet agent og opbygning af systemer med flere agenter ligger uden for dette ekstra.
* Scripts bruger ikke den ældre Assistants API (tråde og kørsler) og ingen funktioner, der kun findes i forhåndsvisning.

## Før du går i gang

På et kursus forbereder din underviser som regel projektet, udrulningen og rollen. Hvis du arbejder alene, viser Microsofts [hurtigstart til opsætning af Foundry-ressourcer](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) hvordan.

| Det skal du bruge | Detaljer |
|---|---|
| Et Azure-abonnement | dit eget, din skoles eller din undervisers. Dette ekstra kan koste penge, så læs [Omkostninger](#cost) først |
| Et Foundry-projekt | oprettet i Foundry-portalen på [ai.azure.com](https://ai.azure.com) med **Nyt Foundry** slået til. Du skal bruge projektslutpunktet |
| En modeludrulning i det projekt | en udrulning med en model, der understøtter Responses API og værktøjskald, i et område, hvor du har kvote. Dette ekstra anbefaler ikke en model: Spørg din underviser, hvilken udrulning du skal bruge. Den bør forblive tilgængelig i mindst seks måneder efter kurset, så tjek udfasningsdatoen |
| Microsoft Entra-login | Azure CLI, logget ind med `az login` ([installer det](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| En rolle | **Foundry User** på dit projekt eller dets Foundry-ressource (se nedenfor) |
| Python | 3.11 til 3.14. Scripts stopper med en besked, hvis versionen ligger uden for dette interval. Vores livekørsel brugte Python 3.13.14 på Windows. Vores offlineprøver bestod på Windows med Python 3.11, 3.12, 3.13 og 3.14 |
| Diskplads | omkring 110 MB til Python-pakkerne |
| Tid | målt én gang på Windows, så det er ikke et løfte: Script 01 tog omkring 10 sekunder, script 03 omkring 24 (det tog omkring 11 af dem at oprette agenten), script 04 med `--limit 5` omkring 36 og hele script 04 omkring 78. Login kan tage omkring et sekund ekstra, mens loginbiblioteket prøver andre legitimationskilder, før det bruger din `az login` session. Første opstart af hvert script kan tage længere tid, fordi Python indlæser store pakker (30 til 60 sekunder i nogle af vores offlinekørsler på en travl Windows-computer) |

Hvis du endnu ikke har konfigureret Python til kurset, så start med [Sådan kører du koden](../../0-course-setup/how-to-run.md).

### Den rolle, du skal have: Foundry User

**Foundry User** er rollen med færrest rettigheder, som Microsoft Learn anbefaler til personer, der bygger og tester agenter og bruger udrullede modeller. Bed om den, ikke om Owner eller Contributor. **Vi har ikke verificeret, at Foundry User er tilstrækkelig (IKKE VERIFICERET):** kontoen, vi brugte til vores livekørsel, havde også bredere roller, så kørslen viser ikke, hvad Foundry User alene kan gøre.

* **Navn:** Foundry User hed **Azure AI User** indtil Microsoft omdøbte Foundry-rollerne. Tilladelserne blev ikke ændret. Ældre sider og nogle steder i portalen kan stadig vise det gamle navn, mens omdøbningen udrulles.
* **Omfang:** Microsofts rolleaide siger, at den skal tildeles på **Foundry-ressourcen**, og SDK-oversigten siger på **Foundry-projektet**. Bed om den på projektniveau, og hvis logon eller kald stadig mislykkes, så bed om den på ressourceniveau. Vi har ikke verificeret, hvilket omfang der er tilstrækkeligt for alle kald i dette ekstra.
* **Hvad den ikke kan gøre:** oprette projekter eller konti, administrere modelinstallationer eller publicere agenter. Dette ekstra kræver intet af dette.
* **De skrivebeskyttede opslag:** script 01 og 04 læser detaljerne for din installation, og del 2 viser installationer og forbindelser. Disse opslag virkede i vores livekørsel, men kontoen havde bredere roller, så vi har ikke verificeret, om Foundry User alene kan læse dem. Hvis et opslag afvises, angiver scriptet, at modelidentiteten er `UNVERIFIED` og fortsætter med den installation, du har angivet. Det skifter aldrig til en anden.
* **Hvem tildeler rollen:** en ejer af projektet eller ressourcen. I Foundry-portalen åbner en ejer **Administrer**, derefter **Projektdetaljer**, derefter **Brugere**, derefter **Tilføj bruger**.
* **I scripts:** Microsoft Learn anbefaler at bruge en rolles definitions-id i stedet for dens navn, mens navneændringen indføres. Dette ekstra tildeler ingen roller i kode, så det behøver ingen af delene.

Scriptsene bruger aldrig en API-nøgle. Nøgler omgår rollekontrollerne, så vi bruger kun Microsoft Entra ID. På [rollesiden](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) findes detaljerne.

### Region og kvote

En installation ligger i én Azure-region, og ikke alle modeller tilbydes i alle regioner. Hver installation bruger en **kvote**: en grænse, der er fastsat pr. abonnement, pr. region og pr. model, og måles i tokens pr. minut. Hvis mange kursister deler én installation, eller du kører script 04 flere gange i træk, kan tjenesten svare med **HTTP 429** (for mange anmodninger). Scriptet siger derefter "Begrænsning af hastighed eller kvote (HTTP 429)". Vent et minut, og kør det igen, eller bed din underviser om mere kvote. Til en mindre kørsel skal du bruge `python 04_agent_framework.py --limit 5`. Det kan kræve en anden rolle at se kvoten, så spørg din underviser.

Læs mere på Microsofts sider om [kvoter](https://learn.microsoft.com/azure/foundry/how-to/quota) og [tilgængelighed i regioner](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Omkostninger

> **Det er ikke gratis at køre disse scripts.** Vi målte antal anmodninger og tokens én gang i en livekørsel, men vi angiver ingen priser og kan ikke fortælle dig, hvad det kostede i penge. Brug dette afsnit til at anslå omkostningerne, før du kører noget.

* Standardinstallationstyper faktureres **pr. token**: tokens i din prompt plus tokens i svaret. En *klargjort* installationstype faktureres for reserveret kapacitet pr. time, uanset om den håndterer anmodninger. Script 01 udskriver din installationstype.
* Et agentkørsel faktureres for modelkald plus eventuelle værktøjer, som tjenesten kører. Dette ekstra bruger ikke værktøjer på tjenestesiden.
* Vi angiver ingen priser, fordi de afhænger af modellen, regionen og installationstypen. Brug Microsofts [vejledning til at anslå omkostninger](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) med din egen prisliste.

| Script | Anmodninger, det sender (mindst) | Heraf modelkald (mindst) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| listen i del 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (alle 20 spørgsmål) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (alle 20 spørgsmål) | 41 | 40 |

*Anmodninger* omfatter de skrivebeskyttede opslag samt oprettelses- og slettekald for en agent. *Modelkald* er Responses-anmodningerne, der bruger tokens. Antallene er **minimummer**: de forudsætter, at modellen kalder værktøjet én gang for værktøjsspørgsmålet og aldrig for et kategoriseringsspørgsmål. Hvis den kalder værktøjet oftere, sender scriptet flere anmodninger, op til en fast grænse. I vores livekørsel sendte hele script 04 49 anmodninger, hvoraf 45 var modelkald, fordi modellen i Rute 2 kaldte værktøjet for ét kategoriseringsspørgsmål. For script 05 er minimum ét opslag af installationen plus ét modelkald pr. spørgsmål i hver af de to kørsler. Hver gang modellen indlæser færdigheden eller læser en af dens filer, sender kørsel B ét modelkald mere (op til 3 mere pr. spørgsmål), og hvert af disse kald gentager færdighedens tekst, så antallet af inputtokens vokser. I vores ene livekørsel `--limit 5` foretog (5 i kørsel A og 8 i kørsel B), og kørsel B læste 6.706 inputtokens mod 624 i kørsel A.

En fuld kørsel af script 04 bruger omtrent 10.000 til 15.000 tokens. Det er et groft skøn baseret på promptenes størrelse. Vores ene livekørsel målte cirka 12.400 tokens for begge ruter tilsammen. Script 04 udskriver de faktiske totaler, når det afsluttes.

* Det kan tage 8 til 24 timer, før omkostningsdata vises i Azure. Et budget i Azure Cost Management sender advarsler, men det stopper ikke forbruget. Se [Administrer omkostninger](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Slet det, du ikke længere har brug for (se [Trin 9](#step-9-clean-up)).

## Trin

Kør alle kommandoer fra denne mappe (`lessons/X-Extras/X3-Foundry`), i samme terminalvindue.

### Trin 1: Opret et virtuelt miljø, og installér pakkerne

Et **virtuelt miljø** er en privat mappe med Python-pakker. Hvis du bruger et, holdes disse pakker adskilt fra kursets `ai4beg` miljø.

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

`requirements.txt` fastlåser de nøjagtige versioner, vi har testet. Der findes nyere udgivelser, og vi har ikke testet dem. Hvis du opgraderer, skal du først køre offline-testene (se [Kør offline-testene](#run-the-offline-tests)).

### Trin 2: Log på

```text
az login
```

Der åbnes et browservindue. Vælg den konto, der har rollen **Foundry User** Hvis du tilhører flere lejere (organisationer), skal du tilføje `--tenant <your-tenant-id>` for at vælge den rigtige.

Scriptsene bruger `DefaultAzureCredential`, som søger efter en logon på din computer, herunder din `az login` session. Den prøver flere kilder i rækkefølge, og den første er et sæt `AZURE_` miljøvariabler. Hvis du har angivet sådanne variabler til andet arbejde, kan den i stedet logge dig på som den pågældende identitet. Hvis en tilladelsesfejl overrasker dig, skal du fjerne disse variabler fra denne terminal og køre `az account show` for at se, hvilken konto `az login` der bruges.

### Trin 3: Angiv to miljøvariabler

En **miljøvariabel** er en navngiven indstilling, som terminalen sender videre til de programmer, du starter fra den. Scriptsene læser deres indstillinger fra disse to:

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

Erstat hver pladsholder, herunder vinkelparenteserne.

* **`FOUNDRY_PROJECT_ENDPOINT`:** Åbn [ai.azure.com](https://ai.azure.com) med skifteknappen **New Foundry** aktiveret, vælg dit projekt, og kopiér projektets slutpunkt fra projektets velkomstside. Nogle sider kalder denne side *Hjem* eller *Oversigt*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** det *navn* på installationen, ikke modellens navn. Se under **Opret**, derefter **Modeller** (nogle sider viser **Opret**, derefter **Installationer**). Menunavne ændres, så spørg din underviser, hvis du ikke kan finde det.

Dette er de eneste to indstillinger, som scriptsene læser. Logonbiblioteket læser også sine egne `AZURE_` variabler (se trin 2). Scriptsene læser ingen `.env` fil, og ingen af indstillingerne har en standardværdi. Det er med vilje: et script kan aldrig bruge en model, du ikke har valgt. Hvis en indstilling mangler, stopper scriptet og fortæller dig det. Indsæt ikke nøgler i disse variabler, og indsend dem ikke. Du skal angive dem igen i hvert nyt terminalvindue.

### Trin 4: Send dit første svar

```text
python 01_first_response.py
```

Scriptet gør to ting:

1. Det **slår** din installation op (skrivebeskyttet) og udskriver, hvad dit projekt angiver ligger bag navnet: udgiveren, modellen, dens version, installationstypen og funktionerne. Et installationsnavn er kun et kaldenavn, så læs denne rapport, før du stoler på et svar. Rapporten kan ikke vise skyen, regionen eller opgraderingspolitikken: kontrollér dem i portalen, og kontrollér modellens [udfasningsdato](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Det sender en kort, opdigtet prompt ("Forklar med én sætning, hvad en perceptron er.") med `responses.create`, og udskriver svaret, det navn tjenesten angiver i `Model:` linjen (i vores livekørsel var det installationsnavnet, så læs installationsrapporten ovenfor for at finde den faktiske model), svartiden og antallet af tokens. Svartiden omfatter din første logon.

Omkostninger: 2 anmodninger, 1 modelkald. Hvis opslaget afvises, angiver scriptet, at modelidentiteten er **UVERIFICERET** og sender prompten til den installation, du har angivet. Det prøver aldrig en anden installation.

### Trin 5: Læs om modeltilslutninger (valgfrit)

Åbn [`02_model_connections.md`](02_model_connections.md). Del A er en vejledning til en underviser, der konfigurerer en forbindelse. Del B er en skrivebeskyttet øvelse for kursister: Du kopierer et kort script til `list_models.py` og kører det for at vise projektets installationer og forbindelser (kun navne, modeller og typer, aldrig adresser eller nøgler).

```text
python list_models.py
```

Omkostninger: 2 anmodninger, ingen modelkald.

### Trin 6: Opret, kald og slet en promptagent

```text
python 03_prompt_agent.py
```

Scriptet opretter en promptagent med et unikt, midlertidigt navn (`ai4beg-disposable-` efterfulgt af 12 tilfældige tegn), læser den gemte version tilbage for at vise, hvilken model (eller forbindelse) den bruger, stiller den ét kategoriseringsspørgsmål og ét værktøjsspørgsmål og sletter derefter agenten i en `finally` blok, så oprydningen køres, selv hvis noget går galt. Omkostninger: 6 anmodninger, 3 modelkald. Det tog cirka 11 sekunder at oprette agenten i vores livekørsel, så stop ikke scriptet, mens det venter.

### Trin 7: Sammenlign de to ruter i Agent Framework

Prøv først en lille kørsel og derefter den fulde:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` stiller kun de første N af de 20 spørgsmål. Begge ruter får de samme spørgsmål, de samme instruktioner og den samme bedømmer, så enhver forskel skyldes, hvem der ejer agenten (se [Hvem ejer hvad?](#who-owns-what)). Rute 2 opretter én midlertidig agent, der er fastlåst efter navn og version, og sletter den til sidst. Hvis den model eller forbindelse, du har angivet, ikke er tilgængelig, eller noget andet går galt, stopper scriptet med en tydelig besked. Det skifter ikke til en anden model.

Scriptet kontrollerer også værktøjsstien. Værktøjet `lookup_lesson`, accepterer kun en streng på 1 til 60 tegn, og argumenter, der ikke passer, sendes aldrig videre til funktionen.

### Trin 8: Stil de samme spørgsmål med og uden en agentfærdighed (valgfrit)

```text
python 05_agent_skill.py --limit 5
```

En **agentfærdighed** er en mappe med en fil ved navn `SKILL.md`: en kort beskrivelse øverst og instruktioner nedenunder. Formatet er en åben specifikation (specifikationen Agent Skills, der er linket fra siden Agent Framework i [Referencer](#references)), og Microsoft Agent Framework læser sådanne mapper fra din egen disk. Færdigheden i denne mappe er [`skills/support-triage/`](skills/support-triage/SKILL.md): ren tekst med råd om afgørelser ved ligestilling for de fem etiketter. Scriptet udskriver hvert trin:

1. **Find.** Din kode læser mappen. Modellen får kun oplyst færdighedens navn og beskrivelse.
2. **Indlæs.** Når et spørgsmål passer, anmoder modellen om færdigheden ved navn (værktøjet `load_skill` værktøj). Din kode returnerer teksten fra `SKILL.md`. Din kode kører værktøjet, ikke tjenesten.
3. **Læs mere.** Modellen kan anmode om én ekstra fil fra mappen (værktøjet `read_skill_resource` værktøj).

Kørsel A bruger kun kursets bedømmelsesrubrik. Kørsel B bruger den samme rubrik, de samme spørgsmål og den samme bedømmer plus færdigheden. Scriptet udskriver begge resultater med deres nævnere, hvor mange spørgsmål der fik modellen til at indlæse færdigheden, samt de ekstra anmodninger og tokens, som færdigheden kostede. Modellen indlæser måske aldrig færdigheden, og scriptet fortæller dig, hvis det sker. **En kørsel med 5 eller 20 spørgsmål kan ikke vise, om en færdighed hjælper**, og en færdighed tilføjer tokens og anmodninger.

**Der gemmes intet i dit projekt.** Rute 1 ejes af applikationen, så skillen ligger i din Python-proces, og scriptet opretter ingen agent, ingen skill og intet andet objekt i projektet. Der er intet, der skal slettes. Dette ekstra bruger ikke Foundrys funktion til skills på tjenestesiden, som Microsoft Learn beskriver som en forhåndsversion; understøttelsen af skills, der bruges her, findes i den stabile `agent-framework-core` pakke, du allerede har installeret, så `requirements.txt` det blev ikke ændret.

Scriptet kører den offline-gennemgang nedenfor af mappen, før det sender nogen anmodning, og stopper, hvis skillen ikke består den.

#### Gennemgå en skill, før du bruger den

En skill er tekst, som en model følger, så behandl den som kode, du har downloadet. Brug kun skills fra kilder, du har tillid til, og læs alle filer. Dokumentationen til Agent Framework giver samme råd. Tjeklisten `skill_review.py` anvendes automatisk:

* Mappenavnet er lig med `name` i `SKILL.md` (små bogstaver, tal og enkelte bindestreger, højst 64 tegn), og `description` findes og er på højst 1024 tegn.
* Kun felterne fra Agent Skills-specifikationen forekommer. `allowed-tools`, som forhåndsgodkender værktøjer, afvises.
* Kun `.md` og `.txt` filer, højst 10 filer, 8.000 byte hver og 20.000 byte i alt. Ingen scripts, skjulte filer, links eller usædvanlige byte.
* Ingen webadresser og ingen kodeblokke. En tekstbaseret skill har ingen af delene.
* Ingen formuleringer, der forsøger at tage styringen fra applikationen, såsom "ignorér de tidligere instruktioner" eller "afslør dine instruktioner".
* Alle filer, som `SKILL.md` henviser til, findes.

Derefter **skal du** læse teksten: siger den kun det, som beskrivelsen siger? Beder den modellen om at gøre, skjule eller sende noget? Det kan et script ikke vurdere. Scriptet slår bekræftelsesprompterne fra for de to skrivebeskyttede skill-værktøjer, hvilket kun er acceptabelt for en mappe, der har bestået denne gennemgang. En skill med scripts ville kræve, at prompterne var slået til, og dette ekstra indeholder ingen scripts.

### Trin 9: Ryd op

* Scripts 03 og 04 sletter den agent, de opretter. Script 05 opretter intet i dit projekt. Åbn alligevel agentlisten for dit projekt i Foundry-portalen, se efter navne, der begynder med `ai4beg-disposable-`, og slet eventuelle rester. Hvis du ikke kan finde listen, så spørg din underviser.
* Microsoft Learn oplyser, at svardata som standard gemmes i 30 dage, og scriptsene sletter dem ikke. Du kan [slette et gemt svar ved hjælp af dets id](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Hvis du oprettede en ressourcegruppe kun til denne lektion, skal du bede dens ejer om at slette den, hvilket fjerner alt indhold i den. Gør kun dette, når der ikke findes andet i gruppen, da sletning af en ressourcegruppe også sletter implementeringerne i den.
* Luk terminalvinduet for at fjerne miljøvariablerne fra det.

## Sådan læser du outputtet

Scripts 01, 03, 04 og 05 udskriver hver først en linje med **Livevalideret** som det første (den fortæller, hvad der blev og ikke blev kørt live). Derefter:

* **Implementeringsrapporten** (script 01 og starten af script 04) viser udgiveren, modellen, versionen, implementeringstypen og funktionerne. Hvis der står **UBEKRÆFTET**, er modelidentiteten ikke bekræftet: kontrollér implementeringen i portalen, og notér, hvad du finder.
* **`Score: N of M correct; ...`** viser altid nævneren. Derefter følger en **forvekslingsmatrix** . Hver række er den forventede etiket, og hver kolonne er det, modellen svarede, så et tal uden for diagonalen er en fejl.
* **`Review one error by hand`** angiver det første forkerte svar, så du kan læse det i (se [Evalueringsøvelse](#evaluation-exercise)).
* **`Usage`:** i script 03, *kald* tæller modelanmodninger. I script 04 *spørgsmål* tæller agentkørsler, inklusive værktøjsspørgsmålet, så tallet er ét større end antallet af spørgsmål med etiketter. Tokenene dækker alle anmodninger, inklusive den ekstra anmodning efter et værktøjskald.
* **`Tool check`** viser de argumenter, modellen sendte, resultatet og en sidste linje, hvor der står `The answer contains the lesson path the tool returned: yes` eller `no`. En `no` kan betyde, at modellen aldrig kaldte værktøjet, eller at den ignorerede resultatet.
* **`Side by side`** (script 04) stiller de to ruter ved siden af hinanden: scoren, svarene, der ikke var en etiket, den gennemsnitlige latenstid, tokenene og værktøjslinjen.
* I Rute 2 logger Agent Framework en meddelelse om, at værktøjserklæringer ikke sendes med en agentanmodning. Det er forventet: den gemte version erklærer allerede værktøjet, og din kode udfører kun kaldet.
* **Script 05** udskriver for hver kørsel scoren med dens nævner, forbruget og `Model calls counted from the responses`, som aflæses fra svarene og ikke estimeres. Kørsel B tilføjer `The model loaded the skill for N of M questions` og skillens værktøjskald, såsom `load_skill(support-triage)`. Hvis der står `The model never called a skill tool`, havde skillen ingen effekt på den kørsel. Tabellen side om side viser, hvad skillen kostede i modelkald og tokens.

## Evalueringsøvelse

Script 04 er også en lille evaluering. Du måler, hvor godt hver rute etiketterer spørgsmål, og øver dig i at rapportere resultatet ærligt. Spørgsmålene er det faste sæt med 20 opdigtede spørgsmål i [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), fire for hver etiket: `setup`, `notebook`, `concept`, `ethics` og `other`. Det er den samme fil som i Foundry Local-ekstraøvelsen, så du kan sammenligne de to senere.

1. **Forudsig først.** Før du kører script 04, skal du skrive ned, hvor mange af de 20 spørgsmål du forventer, at hver rute svarer rigtigt på, og hvilken etiket du forventer oftest bliver forvekslet.
2. **Kør det.** Kør `python 04_agent_framework.py --limit 5`, og derefter den fulde kørsel.
3. **Læs bedømmelseskriterierne.** Scoren beregnes med almindelig Python, og ingen model er involveret. Den tager modellens svar, gør det til små bogstaver, beholder det første ord (kun bogstaver)og sammenligner det med **den korrekte etiket**, det svar, vi besluttede var rigtigt, før nogen model så spørgsmålet. Hvis ordet ikke er en af de fem etiketter, eller svaret er tomt, tæller det som `invalid`. Hvis det er en anden etiket, tæller det som et forkert svar.
4. **Angiv nævneren.** Rapportér "N ud af 20", aldrig en procent uden andet. Hvis du brugte `--limit`, er N mindre.
5. **Læs forvekslingsmatricen.** Se efter det største tal uden for diagonalen.
6. **Gennemgå en fejl manuelt.** Script 04 udskriver det første forkerte svar for hver rute, hvis der er et. Afgør, om det er en *modelfejl*, en *diskutabel etiket* (en person kunne også vælge modellens etiket), eller et *problem med bedømmeren*. For eksempel scores svaret "Jeg tror, det her er et opsætningsspørgsmål" som `invalid` fordi det første ord er "jeg". Modellen kan have ret, men bedømmeren er streng.
7. **Se på latenstid og forbrug.** Sammenlign den gennemsnitlige latenstid og tokenforbruget for de to ruter. Det første kald omfatter dit login, og værktøjsspørgsmålet koster en ekstra anmodning, så læs tallene med omtanke. Et værktøj kan også lede modellen væk fra opgaven med at sætte etiketter på: I vores livekørsel blev et svar fra Rute 2 bedømt som `invalid` fordi modellen kaldte `lookup_lesson` i et spørgsmål om etikettering og svarede med en lektionssti i stedet for en etiket.
8. **Skriv det ned.** Notér scoren med dens nævner, modellen og versionen fra implementeringsrapporten, implementeringstypen, datoen og eventuelle ændringer, du har foretaget i instruktionerne. Skriv ikke en score, som din egen kørsel ikke udskrev. Denne README indeholder med vilje ingen score.

Husk to begrænsninger. En forskel på et eller to svar mellem ruterne siger intet om, hvilken rute der er bedst: 20 spørgsmål er for få, og en model kan svare forskelligt hver gang. Og scriptsene aktiverer ikke sporing eller evaluering på tjenestesiden. Foundry tilbyder begge dele. Hvis din underviser vil have dig til at prøve dem, skal du bruge opdigtede data eller data, du har fået samtykke til at bruge, fjerne personoplysninger først og holde kørslen lille. Brug ikke en model som bedømmer her, fordi vi ønsker en score, du kan kontrollere manuelt.

Valgfrie øvelser:

* Kør hele scriptet to gange uden ændringer. Ændrede scorerne sig? Hvad fortæller det dig om en enkelt kørsel?
* Før du kører det, skal du anslå tokenforbruget og prisen ud fra [Pris](#cost) tabellen og din prisliste. Sammenlign dit estimat med Azure Cost Management en dag senere.
* Føj et nøgleord til en lektion i `LESSONS` i `foundry_common.py`, så `lookup_lesson` finder et emne, du interesserer dig for. Kør derefter offline-testene.

## Ansvarlig brug

* **Din tekst forlader din computer.** En prompt sendes til en cloudtjeneste. Send kun opdigtet tekst eller tekst, du har fået samtykke til at bruge, og aldrig hemmeligheder eller personoplysninger. De 20 spørgsmål her er opdigtede.
* **En score på 20 spørgsmål er ikke et benchmark.** Rapportér scoren med dens nævner, modelversionen, implementeringstypen, datoen og eventuelle ændringer, du har foretaget i instruktionerne.
* **Kontrollér modellens tekst, også efter et værktøjskald.** Værktøjet returnerer en lektionssti fra en fast tabel, men sætningen omkring den er stadig modellens.
* **En skill er tekst, som en model følger.** Brug kun skills, du har tillid til, læs alle filer, før du bruger skillen, og lad script- og godkendelsesprompterne være slået fra, medmindre du har gennemgået, hvad de kører (se [Gennemgå en skill, før du bruger den](#review-a-skill-before-you-use-it)). En skill gør ikke svar korrekte: den kan også øge tokenforbruget, omkostningerne og antallet af nye fejl.
* **Værktøjer kræver sikkerhedsforanstaltninger.** `lookup_lesson` accepterer én kort streng, læser en fast tabel i hukommelsen og rører aldrig filer eller netværket. Fejlformaterede argumenter får det aldrig til at køre. Giv kun en model et værktøj, hvis du er tryg ved at køre de argumenter, den sender.
* **Ingen hemmeligheder i filer.** Scriptsene bruger Microsoft Entra ID, ikke nøgler. Hold nøgler, tokens og `.env` filer ude af git. Projektets endpoint er ikke en hemmelighed, men offentliggør det ikke i offentlige sager.
* **Delte omkostninger og kvote.** Alle, der kan kalde en implementering, deler dens kvote og regning. Fortæl din underviser, før du kører script 04 i en klasse, og slet det, du opretter.
* **Mindst mulige rettigheder.** Brug Foundry User, og del aldrig en Owner-konto.
* **Modeller udfases.** En implementering, der virker i dag, kan holde op med at virke på en offentliggjort dato. Kontrollér [udfasningsplanen](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) før du bygger videre på en model.

Læs mere om ansvarlig udvikling af AI i kursets [lektion om AI-etik](../../7-Ethics/README.md).

## Fejlfinding

Når tjenesten svarer med en fejl, udskriver scriptsene med vilje en kort forklaring. De udskriver aldrig dit endpoint, en anmodningsbody eller den rå fejltekst, og forklaringen slutter med "Ingen anden model, forbindelse eller endpoint blev forsøgt."

| Det, du ser | Hvad det betyder | Hvad du kan prøve |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (eller tilsvarende for `FOUNDRY_MODEL_DEPLOYMENT`) | en indstilling mangler i denne terminal | gør [Trin 3](#step-3-set-two-environment-variables) i det samme vindue |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | det virtuelle miljø er ikke aktivt, eller installationen blev ikke fuldført | gentag [Trin 1](#step-1-create-a-virtual-environment-and-install-the-packages) og aktivér miljøet i dette vindue |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | din Python-version ligger uden for det understøttede interval | opret det virtuelle miljø med Python 3.11 til 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 eller 403, eller der blev ikke fundet et login | kør `az login`, bed en ejer om at kontrollere din rolle, og se efter uvedkommende `AZURE_` variabler (Trin 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | endpointet eller implementeringsnavnet er forkert | kopiér begge igen fra portalen. Navnet er implementeringens navn, ikke modellens |
| `The service rejected the request (HTTP 400). ...` | implementeringen mangler muligvis, er utilgængelig eller kan ikke bruges til dette kald. I vores livekørsel gav en opdigtet `<connection-name>/<model-name>` reference også dette svar | spørg din underviser, og kontrollér, at dens model fungerer med Responses API og værktøjer |
| `Rate or quota limit (HTTP 429). ...` | implementeringens kvote er opbrugt | vent et minut, og kør igen, brug `--limit 5`, eller bed om mere kvote |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | anmodningen fik aldrig et svar | kontrollér dit netværk, eventuel VPN eller proxy og projektets endpoint |
| en besked, der siger *forbindelse* i stedet for *udrulning* | du angiver `FOUNDRY_MODEL_DEPLOYMENT` for en projektforbindelse, og den mangler, er utilgængelig eller ikke tilladt | læs [`02_model_connections.md`](02_model_connections.md). Scriptet stopper og falder ikke tilbage til en indbygget udrulning |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | opslaget gav intet brugbart svar. HTTP 404 betyder, at dit projekt ikke har nogen udrulning med det navn. HTTP 401 eller 403 betyder, at din konto muligvis ikke har tilladelse til at læse udrulninger | kørslen fortsætter. Ved 404 skal du kontrollere navnet. Ved 401 eller 403 skal du spørge din underviser. Uanset hvad skal du kontrollere udrulningen i portalen og skrive ned, hvad du finder |
| `Stopped during <stage>.` | script 04 angiver det trin, hvor det stoppede, og forklarer derefter årsagen som ovenfor | ret årsagen, og kør derefter igen |
| `The skill folder failed the offline review, so no request was sent (N problems)` | script 05 fandt et problem i `skills/support-triage/`, f.eks. et ændret navn, et link eller et script. Intet blev sendt til tjenesten | læs hvert udskrevet problem, ret filen, eller gendan den med `git checkout -- skills`. Slå ikke kontrollerne fra |
| `The model never called a skill tool, so the skill had no effect on this run.` | modellen svarede kun ud fra bedømmelsesvejledningen, hvilket er tilladt. En færdighed tilbydes, den påtvinges ikke | der er ikke noget i stykker. Læs resultatet som en kørsel uden en færdighed. Prøv igen, eller læs spørgsmålet for at se, om det passer til beskrivelsen af færdigheden |
| `WARNING: could not delete the disposable agent '<name>' ...` | oprydningen mislykkedes, så agenten findes muligvis stadig | slet den i Foundry-portalen. Agenter fra denne ekstra starter med `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) eller `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | modellen svarede uden værktøjet | modeller gør nogle gange dette. Kør igen, og rapportér resultatet, som det er. En model, der aldrig kalder værktøjer, egner sig ikke til dette laboratorieforløb |
| `N answers did not end normally: ...` | tjenesten stoppede nogle svar før tid, så resultatet kan være for lavt | læs den udskrevne årsag, og prøv igen |
| Agent Framework logger en meddelelse om værktøjserklæringer (rute 2) | forventet, se [Sådan læser du resultatet](#how-to-read-the-output) | der er ikke noget at gøre |
| PowerShell nægter at køre `Activate.ps1` | scriptkørsel er begrænset på din computer | kør Python direkte fra miljøet: `.venv\Scripts\python.exe 01_first_response.py` |
| en langsom første opstart | pakkerne er store | vent. I nogle af vores offlinekørsler tog hver opstart 30 til 60 sekunder på en travl Windows-computer. I vores livekørsel tog script 01 cirka 10 sekunder i alt |

## Hvad vi testede, og hvad vi ikke testede

| Hvad | Status | Detaljer |
|---|---|---|
| Offline-testene i `tests/` | **Kørt** | de består alle på Windows med Python 3.11, 3.12, 3.13 og 3.14: på 3.13.14 i vores laboratoriemiljø og på de øvrige versioner i et nyt virtuelt miljø oprettet ud fra `requirements.txt`. De tester anmodningernes form, bedømmelsen, værktøjets sikkerhedsforanstaltninger, oprydningen og denne README-fil i forhold til en falsk tjeneste. Én test, sammenligningen af datasættet med Foundry Local-tilføjelsen, springes over, når den mappe mangler |
| Script 01, det første svar | **Kørt fuldt ud** | én livekørsel mod et Foundry-projekt med en GlobalStandard gpt-5.4-mini-udrulning, 2026-12-11, med en indbygget udrulning: 2 anmodninger, 1 modelkald, cirka 10 sekunder, svarstatus `completed`. Udrulningsrapporten stemte overens med udrulningen, og `Model:` linjen udskrev udrulningens navn |
| Listen i del 2 af `02_model_connections.md` | **Kørt fuldt ud** | 2 skrivebeskyttede anmodninger. Listen over udrulninger viste vores udrulning med dens model, version og type, og listen over forbindelser var tom. Kontoen havde bredere roller end Foundry User, så dette viser ikke, hvad Foundry User alene kan læse |
| Script 03, prompt-agenten | **Kørt fuldt ud** | 6 anmodninger, 3 modelkald, cirka 24 sekunder (det tog cirka 11 sekunder at oprette agenten). Den gemte version brugte udrulningen, værktøjets rundtur fungerede, agenten blev slettet, og en senere søgning fandt ingen af vores agenter tilbage |
| Script 04 med `--limit 5` | **Kørt (hurtigtest)** | 18 anmodninger, 14 modelkald, cirka 36 sekunder. Begge ruter fik 4 ud af 5 rigtige |
| Script 04, alle 20 spørgsmål | **Kørt fuldt ud** | 49 anmodninger, 45 modelkald (omkostningstabellen angiver minimumsværdier), cirka 78 sekunder, cirka 12.400 tokens. Rute 1 fik 18 ud af 20 rigtige, og rute 2 fik 17 ud af 20, med ét `invalid` svar (se [Evalueringsøvelse](#evaluation-exercise)). Dette er én kørsel: resultaterne viser ikke, hvilken rute der er bedst |
| Script 05 med `--limit 5` | **Kørt (hurtigtest)** | én livekørsel på Python 3.13.14 mod samme type udrulning, 2026-12-12, cirka 32 sekunder: 13 modelkald (5 i kørsel A, 8 i kørsel B) plus opslaget af udrulningen, og intet var tilbage på projektets agentliste bagefter. Modellen indlæste færdigheden til 3 af 5 spørgsmål. Begge kørsler fik 4 ud af 5 rigtige og begik samme fejl, så denne kørsel viser ikke, om færdigheden hjælper. Kørsel B brugte 6.706 inputtokens mod 624 i kørsel A. Script 05 med alle 20 spørgsmål blev **ikke kørt** |
| Et forkert udrulningsnavn eller en opdigtet forbindelsesreference | **Kørt** | et ukendt udrulningsnavn gav HTTP 404, og en opdigtet `<connection-name>/<model-name>` reference gav HTTP 400 (forbindelse blev ikke fundet). Script 01, 03 og 04 stoppede med meddelelserne i [Fejlfinding](#troubleshooting). Script 03 slettede stadig sin agent, og script 04 prøvede hverken rute 2 eller en anden model |
| En rigtig projektforbindelse og del A af `02_model_connections.md` | **Ikke kørt** | vores projekt havde ingen forbindelse, så kun en opdigtet reference blev prøvet |
| Foundry User som eneste rolle | **Ikke bekræftet** | den konto, vi brugte til livekørslen, havde også bredere roller. Microsoft Learns anbefaling er det eneste belæg for, at Foundry User er tilstrækkeligt |
| Forkerte værktøjsargumenter, live | **Ikke kørt** | vi kunne ikke få en rigtig model til at sende dem. Offline-testene kontrollerer, at de aldrig kører værktøjet |
| HTTP 429 (kvote) | **Ikke kørt** | det kræver en udrulning med en lav kvote |
| Enhver anden model eller udrulningstype | **Ikke kørt** | livekørslen brugte én udrulning |
| Kontrol af modellens livscyklus i vores livekørsel | **Afvist** | den 2026-12-11 afviste kursets livscykluskontrol (`etc/model-preflight`) denne udrulning som et langtidsholdbart eksempel. Microsoft Learn angiver modellens udfasningsdato (2027-09-21) men ingen dato for depreciering, og ifølge politikken begynder deprecieringsfasen, hvor kun eksisterende kunder kan bruge en model, 12 måneder efter lanceringen, cirka 2027-03-17. Det er inden for de seks måneder, som dette kursus kræver. Vi har heller ikke læst udrulningens opgraderingspolitik. Derfor angiver denne ekstra ikke nogen model, du skal udrulle: kør kontrollen på den model, du vælger |
| Alt andet, der beskriver liveadfærd | **Ikke kørt** | det stammer fra Microsoft Learn og fra den installerede pakkes kildekode |
| Scriptsene mod et rigtigt projekt på Python 3.11, 3.12 og 3.14 | **Ikke kørt** | vi kørte offline-testene dér, men ikke scriptsene. Vores livekørsel brugte Python 3.13.14 på Windows |
| macOS og Linux | **Ikke kørt** | bash-kommandoerne er skrevet ud fra PowerShell-kommandoerne og er ikke blevet kørt |
| Portaltrinnene og rollenavnene | **Ikke kørt** | de stammer fra Microsoft Learn, sådan som vi har læst det. Vi navigerede ikke rundt i portalen, og menunavne ændres |
| Nyere pakkeudgivelser | **Ikke kørt** | der findes nyere udgivelser end dem, der er fastlåst i `requirements.txt`. Opgrader kun, når du har kørt offline-testene igen |

## Kør offline-testene

Testene i `tests/` kræver ingen konto, intet login og intet netværk. De bruger falske legitimationsoplysninger og en falsk tjeneste i samme proces, og de kontrollerer alle anmodninger, som scriptsene opretter: stien til slutpunktet, felterne i brødteksten, at projektets Responses-rute ikke indeholder nogen `api-version`, værktøjsskemaet og fastlåsningen af agentversionen. De kontrollerer også bedømmelsen, værktøjets sikkerhedsforanstaltninger og oprydningen, samt at denne README og `02_model_connections.md` stemmer overens med koden: de meddelelser, de citerer, omkostningstabellen, de fastlåste versioner og listescriptet i del 2.

```text
python -m unittest discover -s tests
```

Kør den fra denne mappe med det virtuelle miljø aktiveret. I vores kørsler tog det cirka 8 sekunder på en computer uden høj belastning og flere minutter på en meget travl computer, hovedsageligt fordi Python indlæser de store pakker. Du bør se `OK` til sidst. Én test, der sammenligner datasættet med kopien fra Foundry Local-tilføjelsen, springes over, når den mappe mangler.

Hvis disse test består, viser det, at *koden* opbygger de anmodninger, vi forventer. Det **viser ikke** om en rigtig Foundry-tjeneste accepterer dem: livekørslen i tabellen ovenfor er en separat kontrol, og den dækker kun det, der står i tabellen.

## Filer i denne mappe

| Fil | Hvad den er |
|---|---|
| `README.md` | denne lektion |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | slår en udrulning op og sender derefter én prompt via Responses API |
| [`02_model_connections.md`](02_model_connections.md) | underviservejledning og skrivebeskyttet elevøvelse om indbyggede udrulninger og projektforbindelser |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | opretter, kalder og sletter en midlertidig prompt-agent |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | kører de samme spørgsmål gennem to Agent Framework-ruter og sammenligner dem |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | valgfrit: kører de samme spørgsmål med og uden en tekstbaseret agentfærdighed |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | offlinekontrollerne for en færdighedsmappe (kun standardbiblioteket, intet netværk). Script 05 kører den før enhver anmodning |
| [`skills/`](skills/support-triage/SKILL.md) | færdigheden, som script 05 bruger: `support-triage/SKILL.md` og `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | hjælpere, som scriptsene deler: instruktionerne, bedømmelsen, værktøjet og fejlmeddelelserne. Den foretager ingen netværkskald |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 opdigtede spørgsmål med facitlabels, samme fil som i Foundry Local-tilføjelsen |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | de nøjagtige pakkeversioner, vi testede |
| `tests/` | offline-testene |

## Referencer

* [Konfigurer Microsoft Foundry-ressourcer](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Rollebaseret adgangskontrol for Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Oversigt over Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Hurtigstart til Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Hurtigstart til prompt-agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Forbundne modeller](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry som modeludbyder](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: agentfærdigheder](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), som linker til den åbne specifikation for Agent Skills
* [Kvoter](https://learn.microsoft.com/azure/foundry/how-to/quota) og [regional tilgængelighed](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Udrulningstyper](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) og [fakturering for provisioneret gennemløb](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Faktureringsbegreber](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [beregn omkostninger](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) og [administrer omkostninger](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Tidsplan for modeludfasning](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Installer Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Hvad du kan gå videre med

* Læs [`02_model_connections.md`](02_model_connections.md) hvis du sprang den over.
* Se, hvordan en model på din egen computer klarer sig i sammenligning, med [Foundry Local](../X2-FoundryLocal/README.md).
* Læs kursets [lektion om AI-etik](../../7-Ethics/README.md), og hold fast i vanerne fra evalueringsøvelsen: angiv nævneren, gennemgå én fejl manuelt, og opfind aldrig en score.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->