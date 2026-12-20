# Forhåndskontrol af modeller

To små kontroller, der hjælper en bidragyder med dateret dokumentation for, at en
model må bruges i en lektion. Kør én, før et eksempel, der afhænger af en model,
flettes eller publiceres, og gem resultatet sammen med pull requesten.

| Værktøj | Spørgsmål, det besvarer | Fil |
|---|---|---|
| Forhåndskontrol af livscyklus | Leveres denne cloudmodel stadig seks kalendermåneder efter kontroldatoen i præcis denne version, region og implementeringstype? | `lifecycle_preflight.py` |
| Forhåndskontrol af Foundry Local | Må dette Foundry Local-alias bruges i en lektion på en maskine med den fastlåste SDK-version? | `foundry_local_preflight.py` |

Begge værktøjer bruger kun Pythons standardbibliotek. Hvert af dem er et sæt almindelige
funktioner, der tager en referencedato og data og returnerer en afgørelse med
begrundelser samt et tyndt kommandolinjeinterface. Forhåndskontrollen af livscyklus læser to JSON-filer,
som du angiver, og foretager ingen netværkskald. Forhåndskontrollen af Foundry Local læser
gemte katalogfiler; kun den valgfrie `--live` probe bruger den installerede SDK.
Ingen af værktøjerne downloader en model eller starter Foundry Local-tjenesten.

| Afslutningskode | Afgørelse | Betydning |
|---|---|---|
| 0 | ACCEPTED | Alle elementer bestod alle regler. |
| 1 | REJECTED | Mindst én regel afviste et element. |
| 2 | NOT EXECUTED | Intet blev dokumenteret: der var ingen data, ingen værktøjer eller intet login. Dette er hverken en fejl eller en godkendelse. En kommandolinje, der ikke kan fortolkes, afsluttes også med 2. |

Hvert værktøj udskriver sit JSON-resultat på stdout og et kort resumé på stderr. I
PowerShell skal du læse afslutningskoden fra `$LASTEXITCODE`. `--output PATH` skriver også
JSON til en UTF-8-fil.

Et accepteret resultat er en dateret registrering, ikke en garanti. Udbydere kan ændre en
plan, også med en akut udfasning. Kør forhåndskontrollen igen
før fletning og før publicering, derefter hver måned og straks
efter en meddelelse om livscyklus. Der findes med vilje ingen liste over »sikre« modeller:
dokumentationen er afgørelsen. Forhåndskontrollerne kontrollerer ikke tilladelser, kvoter,
forbindelser eller værktøjsunderstøttelse for en cloudimplementering.

## Kør testene

Fra roden af repositoriet:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Testene kræver hverken netværk, Azure-abonnement eller Foundry Local. De bruger
filerne i `fixtures/` og testdobler, og de fejler, hvis en forhåndskontrol åbner en
netværksforbindelse. De består på Python 3.10, 3.11, 3.12, 3.13, 3.14 og 3.15.2
(køres kun på Windows den 2026-12-12). Nogle test skriver kortvarige `scratch-*`
mapper ved siden af testfilerne og fjerner dem; slet eventuelle mapper, der er tilbage efter en
afbrudt kørsel.

## Forhåndskontrol af livscyklus

### Hvad den afgør

For hvert eksempel, der leveres, tager forhåndskontrollen tuplen af model, præcis version,
placering, implementeringstype og opgraderingspolitik og kontrollerer den i forhold til en livscyklus
registrering. Skjulte afhængigheder (en bedømmer, en værktøjsmodel, en agentdefinition eller en
router) følger de samme regler, og en afhængighed, der ikke består, medfører afvisning af eksemplet. Et
implementeringsnavn eller en miljøvariabel er ikke en modelidentitet: skriv ned,
hvad det løses til.

Skæringsdatoen er referencedatoen plus seks kalendermåneder, begrænset til månedens sidste dag:
2026-12-11 giver 2027-06-11, og 2026-08-31 giver 2027-02-28. Et
eksempel accepteres kun, når både udfasningen og tilbagetrækningen ligger
strengt efter skæringsdatoen. En milepæl på skæringsdatoen afvises. Efter
tilbagetrækningen returnerer forespørgsler til modellen `410 Gone`.

Værktøjet afviser som standard, hvis der er tvivl. En afvisning har én af to typer:

| Type | Hvornår | Hvad bidragyderen kan gøre |
|---|---|---|
| udelukket | Dokumentationen viser, at modellen ikke er egnet: en forhåndsvisnings-, ældre, udfasnings-, udfaset eller tilbagetrukket status, en milepæl inden for tidsrummet eller en opgraderingspolitik eller implementering, der kan ende på en anden version. | Vælg en anden model. |
| ikke bekræftet | Dokumentationen mangler, er forældet, modstridende eller vedrører en anden region, implementeringstype eller version, eller en dato er kun en nedre grænse, der ikke ligger efter skæringsdatoen. | Ret dokumentationen, eller tilbyd kun den lokale øvelse. |

### Nedre grænser og stadier

En registrering kan angive en dato som en nedre grænse, dvs. »ikke tidligere end«. En nedre
grænse efter skæringsdatoen består; en på eller før den er ikke bekræftet, fordi
det ikke vides, om den faktiske dato ligger senere. Nedre grænser er kun tilladt, når
registreringen angiver, at `cloud` er `public` og `fine_tuned` er `false`. Hvorvidt en
udgiver følger en ekstraordinær livscyklus, afgøres af den, der gennemgår dokumentationen, ikke af
værktøjet.

Udled ikke en nedre grænse alene ud fra beregninger baseret på politikken. Den offentliggjorte
tilbagetrækning af `gpt-5.2` version `2025-12-11` er 2027-06-08, tre dage før
versionsdatoen plus 18 måneder (2027-06-11), så en dato beregnet ud fra
politikken kan ligge senere end den faktiske dato. Registrer kun en nedre grænse, når et
dokument garanterer den, og angiv dokumentet i dokumentationen.

Kun `GenerallyAvailable` (eller `GA`) består. Models API kan også rapportere
`Stable`, som forhåndskontrollen behandler som ikke bekræftet: Bekræft stadiet i
tilbagetrækningsplanen, og registrer `GenerallyAvailable` sammen med dokumentationen.

### Input

To JSON-filer. Testdataene i `fixtures/lifecycle/` viser alle felterne.

Fortegnelsen er et objekt med en `samples` liste (en almindelig liste virker også), én
post for hvert leveret eksempel:

| Felt | Betydning |
|---|---|
| `sample_path` | Notebook-, script- eller lektionsfilen, der bruger modellen. |
| `publisher` | Valgfrit. Modeludgiveren. |
| `model` | Modelnavnet, sådan som udbyderen offentliggør det. |
| `version` | Den præcise gennemgåede version. `latest`, `default`, `auto` og en tom værdi afvises. |
| `location` | Azure-regionen for implementeringen. |
| `deployment_type` | Implementeringens SKU, for eksempel `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` accepteres også). En politik, der kan flytte implementeringen til en anden version, afvises. |
| `resolved_version` | Valgfrit. Den version, som implementeringen aktuelt leverer. En værdi, der afviger fra `version` afvises som et flyttet alias. |
| `dependencies` | Valgfrit. Skjulte afhængigheder, hver med et `role` og de samme tuplefelter, for eksempel en bedømmermodel. |

Livscyklusdataene er et objekt med en `records` liste (en almindelig liste virker også)
og `authenticated`:

| Felt | Betydning |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Tuplen, som registreringen beskriver. En registrering for en anden region eller implementeringstype er ikke dokumentation for denne. |
| `cloud`, `fine_tuned` | Begge er nødvendige for at tillade en nedre grænse: `public` og `false`. |
| `stage` | `GenerallyAvailable` eller `GA` består. `Preview` og `Legacy` er udelukket, ligesom `Deprecating`, `Deprecated` og `Retired`. |
| `deprecation_date`, `retirement_date` | En dato som `2027-06-08` eller en dato og et klokkeslæt. En manglende eller ugyldig værdi er ikke bekræftet. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` når datoen kun er en nedre grænse. |
| `deprecation_evidence`, `retirement_evidence` | Tekst, der angiver, hvor hver dato stammer fra. Påkrævet. |
| `sources` | Mindst én kilde: et dokumentationslink eller den kommando, der blev kørt. |
| `checked_utc` | UTC-datoen, hvor dataene blev læst. En kontrol, der er mere end én kalendermåned ældre end referencedatoen, er forældet. |
| `authenticated` | Selvangivet: forhåndskontrollen kan ikke kontrollere det. `false` betyder, at dataene blev eksporteret uden login; det er ikke dokumentation, og kørslen er NOT EXECUTED. |

### Kør den

Angiv `--reference-date` for at få samme resultat hver dag; udelad den
for at bruge dags dato i UTC.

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

Regressionstestfortegnelsen indeholder `gpt-5.2` version `2025-12-11`, `gpt-4o-mini`
version `2024-07-18` og en Mistral-model, hvis udfasning kun er nævnt i en
fodnote i planen. Alle tre afvises på denne dato:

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

Data, der blev eksporteret uden login, er ikke dokumentation. Kørslen er NOT
EXECUTED og foretager ingen netværkskald:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

Hvis du vil gennemgå dine egne eksempler, skal du angive dine egne filer til den samme kommando:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

En tom fortegnelse, en manglende eller ulæselig fil og en livscyklusfil uden
poster er også NOT EXECUTED, fordi intet blev kontrolleret.

### Læs resultatet

Hvert eksempel får én gennemgangspost i JSON- `review_records` listen. Indsæt
posten i pull requesten.

| Felt i gennemgangsposten | JSON-nøgle |
|---|---|
| Eksempelsti | `sample_path` |
| Model og version | `model`, `version` og `resolved_version` |
| Placering | `location` og `deployment_type` |
| Stadie | `stage` |
| Dokumentation for begge milepæle | `deprecation.evidence` og `retirement.evidence`, hver med sin `date` og `basis` (`exact` eller `lower_bound`) |
| Kilder | `sources` |
| Kontroldato i UTC | `checked_utc` |
| Gennemgået af | `reviewer` |
| Skæringsdato | `cutoff` |
| Afgørelse | `decision`, `rejection_kind` og `reasons` |
| Næste gennemgang | `next_review`: én måned efter referencedatoen eller tidligere, når en milepæl snart kommer inden for tidsrummet. Kun et accepteret eksempel har en sådan. |

Topnøglen `network_calls` er altid `0`. Det er en konstant, ikke en
måling: beskyttelsestest kontrollerer, at ingen af værktøjerne importerer et netværksmodul,
og at en kørsel ikke åbner nogen socket.

### Indsaml data skrivebeskyttet

Brug skrivebeskyttede kilder, og angiv dem i `sources`:

- Modeltilbagetrækningsplanen og tilbagetrækningspolitikken på Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  og
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Den regionale modelliste (Models - List, API 2024-10-01), som rapporterer
  `lifecycleStatus` og `deprecation.inference`, tilbagetrækningsdatoen:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI-forespørgslen `az cognitiveservices model list --location <region>`
  læser metadata for regionale modeller. Dens outputformat blev ikke verificeret for dette
  værktøj, så kopiér værdierne manuelt til JSON-filen, og angiv kommandoen som
  kilde.

Ifølge Learn-referencen for tilladelser kræver det at få vist modeller
`Microsoft.CognitiveServices/locations/models/read` og at få vist implementeringer
at have `Microsoft.CognitiveServices/accounts/deployments/read`. Den indbyggede
Reader-rolle har `*/read` på kontrolplanet, så den dækker begge dele. Dette stammer
fra dokumentationen; det blev ikke kørt mod et abonnement.

Anbring aldrig nøgler, tokens, lejer- eller abonnements-id'er eller slutpunkter i disse filer.
Testene scanner filerne i denne mappe for GUID'er, Azure-ressourcestier og
værtsnavne på slutpunkter, bearer-tokens, strenglignende værdier og brugerprofilstier,
men de kan ikke scanne dine egne filer.

### Validér en delt implementering (undervisere)

En delt implementering er en, som en klasse tilgår via en projektforbindelse eller
en gateway. Disse trin læser kun metadata:

1. Læs implementeringens modelnavn, version og udgiver (`properties.model`),
   dens SKU (`sku.name`) og dens opgraderingspolitik (`properties.versionUpgradeOption`).
   referencen Deployments - List (API 2024-10-01) beskriver dem:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Azure CLI-kommandoen til at vise implementeringer blev ikke verificeret her.
2. Skriv én inventarpost. `deployment_type` er SKU-navnet. Angiv den
   version, du har gennemgået, i `version` og den version, som implementeringen aktuelt leverer,
   i `resolved_version`; et uoverensstemmende versionsnummer afvises. Opgraderingspolitikken skal være
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` og
   `OnceCurrentVersionExpired` kan flytte implementeringen til en anden version, og
   en implementering uden en eksplicit version får en standardversion, der kan ændres.
