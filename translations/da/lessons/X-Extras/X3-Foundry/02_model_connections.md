# Modeltilslutninger: En native deployment eller en tilslutning til en anden model?

> **Livevalideret mod et Foundry-projekt med en GlobalStandard gpt-5.4-mini-deployment, 2026-12-11**, kun for del B: scriptet til opremsning blev kørt én gang i praksis. **Ikke livevalideret:** Del A (instruktørvejledningen og trinnene i portalen), en reel projektforbindelse og Foundry User som eneste rolle. Se [README.md](README.md) for hele ekstramaterialet og slutningen af denne vejledning for at se, hvad der fortsat ikke er verificeret.

Velkommen! Hvert laboratorium i denne mappe sender tekst til en **model** der kører i skyen. Din kode siger aldrig "brug denne model-fil". Den angiver noget, der findes i dit Foundry-projekt, og projektet klarer resten. Denne vejledning forklarer de to slags navne, du kan bruge, og hjælper dig med at beslutte, hvilken der er sikker at bruge i undervisningen.

Den har to dele:

* **Del A** er til *instruktøren*: den person, der klargør Foundry-projektet og beslutter, hvilke modeller klassen må bruge.
* **Del B** er til *kursisten*: en kort **skrivebeskyttet** øvelse. Den viser, hvad dit projekt indeholder, så du kan skelne mellem de to slags navne. Den ændrer intet.

Du kan læse del B uden at gennemføre del A, og du behøver ikke at køre noget script for at få noget ud af denne side.

## To måder, en model når frem til din kode på

Her er nogle få ord, som bruges i denne vejledning:

| Ord | Hvad det betyder her |
|---|---|
| **deployment** | en navngiven, klar-til-brug kopi af en model i Foundry-ressourcen for dit projekt. Din kode bruger deploymentens *navn*, som nogen har valgt, og ikke modellens eget navn |
| **forbindelse** | et link, der er gemt i dit projekt, til noget uden for det, for eksempel en model, der allerede er deployeret i en anden Foundry-resource, i en Azure OpenAI-resource eller bag en gateway. Projektet gemmer adressen og loginoplysningerne, så din kode ikke |
| **omfang** | hvem der kan bruge en forbindelse: kun ét projekt (*projektomfang*), eller alle projekter i samme resource (*resourceomfang*) |
| **backend** | den tjeneste, der reelt kører modellen bag et navn |
| **gateway** | en tjeneste foran en eller flere backends, der giver dem én enkelt adresse. Azure API Management er et eksempel |
| **alias** | et navn, som en gateway giver en model, den dirigerer til. Bag et alias beslutter gatewayen, hvilken backend der svarer |
| **administreret identitet** | en identitet, som Azure giver dit projekt, så det kan kalde andre Azure-tjenester uden en adgangskode eller en nøgle |
| **skrivebeskyttet** | læser oplysninger og ændrer intet |

Dette ekstramateriale gennemgår to forløb side om side:

| | Native deployment | Projektforbindelse |
|---|---|---|
| Hvad det er | en model, der er deployeret i Foundry-ressourcen for dit projekt | et link til en model, der allerede er deployeret et andet sted |
| Hvad du angiver i `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`. For en gateway er `<model-name>` det alias, der blev valgt til forbindelsen |
| `01_first_response.py` | slår deploymenten op (skrivebeskyttet), udskriver dens model, version og deploymenttype og stiller derefter ét spørgsmål | udskriver en note, springer opslaget over og stiller stadig spørgsmålet. Hvis tjenesten afviser det, stopper scriptet med det svar |
| `03_prompt_agent.py` og `04_agent_framework.py` | gemme navnet i agenten og læse det tilbage: "bruger modeldeploymenten '...'" | gemme referencen og læse den tilbage: "bruger projektforbindelsen '...'" (modellen '...')" |
| Hvem har ansvaret for hele modellens levetid | ejeren af din Foundry-resource | ejeren af destinationen, som kan være en anden person eller et andet team |
| Hvad kan ændre sig, uden at du gør noget | kvoten og modellens udfasningsdato | de to ting samt en roteret nøgle, en tilbagekaldt tilladelse, en slettet deployment eller et alias, der nu peger på en anden model |

Learn kalder det andet forløb en *tilsluttet model* (tidligere stod der *administratortilsluttet model*). Der findes andre slags forbindelser, for eksempel til en søgetjeneste, og de har intet med denne vejledning at gøre.

