# Kør en lille sprogmodel på din egen computer med Foundry Local

Velkommen! Dette valgfrie ekstramateriale viser dig, hvordan du kører en **sprogmodel** (et program, der læser tekst og skriver tekst) helt **på din egen computer**. Den nødvendige fremgangsmåde kræver ingen konto, nøgle eller betaling, og ingen model downloades, før du siger ja.

Du giver modellen to små opgaver. Først sorterer den 20 opdigtede spørgsmål om kursussupport i fem kategorier, og du **bedømmer** dens svar med enkle Python-regler. Derefter besvarer den et spørgsmål ved at spørge en lille skrivebeskyttet opslagfunktion (et **værktøj**) om, hvilken lektion der dækker et emne. En meget lille model begår mange fejl, og det er pointen med denne lektion: Du måler fejlene, læser nogle af dem manuelt og beslutter, hvor meget du kan stole på modellen.

Ingen af de andre lektioner afhænger af denne, så du kan springe den over nu og vende tilbage, når du har lyst.

## Det lærer du

* Hvad Foundry Local er, og hvordan du kører en model med dets Python-SDK
* Sådan ser du oplysningerne om en model (størrelse, licens, enhed) *før* du accepterer at downloade den
* Sådan sender du én chatbesked og læser svaret, tokenantallene og tidsforbruget
* Sådan bedømmer du en model på 20 mærkede spørgsmål, og hvorfor en score skal have sin *nævner* ("6 ud af 20", ikke kun en procentdel)
* Sådan gennemgår du ét forkert svar manuelt og afgør, om det skyldes en model-fejl, en diskutabel mærkning eller et problem med bedømmelsen
* Hvordan en model sikkert kan kalde et værktøj: Kontrollér argumenterne, kør en skrivebeskyttet funktion, og send resultatet tilbage

## Hvad er Foundry Local?

**Foundry Local** er et Microsoft-runtime-miljø til at køre AI-modeller på din egen enhed. Det giver dig et Python- **SDK** (softwareudviklingssæt: en pakke, der lader din kode bruge det), et katalog over modeller, der er klargjort til almindelige computere, samt automatisk udnyttelse af din hardware med CPU'en som reserve. Hver model kan findes i flere *varianter*. En variant er en udgave af en model, der er bygget til én type hardware: processoren (CPU), et grafikkort (GPU) eller en neural processorenhed (NPU). Denne lektion vælger altid CPU-varianten, så alle deltagere får samme type kørsel.

Med SDK'et kører modellen **inde i dit eget Python-program**, så du behøver ikke starte en separat server. Foundry Local har også et kommandolinjeværktøj (stadig i forhåndsvisning) og en valgfri lokal webserver. Denne lektion bruger ingen af delene.

Er det privat? Microsofts dokumentation siger, at prompts og svar behandles på enheden, og at Foundry Local stadig kan bruge netværket til at downloade modeller og komponenter samt til valgfri diagnosticering. Det kræver ikke et Azure-abonnement. Når du kører lokalt, bliver din tekst på computeren, men det gør ikke en model korrekt eller ufarlig, så læs afsnittet om ansvarlig brug, før du bruger en model til noget virkeligt.

Her er nogle ord, som bruges i denne lektion:

| Ord | Betydning her |
|---|---|
| model | den store fil med tal, der omdanner din tekst til et svar |
| alias | det korte navn på en model i kataloget, f.eks. `qwen2.5-0.5b` (den `0.5b` betyder cirka en halv milliard justerbare tal, hvilket er meget lidt sammenlignet med modellerne bag hostede chattjenester) |
| token | et lille stykke tekst, omtrent et kort ord eller en del af et ord |
| facitmærkat | det svar, vi besluttede var korrekt *før* en model så spørgsmålet |
| nævner | det samlede antal, en score beregnes ud fra: I "6 ud af 20" er nævneren 20 |
| værktøj | en almindelig funktion, som modellen må *bede* din kode om at køre |

## Før du går i gang

