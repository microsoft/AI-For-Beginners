# Forhåndskontroller av modeller

To små kontroller som hjelper en bidragsyter med å vise, med datert dokumentasjon, at en
modell kan brukes i en leksjon. Kjør én før et eksempel som er avhengig av en modell
flettes inn eller publiseres, og ta vare på resultatet sammen med pull requesten.

| Verktøy | Spørsmål det besvarer | Fil |
|---|---|---|
| Forhåndskontroll av livssyklus | Blir denne skymodellen, med nøyaktig denne versjonen, regionen og distribusjonstypen, fortsatt levert seks kalendermåneder etter kontrolldatoen? | `lifecycle_preflight.py` |
| Forhåndskontroll av Foundry Local | Kan dette Foundry Local-aliaset brukes i en leksjon på en maskin med den fastlåste SDK-en? | `foundry_local_preflight.py` |

Begge verktøyene bruker bare Pythons standardbibliotek. Hvert av dem er et sett med vanlige
funksjoner som tar en referansedato og data, og returnerer en avgjørelse med
begrunnelser, pluss et enkelt kommandolinjegrensesnitt. Forhåndskontrollen av livssyklusen leser to JSON-filer
som du oppgir, og foretar ingen nettverkskall. Forhåndskontrollen av Foundry Local leser
lagrede katalogfiler; bare den valgfrie `--live` sonden bruker den installerte SDK-en.
Ingen av verktøyene laster ned en modell eller starter Foundry Local-tjenesten.

| Avslutningskode | Avgjørelse | Betydning |
|---|---|---|
| 0 | GODKJENT | Alle elementene besto alle reglene. |
| 1 | AVVIST | Minst én regel avviste et element. |
| 2 | IKKE KJØRT | Ingenting ble bekreftet: det manglet data, verktøy eller pålogging. Dette er verken en feil eller en godkjenning. En kommandolinje som ikke kan tolkes, avsluttes også med kode 2. |

Hvert verktøy skriver JSON-resultatet til stdout og en kort oppsummering til stderr. I
PowerShell leser du avslutningskoden fra `$LASTEXITCODE`. `--output PATH` skriver også
JSON-dataene til en UTF-8-fil.

Et godkjent resultat er en datert oppføring, ikke en garanti. Leverandører kan endre en
tidsplan, også ved en nødavvikling. Kjør forhåndskontrollen på nytt
før fletting og før publisering, deretter månedlig, og umiddelbart
etter et livssyklusvarsel. Det finnes med hensikt ingen liste over «trygge» modeller:
dokumentasjonen er avgjørelsen. Forhåndskontrollene sjekker ikke tillatelser, kvoter,
tilkoblinger eller verktøystøtte for en skybasert distribusjon.

## Kjør testene

Fra rotmappen til repositoriet:

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

Testene trenger verken nettverk, Azure-abonnement eller Foundry Local. De bruker
filene i `fixtures/` og testdobler, og feiler hvis en forhåndskontroll åpner en
nettverkstilkobling. De består på Python 3.10, 3.11, 3.12, 3.13, 3.14 og 3.15.2
(kjør bare på Windows, den 2026-12-12). Noen tester skriver kortvarige `scratch-*`
mapper ved siden av testfilene og fjerner dem; slett eventuelle mapper som blir liggende etter en
avbrutt kjøring.

## Forhåndskontroll av livssyklus

### Hva den avgjør

For hvert eksempel som leveres, tar forhåndskontrollen tuppelen med modell, nøyaktig versjon,
plassering, distribusjonstype og oppgraderingspolicy, og kontrollerer den mot en livssyklusoppføring.
Skjulte avhengigheter (en vurderer, en verktøymodell, en agentdefinisjon eller en
ruter) følger de samme reglene, og en avhengighet som ikke består, fører til at eksemplet avvises. Et
distribusjonsnavn eller en miljøvariabel identifiserer ikke en modell: dokumenter
hva det løses til.

