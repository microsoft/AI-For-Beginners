# Förhandskontroller av modeller

Två enkla kontroller som hjälper en bidragsgivare att visa, med daterade belägg, att en
modell får användas i en lektion. Kör en innan ett exempel som är beroende av en modell
slås samman eller publiceras, och spara resultatet tillsammans med pull-begäran.

| Verktyg | Fråga som besvaras | Fil |
|---|---|---|
| Förhandskontroll av livscykel | Används den här molnmodellen fortfarande sex kalendermånader efter granskningsdatumet, med exakt den här versionen, regionen och distributionstypen? | `lifecycle_preflight.py` |
| Förhandskontroll av Foundry Local | Får det här Foundry Local-aliaset användas i en lektion på en dator med den låsta SDK-versionen? | `foundry_local_preflight.py` |

Båda verktygen använder bara Pythons standardbibliotek. De består av vanliga
funktioner som tar ett referensdatum och data och returnerar ett beslut med
motiveringar, samt ett enkelt kommandoradsgränssnitt. Förhandskontrollen av livscykeln läser två JSON-filer
som du anger och gör inga nätverksanrop. Förhandskontrollen av Foundry Local läser
sparade katalogfiler; endast den valfria `--live` kontrollen använder den installerade SDK:n.
Inget av verktygen laddar ned en modell eller startar Foundry Local-tjänsten.

| Avslutningskod | Beslut | Betydelse |
|---|---|---|
| 0 | ACCEPTERAD | Alla objekt klarade alla regler. |
| 1 | AVSLAGEN | Minst en regel avvisade ett objekt. |
| 2 | INTE KÖRD | Inget har bevisats: data, verktyg eller inloggning saknades. Detta är varken ett misslyckande eller ett godkännande. Ett kommandoradsanrop som inte kan tolkas avslutas också med 2. |

Varje verktyg skriver sitt JSON-resultat till stdout och en kort sammanfattning till stderr. I
PowerShell läser du avslutningskoden från `$LASTEXITCODE`. `--output PATH` skriver också
JSON till en UTF-8-fil.

Ett accepterat resultat är ett daterat register, inte en garanti. Leverantörer kan ändra ett
schema, även genom en akut indragning. Kör förhandskontrollen igen
före sammanslagning och före publicering, därefter varje månad och omedelbart
efter ett livscykelmeddelande. Det finns medvetet ingen lista över ”säkra” modeller:
belägget är beslutet. Förhandskontrollerna granskar inte behörigheter, kvoter,
anslutningar eller verktygsstöd för en molndistribution.

## Kör testerna

Från databasens rot:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Testerna kräver varken nätverk, Azure-prenumeration eller Foundry Local. De använder
filerna i `fixtures/` och testdubblar, och misslyckas om en förhandskontroll öppnar en
nätverksanslutning. De fungerar med Python 3.10, 3.11, 3.12, 3.13, 3.14 och 3.15.2
(kördes endast på Windows, den 2026-12-12). Vissa tester skapar kortlivade `scratch-*`
mappar intill testfilerna och tar bort dem; ta bort eventuella mappar som finns kvar efter en
avbruten körning.

## Förhandskontroll av livscykel

### Vad den beslutar

För varje publicerat exempel tar förhandskontrollen tuplen med modell, exakt version,
plats, distributionstyp och uppgraderingspolicy och jämför den med en livscykelpost.
Dolda beroenden (en bedömare, en verktygsmodell, en agentdefinition eller en
router) får samma regler, och ett beroende som underkänns leder till att exemplet avslås. Ett
distributionsnamn eller en miljövariabel identifierar inte en modell: dokumentera
vad det motsvarar.

Gränsdatumet är referensdatumet plus sex kalendermånader, begränsat till månadens sista dag:
2026-12-11 ger 2027-06-11 och 2026-08-31 ger 2027-02-28. Ett exempel godkänns bara
om både utfasningsdatumet och indragningen infaller strikt efter gränsdatumet.
En milstolpe på gränsdatumet leder till avslag. Efter
indragningen returnerar begäranden till modellen `410 Gone`.