| Det skal du bruge | Detaljer |
|---|---|
| Python | 3.11 til 3.14, det interval, som den fastlåste SDK-version angiver. Vi afprøvede lektionen med den rigtige model på Python 3.13.14 og enhedstestene på alle versioner i intervallet (se [Hvad vi testede, og hvad vi ikke testede](#what-we-tested-and-what-we-did-not)) |
| Diskplads | cirka 300 MB til Python-pakkerne plus 822 MB til den model, vi testede, når du først har accepteret at downloade den |
| Hukommelse | vores kørsler brugte scriptet højst cirka 1,6 GB |
| Tid | beregn et par minutter. I vores kørsler tog det SDK'et 20 til 36 sekunder at starte, og hele lektionen tog 97 sekunder (vores hurtigste kørsel af scriptet) til 213 sekunder (kørsel af notesbogen) på en travl computer |
| Konto, nøgle eller betaling | intet |
| Testet på | En Windows 11 x64-bærbar med modellen kørende på CPU'en (se Platform Differences) |

Hvis du endnu ikke har konfigureret Python til kurset, skal du begynde med [Sådan kører du koden](../../0-course-setup/how-to-run.md).

## Installation

Åbn en terminal i denne mappe (`lessons/X-Extras/X2-FoundryLocal`) og opret et **virtuelt miljø**. Det er en privat mappe med pakker, så denne lektion ikke ændrer dine andre Python-miljøer.

På Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

På macOS eller Linux (vi testede kun Windows-kommandoerne):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` skal udskrive en version fra 3.11 til 3.14. Hvis du i stedet bruger kursets conda-miljø, skal du køre `python --version` der, fordi dette SDK ikke kan installeres på ældre eller nyere versioner. `pip install -r requirements.txt` installerer derefter SDK'et og dets afhængigheder, hvilket er det eneste installationstrin. Du behøver ikke installere kommandolinjeværktøjet Foundry Local.

Scriptet behøver ikke andet. Hvis du vil køre **notesbogen** fra et nyt virtuelt miljø, skal miljøet også have en notesbogskerne: kør `pip install ipykernel` der (vi kørte notesbogen med `ipykernel` 7.4.0), eller brug kursets conda-miljø, som allerede indeholder den.

### Hvorfor netop denne SDK-version?

`requirements.txt` indeholder én linje: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** fastlåser med vilje én version. Vi valgte den nyeste version, der bestod vores kontroller, ikke den nyeste version, der findes: Den 2026-12-11 var 2.5.0 den nyeste på det pakkeindeks, vi brugte. I en lille værktøjstest, som ikke indgår i denne mappe (ét vejrværktøj og derefter en anden forespørgsel, der sender værktøjets resultat tilbage), brugte 2.4.1 resultatet i sit svar, men 2.5.0 foretog det samme værktøjskald og svarede derefter "I'm sorry, but I can't assist with that request." Vi kørte testen med 2.4.1 og 2.5.0 den 2026-12-11. Tidligere kontroller af 2.2.1, 2.3.0, 2.3.1 og 2.4.0 gav også et korrekt svar, og vi gentog dem ikke. Almindelig chat virkede med 2.5.0. Testen brugte én meget lille model, så vi kan ikke sige, om større modeller også er påvirket, og vi kørte ikke lektionens eget script med 2.5.0. Vi fastlåser versionen til 2.4.1. Hvis du senere vil bruge et nyere SDK, skal du køre enhedstestene og værktøjstrinnet igen, før du stoler på det.
* **`; python_version < "3.15"`** er en *markør*. Den fortæller pip, at denne linje kun skal bruges med Python-versioner ældre end 3.15, fordi SDK'ets egne metadata siger, at det understøtter Python 3.11 til 3.14. Med Python 3.15 udskriver pip `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` og installerer ingenting, hvorefter scriptet stopper med en tydelig besked (se Fejlfinding).
* Pakken hedder **`foundry-local-sdk`**. En pakke med navnet `foundry-local` (uden `-sdk`) er ikke dette SDK, så installér den ikke.

### Kontrollér installationen (Der downloades ingen model)

```powershell
python foundry_local_labeller.py --list
```

Dette starter Foundry Local, viser de modeller, som denne lektion kan bruge, og downloader ingen modeller. Den første opstart tog 20 til 36 sekunder i vores kørsler. Listen er bevidst begrænset: En model skal angive, at dens licens er `apache-2.0` eller `mit`, have en CPU-variant og være en tekstmodel til chat eller kodning.

*Eksempel på kørsel den 2026-12-11, Windows 11 x64-bærbar, Python 3.13.14, SDK 2.4.1 (uddrag: tre linjer fra den faktiske kørsel af `--list` kommandoen, mens de øvrige rækker er udeladt):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Hver række viser aliaset, downloadstørrelsen, om SDK'et fandt modellen i den mappe, det søgte i (`downloaded`), og om kataloget angiver, at modellen understøtter værktøjskald. Det sidste er udgiverens påstand, ikke et bevis, så lektionen afprøver det med en reel rundtur i afsnittet "Lad modellen kalde et værktøj". Vi testede kun `qwen2.5-0.5b`. De øvrige rækker er med, så du kan se, hvad dit eget katalog tilbyder.

Her `downloaded=no` blev udskrevet, selvom modellen allerede var på computeren, fordi vi ikke havde fortalt scriptet, hvor modellerne lå. "Se før du downloader" og afsnittet om fejlfinding forklarer hvorfor.

## Se før du downloader

En model er en stor fil, så en lektion bør aldrig downloade den uden din viden. Denne lektion gør det aldrig. Hvis modellen mangler, viser scriptet først oplysningerne og stopper; den downloader kun modellen, hvis du tilføjer `--consent-download` (i notesbogen, hvis du ændrer `I_CONSENT_TO_DOWNLOAD` til `True`).

| Situation | Hvad sker der |
|---|---|
| Modellen findes allerede på din computer | Der er ikke noget at downloade, og lektionen fortsætter |
| Modellen mangler, og du har ikke accepteret det | Scriptet viser oplysningerne, siger, at intet blev downloadet, og stopper med afslutningskoden 2 |
| Modellen mangler, og du har tilføjet `--consent-download` | Scriptet downloader den, udskriver én linje for hver 10 procent og fortsætter |

Oplysningerne er aliaset, den præcise variant, enheden, downloadstørrelsen, licensen og mappen, hvor filerne ville blive gemt. Her er, hvad vi så på en computer, hvor SDK'ets standardmappe til modeller var tom:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Eksempel på kørsel den 2026-12-11, Windows 11 x64-bærbar, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (faktisk output, afslutningskode 2, intet blev downloadet):*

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

Læs disse oplysninger, før du accepterer det. Kontrollér, at du har diskplads, og at du er indforstået med at bruge forbindelsen. Læs også modellens licens. Den angivne licens er udgiverens påstand, så læs den faktiske licens, før du bygger noget på modellen. Sådan accepterer du:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Vi kørte ikke selve downloadingen, fordi modellen allerede var på den computer, vi brugte, så der er intet faktisk downloadoutput at vise. Beslutningslogikken dækkes af enhedstestene, som bruger en falsk model.

Hvis du allerede har downloadet modeller med kommandolinjeværktøjet Foundry Local, søger SDK'et muligvis i en anden mappe end den, værktøjet brugte. Det gjorde det på vores computer: SDK'et angav `cached: False` indtil vi tilføjede `--cache-dir <folder with your downloaded models>`. Kommandolinjeværktøjets `foundry cache location` viser dets mappe.

## ✍️ Eksempel: [Mærkning af spørgsmål og kald af et værktøj med Foundry Local](X2-FoundryLocal.ipynb)

Åbn [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) notesbogen, og kør cellerne én ad gangen. Vælg kernen (Python-miljøet) hvor du kørte `pip install -r requirements.txt`. Notesbogen forklarer hvert trin undervejs og indeholder output fra én faktisk kørsel, så du kan sammenligne med dine resultater. Ingen model downloades, medmindre du ændrer `I_CONSENT_TO_DOWNLOAD`.

Foretrækker du en terminal? Kør samme lektion som et script fra denne mappe:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Indstilling | Hvad den gør |
|---|---|
| `--alias` | Modelaliaset, der skal bruges. Det er obligatorisk og har ingen standardværdi. `qwen2.5-0.5b` er det alias, vi *testede*, ikke en anbefaling |
| `--list` | Viser de modeller, som denne lektion kan bruge, og stopper derefter |
| `--cache-dir` | Mappen med dine downloadede modeller. Udelad den for at bruge SDK'ets standardmappe |
| `--consent-download` | Accepterer at downloade modellen, hvis den mangler |
| `--system-prompt-file` | Bruger din egen systemprompt fra en tekstfil i stedet for den indbyggede |
| `--limit N` | Bruger kun de første N spørgsmål. Scoren bruger derefter N som nævner |
| `--skip-tool` | Springer værktøjets rundtur over |
| `--results-json` | Skriver de rå svar, tidsmålingerne og resultatet til en JSON-fil |
| `--questions` | Bruger en anden fil med mærkede spørgsmål |

Scriptet afsluttes med 0, når det er færdigt, 1, når noget gik galt, og 2, når det sprang over (for eksempel et alias, der ikke findes i kataloget, eller en model, der ikke er downloadet, og hvor der ikke er givet samtykke).

`qwen2.5-0.5b` er en meget lille model fra en ældre familie. En nyere, lille model klarer sig måske bedre, men vi har ikke testet andre modeller, og hver ny model kræver sin egen beslutning om download og sine egne kontroller.

Resultaterne nedenfor stammer fra vores kørsler af scriptet og notebooken. De er alle ægte, og ingen af dem er redigeret, undtagen hvor en blok er markeret som "uddrag".

> **Eksempelkørsel den 2026-12-11, bærbar computer med Windows 11 x64 (Intel Core Ultra 9 285H, 63 GB hukommelse; modellen kørte på CPU'en; delt med andre programmer og travlt belastet på det tidspunkt), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** Modellen var allerede på denne computer, og vi pegede `--cache-dir` på den. Dine tider vil være anderledes.

## Én chatfuldførelse

En **chatfuldførelse** er ét spørgsmål og ét svar. Scriptet indlæser modellen i hukommelsen (9,2 sekunder i notebook-kørslen) og beder den om at forklare en perceptron i én sætning, med svaret begrænset til 80 tokens, så en langsom computer ikke skal vente på et langt essay.

*Eksempelkørsel den 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (scriptkørsel, uddrag):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Det, du skal lægge mærke til:

* Svaret stopper midt i en sætning. `finish: length` viser, at vores grænse på 80 tokens afsluttede det, ikke modellen. `finish: stop` ville betyde, at modellen selv var færdig.
* Vi bad om *én* sætning og fik flere. Små modeller ignorerer ofte instruktioner om længde.
* Flydende sprog er ikke det samme som korrekthed. "Binær klassifikation" betyder to klasser, men svaret siger "to eller flere grupper". Flydende tekst kan skjule en fejl, og derfor bedømmer resten af lektionen svarene i stedet for at stole på, hvordan de lyder.
* Temperaturen er 0, hvilket betyder, at modellen altid vælger det næste token, der er mest sandsynligt, så det samme spørgsmål bør give det samme svar. Det gør resultaterne *reproducerbare*. Det gør dem ikke korrekte.

## Mærk spørgsmålene, og bedøm svarene

`support_questions.json` indeholder 20 **opdigtede** spørgsmål, som en kursist kunne sende til dette kursus, uden at bruge data fra virkelige kursister. Hvert spørgsmål har en facitlabel. Der er fem labels (`setup`, `notebook`, `concept`, `ethics` og `other`) og fire spørgsmål for hver label. Et program, der altid gættede den *samme* label, ville få 4 ud af 20 rigtige, og det ville tilfældige gæt i gennemsnit også (ét ud af fem). Det er det resultat, modellen skal slå for at vise, at den gør noget nyttigt.

Den **systemprompt** er den instruktion, modellen læser før hvert spørgsmål. Her er den indbyggede prompt:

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

Hvert spørgsmål sendes til modellen som `Question: <the question>` efterfulgt af `Label:`, i en ny chatsession, så et spørgsmål aldrig får adgang til et andet. Hvert svar er begrænset til 16 tokens.

Modeller svarer ikke altid med ét enkelt, rent ord, så bedømmeren er streng og enkel. `normalise_answer` fjerner mellemrum i begge ender, konverterer svaret til små bogstaver og beholder dets **første sammenhængende række bogstaver**. Så `Setup.` og `**Setup**` bliver til `setup`, og `I think this is about ethics` bliver til `i`, hvilket ikke er en label. Et tomt svar eller et svar, der ikke er en af de fem labels, tæller som **ugyldigt**. Det er forkert, og det tæller stadig med i de 20 svar i alt. Du er måske uenig i denne regel. Det er en regel, *vi* har skrevet, og en anden regel ville give et andet resultat.

`score_labels` sammenligner de normaliserede svar med facitlabelerne. Den returnerer antallet af korrekte svar, det samlede antal (nævneren), antallet af ugyldige svar og en **forvekslingstabel**: med én række per facitlabel og én kolonne per svar, så de korrekte svar står på diagonalen. Den udskriver ingen procent, fordi en procent af 20 spørgsmål ser mere præcis ud, end den er.

*Eksempelkørsel den 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (scriptkørsel med den indbyggede prompt, uddrag):*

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

Sådan læser du dette:

* Modellen fik **6 ud af 20** rigtige mod 4 ud af 20 ved altid at gætte én label. To spørgsmål mere er **ikke** bevis på en god klassifikator, og med kun 20 spørgsmål kan et eller to svar ændre resultatet.
* Modellen **svarede aldrig** med `concept` eller `other`. Den svarede `notebook` 8 gange og `ethics` 7 gange, så 15 af de 20 svar brugte kun de to ord.
* 3 af de 20 svar var **ugyldige**: `activation`, `convolutions` og `language` er ord kopieret fra spørgsmålet, ikke labels.
* Svarene er korte (37 genererede tokens for alle 20 svar), men instruktionerne og spørgsmålet sendes igen ved hvert kald. Det er dér, de 2636 prompttokens kommer fra.
* Tidsmålingerne er fra en travl computer, der blev delt med andre. De samme 20 spørgsmål tog 70,21 sekunder i denne scriptkørsel og 84,74 sekunder i notebook-kørslen, som også gav de samme 20 rå svar.

### En ærlig gennemgang af én ændring af prompten

Efter den første kørsel prøvede vi **én** ændring af prompten: Den sidste linje, `Reply with the label only: one lowercase word and nothing else.`, blev til `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Her er alle de kørsler, vi foretog:

| Kørsel (script eller notebook) | Prompt | Korrekte | Ugyldige | Tid for 20 kald |
|---|---|---|---|---|
| Script | Indbygget | 6 ud af 20 | 3 ud af 20 | 70,21 s |
| Notebook | Indbygget | 6 ud af 20 | 3 ud af 20 | 84,74 s |
| Script | Sidste linje ændret | 7 ud af 20 | 4 ud af 20 | 47,83 s |

* Den ændrede linje ændrede **15 af de 20 svar** (kun 5 var stadig ens efter normalisering), men resultatet rykkede med ét spørgsmål (fra 6 til 7 ud af 20) og antallet af ugyldige svar gik fra 3 til 4. En ændring, der flytter resultatet med ét spørgsmål ud af 20, er støj, ikke fremskridt.
* Modellens blinde plet flyttede sig. Med den indbyggede prompt svarede den aldrig `concept` eller `other`. Med den ændrede linje svarede den aldrig `setup` eller `notebook`.
* Vi redigerede prompten *efter* at have læst modellens fejl på de samme 20 spørgsmål, så resultatet 7 ud af 20 er **ikke et retvisende skøn** over, hvordan den ændrede prompt ville klare sig på nye spørgsmål. Spørgsmålene og prompten har også de samme forfattere. Betragt alle disse tal som en klasseøvelse, ikke som en benchmark.

## Gennemgå én fejl manuelt

Et resultat skjuler *hvorfor* et svar var forkert, så scriptet afslutter mærkningen med en liste over hvert spørgsmål, som det ikke bedømte som korrekt (14 ud af 20 i kørslen ovenfor), sammen med det rå svar. Din opgave er selv at læse nogle af dem. Her er én gennemgået trin for trin.

*Eksempelkørsel den 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (scriptkørsel, uddrag: 2 af de 14 poster):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Gennemgang af q17 med forklaring**

1. **Læs spørgsmålet.** Det nævner en bestemt lektionsnotebook og en celle i den. Prompten siger, at `notebook` betyder "et problem eller spørgsmål om at køre en bestemt lektionsnotebook", så facitlabelen følger prompten.
2. **Læs de andre definitioner i prompten.** `setup` er "installation eller konfiguration af software, miljøer, kerner, hardware eller cloudarbejdsområder". Den nævner *kerner*, og en kerne, der bliver ved med at genstarte, mens den indlæser billeder, kan skyldes et hukommelsesproblem, som er et hardwareanliggende. Prompten peger i begge retninger.
3. **Afgiv en vurdering.** Dette er en **diskutabel facitlabel** sammen med overlappende labeldefinitioner. Det er ikke en klar model-fejl: En anden læser kunne med rimelighed vælge `setup`.
4. **Beslut, hvad du vil gøre.** Behold facitlabelen, som den er skrevet. Hvis du ændrer en label efter at have set modellens svar, ville resultatet blive højere af den forkerte grund. Hvis du vil ændre en label eller definition, så gør det *før* en kørsel, og bedøm så alle 20 spørgsmål igen.

**Ikke alle fejl er som denne.** Læs q03, "Hvad er forskellen mellem overfitting og underfitting?", som fik `ethics`. Ingen læsning af det spørgsmål gør `ethics` korrekt, så det er en helt almindelig model-fejl. Når du sorterer fejlene efter type, får du mere at vide end af resultatet alene. Og hvis facitlabelen for q17 var `setup`, ville den første kørsel få 7 ud af 20 i stedet for 6: Én diskutabel label kan flytte resultatet med et helt spørgsmål, hvilket viser, hvor lidt 20 spørgsmål kan fortælle dig.

## Lad modellen kalde et værktøj

Et **værktøj** (også kaldet et *funktionskald*) er en almindelig Python-funktion, som modellen kan bede din kode om at køre. Modellen kører aldrig noget selv: Den skriver navnet på et værktøj og nogle argumenter, og **din kode beslutter** om det skal køres. Værktøjet i denne lektion er `lookup_lesson(topic)`. Det er bevidst lille og sikkert: Det læser kun en tabel, der er skrevet inde i `foundry_local_labeller.py`, åbner ingen filer, bruger ikke netværk og returnerer en lektions titel og sti eller en `error`.

Rundturen har fire trin:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Stol aldrig på argumenter, der kommer fra en model.** De ankommer som tekst, og tekst kan være tom, for lang, af den forkerte type eller slet ikke være JSON. `run_tool_call` kontrollerer værktøjets navn og argumenterne *før* opslaget køres: præcis én nøgle, `topic`, der indeholder en streng på 1 til 60 tegn. Disse kald har vi selv fundet på (de er ikke modeloutput):

*Eksempelkørsel den 2026-12-11, SDK 2.4.1 (notebookkørsel; der indgår ingen model i denne blok):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Nu den rigtige rundtur med modellen. Vi *tvinger* det første trin med `ToolChoice.REQUIRED`, så demonstrationen altid viser et værktøjskald.

*Eksempelkørsel den 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (scriptkørsel):*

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

Det, du skal lægge mærke til:

* **Rundturen virkede.** Modellen skrev `{"topic":"perceptron"}`, vores kode kontrollerede det, udførte opslaget og sendte resultatet tilbage. Fordi vi tvang det første trin, fortæller denne kørsel os ikke, om modellen selv ville have valgt at bruge værktøjet. Det testede vi ikke.
* **Sammenhold den endelige tekst med værktøjets resultat.** Den første sætning stemmer overens med titlen `Perceptron` og mappen `lessons/3-NeuralNetworks/03-Perceptron/` (modellen udelod filnavnet `README.md`). Den anden sætning **kom ikke** fra værktøjet, som kun returnerede en titel og en sti. Modellen tilføjede den, og den siger meget lidt. Et værktøjsresultat kan understøtte en del af et svar uden at understøtte det hele.
* **`True` i den sidste linje er en svag kontrol.** Den siger kun, at svaret nævner lektionsmappen eller stien. Den siger ikke, at alle påstandene i svaret er underbyggede.

## Øvelser

Hver øvelse bruger kun notebooken, scriptet og denne mappe og kræver ingen yderligere download.

1. **Gennemgå én fejl manuelt.** Vælg ét spørgsmål fra din fejlliste, som *ikke er* q17. Skriv spørgsmålet, facitlabelen, det rå svar og din vurdering ned: *modelfejl*, *diskutabel facitlabel*, *bedømmeren er for streng* eller *uklar prompt*. Hvis du vælger "diskutabel facitlabel", så sig, hvilken label du ville give, og hvorfor. En skabelon:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Slå grundlinjen?** Sammenlign modellens resultat med resultatet for "altid at gætte én label" på 4 ud af 20. Er forskellen stor nok til at betyde noget med kun 20 spørgsmål? Hvad skal du finde ud af?
3. **Skift prompten, og kontrollér derefter på en fair måde.** Kopiér systemprompten til din egen tekstfil, ændr formuleringen, og kør scriptet med `--system-prompt-file`. Notér hver formulering, du prøver. Hvis du tilpasser formuleringen, mens du ser på disse 20 spørgsmål, er den nye score ikke længere et fair estimat. Skriv 5 til 10 **nye** spørgsmål med facitlabels *før* du kører dem, og rapportér begge scorer med deres nævnere.
4. **Lær værktøjet et nyt ord.** Værktøjet kender endnu ikke ordet "neuron", så `lookup_lesson("neuron")` returnerer en fejl. I `foundry_local_labeller.py`, tilføj `"neuron"` til nøgleordene for Perceptron-posten i `LESSONS` tabellen, kald `lookup_lesson("neuron")` og kontrollér, at det nu returnerer Perceptron-lektionen. Kør derefter enhedstestene fra denne mappe: `python -m unittest discover -s tests`. De kræver hverken SDK'et eller en model. Til sidst skal du ændre dit nøgleord til `"Neuron"` med stort begyndelsesbogstav og køre testene igen. Hvilken test fejler, og hvorfor fejler opslaget også? (Tip: opslaget konverterer emnet til små bogstaver, før det sammenligner.)

## Ansvarlig brug

* **En model med en halv milliard parametre er ikke en god klassifikator.** Scoren ovenfor er tegn på det. Det er også en score på 20 opdigtede spørgsmål, skrevet af de samme forfattere som prompten, så betragt det som en klasseøvelse og ikke som et benchmark. Brug ikke en model som denne til at træffe beslutninger om virkelige mennesker, herunder beskeder fra virkelige elever.
* **Kontrollér, hvad modellen siger, også efter et værktøjskald.** Den endelige tekst i "Lad modellen kalde et værktøj" indeholder en påstand, som værktøjet aldrig returnerede. Sammenlign et svar med værktøjsresultatet, før du gentager det.
* **Brug opdigtede data eller data, som der er givet samtykke til.** Indsæt ikke beskeder fra virkelige elever, personoplysninger eller noget fortroligt i en model, medmindre du har ret til det og ved, hvor teksten sendes hen. Lokal kørsel holder *modellen* på din computer. Lektionen beder SDK'et om ikke at sende ikke-nødvendige telemetridata, men vi undersøgte ikke netværkstrafikken, så vi kan ikke love, at intet forlader din computer. Download af en model bruger netværket.
* **Giv værktøjer sikkerhedsforanstaltninger.** Validér, hvad modellen sender, eksponér kun det nødvendige, hold værktøjer skrivebeskyttede, medmindre en person godkender det, og log, hvad der blev kørt. `lookup_lesson` læser en fast tabel og intet andet.
* **Kontrollér licensen.** Lektionen accepterer kun modeller, hvis metadata siger `apache-2.0` eller `mit`. Metadata er udgiverens påstand, så læs licensen for enhver model, før du bygger videre på den.
* **Fortæl, hvad du målte.** Rapportér altid en score med dens nævner, modellen, SDK-versionen og prompten, og angiv, om prompten blev ændret, efter at du så fejlene.

## Fejlfinding

Alt nedenfor er normalt, når du prøver noget nyt, og intet af det er en fejl fra din side.

| Det, du ser | Hvorfor det sker | Hvad du skal gøre |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Eller viser pip `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Din Python-version er nyere end det interval, SDK'et understøtter | Opret et nyt virtuelt miljø med Python 3.11 til 3.14, og installér igen |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK'et mangler i det miljø, der kører koden. I en notebook er det kernens miljø, ikke terminalens | Installér kravene i det miljø, og genstart kernen |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Aliaset er stavet forkert, eller dit katalog indeholder det ikke | Kør `--list` og kopiér et alias derfra. Ingen model blev downloadet |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Dette er samtykketrinnet, ikke en fejl | Acceptér med `--consent-download`, eller læs den næste række |
| `cached: False` eller `downloaded=no`, men du har allerede downloadet modellen | SDK'et søgte i en anden mappe end den, modellen ligger i | Tilføj `--cache-dir <folder with your downloaded models>` (i notebooken, indstil `CACHE_DIR`) |
| Du ændrede `CACHE_DIR` i notebooken, men intet ændrede sig | SDK'et kører allerede i denne kerne og beholder sin første indstilling | Genstart kernen, og kør cellerne igen fra toppen |
| Den første opstart er langsom, eller hele kørslen tager minutter | Det tog 20 til 36 sekunder at starte SDK'et i vores kørsler, og en belastet computer er langsommere | Vent, og luk programmer, du ikke har brug for. Scriptet brugte omkring 1,6 GB hukommelse på sit højeste i vores kørsler |
| Et svar stopper midt i en sætning og viser `finish: length` | Tokenbegrænsningen afsluttede det | Hæv `max_output_tokens`, eller acceptér det, sådan som etiketteringstrinnet bevidst gør |
| Dine scorer afviger fra eksemplerne her | En anden SDK-version, modelfiler, hardware eller prompt giver andre svar | Sammenlign tallene *med deres nævnere*, og sammenlign typerne af fejl, ikke den nøjagtige score |
| Efter at du selv opgraderer SDK'et, svarer værktøjstrinnet "I'm sorry, but I can't assist with that request." | Det var, hvad vi så på SDK 2.5.0 i en lille værktøjstest (se "Hvorfor netop denne SDK-version?") | Gå tilbage til den fastlåste version, eller kør værktøjstrinnet og enhedstestene igen, før du stoler på den nye |
| Værktøjstrinnet stopper med en fejl, der nævner `multi-call assistant turn` (scriptet udskriver `FAILED: FoundryLocalException: ...`) | Modellen bad om to værktøjskald i ét svar, men `ask_with_tool` sender kun et resultat tilbage for det første kald, og SDK'et forventer et resultat for hvert kald. Vi så ikke dette i vores tre kørsler af denne lektion (to scriptkørsler og én notebookkørsel) | Spring trinnet over med `--skip-tool`, eller ændr `ask_with_tool` til at besvare hvert kald: ét `ToolResultItem` for hvert kald-id, alt sammen i samme opfølgende anmodning |

## Platformforskelle

Foundry Local understøtter Windows, macOS (Apple Silicon) og Linux ifølge Microsofts dokumentation. **Vi kørte denne lektion på en Windows 11 x64-bærbar computer, hvor modellen kørte på CPU'en.** Den bærbare har også grafikprocessorer (GPU'er) og en neural processorenhed (NPU), og vi brugte dem ikke. Vi kørte den ikke på macOS eller Linux, så vi kan ikke sige, om det fastlåste SDK installeres dér, eller om det samme alias og CPU-variant findes i dit katalog. Kør `--list` for at se, hvad din computer tilbyder. Hvis et alias mangler, stopper scriptet med en tydelig meddelelse og downloader intet.

Lektionen beder om **CPU-varianten** af en model med vilje, så alle elever får samme type kørsel. Et katalog kan også tilbyde GPU- og NPU-varianter. Vi testede dem ikke, og de kan være hurtigere eller opføre sig anderledes. Kommandoerne til at oprette og aktivere et virtuelt miljø er forskellige på Windows og macOS eller Linux (se Installation), og standardmappen for downloadede modeller afhænger af dit system, så tilføj `--cache-dir` hvis scriptet ikke kan finde en model, du allerede har downloadet.

## Hvad vi testede, og hvad vi ikke testede

| Hvad | Hvordan | Status |
|---|---|---|
| Scorer, opslagværktøj, argumentkontroller, normalisering af svar, samtykkebeslutninger | 62 enhedstests med en falsk model, intet SDK og ingen model: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Kørt |
| De samme 62 enhedstests på de øvrige versioner i intervallet | Den samme kommando på Windows 11 x64 med Python 3.11.18, 3.12.16, 3.14.10 og 3.15.2 i miljøer uden SDK'et (testene kræver det ikke) | Kørt |
| Installation af SDK'et på Python 3.14 | I et nyt virtuelt miljø med Python 3.14.10 blev `pip install -r requirements.txt` installeret `foundry-local-sdk` 2.4.1 og `onnxruntime` 1.31.0, og begge kunne importeres. De 62 tests bestod også dér. Ingen model blev indlæst | Kørt (røgtest) |
| Chatfuldførelse, etikettering af 20 spørgsmål og værktøjsrundtur med den virkelige model | Scriptet, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (to kørsler, én med en ændret prompt) | Kørt |
| Notebooken | Kør den én gang fra top til bund i en frisk kerne, med modellen allerede på computeren | Kørt |
| Samtykkeforgrening | Scriptet på en computer, hvor SDK'ets standardmappe ikke indeholdt nogen model | Kørt |
| Spring over-beskeder | Et alias, der ikke findes (Python 3.13.14) og Python 3.15.2 (en pip-tørkørsel og scriptet uden SDK'et) | Kørt |
| Selve downloadingen | | **Ikke kørt** (modellen var allerede på computeren) |
| Scriptet med en virkelig model på Python 3.11, 3.12 og 3.14 samt installation af SDK'et på 3.11 og 3.12 | | **Ikke kørt** |
| macOS-, Linux-, GPU- og NPU-varianter | | **Ikke kørt** |
| Enhver anden model end `qwen2.5-0.5b`; at lade modellen selv vælge værktøjet | | **Ikke kørt** |
| En lille værktøjstest på SDK 2.4.1 og 2.5.0, ikke en del af denne mappe | Ét vejr-værktøj og derefter en anden anmodning, der sender resultatet tilbage: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Kørt |
| SDK 2.5.0 med denne lektions eget script | | **Ikke kørt** (se "Hvorfor netop denne SDK-version?") |

## Hvor går du hen herfra

Hvis du vil prøve en hostet model i stedet, kan du se [Microsoft Foundry-tilføjelsen](../X3-Foundry/README.md). Den løsning kræver et Azure-abonnement og kan koste penge, og denne lektion er ikke afhængig af den. Hvis du vil se, hvordan en lokal model omsætter sætninger til vektorer, kan du prøve [embeddings-tilføjelsen](../X4-Embeddings/README.md).

## Filer i denne mappe

| Fil | Hvad den er |
|---|---|
| `README.md` | Denne lektion |
| `X2-FoundryLocal.ipynb` | Notebooken med outputtet fra én virkelig kørsel gemt i den |
| `foundry_local_labeller.py` | Hjælpekoden og kommandolinjescriptet: scoreren, opslagværktøjet og Foundry Local-adapteren |
| `support_questions.json` | De 20 opdigtede spørgsmål med deres facitlabels |
| `requirements.txt` | Det fastlåste SDK |
| `tests/test_scorer.py` | Offline-enhedstestene |

## Referencer

* [Hvad er Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Kom godt i gang med Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Foundry Local SDK-reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Foundry Local CLI-reference](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (kommandolinjeværktøjet er en forhåndsvisning)
* [Foundry Local på GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->