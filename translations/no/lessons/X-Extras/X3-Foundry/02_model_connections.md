# Modelltilkoblinger: En innebygd utrulling eller en tilkobling til en annen modell?

> **Livevalidert mot et Foundry-prosjekt med en GlobalStandard gpt-5.4-mini-utrulling, 2026-12-11**, bare for del B: oppføringsskriptet ble kjørt én gang i praksis. **Ikke livevalidert:** Del A (instruktørveiledningen og trinnene i portalen), en reell prosjekttilkobling og Foundry User som eneste rolle. Se [README.md](README.md) for hele tillegget, og slutten av denne veiledningen for det som fortsatt ikke er verifisert.

Velkommen! Hver lab i denne mappen sender tekst til en **modell** som kjører i skyen. Koden din sier aldri «bruk denne modellfilen». Den angir noe som finnes i Foundry-prosjektet ditt, og prosjektet finner ut resten. Denne veiledningen forklarer de to typene navn du kan bruke, og hjelper deg med å avgjøre hvilken som er trygg for en undervisningstime.

Den har to deler:

* **Del A** er for *instruktøren*: personen som klargjør Foundry-prosjektet og avgjør hvilke modeller klassen kan bruke.
* **Del B** er for *deltakeren*: en kort, **skrivebeskyttet** øvelse. Den viser hva prosjektet ditt inneholder, slik at du kan skille mellom de to typene navn. Den endrer ingenting.

Du kan lese del B uten å gjøre del A, og du trenger ikke å kjøre noe skript for å lære av denne siden.

## To måter en modell når koden din på

Noen begreper som brukes i denne veiledningen:

| Begrep | Betydning her |
|---|---|
| **utrulling** | en navngitt, klar-til-bruk-kopi av en modell i Foundry-ressursen til prosjektet ditt. Koden din bruker utrullingens *navn*, som noen har valgt, og ikke modellens eget navn |
| **tilkobling** | en kobling som er lagret i prosjektet ditt, til noe utenfor det, for eksempel en modell som allerede er utrullet i en annen Foundry-ressurs, i en Azure OpenAI-ressurs eller bak en gateway. Prosjektet lagrer adressen og påloggingsinformasjonen, slik at koden din ikke |
| **omfang** | hvem som kan bruke en tilkobling: bare ett prosjekt (*prosjektomfang*), eller alle prosjekter i samme ressurs (*ressursomfang*) |
| **bakende** | tjenesten som faktisk kjører modellen bak et navn |
| **gateway** | en tjeneste foran én eller flere bakender som gir dem én enkelt adresse. Azure API Management er et eksempel |
| **alias** | et navn som en gateway gir til en modell den ruter til. Bak et alias avgjør gatewayen hvilken bakende som svarer |
| **administrert identitet** | en identitet som Azure gir prosjektet ditt, slik at det kan kalle andre Azure-tjenester uten passord eller nøkkel |
| **skrivebeskyttet** | leser informasjon og endrer ingenting |

Dette tillegget lærer bort to fremgangsmåter side om side:

| | Innebygd utrulling | Prosjekttilkobling |
|---|---|---|
| Hva det er | en modell utrullet i Foundry-ressursen til prosjektet ditt | en kobling til en modell som allerede er utrullet et annet sted |
| Hva du angir i `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. For en gateway er `<model-name>` aliaset som ble valgt for tilkoblingen |
| `01_first_response.py` | slår opp utrullingen (skrivebeskyttet), skriver ut modell, versjon og utrullingstype, og stiller deretter ett spørsmål | skriver ut et notat, hopper over oppslaget og stiller likevel spørsmålet. Hvis tjenesten avviser det, stopper skriptet med det svaret |
| `03_prompt_agent.py` og `04_agent_framework.py` | lagrer navnet i agenten og leser det tilbake: «bruker modellutrullingen '...'» | lagrer referansen og leser den tilbake: «bruker prosjekttilkoblingen '...'» (modell '...')" |
| Hvem har ansvar for hele modellens levetid | eieren av Foundry-ressursen din | eieren av målet, som kan være en annen person eller et annet team |
| Hva kan endres uten at du gjør noe | kvoten og modellens pensjoneringsdato | disse to, pluss en rotert nøkkel, en tilbakekalt tillatelse, en slettet utrulling eller et alias som nå peker til en annen modell |

Learn kaller den andre fremgangsmåten en *tilkoblet modell* (tidligere het det *administratortilkoblet modell*). Det finnes andre typer tilkoblinger, for eksempel en tilkobling til en søketjeneste, men de har ingenting med denne veiledningen å gjøre.

## Del A: Instruktørveiledning

Les denne delen før du ber en klasse bruke en tilkobling. Hvis du bare vil bruke den innebygde fremgangsmåten, hopper du til del B.

### A1. Begynn med den innebygde utrullingen

Bruk en innebygd utrulling med mindre du har en grunn til å la være. En tilkobling er verdt merarbeidet når modellen du trenger, er *allerede* utrullet et annet sted, for eksempel i en Azure OpenAI-ressurs som organisasjonen din allerede drifter, eller bak en gateway som organisasjonen din kontrollerer. En innebygd utrulling er enklere, og du kontrollerer hele levetiden.

### A2. Opprett tilkoblingen (Bare for instruktører)

**Et deltakerskript må aldri opprette eller endre en tilkobling**, og en klassenotatbok må aldri konfigurere delt infrastruktur. Tilkoblinger hører til personene som drifter prosjektet og målet. Opprett en i Foundry-portalen (menynavn endres, så følg Learn-siden i referansene hvis dine er annerledes):

1. Logg på på <https://ai.azure.com> og kontroller at **New Foundry** -bryteren er slått på.
2. Åpne prosjektet ditt og velg **Tilkoblinger**. (**Modeller > Tilkoblinger** viser modelltilkoblingene.)
3. Velg **Legg til tilkobling**, deretter **Modell**.
4. Velg kilden. For en klasse dekker denne veiledningen kildene **Microsoft Foundry**, **Azure OpenAI** og **AI Gateway** . Kilden **OpenAI** — (en OpenAI-kompatibel adresse pluss en nøkkel) — og kilden **Serverless Model (forhåndsversjon)** er ikke standardvalg her.
5. Velg **minste omfang**. Bruk *prosjektomfang*, slik at bare klassens prosjekt kan bruke tilkoblingen. En tilkobling med *ressursomfang* er tilgjengelig for alle prosjekter i den ressursen, som kan omfatte andre klasser.
6. Velg **bare modellene eller aliasene som klassen trenger.** Learn ber om «minst én modell eller ett alias som støtter agentens protokoll og verktøy». For dette tillegget betyr det Responses-protokollen og verktøy (funksjons) kall.
7. Gi prosjektets administrerte identitet tilgang til målet. Be eieren av målet om **rollen med minste privilegium som bare tillater kall til modellen**, aldri Owner eller Contributor. Learn-siden navngir ikke en rolle for dette trinnet, så det gjør heller ikke denne veiledningen.

Hvis du kan velge, foretrekker du Microsoft Entra ID (prosjektets administrerte identitet) framfor en nøkkel. En nøkkel omgår rollekontrollene og er enda en hemmelighet du må beskytte. Hvis tilkoblingen inneholder en nøkkel, lar du den være der: ikke kopier den inn i et skript, en notatbok, en `.env` fil eller dette repositoriet.

### A3. Avgjør om du skal godkjenne den

Kontroller hver rad. Hvis en kontroll ikke bestås, **avvis tilkoblingen**.

| Kontroll | Avvis den når | Slik finner du det ut |
|---|---|---|
| Omfang | det er videre enn klassen (en tilkobling med ressursomfang som andre prosjekter i ressursen kan bruke), eller den ligger i et annet prosjekt enn deltakernes prosjekt | Portalen viser omfanget. Åpne tilkoblingen fra deltakernes prosjekt |
| Mål | prosjektet kan ikke nå målet, eller eieren av målet har ikke gitt den administrerte identiteten tilgang | testspørsmålet i A4 mislykkes med et svar om pålogging, tillatelse eller at noe ikke ble funnet. Ikke «løs» dette med en nøkkel du ikke har fått |
| Protokoll | den valgte modellen eller aliaset støtter ikke **Responses** -protokollen som labene bruker, eller støtter ikke verktøykall | Learns egen kontroll: send en enkel forespørsel, og test deretter verktøykall (A4). For en gateway slutter basis-URL-en med `/openai/v1`, uten utrullingsnavn i banen og uten `api-version` |
| Bakende | du kan ikke oppgi den faktiske modellen, versjonen og regionen bak den, eller eieren vil ikke sørge for at den er tilgjengelig i minst seks måneder etter undervisningen | spør eieren av målet skriftlig. Et alias eller en nøkkel som blir rotert, kan endre hva som svarer uten at noe endres i prosjektet ditt |
| Ruting | gatewayen velger bakenden for deg (ugjennomsiktig ruting) eller går over til en annen modell hvis én svikter | be om rutingsreglene. Hvis en bakende som du ikke kan bekrefte, kan bli brukt, skal du avvise tilkoblingen |
| Vurderingsmodell | en **modellbasert vurderingsmodell** (en modell som vurderer svarene fra en annen modell) som du legger til i evalueringsøvelsen, nås selv via en tilkobling som ikke består disse kontrollene | poengsummen i dette tillegget beregnes med vanlig Python (et nøyaktig samsvar) og trenger ingen vurderingsmodell. Hvis du legger til en, må den være tilgjengelig like lenge som modellen den vurderer, altså seks måneder |
| Funksjoner | et labtrinn trenger agentminne, guardrails, Foundry IQ, agentoptimalisering, syntetisk datagenerering, lyd i sanntid eller en modell for visjonsbeslutninger | Learn oppgir at disse ikke støttes med tilkoblede modeller. Ikke ta dem med i undervisningen |

> **En vellykket tilkobling betyr ikke i seg selv at modellen er godkjent.** En tilkobling viser at prosjektet ditt kan nå noe. Den forteller ikke hvilken modell som svarer, om modellen fortsatt vil finnes om seks måneder, hvem som betaler for den eller hvilken kvote som gjelder. Denne veiledningen har ikke verifisert hvordan en tilkoblet modell faktureres, så spør eieren av målet.

### A4. Test ett spørsmål og deretter verktøyet, hver for seg

Angi de to miljøvariablene som i [README.md](README.md), trinn 3, men bruk tilkoblingsreferansen som modell:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Se på utdataene i to separate deler:

1. **Ett spørsmål.** Linjen `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` viser at agenten lagret referansen din, og at prosjektet ga den tilbake. De neste linjene viser spørsmålet med etikett, for eksempel `The agent answered 'setup', which counts as: setup`. Det er ett spørsmål som er besvart via tilkoblingen.
2. **Verktøykontrakten.** Linjene `Tool call: lookup_lesson(...)` og `The answer contains the lesson path the tool returned: yes` viser at modellen ba om funksjonen, at koden din kontrollerte argumentene og kjørte den, og at modellen brukte resultatet. En modell kan svare på et vanlig spørsmål og likevel mislykkes med verktøykall, så dette er en separat kontroll.

Hvis en av delene mislykkes, er tilkoblingen ikke klar for klassen. Skriptet sender omtrent tre modellforespørsler. Learn foreslår også Agent Playground i portalen for de samme to kontrollene.

### A5. Stopp hvis noe går galt

Skriptene skriver ut én kort melding og stopper. Meldingen avsluttes med «Ingen andre modeller, tilkoblinger eller endepunkter ble prøvd.» Du bør gjøre det samme: reparere tilkoblingen eller velge en annen godkjent fremgangsmåte og gi deltakerne beskjed. Gjør aldri følgende:

* pek et skript mot bakendens egen adresse, fordi det omgår gatewayen og alt den håndhever;
* kopier en nøkkel fra målet inn i et skript, en notatbok eller en miljøvariabel;
* send en deltakers eget påloggingstoken videre til en tilkoblet modell eller en gateway (Learn advarer mot dette for verktøy som handler på vegne av en bruker, og ingen av skriptene her gjør det);
* la kode i det stille prøve en annen modell hvis én svikter.

Det er ikke kontrollert hva den faktiske tjenesten returnerer for en slettet eller utilgjengelig tilkobling. Skriptene svarer på 400, 401, 403, 404 og 429 med et spesifikt hint, og på alle andre HTTP-statuser med «Tjenesten svarte med HTTP ...» og den samme avsluttende setningen.

### A6. Gatewayer og ta med din egen modell: Bare instruktørutvidelser

En gateway eller **ta med din egen modell** (bruke en modell som noen andre drifter)er ikke del av deltakerløypen. Hvis du legger til en:

* **Dokumenter alle bakender** gatewayen kan bruke: modell, versjon og region, om den støtter Responses-protokollen, og om den støtter verktøykall. Avvis ugjennomsiktig ruting, automatisk reserveovergang og alle aliaser som du ikke kan knytte til en navngitt bakende.
* Send gatewayens fullstendige kjøretidsadresse, aldri bakendens. For Responses sier Learn at du skal bruke en basis-URL som slutter med `/openai/v1`, uten utrullingsnavnet i banen og uten `api-version`.
* Hold **Serverless Model** -tilkoblinger, som er i forhåndsversjon, utenfor undervisningen med mindre teamet ditt har akseptert risikoen.
* Ikke bygg labtrinn på en funksjon som tilkoblede modeller ikke støtter (se den siste raden i A3).

### A7. Hva du bør skrive ned

Ta vare på en kort oversikt **utenfor repositoriet**: datoen, prosjektnavnet (ikke endepunktet), tilkoblingens navn, kilde og omfang, eieren av målet, bakendemodellen, versjonen og regionen *slik eieren oppgir dem*, pensjoneringsdatoen, protokollen du testet, resultatet av `03_prompt_agent.py`, og hva du ikke kontrollerte. Ikke noter nøkler, tokener, endepunkter, leietaker- eller abonnements-ID-er eller deltakernes faktiske meldinger.

## Del B: Deltakerøvelse (Skrivebeskyttet)

I denne øvelsen lister du opp hva prosjektet ditt inneholder, og finner ut hvilke modeller som er *innebygde* og hvilke som kommer via en *tilkobling*. Du trenger oppsettet fra [README.md](README.md), trinn 1 til 3 (pakkene, påloggingen og miljøvariablene). Dette skriptet leser bare `FOUNDRY_PROJECT_ENDPOINT`, så det fungerer selv før du har valgt en utrulling.

### B1. Lagre skriptet

Lagre dette som `list_models.py` i denne mappen, ved siden av `foundry_common.py`:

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

Hva skriptet gjør, forklart med ord: Det logger på med `DefaultAzureCredential` (din `az login` økt), åpner prosjektet ditt og sender to **lese** forespørsler, én for distribusjoner og én for tilkoblinger. Hver liste ligger i sin egen `try`blokk *ingenting annet om dem*: : adressen, legitimasjonen og metadataene til en tilkobling kan inneholde hemmeligheter, og skriptet ber aldri tjenesten om legitimasjon.

Vi kjørte dette skriptet én gang mot et ekte prosjekt. Det sendte to `GET` forespørsler og skrev ut begge listene. De frakoblede testene kjører det også mot en falsk tjeneste og kontrollerer at det bare sender `GET` forespørsler og aldri skriver ut en hemmelighet.

### B2. Kjør det

```powershell
python list_models.py
```

Utdataene nedenfor kommer fra den frakoblede falske tjenesten i `tests/`. Navnene er oppdiktet for testen og stammer ikke fra et ekte prosjekt. I den faktiske kjøringen vår hadde den ekte listen de samme kolonnene: én innebygd distribusjon med modell, versjon og `GlobalStandard` type, og en tom tilkoblingsliste.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Les utdataene

* **navn** er det koden din angir i `FOUNDRY_MODEL_DEPLOYMENT` for en innebygd distribusjon.
* **modell** og **versjon** er det prosjektet ditt oppgir ligger bak dette navnet. `not reported` betyr at prosjektet ikke oppga det, noe som ikke er det samme som «ingenting».
* **distribusjonstype** angir hvordan distribusjonen driftes og faktureres. `Standard` og `GlobalStandard` er eksempler.
* **tilkobling** er `none (native)` for en innebygd distribusjon. Et navn betyr at distribusjonen kommer via denne tilkoblingen.
* **Tilkoblinger** viser bare et navn og en type. Listen viser ikke hvilke modeller en tilkobling eksponerer. Spør instruktøren din, eller åpne **Modeller > Tilkoblinger** i portalen.

To resultater er gyldige og ikke feil:

* `could not list: Sign-in or permission problem ...` betyr at rollen din kanskje ikke har tillatelse til å lese den listen. Skriv «ikke tillatt» i tabellen nedenfor og gå videre. (Begge listene fungerte i den faktiske kjøringen vår, men kontoen hadde bredere roller enn Foundry User, så hvilke roller som kan liste opp distribusjoner eller tilkoblinger er IKKE VERIFISERT.)
* En tom tilkoblingsliste betyr at prosjektet ditt ikke har noen tilkoblinger.

Alle tjenestefeil som disse skriptene forklarer, avsluttes med setningen `No other model, connection or endpoint was tried.` Noen av disse meldingene nevner `FOUNDRY_MODEL_DEPLOYMENT`, som dette skriptet ikke bruker. Se bort fra den delen her.

### B4. Fyll ut tabellen og svar

Kopier denne tabellen og fyll ut én rad for hver distribusjon du så:

| Navn | Innebygd eller tilkoblet? | Hva jeg ville angitt i `FOUNDRY_MODEL_DEPLOYMENT` | Hvem eier modellen? |
|---|---|---|---|
| | | | |

Svar deretter med egne ord:

1. Hvilke distribusjoner er innebygde, og hvordan kan du se det?
2. Navngir noen distribusjon en tilkobling? Hva forteller det deg om hvor modellen kjører?
3. For hver av de to banene, hvilken nøyaktig streng ville du angitt i `FOUNDRY_MODEL_DEPLOYMENT`, og hvor ville du funnet hver del?
4. Hvem eier modellen bak en tilkobling? Nevn to ting eieren kan gjøre uten at du merker det fra din side.

### B5. Forutsi, ikke kjør

Du setter `FOUNDRY_MODEL_DEPLOYMENT` til en tilkoblingsreferanse og kjører deretter `01_first_response.py`. Hva skriver skriptet ut *før* det sender forespørselen? Hvilken forespørsel sender det **ikke** ? Hva skjer hvis tjenesten avviser referansen? Skriv ned forutsigelsen din, og sjekk den deretter mot fasiten.

### Fasit for instruktører

| Spørsmål | Svar |
|---|---|
| B4.1 | Radene der tilkoblingskolonnen sier `none (native)` |
| B4.2 | En navngitt tilkobling betyr at distribusjonen kommer via den tilkoblingen, så modellen kjører i målet, ikke i ressursen din. Et tomt resultat beviser ingenting: Vi har ikke bekreftet at tjenesten lister opp tilkoblede modeller på denne måten |
| B4.3 | Innebygd: `<your-deployment-name>`. Tilkobling: `<connection-name>/<model-name>`. Modellnavnet eller gatewayens alias kommer fra instruktøren eller fra **Modeller > Tilkoblinger** i portalen, fordi oppføringen ikke viser det |
| B4.4 | Eieren av målet. De kan slette distribusjonen, rotere en nøkkel, trekke tilbake prosjektets tilgang, flytte et alias til en annen modell eller avvikle modellen. En avvist forespørsel vises som en feil, men et alias som i det stille peker på en annen modell gjør ikke det, og derfor ber A3 om å få backend skriftlig |
| B5 | Den skriver ut merknaden «`FOUNDRY_MODEL_DEPLOYMENT` ser ut som en prosjekttilkobling ('<connection-name>/<model-name>')», ikke et distribusjonsnavn, så dette skriptet slår den ikke opp ...». Det sender **ingen** distribusjonsoppslag. Deretter sender det forespørselen med referansen som modell. Hvis tjenesten avviser den, skriver skriptet ut den forklarte feilen og stopper, og opplyser at ingen annen modell, tilkobling eller endepunkt ble forsøkt. I den faktiske kjøringen vår ble en oppdiktet referanse avvist med HTTP 400 (connection not found), noe som viser at tjenesten leser delen før skråstreken som et tilkoblingsnavn. En ekte tilkobling ble ikke testet |

## Hva denne veiledningen ikke bekreftet

| Ikke bekreftet | Hvorfor det er viktig |
|---|---|
| At Responses-ruten på prosjektendepunktet godtar en ekte `<connection-name>/<model-name>` når du kaller den direkte (`01_first_response.py`) | prosjektet vårt hadde ingen tilkobling. En oppdiktet referanse ble lest som et tilkoblingsnavn og avvist (HTTP 400), både på denne direkte ruten og når en agent ble kalt (`03_prompt_agent.py`). `03_prompt_agent.py` og `04_agent_framework.py` lagrer referansen i en agent, som er den dokumenterte bruken |
| At en distribusjon som kommer via en tilkobling, oppgir tilkoblingsnavnet sitt i listen | SDK-en har et `connection_name` -felt, men den ekte listen vi så, hadde ingen tilkoblet distribusjon |
| Den faktiske statuskoden for en slettet eller utilgjengelig tilkobling | En oppdiktet tilkobling ga HTTP 400. For en ekte tilkobling som er slettet eller ikke kan nås, håndterer skriptene det trygt, men det nøyaktige hintet kan variere |
| Hvilke roller som kan liste opp distribusjoner og tilkoblinger | Del B kan vise `could not list` |
| Hvordan bruk av en tilkoblet modell faktureres, og hvilken kvote som gjelder | spør eieren av målet |
| Hvilken rolle målet må gi prosjektets administrerte identitet | Learn-siden angir ingen |

## Referanser

* [Tilkoblede modeller for agenter (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Rollebasert tilgangskontroll for Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Tidsplan for avvikling av modeller (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Hvilket SDK og endepunkt som skal brukes (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Tilbake til README-filen for tillegget](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->