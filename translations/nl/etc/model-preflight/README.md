# Model-preflights

Twee kleine controles die een bijdrager helpen met gedateerd bewijs aan te tonen dat een
model in een les mag worden gebruikt. Voer er één uit voordat een voorbeeld dat afhankelijk is van een model
wordt samengevoegd of gepubliceerd, en bewaar de uitvoer bij de pull-aanvraag.

| Hulpmiddel | Welke vraag beantwoordt het? | Bestand |
|---|---|---|
| Lifecycle-preflight | Wordt dit cloudmodel, met precies deze versie, regio en implementatietype, nog zes kalendermaanden na de beoordelingsdatum aangeboden? | `lifecycle_preflight.py` |
| Foundry Local-preflight | Mag deze Foundry Local-alias in een les worden gebruikt op een machine met de vastgezette SDK? | `foundry_local_preflight.py` |

Beide hulpmiddelen gebruiken alleen de standaardbibliotheek van Python. Elk bestaat uit gewone
functies die een referentiedatum en gegevens als invoer nemen en een beslissing met
redenen retourneren, plus een eenvoudige opdrachtregelinterface. De lifecycle-preflight leest twee JSON-bestanden
die je opgeeft en maakt geen netwerkverbinding. De Foundry Local-preflight leest
opgeslagen catalogusbestanden; alleen de optionele `--live` probe gebruikt de geïnstalleerde SDK.
Geen van beide hulpmiddelen downloadt een model of start de Foundry Local-service.

| Afsluitcode | Beslissing | Betekenis |
|---|---|---|
| 0 | GEACCEPTEERD | Elk item voldeed aan elke regel. |
| 1 | AFGEWEZEN | Ten minste één regel wees een item af. |
| 2 | NIET UITGEVOERD | Er is niets bewezen: er waren geen gegevens, geen hulpmiddelen of geen aanmelding. Dit is geen mislukking en geen goedkeuring. Een opdrachtregel die niet kan worden geparseerd, eindigt ook met code 2. |

Elk hulpmiddel drukt het JSON-resultaat af naar stdout en een korte samenvatting naar stderr. In
PowerShell lees je de afsluitcode uit `$LASTEXITCODE`. `--output PATH` schrijft ook
de JSON naar een UTF-8-bestand.

Een geaccepteerd resultaat is een gedateerd verslag, geen garantie. Providers kunnen een
schema wijzigen, ook als gevolg van een nooduitfasering. Voer de preflight opnieuw uit
vóór het samenvoegen en vóór publicatie, daarna maandelijks en direct
na een lifecycle-melding. Er is bewust geen lijst met "veilige" modellen: het
bewijs is de beslissing. De preflights controleren geen machtigingen, quota,
verbindingen of ondersteuning voor hulpprogramma's van een cloudimplementatie.

## De tests uitvoeren

Voer dit uit vanuit de hoofdmap van de repository:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Voor de tests zijn geen netwerk, Azure-abonnement of Foundry Local nodig. Ze gebruiken
de bestanden in `fixtures/` en testdoubles, en ze mislukken als een preflight een
netwerkverbinding opent. Ze slagen met Python 3.10, 3.11, 3.12, 3.13, 3.14 en 3.15.2
(alleen uitgevoerd op Windows, op 2026-12-12). Sommige tests maken tijdelijke `scratch-*`
mappen naast de testbestanden en verwijderen die weer; verwijder eventuele mappen die na een
onderbroken uitvoering zijn achtergebleven.

## Lifecycle-preflight

### Wat de preflight bepaalt

Voor elk gepubliceerd voorbeeld neemt de preflight de combinatie van model, exacte versie,
locatie, implementatietype en upgradebeleid en toetst die aan een lifecycle-
vermelding. Verborgen afhankelijkheden (een beoordelingsmodel, een toolmodel, een agentdefinitie of een
router) vallen onder dezelfde regels, en een afhankelijkheid die niet slaagt, leidt tot afwijzing van het voorbeeld. Een
implementatienaam of omgevingsvariabele is geen modelidentiteit: leg vast
waarnaar deze verwijst.