Skjæringsdatoen er referansedatoen pluss seks kalendermåneder, begrenset til månedsslutt:
2026-12-11 gir 2027-06-11, og 2026-08-31 gir 2027-02-28. Et eksempel godkjennes
bare når både avviklingsdatoen og pensjoneringsdatoen er
senere enn skjæringsdatoen. En milepæl på skjæringsdatoen avvises. Etter
pensjoneringen returnerer forespørsler til modellen `410 Gone`.

Verktøyet feiler lukket. En avvisning har én av to typer:

| Type | Når | Hva bidragsyteren kan gjøre |
|---|---|---|
| utelukket | Dokumentasjonen viser at modellen ikke passer: forhåndsversjon, eldre versjon, avviklingsfase, avviklet eller pensjonert status, en milepæl innenfor tidsvinduet, eller en oppgraderingspolicy eller distribusjon som kan ende på en annen versjon. | Velg en annen modell. |
| uverifisert | Dokumentasjonen mangler, er utdatert, motstridende eller gjelder en annen region, distribusjonstype eller versjon, eller en dato er bare en nedre grense som ikke er senere enn skjæringsdatoen. | Rett opp dokumentasjonen, eller tilby bare den lokale øvelsen. |

### Nedre grenser og faser

En oppføring kan angi en dato som en nedre grense, det vil si «ikke tidligere enn». En nedre
grense som er senere enn skjæringsdatoen, består; en dato på eller før den er uverifisert fordi
den faktiske datoen ikke er kjent for å være senere. Nedre grenser er bare tillatt når
oppføringen angir `cloud` er `public` og `fine_tuned` er `false`. Hvorvidt en
utgiver følger en unntaksvis livssyklus, er vurdererens avgjørelse, ikke
verktøyets.

Ikke utled en nedre grense utelukkende fra beregninger basert på policyen. Den publiserte
pensjoneringsdatoen for `gpt-5.2` versjon `2025-12-11` er 2027-06-08, tre dager før
versjonsdatoen pluss 18 måneder (2027-06-11), så en dato beregnet ut fra
policyen kan være senere enn den faktiske datoen. Angi bare en nedre grense når et
dokument garanterer den, og oppgi dokumentet i dokumentasjonen.

Bare `GenerallyAvailable` (eller `GA`) består. Models API kan også rapportere
`Stable`, som forhåndskontrollen behandler som uverifisert: bekreft fasen i
pensjoneringsplanen, og dokumenter `GenerallyAvailable` sammen med dokumentasjonen.

### Inndata

To JSON-filer. Testdataene i `fixtures/lifecycle/` viser alle feltene.

Inventaret er et objekt med en `samples` liste (en vanlig liste fungerer også), én
oppføring for hvert eksempel som leveres:

| Felt | Betydning |
|---|---|
| `sample_path` | Notatblokken, skriptet eller leksjonsfilen som bruker modellen. |
| `publisher` | Valgfritt. Modellutgiveren. |
| `model` | Modellnavnet slik leverandøren oppgir det. |
| `version` | Den nøyaktige versjonen som er gjennomgått. `latest`, `default`, `auto` og en tom verdi avvises. |
| `location` | Azure-regionen for distribusjonen. |
| `deployment_type` | Distribusjonens SKU, for eksempel `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` godtas også). En policy som kan flytte distribusjonen til en annen versjon, avvises. |
| `resolved_version` | Valgfritt. Versjonen distribusjonen leverer nå. En verdi som avviker fra `version` avvises som et alias som er flyttet. |
| `dependencies` | Valgfritt. Skjulte avhengigheter, hver med en `role` og de samme tuppelfeltene, for eksempel en vurderingsmodell. |

Livssyklusdataene er et objekt med en `records` liste (en vanlig liste fungerer også)
og `authenticated`:

| Felt | Betydning |
|---|---|
| `model`, `version`, `location`, `deployment_type` | Tuppelen oppføringen beskriver. En oppføring for en annen region eller distribusjonstype er ikke dokumentasjon for denne. |
| `cloud`, `fine_tuned` | Begge kreves for å tillate en nedre grense: `public` og `false`. |
| `stage` | `GenerallyAvailable` eller `GA` består. `Preview` og `Legacy` er utelukket, det samme gjelder `Deprecating`, `Deprecated` og `Retired`. |
| `deprecation_date`, `retirement_date` | En dato, for eksempel `2027-06-08` eller en dato og et klokkeslett. Manglende eller ugyldig verdi er uverifisert. |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` når datoen bare er en nedre grense. |
| `deprecation_evidence`, `retirement_evidence` | Tekst som angir kilden til hver dato. Påkrevd. |
| `sources` | Minst én kilde: en dokumentasjonslenke eller kommandoen som ble kjørt. |
| `checked_utc` | UTC-datoen da dataene ble lest. En kontroll som er mer enn én kalendermåned eldre enn referansedatoen, er utdatert. |
| `authenticated` | Egenerklært: forhåndskontrollen kan ikke bekrefte dette. `false` betyr at dataene ble eksportert uten å logge på; det er ikke dokumentasjon, og kjøringen er IKKE KJØRT. |

### Kjør den

Oppgi `--reference-date` for å få samme resultat hver dag; utelat den
for å bruke dagens dato i UTC.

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

Regresjonsinventaret inneholder `gpt-5.2` versjon `2025-12-11`, `gpt-4o-mini`
versjon `2024-07-18` og en Mistral-modell der avviklingen bare er nevnt i en fotnote i
planen. Alle tre avvises på den datoen:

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

Data som ble eksportert uten å logge på, er ikke dokumentasjon. Kjøringen er IKKE
KJØRT og foretar ingen nettverkskall:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

For å gjennomgå dine egne eksempler kan du peke den samme kommandoen mot dine egne filer:

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

Et tomt inventar, en manglende eller uleselig fil og en livssyklusfil uten
oppføringer gir også IKKE KJØRT, fordi ingenting ble kontrollert.

### Les resultatet

Hvert eksempel får én gjennomgangsoppføring i JSON- `review_records` listen. Lim inn
oppføringen i pull requesten.

| Felt i gjennomgangsoppføringen | JSON-nøkkel |
|---|---|
| Eksempelfilens bane | `sample_path` |
| Modell og versjon | `model`, `version` og `resolved_version` |
| Plassering | `location` og `deployment_type` |
| Fase | `stage` |
| Dokumentasjon for begge milepælene | `deprecation.evidence` og `retirement.evidence`, hver med sin `date` og `basis` (`exact` eller `lower_bound`) |
| Kilder | `sources` |
| Kontrolldato i UTC | `checked_utc` |
| Vurderer | `reviewer` |
| Skjæringsdato | `cutoff` |
| Avgjørelse | `decision`, `rejection_kind` og `reasons` |
| Neste gjennomgang | `next_review`: én måned etter referansedatoen, eller tidligere hvis en milepæl snart kommer innenfor tidsvinduet. Bare et godkjent eksempel har en slik dato. |

Toppnivånøkkelen `network_calls` er alltid `0`. Den er en konstant, ikke en
måling: beskyttelsestestene kontrollerer at ingen av verktøyene importerer en nettverksmodul,
og at en kjøring ikke åpner noen socket.

### Samle inn data skrivebeskyttet

Bruk skrivebeskyttede kilder, og oppgi dem i `sources`:

- Modellens pensjoneringsplan og pensjoneringspolicyen på Microsoft Learn:
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  og
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- Den regionale modellisten (Models - List, API 2024-10-01), som rapporterer
  `lifecycleStatus` og `deprecation.inference`, pensjoneringsdatoen:
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI-spørringen `az cognitiveservices model list --location <region>`
  leser metadata for regionale modeller. Utdataformatet ble ikke verifisert for dette
  verktøyet, så kopier verdiene inn i JSON-filen manuelt, og oppgi kommandoen som
  kilde.

Ifølge tillatelsesreferansen på Learn krever opplisting av modeller
`Microsoft.CognitiveServices/locations/models/read` og opplisting av distribusjoner
krever `Microsoft.CognitiveServices/accounts/deployments/read`. Den innebygde
Reader-rollen har `*/read` på kontrollplanet, så den dekker begge deler. Dette er hentet
fra dokumentasjonen; det ble ikke kjørt mot et abonnement.

Ikke legg nøkler, token, leier- eller abonnements-ID-er eller endepunkter i disse filene.
Testene skanner filene i denne mappen etter GUID-er, Azure-ressursbaner og
vertsnavn for endepunkter, bearer-token, strenglignende nøkler og brukerprofilbaner,
men de kan ikke skanne dine egne filer.

### Valider en delt distribusjon (instruktører)

En delt distribusjon er en distribusjon som en klasse når via en prosjektforbindelse eller
en gateway. Disse trinnene leser bare metadata:

1. Les distribusjonens modellnavn, versjon og utgiver (`properties.model`),
   dens SKU (`sku.name`) og oppgraderingsalternativ (`properties.versionUpgradeOption`).
   referansen Deployments - List (API 2024-10-01) beskriver dem:
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   Azure CLI-kommandoen for å vise distribusjoner ble ikke verifisert her.
2. Skriv én inventaroppføring. `deployment_type` er SKU-navnet. Legg versjonen du gjennomgikk i
   og versjonen distribusjonen bruker nå `version` i
   ; et avvik avvises. Oppgraderingspolicyen må være `resolved_version`og
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` kan flytte distribusjonen til en annen versjon, og
   `OnceCurrentVersionExpired` en distribusjon uten en eksplisitt versjon får en standardversjon som kan endres.
   en distribusjon uten en eksplisitt versjon får en standardversjon som kan endres.
