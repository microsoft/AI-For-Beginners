# Kjør en liten språkmodell på din egen datamaskin med Foundry Local

Velkommen! Dette valgfrie tillegget viser deg hvordan du kjører en **språkmodell** (et program som leser tekst og skriver tekst) helt **på din egen datamaskin**. Den nødvendige fremgangsmåten krever ingen konto, nøkkel eller betaling, og ingen modell lastes ned før du sier ja.

Du gir modellen to små oppgaver. Først sorterer den 20 oppdiktede spørsmål om kursstøtte i fem kategorier, og du **vurderer** svarene med enkle Python-regler. Deretter svarer den på et spørsmål ved å be en liten skrivebeskyttet oppslagsfunksjon finne ut (hvilken **verktøyfunksjon**) som dekker et emne. En svært liten modell gjør mange feil, og det er poenget med denne leksjonen: Du skal måle feilene, lese noen av dem selv og avgjøre hvor mye du kan stole på modellen.

Ingen av de andre leksjonene bygger på denne, så du kan hoppe over den nå og komme tilbake når du vil.

## Dette lærer du

* Hva Foundry Local er, og hvordan du kjører en modell med Python-SDK-en
* Hvordan du ser fakta om en modell (størrelse, lisens, enhet) *før* du godtar å laste den ned
* Hvordan du sender én chatmelding og leser svaret, antall tokener og tidsbruken
* Hvordan du vurderer en modell på 20 merkede spørsmål, og hvorfor en poengsum trenger sin *nevner* («6 av 20», ikke bare en prosentandel)
* Hvordan du går gjennom ett feil svar selv og avgjør om det skyldes en modellfeil, en diskutabel merking eller et problem med vurderingen
* Hvordan en modell kan kalle et verktøy på en trygg måte: kontroller argumentene, kjør en skrivebeskyttet funksjon, send resultatet tilbake

## Hva er Foundry Local?

**Foundry Local** er en Microsoft-kjøretidskomponent for å kjøre KI-modeller på din egen enhet. Den gir deg en Python- **SDK** (programvareutviklingssett: en pakke som lar koden din bruke det), en katalog med modeller som er klargjort for vanlige datamaskiner, og automatisk bruk av maskinvaren din, med CPU-en som reserve. Hver modell kan finnes i flere *varianter*. En variant er én versjon av en modell for én type maskinvare: prosessoren (CPU), et grafikkort (GPU) eller en nevral prosesseringsenhet (NPU). Denne leksjonen ber alltid om CPU-varianten, slik at alle får samme type kjøring.

Med SDK-en kjører modellen **inne i ditt eget Python-program**, slik at du ikke trenger å starte en separat server. Foundry Local har også et kommandolinjeverktøy (som fortsatt er en forhåndsversjon) og en valgfri lokal webserver. Denne leksjonen bruker ingen av dem.

Er det privat? Microsofts dokumentasjon sier at ledetekster og svar behandles på enheten, og at Foundry Local likevel kan bruke nettverket til å laste ned modeller og komponenter og til valgfri diagnostikk. Det krever ikke et Azure-abonnement. Lokal kjøring holder teksten din på datamaskinen, men det gjør ikke modellen korrekt eller ufarlig, så les delen om ansvarlig bruk før du bruker en modell på noe virkelig.

Her er noen ord som brukes i denne leksjonen:

| Ord | Hva det betyr her |
|---|---|
| modell | den store filen med tall som gjør teksten din om til et svar |
| alias | det korte navnet på en modell i katalogen, for eksempel `qwen2.5-0.5b` (betyr `0.5b` omtrent en halv milliard justerbare tall, noe som er svært lite sammenlignet med modellene bak nettbaserte chattetjenester) |
| token | en liten tekstbit, omtrent et kort ord eller en del av et ord |
| fasitmerke | svaret vi bestemte oss for var riktig *før* noen modell hadde sett spørsmålet |
| nevner | totalen poengsummen måles mot: I «6 av 20» er nevneren 20 |
| verktøy | en vanlig funksjon som modellen kan *be* koden din om å kjøre |

## Før du begynner