De grensdatum is de referentiedatum plus zes kalendermaanden, begrensd op de laatste dag
van de maand: 2026-12-11 geeft 2027-06-11 en 2026-08-31 geeft 2027-02-28. Een
voorbeeld wordt alleen geaccepteerd als zowel de afschaffing als de uitfasering
strikt na de grensdatum vallen. Een mijlpaal op de grensdatum wordt afgewezen. Na de
uitfasering retourneren verzoeken aan het model `410 Gone`.

Het hulpmiddel wijst standaard af bij twijfel. Een afwijzing heeft een van twee soorten:

| Soort | Wanneer | Wat de bijdrager kan doen |
|---|---|---|
| uitgesloten | Het bewijs geeft aan dat het model niet geschikt is: een preview-, verouderde, af te schaffen, afgeschaft of uitgefaseerde status, een mijlpaal binnen de periode, of een upgradebeleid of implementatie die op een andere versie kan uitkomen. | Kies een ander model. |
| niet geverifieerd | Het bewijs ontbreekt, is verouderd, tegenstrijdig of betreft een andere regio, implementatietype of versie, of een datum is slechts een ondergrens die niet na de grensdatum valt. | Corrigeer het bewijs of bied alleen de lokale oefening aan. |

### Ondergrenzen en statussen

Een vermelding kan een datum aanduiden als ondergrens, met de betekenis "niet eerder dan". Een
ondergrens na de grensdatum slaagt; een datum op of vóór de grensdatum is niet geverifieerd, omdat
de werkelijke datum niet bekend is als later. Ondergrenzen zijn alleen toegestaan als de
vermelding aangeeft dat `cloud` is `public` en `fine_tuned` is `false`. Of een
uitgever een uitzonderlijke lifecycle volgt, is de beslissing van de beoordelaar, niet van
het hulpmiddel.

Leid geen ondergrens af door alleen met beleid te rekenen. De gepubliceerde
uitfasering van `gpt-5.2` versie `2025-12-11` is 2027-06-08, drie dagen vóór
de versiedatum plus 18 maanden (2027-06-11), dus een datum die op basis van het
beleid wordt berekend, kan later zijn dan de werkelijke datum. Noteer alleen een
ondergrens als een document deze garandeert, en vermeld dat document als bewijs.

Alleen `GenerallyAvailable` (of `GA`) wordt geaccepteerd. De Models API kan ook
`Stable`rapporteren, wat de preflight als niet geverifieerd behandelt: bevestig de status in het
uitfaseringsschema en leg vast `GenerallyAvailable` met het bewijs.

### Invoer

Twee JSON-bestanden. De fixtures in `fixtures/lifecycle/` tonen elk veld.

De inventaris is een object met een `samples` lijst (een gewone lijst werkt ook), met één
vermelding voor elk gepubliceerd voorbeeld:

| Veld | Betekenis |
|---|---|
| `sample_path` | Het notebook-, script- of lesbestand waarin het model wordt gebruikt. |
| `publisher` | Optioneel. De modeluitgever. |
| `model` | De modelnaam zoals de provider die publiceert. |
| `version` | De exacte beoordeelde versie. `latest`, `default`, `auto` en een lege waarde worden afgewezen. |
| `location` | De Azure-regio van de implementatie. |
| `deployment_type` | De SKU van de implementatie, bijvoorbeeld `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` wordt ook geaccepteerd). Een beleid dat de implementatie naar een andere versie kan verplaatsen, wordt afgewezen. |
| `resolved_version` | Optioneel. De versie die de implementatie nu aanbiedt. Een andere waarde dan `version` wordt afgewezen als een verschoven alias. |
| `dependencies` | Optioneel. Verborgen afhankelijkheden, elk met een `role` en dezelfde combinatie van velden, bijvoorbeeld een beoordelingsmodel. |

De lifecycle-gegevens zijn een object met een `records` lijst (een gewone lijst werkt ook)
en `authenticated`:

| Veld | Betekenis |
|---|---|
| `model`, `version`, `location`, `deployment_type` | De combinatie die de vermelding beschrijft. Een vermelding voor een andere regio of een ander implementatietype is hiervoor geen bewijs. |
| `cloud`, `fine_tuned` | Beide zijn nodig om een ondergrens toe te staan: `public` en `false`. |
| `stage` | `GenerallyAvailable` of `GA` wordt geaccepteerd. `Preview` en `Legacy` worden uitgesloten, net als `Deprecating`, `Deprecated` en `Retired`. |
| `deprecation_date`, `retirement_date` | Een datum zoals `2027-06-08` of een datum en tijd. Een ontbrekende of ongeldige waarde is niet geverifieerd. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` wanneer de datum slechts een ondergrens is. |
| `deprecation_evidence`, `retirement_evidence` | Tekst waarin staat waar elke datum vandaan komt. Verplicht. |
| `sources` | Ten minste één bron: een documentatielink of de uitgevoerde opdracht. |
| `checked_utc` | De UTC-datum waarop de gegevens zijn gelezen. Een controle die meer dan één kalendermaand ouder is dan de referentiedatum, is verouderd. |
| `authenticated` | Zelf opgegeven: de preflight kan dit niet controleren. `false` betekent dat de gegevens zonder aanmelding zijn geëxporteerd; dit is geen bewijs en de uitvoering is NIET UITGEVOERD. |

### De preflight uitvoeren

Geef `--reference-date` op om de uitvoer elke dag hetzelfde te houden; laat dit weg
om de datum van vandaag in UTC te gebruiken.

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

De regressie-inventaris bevat `gpt-5.2` versie `2025-12-11`, `gpt-4o-mini`
versie `2024-07-18` en een Mistral-model waarvan de afschaffing alleen in een voetnoot bij het
schema staat. Alle drie worden op die datum afgewezen:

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

Gegevens die zonder aanmelding zijn geëxporteerd, zijn geen bewijs. De uitvoering is NIET
UITGEVOERD en maakt geen netwerkverbinding:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Richt dezelfde opdracht op je eigen bestanden om je eigen voorbeelden te beoordelen:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Een lege inventaris, een ontbrekend of onleesbaar bestand en een lifecycle-bestand zonder
vermeldingen worden ook gemarkeerd als NIET UITGEVOERD, omdat er niets is gecontroleerd.

### Het resultaat lezen

Elk voorbeeld krijgt één beoordelingsrecord in de JSON- `review_records` lijst. Plak
het record in de pull-aanvraag.

| Veld van het beoordelingsrecord | JSON-sleutel |
|---|---|
| Pad naar voorbeeld | `sample_path` |
| Model en versie | `model`, `version` en `resolved_version` |
| Locatie | `location` en `deployment_type` |
| Status | `stage` |
| Bewijs voor beide mijlpalen | `deprecation.evidence` en `retirement.evidence`, elk met de bijbehorende `date` en `basis` (`exact` of `lower_bound`) |
| Bronnen | `sources` |
| Controledatum in UTC | `checked_utc` |
| Beoordelaar | `reviewer` |
| Grensdatum | `cutoff` |
| Beslissing | `decision`, `rejection_kind` en `reasons` |
| Volgende beoordeling | `next_review`: één maand na de referentiedatum, of eerder als een mijlpaal bijna binnen de periode valt. Alleen een geaccepteerd voorbeeld heeft er een. |

De sleutel op het hoogste niveau `network_calls` is altijd `0`. Dit is een constante, geen
meting: bewakingstests controleren dat geen van beide hulpmiddelen een netwerkmodule importeert
en dat een uitvoering geen socket opent.

### Gegevens alleen-lezen verzamelen

Gebruik alleen-lezenbronnen en vermeld ze in `sources`:

- Het uitfaseringsschema voor modellen en het uitfaseringsbeleid op Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  en
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- De regionale modellijst (Models - List, API 2024-10-01), die
  `lifecycleStatus` en `deprecation.inference`, de uitfaseringsdatum, rapporteert:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  De Azure CLI-query `az cognitiveservices model list --location <region>`
  leest metadata van regionale modellen. De uitvoervorm is voor dit
  hulpmiddel niet geverifieerd. Kopieer de waarden daarom handmatig naar de JSON en vermeld de opdracht als
  bron.

Volgens de referentie voor Learn-machtigingen vereist het weergeven van modellen
`Microsoft.CognitiveServices/locations/models/read` en het weergeven van implementaties
vereist `Microsoft.CognitiveServices/accounts/deployments/read`. De ingebouwde
Reader-rol heeft `*/read` op het besturingsvlak en dekt dus beide. Dit is afkomstig
uit de documentatie; het is niet uitgevoerd op een abonnement.

Zet nooit sleutels, tokens, tenant- of abonnements-ID's of eindpunten in deze bestanden.
De tests doorzoeken de bestanden in deze map op GUID's, Azure-resourcepaden en
hostnamen van eindpunten, bearer-tokens, tekenreeksen die op sleutels lijken en paden naar gebruikersprofielen,
maar ze kunnen je eigen bestanden niet doorzoeken.

### Een gedeelde implementatie valideren (instructeurs)

Een gedeelde implementatie is een implementatie die een klas gebruikt via een projectverbinding of
een gateway. Deze stappen lezen alleen metadata:

1. Lees de modelnaam, versie en uitgever van de implementatie (`properties.model`),
   de SKU (`sku.name`) en de upgradeoptie (`properties.versionUpgradeOption`).
   De referentie Deployments - List (API 2024-10-01) beschrijft ze:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   De Azure CLI-opdracht voor het weergeven van implementaties is hier niet geverifieerd.
2. Schrijf één inventarisvermelding. `deployment_type` is de SKU-naam. Zet de
   versie die je hebt beoordeeld in `version` en de versie die de implementatie nu aanbiedt
   in `resolved_version`; een verschil wordt afgewezen. Het upgradebeleid moet
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` zijn en
   `OnceCurrentVersionExpired` kan de implementatie naar een andere versie verplaatsen, en
   een implementatie zonder expliciete versie krijgt een standaardversie die kan veranderen.