3. Opfør de skjulte afhængigheder (bedømmere, værktøjsmodeller, agentdefinitioner,
   routere) som `dependencies`.
4. Når en projektforbindelse eller en gateway er placeret foran modellen, skal du kontrollere
   begge ender og den faktiske backendversion. En fungerende forbindelse er ikke en godkendelse af
   modellen.
5. Kør forhåndskontrollen igen efter enhver ændring af version, region eller SKU, efter en
   meddelelse fra udbyderen og hver måned.

## Forhåndskontrol af Foundry Local

### Hvad den kontrollerer

Kontrollerne køres i denne rækkefølge. Python og SDK'et kommer fra miljøet,
katalogkontrollerne fra to gemte katalogfiler, og afprøvningen fra en livekørsel:

1. Python er fra 3.11 til 3.14, det interval, som den fastlåste SDK-version understøtter.
2. Den installerede `foundry-local-sdk` er præcis den fastlåste version.
3. Aliaset findes i kataloget. Ingen anden model sættes i stedet.
4. Aliaset og dets CPU-variant kommer fra kilden `Public` med en
   `apache-2.0` eller `MIT` licens, og CPU-varianten angiver en downloadstørrelse. Størrelsen
   rapporteres, så en kursist kan se den, inden noget downloades.
5. En agentlektion kræver, at katalogets flag for værktøjskald er true. Et false-flag
   og et flag, som kataloget ikke angiver, gør begge modellen uegnet.
6. Afprøvningen lykkes. En model godkendes ud fra dens funktion, ikke ud fra et flag: En model
   kan angive flaget som true og stadig fejle værktøjets rundtur. En chatlektion
   kræver et kort svar, og en agentlektion kræver en værktøjsrundtur.