3. List opp de skjulte avhengighetene (graderere, verktøymodeller, agentdefinisjoner,
   rutere) som `dependencies`.
4. Når en prosjekttilkobling eller en gateway ligger foran modellen, kontroller
   begge endepunktene og den faktiske backend-versjonen. En fungerende tilkobling er ikke det samme som modell
   godkjenning.
5. Kjør forhåndskontrollen på nytt etter endringer i versjon, region eller SKU, etter en
   melding fra leverandøren og hver måned.

## Forhåndskontroll for Foundry Local

### Dette kontrolleres

Kontrollene kjøres i denne rekkefølgen. Python og SDK-en kommer fra miljøet,
katalogkontrollene fra to lagrede katalogfiler, og testen fra en livekjøring:

1. Python er 3.11 til 3.14, området for den fastlåste SDK-versjonen.
2. Den installerte `foundry-local-sdk` er nøyaktig den fastlåste versjonen.
3. Aliaset finnes i katalogen. Ingen annen modell settes inn i stedet.
4. Aliaset og CPU-varianten kommer fra `Public` kilden med en
   `apache-2.0` eller `MIT` lisens, og CPU-varianten oppgir en nedlastingsstørrelse. Størrelsen
   vises slik at den som lærer, kan se den før noe lastes ned.
5. En agentleksjon krever at katalogens flagg for verktøykall er true. Et false-flagg
   og et flagg som katalogen ikke rapporterer, gjør begge modellen uegnet.
6. Testen bestås. En modell godkjennes ut fra hva den gjør, ikke ut fra et flagg: En modell
   kan rapportere flagget som true og likevel mislykkes i verktøyutvekslingen. En chatteksjon
   krever et kort svar, og en agentleksjon krever en verktøyutveksling.