Verktyget nekar som standard. Ett avslag har en av två typer:

| Typ | När | Vad bidragsgivaren kan göra |
|---|---|---|
| utesluten | Beläggen visar att modellen inte passar: en förhandsversion, äldre version, utfasningsfas, utfasad eller indragen version, en milstolpe inom tidsfönstret eller en uppgraderingspolicy eller distribution som kan övergå till en annan version. | Välj en annan modell. |
| overifierad | Beläggen saknas, är inaktuella eller motstridiga, gäller en annan region, distributionstyp eller version, eller så är ett datum bara en nedre gräns som inte infaller efter gränsdatumet. | Rätta beläggen eller erbjud endast den lokala övningen. |

### Nedre gränser och faser

En post kan ange ett datum som en nedre gräns, vilket betyder ”inte tidigare än”. En nedre
gräns som infaller efter gränsdatumet godkänns; en som infaller på eller före det är overifierad eftersom
det inte är känt om det verkliga datumet infaller senare. Nedre gränser tillåts endast när
posten anger att `cloud` är `public` och `fine_tuned` är `false`. Huruvida en
utgivare följer en exceptionell livscykel är granskarens beslut, inte
verktygets.

Härled inte en nedre gräns enbart utifrån policyberäkningar. Den publicerade
indragningen av `gpt-5.2` version `2025-12-11` är 2027-06-08, tre dagar före
versionsdatumet plus 18 månader (2027-06-11), så ett datum som beräknats utifrån
policyn kan vara senare än det verkliga datumet. Ange en nedre gräns endast när ett
dokument garanterar den, och namnge dokumentet i beläggen.

Endast `GenerallyAvailable` (eller `GA`) godkänns. Models API kan också rapportera
`Stable`, vilket förhandskontrollen behandlar som overifierat: bekräfta fasen i
indragningsschemat och dokumentera `GenerallyAvailable` tillsammans med beläggen.

### Indata

Två JSON-filer. Testfilerna i `fixtures/lifecycle/` visar alla fält.

Inventeringen är ett objekt med en `samples` lista (en fristående lista fungerar också), en
post för varje publicerat exempel:

| Fält | Betydelse |
|---|---|
| `sample_path` | Anteckningsboken, skriptet eller lektionsfilen som använder modellen. |
| `publisher` | Valfritt. Modellutgivaren. |
| `model` | Modellens namn enligt utgivaren. |
| `version` | Den exakt granskade versionen. `latest`, `default`, `auto` och ett tomt värde avvisas. |
| `location` | Distributionens Azure-region. |
| `deployment_type` | Distributionens SKU, till exempel `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` godtas också). En policy som kan flytta distributionen till en annan version avvisas. |
| `resolved_version` | Valfritt. Den version som distributionen använder nu. Ett värde som skiljer sig från `version` avvisas som ett alias som har flyttats. |
| `dependencies` | Valfritt. Dolda beroenden, vart och ett med ett `role` och samma tupelfält, till exempel en bedömningsmodell. |

Livscykeldata är ett objekt med en `records` lista (en fristående lista fungerar också)
och `authenticated`:

| Fält | Betydelse |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Tuplen som posten beskriver. En post för en annan region eller distributionstyp är inte ett belägg för den här. |
| `cloud`, `fine_tuned` | Båda krävs för att tillåta en nedre gräns: `public` och `false`. |
| `stage` | `GenerallyAvailable` eller `GA` godkänns. `Preview` och `Legacy` utesluts, liksom `Deprecating`, `Deprecated` och `Retired`. |
| `deprecation_date`, `retirement_date` | Ett datum, till exempel `2027-06-08` eller ett datum och klockslag. Ett värde som saknas eller är ogiltigt är overifierat. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` när datumet bara är en nedre gräns. |
| `deprecation_evidence`, `retirement_evidence` | Text som anger varifrån varje datum kommer. Krävs. |
| `sources` | Minst en källa: en dokumentationslänk eller kommandot som kördes. |
| `checked_utc` | UTC-datumet då data lästes. En kontroll som är mer än en kalendermånad äldre än referensdatumet är inaktuell. |
| `authenticated` | Självdeklarerat: förhandskontrollen kan inte verifiera det. `false` betyder att data exporterades utan att någon loggade in; det är inget belägg och körningen är INTE KÖRD. |

### Kör den

Ange `--reference-date` för att resultatet ska bli detsamma varje dag; utelämna det
om du vill använda dagens datum i UTC.

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

Regressionstestets inventering innehåller `gpt-5.2` version `2025-12-11`, `gpt-4o-mini`
version `2024-07-18` och en Mistral-modell vars utfasning bara nämns i en fotnot i
schemat. Alla tre avvisas det datumet:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

Data som exporterats utan att någon loggade in är inget belägg. Körningen är INTE
KÖRD och gör inga nätverksanrop:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Om du vill granska dina egna exempel anger du dina egna filer i samma kommando:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

En tom inventering, en saknad eller oläsbar fil och en livscykelfil utan
poster leder också till INTE KÖRD, eftersom inget har kontrollerats.

### Läs resultatet

Varje exempel får en granskningspost i JSON- `review_records` listan. Klistra in
posten i pull-begäran.

| Fält i granskningsposten | JSON-nyckel |
|---|---|
| Exempelsökväg | `sample_path` |
| Modell och version | `model`, `version` och `resolved_version` |
| Plats | `location` och `deployment_type` |
| Fas | `stage` |
| Belägg för båda milstolparna | `deprecation.evidence` och `retirement.evidence`, vart och ett med sitt `date` och `basis` (`exact` eller `lower_bound`) |
| Källor | `sources` |
| Kontrolldatum i UTC | `checked_utc` |
| Granskare | `reviewer` |
| Gränsdatum | `cutoff` |
| Beslut | `decision`, `rejection_kind` och `reasons` |
| Nästa granskning | `next_review`: en månad efter referensdatumet eller tidigare om en milstolpe snart går in i tidsfönstret. Endast ett godkänt exempel har ett sådant datum. |

Nyckeln på toppnivå `network_calls` är alltid `0`. Det är en konstant, inte en
mätning: skyddstester kontrollerar att inget av verktygen importerar en nätverksmodul
och att en körning inte öppnar något uttag.

### Samla in data skrivskyddat

Använd skrivskyddade källor och namnge dem i `sources`:

- Modellernas indragningsschema och indragningspolicyn på Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  och
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Den regionala modellistan (Models - List, API 2024-10-01), som rapporterar
  `lifecycleStatus` och `deprecation.inference`, indragningstidpunkten:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI-frågan `az cognitiveservices model list --location <region>`
  läser metadata om regionala modeller. Utdataformatet har inte verifierats för det här
  verktyget, så kopiera värdena för hand till JSON-filen och ange kommandot som
  källa.

Enligt Learn-referensen om behörigheter krävs
`Microsoft.CognitiveServices/locations/models/read` för att lista modeller och
krävs för att lista distributioner `Microsoft.CognitiveServices/accounts/deployments/read`. Den inbyggda
Reader-rollen har `*/read` på kontrollplanet, så den täcker båda. Detta kommer
från dokumentationen; det har inte körts mot någon prenumeration.

Lägg aldrig in nycklar, token, klientorganisations- eller prenumerations-ID:n eller slutpunkter i dessa filer.
Testerna söker igenom filerna i den här mappen efter GUID:er, Azure-resurssökvägar och
värdnamn för slutpunkter, bearer-token, nyckelliknande strängar och sökvägar till användarprofiler,
men de kan inte söka igenom dina egna filer.

### Validera en delad distribution (instruktörer)

En delad distribution är en som en klass använder via en projektanslutning eller
en gateway. De här stegen läser endast metadata:

1. Läs distributionens modellnamn, version och utgivare (`properties.model`),
   dess SKU (`sku.name`) och dess uppgraderingsalternativ (`properties.versionUpgradeOption`).
   referensen Deployments - List (API 2024-10-01) beskriver dem:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Azure CLI-kommandot för att lista distributioner verifierades inte här.
2. Skriv en inventariepost. `deployment_type` är SKU-namnet. Ange den
   version du granskade i `version` och den version som distributionen betjänar nu
   i `resolved_version`; en avvikelse avvisas. Uppgraderingsprincipen måste vara
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` och
   `OnceCurrentVersionExpired` kan flytta distributionen till en annan version, och
   en distribution utan en uttryckligen angiven version får ett standardvärde som kan ändras.