Uden `--live` er der ingen afprøvning, så det bedst mulige resultat er NOT EXECUTED
(`probe_not_run`, eller `sdk_not_installed` hvis SDK'et mangler). Kun en bestået
afprøvning giver ACCEPTED. En afvisning har altid forrang frem for en NOT EXECUTED-begrundelse, og begge
anføres.

Et manglende alias afvises her. I en lektion skal aliaset slås op i koden ved
kørsel, og lektionen skal springes over med en tydelig besked; erstat aldrig med en anden model.

### Gem kataloget

Værktøjet læser kataloget fra to filer, der er gemt fra Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Første gang CLI'en køres, startes Foundry Local-tjenesten, og der downloades muligvis
udførelsesudbydere. Forhåndskontrollen kører aldrig CLI'en. Windows PowerShell 5.1
skriver i UTF-16, når du omdirigerer med `>`; værktøjet læser kun UTF-8 og rapporterer
`catalog_unreadable` i stedet for at gætte.

### Kør den

En agentlektion med et alias, hvis katalogflag er false:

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

Kontroldatoen er dags dato i UTC. Denne maskine har ikke Foundry Local, så
afvisningen vises sammen med NOT EXECUTED-begrundelsen. Et alias, der består
alle katalogkontroller på en maskine uden Foundry Local, får resultatet NOT EXECUTED, hvilket
aldrig er en fejl og aldrig udløser en download:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python og SDK'et

| Python | Installeret SDK | Resultat |
|---|---|---|
| 3.11 til 3.14 | `foundry-local-sdk` 2.4.1 | Fortsæt med katalogkontrollerne. |
| 3.11 til 3.14 | Enhver anden version | REJECTED, `sdk_outside_pin`. |
| 3.11 til 3.14 | Ingen | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 eller nyere eller ældre end 3.11 | Hvad som helst | REJECTED, `python_version_unsupported`. |

Fastlås SDK-versionen i en lektions requirements-fil som vist her:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Wheel-filerne for 2.4.1 og 2.5.0 angiver `Requires-Python: <3.15,>=3.11`. Uden
markøren vælger pip på Python 3.15 lydløst den gamle 1.2.x-serie (1.2.4 blev
fundet) i stedet for at fejle. Med den fejler pip tydeligt. Kør aldrig
`pip install foundry-local`: det navn er en uvedkommende tredjepartspladsholder.
Installer fra din organisations godkendte pakkekilde. Forhåndskontrollen er
strengere end pips `==`: en pre-release-, post-release- eller lokal version såsom
`2.4.1+cpu` er `sdk_outside_pin`.

Røgtjek, der blev registreret, da versionen blev fastlåst, viste, at det officielle vejr-værktøjsflow
svarede korrekt med `qwen2.5-0.5b` på SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
og 2.4.1, mens SDK 2.5.0 afviste det. Kør liveafprøvningen, før du ændrer den
fastlåste version.

### Liveafprøvning

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Med `--live` og uden katalogfiler hentes alias- og variantlisterne fra det
installerede SDK. Med begge katalogfiler leveres kataloget af filerne, og SDK'et
bruges kun til afprøvningen. `--cache-dir` retter SDK'et mod en modelcache.

- Varianten skal allerede findes i den lokale cache. En variant, der ikke er cachelagret,
  springes over (med resultatet NOT EXECUTED, `probe_skipped`) og downloades aldrig.
- En chatlektion består med et svar på 1 til 40 ord.
- En agentlektion består, hvis en rundtur med et skrivebeskyttet værktøj
  `lookup_course_topic`: modellen skal kalde værktøjet, bruge det korrekte navn og
  gyldige argumenter, opslaget skal finde emnet, og det endelige svar skal
  bruge resultatet.
- Fejlteksten fra afprøvningen afkortes til 500 tegn. Den kan indeholde lokale stier, så
  læs den, før du deler den.
- Forhåndskontrollen kalder aldrig SDK-funktioner, der downloader en model eller
  udførelsesudbydere, registrerer en model eller starter en webtjeneste. En test fejler, hvis
  et af disse navne forekommer i koden.
- Liveforløbet er ikke blevet kørt mod et rigtigt SDK. Se slutningen af denne fil.

### Livscyklus for lokale modeller

Der blev ikke fundet nogen livscyklus- eller udfasningspolitik for Foundry Local. Registrer "ingen meddelelse
fundet" sammen med datoen og de kilder, du har kontrolleret, i pull requesten, og
kontrollér igen før udgivelse og hver måned. Forhåndskontrollen kan ikke gøre dette
for dig. Den kan kun registrere, at et alias er forsvundet fra kataloget (`alias_missing`).

Et `phi-3` alias tilføjer advarslen `older_family`: foretræk en nyere familie i nye
eksempler. Dette er en præference for aktualitet, ikke en udfasningsmeddelelse, og en advarsel
ændrer aldrig afgørelsen.

## Regler og deres tests

Hver regel, NOT EXECUTED-begrundelse og advarsel har en test med navnet `test_` samt sin
kode. En værnetest i `tests/test_guards.py` fejler, hvis disse tabeller og
koden ikke stemmer overens.

### Livscyklusregler

| Regel | Type | Hvad det betyder | Test |
|---|---|---|---|
| `inventory_incomplete` | uverificeret | Eksempelforløbet, modellen, placeringen eller implementeringstypen mangler. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | uverificeret | Versionen er tom, latest, default eller auto, ikke den nøjagtige version, der blev gennemgået. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | udelukket | Implementeringen løser sig til en anden version end den, der blev gennemgået. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | udelukket | Opgraderingspolitikken kan flytte implementeringen til en anden version. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | uverificeret | Der er ikke registreret nogen opgraderingspolitik. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | uverificeret | Der findes ingen livscyklusregistrering for modellen og versionen. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | uverificeret | Registreringerne dækker en anden placering, så der er intet belæg for denne. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | uverificeret | Registreringerne dækker en anden implementeringstype, så der er intet belæg for denne. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | uverificeret | To registreringer for samme kombination er uenige om fase eller datoer. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | udelukket | Fasen er en forhåndsversion. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | udelukket | Fasen er forældet. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | udelukket | Fasen er under udfasning, udfaset eller udgået. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | uverificeret | Fasen er ikke generelt tilgængelig og er ikke en, som forhåndskontrollen kender (for eksempel Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | uverificeret | Udfasningsdatoen mangler eller er ikke en dato. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | uverificeret | Udgåelsesdatoen mangler eller er ikke en dato. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | udelukket | Udfasningen finder sted på eller før skæringsdatoen (uverificeret, når datoen er en nedre grænse). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | udelukket | Udgåelsen finder sted på eller før skæringsdatoen (uverificeret, når datoen er en nedre grænse). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | uverificeret | En nedre grænse er kun gyldig for den offentlige cloud og en model, der ikke er finjusteret. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | uverificeret | Der er ingen dokumentationstekst for, hvor datoen for en milepæl stammer fra. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | uverificeret | Registreringen angiver ingen kilde. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | uverificeret | Kontroldatoen i UTC mangler, er ikke en dato eller ligger efter referencedatoen. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | uverificeret | Kontrollen er foretaget mere end én kalendermåned før referencedatoen. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | udelukket, eller uverificeret når afhængigheden er | En skjult afhængighed (bedømmer, værktøjsmodel, agentdefinition, router) bestod ikke de samme regler. | `LifecycleRuleTests.test_ineligible_dependency` |

### Livscyklus: NOT EXECUTED

| Begrundelse | Type | Hvad det betyder | Test |
|---|---|---|---|
| `no_inventory` | ikke kørt | Inventarlisten indeholder ingen leveret eksempelløsning, så intet blev kontrolleret. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | ikke kørt | Der findes ingen livscyklusregistreringer, så intet kan dokumenteres. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | ikke kørt | Livscyklusdataene blev eksporteret uden at logge ind; de udgør ikke dokumentation. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | ikke kørt | En datafil mangler, er ikke UTF-8 JSON eller har forkert struktur. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local-regler

| Regel | Type | Hvad det betyder | Test |
|---|---|---|---|
| `python_version_unsupported` | afvist | Python ligger uden for 3.11 til 3.14, det interval, som den fastlåste SDK-version understøtter. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | afvist | Den installerede foundry-local-sdk er ikke præcis den fastlåste version. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | afvist | Aliaset findes ikke i kataloget. Ingen anden model sættes i stedet. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | afvist | Aliasposten eller dens CPU-variant stammer ikke fra Public-kilden. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | afvist | Licensen mangler eller er ikke apache-2.0 eller MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | afvist | Aliaset har ingen CPU-variant. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | afvist | CPU-varianten angiver ikke en downloadstørrelse. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | afvist | En agentlektion kræver værktøjskald, og katalogflaget er false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | afvist | En agentlektion kræver værktøjskald, og kataloget har intet flag. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | afvist | Proben blev kørt, og modellen bestod den ikke, uanset flagets værdi. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: IKKE UDFØRT

| Årsag | Type | Betydning | Test |
|---|---|---|---|
| `sdk_not_installed` | ikke udført | foundry-local-sdk er ikke installeret, så Foundry Local findes ikke her. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | ikke udført | Der blev ikke angivet katalogdata. Angiv begge katalogfiler, eller brug --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | ikke udført | En katalogfil mangler, er ikke UTF-8-JSON eller har en forkert struktur. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | ikke udført | Der blev ikke anmodet om en liveprobe. Brug --live med varianten i cachen. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | ikke udført | Varianten findes ikke i den lokale modelcache; denne forhåndskontrol downloader aldrig noget. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | ikke udført | Live-runtime-miljøet kunne ikke åbnes. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: advarsler

| Advarsel | Type | Betydning | Test |
|---|---|---|---|
| `older_family` | advarsel | phi-3-familien er ældre; nye eksempler bør foretrække en nyere familie. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | advarsel | Proben blev fuldført, men det lykkedes ikke at lukke SDK'et. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Andre tilfælde og deres tests

| Tilfælde | Test |
|---|---|
| En dokumenteret, kvalificeret kombination med begge milepæle senere accepteres | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| En milepæl på skæringsdatoen afvises | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| En nedre grænse én dag efter skæringsdatoen accepteres | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Prøven afvises, hvis en af milepælene ligger inden for vinduet | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Skæringsdatoen begrænses til månedens sidste dag | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` version 2025-12-11 udfases 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` version 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| En udfasning, der kun fremgår af en fodnote | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Hver afvisningsfixture udløser sin egen regel | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| En grader, der allerede er udfaset, afviser prøven | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| En eksport uden godkendelse er IKKE UDFØRT | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Hvert livscyklusresultat rapporterer nul netværkskald | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| En chatlektion accepteres kun efter en bestået probe | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| En agentlektion accepteres kun efter en bestået værktøjsrunde | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| En maskine uden Foundry Local giver IKKE UDFØRT, og intet åbnes | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| En livekørsel lader en variant, der ikke er cachelagret, være urørt | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Fixtures

Alle fixtures er offline-JSON med en `description`. Ingen indeholder en tenant,
abonnement, deploymentnavn, nøgle eller endpoint.

| Fixture | Indhold |
|---|---|
| `lifecycle/records.json` | Livscyklusposter. Filen `gpt-5.2`, `gpt-4o-mini` og `mistral-document-ai-2512` posterne indeholder værdier, der er aflæst fra den regionale modelliste og udfasningsplanen den 2026-12-11 (den `gpt-5.2` udfasning er en nedre grænse). Hver `example-*` post er SYNTETISK. |
| `lifecycle/records_unauthenticated.json` | En eksport, der blev forsøgt uden at logge ind. |
| `lifecycle/inventory_eligible.json` | SYNTETISKE prøver, der accepteres den 2026-12-11. |
| `lifecycle/inventory_regression.json` | De tre regressionseksempler, som alle afvises den 2026-12-11. |
| `lifecycle/inventory_rejections.json` | SYNTETISKE prøver, der hver især udløser én regel. |
| `lifecycle/inventory_empty.json` | Ingen prøver: IKKE UDFØRT. |
| `foundry_local/aliases.json` | Strukturen af `foundry model list -o json`: ni poster kopieret fra en reel eksport og tre SYNTETISKE `example-*` poster for reglerne om kilde, licens og størrelse. |
| `foundry_local/variants.json` | Strukturen af `foundry model list --variants -o json`, med samme opdeling i reelle og SYNTETISKE data. |
| `foundry_local/environments.json` | Navngivne kombinationer af Python og SDK, herunder Python 3.15 samt SDK'erne 2.5.0 og 1.2.4. Dette er beskrivelser, ikke reelle fortolkere. |
| `foundry_local/probe_results.json` | Probe-resultater brugt som testdoubler. De to fejl er registreret med SDK 2.5.0; de beståede og ikke-cachelagrede former er konstrueret. |

Stierne i oversigterne er pladsholdere, ikke filer i dette repository.
Datoerne i de reelle poster blev aflæst den 2026-12-11 og bliver forældede: opdatér
dem fra kilderne, før du bruger dem som grundlag for en ny beslutning.

## Hvad der ikke blev verificeret

- Den live Foundry Local-probe er ikke blevet kørt mod et reelt SDK. Testene
  afprøver den kun via et falsk SDK (`tests/_fake_sdk.py`).
- Det er ikke verificeret, om initialisering af SDK'et eller visning af dets katalog foretager
  netværksanmodninger. Betragt `--live` som noget, der muligvis bruger netværket.
- Hvordan SDK-kataloget svarer til `Public` kilden, er ikke verificeret. I én
  registreret kørsel viste SDK'et 52 aliaser, mens CLI'en viste 53, uden
  `deepseek-r1-1.5b`. Et livekatalog angiver aliaset som `alias_missing` og en
  CLI-eksport som `no_cpu_variant`. Begge afvises.
- Outputformatet for `az cognitiveservices model list` og for en kommando, der
  viser implementeringer, er ikke verificeret.
- De registrerede fejl bruger SDK 2.5.0, ikke den fastlåste version 2.4.1. Proben
  `lookup_course_topic` er ikke blevet kørt på 2.4.1.
- Det antages, at der er én CPU-variant pr. alias: den første på listen.
- En dato og et klokkeslæt uden tidszoneforskydning fortolkes som UTC.
- Værnetestene er alarmsnubletråde, ikke beviser. De ser på imports og navne og
  kan ikke vise, at ingen kodesti når netværket.
- Testene blev kun kørt på Windows med Python 3.10 til 3.15.2. Python 3.15-
  tilfældet for Foundry Local-forhåndskontrollen kontrolleres med et beskrevet miljø,
  ikke med et SDK på en reel 3.15-fortolker, fordi det fastlåste SDK ikke
  understøtter 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->