3. Vermeld de verborgen afhankelijkheden (beoordelaars, toolmodellen, agentdefinities,
   routers) als `dependencies`.
4. Wanneer een projectverbinding of gateway vóór het model staat, controleer je
   beide uiteinden en de daadwerkelijke backendversie. Een werkende verbinding betekent niet dat het model is
   goedgekeurd.
5. Voer de preflight opnieuw uit na elke wijziging van versie, regio of SKU, na een
   melding van de provider en maandelijks.

## Foundry Local-preflight

### Wat wordt gecontroleerd

De controles worden in deze volgorde uitgevoerd. Python en de SDK komen uit de omgeving, de
cataloguscontroles uit twee opgeslagen catalogusbestanden en de probe uit een live uitvoering:

1. Python is 3.11 tot en met 3.14, het bereik van de vastgezette SDK.
2. De geïnstalleerde `foundry-local-sdk` is exact de vastgezette release.
3. De alias staat in de catalogus. Er wordt geen ander model gebruikt.
4. De alias en de CPU-variant komen uit de `Public` bron met een
   `apache-2.0` of `MIT` licentie, en de CPU-variant vermeldt een downloadgrootte. De
   grootte wordt vermeld, zodat een cursist die vóór een download kan zien.
5. Voor een agentles moet de catalogusvlag voor toolaanroepen true zijn. Een false-vlag
   en een vlag die de catalogus niet opgeeft, maken het model allebei ongeschikt.
6. De probe slaagt. Een model wordt toegelaten op basis van wat het doet, niet van een vlag: een model
   kan melden dat de vlag true is en toch mislukken bij de toolrondgang. Een chatles
   vereist een kort antwoord en een agentles een toolrondgang.

Zonder `--live` is er geen probe, dus is het beste resultaat NOT EXECUTED
(`probe_not_run`, of `sdk_not_installed` wanneer de SDK ontbreekt). Alleen een geslaagde
probe krijgt de status ACCEPTED. Een afwijzing gaat altijd vóór een reden voor NOT EXECUTED, en beide
worden vermeld.