## Del A: Instruktørvejledning

Læs denne del, før du beder en klasse om at bruge en forbindelse. Hvis du kun vil bruge den native løsning, skal du gå videre til del B.

### A1. Begynd med en native deployment

Brug en native deployment, medmindre du har en grund til at lade være. En forbindelse er det ekstra arbejde værd, når den model, du har brug for, er *allerede* deployet et andet sted, for eksempel i en Azure OpenAI-resource, som din organisation allerede driver, eller bag en gateway, som din organisation styrer. En native deployment er enklere, og du har kontrol over hele dens levetid.

### A2. Opret forbindelsen (Kun for instruktører)

**Et kursistscript må aldrig oprette eller ændre en forbindelse**, og en notesbog til undervisningen må aldrig konfigurere delt infrastruktur. Forbindelser hører til hos dem, der driver projektet og destinationen. Opret en i Foundry-portalen (menunavne ændres, så følg Learn-siden i afsnittet Referencer, hvis dine menuer ser anderledes ud):

1. Log ind på <https://ai.azure.com> og sørg for, at **New Foundry** -knappen er slået til.
2. Åbn dit projekt, og vælg **Connections**. (**Models > Connections** viser modeltilslutningerne.)
3. Vælg **Add connection**, derefter **Model**.
4. Vælg kilden. For en klasse dækker denne vejledning **Microsoft Foundry**, **Azure OpenAI** og **AI Gateway** som kilder. Kilden **OpenAI** en OpenAI-kompatibel adresse plus en nøgle (og kilden) Serverless Model **preview (er ikke standardvalg her.)** Vælg
5. det mindst mulige **omfang**. Brug *projektomfang*, så kun klassens projekt kan bruge forbindelsen. En forbindelse med *resourceomfang* er tilgængelig for alle projekter i den resource, hvilket kan omfatte andre klasser.
6. Vælg **kun de modeller eller aliaser, som klassen har brug for.** Learn beder om "mindst én model eller ét alias, der understøtter din agents protokol og værktøjer". I dette ekstramateriale betyder det Responses-protokollen og funktions (kald) .
7. Giv dit projekts administrerede identitet adgang til destinationen. Bed destinationens ejer om den **rolle med mindst mulige rettigheder, der kun tillader kald af modellen**, aldrig Owner eller Contributor. Learn-siden angiver ikke en rolle til dette trin, så det gør denne vejledning heller ikke.

Hvis du har valget, så foretræk Microsoft Entra ID (projektets administrerede identitet) frem for en nøgle. En nøgle omgår rollekontrollerne og er endnu en hemmelighed, der skal beskyttes. Hvis forbindelsen indeholder en nøgle, skal du lade den blive, hvor den er: kopiér den ikke ind i et script, en notesbog, en `.env` fil eller dette repository.

### A3. Beslut, om forbindelsen kan godkendes

Kontrollér hver række. Hvis en kontrol ikke bestås, skal du **afvise forbindelsen**.

| Kontrol | Afvis den, når | Sådan finder du ud af det |
|---|---|---|
| Omfang | det er bredere end klassen (en forbindelse med resourceomfang, som andre projekter i ressourcen kan bruge), eller den ligger i et andet projekt end kursisternes projekt | portalen viser omfanget. Åbn forbindelsen fra kursisternes projekt |
| Mål | projektet kan ikke nå destinationen, eller destinationens ejer har ikke givet den administrerede identitet adgang | testprompten i A4 mislykkes med et svar om login, tilladelse eller manglende fund. Forsøg ikke at "løse" det med en nøgle, du ikke har fået |
| Protokol | den valgte model eller det valgte alias understøtter ikke **Responses** -protokollen, som laboratorierne bruger, eller understøtter ikke værktøjskald | Learns egen kontrol: send en grundlæggende prompt, og test derefter værktøjskald (A4). For en gateway slutter basis-URL'en med `/openai/v1`, uden et deploymentnavn i stien og uden `api-version` |
| Backend | du kan ikke angive den reelle model, version og region bag den, eller dens ejer vil ikke holde den tilgængelig i mindst seks måneder efter undervisningen | spørg destinationens ejer skriftligt. Et alias eller en nøgle, der roteres, kan ændre, hvad der svarer, uden at noget i dit projekt ændres |
| Routing | gatewayen vælger backend for dig (uigennemsigtig routing) eller skifter til en anden model, når en fejler | bed om routingreglerne. Hvis en backend, du ikke kan verificere, er en mulighed, skal du afvise den |
| Bedømmer | en **modelbaseret bedømmer** (en model, der bedømmer en anden models svar) som du føjer til evalueringsøvelsen, nås selv via en forbindelse, der ikke består disse kontroller | dette ekstramateriales egen bedømmelse er almindelig Python (et præcist match) og kræver ingen bedømmer. Hvis du tilføjer en, skal den være tilgængelig i de samme seks måneder som den model, den bedømmer |
| Funktioner | et laboratorietrin kræver agenthukommelse, guardrails, Foundry IQ, agentoptimering, generering af syntetiske data, lyd i realtid eller en vision-beslutningsmodel | Learn angiver, at disse ikke understøttes med tilsluttede modeller. Lad dem ikke indgå i undervisningen |