Uten `--live` finnes det ingen test, så det beste resultatet er NOT EXECUTED
(`probe_not_run`, eller `sdk_not_installed` når SDK-en mangler). Bare en bestått
test gir ACCEPTED. Et avslag veier alltid tyngre enn en NOT EXECUTED-årsak, og begge
oppgis.

Et manglende alias avvises her. I en leksjon løser du aliaset i kode ved
kjøretid og hopper over det med en tydelig melding; sett aldri inn en annen modell.

### Lagre katalogen

Verktøyet leser katalogen fra to filer som er lagret fra Foundry Local CLI:

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

Første gang CLI-en kjøres, starter den Foundry Local-tjenesten og kan laste ned
kjøringsleverandører. Forhåndskontrollen kjører aldri CLI-en. Windows PowerShell 5.1
skriver UTF-16 når du omdirigerer med `>`; verktøyet leser bare UTF-8 og rapporterer
`catalog_unreadable` i stedet for å gjette.

### Kjør den

En agentleksjon med et alias der katalogflagget er false:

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

Kontrolldatoen er dagens dato i UTC. Denne maskinen har ikke Foundry Local, så
avslaget oppføres ved siden av NOT EXECUTED-årsaken. Et alias som består
alle katalogkontrollene på en maskin uten Foundry Local, får statusen NOT EXECUTED, som
aldri betyr feil og aldri utløser nedlasting:

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python og SDK-en

| Python | Installert SDK | Resultat |
|---|---|---|
| 3.11 til 3.14 | `foundry-local-sdk` 2.4.1 | Fortsett med katalogkontrollene. |
| 3.11 til 3.14 | En hvilken som helst annen versjon | REJECTED, `sdk_outside_pin`. |
| 3.11 til 3.14 | Ingen | NOT EXECUTED, `sdk_not_installed`. |
| 3.15 eller nyere, eller eldre enn 3.11 | Hva som helst | REJECTED, `python_version_unsupported`. |

Fastlås SDK-versjonen i en leksjons requirements-fil slik:

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

Hjulene for 2.4.1 og 2.5.0 erklærer `Requires-Python: <3.15,>=3.11`. Uten
markøren velger pip på Python 3.15 stille og rolig den gamle 1.2.x-serien (1.2.4 ble
funnet) i stedet for at kjøringen feilet. Med markøren feiler pip tydelig. Kjør aldri
`pip install foundry-local`: dette navnet er en urelatert tredjepartsplassholder.
Installer fra organisasjonens godkjente pakkekilde. Forhåndskontrollen er
strengere enn pip sin `==`: en forhåndsutgivelse, etterutgivelse eller lokal versjon som
`2.4.1+cpu` er `sdk_outside_pin`.

Røyktestene som ble registrert da versjonen ble fastlåst, viste at den offisielle værverktøyflyten
svarte riktig med `qwen2.5-0.5b` på SDK 2.2.1, 2.3.0, 2.3.1, 2.4.0
og 2.4.1, mens SDK 2.5.0 avviste den. Kjør live-testen før du endrer den fastlåste
versjonen.

### Live-test

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

Med `--live` og ingen katalogfiler kommer listene over aliaser og varianter fra den
installerte SDK-en. Med begge katalogfilene leverer filene katalogen, og SDK-en
brukes bare til testen. `--cache-dir` peker SDK-en til en modellbuffer.

- Varianten må allerede finnes i den lokale bufferen. En variant som ikke er bufret, blir
  hoppet over (med statusen NOT EXECUTED, `probe_skipped`) og lastes aldri ned.
- En chatteksjon består med et svar på 1 til 40 ord.
- En agentleksjon består en verktøyutveksling med et skrivebeskyttet verktøy,
  `lookup_course_topic`: modellen må kalle verktøyet, bruke riktig navn og
  gyldige argumenter, oppslaget må finne emnet, og det endelige svaret må
  bruke resultatet.