Een ontbrekende alias leidt hier tot afwijzing. Los in een les de alias tijdens de
uitvoering in code op en sla de les over met een duidelijke melding; gebruik nooit een ander model.

### Sla de catalogus op

De tool leest de catalogus uit twee bestanden die zijn opgeslagen met de Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

De eerste uitvoering van die CLI start de Foundry Local-service en downloadt mogelijk
uitvoeringsproviders. De preflight voert de CLI nooit uit. Windows PowerShell 5.1
schrijft UTF-16 wanneer je omleidt met `>`; de tool leest alleen UTF-8 en meldt
`catalog_unreadable` in plaats van te gokken.

### Uitvoeren

Een agentles met een alias waarvan de catalogusvlag false is:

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

De controledatum is de datum van vandaag in UTC. Op deze computer is Foundry Local niet geïnstalleerd, dus
wordt de afwijzing naast de reden NOT EXECUTED vermeld. Een alias die
alle cataloguscontroles doorstaat op een computer zonder Foundry Local krijgt de status NOT EXECUTED, wat
nooit een fout is en nooit een download veroorzaakt:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python en de SDK

| Python | Geïnstalleerde SDK | Resultaat |
|---|---|---|
| 3.11 tot en met 3.14 | `foundry-local-sdk` 2.4.1 | Ga verder met de cataloguscontroles. |
| 3.11 tot en met 3.14 | Elke andere versie | REJECTED, `sdk_outside_pin`. |
| 3.11 tot en met 3.14 | Geen | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 of hoger, of lager dan 3.11 | Alles | REJECTED, `python_version_unsupported`. |

Zet de SDK in de requirements van een les vast, bijvoorbeeld zo:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

De wheels voor 2.4.1 en 2.5.0 vermelden `Requires-Python: <3.15,>=3.11`. Zonder de
marker kiest pip op Python 3.15 stilzwijgend de oude 1.2.x-reeks (1.2.4 werd
gezien) in plaats van een fout te geven. Met de marker geeft pip wel een duidelijke fout. Voer nooit
`pip install foundry-local`uit: die naam is een niet-gerelateerde tijdelijke aanduiding van een derde partij.
Installeer vanuit de goedgekeurde pakketbron van je organisatie. De preflight is
strenger dan de `==`van pip: een pre-release, post-release of lokale versie zoals
`2.4.1+cpu` wordt `sdk_outside_pin`.

Bij rooktests die zijn uitgevoerd toen de vastgezette versie werd gekozen, bleek dat de officiële weerstool
de juiste uitvoer gaf met `qwen2.5-0.5b` op SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
en 2.4.1, en dat SDK 2.5.0 dit weigerde. Voer de live probe uit voordat je de
vastgezette versie wijzigt.

### Live probe

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Met `--live` en zonder catalogusbestanden komen de alias- en variantenlijsten uit de
geïnstalleerde SDK. Met beide catalogusbestanden leveren de bestanden de catalogus en wordt de SDK
alleen voor de probe gebruikt. `--cache-dir` laat de SDK naar een modelcache verwijzen.

- De variant moet al in de lokale cache staan. Een variant die niet in de cache staat, wordt
  overgeslagen (met de status NOT EXECUTED, `probe_skipped`) en wordt nooit gedownload.
- Een chatles slaagt met een antwoord van 1 tot en met 40 woorden.
- Een agentles slaagt voor een toolrondgang met een alleen-lezen-tool:
  `lookup_course_topic`het model moet de tool aanroepen, de juiste naam en
  geldige argumenten gebruiken, de zoekopdracht moet het onderwerp vinden en het uiteindelijke antwoord moet
  het resultaat gebruiken.
- De fouttekst van de probe wordt afgekapt op 500 tekens. Er kunnen lokale paden in staan, dus
  lees de tekst voordat je die deelt.