> **En vellykket forbindelse betyder ikke i sig selv, at modellen er godkendt.** En forbindelse viser, at dit projekt kan nå noget. Den fortæller dig ikke, hvilken model der svarer, om modellen stadig findes om seks måneder, hvem der betaler for den, eller hvilken kvote der gælder. Denne vejledning har ikke verificeret, hvordan en tilsluttet model faktureres, så spørg destinationens ejer.

### A4. Test én prompt og derefter værktøjet hver for sig

Angiv de to miljøvariabler som beskrevet i [README.md](README.md), trin 3, men brug forbindelsesreferencen som model:

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

Se på outputtet i to separate dele:

1. **Én prompt.** Linjen `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` viser, at agenten gemte din reference, og at projektet gav den tilbage. De næste linjer viser det mærkede spørgsmål, for eksempel `The agent answered 'setup', which counts as: setup`. Det er ét prompt, der besvares via forbindelsen.
2. **Værktøjskontrakten.** Linjerne `Tool call: lookup_lesson(...)` og `The answer contains the lesson path the tool returned: yes` viser, at modellen bad om funktionen, at din kode kontrollerede argumenterne og kørte den, og at modellen brugte resultatet. En model kan besvare en almindelig prompt og stadig fejle ved værktøjskald, så dette er en separat kontrol.

Hvis en af delene fejler, er forbindelsen ikke klar til undervisningen. Scriptet sender omkring tre modelanmodninger. Learn foreslår også Agent Playground i portalen til de samme to kontroller.

### A5. Stop, når noget fejler

Scriptet udskriver en kort besked og stopper. Beskeden slutter med "Ingen anden model, forbindelse eller slutpunkt blev forsøgt." Du bør gøre det samme: reparere forbindelsen eller vælge en anden godkendt løsning og informere kursisterne. Gør aldrig følgende:

* rette et script mod backendens egen adresse, for det omgår gatewayen og alt, hvad den håndhæver;
* kopiere en nøgle fra destinationen ind i et script, en notesbog eller en miljøvariabel;
* videregive en kursists eget logintoken til en tilsluttet model eller en gateway (Learn advarer om dette for værktøjer, der handler på vegne af en bruger, og ingen af scriptfilerne her gør det);
* lade kode forsøge en anden model i det skjulte, når en fejler.

Det er ikke blevet kontrolleret, hvad den faktiske tjeneste returnerer for en slettet eller utilgængelig forbindelse. Scriptet svarer på 400, 401, 403, 404 og 429 med et specifikt tip og på enhver anden HTTP-status med "Tjenesten svarede med HTTP ..." efterfulgt af den samme afsluttende sætning.

### A6. Gateways og medbring-din-egen-model: kun instruktørudvidelser

En gateway eller **medbring-din-egen-model** (hvor man bruger en model, der hostes af en anden), er ikke en del af kursistforløbet. Hvis du tilføjer en:

* **Verificér hver backend** gatewayen kan bruge: dens model, version og region, om den understøtter Responses-protokollen, og om den understøtter værktøjskald. Afvis uigennemsigtig routing, automatisk reservesystem og alle aliaser, som du ikke kan knytte til en navngiven backend.
* Send gatewayens fulde runtime-adresse, aldrig backendens. For Responses siger Learn, at man skal bruge en basis-URL, der slutter med `/openai/v1`, uden deploymentnavnet i stien og uden `api-version`.
* Hold **Serverless Model** -forbindelser, som er i preview, ude af undervisningen, medmindre dit team har accepteret den risiko.
* Byg ikke laboratorietrin på funktioner, som tilsluttede modeller ikke understøtter (se den sidste række i A3).

### A7. Hvad du skal skrive ned

