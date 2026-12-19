# Bruk Microsoft Foundry i skyen (Valgfritt tillegg)

> **Livevalidert mot et Foundry-prosjekt med en GlobalStandard gpt-5.4-mini-distribusjon, 2026-12-11**, med bare en innebygd distribusjon. **Ikke livevalidert:** prosjekttilkoblinger, andre modeller, Foundry User som eneste rolle, HTTP 429-begrensninger, feilformaterte verktøyargumenter og alle systemer bortsett fra Windows med Python 3.13 (se [Hva vi testet, og hva vi ikke testet](#what-we-tested-and-what-we-did-not)).
>
> **Dette tillegget krever et Azure-abonnement og kan koste penger** (se [Kostnader](#cost)). Hvis du ikke har et abonnement, kan du begynne med [Foundry Local](../X2-FoundryLocal/README.md), som kjører en modell på din egen datamaskin uten konto.

Velkommen! I det meste av kurset kjører koden på din egen datamaskin. Dette valgfrie tillegget viser hva som endrer seg når modellen kjører i **skyen**, i et **Microsoft Foundry-prosjekt** som du eller instruktøren din eier. Du sender en første forespørsel, lærer hvordan modeller kobles til et prosjekt, oppretter og kaller en liten **promptagent**, og kjører deretter de samme 20 merkingsspørsmålene gjennom to ruter i **Microsoft Agent Framework**, slik at du kan sammenligne rutene med én fast vurderingsrubrikk.

Ingen av de andre leksjonene er avhengige av denne, så du kan hoppe over den nå og komme tilbake når du vil.

| Del | Fil | Dette gjør du |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | Finn ut hvilken modell som ligger bak distribusjonsnavnet ditt, og send deretter én kort, oppdiktet forespørsel |
| 2 | [`02_model_connections.md`](02_model_connections.md) | Lær de to måtene en modell kobles til et prosjekt på, og se hva prosjektet ditt har (skrivebeskyttet) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | Opprett en versjonert promptagent med et navn som kan kastes, kall den og slett den |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | Kjør de samme spørsmålene og den samme vurderingsrubrikken gjennom to Agent Framework-ruter, og sammenlign dem |
| 5 (valgfritt) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | Kjør de samme spørsmålene med og uten en liten, tekstbasert **agentferdighet**, og se når modellen laster den inn |

## Dette lærer du

* Hva et Foundry-prosjekt, et prosjektslutpunkt og en modelldistribusjon er
* Hvordan du logger på med Microsoft Entra ID i stedet for en API-nøkkel, og hvilken rolle du trenger
* Hvordan du sender en forespørsel til Responses API med Azure AI Projects SDK, og hvordan du kontrollerer hvilken modell som faktisk ligger bak et distribusjonsnavn
* Forskjellen mellom en innebygd distribusjon og en prosjekttilkobling til en modell i en annen ressurs
* Hvordan du oppretter, kaller og sletter en versjonert promptagent
* Hvordan en applikasjonseid agent skiller seg fra en tjenesteadministrert agent, ved bruk av samme oppgave og samme vurderingsrubrikk
* Hvordan du vurderer svar med en fast vurderingsrubrikk, oppgir nevneren og gjennomgår én feil manuelt
* Hva en agentferdighet er, hvordan den når en modell trinn for trinn, og hvordan du gjennomgår en ferdighet før du stoler på den (valgfri del 5)
* Hva en første forespørsel, en agentkjøring og en hel leksjon kan koste, før du kjører dem

## Hva er Microsoft Foundry?

**Microsoft Foundry** er Microsofts skyplattform for å bygge AI-apper og agenter. Du organiserer arbeidet ditt i et **prosjekt**. Et prosjekt inneholder **modelldistribusjonene dine**, agentene dine og tilkoblingene dine til andre ressurser, og har én nettadresse, **prosjektslutpunktet**. Koden din logger på med **Microsoft Entra ID**, påloggingstjenesten som beskytter Azure-kontoen din, og tjenesten avgjør hva kontoen din kan gjøre gjennom en **rolle**.

Her er noen begreper som brukes i dette tillegget:

| Begrep | Betydning her |
|---|---|
| Foundry-prosjekt | et arbeidsområde i Azure-abonnementet ditt som inneholder distribusjonene, agentene og tilkoblingene dine |
| prosjektslutpunkt | nettadressen til prosjektet ditt, på formen `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`. Den er ikke en hemmelighet, men ikke legg den ut offentlig |
| modelldistribusjon | en navngitt kopi av en modell som prosjektet ditt kan kalle. Den som oppretter den, velger navnet, så et distribusjonsnavn er et kallenavn, ikke et bevis på hvilken modell det er |
| Responses API | forespørselsformatet som skriptene bruker for å sende en ledetekst og få et svar. På et prosjektslutpunkt er det kompatibelt med OpenAI Responses API |
| Microsoft Entra ID | Microsofts påloggingstjeneste. Du logger på én gang med `az login`, og skriptene bruker denne påloggingen videre. Ingen API-nøkkel er involvert |
| rolle | et sett med tillatelser i Azure. Rollen med minst mulige privilegier for dette tillegget er **Foundry User** (se [Rollen du trenger](#the-role-you-need-foundry-user)) |
| token | en liten tekstbit, omtrent et kort ord eller en del av et ord. Modeller leser og skriver tokens, og tjenesten fakturerer vanligvis per token |
| promptagent | en modell, instruksjoner og valgfrie verktøy som lagres i prosjektet ditt under et navn og et versjonsnummer |
| verktøy | en vanlig funksjon som modellen kan *be* koden din om å kjøre. Her er det et skrivebeskyttet oppslag i en kursleksjon |
| Microsoft Agent Framework | Microsofts åpen kildekode-bibliotek for å bygge agenter i Python og .NET. Dette tillegget bruker Python-pakken |

Foundry har fått nytt navn over tid. Eldre sider og skjermbilder kan bruke navnet *Azure AI Foundry* eller *Azure AI Studio*, og rollene har også fått nye navn. Foundry-portalen har en **New Foundry** bryter. Sørg for at den er slått på, for trinnene nedenfor viser til den nye portalen.

## Foundry Local eller et driftet Foundry-prosjekt?

Begge alternativene bruker ordet *Foundry*, men de er forskjellige ting. Foundry Local kjører en modell på datamaskinen din. Et driftet Foundry-prosjekt kjører den i skyen.

| | Foundry Local ([det andre tillegget](../X2-FoundryLocal/README.md)) | Driftet Foundry-prosjekt (dette tillegget) |
|---|---|---|
| Hvor modellen kjører | på din egen datamaskin | i skyen, i Azure-området for distribusjonen din |
| Hva du trenger | ingen konto, nøkkel eller betaling | et Azure-abonnement, et Foundry-prosjekt, en modelldistribusjon og en rolle |
| Kostnad | ingen kostnad for tjenesten. Den bruker prosessoren og disken på datamaskinen din | vanligvis fakturert per token, så hver kjøring koster noe |
| Pålogging | ingen | Microsoft Entra ID (`az login`) |
| Hvilken modell | den du velger og laster ned | modellen bak distribusjonsnavnet ditt. Et navn er ikke en identitet, så skript 01 leser det tilbake |
| Hvor teksten din sendes | ledetekster og svar behandles på datamaskinen din | ledetekstene dine sendes til tjenesten. Bruk bare oppdiktede data eller data du har samtykke til å bruke |
| Hvem som sørger for at modellen er tilgjengelig | du, som en fil på disken din | tjenesten og eieren av distribusjonen. Modeller avvikles etter en publisert tidsplan |
| Hva som kan gå galt | en stor nedlasting, en treg datamaskin | problemer med pålogging eller roller, kvotegrenser (HTTP 429), en distribusjon som mangler eller er avviklet, en uventet regning |
| Passer godt for | læring uten konto | et felles klasseprosjekt, agenter som en tjeneste lagrer for deg, og øving på vanene virkelige prosjekter krever |

Hvis alt dette er nytt for deg, kan du begynne med tillegget [Foundry Local](../X2-FoundryLocal/README.md) først. Det er første trinn: det krever ikke noe abonnement og lærer deg vurderingsideene som dette tillegget bruker igjen.

En driftet modell kan også kalles direkte via adressen til Azure-ressursen den ligger i, uten et prosjekt. Denne ruten har ingen agenter, evalueringer eller Foundry-plattformverktøy, så dette tillegget bruker den ikke, og vi har ikke testet den.

## Hvem eier hva?

Skript 01 er det enkleste tilfellet: Koden din sender en ledetekst rett til en distribusjon i prosjektet ditt, og ingenting lagres bortsett fra svaret (se [Kostnader](#cost)). Skript 03 og 04 legger til *agenter*, og ordet *agent* kan bety to forskjellige ting. Les denne tabellen før du kjører skript 04:

| | Rute 1: applikasjonseid (`Agent` + `FoundryChatClient`) | Rute 2: tjenesteadministrert (`FoundryAgent`) |
|---|---|---|
| Hva det er | et `Agent` objekt som finnes i Python-prosessen din og kaller distribusjonen din | en klient for en agent som er lagret i prosjektet ditt og knyttet til et navn og et versjonsnummer |
| Hvem som eier instruksjonene og vurderingsrubrikken | skriptet ditt | den lagrede agentversjonen (skript 04 oppretter en som kan kastes, fra den samme teksten) |
| Hvem som erklærer verktøyet | skriptet ditt | den lagrede agentversjonen |
| Hvem som kjører funksjonen | skriptet ditt | skriptet ditt. Tjenesten kjører aldri `lookup_lesson`; den ber koden din om å kjøre den |
| Hvilken modell | distribusjonen som er navngitt i `FOUNDRY_MODEL_DEPLOYMENT` | modellen (eller tilkoblingen) som er lagret i agentversjonen. Agent Framework angir ingen modell for denne ruten |
| Hva som lagres i prosjektet ditt | svar, lagret i 30 dager som standard | agenten og versjonene dens, samt svar |
| Hva du må rydde opp i | ingenting du har opprettet manuelt | agenten som kan kastes. Skriptene sletter den i en `finally` blokk |
| Hva du betaler for | modeltokens | modeltokens (en agentkjøring faktureres for modellkallene og eventuelle verktøy; dette tillegget bruker ikke verktøy på tjenestesiden) |

* **Hvert spørsmål starter på nytt** i begge rutene. Innenfor ett spørsmål viser oppfølgingsforespørselen etter et verktøykall til den forrige responsen ved hjelp av ID-en dens: begge rutene sender `previous_response_id` for den oppfølgingen. Livekjøringen vår bekreftet at en ekte tjeneste godtar denne oppfølgingen i skript 03 og i begge rutene i skript 04.
* En `Agent` i Python-prosessen din er **ikke** en agent som driftes av Foundry. Utrulling av en driftet agent og bygging av systemer med flere agenter er utenfor omfanget av dette tillegget.
* Skriptene bruker ikke den eldre Assistants API (tråder og kjøringer) og ingen funksjoner som bare er tilgjengelige i forhåndsversjoner.

## Før du begynner

I en klasse klargjør instruktøren vanligvis prosjektet, distribusjonen og rollen. Hvis du jobber alene, viser Microsofts [hurtigstart for konfigurering av Foundry-ressurser](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) hvordan.

| Dette trenger du | Detaljer |
|---|---|
| Et Azure-abonnement | ditt eget, skolens eller instruktørens. Dette tillegget kan koste penger, så les [Kostnader](#cost) først |
| Et Foundry-prosjekt | opprettet i Foundry-portalen på [ai.azure.com](https://ai.azure.com) med **New Foundry** bryteren slått på. Du trenger prosjektets prosjektslutpunkt |
| En modelldistribusjon i prosjektet | en distribusjon med en modell som støtter Responses API og verktøykall, i et område der du har kvote. Dette tillegget anbefaler ingen modell: spør instruktøren hvilken distribusjon du skal bruke. Den bør være tilgjengelig i minst seks måneder etter kurset, så sjekk avviklingsdatoen |
| Pålogging med Microsoft Entra | Azure CLI, pålogget med `az login` ([installer den](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| En rolle | **Foundry User** for prosjektet ditt eller Foundry-ressursen (se nedenfor) |
| Python | 3.11 til 3.14. Skriptene stopper med en melding hvis versjonen er utenfor dette området. Livekjøringen vår brukte Python 3.13.14 på Windows. Våre frakoblede tester består på Windows med Python 3.11, 3.12, 3.13 og 3.14 |
| Diskplass | omtrent 110 MB for Python-pakkene |
| Tidsbruk | målt én gang på Windows, så dette er ingen garanti: skript 01 tok omtrent 10 sekunder, skript 03 omtrent 24 (det tok omtrent 11 sekunder å opprette agenten), skript 04 med `--limit 5` omtrent 36, og hele skript 04 omtrent 78. Pålogging kan ta omtrent ett sekund ekstra mens påloggingsbiblioteket prøver andre legitimasjonskilder før det bruker `az login` økten. Første oppstart av hvert skript kan ta lengre tid fordi Python laster inn store pakker (30 til 60 sekunder i noen av de frakoblede kjøringene våre på en travel Windows-datamaskin) |

Hvis du ikke har satt opp Python for kurset ennå, kan du begynne med [Slik kjører du koden](../../0-course-setup/how-to-run.md).

### Rollen du trenger: Foundry User

**Foundry User** er rollen med minst mulige privilegier som Microsoft Learn anbefaler for dem som bygger og tester agenter og bruker distribuerte modeller. Be om denne rollen, ikke Owner eller Contributor. **Vi har ikke bekreftet at Foundry User er tilstrekkelig (IKKE VERIFISERT):** kontoen vi brukte for livekjøringen vår hadde også bredere roller, så kjøringen viser ikke hva Foundry User alene kan gjøre.

* **Navn:** Foundry User het **Azure AI User** fram til Microsoft ga Foundry-rollene nye navn. Tillatelsene ble ikke endret. Eldre sider og noen steder i portalen kan fortsatt vise det gamle navnet mens navneendringen innføres.
* **Omfang:** Microsofts rollebekrivelse sier at du skal tildele den på **Foundry-ressursen**, og SDK-oversikten sier at den skal tildeles på **Foundry-prosjektet**. Be om den på prosjektnivå, og be om den på ressursnivå hvis pålogging eller kall fortsatt mislykkes. Vi har ikke verifisert hvilket omfang som er tilstrekkelig for hvert kall i dette tillegget.
* **Hva den ikke kan gjøre:** opprette prosjekter eller kontoer, administrere modelldistribusjoner eller publisere agenter. Dette tillegget trenger ingen av disse funksjonene.
* **De skrivebeskyttede oppslagene:** skript 01 og 04 leser detaljene om distribusjonen din, og del 2 viser distribusjoner og tilkoblinger. Disse oppslagene fungerte i den direkte kjøringen vår, men kontoen hadde bredere roller, så vi har ikke verifisert at Foundry User alene gir tilgang til å lese dem. Hvis et oppslag avvises, sier skriptet at modellidentiteten er `UNVERIFIED` og fortsetter med distribusjonen du oppga. Det bytter aldri til en annen.
* **Hvem som tildeler den:** en eier av prosjektet eller ressursen. I Foundry-portalen åpner en eier **Administrer**, deretter **Prosjektdetaljer**, deretter **Brukere**, deretter **Legg til bruker**.
* **I skriptene:** Microsoft Learn anbefaler å bruke en rolldefinisjons-ID i stedet for navnet mens navneendringen rulles ut. Dette tillegget tildeler ingen roller i kode, så det trenger ingen av delene.

Skriptene bruker aldri en API-nøkkel. Nøkler hopper over rollekontrollene, så vi bruker bare Microsoft Entra ID. Se [rollebekrivelsen](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) for mer informasjon.

### Region og kvote

En distribusjon ligger i én Azure-region, og ikke alle modeller tilbys i alle regioner. Hver distribusjon bruker av en **kvote**: en grense som er angitt per abonnement, region og modell, og måles i tokener per minutt. Hvis mange kursdeltakere deler én distribusjon, eller du kjører skript 04 flere ganger på rad, kan tjenesten svare med **HTTP 429** (for mange forespørsler). Skriptet sier da «Begrensning for hastighet eller kvote (HTTP 429)». Vent et minutt og kjør det på nytt, eller be instruktøren om mer kvote. Bruk `python 04_agent_framework.py --limit 5`for en mindre kjøring. Det kan kreves en annen rolle for å vise kvoten, så spør instruktøren.

Les mer på Microsofts sider om [kvoter](https://learn.microsoft.com/azure/foundry/how-to/quota) og [regiontilgjengelighet](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### Kostnader

> **Det er ikke gratis å kjøre disse skriptene.** Vi målte antall forespørsler og tokener én gang i en direkte kjøring, men vi oppgir ingen priser og kan ikke si hvor mye det kostet. Bruk denne delen til å anslå kostnadene før du kjører noe.

* Standard distribusjonstyper faktureres **per token**: tokenene i ledeteksten din pluss tokenene i svaret. En *klargjort* distribusjonstype faktureres for reservert kapasitet per time, enten den håndterer forespørsler eller ikke. Skript 01 skriver ut distribusjonstypen din.
* En agentkjøring faktureres for modellkallene sine, pluss eventuelle verktøy som tjenesten kjører. Dette tillegget bruker ingen verktøy på tjenestesiden.
* Vi oppgir ingen priser, fordi de avhenger av modellen, regionen og distribusjonstypen. Bruk Microsofts [veiledning for kostnadsanslag](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) sammen med din egen prisliste.

| Skript | Forespørsler som sendes (minst) | Hvorav modellkall (minst) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| oppføringen i del 2 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (alle 20 spørsmålene) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (alle 20 spørsmålene) | 41 | 40 |

*Forespørsler* omfatter skrivebeskyttede oppslag samt opprettings- og slettingskall for en agent. *Modellkall* er Responses-forespørslene som bruker tokener. Antallene er **minimumstall**: de forutsetter at modellen kaller verktøyet én gang for verktøyspørsmålet, og aldri for et kategoriseringsspørsmål. Hvis den kaller verktøyet oftere, sender skriptet flere forespørsler, opptil en fast grense. I den direkte kjøringen vår sendte hele skript 04 49 forespørsler, hvorav 45 var modellkall, fordi modellen i rute 2 kalte verktøyet for et kategoriseringsspørsmål. For skript 05 er minimumet ett oppslag av distribusjonen pluss ett modellkall per spørsmål i hver av de to kjøringene. Hver gang modellen laster inn ferdigheten eller leser en av filene dens, sender kjøring B ett ekstra modellkall (opptil 3 ekstra per spørsmål), og hvert av disse kallene gjentar teksten til ferdigheten, så antallet inndatatokener øker. I den ene direkte kjøringen vår `--limit 5` utførte (5 i kjøring A og 8 i kjøring B), og kjøring B leste 6 706 inndatatokener mot 624 i kjøring A.

En full kjøring av skript 04 bruker omtrent 10 000 til 15 000 tokener. Dette er et grovt anslag basert på størrelsen på ledetekstene. I den ene direkte kjøringen vår målte vi omtrent 12 400 tokener for begge rutene samlet. Skript 04 skriver ut de faktiske totalene når det er ferdig.

* Det kan ta 8 til 24 timer før kostnadsdata vises i Azure. Et budsjett i Azure Cost Management sender varsler, men stopper ikke forbruket. Se [Administrer kostnader](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* Slett det du ikke lenger trenger (se [Trinn 9](#step-9-clean-up)).

## Trinn

Kjør alle kommandoer fra denne mappen (`lessons/X-Extras/X3-Foundry`), i det samme terminalvinduet.

### Trinn 1: Opprett et virtuelt miljø og installer pakkene

Et **virtuelt miljø** er en privat mappe med Python-pakker. Når du bruker et slikt miljø, holdes disse pakkene adskilt fra kursets `ai4beg` miljø.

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

`requirements.txt` låser de nøyaktige versjonene vi testet. Det finnes nyere versjoner, og vi har ikke testet dem. Hvis du oppgraderer, kjør de frakoblede testene først (se [Kjør de frakoblede testene](#run-the-offline-tests)).

### Trinn 2: Logg på

```text
az login
```

Et nettleservindu åpnes. Velg kontoen som har rollen **Foundry User** Hvis du tilhører flere leiere (organisasjoner), legger du til `--tenant <your-tenant-id>` for å velge riktig leier.

Skriptene bruker `DefaultAzureCredential`, som ser etter en pålogging på datamaskinen din, inkludert `az login` økten din. Den prøver flere kilder i rekkefølge, og den første er et sett med `AZURE_` miljøvariabler. Hvis du har angitt slike variabler for annet arbeid, kan den i stedet logge deg på som denne identiteten. Hvis en tillatelsesfeil overrasker deg, fjerner du disse variablene fra denne terminalen og kjører `az account show` for å se hvilken konto `az login` som brukes.

### Trinn 3: Angi to miljøvariabler

En **miljøvariabel** er en navngitt innstilling som terminalen sender til programmene du starter fra den. Skriptene leser innstillingene sine fra disse to:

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

Erstatt hver plassholder, inkludert vinkelparentesene.

* **`FOUNDRY_PROJECT_ENDPOINT`:** åpne [ai.azure.com](https://ai.azure.com) med veksleknappen **New Foundry** aktivert, velg prosjektet ditt, og kopier prosjektsluttpunktet fra velkomstsiden til prosjektet. Noen sider kaller denne siden *Hjem* eller *Oversikt*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** det *navnet* på distribusjonen, ikke navnet på modellen. Se under **Bygg**, deretter **Modeller** (noen sider bruker navnet **Bygg**, deretter **Distribusjoner**). Menynavn endres, så spør instruktøren hvis du ikke finner det.

Dette er de eneste to innstillingene skriptene leser. Påloggingsbiblioteket leser også sine egne `AZURE_` variabler (se trinn 2). Skriptene leser ingen `.env` fil, og ingen av innstillingene har en standardverdi. Det er med vilje: et skript kan aldri bruke en modell du ikke har valgt. Hvis en innstilling mangler, stopper skriptet og gir deg beskjed. Ikke legg nøkler i disse variablene, og ikke legg dem inn i versjonskontroll. Du må angi dem på nytt i hvert nytt terminalvindu.

### Trinn 4: Send det første svaret ditt

```text
python 01_first_response.py
```

Skriptet gjør to ting:

1. Det **slår opp** distribusjonen din (skrivebeskyttet) og skriver ut det prosjektet oppgir at navnet viser til: utgiveren, modellen, versjonen, distribusjonstypen og funksjonene. Et distribusjonsnavn er bare et kallenavn, så les denne rapporten før du stoler på et svar. Rapporten kan ikke vise skyen, regionen eller oppgraderingspolicyen: kontroller dette i portalen, og sjekk modellens [utfasingsdato](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. Det sender én kort, oppdiktet ledetekst («Forklar hva en perceptron er med én setning.») med `responses.create`, og skriver ut svaret, navnet tjenesten oppgir i `Model:` linjen (i den direkte kjøringen vår var det distribusjonsnavnet, så les distribusjonsrapporten ovenfor for å finne ut hvilken modell det faktisk er), svartiden og antallet tokener. Svartiden omfatter den første påloggingen din.

Kostnad: 2 forespørsler, 1 modellkall. Hvis oppslaget avvises, sier skriptet at modellidentiteten er **IKKE_VERIFISERT** og sender ledeteksten til distribusjonen du oppga. Det prøver aldri en annen distribusjon.

### Trinn 5: Les om modelltilkoblinger (valgfritt)

Åpne [`02_model_connections.md`](02_model_connections.md). Del A er en veiledning for en instruktør som konfigurerer en tilkobling. Del B er en skrivebeskyttet øvelse for kursdeltakere: Du kopierer et kort skript til `list_models.py` og kjører det for å vise distribusjonene og tilkoblingene i prosjektet (bare navn, modeller og typer, aldri adresser eller nøkler).

```text
python list_models.py
```

Kostnad: 2 forespørsler, ingen modellkall.

### Trinn 6: Opprett, kall og slett en ledetekstagent

```text
python 03_prompt_agent.py
```

Skriptet oppretter en ledetekstagent med et unikt, midlertidig navn (`ai4beg-disposable-` etterfulgt av 12 tilfeldige tegn)og leser den lagrede versjonen tilbake for å vise hvilken modell (eller tilkobling) den bruker, stiller den ett kategoriseringsspørsmål og ett verktøyspørsmål, og sletter deretter agenten i en `finally` blokk, slik at oppryddingen kjøres selv om noe mislykkes. Kostnad: 6 forespørsler, 3 modellkall. I den direkte kjøringen vår tok det omtrent 11 sekunder å opprette agenten, så ikke stopp skriptet mens det venter.

### Trinn 7: Sammenlign de to Agent Framework-rutene

Prøv først en liten kjøring, og deretter hele kjøringen:

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` stiller bare de første N av de 20 spørsmålene. Begge rutene får de samme spørsmålene, de samme instruksjonene og den samme poengberegningen, så eventuelle forskjeller skyldes hvem som eier agenten (se [Hvem eier hva?](#who-owns-what)). Rute 2 oppretter én midlertidig agent som er låst til navn og versjon, og sletter den til slutt. Hvis modellen eller tilkoblingen du oppga, ikke er tilgjengelig, eller noe annet går galt, stopper skriptet med en tydelig melding. Det bytter ikke til en annen modell.

Skriptet kontrollerer også verktøystien. Verktøyet, `lookup_lesson`, godtar bare en streng på 1 til 60 tegn, og argumenter som ikke oppfyller kravene, sendes aldri til funksjonen.

### Trinn 8: Kjør de samme spørsmålene med og uten en agentferdighet (valgfritt)

```text
python 05_agent_skill.py --limit 5
```

En **agentferdighet** er en mappe med en fil som heter `SKILL.md`: en kort beskrivelse øverst og instruksjoner nedenfor. Formatet er en åpen spesifikasjon (spesifikasjonen for Agent Skills, lenket fra Agent Framework-siden under [Referanser](#references)), og Microsoft Agent Framework leser slike mapper fra din egen disk. Ferdigheten i denne mappen er [`skills/support-triage/`](skills/support-triage/SKILL.md): ren tekst med råd om hvordan du bryter uavgjort mellom de fem etikettene. Skriptet skriver ut hvert trinn:

1. **Oppdag.** Koden din leser mappen. Modellen får bare oppgitt ferdighetens navn og beskrivelse.
2. **Last inn.** Når et spørsmål passer, ber modellen om ferdigheten ved navn (verktøyet `load_skill` verktøyet). Koden din returnerer teksten i `SKILL.md`. Koden din kjører verktøyet, ikke tjenesten.
3. **Les mer.** Modellen kan be om én ekstra fil fra mappen (verktøyet `read_skill_resource` verktøyet).

Kjøring A bruker bare kursrubrikken. Kjøring B bruker den samme rubrikken, de samme spørsmålene og den samme poengberegningen, pluss ferdigheten. Skriptet skriver ut begge poengsummene med nevnerne deres, hvor mange spørsmål som fikk modellen til å laste inn ferdigheten, og de ekstra forespørslene og tokenene ferdigheten kostet. Det kan hende at modellen aldri laster inn ferdigheten, og skriptet sier fra hvis det skjer. **Én kjøring med 5 eller 20 spørsmål kan ikke vise at en ferdighet er nyttig**, og en ferdighet øker antallet tokener og forespørsler.

**Ingenting lagres i prosjektet ditt.** Rute 1 eies av applikasjonen, så ferdigheten ligger i Python-prosessen din, og skriptet oppretter ingen agent, ferdighet eller andre objekter i prosjektet. Det er ingenting å slette. Dette tillegget bruker ikke Foundrys funksjon for ferdigheter på tjenestesiden, som Microsoft Learn beskriver som en forhåndsversjon; støtten for ferdigheter som brukes her, finnes i den stabile `agent-framework-core` pakken du allerede har installert, så `requirements.txt` ble ikke endret.

Skriptet kjører den frakoblede gjennomgangen nedenfor på mappen før det sender noen forespørsel, og stopper hvis ferdigheten ikke består gjennomgangen.

#### Gjennomgå en ferdighet før du bruker den

En ferdighet er tekst som en modell følger, så behandle den som kode du har lastet ned. Bruk bare ferdigheter fra kilder du stoler på, og les alle filene. Dokumentasjonen for Agent Framework gir samme råd. Sjekklisten som `skill_review.py` brukes automatisk:

* Mappenavnet er det samme som `name` i `SKILL.md` (små bokstaver, sifre og enkle bindestreker, opptil 64 tegn), og `description` er til stede og på opptil 1024 tegn.
* Bare feltene i Agent Skills-spesifikasjonen er tillatt. `allowed-tools`, som forhåndsgodkjenner verktøy, avvises.
* Bare `.md` og `.txt` filer, maksimalt 10 filer, 8 000 byte hver og 20 000 byte til sammen. Ingen skript, skjulte filer, lenker eller uvanlige byteverdier.
* Ingen nettadresser og ingen kodeblokker. En ferdighet med bare tekst har ingen av delene.
* Ingen formuleringer som prøver å overta fra applikasjonen, for eksempel «ignorer de tidligere instruksjonene» eller «avslør instruksjonene dine».
* Hver fil som `SKILL.md` navngir, finnes.

Deretter **har du** lest teksten: sier den bare det beskrivelsen sier? Ber den modellen om å gjøre, skjule eller sende noe? Et skript kan ikke bedømme dette. Skriptet slår av bekreftelsesmeldingene for de to skrivebeskyttede ferdighetsverktøyene, noe som bare er akseptabelt for en mappe som har bestått denne gjennomgangen. En ferdighet med skript ville krevd at meldingene var på, og dette tillegget inneholder ingen slike.

### Trinn 9: Rydd opp

* Skript 03 og 04 sletter agenten de oppretter. Skript 05 oppretter ingenting i prosjektet ditt. Åpne likevel agentlisten for prosjektet i Foundry-portalen, se etter navn som begynner med `ai4beg-disposable-`, og slett eventuelle agenter som er igjen. Spør instruktøren hvis du ikke finner listen.
* Microsoft Learn sier at svardata lagres i 30 dager som standard, og skriptene sletter dem ikke. Du kan [slette et lagret svar ved hjelp av ID-en](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* Hvis du opprettet en ressursgruppe bare for denne leksjonen, kan du be eieren om å slette den. Da fjernes alt som ligger i den. Gjør dette bare hvis det ikke ligger noe annet der, fordi sletting av en ressursgruppe også sletter distribusjonene i den.
* Lukk terminalvinduet for å fjerne miljøvariablene fra det.

## Slik leser du utdataene

Skript 01, 03, 04 og 05 skriver først ut en linje med **validert i sanntid** først (den sier hva som ble kjørt i sanntid, og hva som ikke ble det). Deretter:

* **Distribusjonsrapporten** (skript 01 og starten av skript 04) viser utgiveren, modellen, versjonen, distribusjonstypen og funksjonene. Hvis det står **IKKE VERIFISERT**, er modellidentiteten ikke bekreftet: sjekk distribusjonen i portalen og skriv ned det du finner.
* **`Score: N of M correct; ...`** viser alltid nevneren sin. En **forvekslingsmatrise** følger. Hver rad er etiketten vi forventet, og hver kolonne er det modellen svarte, så et tall utenfor diagonalen er en feil.
* **`Review one error by hand`** oppgir det første gale svaret, slik at du kan lese det (se [Evalueringsøvelse](#evaluation-exercise)).
* **`Usage`:** i skript 03, *kall* teller modellforespørsler. I skript 04 *spørsmål* teller agentkjøringer, inkludert verktøyspørsmålet, så tallet er én høyere enn antallet spørsmål med etikett. Tokenene omfatter alle forespørsler, inkludert den ekstra forespørselen etter et verktøykall.
* **`Tool check`** viser argumentene modellen sendte, resultatet og en siste linje som sier `The answer contains the lesson path the tool returned: yes` eller `no`. En `no` kan bety at modellen aldri kalte verktøyet, eller at den ignorerte resultatet.
* **`Side by side`** (skript 04) viser de to rutene side om side: poengsummen, svarene som ikke var en etikett, gjennomsnittlig ventetid, tokenene og verktøylinjen.
* I rute 2 logger Agent Framework en melding om at verktøydeklarasjoner ikke sendes med en agentforespørsel. Dette er forventet: den lagrede versjonen deklarerer allerede verktøyet, og koden din kjører bare kallet.
* **Skript 05** skriver ut poengsummen med nevneren sin, forbruket og `Model calls counted from the responses`, som leses fra svarene og ikke estimeres. Kjøring B legger til `The model loaded the skill for N of M questions` og verktøykall for ferdigheter, for eksempel `load_skill(support-triage)`. Hvis det står `The model never called a skill tool`, hadde ferdigheten ingen effekt i den kjøringen. Tabellen side om side viser hva ferdigheten kostet i modellkall og tokener.

## Evalueringsøvelse

Skript 04 er også en liten evaluering. Du måler hvor godt hver rute merker spørsmål, og øver på å rapportere resultatet ærlig. Spørsmålene er det faste settet med 20 oppdiktede spørsmål i [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json), fire for hver etikett: `setup`, `notebook`, `concept`, `ethics` og `other`. Det er den samme filen som i Foundry Local-tillegget, så du kan sammenligne dem senere.

1. **Forutsi først.** Før du kjører skript 04, skriv ned hvor mange av de 20 spørsmålene du forventer at hver rute skal svare riktig på, og hvilken etikett du tror oftest blir forvekslet.
2. **Kjør det.** Kjør `python 04_agent_framework.py --limit 5`, og deretter hele kjøringen.
3. **Les vurderingskriteriene.** Poengsummen beregnes med ren Python, uten at en modell er involvert. Den gjør modellens svar om til små bokstaver, beholder det første ordet (bare bokstaver), og sammenligner det med **fasitetiketten**, svaret vi bestemte var riktig før noen modell så spørsmålet. Hvis ordet ikke er en av de fem etikettene, eller svaret er tomt, telles det som `invalid`. En annen etikett regnes som et galt svar.
4. **Oppgi nevneren.** Rapporter «N av 20», aldri en prosent uten mer informasjon. Hvis du brukte `--limit`, er N mindre.
5. **Les forvekslingsmatrisen.** Se etter det største tallet utenfor diagonalen.
6. **Gå gjennom én feil manuelt.** Skript 04 skriver ut det første gale svaret for hver rute, hvis det finnes. Avgjør om det er en *modelfeil*, en *diskuterbar etikett* (en person kunne også ha valgt modellens etikett), eller et *problem med poengberegningen*. For eksempel får svaret «Jeg tror dette er et oppsettspørsmål» poengsummen `invalid` fordi det første ordet er «jeg». Modellen kan ha rett, men poengberegningen er streng.
7. **Se på ventetid og forbruk.** Sammenlign gjennomsnittlig ventetid og antall tokener for de to rutene. Det første kallet inkluderer innloggingen din, og verktøyspørsmålet koster en ekstra forespørsel, så tolk disse tallene med forsiktighet. Et verktøy kan også lede modellen bort fra oppgaven med å sette etiketter: I sanntidskjøringen vår fikk ett svar fra rute 2 poengsummen `invalid` fordi modellen kalte `lookup_lesson` i et spørsmål som skulle merkes, og svarte med en leksjonssti i stedet for en etikett.
8. **Skriv det ned.** Noter poengsummen med nevneren, modellen og versjonen fra distribusjonsrapporten, distribusjonstypen, datoen og eventuelle endringer du har gjort i instruksjonene. Ikke skriv ned en poengsum som ikke ble skrevet ut i din egen kjøring. Denne README-filen inneholder ingen poengsummer, med vilje.

Husk to begrensninger. En forskjell på ett eller to svar mellom rutene sier ingenting om hvilken rute som er best: 20 spørsmål er for få, og en modell kan svare ulikt hver gang. Skriptene aktiverer heller ikke sporing eller evaluering på tjenestesiden. Foundry tilbyr begge deler. Hvis instruktøren vil at du skal prøve dem, bruker du oppdiktede data eller data du har samtykke til å bruke, fjerner personopplysninger først og holder kjøringen liten. Ikke bruk en modell som sensor her, fordi vi ønsker en poengsum du kan kontrollere manuelt.

Valgfrie øvelser:

* Kjør hele skriptet to ganger uten endringer. Endret poengsummene seg? Hva forteller det deg om én enkelt kjøring?
* Før du kjører det, anslå antall tokener og kostnaden ut fra [kostnads](#cost) tabellen og prislisten din. Sammenlign anslaget med Azure Cost Management dagen etter.
* Legg til et nøkkelord i en leksjon i `LESSONS` i `foundry_common.py`, slik at `lookup_lesson` finner et emne du er interessert i. Kjør deretter de frakoblede testene.

## Ansvarlig bruk

* **Teksten din forlater datamaskinen.** En forespørsel sendes til en skytjeneste. Send bare oppdiktet tekst eller tekst du har samtykke til å bruke, og aldri hemmeligheter eller personopplysninger. De 20 spørsmålene her er oppdiktet.
* **En poengsum på 20 spørsmål er ikke en referansemåling.** Rapporter den med nevneren, modellversjonen, distribusjonstypen, datoen og eventuelle endringer du har gjort i instruksjonene.
* **Kontroller modellens tekst, også etter et verktøykall.** Verktøyet returnerer en leksjonssti fra en fast tabell, men setningen rundt den er fortsatt modellens tekst.
* **En ferdighet er tekst som en modell følger.** Bruk bare ferdigheter du stoler på, les alle filene før du bruker ferdigheten, og la skript- og godkjenningsmeldingene være av bare hvis du har gjennomgått hva de kjører (se [Gjennomgå en ferdighet før du bruker den](#review-a-skill-before-you-use-it)). En ferdighet gjør ikke svarene riktige: Den kan også øke antallet tokener og kostnadene, og føre til nye feil.
* **Verktøy trenger sikkerhetstiltak.** `lookup_lesson` godtar én kort streng, leser fra en fast tabell i minnet og bruker aldri filer eller nettverket. Feilformaterte argumenter fører aldri til at verktøyet kjøres. Gi bare en modell et verktøy hvis du er komfortabel med å kjøre hvilke som helst argumenter den sender.
* **Ingen hemmeligheter i filer.** Skriptene bruker Microsoft Entra ID, ikke nøkler. Hold nøkler, tokener og `.env` filer utenfor git. Prosjektendepunktet er ikke en hemmelighet, men ikke legg det ut i offentlige saker.
* **Felles kostnader og kvoter.** Alle som kan kalle en distribusjon, deler på kvoten og kostnadene. Gi instruktøren beskjed før du kjører skript 04 i en klasse, og slett det du oppretter.
* **Minste privilegium.** Bruk Foundry User, og del aldri en Owner-konto.
* **Modeller fases ut.** En distribusjon som fungerer i dag, kan slutte å fungere på en publisert dato. Sjekk [planen for utfasing](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) før du bygger videre på en modell.

Hvis du vil vite mer om ansvarlig utvikling av KI, kan du se emnets [leksjon om KI-etikk](../../7-Ethics/README.md).

## Feilsøking

Når tjenesten svarer med en feil, skriver skriptene med vilje ut en kort forklaring. De skriver aldri ut endepunktet ditt, en forespørselstekst eller den rå feilteksten, og forklaringen avsluttes med «Ingen andre modeller, tilkoblinger eller endepunkter ble prøvd.»

| Det du ser | Hva det betyr | Hva du kan prøve |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (eller det samme for `FOUNDRY_MODEL_DEPLOYMENT`) | en innstilling mangler i denne terminalen | gjør [trinn 3](#step-3-set-two-environment-variables) i det samme vinduet |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | det virtuelle miljøet er ikke aktivert, eller installasjonen ble ikke fullført | gjenta [trinn 1](#step-1-create-a-virtual-environment-and-install-the-packages) og aktiver miljøet i dette vinduet |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | Python-versjonen din er utenfor det støttede området | opprett det virtuelle miljøet med Python 3.11 til 3.14 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 eller 403, eller ingen innlogging ble funnet | kjør `az login`, be en eier om å kontrollere rollen din, og se etter uvedkommende `AZURE_` variabler (trinn 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | endepunktet eller distribusjonsnavnet er feil | kopier begge på nytt fra portalen. Navnet er distribusjonens navn, ikke modellens |
| `The service rejected the request (HTTP 400). ...` | distribusjonen kan mangle, være utilgjengelig eller ikke kunne brukes til dette kallet. I sanntidskjøringen vår ga også en oppdiktet `<connection-name>/<model-name>` referanse dette svaret | spør instruktøren, og kontroller at modellen fungerer med Responses API og verktøy |
| `Rate or quota limit (HTTP 429). ...` | kvoten for distribusjonen er brukt opp | vent et minutt og kjør på nytt, bruk `--limit 5`, eller be om større kvote |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | forespørselen fikk aldri svar | kontroller nettverket, eventuell VPN eller proxy og prosjektendepunktet |
| en melding som sier *tilkobling* i stedet for *distribusjon* | du angir `FOUNDRY_MODEL_DEPLOYMENT` til en prosjekttilkobling, og den mangler, er utilgjengelig eller ikke tillatt | les [`02_model_connections.md`](02_model_connections.md). Skriptet stopper og går ikke over til en innebygd distribusjon |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | oppslaget fikk ikke noe brukbart svar. HTTP 404 betyr at prosjektet ditt ikke har noen distribusjon med det navnet. HTTP 401 eller 403 betyr at kontoen din kanskje ikke har tillatelse til å lese distribusjoner | kjøringen fortsetter. For 404 må du kontrollere navnet. For 401 eller 403 spør du instruktøren. Uansett bør du kontrollere distribusjonen i portalen og notere hva du finner |
| `Stopped during <stage>.` | script 04 angir trinnet der det stoppet, og forklarer deretter årsaken som ovenfor | rett årsaken, og kjør deretter på nytt |
| `The skill folder failed the offline review, so no request was sent (N problems)` | script 05 fant et problem i `skills/support-triage/`, for eksempel et endret navn, en kobling eller et skript. Ingenting ble sendt til tjenesten | les hvert problem som skrives ut, rett filen, eller gjenopprett den med `git checkout -- skills`. Ikke slå av kontrollene |
| `The model never called a skill tool, so the skill had no effect on this run.` | modellen svarte kun ut fra vurderingsrubrikken, noe som er tillatt. En ferdighet tilbys, den tvinges ikke | ingenting er ødelagt. Les poengsummen som en kjøring uten ferdighet. Prøv igjen, eller les spørsmålet for å se om det passer til beskrivelsen av ferdigheten |
| `WARNING: could not delete the disposable agent '<name>' ...` | oppryddingen mislyktes, så agenten kan fortsatt eksistere | slett den i Foundry-portalen. Agenter fra dette tillegget starter med `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) eller `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | modellen svarte uten verktøyet | modeller gjør dette iblant. Kjør på nytt og rapporter resultatet slik det er. En modell som aldri bruker verktøy, passer ikke til dette laboratoriet |
| `N answers did not end normally: ...` | tjenesten stoppet noen svar tidlig, så poengsummen kan være for lav | les årsaken som skrives ut, og prøv igjen |
| Agent Framework logger et varsel om verktøydeklarasjoner (rute 2) | forventet, se [Slik leser du resultatet](#how-to-read-the-output) | ingenting å gjøre |
| PowerShell nekter å kjøre `Activate.ps1` | skriptkjøring er begrenset på datamaskinen din | kjør Python direkte fra miljøet: `.venv\Scripts\python.exe 01_first_response.py` |
| treg første oppstart | pakkene er store | vent. I noen av våre frakoblede kjøringer tok hver oppstart 30 til 60 sekunder på en travel Windows-datamaskin. I den direktesendte kjøringen vår tok skript 01 omtrent 10 sekunder totalt |

## Hva vi testet, og hva vi ikke testet

| Hva | Status | Detaljer |
|---|---|---|
| De frakoblede testene i `tests/` | **Utført** | alle består på Windows med Python 3.11, 3.12, 3.13 og 3.14: på 3.13.14 i laboratoriemiljøet vårt, og på de andre i et nytt virtuelt miljø opprettet fra `requirements.txt`. De kontrollerer forespørselsformatene, poengberegneren, verktøyets sikkerhetsbarrierer, oppryddingen og denne README-filen opp mot en falsk tjeneste. Én test, sammenligningen av datasettet med Foundry Local-tillegget, hoppes over når mappen mangler |
| Skript 01, det første svaret | **Fullført i sin helhet** | én direktesendt kjøring mot et Foundry-prosjekt med en GlobalStandard gpt-5.4-mini-distribusjon, 2026-12-11, med en innebygd distribusjon: 2 forespørsler, 1 modellkall, omtrent 10 sekunder, svarstatus `completed`. Distribusjonsrapporten samsvarte med distribusjonen, og `Model:` -linjen skrev ut distribusjonsnavnet |
| Oppføringen i del 2 av `02_model_connections.md` | **Fullført i sin helhet** | 2 skrivebeskyttede forespørsler. Distribusjonslisten viste distribusjonen vår med modell, versjon og type, og tilkoblingslisten var tom. Kontoen hadde bredere roller enn Foundry User, så dette viser ikke hva Foundry User alene kan lese |
| Skript 03, prompt-agenten | **Fullført i sin helhet** | 6 forespørsler, 3 modellkall, omtrent 24 sekunder (opprettelsen av agenten tok omtrent 11 av dem). Den lagrede versjonen brukte distribusjonen, verktøyutvekslingen fungerte, agenten ble slettet, og et senere oppslag fant ingen agent fra oss igjen |
| Skript 04 med `--limit 5` | **Utført (røyk)** | 18 forespørsler, 14 modellkall, omtrent 36 sekunder. Begge rutene fikk 4 av 5 riktige |
| Skript 04, alle 20 spørsmålene | **Fullført i sin helhet** | 49 forespørsler, 45 modellkall (kostnadstabellen angir minimumsverdier), omtrent 78 sekunder, omtrent 12 400 tokener. Rute 1 fikk 18 av 20 riktige og rute 2 fikk 17 av 20, med ett `invalid` svar (se [Evalueringsøvelse](#evaluation-exercise)). Dette er én kjøring: poengsummene viser ikke hvilken rute som er best |
| Skript 05 med `--limit 5` | **Utført (røyk)** | én direktesendt kjøring på Python 3.13.14 mot samme type distribusjon, 2026-12-12, omtrent 32 sekunder: 13 modellkall (5 i kjøring A, 8 i kjøring B) i tillegg til distribusjonsoppslaget, og ingenting var igjen i agentlisten til prosjektet etterpå. Modellen lastet ferdigheten for 3 av 5 spørsmål. Begge kjøringene fikk 4 av 5 riktige og gjorde samme feil, så denne kjøringen viser ikke om ferdigheten hjelper. Kjøring B brukte 6 706 inndatatokener mot 624 i kjøring A. Skript 05 på alle 20 spørsmålene ble **ikke kjørt** |
| Et feil distribusjonsnavn eller en oppdiktet tilkoblingsreferanse | **Utført** | et ukjent distribusjonsnavn ga HTTP 404, og en oppdiktet `<connection-name>/<model-name>` referanse ga HTTP 400 (tilkobling ikke funnet). Skript 01, 03 og 04 stoppet med meldingene i [Feilsøking](#troubleshooting). Skript 03 slettet fortsatt agenten, og skript 04 prøvde verken rute 2 eller en annen modell |
| En ekte prosjekttilkobling og del A av `02_model_connections.md` | **Ikke kjørt** | prosjektet vårt hadde ingen tilkobling, så bare en oppdiktet referanse ble prøvd |
| Foundry User som eneste rolle | **Ikke verifisert** | kontoen vi brukte for den direktesendte kjøringen hadde også bredere roller. Microsoft Learn-anbefalingen er det eneste grunnlaget for at Foundry User er tilstrekkelig |
| Feilformede verktøyargumenter, direktesendt | **Ikke kjørt** | vi klarte ikke å få en ekte modell til å sende dem. De frakoblede testene kontrollerer at de aldri kjører verktøyet |
| HTTP 429 (kvote) | **Ikke kjørt** | dette krever en distribusjon med lav kvote |
| Alle andre modeller eller distribusjonstyper | **Ikke kjørt** | den direktesendte kjøringen brukte én distribusjon |
| Livssykluskontrollen av modellen i den direktesendte kjøringen vår | **Avvist** | 2026-12-11 avviste kursets livssykluskontroll denne distribusjonen (`etc/model-preflight`) Microsoft Learn oppgir modellens pensjoneringsdato (2027-09-21) men ingen avviklingsdato, og policyen deres plasserer avviklingsfasen, etter hvilken bare eksisterende kunder kan bruke en modell, 12 måneder etter lansering, omtrent 2027-03-17. Det er innenfor de seks månedene dette kurset krever. Vi leste heller ikke distribusjonens oppgraderingspolicy. Derfor oppgir tillegget ikke noen modell du kan distribuere: kjør kontrollen på modellen du velger |
| Alt annet som beskriver direkte atferd | **Ikke kjørt** | det kommer fra Microsoft Learn og kildekoden til den installerte pakken |
| Skriptene mot et ekte prosjekt på Python 3.11, 3.12 og 3.14 | **Ikke kjørt** | vi kjørte de frakoblede testene der, men ikke skriptene. Den direktesendte kjøringen vår brukte Python 3.13.14 på Windows |
| macOS og Linux | **Ikke kjørt** | bash-kommandoene er skrevet ut fra PowerShell-kommandoene og er ikke kjørt |
| Portaltrinnene og rollenavnene | **Ikke kjørt** | de er basert på Microsoft Learn slik vi har forstått det. Vi navigerte ikke i portalen, og menynavn endres |
| Nyere pakkeutgivelser | **Ikke kjørt** | det finnes nyere utgivelser enn de som er låst til i `requirements.txt`. Oppgrader først etter at du har kjørt de frakoblede testene på nytt |

## Kjør de frakoblede testene

Testene i `tests/` krever ingen konto, ingen pålogging og ikke noe nettverk. De bruker falske legitimasjoner og en falsk tjeneste i samme prosess, og kontrollerer hver forespørsel som skriptene bygger: endepunktbanen, feltene i brødteksten, at Responses-ruten for prosjektet ikke har noen `api-version`, verktøyskjemaet og versjonslåsen for agenten. De kontrollerer også poengberegneren, verktøyets sikkerhetsbarrierer og oppryddingen, og at denne README-filen og `02_model_connections.md` samsvarer med koden: meldingene de siterer, kostnadstabellen, de låste versjonene og oppføringsskriptet i del 2.

```text
python -m unittest discover -s tests
```

Kjør den fra denne mappen med det virtuelle miljøet aktivert. I kjøringene våre tok det omtrent 8 sekunder på en lite belastet datamaskin og flere minutter på en svært travel, hovedsakelig fordi Python laster de store pakkene. Du skal se `OK` på slutten. Én test, som sammenligner datasettet med kopien i Foundry Local-tillegget, hoppes over når mappen mangler.

At disse testene består, viser at *koden* bygger forespørslene som vi forventer. Det **viser** ikke at en ekte Foundry-tjeneste godtar dem: den direktesendte kjøringen i tabellen ovenfor er en separat kontroll, og den dekker bare det tabellen sier.

## Filer i denne mappen

| Fil | Hva den er |
|---|---|
| `README.md` | denne leksjonen |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | slår opp en distribusjon og sender deretter én ledetekst gjennom Responses API |
| [`02_model_connections.md`](02_model_connections.md) | instruktørveiledning og skrivebeskyttet elevøvelse om innebygde distribusjoner og prosjekttilkoblinger |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | oppretter, kaller og sletter en midlertidig prompt-agent |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | kjører de samme spørsmålene gjennom to Agent Framework-ruter og sammenligner dem |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | valgfritt: kjører de samme spørsmålene med og uten en tekstbasert agentferdighet |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | de frakoblede kontrollene for en ferdighetsmappe (bare standardbiblioteket, ikke noe nettverk). Skript 05 kjører den før noen forespørsel |
| [`skills/`](skills/support-triage/SKILL.md) | ferdigheten som skript 05 bruker: `support-triage/SKILL.md` og `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | hjelpere som skriptene deler: instruksjonene, poengberegneren, verktøyet, feilmeldingene. Den foretar ingen nettverkskall |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 oppdiktede spørsmål med fasitetiketter, samme fil som i Foundry Local-tillegget |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | de nøyaktige pakkeversjonene vi testet |
| `tests/` | de frakoblede testene |

## Referanser

* [Konfigurer Microsoft Foundry-ressurser](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Rollebasert tilgangskontroll for Microsoft Foundry](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Oversikt over Foundry SDK](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Hurtigstart for Responses API](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [Hurtigstart for prompt-agent](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [Tilkoblede modeller](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework: Foundry som modelltilbyder](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework: Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework: agentferdigheter](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python), som lenker til den åpne Agent Skills-spesifikasjonen
* [Kvoter](https://learn.microsoft.com/azure/foundry/how-to/quota) og [regional tilgjengelighet](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [Distribusjonstyper](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) og [fakturering for klargjort gjennomstrømning](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [Faktureringskonsepter](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [beregn kostnader](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) og [administrer kostnader](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [Tidsplan for modellpensjonering](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Installer Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## Hva du kan gjøre videre

* Les [`02_model_connections.md`](02_model_connections.md) hvis du hoppet over den.
* Se hvordan en modell på din egen datamaskin kan sammenlignes, med [Foundry Local](../X2-FoundryLocal/README.md).
* Les kursets [leksjon om AI-etikk](../../7-Ethics/README.md), og behold vanene fra evalueringsøvelsen: oppgi nevneren, gjennomgå én feil manuelt, og finn aldri på en poengsum.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->