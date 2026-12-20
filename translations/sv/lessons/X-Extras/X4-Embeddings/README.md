# Jämför inbäddningar med en lokal modell

Välkommen! Det här valfria tillägget hör ihop med [lektion 14, Inbäddningar](../../5-NLP/14-Embeddings/README.md). Det låter dig prova en **inbäddningsmodell** (en modell som omvandlar en mening till en lista med tal) på din egen dator med Foundry Local. Den nödvändiga vägen kräver inget konto, ingen nyckel och ingen betalning, och ingen modell hämtas förrän du säger ja.

Du jämför två sätt att mäta hur lika två meningar är. Det första är en enkel **ordpåse** som bara räknar gemensamma ord. Det andra är en riktig inbäddningsmodell. Båda poängsätts på samma 20 påhittade frågor om kursstöd, så att du själv kan se var och en av dem brister.

Ingen av de andra lektionerna är beroende av den här, så du kan hoppa över den nu och komma tillbaka när du vill.

## Det här får du lära dig

* Hur du omvandlar text till vektorer med en lokal inbäddningsmodell och hur en vektor med 1024 tal ser ut
* Hur du mäter likheten mellan två texter med **cosinuslikhet**
* Hur du bygger en baslinje med ordpåse på några rader Python, så att inbäddningsmodellen har något att jämföras med
* Hur du poängsätter en metod med **närmaste granne, leave-one-out**, och varför en poäng behöver sin *nämnare* (”15 av 20”, inte bara en procentsats)
* Hur du granskar ett felaktigt svar för hand och avgör vem som gjorde misstaget: metoden, etiketten eller dataunderlaget

## Några ord

| Ord | Vad det betyder här |
|---|---|
| inbäddning | en lista med tal som representerar betydelsen av en text och skapas av en modell |
| vektor | valfri lista med tal; här 1024 tal för inbäddningen och 232 ordräkningar för ordpåsen |
| cosinuslikhet | ett tal från -1 till 1 som anger hur mycket två vektorer pekar åt samma håll; högre betyder mer lika |
| ordpåse | att räkna hur ofta varje ord förekommer och ignorera ordningen |
| närmaste granne | det mest lika *andra* objektet |
| leave-one-out | varje fråga jämförs med de andra 19, aldrig med sig själv |
| facitetikett | svaret som vi bestämde var rätt innan någon metod fick se frågan |
| nämnare | det totala antalet som en poäng räknas av: i ”15 av 20” är nämnaren 20 |
| alias | det korta namnet på en modell i Foundry Locals katalog |

## Innan du börjar

| Vad du behöver | Information |
|---|---|
| Python | 3.11 till 3.14, intervallet som den låsta SDK-versionen anger |
| Diskutrymme | cirka 300 MB för Python-paketen, plus 495 MB för att hämta modellen (den använde 511 MB på disken i vår körning) |
| Minne | skriptet använde cirka 1,6 GB som mest i vår körning (1556 MB) |
| Tid | avsätt några minuter. I våra körningar tog det 32 till 53 sekunder att bädda in de 36 meningarna på processorn, och hela skriptet tog 37 till 58 sekunder när modellen redan hade hämtats |
| Konto, nyckel eller betalning | inget |
| Testat på | en bärbar dator med Windows 11 x64, där modellen körs på processorn (se Plattformsskillnader) |

Om du inte redan har konfigurerat Python för kursen kan du börja med [Så kör du koden](../../0-course-setup/how-to-run.md).

## Installera

Öppna en terminal i den här mappen (`lessons/X-Extras/X4-Embeddings`) och skapa en **virtuell miljö**, en privat mapp med paket.