Før en kort registrering **uden for repository'et**: datoen, projektets navn (ikke dets slutpunkt), forbindelsens navn, kilde og omfang, destinationens ejer, backendmodellens navn, version og region *som angivet af ejeren*, udfasningsdatoen, den protokol, du testede, resultatet af `03_prompt_agent.py`, og hvad du ikke kontrollerede. Registrér aldrig nøgler, tokens, slutpunkter, lejer- eller abonnements-id'er eller kursisternes virkelige beskeder.

## Del B: Kursistøvelse (Skrivebeskyttet)

I denne øvelse laver du en liste over, hvad dit projekt indeholder, og finder ud af, hvilke modeller der er *native* og hvilke der kommer via en *forbindelse*. Du skal bruge opsætningen fra [README.md](README.md), trin 1 til 3 (pakkerne, login og miljøvariablerne). Dette script læser kun `FOUNDRY_PROJECT_ENDPOINT`, så det virker, selv før du har valgt en deployment.

### B1. Gem scriptet

Gem dette som `list_models.py` i denne mappe ved siden af `foundry_common.py`:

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

Hvad scriptet gør, forklaret med ord: Det logger ind med `DefaultAzureCredential` (din `az login` session), åbner dit projekt og foretager to **læse-** anmodninger, én for udrulninger og én for forbindelser. Hver liste ligger i sin egen `try`, så hvis det ikke er tilladt at hente den ene liste, kan du stadig se den anden. Det udskriver forbindelsernes navne og typer og *intet andet om dem*: adressen, legitimationsoplysningerne og metadataene for en forbindelse kan indeholde hemmeligheder, og scriptet beder aldrig tjenesten om legitimationsoplysninger.

Vi kørte dette script én gang mod et rigtigt projekt. Det sendte to `GET` anmodninger og udskrev begge lister. Offline-testene kører det også mod en falsk tjeneste og kontrollerer, at det kun sender `GET` anmodninger og aldrig udskriver en hemmelighed.

### B2. Kør det

```powershell
python list_models.py
```

Outputtet nedenfor stammer fra den offline-falske tjeneste i `tests/`. Navnene er opdigtet til testen og stammer ikke fra et rigtigt projekt. I vores livekørsel havde den rigtige liste de samme kolonner: én indbygget udrulning med dens model, version og `GlobalStandard` type samt en tom liste over forbindelser.

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. Læs outputtet

* **navn** er det, din kode angiver i `FOUNDRY_MODEL_DEPLOYMENT` for en indbygget udrulning.
* **model** og **version** er det, dit projekt angiver ligger bag dette navn. `not reported` betyder, at projektet ikke angav det, hvilket ikke er det samme som "ingenting".
* **udrulningstype** angiver, hvordan udrulningen hostes og faktureres. `Standard` og `GlobalStandard` er eksempler.
* **forbindelse** er `none (native)` for en indbygget udrulning. Et navn betyder, at udrulningen kommer via den forbindelse.
* **Forbindelser** viser kun et navn og en type. Listen viser ikke, hvilke modeller en forbindelse giver adgang til. Spørg din underviser, eller åbn **Modeller > Forbindelser** i portalen.

To resultater er gyldige og ikke fejl:

* `could not list: Sign-in or permission problem ...` betyder, at din rolle muligvis ikke har læseadgang til den liste. Skriv "ikke tilladt" i tabellen nedenfor, og gå videre. (Begge lister virkede i vores livekørsel, men kontoen havde bredere roller end Foundry User, så det er IKKE BEKRÆFTET, hvilke roller der må vise udrulninger eller forbindelser.)
* En tom liste over forbindelser betyder, at dit projekt ikke har nogen forbindelser.

Alle servicefejl, som disse scripts forklarer, slutter med sætningen `No other model, connection or endpoint was tried.` Nogle af disse meddelelser nævner `FOUNDRY_MODEL_DEPLOYMENT`, hvilket dette script ikke bruger. Se bort fra den del her.

### B4. Udfyld tabellen og besvar spørgsmålene

Kopiér denne tabel, og udfyld én række for hver udrulning, du så:

| Navn | Indbygget eller forbundet? | Det, jeg ville angive i `FOUNDRY_MODEL_DEPLOYMENT` | Hvem ejer modellen? |
|---|---|---|---|
| | | | |

Besvar derefter med dine egne ord:

1. Hvilke udrulninger er indbyggede, og hvordan kan du se det?
2. Angiver nogen udrulning en forbindelse ved navn? Hvad fortæller det dig om, hvor modellen kører?
3. For hver af de to stier, hvilken præcis streng ville du angive i `FOUNDRY_MODEL_DEPLOYMENT`, og hvor ville du hente de enkelte dele?
4. Hvem ejer modellen bag en forbindelse? Nævn to ting, ejeren kunne gøre, som du ikke ville bemærke fra din side.

### B5. Forudsig, men kør ikke

Du sætter `FOUNDRY_MODEL_DEPLOYMENT` til en forbindelsesreference og kører derefter `01_first_response.py`. Hvad udskriver scriptet *før* det sender prompten? Hvilken anmodning **ikke** sender det? Hvad sker der, hvis tjenesten afviser referencen? Skriv din forudsigelse ned, og sammenlign den derefter med facitlisten.

### Facitliste for undervisere

| Spørgsmål | Svar |
|---|---|
| B4.1 | De rækker, hvor kolonnen for forbindelse angiver `none (native)` |
| B4.2 | En navngiven forbindelse betyder, at udrulningen kommer via den forbindelse, så modellen kører på destinationen og ikke i din ressource. Et tomt resultat beviser ingenting: Vi har ikke bekræftet, at tjenesten viser forbundne modeller på denne måde |
| B4.3 | Indbygget: `<your-deployment-name>`. Forbindelse: `<connection-name>/<model-name>`. Modelnavnet eller gatewayens alias får du fra underviseren eller fra **Modeller > Forbindelser** i portalen, fordi listen ikke viser det |
| B4.4 | Ejeren af destinationen. Vedkommende kunne slette udrulningen, rotere en nøgle, tilbagekalde projektets adgang, flytte et alias til en anden model eller udfase modellen. En afvist anmodning vises som en fejl, men det gør et alias, der i det skjulte peger på en anden model, ikke. Derfor beder A3 om at få backendoplysningerne på skrift |
| B5 | Det udskriver bemærkningen "`FOUNDRY_MODEL_DEPLOYMENT` ligner en projektforbindelse ('<connection-name>/<model-name>')", ikke et udrulningsnavn, så scriptet slår den ikke op ...". Det sender **ingen** forespørgsel efter en udrulning. Derefter sender det prompten med referencen som model. Hvis tjenesten afviser den, udskriver scriptet den forklarede fejl og stopper. Det oplyser, at det ikke har forsøgt med nogen anden model, forbindelse eller endpoint. I vores livekørsel blev en opdigtet reference afvist med HTTP 400 (forbindelse blev ikke fundet), hvilket viser, at tjenesten læser delen før skråstregen som et forbindelsesnavn. En rigtig forbindelse blev ikke testet |

## Hvad denne vejledning ikke bekræftede

| Ikke bekræftet | Hvorfor det er vigtigt |
|---|---|
| At Responses-ruten på projektets endpoint accepterer en rigtig `<connection-name>/<model-name>` når du kalder den direkte (`01_first_response.py`) | vores projekt havde ingen forbindelse. En opdigtet reference blev læst som et forbindelsesnavn og afvist (HTTP 400), både på denne direkte rute og når en agent blev aktiveret (`03_prompt_agent.py`). `03_prompt_agent.py` og `04_agent_framework.py` gemmer referencen i en agent, hvilket er den dokumenterede anvendelse |
| At en udrulning, der kommer via en forbindelse, angiver forbindelsens navn på listen | SDK'et har et `connection_name` felt, men den rigtige liste, vi så, indeholdt ingen forbundet udrulning |
| Den rigtige statuskode for en slettet eller utilgængelig forbindelse | en opdigtet forbindelse gav HTTP 400. For en rigtig forbindelse, der er slettet eller ikke kan nås, håndterer scripts det sikkert, men den præcise fejlmeddelelse kan være anderledes |
| Hvilke roller der må vise udrulninger og forbindelser | Del B viser muligvis `could not list` |
| Hvordan brugen af en forbundet model faktureres, og hvilken kvote der gælder | spørg destinationens ejer |
| Hvilken rolle destinationen skal give projektets administrerede identitet | Learn-siden angiver ikke nogen |

## Referencer

* [Forbundne modeller til agenter (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Rollebaseret adgangskontrol til Microsoft Foundry (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Tidsplan for udfasning af modeller (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [Hvilket SDK og endpoint der skal bruges (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Tilbage til README-filen for ekstraindholdet](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->