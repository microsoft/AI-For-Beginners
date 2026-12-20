# Igenkänning av namngivna entiteter

Hittills har vi mest fokuserat på en NLP-uppgift – klassificering. Det finns dock även andra NLP-uppgifter som kan utföras med neurala nätverk. En av dessa uppgifter är **[igenkänning av namngivna entiteter](https://wikipedia.org/wiki/Named-entity_recognition)** (NER), som handlar om att känna igen specifika entiteter i text, till exempel platser, personnamn, datum- och tidsintervall, kemiska formler och så vidare.

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## Exempel på användning av NER

Anta att du vill utveckla en chattbot för naturligt språk, liknande en röstassistent som Amazon Alexa. Så här fungerar intelligenta chattbotar: de *förstår* vad användaren vill genom att klassificera texten i inmatningsmeningen. Resultatet av denna klassificering kallas **avsikt**, som avgör vad en chattbot ska göra.

<img alt="Bot NER" src="../../../../../translated_images/sv/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> Bild av författaren

En användare kan dock ange vissa parametrar som en del av frasen. När hon till exempel frågar om vädret kan hon ange en plats eller ett datum. En bot bör kunna förstå dessa entiteter och fylla i motsvarande parameterfält innan åtgärden utförs. Det är precis här NER kommer in.

> ✅ Ett annat exempel är [analys av vetenskapliga medicinska artiklar](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/). En av de viktigaste sakerna vi behöver leta efter är specifika medicinska termer, till exempel sjukdomar och läkemedel. Ett litet antal sjukdomar kan förmodligen extraheras med hjälp av substring-sökning, men mer komplexa entiteter, som kemiska föreningar och läkemedelsnamn, kräver en mer avancerad metod.

## NER som tokenklassificering

NER-modeller är i grunden **tokenklassificeringsmodeller**, eftersom vi för varje indatatoken måste avgöra om den tillhör en entitet eller inte, och i så fall vilken entitetsklass den tillhör.

Betrakta följande artikelrubrik:

**Trikuspidalisklaffsregurgitation** och **litiumkarbonat** **toxicitet** hos ett nyfött barn.

Entiteterna här är:

* Trikuspidalisklaffsregurgitation är en sjukdom (`DIS`)
* Litiumkarbonat är en kemisk substans (`CHEM`)
* Toxicitet är också en sjukdom (`DIS`)

Lägg märke till att en entitet kan sträcka sig över flera token. Och som i det här fallet behöver vi skilja mellan två entiteter som följer direkt efter varandra. Därför är det vanligt att använda två klasser för varje entitet – en som anger entitetens första token (ofta används `B-` prefixet **b**för början)och en annan för fortsättningen av en entitet (`I-`där **i**anger en inre token). Vi använder också `O` som en klass för att representera alla **o**vriga token. Sådan tokenmärkning kallas [BIO-märkning](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (eller IOB). När rubriken har märkts upp ser den ut så här:

Token | Tagg
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### Läsa och skriva BIO-taggar

Det `B-` prefixet gör att vi kan skilja mellan två entiteter av samma typ som står intill varandra, eftersom en ny `B-` tagg alltid inleder en ny entitet. Vi tittar på ett allmänt exempel med entiteter av typerna person (`PER`), organisation (`ORG`) och plats (`LOC`) :

Token | Tagg | Kommentar
------|-----|--------
Angela | B-PER | en ny personentitet börjar här
Merkel | I-PER | ...och fortsätter
visited | O | tillhör inte någon entitet
the | O |
United | B-ORG | en ny organisationsentitet börjar här
Nations | I-ORG | ...och fortsätter
in | O |
New | B-LOC | en ny platsentitet börjar här
York | I-LOC | ...och fortsätter
. | O |

Att gå från taggar tillbaka till entiteter är en enkel loop: börja en ny entitet vid varje `B-X`och utöka den vid varje `I-X` av samma typ, och avsluta den vid `O` (eller vid nästa entitet). En modell kan ge en fristående `I-X`: en inre tagg utan någon föregående entitet av den typen. Precis som i `seqeval`s standardutvärdering behandlar vi den som början på en ny entitet, även när entitetstypen ändras:

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

Om vi anropar den på tabellen ovan får vi `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

För `["met", "Angela", "Merkel", "."]` med taggar `O I-PER I-PER O`returnerar avkodaren `[("PER", "Angela Merkel")]`. Jämfört med guldtaggarna `O B-PER I-PER O`, `seqeval` ger F1 = 1.0: den returnerade entiteten och den poängsatta entiteten stämmer överens. Om `I-ORG` följer `I-PER`inleder den en organisation i stället för att utöka personen.

Schemat som beskrivs ovan kallas ibland IOB2. Du kan också stöta på *IOB1* (där `B-` används endast för att skilja mellan två intilliggande entiteter av samma typ) och *BIOES* (som lägger till `E-` för **e**ndet av en entitet och `S-` för **s**tokenentiteter). Idéerna är desamma; se bara till att använda ett och samma schema konsekvent vid träning och utvärdering.

Eftersom vi behöver skapa en entydig koppling mellan token och klasser kan vi träna en **många-till-många** modell med neurala nätverk utifrån den här bilden:

![Bild som visar vanliga mönster för återkommande neurala nätverk.](../../../../../translated_images/sv/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *Bild från [det här blogginlägget](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) av [Andrej Karpathy](http://karpathy.github.io/). NER-modeller för tokenklassificering motsvarar den arkitektur som visas längst till höger i bilden.*

## Träna NER-modeller

Eftersom en NER-modell i grunden är en tokenklassificeringsmodell kan vi använda RNN:er som vi redan känner till för den här uppgiften. I det här fallet returnerar varje block i det återkommande nätverket ett tagg-ID. I [TensorFlow-anteckningsboken](NER-TF.ipynb) visas hur man tränar en LSTM för tokenklassificering.

### Finjustera en förtränad transformer

LSTM:er är en bra utgångspunkt, men i praktiken finjusterar de flesta moderna NER-system en förtränad transformer, till exempel [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (se [tidigare lektioner](../18-Transformers/README.md)). Den förtränade modellen ”känner” redan till mycket om språket, så det räcker med en relativt liten märkt datamängd och en måttlig mängd träning. Tillvägagångssättet är följande:

1. Ta en förtränad modell och lägg ett litet klassificeringslager ovanpå **varje** tokens utdatavektor (i [biblioteket Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) är detta `AutoModelForTokenClassification`). Antalet utdataklasser är `2 * (number of entity types) + 1`: en `B-` samt en `I-` klass för varje entitetstyp, plus `O`.
2. Konvertera datamängden till ord med BIO-taggar och tokenisera den med den förtränade modellens tokenizer (mer om detta i nästa avsnitt).
3. Träna med den vanliga korsentropiförlusten, beräknad för varje token, och använd en låg inlärningshastighet (ungefär `2e-5` till `5e-5`) under några epoker.
4. Utvärdera modellen med mått på entitetsnivå (se nedan) på en separat testmängd och kör den på dina egna meningar.

### Undertoken och etikettjustering

Det finns en praktisk komplikation. Transformermodeller arbetar inte med hela ord, utan med **undertoken**: ett ovanligt ord delas upp i flera delar, och specialtoken som `[CLS]` och `[SEP]` läggs till i meningen. Därför motsvarar antalet token inte längre antalet taggar på ordnivå! Till exempel delar en tokenizer för BERT med allmänt användningsområde upp ordet `Tricuspid` i `Tri`, `##cus` och `##pid` (prefixet `##` markerar att ordet fortsätter), så vi måste bestämma vad vi ska göra med den enda tagg `B-DIS` som hör till det ordet.

Tokenizer hjälper oss med detta: den kan tala om vilket ursprungligt ord varje token kommer från (`word_ids()` i Hugging Face-tokenizers). Den vanligaste strategin är:

* ge ordets etikett till den **första** undertokenen;
* ge specialvärdet `-100` till alla andra token (specialtoken och fortsättningsdelar). Det här är värdet som PyTorchs korsentropiförlust ignorerar som standard, så dessa positioner bidrar inte till träningsförlusten och hoppas över vid utvärderingen.

Token | Ord | Etikett för träning
------|------|------------------------
[CLS] | *(special)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(special)* | -100

Ett annat alternativ är att märka alla delar av ordet och ändra `B-DIS` till `I-DIS` för fortsättningsdelarna. Oavsett vad du väljer läser du vid prediktion av den första undertokenens tagg som taggen för hela ordet. I [exempelanteckningsboken](NER-PyTorch.ipynb) visas hur du implementerar denna justering i praktiken.

## Utvärdera NER-modeller

Hur vet vi om en NER-modell är bra? Den första idén är att mäta **tokenprecision**: andelen token med rätt tagg. Tyvärr är det här måttet mycket missvisande, eftersom den stora majoriteten av token i de flesta texter är `O` (i den populära datamängden CoNLL-2003 utgör de mer än 80 %). En ”modell” som alltid ger resultatet `O` skulle få hög precision utan att hitta en enda entitet!

Det vi egentligen bryr oss om är om vi hittade hela **entiteter**. Vid **utvärdering på entitetsnivå** räknas en förutsagd entitet som korrekt endast om både dess gränser *och* dess typ exakt överensstämmer med en verklig (guld-) entitet. Då kan vi räkna:

* **Sant positiva (TP)**: förutsagda entiteter som exakt matchar en guldentitet;
* **Falskt positiva (FP)**: förutsagda entiteter som inte matchar någon guldentitet;
* **Falskt negativa (FN)**: guldentiteter som modellen missade.

Utifrån dessa beräknar vi **precision** = TP / (TP + FP) (hur många av de hittade entiteterna som är rätt), **återkallning** = TP / (TP + FN) (hur många av de verkliga entiteterna som hittades), och **F1**, som är deras harmoniska medelvärde: 2 * precision * återkallning / (precision + återkallning).

Låt oss se hur detta fungerar på en kort mening:

Token | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
Guld | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
Förutsagd | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

Modellen får 7 av 9 token rätt (78 % tokenprecision). Guldentiteterna är `Barack Obama` (PER), `Honolulu` (LOC) och `Hawaii` (LOC). Modellen hittade `Obama` (PER), `Honolulu` och `Hawaii`. Endast de två sista är exakta träffar, så TP = 2, FP = 1 (`Obama`, felaktig gräns), FN = 1 (`Barack Obama`), och precision = återkallning = F1 = 2/3 ≈ 0,67. En något felaktig gräns räknas som en fullständig miss, vilket är anledningen till att poäng på entitetsnivå vanligtvis är lägre än tokenprecision – och mycket mer rättvisande.

Du behöver inte implementera detta själv: [`seqeval`](https://github.com/chakki-works/seqeval) biblioteket beräknar precision, återkallning och F1 på entitetsnivå utifrån listor med BIO-taggar, både per entitetstyp och totalt:

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ Om du har flera entitetstyper kan du beräkna medelvärdet av poängen för varje typ på olika sätt (*mikro* medelvärde räknar alla entiteter tillsammans; *makro* medelvärde ger varje typ samma vikt). Vilket skulle du titta på om en sällsynt entitetstyp är särskilt viktig för din tillämpning?

## ✍️ Exempelanteckningsböcker: NER

Fortsätt lära dig med följande anteckningsböcker:

* [NER med TensorFlow](NER-TF.ipynb)
* [NER med PyTorch och Transformers](NER-PyTorch.ipynb) – finjustering av en liten förtränad transformer (DistilBERT) på en delmängd av CoNLL-2003

För PyTorch-anteckningsboken använder du Python 3.11 eller 3.12 i en separat miljö från TensorFlow-lektionerna. Skapa en miljö från den här mappen med `python -m venv .venv` (check `python --version` first)Installera lektionspaketen med kommandot för ditt operativsystem:

| Operativsystem | Installationskommando |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOS eller Linux | `.venv/bin/python -m pip install -r requirements.txt` |

Öppna anteckningsboken i VS Code eller din befintliga Jupyter-installation och välj den här `.venv` miljöns kärna. Behåll anteckningsbokens arbetskatalog i den här lektionsmappen. Den första cellen i anteckningsboken kör också `%pip install -r requirements.txt`; inga dolda, opinnade installationer görs. Internetåtkomst krävs för de första nedladdningarna av paket, datauppsättning och modell. Standardexperimentet använder 2 000 träningsmeningar under 3 epoker och 500 meningar vardera för validering och testning.

Den här lektionen låser NumPy 2 och PyArrow tillsammans eftersom de aktuella PyArrow-hjulen kräver NumPy 2. Installera inte den här paketuppsättningen ovanpå kursens Gensim-miljö, som behöver NumPy 1.

**EXECUTED-FULL, 2026-12-12:** alla 17 kodceller kördes med standardinställningarna i Linux Docker på en CPU, med Python 3.12.16, PyTorch 2.15.0, Transformers 5.26.0, Datasets 5.2.0, seqeval 1.2.2, NumPy 2.2.6 och PyArrow 26.0.1. Anteckningsboken tog 630,29 sekunder (cirka 10,5 minuter), med två beräkningstrådar och en containerbegränsning på fyra CPU-kärnor. Precisionen för valideringsentiteter/återkallningen/F1 var 0,860/0.868/0,864; F1 för testentiteter var 0,829. Valideringens tokennoggrannhet var 97,7 %, jämfört med 83,6 % för att alltid förutsäga `O`. Det här är resultat från en körning med ett slumpfrö, inte garanterade poäng eller ett hårdvaruriktmärke. Exemplet med en anpassad mening felklassificerade fortfarande `Eiffel Tower` som en organisation.

Kör avkodarens regressionstester från repositoryts rot med `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **EXECUTED-FULL:** alla fyra testerna godkändes i samma miljö och kontrollerade både kodsnutten i den här lektionen och anteckningsboken mot `seqeval`. Om du vill köra om hela anteckningsboken med en körd kopia och en JSON-rapport använder du [testverktyget för anteckningsböcker](../../../etc/notebook-tests/README.md); dess körningsberoenden är separata från kraven för den här lektionen. Träning på inbyggda Windows, macOS och GPU har **NOT RUN**: den här kontrollen använde endast Linux Docker med CPU. TensorFlow-anteckningsboken och de valfria utmaningsvarianterna ändrades eller kördes inte om.

**Kontroll av modellen med öppna vikter, 2026-12-12.** Både modellen och tokeniseraren läses in `distilbert/distilbert-base-cased` vid revisionen `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`med safetensors-vikter. Den [modellbeskrivning som utgivaren låst till en viss revision](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) och [den aktuella dokumentationen för Transformers](https://huggingface.co/docs/transformers/model_doc/distilbert) beskriver stöd för tokenklassificering. Utgivaren anger inga datum för inaktivering eller avveckling, så datum för livscykeln och tillgänglighet under sex månader är **UNVERIFIED**. Det här är en lokal övning, inte ett godkännande av en värdbaserad modells livscykel. Datauppsättningen är också låst till revisionen `3a0c0677d3177b6122fceed3239dda7a5de6a514`; granska dess [datauppsättningsbeskrivning och licens](https://huggingface.co/datasets/tomaarsen/conll2003) innan den används på andra sätt.

> **Datauppsättningen.** `NER-TF.ipynb` tränar på Kaggle-datamängden [Annoterad korpus för namngiven entitetsigenkänning](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus). Filen `ner_dataset.csv` finns inte i det här repositoryt: ladda ned den från Kaggle och placera den bredvid anteckningsboken innan du kör den.

## Slutsats

En NER-modell är en **tokenklassificeringsmodell**, vilket innebär att den kan användas för att utföra tokenklassificering. Det här är en mycket vanlig uppgift inom NLP, där man identifierar specifika entiteter i text, till exempel platser, namn, datum med mera.

## 🚀 Utmaning

Gör uppgiften via länken nedan för att träna en modell för igenkänning av namngivna entiteter inom medicin och testa den sedan på en annan datauppsättning.

## [Kunskapstest efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## Repetition och självstudier

Läs blogginlägget [Den orimliga effektiviteten hos rekurrenta neurala nätverk](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) och följ avsnittet Vidare läsning i artikeln för att fördjupa dina kunskaper.

## [Uppgift](lab/README.md)

I uppgiften för den här lektionen ska du träna en modell för igenkänning av medicinska entiteter. Du kan börja med att träna en LSTM-modell enligt beskrivningen i lektionen och sedan gå vidare till att använda BERT-transformermodellen. Läs [instruktionerna](lab/README.md) för alla detaljer.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->