- De preflight roept nooit SDK-functies aan die een model of
  uitvoeringsproviders downloaden, een model registreren of een webservice starten. Een test mislukt als
  een van die namen in de code voorkomt.
- Het live pad is niet uitgevoerd met een echte SDK. Zie het einde van dit bestand.

### Levenscyclus van lokale modellen

Er is geen levenscyclus- of uitfaseringsbeleid voor Foundry Local gevonden. Noteer "geen melding
gevonden" met de datum en de bronnen die je in de pull request hebt gecontroleerd, en
controleer dit opnieuw vóór publicatie en maandelijks. De preflight kan dit niet voor
je doen. De preflight kan alleen opmerken dat een alias uit de catalogus is verdwenen (`alias_missing`).

Een `phi-3` alias voegt de waarschuwing toe `older_family`: geef in nieuwe
voorbeelden de voorkeur aan een nieuwere familie. Dit is een voorkeur voor actualiteit, geen uitfaseringsmelding, en een waarschuwing
verandert de beslissing nooit.

## Regels en hun tests

Elke regel, reden voor NOT EXECUTED en waarschuwing heeft een test met de naam `test_` plus de bijbehorende
code. Een controletest in `tests/test_guards.py` mislukt wanneer deze tabellen en de
code niet overeenkomen.

### Levenscyclusregels