På Windows (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

På macOS eller Linux (vi testade endast Windows-kommandona):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` innehåller en rad: `foundry-local-sdk==2.4.1; python_version < "3.15"`. Den `==` låser avsiktligt fast en version: det är den version vi testade, och [lektion X2](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) förklarar varför en nyare version inte automatiskt är bättre. Vi testade inte det här labbet med SDK 2.5.0. Markören `python_version < "3.15"` hindrar pip från att köras med en Python-version som SDK:n inte stöder, och skriptet avslutas då med ett tydligt meddelande. Paketet är `foundry-local-sdk`; ett paket som heter `foundry-local` är något annat.

## Titta innan du hämtar

En modell är en stor fil, så det här labbet hämtar den aldrig i smyg. Börja med att se vad som finns i din katalog (det här hämtar ingenting):

```powershell
python 01_compare_embeddings.py --list
```

*Exempel på körning 2026-12-12, bärbar dator med Windows 11 x64, Python 3.13.14, SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

Använd den mindre modellen. 8b-modellen är mer än tio gånger större, och vi körde den inte. Det finns avsiktligt inget standardalias: du väljer modellen.

Kör sedan skriptet med aliaset. Om modellen saknas och du inte har godkänt hämtningen skriver det ut informationen, säger att ingenting har hämtats och avslutas med felkod 2:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

Lägg till flaggan för att godkänna. Hämtningen sker en gång:

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### En kommentar om kursens modellkontroll

Kursen har en [förkontroll av modellen](../../../etc/model-preflight/README.md) som kontrollerar en modell innan en lektion använder den. För `qwen3-embedding-0.6b` godkände den kataloginformationen (en CPU-variant, 495 MB, `apache-2.0`, en offentlig källa), men dess aktiva kontroller kan bara testa en chattmodell eller en modell som anropar verktyg. Den kunde inte testa en inbäddningsmodell och hämtar aldrig något. Den aktiva kontrollen för det här labbet är därför själva labbet: skriptet vägrar att använda en modell vars uppgift inte är `embeddings` eller vars licens inte är `apache-2.0` eller `mit`, och vi körde det en gång med den riktiga modellen (se Vad vi testade).

## Steg 1: Gör en förutsägelse först

Öppna `support_questions.json`. Den innehåller 20 påhittade frågor, var och en med en facitetikett: `setup`, `notebook`, `concept`, `ethics` eller `other`. Till exempel har ”Vad är skillnaden mellan överanpassning och underanpassning?” etiketten `concept`.

Innan du kör något, skriv ner en gissning: av 20, hur många frågor kommer att ha en närmaste granne med samma *samma* etikett för ordpåsen respektive inbäddningsmodellen? Kör sedan labbet och jämför.

## Steg 2: Kör det

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

Skriptet gör fem saker, i den här ordningen:

1. skriver ut modellinformationen och kontrollerar den;
2. bäddar in de 20 frågorna och 16 meningarna från `pairs.json` i en begäran och skriver ut formen och tiden;
3. bygger en ordpåsevektor för samma texter (ett ordförråd med 232 ord);
4. hittar för varje fråga dess mest lika *andra* fråga med varje metod och kontrollerar facitetiketterna;
5. skriver ut varje metods poäng, tabellen med paren och frågorna som bör granskas.

Användbara alternativ: `--limit 10` använder bara de första 10 frågorna (poängen räknas då av 10), och `--results-json out.json` sparar poängen och tiderna, men inte vektorerna.

*Exempel på körning (utdrag), bärbar dator med Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

I fyra körningar på samma dator var båda poängen desamma (7 av 20 och 15 av 20); bara tiderna ändrades. Det här är **ett** litet experiment: se Ärliga begränsningar.

## Steg 3: Samma betydelse eller samma ord?

`pairs.json` innehåller 8 påhittade meningspar. Fyra har samma betydelse men få gemensamma ord (`same_meaning`), och fyra har gemensamma ord men inte samma betydelse (`shared_words`). Skriptet skriver ut varje pars cosinuslikhet för båda metoderna:

| Par | Typ | Ordpåse | Inbäddning |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

För de fyra `same_meaning` paren gav inbäddningen ett högre värde än ordpåsen varje gång. För p05 och p06 gav ordpåsen ett högre värde, trots att betydelserna skiljer sig åt. Granska p07 och p08 noga: inbäddningen gav p07 värdet 0.964, vilket är högt för ett par som vi märkt som *inte* ha samma betydelse. Det resultatet är värt att granska, inte dölja: öppna `pairs.json` och avgör om det är paret, vår etikett eller modellen som brister. Tänk också på att cosinusvärden från olika modeller har olika skalor, så 0.6 från en modell betyder inte samma sak som 0.6 från en annan.

## Steg 4: Granska ett fel för hand

I vår körning hade inbäddningsmetoden 5 fel: q03↔q04, q06, q08 och q10. Till exempel hade q03 (”Vad är skillnaden mellan överanpassning och underanpassning?”, facit `concept`) q04 (”Hur kan en träningsmängd som underrepresenterar vissa grupper leda till orättvisa resultat?”, facit `ethics`) som närmaste granne, med cosinusvärdet 0.581, och q04 pekade tillbaka på q03. Båda är frågor om hur en modell lär sig av data, så en läsare kan ifrågasätta etiketterna.

Välj ett eget fel och ställ tre frågor: är *modellen* fel, går *etiketten* att diskutera, eller är *dataunderlaget* för litet för att metoden ska hitta en bättre granne? Skriv en mening om varje fråga. Bara det första är ett modellfel.

## Så läser du resultatet

* **En poäng är ett antal med en nämnare.** ”15 av 20” betyder att 15 av de 20 frågorna hade en närmaste granne med samma etikett.
* **Varje `ERR` rad** visar frågan, dess närmaste granne och cosinusvärdet. Kontrollera grannens facitetikett.
* **Skriptet avslutas avsiktligt med en varning:** det är en körning på en liten mängd data och den visar inte vilken metod som är bättre.

## Övningar

1. **Ändra ordförrådet.** I `embedding_tools.py`hittar du `tokenize` och ändrar det så att orden `the`, `a`, `is`, `how` och `i`tas bort. Kör offline-testerna och sedan labbet. Ändrades ordpåsens poäng? Ange den tillsammans med nämnaren.
2. **Skriv ett nytt par.** Lägg till ett nionde par i `pairs.json` som du tror att ordpåsen kommer att klassificera fel och inbäddningen rätt. Kör labbet. Stämde din förutsägelse?
3. **Ändra etiketten.** Kopiera `support_questions.json` till en ny fil, ändra en facitetikett som du tycker går att diskutera och kör med `--questions your-file.json`. Hur förändrades poängen, och vad säger det om en poäng baserad på 20 objekt?
4. **Använd `--limit`.** Kör med `--limit 10`. Varför går det inte att jämföra en poäng av 10 med en poäng av 20?
5. **Prova den andra modellen.** Om du har 5773 MB ledigt diskutrymme kan du köra `--list` och därefter aliaset för 8b med `--consent-download`. Jämför *typerna* av misstag. Jämför aldrig en vektor från en modell med en vektor från en annan.

## Ärliga begränsningar

* **20 frågor är alldeles för få för ett jämförande test.** Ett svar mer eller mindre ändrar poängen med 5 procentenheter. Samma personer skrev frågorna och etiketterna.
* **En enda körning bevisar ingenting om vilken metod som är bättre.** Resultatet gäller den här modellen, det här dataunderlaget och den här datorn.
* **Ordpåsen här är den enklast möjliga baslinjen.** En bättre baslinje (till exempel en som viktar ovanliga ord) skulle kunna prestera bättre, och vi testade ingen sådan.
* **Vektorer från olika modeller går inte att jämföra** med varandra, eftersom talen betyder olika saker.
* **Endast påhittade data.** Klistra inte in riktiga meddelanden från elever eller något konfidentiellt i en modell om du inte har rätt att göra det. Prompterna stannar på din dator, eftersom skriptet inte använder något nätverksanrop för att bädda in text. Nedladdning av modellen använder nätverket, och SDK:t kan fortfarande kontakta nätverket för sina egna komponenter. Vi granskade inte nätverkstrafiken.
* **Kontrollera licensen.** Labben accepterar endast modeller vars metadata anger `apache-2.0` eller `mit`. Metadata är utgivarens påstående.

## Kostnad och säkerhet

| Post | Vad du kan förvänta dig |
|---|---|
| Kostnad | ingen. Inget konto, ingen nyckel, ingen värdtjänst |
| Nedladdning | en gång, cirka 495 MB för `qwen3-embedding-0.6b` (cirka 511 MB på disken i vår körning) |
| Minne | cirka 1,6 GB som mest i vår körning |
| CPU-tid | 32 till 53 sekunder för att bädda in 36 meningar i våra fyra körningar |
| Var modellen lagras | i en cachemapp med labbens namn: `.ai-for-beginners-x4` i din användarmapp, när du inte anger `--cache-dir` |
| Så här tar du bort den | stäng alla program som använder den och ta sedan bort mappen. I Windows (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`. På macOS eller Linux: `rm -rf ~/.ai-for-beginners-x4`. Kontrollera sökvägen först, eftersom borttagningen inte kan ångras |

## Felsökning

| Vad du ser | Varför det händer | Vad du ska göra |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` Eller så skriver pip ut `Ignoring foundry-local-sdk: markers ...` | Din Python-version är nyare än den version som SDK:t stöder | Skapa en virtuell miljö med Python 3.11 till 3.14 och installera igen |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | SDK:t saknas i miljön som kör skriptet | Installera kraven i den miljön |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | Aliaset är felstavat eller finns inte i din katalog | Kör `--list` och kopiera ett alias därifrån. Ingenting laddades ned |
| `This model is not downloaded yet ... Nothing has been downloaded.` | Det här är samtyckessteget, inte ett fel | Godkänn med `--consent-download` |
| `cached: False` trots att du redan har laddat ned modellen | SDK:t letade i en annan mapp | Lägg till `--cache-dir <folder with your downloaded models>` |
| Körningen tar en minut eller mer | Det går långsamt att bädda in på en CPU, och en upptagen dator är ännu långsammare | Vänta och stäng program du inte behöver |
| Dina poäng skiljer sig från exemplen | En annan SDK-version, modellfiler eller maskinvara | Jämför siffrorna *med deras nämnare* och typerna av misstag |

## Skillnader mellan plattformar

Foundry Local stöder Windows, macOS (Apple Silicon) och Linux, enligt Microsofts dokumentation. **Vi körde den här labben på en bärbar dator med Windows 11 x64, med modellen på CPU:n.** Vi körde den inte på macOS eller Linux, och vi använde inte GPU- eller NPU-varianter. Labben begär avsiktligt CPU-varianten, så att alla elever får samma typ av körning.

På Microsoft Learn-sidan ”Generera textinbäddningar med Foundry Local” visas ett nyare sätt att läsa en inbäddning (en `embedding.dimensions` egenskap). Den egenskapen finns inte i den låsta SDK-versionen 2.4.1, så den här labben avkodar råvärdena själv i `01_compare_embeddings.py`. Om du uppgraderar till ett nyare SDK kör du offline-testerna och labben igen.

## Vad vi testade och inte testade

| Vad | Hur | Status |
|---|---|---|
| Matematik, bag of words, närmaste granne, poängsättning, formatering, SDK-adaptern med ett fejkat SDK, samtyckesflödet, dokumenten | Offline-testerna, utan SDK och modell: `python -W error -m unittest discover -s tests`, på Windows 11 x64 | Körda: 70 tester godkända med Python 3.11.18, 3.12.16, 3.13.14 och 3.14.10 |
| Den riktiga modellen | Skriptet, Windows 11 x64, CPU, Python 3.13.14, SDK 2.4.1, `qwen3-embedding-0.6b`: fyra körningar, den första med nedladdningen | Kört |
| `--list`, det okända aliaset och samtyckesgrenen (tom cachemapp, ingenting nedladdat) | Python 3.13.14 | Kört |
| 8b-modellen | | **Kördes inte** |
| macOS, Linux, GPU och NPU | | **Kördes inte** |
| SDK 2.5.0 | | **Kördes inte** |
| bash-kommandona i den här README-filen | | **Kördes inte** |
| kursens förkontroller på den här modellen | Katalogkontrollerna godkändes; livekontrollerna är inte tillämpliga på en inbäddningsmodell (se anmärkningen ovan) | Delvis kört |

## Kör offline-testerna

```powershell
python -W error -m unittest discover -s tests
```

De kräver inget SDK eller någon modell och tar mindre än en sekund.

## Nästa steg

Om du vill prova en värdbaserad modell i stället kan du läsa om [Microsoft Foundry-tillägget](../X3-Foundry/README.md). Det alternativet kräver en Azure-prenumeration och kan kosta pengar, och den här labben är inte beroende av det. Om du vill köra en liten chattmodell lokalt kan du läsa om [Foundry Local-tillägget](../X2-FoundryLocal/README.md).

## Filer i den här mappen

| Fil | Vad den är |
|---|---|
| `README.md` | Den här labben |
| `01_compare_embeddings.py` | Kommandoradsskriptet och Foundry Local-adaptern |
| `embedding_tools.py` | Hjälpkoden: cosinus, bag of words, närmaste granne, poängsättning, formatering |
| `support_questions.json` | De 20 påhittade frågorna med sina facitetiketter (samma fil som i X2) |
| `pairs.json` | De 8 påhittade meningsparen |
| `requirements.txt` | Det låsta SDK:t |
| `tests/test_tools.py` | Offline-tester av hjälpkoden och data |
| `tests/test_lab.py` | Offline-tester av skriptet med ett fejkat SDK |
| `tests/test_docs.py` | Offline-tester som håller den här README-filen och koden synkroniserade |

## Referenser

* [Generera textinbäddningar med Foundry Local](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [Vad är Foundry Local?](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Referens för Foundry Local SDK](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Lektion 14: Inbäddningar](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->