- Feilteksten fra testen avkortes til 500 tegn. Den kan inneholde lokale baner, så
  les den før du deler den.
- Forhåndskontrollen kaller aldri SDK-funksjonene som laster ned en modell eller
  kjøringsleverandører, registrerer en modell eller starter en nettjeneste. En test feiler hvis
  ett av disse navnene forekommer i koden.
- Livebanen er ikke kjørt mot en ekte SDK. Se slutten av denne filen.

### Livssyklus for lokale modeller

Det ble ikke funnet noen livssyklus- eller utfasingpolicy for Foundry Local. Registrer «ingen melding
funnet» sammen med datoen og kildene du kontrollerte i pull requesten, og
kontroller på nytt før publisering og hver måned. Forhåndskontrollen kan ikke gjøre dette
for deg. Den kan bare oppdage at et alias er fjernet fra katalogen (`alias_missing`).

Et `phi-3` alias legger til advarselen `older_family`: foretrekk en nyere familie i nye
eksempler. Dette er en anbefaling om aktualitet, ikke en melding om utfasing, og en advarsel
endrer aldri beslutningen.

## Regler og tilhørende tester

Hver regel, NOT EXECUTED-årsak og advarsel har en test med navnet `test_` samt sin
kode. En kontrolltest i `tests/test_guards.py` feiler når disse tabellene og
koden ikke stemmer overens.

### Livssyklusregler