3. Lista de dolda beroendena (granskare, verktygsmodeller, agentdefinitioner,
   routrar) som `dependencies`.
4. När en projektanslutning eller en gateway sitter framför modellen kontrollerar du
   båda ändarna och den faktiska backend-versionen. En fungerande anslutning innebär inte att modellen är
   godkänd.
5. Kör förkontrollen igen efter ändringar av version, region eller SKU, efter ett
   meddelande från leverantören och varje månad.

## Förkontroll av Foundry Local

### Vad den kontrollerar

Kontrollerna körs i den här ordningen. Python och SDK:t hämtas från miljön,
katalogkontrollerna från två sparade katalogfiler och testkörningen från en livekörning:

1. Python är version 3.11 till 3.14, det intervall som den fastlåsta SDK-versionen stöder.
2. Den installerade `foundry-local-sdk` är exakt den fastlåsta versionen.
3. Aliaset finns i katalogen. Ingen annan modell ersätter det.
4. Aliaset och dess CPU-variant kommer från `Public` källan med en
   `apache-2.0` eller `MIT` licens, och CPU-varianten anger en nedladdningsstorlek. Den
   storleken rapporteras så att den som lär sig kan se den innan någon nedladdning sker.
5. En agentlektion kräver att katalogens flagga för verktygsanrop är true. En false-flagga
   och en flagga som katalogen inte rapporterar är båda otillåtna.
6. Testkörningen godkänns. En modell godkänns utifrån vad den gör, inte utifrån en flagga: en modell
   kan rapportera flaggan som true och ändå misslyckas med verktygsrundresan. En chattlektion
   kräver ett kort svar och en agentlektion kräver en verktygsrundresa.

Utan `--live` finns ingen testkörning, så bästa möjliga resultat är NOT EXECUTED
(`probe_not_run`, eller `sdk_not_installed` om SDK:t saknas). Endast en godkänd
testkörning ger ACCEPTED. Ett avslag väger alltid tyngre än en orsak till NOT EXECUTED, och båda
listas.

Ett saknat alias innebär avslag här. I en lektion ska aliaset lösas i koden vid
körning och hoppas över med ett tydligt meddelande; ersätt det aldrig med en annan modell.

### Spara katalogen

Verktyget läser katalogen från två filer som sparats från Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Första körningen av det CLI:t startar Foundry Local-tjänsten och kan ladda ned
körningsleverantörer. Förkontrollen kör aldrig CLI:t. Windows PowerShell 5.1
skriver UTF-16 när du omdirigerar med `>`; verktyget läser endast UTF-8 och rapporterar
`catalog_unreadable` i stället för att gissa.

### Kör det

En agentlektion med ett alias vars katalogflagga är false:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

Kontrolldatumet är dagens datum i UTC. Den här datorn har inte Foundry Local, så
avslaget listas bredvid orsaken till NOT EXECUTED. Ett alias som klarar
alla katalogkontroller på en dator utan Foundry Local får statusen NOT EXECUTED, vilket
aldrig innebär ett fel eller en nedladdning:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python och SDK:t

| Python | Installerat SDK | Resultat |
|---|---|---|
| 3.11 till 3.14 | `foundry-local-sdk` 2.4.1 | Fortsätt med katalogkontrollerna. |
| 3.11 till 3.14 | Alla andra versioner | REJECTED, `sdk_outside_pin`. |
| 3.11 till 3.14 | Ingen | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 eller senare, eller lägre än 3.11 | Vad som helst | REJECTED, `python_version_unsupported`. |

