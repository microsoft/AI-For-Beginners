# Kör en liten språkmodell på din egen dator med Foundry Local

Välkommen! Det här frivilliga tillägget visar hur du kör en **språkmodell** (ett program som läser text och skriver text) helt och hållet **på din egen dator**. Den obligatoriska delen kräver inget konto, ingen nyckel och ingen betalning, och ingen modell hämtas förrän du säger ja.

Du ger modellen två små uppgifter. Först sorterar den 20 påhittade frågor om kursstöd i fem etiketter, och du **poängsätter** dess svar med vanliga Python-regler. Sedan besvarar den en fråga genom att anropa en liten skrivskyddad uppslagsfunktion (ett **verktyg**) som talar om vilken lektion som tar upp ett ämne. En mycket liten modell gör många misstag, och det är poängen med den här lektionen: du mäter misstagen, läser några av dem själv och avgör hur mycket du kan lita på modellen.

Ingen av de andra lektionerna är beroende av den här, så du kan hoppa över den nu och återkomma när du vill.

## Det här får du lära dig

* Vad Foundry Local är och hur du kör en modell med dess Python-SDK
* Hur du tar reda på fakta om en modell (storlek, licens, enhet) *innan* du godkänner nedladdningen
* Hur du skickar ett chattmeddelande och läser svaret, tokenantalet och tidsåtgången
* Hur du poängsätter en modell på 20 märkta frågor och varför en poäng behöver sin *nämnare* (”6 av 20”, inte bara en procentsats)
* Hur du granskar ett felaktigt svar själv och avgör om det är ett modellfel, en diskutabel etikett eller ett problem med poängsättningen
* Hur en modell kan anropa ett verktyg på ett säkert sätt: kontrollera argumenten, kör en skrivskyddad funktion och skicka resultatet tillbaka

## Vad är Foundry Local?

**Foundry Local** är en Microsoft-runtime för att köra AI-modeller på din egen enhet. Den tillhandahåller ett Python- **SDK** (programvaruutvecklingspaket: ett paket som låter din kod använda det), en katalog med modeller som är förberedda för vanliga datorer och automatisk användning av din maskinvara, med processorn som reserv. Varje modell kan finnas i flera *varianter*. En variant är en version av en modell som är byggd för en viss typ av maskinvara: processorn (CPU), ett grafikkort (GPU) eller en neuralprocessor (NPU). Den här lektionen begär alltid CPU-varianten, så att alla deltagare får samma typ av körning.

Med SDK:t körs modellen **inuti ditt eget Python-program**, så du behöver inte starta en separat server. Foundry Local har också ett kommandoradsverktyg (som fortfarande är i förhandsversion) och en valfri lokal webbserver. Den här lektionen använder inget av dem.

Är det privat? I Microsofts dokumentation står det att frågor och svar behandlas på enheten och att Foundry Local ändå kan använda nätverket för att hämta modeller och komponenter samt för valfri diagnostik. Det kräver ingen Azure-prenumeration. När du kör lokalt stannar texten på din dator, men det innebär inte att en modell är korrekt eller ofarlig. Läs därför avsnittet Ansvarsfull användning innan du använder en modell för något verkligt.

Några ord som används i den här lektionen:

| Ord | Vad det betyder här |
|---|---|
| modell | den stora filen med tal som omvandlar din text till ett svar |
| alias | det korta namnet på en modell i katalogen, till exempel `qwen2.5-0.5b` (det `0.5b` betyder ungefär en halv miljard justerbara tal, vilket är väldigt lite jämfört med modellerna bakom värdbaserade chattjänster) |
| token | en liten textdel, ungefär ett kort ord eller en del av ett ord |
| facitetikett | svaret som vi bestämde var rätt *innan* någon modell hade sett frågan |
| nämnare | det totala antalet som en poäng räknas av: i ”6 av 20” är nämnaren 20 |
| verktyg | en vanlig funktion som modellen kan *be* din kod att köra |

## Innan du börjar