| Dette trenger du | Detaljer |
|---|---|
| Python | 3.11 til 3.14, området den låste SDK-versjonen angir. Vi kjørte leksjonen med den ekte modellen på Python 3.13.14 og enhetstestene på alle versjonene i området (se [Hva vi testet, og hva vi ikke testet](#what-we-tested-and-what-we-did-not)) |
| Diskplass | omtrent 300 MB for Python-pakkene, pluss 822 MB for modellen vi testet, når du først har godtatt nedlastingen |
| Minne | skriptet brukte omtrent 1,6 GB på det meste i testkjøringene våre |
| Tid | beregn noen minutter. I testene våre brukte SDK-en 20 til 36 sekunder på å starte, og hele leksjonen tok 97 sekunder (den raskeste skriptkjøringen vår) til 213 sekunder (notatbokkjøringen) på en travel datamaskin |
| Konto, nøkkel eller betaling | ingen |
| Testet på | En bærbar Windows 11 x64-datamaskin, med modellen kjørende på CPU-en (se Plattformforskjeller) |

Hvis du ikke har satt opp Python for kurset ennå, begynner du med [Slik kjører du koden](../../0-course-setup/how-to-run.md).

## Installer

Åpne en terminal i denne mappen (`lessons/X-Extras/X2-FoundryLocal`) og opprett et **virtuelt miljø**. Det er en privat mappe for pakker, slik at denne leksjonen ikke endrer de andre Python-miljøene dine.

På Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

På macOS eller Linux (vi testet bare Windows-kommandoene):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` må skrive ut en versjon fra 3.11 til 3.14. Hvis du bruker kursets conda-miljø i stedet, kjører du `python --version` der først, fordi denne SDK-en ikke installeres på eldre eller nyere versjoner. `pip install -r requirements.txt` installerer deretter SDK-en og det den trenger, som er det eneste installasjonstrinnet. Du trenger ikke å installere Foundry Locals kommandolinjeverktøy.

Skriptet trenger ikke noe mer. Hvis du vil kjøre **notatboken** fra et nytt virtuelt miljø, trenger miljøet også en notatbokkjerne: kjør `pip install ipykernel` der (vi kjørte notatboken med `ipykernel` 7.4.0), eller bruk kursets conda-miljø, som allerede inneholder den.

### Hvorfor akkurat denne SDK-versjonen?

`requirements.txt` inneholder én linje: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** låser med hensikt én versjon. Vi valgte den nyeste versjonen som besto kontrollene våre, ikke den nyeste versjonen som finnes: 2026-12-11 var 2.5.0 den nyeste på pakkeregisteret vi brukte. I en liten verktøytest som ikke inngår i denne mappen (ett værverktøy, etterfulgt av en ny forespørsel som sender verktøyresultatet tilbake), brukte 2.4.1 resultatet i svaret sitt, mens 2.5.0 utførte det samme verktøykallet og deretter svarte «Beklager, men jeg kan ikke hjelpe med den forespørselen.» Vi kjørte testen med 2.4.1 og 2.5.0 2026-12-11. Tidligere kontroller av 2.2.1, 2.3.0, 2.3.1 og 2.4.0 ga også riktige svar, og vi gjentok dem ikke. Vanlig chat fungerte med 2.5.0. Testen brukte én svært liten modell, så vi kan ikke si om større modeller påvirkes, og vi kjørte ikke leksjonens eget skript med 2.5.0. Vi låser til 2.4.1. Hvis du senere vil bruke en nyere SDK, kjører du enhetstestene og verktøytrinnet på nytt før du stoler på den.
* **`; python_version < "3.15"`** er en *markør*. Den forteller pip at denne linjen bare skal brukes med Python-versjoner eldre enn 3.15, fordi SDK-ens egne metadata sier at den støtter Python 3.11 til 3.14. Med Python 3.15 skriver pip ut `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` og installerer ingenting, og skriptet stopper deretter med en tydelig melding (se Feilsøking).
* Pakken heter **`foundry-local-sdk`**. En pakke som heter `foundry-local` (uten `-sdk`) er ikke denne SDK-en, så ikke installer den.

### Kontroller installasjonen (Ingen modell lastes ned)

```powershell
python foundry_local_labeller.py --list
```

Dette starter Foundry Local, skriver ut modellene denne leksjonen kan bruke og laster ikke ned noen modell. Den første oppstarten tok 20 til 36 sekunder i testene våre. Listen er med hensikt begrenset: En modell må ha lisensen `apache-2.0` eller `mit`, må ha en CPU-variant og må være en tekstmodell for chat eller koding.

*Eksempel på kjøring 2026-12-11, bærbar Windows 11 x64-datamaskin, Python 3.13.14, SDK 2.4.1 (utdrag: tre linjer fra den faktiske utskriften av `--list` kommandoen, med de øvrige radene utelatt):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Hver rad viser aliaset, nedlastingsstørrelsen, om SDK-en fant modellen i mappen den lette i (`downloaded`), og om katalogen sier at modellen støtter verktøykall. Det siste er utgiverens påstand, ikke et bevis, så leksjonen tester det med en faktisk tur-retur i delen «La modellen kalle et verktøy». Vi testet bare `qwen2.5-0.5b`. De andre radene viser hva katalogen din tilbyr.

Her `downloaded=no` ble skrevet ut selv om modellen allerede var på datamaskinen, fordi vi ikke hadde fortalt skriptet hvor modellene lå. «Se før du laster ned» og Feilsøking forklarer hvorfor.

## Se før du laster ned

En modell er en stor fil, så en leksjon skal aldri laste den ned uten at du vet om det. Denne leksjonen gjør aldri det. Når modellen mangler, skriver skriptet først ut faktaene og stopper, og det laster bare ned hvis du legger til `--consent-download` (i notatboken, hvis du endrer `I_CONSENT_TO_DOWNLOAD` til `True`).

| Situasjon | Hva skjer |
|---|---|
| Modellen finnes allerede på datamaskinen | Ingenting må lastes ned, og leksjonen fortsetter |
| Modellen mangler, og du har ikke godtatt nedlastingen | Skriptet skriver ut faktaene, sier at ingenting ble lastet ned og stopper med avslutningskode 2 |
| Modellen mangler, og du la til `--consent-download` | Skriptet laster den ned, skriver ut én linje for hver 10 prosent og fortsetter |

Faktaene er aliaset, den nøyaktige varianten, enheten, nedlastingsstørrelsen, lisensen og mappen der filene skal lagres. Her er hva vi så på en datamaskin der SDK-ens standardmappe for modeller var tom:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Eksempel på kjøring 2026-12-11, bærbar Windows 11 x64-datamaskin, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (faktisk utskrift, avslutningskode 2, ingenting lastet ned):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Les disse faktaene før du godtar. Kontroller at du har nok diskplass og en nettverkstilkobling du er komfortabel med å bruke, og les modellens lisens. Den oppførte lisensen er utgiverens påstand, så les den faktiske lisensen før du bygger noe basert på modellen. Slik godtar du:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Vi kjørte ikke selve nedlastingen, fordi modellen allerede var på datamaskinen vi brukte, så det finnes ingen faktisk nedlastingsutskrift å vise. Beslutningslogikken dekkes av enhetstestene, som bruker en falsk modell.

Hvis du allerede har lastet ned modeller med Foundry Locals kommandolinjeverktøy, kan SDK-en se i en annen mappe enn den verktøyet brukte. Det gjorde den på datamaskinen vår: SDK-en oppga `cached: False` inntil vi la til `--cache-dir <folder with your downloaded models>`kommandolinjeverktøyets `foundry cache location` viser mappen det bruker.

## ✍️ Eksempel: [Merking av spørsmål og kall av et verktøy med Foundry Local](X2-FoundryLocal.ipynb)

Åpne [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) notatboken og kjør den celle for celle. Velg kjernen (Python-miljøet) som du kjørte `pip install -r requirements.txt`i. Notatboken forklarer hvert trinn underveis, og den inneholder utskriften fra én faktisk kjøring, slik at du kan sammenligne resultatene dine. Ingen modell lastes ned med mindre du endrer `I_CONSENT_TO_DOWNLOAD`.

Foretrekker du en terminal? Kjør den samme leksjonen som et skript fra denne mappen:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Alternativ | Hva det gjør |
|---|---|
| `--alias` | Modellaliaset som skal brukes. Det er obligatorisk og har ingen standardverdi. `qwen2.5-0.5b` er aliaset vi *testet*, ikke en anbefaling |
| `--list` | Viser modellene denne leksjonen kan bruke, og avslutter deretter |
| `--cache-dir` | Mappen som inneholder de nedlastede modellene dine. Utelat den for å bruke SDK-ens standardmappe |
| `--consent-download` | Godtar å laste ned modellen hvis den mangler |
| `--system-prompt-file` | Bruker din egen systemledetekst fra en tekstfil i stedet for den innebygde |
| `--limit N` | Bruker bare de første N spørsmålene. Poengsummen bruker da N som nevner |
| `--skip-tool` | Hopper over tur-retur-kallet til verktøyet |
| `--results-json` | Skriver råsvarene, tidene og poengsummen til en JSON-fil |
| `--questions` | Bruker en annen fil med merkede spørsmål |

Skriptet avsluttes med 0 når det er ferdig, 1 når noe mislykkes og 2 når det hopper over noe (for eksempel et alias som ikke finnes i katalogen, eller en modell som ikke er lastet ned når det ikke er gitt samtykke).

`qwen2.5-0.5b` er en svært liten modell fra en eldre familie. En nyere liten modell kan gjøre det bedre, men vi testet ingen andre modeller, og hver ny modell krever sin egen nedlastingsbeslutning og sine egne kontroller.

Resultatene nedenfor kommer fra kjøringene våre av skriptet og notatboken. Alle er ekte, og ingen er redigert, bortsett fra der en blokk er merket «utdrag».

> **Eksempel på kjøring 2026-12-11, bærbar PC med Windows 11 x64 (Intel Core Ultra 9 285H, 63 GB minne; modellen kjørte på CPU-en; delt med andre programmer og belastet på det tidspunktet), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** Modellen var allerede på denne datamaskinen, og vi pekte `--cache-dir` på den. Tidene dine vil variere.

## Én chatfullføring

En **chatfullføring** er ett spørsmål og ett svar. Skriptet laster modellen inn i minnet (9,2 sekunder i kjøringen av notatboken) og ber den forklare en perceptron i én setning, med svaret begrenset til 80 tokener slik at en treg datamaskin ikke må vente på et langt essay.

*Eksempel på kjøring 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (skriptkjøring, utdrag):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Legg merke til:

* Svaret stopper midt i en setning. `finish: length` viser at grensen på 80 tokener avsluttet svaret, ikke modellen. `finish: stop` ville betydd at modellen avsluttet på egen hånd.
* Vi ba om *én* setning og fikk flere. Små modeller ignorerer ofte instruksjoner om lengde.
* Flytende språk er ikke det samme som korrekthet. «Binær klassifisering» betyr to klasser, men svaret sier «to eller flere grupper». Glatt tekst kan skjule en feil, og derfor poengsetter resten av leksjonen svarene i stedet for å stole på hvordan de leses.
* Temperaturen er 0, noe som betyr at modellen alltid velger det mest sannsynlige neste tokenet, så det samme spørsmålet bør gi det samme svaret. Det gjør resultatene *repeterbare*. Det gjør dem ikke riktige.

## Merk spørsmålene og poengsett svarene

`support_questions.json` inneholder 20 **oppdiktede** spørsmål som en lærende kunne ha sendt til dette kurset, uten data fra ekte lærende. Hvert spørsmål har en fasitkategori. Det finnes fem kategorier (`setup`, `notebook`, `concept`, `ethics` og `other`) og fire spørsmål for hver kategori. Et program som alltid gjettet den *samme* kategorien, ville fått 4 av 20 riktige, og det samme gjelder i gjennomsnitt ved tilfeldig gjetting (én av fem). Det er resultatet modellen må slå for å vise at den gjør noe nyttig.

Systemmeldingen **systemmeldingen** er instruksjonen modellen leser før hvert spørsmål. Her er den innebygde:

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

Hvert spørsmål sendes til modellen som `Question: <the question>` etterfulgt av `Label:`, i en ny chatøkt, slik at hvert spørsmål aldri ser et annet. Hvert svar begrenses til 16 tokener.

Modeller svarer ikke alltid med ett rent ord, så poengberegneren er streng og enkel. `normalise_answer` fjerner mellomrom i begge ender, gjør svaret om til små bokstaver og beholder den **første sammenhengende bokstavrekken**. Dermed blir `Setup.` og `**Setup**` til `setup`, og `I think this is about ethics` blir til `i`, som ikke er en kategori. Et tomt svar eller et svar som ikke er en av de fem kategoriene, regnes som **ugyldig**. Det er feil, og det teller fortsatt med i totalen på 20. Du kan være uenig i denne regelen. Det er en regel *vi* har skrevet, og en annen regel ville gitt en annen poengsum.

`score_labels` sammenligner de normaliserte svarene med fasitkategoriene. Den returnerer antallet riktige, totalen (nevneren), antallet ugyldige svar og en **forvekslingsmatrise**: med én rad per fasitkategori og én kolonne per svar, slik at de riktige svarene ligger på diagonalen. Den skriver ikke ut en prosentandel, fordi en prosentandel av 20 spørsmål ser mer presis ut enn den er.

*Eksempel på kjøring 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (skriptkjøring med den innebygde instruksjonen, utdrag):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

Slik leser du dette:

* Modellen fikk **6 av 20** riktige, mot 4 av 20 ved alltid å gjette én kategori. To spørsmål bedre er **ikke** bevis på en god klassifikator, og med bare 20 spørsmål kan ett eller to svar endre resultatet.
* Modellen **svarte aldri** «or» `concept` eller `other`. Den svarte `notebook` «8» 8 ganger og `ethics` «7» 7 ganger, så 15 av de 20 svarene brukte bare disse to ordene.
* 3 av de 20 svarene var **ugyldige**: `activation`, `convolutions` og `language` er ord hentet fra spørsmålet, ikke kategorier.
* Svarene er korte (37 tokener i fullføringen for alle 20 svarene), men instruksjonene og spørsmålet sendes på nytt for hvert kall. Det er der de 2636 tokene i prompten kommer fra.
* Tidene er målt på en belastet, delt datamaskin. De samme 20 spørsmålene tok 70,21 sekunder i denne skriptkjøringen og 84,74 sekunder i kjøringen av notatboken, som også ga de samme 20 råsvarene.

### En ærlig gjennomgang av én endring i instruksjonen

Etter den første kjøringen prøvde vi **én** endring i instruksjonen: den siste linjen, `Reply with the label only: one lowercase word and nothing else.`, ble til `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Her er alle kjøringene vi utførte:

| Kjøring (skript eller notatbok) | Instruksjon | Riktige | Ugyldige | Tid for 20 kall |
|---|---|---|---|---|
| Skript | Innebygd | 6 av 20 | 3 av 20 | 70,21 s |
| Notatbok | Innebygd | 6 av 20 | 3 av 20 | 84,74 s |
| Skript | Siste linje endret | 7 av 20 | 4 av 20 | 47,83 s |

* Den endrede linjen endret **15 av de 20 svarene** (bare 5 var fortsatt like etter normalisering), men poengsummen endret seg med ett spørsmål (fra 6 til 7 av 20) og antallet ugyldige svar gikk fra 3 til 4. En endring som flytter poengsummen med ett spørsmål av 20, er støy, ikke framgang.
* Modellens blindflekk flyttet seg. Med den innebygde instruksjonen svarte den aldri `concept` «or» `other`. Med den endrede linjen svarte den aldri `setup` «or» `notebook`.
* Vi redigerte instruksjonen *etter* at vi hadde lest modellens feil på de samme 20 spørsmålene, så 7 av 20 er **ikke et rettferdig estimat** på hvordan den endrede instruksjonen ville fungert på nye spørsmål. Spørsmålene og instruksjonen har dessuten samme forfattere. Se på alle disse tallene som en klasseromsøvelse, ikke som en referansemåling.

## Gå gjennom én feil for hånd

En poengsum skjuler *hvorfor* et svar var feil, så skriptet avslutter merkingen med en liste over hvert spørsmål det ikke vurderte som riktig (14 av 20 i kjøringen ovenfor), sammen med råsvaret. Din oppgave er å lese noen av dem selv. Her er ett som gjennomgås trinn for trinn.

*Eksempel på kjøring 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (skriptkjøring, utdrag: 2 av de 14 oppføringene):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Gjennomgått eksempel på q17**

1. **Les spørsmålet.** Det nevner en bestemt leksjonsnotatbok og en celle i den. Instruksjonen sier at `notebook` betyr «et problem eller spørsmål om å kjøre en bestemt leksjonsnotatbok», så fasitkategorien følger instruksjonen.
2. **Les de andre definisjonene i instruksjonen.** `setup` betyr «installering eller konfigurering av programvare, miljøer, kjerner, maskinvare eller skybaserte arbeidsområder». Den nevner *kjerner*, og en kjerne som stadig starter på nytt mens den laster bilder, kan skyldes et minneproblem, som er et maskinvareproblem. Instruksjonen peker i begge retninger.
3. **Trekk en konklusjon.** Dette er en **diskuterbar fasitkategori** sammen med overlappende kategoridefinisjoner. Det er ikke en tydelig modellfeil: En annen leser kunne med god grunn valgt `setup`.
4. **Bestem hva du skal gjøre.** Behold fasitkategorien slik den er skrevet. Å endre en kategori etter å ha sett modellens svar ville økt poengsummen av feil grunn. Hvis du vil endre en kategori eller en definisjon, gjør det *før* en kjøring, og poengsett deretter alle de 20 spørsmålene på nytt.

**Ikke alle feil er som denne.** Les q03: «Hva er forskjellen mellom overtilpasning og undertilpasning?», som fikk `ethics`. Ingen tolkning av det spørsmålet gjør `ethics` riktig, så dette er en ren modellfeil. Å sortere feilene etter type forteller deg mer enn poengsummen alene. Og hvis fasitkategorien for q17 var `setup`, ville den første kjøringen fått 7 av 20 i stedet for 6: Én diskuterbar kategori kan flytte poengsummen med et helt spørsmål, noe som viser hvor lite 20 spørsmål kan fortelle deg.

## La modellen kalle et verktøy

Et **verktøy** (også kalt et *funksjonskall*) er en vanlig Python-funksjon som modellen kan be koden din om å kjøre. Modellen kjører aldri noe selv: Den skriver navnet på et verktøy og noen argumenter, og **koden din bestemmer** om det skal kjøres. Verktøyet i denne leksjonen er `lookup_lesson(topic)`. Det er bevisst lite og trygt: Det leser bare en tabell som er skrevet inn i `foundry_local_labeller.py`, åpner ingen filer, bruker ikke nettverket og returnerer tittelen og banen til en leksjon eller en `error`.

Hele forløpet består av fire trinn:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Stol aldri på argumenter som kommer fra en modell.** De kommer som tekst, og teksten kan være tom, for lang, av feil type eller ikke engang være JSON. `run_tool_call` kontrollerer verktøynavnet og argumentene *før* oppslaget kjøres: nøyaktig én nøkkel, `topic`, som inneholder en streng på 1 til 60 tegn. Disse kallene fant vi på (de er ikke modellens utdata):

*Eksempel på kjøring 2026-12-11, SDK 2.4.1 (kjøring av notatboken; ingen modell er involvert i denne blokken):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Nå kommer det virkelige forløpet med modellen. Vi *tvinger* det første trinnet med `ToolChoice.REQUIRED`, slik at demonstrasjonen alltid viser et verktøykall.

*Eksempel på kjøring 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (skriptkjøring):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

Legg merke til:

* **Hele forløpet fungerte.** Modellen skrev `{"topic":"perceptron"}`, koden vår kontrollerte det, kjørte oppslaget og sendte resultatet tilbake. Siden vi tvang fram det første trinnet, forteller ikke denne kjøringen oss om modellen ville ha valgt å bruke verktøyet på egen hånd. Det testet vi ikke.
* **Sammenlign den endelige teksten med verktøyresultatet.** Den første setningen samsvarer med tittelen `Perceptron` og mappen `lessons/3-NeuralNetworks/03-Perceptron/` (modellen utelot filnavnet `README.md`). Den andre setningen **kom ikke** fra verktøyet, som bare returnerte en tittel og en bane. Modellen la den til, og den sier svært lite. Et verktøyresultat kan underbygge deler av et svar uten å underbygge alt.
* **`True` på den siste linjen er en svak kontroll.** Den sier bare at svaret nevner leksjonsmappen eller banen. Den sier ikke at alle påstandene i svaret er underbygget.

## Oppgaver

Hver oppgave bruker bare notatboken, skriptet og denne mappen, og krever ingen ytterligere nedlasting.

1. **Gå gjennom én feil for hånd.** Velg ett spørsmål fra feillisten din som er *ikke* q17. Skriv ned spørsmålet, fasitkategorien, råsvaret og vurderingen din: *modellfeil*, *diskuterbar fasitkategori*, *for streng poengberegner* eller *uklar instruksjon*. Hvis du velger «diskuterbar fasitkategori», si hvilken kategori du ville gitt, og hvorfor. En mal:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Slå grunnlinjen?** Sammenlign modellens poengsum med poengsummen for «alltid gjett én kategori», som er 4 av 20. Med bare 20 spørsmål, er forskjellen stor nok til å bety noe? Hva måtte du finne ut?
3. **Endre ledeteksten, og test deretter på en rettferdig måte.** Kopier systemledeteksten til din egen tekstfil, endre ordlyden og kjør skriptet med `--system-prompt-file`. Noter hver eneste formulering du prøver. Hvis du justerer formuleringen mens du ser på disse 20 spørsmålene, er den nye poengsummen ikke lenger et rettferdig estimat. Skriv 5 til 10 **nye** spørsmål med fasitetiketter *før* du kjører dem, og oppgi begge poengsummene med nevnerne sine.
4. **Lær verktøyet et nytt ord.** Verktøyet kjenner ikke ordet «neuron» ennå, så det `lookup_lesson("neuron")` returnerer en feil. I `foundry_local_labeller.py`legger du til `"neuron"` i nøkkelordene for Perceptron-oppføringen i `LESSONS` -tabellen, kaller `lookup_lesson("neuron")` og sjekker at den nå returnerer Perceptron-leksjonen. Kjør deretter enhetstestene fra denne mappen: `python -m unittest discover -s tests`. De trenger verken SDK eller modell. Til slutt endrer du nøkkelordet til `"Neuron"` med stor forbokstav og kjører testene på nytt. Hvilken test feiler, og hvorfor feiler også oppslaget? (Hint: Oppslaget gjør emnet om til små bokstaver før det sammenlignes.)

## Ansvarlig bruk

* **En modell med en halv milliard parametere er ikke en god klassifikator.** Poengsummen ovenfor er et bevis på det. Den er dessuten basert på 20 oppdiktede spørsmål, skrevet av de samme forfatterne som ledeteksten, så betrakt den som en klasseromsøvelse, ikke en referanseverdi. Ikke bruk en modell som denne til å avgjøre noe om virkelige mennesker, inkludert meldinger fra virkelige elever.
* **Kontroller hva modellen sier, også etter et verktøykall.** Den endelige teksten i «La modellen kalle et verktøy» inneholder en påstand som verktøyet aldri returnerte. Sammenlign et svar med resultatet fra verktøyet før du gjentar det.
* **Bruk oppdiktede data eller data du har samtykke til å bruke.** Ikke lim inn meldinger fra virkelige elever, personopplysninger eller noe konfidensielt i en modell med mindre du har lov til det og vet hvor teksten sendes. Når du kjører lokalt, forblir *modellen* på datamaskinen din. Leksjonen ber SDK-en om ikke å sende telemetri som ikke er nødvendig, men vi undersøkte ikke nettverkstrafikken, så vi kan ikke love at ingenting forlater datamaskinen din. Nedlasting av en modell bruker nettverket.
* **Sikre verktøyene.** Valider det modellen sender, eksponer bare det som trengs, la verktøyene være skrivebeskyttet med mindre en person godkjenner noe annet, og loggfør hva som ble kjørt. `lookup_lesson` leser en fast tabell og gjør ikke noe annet.
* **Kontroller lisensen.** Leksjonen godtar bare modeller der metadataene sier `apache-2.0` eller `mit`. Metadataene er utgiverens påstand, så les lisensen til enhver modell før du bygger videre på den.
* **Oppgi hva du målte.** Oppgi alltid en poengsum sammen med nevneren, modellen, SDK-versjonen og ledeteksten, og si om ledeteksten ble endret etter at du så feilene.

## Feilsøking

Alt nedenfor er normalt når du prøver noe nytt, og ingenting av det er en feil fra din side.

| Det du ser | Hvorfor det skjer | Hva du bør gjøre |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Eller så skriver pip ut `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Python-versjonen din er nyere enn versjonsområdet SDK-en støtter | Opprett et nytt virtuelt miljø med Python 3.11 til 3.14, og installer på nytt |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK-en mangler i miljøet som kjører koden. I en notatbok er dette kjernemiljøet, ikke terminalmiljøet | Installer kravene i det miljøet, og start kjernen på nytt |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Aliaset er feilstavet, eller katalogen din inneholder det ikke | Kjør `--list` og kopier et alias fra listen. Ingen modell ble lastet ned |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Dette er samtykketrinnet, ikke en feil | Godta med `--consent-download`, eller les neste rad |
| `cached: False` eller `downloaded=no`, men du har allerede lastet ned modellen | SDK-en søkte i en annen mappe enn den modellen ligger i | Legg til `--cache-dir <folder with your downloaded models>` (i notatboken, og angi `CACHE_DIR`) |
| Du endret `CACHE_DIR` i notatboken, men ingenting endret seg | SDK-en kjører allerede i denne kjernen og beholder den første innstillingen | Start kjernen på nytt, og kjør cellene på nytt fra toppen |
| Den første oppstarten er treg, eller hele kjøringen tar flere minutter | Det tok 20 til 36 sekunder å starte SDK-en i kjøringene våre, og en belastet datamaskin bruker lengre tid | Vent, og lukk programmer du ikke trenger. Skriptet brukte omtrent 1,6 GB minne på det meste i kjøringene våre |
| Et svar stopper midt i en setning og viser `finish: length` | Tokenbegrensningen avsluttet svaret | Øk `max_output_tokens`, eller godta det, slik merketrinnet med vilje gjør |
| Poengsummene dine er forskjellige fra eksemplene her | En annen SDK-versjon, modellfiler, maskinvare eller ledetekst gir andre svar | Sammenlign tallene *med nevnerne sine*, og sammenlign typene feil, ikke den nøyaktige poengsummen |
| Etter at du oppgraderer SDK-en selv, svarer verktøytrinnet «I'm sorry, but I can't assist with that request.» | Det var dette vi så med SDK 2.5.0 i en liten verktøytest (se «Hvorfor akkurat denne SDK-versjonen?») | Gå tilbake til den fastlåste versjonen, eller kjør verktøytrinnet og enhetstestene på nytt før du stoler på den nye |
| Verktøytrinnet stopper med en feil som nevner `multi-call assistant turn` (skriver skriptet ut `FAILED: FoundryLocalException: ...`) | Modellen ba om to verktøykall i ett svar, men `ask_with_tool` sender bare tilbake et resultat for det første kallet, og SDK-en forventer et resultat for hvert kall. Vi så ikke dette i de tre kjøringene våre av denne leksjonen (to skriptkjøringer og én notatbokskjøring) | Hopp over trinnet med `--skip-tool`, eller endre `ask_with_tool` slik at hvert kall besvares: ett `ToolResultItem` for hver kall-ID, alle i samme oppfølgingsforespørsel |

## Forskjeller mellom plattformer

Foundry Local støtter Windows, macOS (Apple Silicon) og Linux, ifølge Microsofts dokumentasjon. **Vi kjørte denne leksjonen på en bærbar Windows 11 x64-maskin, med modellen kjørende på CPU-en.** Den bærbare maskinen har også grafikkprosessorer (GPU-er) og en nevral prosesseringsenhet (NPU), og vi brukte dem ikke. Vi kjørte den ikke på macOS eller Linux, så vi kan ikke si om den fastlåste SDK-en installeres der, eller om samme alias og CPU-variant finnes i katalogen din. Kjør `--list` for å se hva datamaskinen din tilbyr. Hvis et alias mangler, stopper skriptet med en tydelig melding og laster ikke ned noe.

Leksjonen ber om **CPU-varianten** av en modell med vilje, slik at alle elever får samme type kjøring. En katalog kan også tilby GPU- og NPU-varianter. Vi testet dem ikke, og de kan være raskere eller oppføre seg annerledes. Kommandoene for å opprette og aktivere et virtuelt miljø er forskjellige på Windows og macOS eller Linux (se Installer), og standardmappen for nedlastede modeller avhenger av systemet ditt, så legg til `--cache-dir` hvis skriptet ikke finner en modell du allerede har lastet ned.

## Hva vi testet, og hva vi ikke testet

| Hva | Hvordan | Status |
|---|---|---|
| Poengberegner, oppslagsverktøy, argumentkontroller, svarnormalisering, samtykkebeslutninger | 62 enhetstester med en modellstubb, uten SDK og modell: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Kjørt |
| De samme 62 enhetstestene på de andre versjonene i området | Samme kommando på Windows 11 x64 med Python 3.11.18, 3.12.16, 3.14.10 og 3.15.2, i miljøer uten SDK-en (testene trenger den ikke) | Kjørt |
| Installering av SDK-en på Python 3.14 | I et nytt virtuelt miljø med Python 3.14.10 `pip install -r requirements.txt` ble installert `foundry-local-sdk` 2.4.1 og `onnxruntime` 1.31.0, og begge ble importert. De 62 testene besto der også. Ingen modell ble lastet inn | Kjørt (rask test) |
| Chatfullføring, merking av 20 spørsmål og verktøykall tur-retur med den ekte modellen | Skriptet, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (to kjøringer, én med endret ledetekst) | Kjørt |
| Notatboken | Kjørt én gang fra start til slutt i en ny kjerne, med modellen allerede på datamaskinen | Kjørt |
| Samtykkegrenen | Skriptet på en datamaskin der SDK-ens standardmappe ikke inneholdt noen modell | Kjørt |
| Hopp over-meldinger | Et alias som ikke finnes (Python 3.13.14) og Python 3.15.2 (en simulert pip-kjøring og skriptet, uten SDK-en) | Kjørt |
| Selve nedlastingen | | **Ikke kjørt** (modellen var allerede på datamaskinen) |
| Skriptet med en ekte modell på Python 3.11, 3.12 og 3.14, og installering av SDK-en på 3.11 og 3.12 | | **Ikke kjørt** |
| macOS, Linux, GPU- og NPU-varianter | | **Ikke kjørt** |
| Andre modeller enn `qwen2.5-0.5b`; å la modellen velge verktøyet selv | | **Ikke kjørt** |
| En liten verktøytest med SDK 2.4.1 og 2.5.0, ikke en del av denne mappen | Ett værverktøy, deretter en ny forespørsel som sender resultatet tilbake: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Kjørt |
| SDK 2.5.0 med leksjonens eget skript | | **Ikke kjørt** (se «Hvorfor akkurat denne SDK-versjonen?») |

## Veien videre

Hvis du vil prøve en driftet modell i stedet, kan du se [Microsoft Foundry-tillegget](../X3-Foundry/README.md). Dette alternativet krever et Azure-abonnement og kan koste penger, og denne leksjonen er ikke avhengig av det. Hvis du vil se hvordan en lokal modell gjør setninger om til vektorer, kan du prøve [embedding-tillegget](../X4-Embeddings/README.md).

## Filer i denne mappen

| Fil | Hva den er |
|---|---|
| `README.md` | Denne leksjonen |
| `X2-FoundryLocal.ipynb` | Notatboken, med resultatet av én ekte kjøring lagret i den |
| `foundry_local_labeller.py` | Hjelpekoden og kommandolinjeskriptet: poengberegneren, oppslagsverktøyet og Foundry Local-adapteren |
| `support_questions.json` | De 20 oppdiktede spørsmålene med fasitetikettene sine |
| `requirements.txt` | Den fastlåste SDK-en |
| `tests/test_scorer.py` | Frakoblede enhetstester |

## Referanser

* [Hva er Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Kom i gang med Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Referanse for Foundry Local SDK](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Referanse for Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (kommandolinjeverktøyet er en forhåndsversjon)
* [Foundry Local på GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->