Lås SDK-versionen i en lektions requirements så här:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Hjulen för 2.4.1 och 2.5.0 deklarerar `Requires-Python: <3.15,>=3.11`. Utan
markören löser pip på Python 3.15 tyst upp till den gamla 1.2.x-serien (1.2.4 observerades
i stället) för att misslyckas. Med markören misslyckas pip tydligt. Kör aldrig
`pip install foundry-local`: det namnet är en orelaterad platshållare från tredje part.
Installera från organisationens godkända paketkälla. Förkontrollen är
strängare än pips `==`: en förhandsversion, efterversion eller lokal version som
`2.4.1+cpu` är `sdk_outside_pin`.

Röktester som registrerades när versionslåsningen valdes visade att det officiella väderverktygets
flöde svarade korrekt med `qwen2.5-0.5b` på SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
och 2.4.1, medan SDK 2.5.0 avvisade det. Kör den aktiva testkörningen innan du ändrar
versionslåsningen.

### Aktiv testkörning

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Med `--live` och utan katalogfiler hämtas alias- och variantlistorna från det
installerade SDK:t. Med båda katalogfilerna tillhandahåller filerna katalogen och SDK:t
används endast för testkörningen. `--cache-dir` pekar SDK:t mot en modellcache.

- Varianten måste redan finnas i den lokala cachen. En variant som inte har cachats
  hoppas över (med statusen NOT EXECUTED, `probe_skipped`) och laddas aldrig ned.
- En chattlektion godkänns med ett svar på 1 till 40 ord.
- En agentlektion godkänns om rundresan med ett skrivskyddat verktyg lyckas,
  `lookup_course_topic`: modellen måste anropa verktyget, använda rätt namn och
  giltiga argument, sökningen måste hitta ämnet och det slutliga svaret måste
  använda resultatet.
- Feltexten från testkörningen kortas till 500 tecken. Den kan innehålla lokala sökvägar, så
  läs den innan du delar den.
- Förkontrollen anropar aldrig SDK-funktioner som laddar ned en modell eller
  körningsleverantörer, registrerar en modell eller startar en webbtjänst. Ett test misslyckas om
  något av dessa namn förekommer i koden.
- Den aktiva sökvägen har inte körts mot ett riktigt SDK. Se slutet av den här filen.

### Livscykel för lokala modeller

Ingen livscykel- eller avvecklingspolicy för Foundry Local hittades. Anteckna "inget meddelande
hittades" med datumet och källorna du kontrollerade i pull-begäran, och
kontrollera igen före publicering och varje månad. Förkontrollen kan inte göra detta
åt dig. Den kan bara upptäcka att ett alias har försvunnit ur katalogen (`alias_missing`).

Ett `phi-3` alias ger varningen `older_family`: föredra en nyare familj i nya
exempel. Detta är en preferens för aktualitet, inte ett avvecklingsmeddelande, och en varning
ändrar aldrig beslutet.

## Regler och deras tester

Varje regel, orsak till NOT EXECUTED och varning har ett test med namnet `test_` samt dess
kod. Ett skyddstest i `tests/test_guards.py` misslyckas om dessa tabeller och
koden inte stämmer överens.

### Livscykelregler