| Regel | Soort | Betekenis | Test |
|---|---|---|---|
| `inventory_incomplete` | niet geverifieerd | Het voorbeeldpad, model, locatie of implementatietype ontbreekt. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | niet geverifieerd | De versie is leeg, latest, default of auto, in plaats van de exacte beoordeelde versie. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | uitgesloten | De implementatie gebruikt een andere versie dan de beoordeelde versie. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | uitgesloten | Het upgradebeleid kan de implementatie naar een andere versie verplaatsen. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | niet geverifieerd | Er is geen upgradebeleid vastgelegd. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | niet geverifieerd | Er is geen levenscyclusregistratie voor het model en de versie. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | niet geverifieerd | De registraties gelden voor een andere locatie, dus voor deze locatie is niets aangetoond. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | niet geverifieerd | De registraties gelden voor een ander implementatietype, dus voor dit type is niets aangetoond. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | niet geverifieerd | Twee registraties voor dezelfde tuple spreken elkaar tegen over de fase of datums. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | uitgesloten | De fase is preview. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | uitgesloten | De fase is legacy. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | uitgesloten | De fase is in uitfasering, afgeschaft of buiten gebruik gesteld. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | niet geverifieerd | De fase is niet algemeen beschikbaar en is geen fase die de preflight kent (bijvoorbeeld Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | niet geverifieerd | De uitfaseringsdatum ontbreekt of is geen datum. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | niet geverifieerd | De datum waarop het model buiten gebruik wordt gesteld, ontbreekt of is geen datum. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | uitgesloten | De uitfasering vindt plaats op of vóór de peildatum (niet geverifieerd wanneer de datum een ondergrens is). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | uitgesloten | Het model wordt op of vóór de peildatum buiten gebruik gesteld (niet geverifieerd wanneer de datum een ondergrens is). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | niet geverifieerd | Een ondergrens is alleen geldig voor de publieke cloud en een model dat niet is gefinetuned. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | niet geverifieerd | Bij een mijlpaal ontbreekt bewijstekst die aangeeft waar de datum vandaan komt. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | niet geverifieerd | De registratie vermeldt geen bron. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | niet geverifieerd | De controledatum in UTC ontbreekt, is geen datum of ligt na de referentiedatum. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | niet geverifieerd | De controle is meer dan één kalendermaand ouder dan de referentiedatum. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | uitgesloten, of niet geverifieerd wanneer de afhankelijkheid | Een verborgen afhankelijkheid (beoordelaar, toolmodel, agentdefinitie, router) dezelfde regels niet doorstond. | `LifecycleRuleTests.test_ineligible_dependency` |

### Levenscyclus: NOT EXECUTED

| Reden | Soort | Betekenis | Test |
|---|---|---|---|
| `no_inventory` | niet uitgevoerd | De inventaris bevat geen gepubliceerd voorbeeld, dus er is niets gecontroleerd. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | niet uitgevoerd | Er zijn geen levenscyclusregistraties, dus er kan niets worden aangetoond. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | niet uitgevoerd | De levenscyclusgegevens zijn geëxporteerd zonder aan te melden; ze vormen geen bewijs. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | niet uitgevoerd | Een gegevensbestand ontbreekt, is geen UTF-8 JSON of heeft de verkeerde structuur. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local-regels

| Regel | Soort | Betekenis | Test |
|---|---|---|---|
| `python_version_unsupported` | afgewezen | Python valt buiten 3.11 tot en met 3.14, het bereik van de vastgezette SDK. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | afgewezen | De geïnstalleerde foundry-local-sdk is niet exact de vastgezette release. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | afgewezen | De alias staat niet in de catalogus. Er wordt geen ander model gebruikt. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | afgewezen | De aliasregistratie of de CPU-variant komt niet uit de Public-bron. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | afgewezen | De licentie ontbreekt of is niet apache-2.0 of MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | afgewezen | De alias heeft geen CPU-variant. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | afgewezen | De CPU-variant vermeldt geen downloadgrootte. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | afgewezen | Een agentles vereist toolaanroepen en de catalogusvlag is false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | afgewezen | Een agentles vereist toolaanroepen en de catalogus heeft geen vlag. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | afgewezen | De test is uitgevoerd en het model is er niet voor geslaagd, ongeacht de vlag. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: NIET UITGEVOERD

| Reden | Soort | Betekenis | Test |
|---|---|---|---|
| `sdk_not_installed` | niet uitgevoerd | foundry-local-sdk is niet geïnstalleerd, dus Foundry Local is hier niet beschikbaar. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | niet uitgevoerd | Er zijn geen catalogusgegevens opgegeven. Geef beide catalogusbestanden op of gebruik --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | niet uitgevoerd | Een catalogusbestand ontbreekt, is geen UTF-8-JSON of heeft de verkeerde structuur. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | niet uitgevoerd | Er is geen live test aangevraagd. Geef --live op met de variant in de cache. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | niet uitgevoerd | De variant staat niet in de lokale modelcache; deze preflight downloadt nooit iets. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | niet uitgevoerd | De live runtime kon niet worden geopend. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: waarschuwingen

| Waarschuwing | Soort | Betekenis | Test |
|---|---|---|---|
| `older_family` | waarschuwing | De phi-3-familie is ouder; voor nieuwe voorbeelden verdient een nieuwere familie de voorkeur. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | waarschuwing | De test is voltooid, maar het sluiten van de SDK is mislukt. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Overige gevallen en hun tests

| Geval | Test |
|---|---|
| Een onderbouwde, in aanmerking komende tuple met beide mijlpalen later wordt geaccepteerd | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| Een mijlpaal op de uiterste datum wordt afgewezen | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| Een ondergrens één dag na de uiterste datum wordt geaccepteerd | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Een van beide mijlpalen binnen de periode leidt tot afwijzing van het voorbeeld | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| De uiterste datum wordt begrensd op het einde van de maand | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` versie 2025-12-11 met uitfasering op 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` versie 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| Een afschrijving die alleen in een voetnoot wordt vermeld | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Elke afwijzingsfixture activeert zijn eigen regel | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| Een grader die al is afgeschaft, wijst het voorbeeld af | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| Een export zonder authenticatie is NIET UITGEVOERD | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Elke levenscyclusuitkomst rapporteert nul netwerkoproepen | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| Een chatles wordt pas geaccepteerd na een geslaagde test | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| Een agentles wordt pas geaccepteerd na een geslaagde tool-rondreis | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Op een machine zonder Foundry Local wordt niets UITGEVOERD en wordt er niets geopend | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| Een live uitvoering laat een variant die niet in de cache staat ongemoeid | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Fixtures

Alle fixtures zijn offline JSON met een `description`. Geen enkele bevat een tenant,
abonnement, implementatienaam, sleutel of eindpunt.

| Fixture | Inhoud |
|---|---|
| `lifecycle/records.json` | Levenscyclusrecords. De `gpt-5.2`, `gpt-4o-mini` en `mistral-document-ai-2512` records bevatten waarden die op 2026-12-11 zijn afgelezen uit de regionale modellijst en het uitfaseringsschema (de `gpt-5.2` uitfasering is een ondergrens). Elk `example-*` record is SYNTHETISCH. |
| `lifecycle/records_unauthenticated.json` | Een export die is geprobeerd zonder aan te melden. |
| `lifecycle/inventory_eligible.json` | SYNTHETISCHE voorbeelden die op 2026-12-11 worden geaccepteerd. |
| `lifecycle/inventory_regression.json` | De drie regressievoorbeelden, allemaal afgewezen op 2026-12-11. |
| `lifecycle/inventory_rejections.json` | SYNTHETISCHE voorbeelden die elk één regel activeren. |
| `lifecycle/inventory_empty.json` | Geen voorbeelden: NIET UITGEVOERD. |
| `foundry_local/aliases.json` | De structuur van `foundry model list -o json`: negen records gekopieerd uit een echte export en drie SYNTHETISCHE `example-*` records voor de regels over bron, licentie en grootte. |
| `foundry_local/variants.json` | De structuur van `foundry model list --variants -o json`, met dezelfde verdeling tussen echt en SYNTHETISCH. |
| `foundry_local/environments.json` | Benoemde combinaties van Python en SDK, waaronder Python 3.15 en de SDK's 2.5.0 en 1.2.4. Dit zijn beschrijvingen, geen echte interpreters. |
| `foundry_local/probe_results.json` | Testresultaten die als testdubbels zijn gebruikt. De twee mislukkingen zijn vastgelegd met SDK 2.5.0; de geslaagde en niet-in-cache-vormen zijn geconstrueerd. |

De paden in de inventarissen zijn tijdelijke aanduidingen, geen bestanden in deze repository.
De datums in de echte records zijn afgelezen op 2026-12-11 en raken verouderd: vernieuw
ze aan de hand van de bronnen voordat je ze gebruikt voor een nieuwe beslissing.

## Wat niet is geverifieerd

- De live Foundry Local-test is niet uitgevoerd met een echte SDK. De tests
  testen dit alleen via een nep-SDK (`tests/_fake_sdk.py`).
- Er is niet geverifieerd of het initialiseren van de SDK of het weergeven van de catalogus
  netwerkverzoeken doet. Ga ervan uit dat `--live` mogelijk het netwerk gebruikt.
- Hoe de SDK-catalogus wordt gekoppeld aan de `Public` bron is niet geverifieerd. In één
  vastgelegde uitvoering vermeldde de SDK 52 aliassen, terwijl de CLI er 53 vermeldde, zonder
  `deepseek-r1-1.5b`. Een live catalogus vermeldt die alias als `alias_missing` en een
  CLI-export als `no_cpu_variant`. Beide worden afgewezen.
- De uitvoervormen van `az cognitiveservices model list` en van een opdracht die
  implementaties weergeeft, zijn niet geverifieerd.
- De vastgelegde mislukkingen gebruiken SDK 2.5.0, niet de vastgepinde 2.4.1. De
  `lookup_course_topic` test is niet uitgevoerd met 2.4.1.
- Er wordt uitgegaan van één CPU-variant per alias: de eerste die wordt vermeld.
- Een datum en tijd zonder tijdzoneaanduiding worden als UTC gelezen.
- De guard-tests zijn waarschuwingssignalen, geen bewijzen. Ze controleren imports en namen en
  kunnen niet aantonen dat geen enkel codepad het netwerk bereikt.
- De tests zijn alleen uitgevoerd op Windows, met Python 3.10 tot en met 3.15.2. Het Python 3.15-
  geval van de Foundry Local-preflight is gecontroleerd met een beschreven omgeving,
  niet met een SDK op een echte Python 3.15-interpreter, omdat de vastgepinde SDK 3.15
  niet ondersteunt.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->