| Det här behöver du | Detaljer |
|---|---|
| Python | 3.11 till 3.14, det intervall som den låsta SDK-versionen anger. Vi körde lektionen med den riktiga modellen i Python 3.13.14 och enhetstesterna med alla versioner i intervallet (se [Vad vi testade och inte testade](#what-we-tested-and-what-we-did-not)) |
| Diskutrymme | cirka 300 MB för Python-paketen, plus 822 MB för modellen vi testade när du väl har godkänt nedladdningen |
| Minne | skriptet använde som mest cirka 1,6 GB i våra körningar |
| Tid | räkna med några minuter. I våra körningar tog det 20 till 36 sekunder för SDK:t att starta, och hela lektionen tog 97 sekunder (vår snabbaste skriptkörning) till 213 sekunder (körningen av anteckningsboken) på en belastad dator |
| Konto, nyckel eller betalning | inget |
| Testat på | En bärbar Windows 11 x64-dator, med modellen körd på CPU:n (se Plattforms­skillnader) |

Om du inte har konfigurerat Python för kursen än börjar du med [Så här kör du koden](../../0-course-setup/how-to-run.md).

## Installera

Öppna en terminal i den här mappen (`lessons/X-Extras/X2-FoundryLocal`) och skapa en **virtuell miljö**. Det är en privat mapp för paket, så att den här lektionen inte ändrar dina andra Python-miljöer.

I Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

I macOS eller Linux (vi testade endast Windows-kommandona):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` måste skriva ut en version mellan 3.11 och 3.14. Om du i stället använder kursens conda-miljö kör du `python --version` där först, eftersom det här SDK:t inte installeras med äldre eller nyare versioner. `pip install -r requirements.txt` installerar sedan SDK:t och det som behövs, vilket är det enda installationssteget. Du behöver inte installera Foundry Locals kommandoradsverktyg.

Skriptet behöver inget mer. Om du vill köra **anteckningsboken** från en ny virtuell miljö behöver miljön också en notebook-kärna: kör `pip install ipykernel` där (vi körde anteckningsboken med `ipykernel` 7.4.0), eller använd kursens conda-miljö, som redan innehåller den.

### Varför just den här SDK-versionen?

`requirements.txt` innehåller en rad: `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** låser avsiktligt en version. Vi valde den senaste versionen som klarade våra kontroller, inte den senaste versionen som finns: 2026-12-11 var 2.5.0 den senaste på paketindexet vi använde. I ett litet verktygstest som inte ingår i den här mappen (ett väderverktyg och sedan en andra förfrågan som skickar tillbaka verktygsresultatet), använde 2.4.1 resultatet i sitt svar, men 2.5.0 gjorde samma verktygsanrop och svarade sedan ”I'm sorry, but I can't assist with that request.” Vi körde testet med 2.4.1 och 2.5.0 den 2026-12-11. Tidigare kontroller av 2.2.1, 2.3.0, 2.3.1 och 2.4.0 gav också rätt svar, och vi upprepade dem inte. Vanlig chatt fungerade med 2.5.0. Testet använde en mycket liten modell, så vi kan inte säga om större modeller påverkas, och vi körde inte lektionens eget skript med 2.5.0. Vi låser till 2.4.1. Om du senare vill använda ett nyare SDK bör du köra enhetstesterna och verktygssteget igen innan du litar på det.
* **`; python_version < "3.15"`** är en *markör*. Den talar om för pip att bara använda den här raden med Python-versioner äldre än 3.15, eftersom SDK:ts egna metadata anger att det stöder Python 3.11 till 3.14. Med Python 3.15 skriver pip ut `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` och installerar ingenting, och skriptet avbryts sedan med ett tydligt meddelande (se Felsökning).
* Paketet heter **`foundry-local-sdk`**. Ett paket som heter `foundry-local` (utan `-sdk`) är inte det här SDK:t, så installera det inte.

### Kontrollera installationen (Ingen modell laddas ned)

```powershell
python foundry_local_labeller.py --list
```

Det här startar Foundry Local, skriver ut modellerna som den här lektionen kan använda och laddar inte ned någon modell. I våra körningar tog den första starten 20 till 36 sekunder. Listan är avsiktligt begränsad: en modell måste ha en licens som anges som `apache-2.0` eller `mit`, måste ha en CPU-variant och måste vara en textmodell för chatt eller kodning.

*Exempel på körning 2026-12-11, bärbar Windows 11 x64-dator, Python 3.13.14, SDK 2.4.1 (utdrag: tre rader ur den verkliga utskriften av `--list` kommandot, med de övriga raderna utelämnade):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

Varje rad visar aliaset, nedladdningsstorleken, om SDK:t hittade modellen i mappen det sökte i (`downloaded`)och om katalogen anger att modellen stöder verktygsanrop. Det sista är utgivarens påstående, inte ett bevis. Därför testar lektionen det med en verklig rundtur i avsnittet ”Låt modellen anropa ett verktyg”. Vi testade endast `qwen2.5-0.5b`. De andra raderna finns med så att du kan se vad din egen katalog erbjuder.

Här `downloaded=no` skrevs ut trots att modellen redan fanns på datorn, eftersom vi inte hade talat om för skriptet var modellerna fanns. ”Titta innan du laddar ned” och Felsökning förklarar varför.

## Titta innan du laddar ned

En modell är en stor fil, så en lektion ska aldrig ladda ned en modell utan att fråga. Den här lektionen gör aldrig det. Om modellen saknas skriver skriptet först ut fakta och avbryts. Modellen laddas bara ned om du lägger till `--consent-download` (i anteckningsboken, om du ändrar `I_CONSENT_TO_DOWNLOAD` till `True`).

| Situation | Vad händer |
|---|---|
| Modellen finns redan på datorn | Inget behöver laddas ned, och lektionen fortsätter |
| Modellen saknas och du har inte godkänt nedladdningen | Skriptet skriver ut fakta, meddelar att inget laddades ned och avbryts med avslutningskod 2 |
| Modellen saknas och du har lagt till `--consent-download` | Skriptet laddar ned den, skriver ut en rad för varje 10 procent och fortsätter |

Fakta är aliaset, den exakta varianten, enheten, nedladdningsstorleken, licensen och mappen där filerna skulle sparas. Så här såg det ut på en dator där SDK:ts standardmapp för modeller var tom:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*Exempel på körning 2026-12-11, bärbar Windows 11 x64-dator, Python 3.13.14, SDK 2.4.1, alias qwen2.5-0.5b (verklig utskrift, avslutningskod 2, inget nedladdat):*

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

Läs igenom de här uppgifterna innan du godkänner. Kontrollera att du har diskutrymmet och en anslutning som du är beredd att använda, och läs modellens licens. Den angivna licensen är utgivarens påstående, så läs den faktiska licensen innan du bygger något med modellen. Så här godkänner du:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

Vi körde inte själva nedladdningen, eftersom modellen redan fanns på datorn vi använde, så det finns ingen verklig nedladdningsutskrift att visa. Beslutslogiken täcks av enhetstesterna, som använder en låtsasmodell.

Om du redan har laddat ned modeller med Foundry Locals kommandoradsverktyg kan SDK:t söka i en annan mapp än den som verktyget använde. Det gjorde det på vår dator: SDK:t angav `cached: False` tills vi lade till `--cache-dir <folder with your downloaded models>`. Kommandoradsverktygets `foundry cache location` visar dess mapp.

## ✍️ Exempel: [Märk frågor och anropa ett verktyg med Foundry Local](X2-FoundryLocal.ipynb)

Öppna [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) anteckningsboken och kör cellerna en i taget. Välj kärnan (Python-miljön) där du körde `pip install -r requirements.txt`. Anteckningsboken förklarar varje steg medan du arbetar och innehåller utskriften från en verklig körning, så att du kan jämföra dina resultat. Ingen modell laddas ned om du inte ändrar `I_CONSENT_TO_DOWNLOAD`.

Föredrar du en terminal? Kör samma lektion som ett skript från den här mappen:

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| Alternativ | Vad det gör |
|---|---|
| `--alias` | Modellaliaset som ska användas. Det är obligatoriskt och har inget standardvärde. `qwen2.5-0.5b` är aliaset som vi *testade*, inte en rekommendation |
| `--list` | Visar modellerna som den här lektionen kan använda och avslutas sedan |
| `--cache-dir` | Mappen med dina nedladdade modeller. Utelämna den för att använda SDK:ts standardmapp |
| `--consent-download` | Godkänner nedladdning av modellen om den saknas |
| `--system-prompt-file` | Använder din egen systemprompt från en textfil i stället för den inbyggda |
| `--limit N` | Använder endast de första N frågorna. Poängen använder då N som nämnare |
| `--skip-tool` | Hoppar över verktygsrundturen |
| `--results-json` | Skriver råsvaren, tiderna och poängen till en JSON-fil |
| `--questions` | Använder en annan fil med märkta frågor |

Skriptet avslutas med 0 när det är klart, 1 när något gick fel och 2 när det hoppade över något (till exempel ett alias som inte finns i katalogen, eller en modell som inte har laddats ned när inget medgivande har getts).

`qwen2.5-0.5b` är en mycket liten modell från en äldre familj. En nyare liten modell kanske presterar bättre, men vi testade ingen annan modell, och varje ny modell skulle kräva ett eget beslut om nedladdning och egna kontroller.

Utdata nedan kommer från våra körningar av skriptet och notebooken. Allt är äkta och inget har redigerats, förutom där ett block är märkt ”utdrag”.

> **Exempelkörning 2026-12-11, bärbar dator med Windows 11 x64 (Intel Core Ultra 9 285H, 63 GB minne; modellen kördes på processorn; datorn delades med andra program och var upptagen vid tillfället), Python 3.13.14, `foundry-local-sdk` 2.4.1, alias `qwen2.5-0.5b`.** Modellen fanns redan på den här datorn och vi pekade `--cache-dir` på den. Dina tider kommer att skilja sig.

## En chat completion

En **chat completion** är en fråga och ett svar. Skriptet läser in modellen i minnet (9,2 sekunder i notebook-körningen) och ber den förklara en perceptron i en mening, med svaret begränsat till 80 token så att en långsam dator inte behöver vänta på en lång uppsats.

*Exempelkörning 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (skriptkörning, utdrag):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

Att lägga märke till:

* Svaret avbryts mitt i en mening. `finish: length` visar att vår gräns på 80 token avbröt det, inte modellen. `finish: stop` skulle innebära att modellen avslutade på egen hand.
* Vi bad om *en* mening men fick flera. Små modeller ignorerar ofta instruktioner om längd.
* Flytande språk är inte detsamma som korrekt innehåll. ”Binär klassificering” betyder två klasser, men svaret säger ”två eller fler grupper”. Välformulerad text kan dölja ett misstag, och därför poängsätter resten av lektionen svaren i stället för att lita på hur de låter.
* Temperaturen är 0, vilket innebär att modellen alltid väljer den mest sannolika nästa tokenen, så samma fråga bör ge samma svar. Det gör resultaten *reproducerbara*. Det gör dem inte korrekta.

## Märk frågorna och poängsätt svaren

`support_questions.json` innehåller 20 **påhittade** frågor som en kursdeltagare skulle kunna ställa till den här kursen, utan några verkliga kursdeltagares data. Varje fråga har en facit-etikett. Det finns fem etiketter (`setup`, `notebook`, `concept`, `ethics` och `other`) och fyra frågor för varje etikett. Ett program som alltid gissade samma *samma* etikett skulle få 4 av 20 rätt, och det skulle även slumpmässiga gissningar i genomsnitt få (en av fem). Det är resultatet som modellen måste överträffa för att visa att den gör något användbart.

Systemprompten är **systemprompten** instruktionen som modellen läser före varje fråga. Här är den inbyggda prompten:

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

Varje fråga skickas till modellen som `Question: <the question>` följt av `Label:`, i en ny chattsession, så ingen fråga får se någon annan. Varje svar är begränsat till 16 token.

Modeller svarar inte alltid med ett enda rent ord, så poängsättaren är strikt och enkel. `normalise_answer` tar bort blanksteg i början och slutet, gör svaret till gemener och behåller dess **första sammanhängande följd av bokstäver**. Så `Setup.` och `**Setup**` blir `setup`, och `I think this is about ethics` blir `i`, vilket inte är en etikett. Ett tomt svar eller ett svar som inte är någon av de fem etiketterna räknas som **ogiltigt**. Det är fel, och det räknas ändå in i summan på 20. Du kanske inte håller med om den här regeln. Det är en regel *som vi* har skrivit, och en annan regel skulle ge en annan poäng.

`score_labels` jämför de normaliserade svaren med facit-etiketterna. Den returnerar antalet rätt, totalen (nämnaren), antalet ogiltiga svar och en **förväxlingsmatris**: en rad per facit-etikett och en kolumn per svar, så att de korrekta svaren hamnar på diagonalen. Den skriver inte ut någon procentsats, eftersom en procentsats baserad på 20 frågor ser mer exakt ut än den är.

*Exempelkörning 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (skriptkörning med den inbyggda prompten, utdrag):*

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

Så här läser du detta:

* Modellen fick **6 av 20** rätt, jämfört med 4 av 20 om man alltid gissar en etikett. Två frågor fler är **inte** ett tecken på en bra klassificerare, och med bara 20 frågor kan ett eller två svar ändra resultatet.
* Modellen **svarade** aldrig `concept` eller `other`. Den svarade `notebook` 8 gånger och `ethics` 7 gånger, så 15 av de 20 svaren bestod av bara de här två orden.
* 3 av de 20 svaren var **ogiltiga**: `activation`, `convolutions` och `language` är ord som kopierats från frågan, inte etiketter.
* Svaren är korta (37 genererade token för alla 20 svar), men instruktionerna och frågan skickas på nytt vid varje anrop. Det är därifrån de 2636 prompttokenen kommer.
* Tiderna gäller en upptagen, delad dator. De samma 20 frågorna tog 70,21 sekunder i den här skriptkörningen och 84,74 sekunder i notebook-körningen, som också gav samma 20 råsvar.

### En ärlig redogörelse för en promptändring

Efter den första körningen testade vi **en** ändring av prompten: den sista raden, `Reply with the label only: one lowercase word and nothing else.`, blev `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` Här är alla körningar vi gjorde:

| Körning (skript eller notebook) | Prompt | Rätt | Ogiltiga | Tid för 20 anrop |
|---|---|---|---|---|
| Skript | Inbyggd | 6 av 20 | 3 av 20 | 70,21 s |
| Notebook | Inbyggd | 6 av 20 | 3 av 20 | 84,74 s |
| Skript | Ändrad sista rad | 7 av 20 | 4 av 20 | 47,83 s |

* Den ändrade raden förändrade **15 av de 20 svaren** (bara 5 förblev desamma efter normalisering), men poängen ändrades med en fråga (från 6 till 7 av 20) och antalet ogiltiga svar ökade från 3 till 4. En förändring som flyttar poängen med en fråga av 20 är brus, inte framsteg.
* Modellens blinda fläck flyttade sig. Med den inbyggda prompten svarade den aldrig `concept` eller `other`. Med den ändrade raden svarade den aldrig `setup` eller `notebook`.
* Vi redigerade prompten *efter att ha* läst modellens misstag på samma 20 frågor, så resultatet 7 av 20 är **inte en rättvis uppskattning** av hur den ändrade prompten skulle prestera på nya frågor. Frågorna och prompten har också samma upphovspersoner. Se alla de här siffrorna som en klassrumsövning, inte som ett benchmark.

## Granska ett fel för hand

En poäng döljer *varför* ett svar var fel, så skriptet avslutar märkningen med en lista över varje fråga som det inte räknade som rätt (14 av 20 i körningen ovan), med råsvaret. Din uppgift är att själv läsa några av dem. Här följer en granskning steg för steg.

*Exempelkörning 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (skriptkörning, utdrag: 2 av de 14 posterna):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**Genomgång av q17**

1. **Läs frågan.** Den nämner en specifik lektionsnotebook och en cell i den. Prompten säger att `notebook` betyder ”ett problem eller en fråga om att köra en specifik lektionsnotebook”, så facit-etiketten följer prompten.
2. **Läs de andra definitionerna i prompten.** `setup` är ”att installera eller konfigurera programvara, miljöer, kärnor, maskinvara eller molnarbetsytor”. Den nämner *kärnor*, och en kärna som fortsätter att starta om medan den läser in bilder kan tyda på ett minnesproblem, vilket är en fråga om maskinvara. Prompten pekar åt båda hållen.
3. **Dra en slutsats.** Det här är en **diskuterbar facit-etikett** med definitioner av etiketter som överlappar. Det är inte ett tydligt modellfel: en annan läsare skulle rimligen kunna välja `setup`.
4. **Bestäm vad du ska göra.** Behåll facit-etiketten som den är skriven. Att ändra en etikett efter att ha sett modellens svar skulle höja poängen av fel anledning. Om du vill ändra en etikett eller en definition ska du göra det *före* en körning och sedan poängsätta alla 20 frågor igen.

**Alla fel är inte som det här.** Läs q03, ”Vad är skillnaden mellan överanpassning och underanpassning?”, som fick `ethics`. Ingen tolkning av frågan gör `ethics` rätt, så det är ett rent modellfel. Att sortera felen efter typ säger mer än poängen ensam. Och om facit-etiketten för q17 vore `setup`, skulle den första körningen få 7 av 20 i stället för 6: en diskuterbar etikett kan ändra poängen med en hel fråga, vilket visar hur lite 20 frågor kan säga oss.

## Låt modellen anropa ett verktyg

Ett **verktyg** (som också kallas ett *funktionsanrop*) är en vanlig Python-funktion som modellen kan be din kod att köra. Modellen kör aldrig något själv: den skriver namnet på ett verktyg och några argument, och **din kod avgör** om det ska köras. Verktyget i den här lektionen är `lookup_lesson(topic)`. Det är avsiktligt litet och säkert: det läser bara en tabell som är skriven i `foundry_local_labeller.py`, öppnar inga filer, använder inget nätverk och returnerar en lektions titel och sökväg eller ett `error`.

Rundresan har fyra steg:

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**Lita aldrig på argument som kommer från en modell.** De kommer som text, och text kan vara tom, för lång, ha fel typ eller inte ens vara JSON. `run_tool_call` kontrollerar verktygsnamnet och argumenten *innan* uppslagningen körs: exakt en nyckel, `topic`, med en sträng på 1 till 60 tecken. De här anropen hittade vi på själva (de är inte modellutdata):

*Exempelkörning 2026-12-11, SDK 2.4.1 (notebook-körning; ingen modell används i det här blocket):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

Nu gör vi den verkliga rundresan med modellen. Vi *tvingar fram* det första steget med `ToolChoice.REQUIRED`, så att demonstrationen alltid visar ett verktygsanrop.

*Exempelkörning 2026-12-11, SDK 2.4.1, alias `qwen2.5-0.5b` (skriptkörning):*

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

Att lägga märke till:

* **Rundresan fungerade.** Modellen skrev `{"topic":"perceptron"}`, vår kod kontrollerade det, körde uppslagningen och skickade tillbaka resultatet. Eftersom vi tvingade fram det första steget visar den här körningen inte om modellen skulle ha valt att använda verktyget på egen hand. Det testade vi inte.
* **Jämför sluttexten med verktygsresultatet.** Den första meningen stämmer med titeln `Perceptron` och mappen `lessons/3-NeuralNetworks/03-Perceptron/` (modellen utelämnade filnamnet `README.md`). Den andra meningen **kom inte** från verktyget, som bara returnerade en titel och en sökväg. Modellen lade till den, och den säger inte särskilt mycket. Ett verktygsresultat kan stödja en del av ett svar utan att stödja allt.
* **`True` på sista raden är en svag kontroll.** Den säger bara att svaret nämner lektionsmappen eller sökvägen. Den säger inte att alla påståenden i svaret har stöd.

## Övningar

Varje övning använder bara notebooken, skriptet och den här mappen och kräver inga ytterligare nedladdningar.

1. **Granska ett fel för hand.** Välj en fråga från fellistan som *inte är* q17. Skriv ned frågan, facit-etiketten, råsvaret och din bedömning: *modellfel*, *diskuterbar facit-etikett*, *för strikt poängsättare* eller *oklar prompt*. Om du väljer ”diskuterbar facit-etikett”, ange vilken etikett du skulle ge och varför. En mall:

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **Slå baslinjen?** Jämför modellens poäng med resultatet 4 av 20 för att ”alltid gissa en etikett”. Med bara 20 frågor, är skillnaden tillräckligt stor för att betyda något? Vad skulle du behöva ta reda på?
3. **Ändra prompten och kontrollera sedan på ett rättvist sätt.** Kopiera systemprompten till en egen textfil, ändra formuleringen och kör skriptet med `--system-prompt-file`. Anteckna varje formulering du provar. Om du finjusterar formuleringen medan du tittar på de här 20 frågorna är det nya resultatet inte längre en rättvis uppskattning. Skriv 5 till 10 **nya** frågor med facit *innan* du kör dem, och rapportera båda resultaten med sina nämnare.
4. **Lär verktyget ett nytt ord.** Verktyget kan ännu inte ordet "neuron", så `lookup_lesson("neuron")` ger det ett fel. I `foundry_local_labeller.py`, lägg till `"neuron"` bland nyckelorden för posten Perceptron i `LESSONS` tabellen, anropa `lookup_lesson("neuron")` och kontrollera att det nu returnerar lektionen om Perceptron. Kör sedan enhetstesterna från den här mappen: `python -m unittest discover -s tests`. De behöver varken SDK eller modell. Ändra slutligen ditt nyckelord till `"Neuron"` med stor begynnelsebokstav och kör testerna igen. Vilket test misslyckas, och varför misslyckas även sökningen? (Tips: sökningen gör ämnet till gemener innan jämförelsen.)

## Ansvarsfull användning

* **En modell med en halv miljard parametrar är inte en bra klassificerare.** Poängen ovan är ett belägg för det. Det är också ett resultat på 20 påhittade frågor, skrivna av samma författare som prompten, så se det som en klassrumsövning och inte som ett riktmärke. Använd inte en sådan här modell för att fatta beslut om verkliga människor, inklusive meddelanden från verkliga elever.
* **Kontrollera vad modellen säger, även efter ett verktygsanrop.** Den slutliga texten i ”Låt modellen anropa ett verktyg” innehåller ett påstående som verktyget aldrig returnerade. Jämför ett svar med verktygsresultatet innan du upprepar det.
* **Använd påhittade data eller data som du har samtycke till.** Klistra inte in meddelanden från verkliga elever, personuppgifter eller något konfidentiellt i en modell om du inte har rätt att göra det och vet vart texten skickas. Om du kör lokalt stannar *modellen* på din dator. Lektionen instruerar SDK:t att inte skicka icke-nödvändig telemetri, men vi granskade inte nätverkstrafiken, så vi kan inte lova att ingenting lämnar datorn. Nedladdning av en modell använder nätverket.
* **Sätt upp skyddsräcken för verktyg.** Validera det modellen skickar, exponera endast det som behövs, håll verktygen skrivskyddade om inte en person godkänner något, och logga vad som kördes. `lookup_lesson` läser en fast tabell och inget annat.
* **Kontrollera licensen.** Lektionen godtar endast modeller vars metadata anger `apache-2.0` eller `mit`. Metadata är utgivarens påstående, så läs licensen för alla modeller innan du bygger vidare på dem.
* **Berätta vad du mätte.** Rapportera alltid ett resultat tillsammans med dess nämnare, modellen, SDK-versionen och prompten, och ange om prompten ändrades efter att du sett felen.

## Felsökning

Allt nedan är normalt när du provar något nytt, och inget av det är ett misstag från din sida.

| Vad du ser | Varför det händer | Vad du kan göra |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Eller så skriver pip ut `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | Din Python-version är nyare än det intervall som SDK:t stöder | Skapa en ny virtuell miljö med Python 3.11 till 3.14 och installera igen |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK:t saknas i den miljö där koden körs. I en notebook är det kärnans miljö, inte terminalens | Installera kraven i den miljön och starta om kärnan |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Aliaset är felstavat eller finns inte i katalogen | Kör `--list` och kopiera ett alias därifrån. Ingen modell har laddats ned |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Det här är steget för samtycke, inte ett fel | Godkänn med `--consent-download`, eller läs nästa rad |
| `cached: False` eller `downloaded=no`, men du har redan laddat ned modellen | SDK:t sökte i en annan mapp än den där modellen finns | Lägg till `--cache-dir <folder with your downloaded models>` (i notebooken, ange `CACHE_DIR`) |
| Du ändrade `CACHE_DIR` i notebooken, men inget ändrades | SDK:t körs redan i den här kärnan och behåller sin första inställning | Starta om kärnan och kör cellerna igen uppifrån |
| Den första starten är långsam, eller hela körningen tar flera minuter | SDK-starten tog 20 till 36 sekunder i våra körningar, och en upptagen dator är långsammare | Vänta och stäng program du inte behöver. Skriptet använde omkring 1,6 GB minne som mest i våra körningar |
| Ett svar avbryts mitt i en mening och visar `finish: length` | Tokenbegränsningen tog slut | Höj `max_output_tokens`, eller godta det, vilket märkningssteget gör med avsikt |
| Dina resultat skiljer sig från exemplen här | En annan SDK-version, modellfiler, maskinvara eller prompt ger andra svar | Jämför talen *med deras nämnare*, och jämför typerna av misstag, inte det exakta resultatet |
| Efter att du själv uppgraderar SDK:t svarar verktygssteget ”Jag kan tyvärr inte hjälpa till med den begäran.” | Det var vad vi såg med SDK 2.5.0 i ett litet verktygstest (se ”Varför just den här SDK-versionen?”) | Gå tillbaka till den låsta versionen eller kör verktygssteget och enhetstesterna igen innan du litar på den nya |
| Verktygssteget avbryts med ett fel som nämner `multi-call assistant turn` (skriptet skriver ut `FAILED: FoundryLocalException: ...`) | Modellen begärde två verktygsanrop i ett svar, men `ask_with_tool` skickar bara tillbaka ett resultat för det första anropet, och SDK:t vill ha ett resultat för varje anrop. Vi såg inte detta i våra tre körningar av den här lektionen (två skriptkörningar och en notebookkörning) | Hoppa över steget med `--skip-tool`, eller ändra `ask_with_tool` så att varje anrop besvaras: ett `ToolResultItem` för varje anrops-ID, allt i samma uppföljningsbegäran |

## Skillnader mellan plattformar

Enligt Microsofts dokumentation stöder Foundry Local Windows, macOS (med Apple-kisel) och Linux. **Vi körde den här lektionen på en bärbar dator med Windows 11 x64, med modellen körd på processorn.** Den bärbara datorn har även grafikprocessorer (GPU:er) och en neural processor (NPU), och vi använde dem inte. Vi körde den inte på macOS eller Linux, så vi kan inte säga om den låsta SDK-versionen installeras där eller om samma alias och CPU-variant finns i din katalog. Kör `--list` för att se vad din dator erbjuder. Om ett alias saknas avbryts skriptet med ett tydligt meddelande och laddar inte ned något.

Lektionen begär **CPU-varianten** avsiktligt av en modell, så att alla elever får samma typ av körning. En katalog kan också erbjuda GPU- och NPU-varianter. Vi testade dem inte, och de kan vara snabbare eller fungera annorlunda. Kommandona för att skapa och aktivera en virtuell miljö skiljer sig mellan Windows och macOS eller Linux (se Installera), och standardmappen för nedladdade modeller beror på systemet, så lägg till `--cache-dir` om skriptet inte hittar en modell som du redan har laddat ned.

## Vad vi testade och inte testade

| Vad | Hur | Status |
|---|---|---|
| Poängsättare, sökverktyg, argumentkontroller, normalisering av svar, samtyckesbeslut | 62 enhetstester med en fejkmodell, utan SDK och modell: `python -W error -m unittest discover -s tests`, Python 3.13.14 | Utfört |
| Samma 62 enhetstester på övriga versioner i intervallet | Samma kommando på Windows 11 x64 med Python 3.11.18, 3.12.16, 3.14.10 och 3.15.2, i miljöer utan SDK (testerna behöver inte SDK:t) | Utfört |
| Installation av SDK på Python 3.14 | I en ny virtuell miljö med Python 3.14.10, `pip install -r requirements.txt` installerades `foundry-local-sdk` 2.4.1 och `onnxruntime` 1.31.0, och båda kunde importeras. De 62 testerna godkändes även där. Ingen modell laddades. | Utfört (röktest) |
| Chattkomplettering, märkning av 20 frågor och verktygsrundtur med den verkliga modellen | Skriptet, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen2.5-0.5b` (två körningar, en med ändrad prompt) | Utfört |
| Notebooken | Kör igenom uppifrån och ned en gång, i en ny kärna, med modellen redan på datorn | Utfört |
| Samtyckesgrenen | Skriptet på en dator där SDK:ts standardmapp inte innehöll någon modell | Utfört |
| Meddelanden om överhoppning | Ett alias som inte finns (Python 3.13.14) och Python 3.15.2 (en torrkörning av pip och skriptet, utan SDK) | Utfört |
| Själva nedladdningen | | **Inte kört** (modellen fanns redan på datorn) |
| Skriptet med en verklig modell på Python 3.11, 3.12 och 3.14, samt installation av SDK på 3.11 och 3.12 | | **Inte kört** |
| macOS-, Linux-, GPU- och NPU-varianter | | **Inte kört** |
| Någon annan modell än `qwen2.5-0.5b`; att låta modellen själv välja verktyget | | **Inte kört** |
| Ett litet verktygstest på SDK 2.4.1 och 2.5.0, inte del av den här mappen | Ett väderverktyg, följt av en andra begäran som skickar resultatet tillbaka: Windows 11 x64, CPU, Python 3.13.14, `qwen2.5-0.5b` | Utfört |
| SDK 2.5.0 med lektionens eget skript | | **Inte kört** (se ”Varför just den här SDK-versionen?”) |

## Vad du kan göra härnäst

Om du i stället vill prova en hostad modell kan du läsa om [tillägget Microsoft Foundry](../X3-Foundry/README.md). Det kräver en Azure-prenumeration och kan kosta pengar, och den här lektionen är inte beroende av det. Om du vill se hur en lokal modell omvandlar meningar till vektorer kan du prova [tillägget embeddings](../X4-Embeddings/README.md).

## Filer i den här mappen

| Fil | Vad det är |
|---|---|
| `README.md` | Den här lektionen |
| `X2-FoundryLocal.ipynb` | Notebooken, med utdata från en verklig körning sparad i den |
| `foundry_local_labeller.py` | Hjälpkoden och kommandoradsskriptet: poängsättaren, sökverktyget och Foundry Local-adaptern |
| `support_questions.json` | De 20 påhittade frågorna med sina facit |
| `requirements.txt` | Den låsta SDK-versionen |
| `tests/test_scorer.py` | Offline-enhetstesterna |

## Referenser

* [Vad är Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Kom igång med Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Referens för Foundry Local SDK](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Referens för Foundry Local CLI](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (kommandoradsverktyget är i förhandsversion)
* [Foundry Local på GitHub](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->