| Regel | Type | Betydning | Test |
|---|---|---|---|
| `inventory_incomplete` | uverifisert | Eksempelløypen, modellen, plasseringen eller distribusjonstypen mangler. | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | uverifisert | Versjonen er tom, latest, default eller auto, ikke den nøyaktige versjonen som ble gjennomgått. | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | utelukket | Distribusjonen bruker en annen versjon enn den som ble gjennomgått. | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | utelukket | Oppgraderingspolicyen kan flytte distribusjonen til en annen versjon. | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | uverifisert | Ingen oppgraderingspolicy er registrert. | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | uverifisert | Det finnes ingen livssyklusoppføring for modellen og versjonen. | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | uverifisert | Oppføringene gjelder en annen plassering, så ingenting dokumenterer denne plasseringen. | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | uverifisert | Oppføringene gjelder en annen distribusjonstype, så ingenting dokumenterer denne typen. | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | uverifisert | To oppføringer for samme kombinasjon er uenige om stadium eller datoer. | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | utelukket | Stadiet er en forhåndsversjon. | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | utelukket | Stadiet er eldre. | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | utelukket | Stadiet er under utfasing, avviklet eller pensjonert. | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | uverifisert | Stadiet er ikke generelt tilgjengelig og heller ikke et stadium forhåndskontrollen kjenner til (for eksempel Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | uverifisert | Datoen for utfasing mangler eller er ikke en dato. | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | uverifisert | Datoen for pensjonering mangler eller er ikke en dato. | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | utelukket | Utfasing skjer på eller før skjæringsdatoen (uverifisert når datoen er en nedre grense). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | utelukket | Pensjonering skjer på eller før skjæringsdatoen (uverifisert når datoen er en nedre grense). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | uverifisert | En nedre grense er bare gyldig for den offentlige skyen og en modell som ikke er finjustert. | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | uverifisert | En milepæl mangler dokumentasjonstekst som angir hvor datoen kommer fra. | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | uverifisert | Oppføringen angir ingen kilde. | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | uverifisert | Kontrolldatoen i UTC mangler, er ikke en dato eller er senere enn referansedatoen. | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | uverifisert | Kontrollen er mer enn én kalendermåned eldre enn referansedatoen. | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | utelukket, eller uverifisert når avhengigheten er | En skjult avhengighet (graderer, verktøymodell, agentdefinisjon, ruter) bestod ikke de samme reglene. | `LifecycleRuleTests.test_ineligible_dependency` |

### Livssyklus: NOT EXECUTED

| Årsak | Type | Betydning | Test |
|---|---|---|---|
| `no_inventory` | ikke kjørt | Inventaret oppgir ingen levert eksempelressurs, så ingenting ble kontrollert. | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | ikke kjørt | Det finnes ingen livssyklusoppføringer, så ingenting kan dokumenteres. | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | ikke kjørt | Livssyklusdataene ble eksportert uten innlogging; de er ikke dokumentasjon. | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | ikke kjørt | En datafil mangler, er ikke UTF-8 JSON eller har feil format. | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local-regler

| Regel | Type | Betydning | Test |
|---|---|---|---|
| `python_version_unsupported` | avvist | Python-versjonen er utenfor 3.11 til 3.14, området for den fastlåste SDK-versjonen. | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | avvist | Den installerte foundry-local-sdk-versjonen er ikke nøyaktig den fastlåste versjonen. | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | avvist | Aliaset finnes ikke i katalogen. Ingen annen modell settes inn i stedet. | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | avvist | Aliasoppføringen eller CPU-varianten kommer ikke fra Public-kilden. | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | avvist | Lisensen mangler eller er ikke apache-2.0 eller MIT. | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | avvist | Aliaset har ingen CPU-variant. | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | avvist | CPU-varianten oppgir ingen nedlastingsstørrelse. | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | avvist | En agentleksjon krever verktøykall, og katalogflagget er false. | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | avvist | En agentleksjon krever verktøykall, og katalogen har ikke noe flagg. | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | avvist | Kontrollkjøringen ble utført, og modellen besto den ikke, uansett hva flagget sier. | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local: IKKE KJØRT

| Årsak | Type | Betydning | Test |
|---|---|---|---|
| `sdk_not_installed` | ikke kjørt | foundry-local-sdk er ikke installert, så Foundry Local er ikke tilgjengelig her. | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | ikke kjørt | Ingen katalogdata ble oppgitt. Oppgi begge katalogfilene, eller bruk --live. | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | ikke kjørt | En katalogfil mangler, er ikke UTF-8 JSON eller har feil format. | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | ikke kjørt | Ingen live-kontroll ble forespurt. Bruk --live med varianten i hurtigbufferen. | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | ikke kjørt | Varianten finnes ikke i den lokale modellhurtigbufferen. Denne forhåndskontrollen laster aldri ned noe. | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | ikke kjørt | Kunne ikke åpne live-kjøretidsmiljøet. | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local: advarsler

| Advarsel | Type | Betydning | Test |
|---|---|---|---|
| `older_family` | advarsel | phi-3-familien er eldre; nye eksempler bør bruke en nyere familie. | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | advarsel | Kontrollkjøringen ble fullført, men SDK-en kunne ikke lukkes. | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## Andre tilfeller og testene deres

| Tilfelle | Test |
|---|---|
| En dokumentert, kvalifisert kombinasjon med begge milepælene senere blir godkjent | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| En milepæl på skjæringsdatoen blir avvist | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| En nedre grense én dag etter skjæringsdatoen blir godkjent | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| Eksempelet blir avvist hvis en av milepælene ligger innenfor tidsrommet | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| Skjæringsdatoen begrenses til slutten av måneden | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` versjon 2025-12-11 som fases ut 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` versjon 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| En avvikling som bare vises i en fotnote | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| Hver avvisningsfixture utløser sin egen regel | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| En grader som allerede er avviklet, avviser eksempelet | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| En eksport uten autentisering blir IKKE KJØRT | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| Alle livssyklusutfall rapporterer null nettverkskall | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| En chatleksjon godkjennes bare etter en bestått kontrollkjøring | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| En agentleksjon godkjennes bare etter en bestått verktøyutveksling | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| En maskin uten Foundry Local blir IKKE KJØRT, og ingenting åpnes | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| En live-kjøring lar en variant som ikke er hurtigbufret, være i fred | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## Fixturedata

Alle fixturedataene er frakoblede JSON-filer med en `description`. Ingen inneholder en tenant,
et abonnement, et distribusjonsnavn, en nøkkel eller et endepunkt.

| Fixture | Innhold |
|---|---|
| `lifecycle/records.json` | Livssykluser. De `gpt-5.2`, `gpt-4o-mini` og `mistral-document-ai-2512` postene inneholder verdier hentet fra den regionale modellisten og utfasingstidplanen 2026-12-11 (der `gpt-5.2` avviklingsdatoen er en nedre grense). Hver `example-*` post er SYNTETISK. |
| `lifecycle/records_unauthenticated.json` | En eksport som ble forsøkt uten å logge inn. |
| `lifecycle/inventory_eligible.json` | SYNTETISKE eksempler som godkjennes 2026-12-11. |
| `lifecycle/inventory_regression.json` | De tre regresjonseksemplene, som alle avvises 2026-12-11. |
| `lifecycle/inventory_rejections.json` | SYNTETISKE eksempler som hvert utløser én regel. |
| `lifecycle/inventory_empty.json` | Ingen eksempler: IKKE KJØRT. |
| `foundry_local/aliases.json` | Strukturen til `foundry model list -o json`: ni poster kopiert fra en ekte eksport og tre SYNTETISKE `example-*` poster for reglene om kilde, lisens og størrelse. |
| `foundry_local/variants.json` | Strukturen til `foundry model list --variants -o json`, med samme fordeling mellom ekte og SYNTETISKE poster. |
| `foundry_local/environments.json` | Navngitte kombinasjoner av Python og SDK, inkludert Python 3.15 og SDK-ene 2.5.0 og 1.2.4. Dette er beskrivelser, ikke ekte tolker. |
| `foundry_local/probe_results.json` | Resultater fra kontrollkjøringer brukt som testdobler. De to feilene er registrert fra SDK 2.5.0; strukturene for bestått og ikke bufret er konstruert. |

Banene i inventarlistene er plassholdere, ikke filer i dette repositoriet.
Datoene i de ekte postene ble lest 2026-12-11 og vil bli utdaterte: oppdater
dem fra kildene før du stoler på dem når du skal ta en ny beslutning.

## Dette ble ikke verifisert

- Den live-kontrollen med Foundry Local er ikke kjørt mot en ekte SDK. Testene
  tester den bare med en falsk SDK (`tests/_fake_sdk.py`).
- Det er ikke verifisert om initialisering av SDK-en eller opplisting av katalogen medfører
  nettverksforespørsler. Regn med at `--live` kan bruke nettverket.
- Hvordan SDK-katalogen samsvarer med `Public` kilden, er ikke verifisert. I én
  registrerte kjøring oppførte SDK-en 52 aliaser, mens CLI-en oppførte 53, uten
  `deepseek-r1-1.5b`. En live-katalog rapporterer dette aliaset som `alias_missing` og en
  CLI-eksport som `no_cpu_variant`. Begge avviser.
- Utdataformatene til `az cognitiveservices model list` og til en kommando som
  viser distribusjoner, er ikke verifisert.
- De registrerte feilene bruker SDK 2.5.0, ikke den låste versjonen 2.4.1.
  `lookup_course_topic` Kontrollkjøringen er ikke utført på 2.4.1.
- Det antas at det finnes én CPU-variant per alias: den første som listes.
- En dato og et klokkeslett uten tidssoneforskyvning tolkes som UTC.
- Vernetestene er varsellamper, ikke bevis. De undersøker importer og navn, og
  kan ikke vise at ingen kodebane når nettverket.
- Testene ble bare kjørt på Windows, med Python 3.10 til 3.15.2. Python 3.15
  i forhåndskontrollen for Foundry Local er kontrollert med et beskrevet miljø,
  ikke med en SDK på en ekte Python 3.15-tolk, fordi den låste SDK-en ikke
  støtter 3.15.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->