| Regel | Typ | Vad det betyder | Test |
|---|---|---|---|
| `inventory_incomplete` | overifierad | Exempelsökvägen, modellen, platsen eller distributionstypen saknas. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | overifierad | Versionen är tom, latest, default eller auto, inte den exakta granskade versionen. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | utesluten | Distributionen motsvarar en annan version än den granskade. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | utesluten | Uppgraderingsprincipen kan flytta distributionen till en annan version. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | overifierad | Ingen uppgraderingsprincip har registrerats. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | overifierad | Det finns ingen livscykelpost för modellen och versionen. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | overifierad | Posterna gäller en annan plats, så inget är belagt för den här platsen. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | overifierad | Posterna gäller en annan distributionstyp, så inget är belagt för den här typen. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | overifierad | Två poster för samma tupel anger olika steg eller datum. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | utesluten | Steget är en förhandsversion. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | utesluten | Steget är äldre. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | utesluten | Steget är under avveckling, avvecklat eller pensionerat. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | overifierad | Steget är inte allmänt tillgängligt och är inte ett steg som förkontrollen känner till (till exempel Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | overifierad | Avvecklingsdatumet saknas eller är inte ett datum. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | overifierad | Pensioneringsdatumet saknas eller är inte ett datum. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | utesluten | Avvecklingen sker senast vid brytdatumet (overifierad när datumet är en nedre gräns). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | utesluten | Pensioneringen sker senast vid brytdatumet (overifierad när datumet är en nedre gräns). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | overifierad | En nedre gräns är endast giltig för det offentliga molnet och en modell som inte är finjusterad. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | overifierad | En milstolpe saknar evidenstext som anger var datumet kommer ifrån. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | overifierad | Posten innehåller ingen källa. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | overifierad | Kontrolldatumet i UTC saknas, är inte ett datum eller infaller efter referensdatumet. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | overifierad | Kontrollen gjordes mer än en kalendermånad före referensdatumet. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | utesluten, eller overifierad när beroendet är | Ett dolt beroende (granskare, verktygsmodell, agentdefinition, router) klarade inte samma regler. | `LifecycleRuleTests.test_ineligible_dependency` |

### Livscykel: NOT EXECUTED

| Orsak | Typ | Vad det betyder | Test |
|---|---|---|---|
| `no_inventory` | ej körd | Inventariet innehåller inget levererat exempel, så inget kontrollerades. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | ej körd | Det finns inga livscykelposter, så inget kan beläggas. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | ej körd | Livscykeldata exporterades utan inloggning; den utgör inte evidens. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | ej körd | En datafil saknas, är inte UTF-8-kodad JSON eller har fel format. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local-regler

| Regel | Typ | Vad det betyder | Test |
|---|---|---|---|
| `python_version_unsupported` | avvisad | Python ligger utanför 3.11 till 3.14, det intervall som den fastlåsta SDK-versionen stöder. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | avvisad | Det installerade foundry-local-sdk är inte exakt den fastlåsta versionen. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | avvisad | Aliaset finns inte i katalogen. Ingen annan modell ersätter det. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | avvisad | Aliasposten eller dess CPU-variant kommer inte från källan Public. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | avvisad | Licensen saknas eller är inte apache-2.0 eller MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | avvisad | Aliaset har ingen CPU-variant. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | avvisad | CPU-varianten anger ingen nedladdningsstorlek. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | avvisad | En agentlektion kräver verktygsanrop, och katalogflaggan är false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | avvisad | En agentlektion kräver verktygsanrop, och katalogen saknar en flagga. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | avvisad | Testet kördes och modellen klarade det inte, oavsett vad flaggan säger. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: KÖRDES INTE

| Orsak | Typ | Vad det innebär | Test |
|---|---|---|---|
| `sdk_not_installed` | kördes inte | foundry-local-sdk är inte installerat, så Foundry Local finns inte här. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | kördes inte | Ingen katalogdata angavs. Skicka med båda katalogfilerna eller använd --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | kördes inte | En katalogfil saknas, är inte UTF-8-kodad JSON eller har fel format. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | kördes inte | Ingen live-testning begärdes. Skicka med --live och ha varianten i cache. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | kördes inte | Varianten finns inte i den lokala modellcachen; den här förkontrollen hämtar aldrig något. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | kördes inte | Det gick inte att öppna live-körmiljön. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: varningar

| Varning | Typ | Vad det innebär | Test |
|---|---|---|---|
| `older_family` | varning | phi-3-familjen är äldre; nya exempel bör använda en nyare familj. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | varning | Testet slutfördes, men det gick inte att stänga SDK:t. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Övriga fall och deras tester

| Fall | Test |
|---|---|
| En styrkt, giltig kombination med båda milstolparna senare godkänns | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| En milstolpe på brytdatumet avvisas | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| En nedre gräns en dag efter brytdatumet godkänns | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Exemplet avvisas om någon av milstolparna infaller inom tidsfönstret | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Brytdatumet begränsas till månadens sista dag | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` version 2025-12-11 med avveckling 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` version 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| En avveckling som bara nämns i en fotnot | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Varje avvisningsfixtur utlöser sin egen regel | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Ett graderingssystem som redan är avvecklat avvisar exemplet | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| En export utan autentisering KÖRDES INTE | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Varje livscykelutfall rapporterar noll nätverksanrop | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| En chattlektion godkänns först efter ett godkänt test | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| En agentlektion godkänns först efter ett godkänt verktygsanrop tur och retur | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| En dator utan Foundry Local KÖR INTE testet och inget öppnas | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| En live-körning lämnar en variant som inte finns i cachen orörd | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Fixturer

Alla fixturer är offline-JSON med en `description`. Ingen innehåller någon tenant,
prenumeration, distributionsnamn, nyckel eller slutpunkt.

| Fixtur | Innehåll |
|---|---|
| `lifecycle/records.json` | Livscykelposter. De `gpt-5.2`, `gpt-4o-mini` och `mistral-document-ai-2512` posterna innehåller värden som hämtats från den regionala modellistan och avvecklingsschemat den 2026-12-11 (där `gpt-5.2` avvecklingsdatumet är en nedre gräns). Varje `example-*` post är SYNTETISK. |
| `lifecycle/records_unauthenticated.json` | En export som försöktes utan att logga in. |
| `lifecycle/inventory_eligible.json` | SYNTETISKA exempel som godkänns den 2026-12-11. |
| `lifecycle/inventory_regression.json` | De tre regressionsexemplen, alla avvisade den 2026-12-11. |
| `lifecycle/inventory_rejections.json` | SYNTETISKA exempel som vart och ett utlöser en regel. |
| `lifecycle/inventory_empty.json` | Inga exempel: KÖRDES INTE. |
| `foundry_local/aliases.json` | Strukturen hos `foundry model list -o json`: nio poster kopierade från en verklig export och tre SYNTETISKA `example-*` poster för reglerna om källa, licens och storlek. |
| `foundry_local/variants.json` | Strukturen hos `foundry model list --variants -o json`, med samma uppdelning mellan verkliga och SYNTETISKA poster. |
| `foundry_local/environments.json` | Namngivna kombinationer av Python och SDK, inklusive Python 3.15 samt SDK-versionerna 2.5.0 och 1.2.4. Det här är beskrivningar, inte verkliga Python-tolkar. |
| `foundry_local/probe_results.json` | Testresultat som används som testdubblar. De två felen är hämtade från SDK 2.5.0; formerna för godkänt och ej cachad är konstruerade. |

Sökvägarna i inventeringarna är platshållare, inte filer i det här arkivet.
Datumen i de verkliga posterna lästes av den 2026-12-11 och blir inaktuella: uppdatera
dem från källorna innan du förlitar dig på dem för ett nytt beslut.

## Vad som inte verifierats

- Live-testet av Foundry Local har inte körts mot ett verkligt SDK. Testerna
  testar det endast via ett fejkat SDK (`tests/_fake_sdk.py`).
- Det är inte verifierat om initiering av SDK:t eller listning av dess katalog gör
  nätverksanrop. Utgå från att `--live` kan använda nätverket.
- Hur SDK-katalogen kopplas till `Public` källan är inte verifierat. I en
  dokumenterad körning listade SDK:t 52 alias medan CLI listade 53, utan
  `deepseek-r1-1.5b`. En live-katalog anger det aliaset som `alias_missing` och en
  CLI-export som `no_cpu_variant`. Båda avvisas.
- Utdataformaten för `az cognitiveservices model list` och för ett kommando som
  listar distributioner är inte verifierade.
- De dokumenterade felen använder SDK 2.5.0, inte den låsta versionen 2.4.1. Testet
  `lookup_course_topic` har inte körts med 2.4.1.
- Ett CPU-alternativ per alias antas: det första i listan.
- Ett datum och en tid utan tidszon anges tolkas som UTC.
- Skyddstesterna är varningssignaler, inte bevis. De granskar importer och namn och
  kan inte visa att ingen kodväg når nätverket.
- Testerna kördes endast på Windows, med Python 3.10 till 3.15.2. Python 3.15-fallet
  för Foundry Local-förkontrollen kontrolleras med en beskriven miljö,
  inte med ett SDK i en verklig Python 3.15-tolk, eftersom den låsta SDK-versionen inte
  stöder 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->