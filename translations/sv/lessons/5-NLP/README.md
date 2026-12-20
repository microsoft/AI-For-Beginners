# Naturlig språkbehandling

![Sammanfattning av NLP-uppgifter i en skiss](../../../../translated_images/sv/ai-nlp.b22dcb8ca4707cea.webp)

I det här avsnittet fokuserar vi på att använda neurala nätverk för att hantera uppgifter som rör **naturlig språkbehandling (NLP)**. Det finns många NLP-problem som vi vill att datorer ska kunna lösa:

* **Textklassificering** är ett typiskt klassificeringsproblem som rör textsekvenser. Exempel är att klassificera e-postmeddelanden som skräppost eller inte skräppost, eller att kategorisera artiklar som sport, ekonomi, politik osv. När vi utvecklar chattbotar behöver vi dessutom ofta förstå vad en användare ville säga – i det här fallet handlar det om **avsiktsklassificering**. Ofta behöver vi hantera många kategorier vid avsiktsklassificering.
* **Sentimentanalys** identifierar sentimentet i en text. Det kan vara en klassificeringsuppgift (till exempel positivt eller negativt) eller en regressionsuppgift (där ett kontinuerligt värde förutsägs). Vid **aspektbaserad sentimentanalys** (ABSA)kopplar vi sentiment till olika aspekter, till exempel: *På den här restaurangen gillade jag maten, men stämningen var hemsk*.
* **Igenkänning av namngivna entiteter** (NER) syftar på uppgiften att extrahera vissa entiteter ur text. Vi kan till exempel behöva förstå att ordet i frasen *Jag behöver flyga till Paris i morgon* ordet *i morgon* syftar på DATUM, och att *Paris* är en PLATS.  
* **Nyckelordsextrahering** liknar NER, men här behöver vi automatiskt extrahera ord som är viktiga för meningen, utan att först träna modellen på specifika entitetstyper.
* **Textklustring** kan vara användbart när vi vill gruppera liknande meningar, till exempel liknande förfrågningar i tekniska supportkonversationer.
* **Frågebesvarande** syftar på en modells förmåga att besvara en specifik fråga. Modellen får ett textstycke och en fråga som indata och ska ange var i texten svaret finns (eller ibland generera själva svarstexten).
* **Textgenerering** är en modells förmåga att generera ny text. Det kan betraktas som en klassificeringsuppgift som förutsäger nästa bokstav/eller nästa ord utifrån en viss *textprompt*. Avancerade textgenereringsmodeller, så kallade stora språkmodeller (GPT-familjen är ett exempel; se [lektion 20](./20-LangModels/README.md)), kan lösa andra NLP-uppgifter, till exempel klassificering, med en teknik som kallas [promptprogrammering](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) eller [promptteknik](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Textsammanfattning** är en teknik som används när vi vill att en dator ska ”läsa” en lång text och sammanfatta den i några få meningar.
* **Maskinöversättning** kan ses som en kombination av textförståelse på ett språk och textgenerering på ett annat.

Till en början löstes de flesta NLP-uppgifter med traditionella metoder, till exempel grammatikregler. Vid maskinöversättning användes exempelvis parsers för att omvandla den ursprungliga meningen till ett syntaxträd. Därefter extraherades semantiska strukturer på högre nivå för att representera meningens innebörd. Med utgångspunkt i denna innebörd och målspråkets grammatik genererades sedan resultatet. Numera löses många NLP-uppgifter mer effektivt med neurala nätverk.

> Många klassiska NLP-metoder är implementerade i [Natural Language Processing Toolkit (NLTK)](https://www.nltk.org) Python-biblioteket. Det finns en utmärkt [NLTK-bok](https://www.nltk.org/book/) tillgänglig online som beskriver hur olika NLP-uppgifter kan lösas med NLTK.

I kursen fokuserar vi främst på att använda neurala nätverk för NLP, och använder NLTK där det behövs.

Vi har redan lärt oss att använda neurala nätverk för att hantera tabelldata och bilder. Den största skillnaden mellan dessa datatyper och text är att text är en sekvens med varierande längd, medan indatans storlek för bilder är känd i förväg. Konvolutionsnätverk kan extrahera mönster från indata, men mönster i text är mer komplexa. Vi kan till exempel ha en negation som skiljs från subjektet av ett godtyckligt antal ord (t.ex. *Jag gillar inte apelsiner*, jämfört med *Jag gillar inte de där stora, färgglada och goda apelsinerna*), vilket ändå ska tolkas som ett enda mönster. För att hantera språk behöver vi därför introducera nya typer av neurala nätverk, till exempel *rekurrenta nätverk* och *transformers*.

## Installera bibliotek

PyTorch-kraven (`requirements-pytorch.txt`) och TensorFlow-kraven (`requirements-tf.txt`) har uppdaterats för de aktuella anteckningsböckerna. I synnerhet gäller följande:

* PyTorch-anteckningsböckerna använder inte längre `torchtext`, vars [utveckling har upphört](https://docs.pytorch.org/text/stable/). De läser in data och bygger vokabulärer med den lilla `nlpdata.py` hjälpfunktionen i mappen för varje lektion. GloVe-vektorerna i anteckningsboken om inbäddningar hämtas från `gensim.downloader`.
* TensorFlow-anteckningsböckerna använder Keras 3 med versionerna som är låsta i [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Filen listar inte Hugging Face Transformers: [Transformers v5 tar bort TensorFlow-backenden](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), så TensorFlow-anteckningsboken om transformers bygger ett eget transformerblock och finjusterar inte Hugging Face BERT-modeller. Använd PyTorch-anteckningsboken för det.
* `tensorflow_text` har inga Windows-hjulpaket och installeras därför endast på Linux och macOS. Ingen av TensorFlow-anteckningsböckerna behöver det.
* `tensorflow-datasets` importerar `importlib_resources` men anger den bara för Python-versioner äldre än 3.9, så både den här filen och kursens kravlista tar upp den. De låser också PyArrow till 25.0.0 för att behålla kompatibiliteten med kursens NumPy 1.26-miljö. Rotens krav använder nu samma TensorFlow 2.21-versioner. Äldre TensorFlow 2.17-miljöer kan få en protobuf-konflikt (se [troubleshoot.md](../../troubleshoot.md)).
* TensorFlow-anteckningsboken för igenkänning av namngivna entiteter behöver `ner_dataset.csv` filen från [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), som du måste ladda ner till anteckningsbokens mapp.

Använd en isolerad miljö och kontrollera beroendena för den anteckningsbok du väljer. De två ramverken har separata krav.

**FULLSTÄNDIG KÖRNING:** De aktuella TensorFlow-kraven installerades tillsammans med kursens krav och Binder-kraven i Linux Docker med Python 3.11.18 och 3.12.16, NumPy 1.26.4 och SciPy 1.13.1. Från arkivets rot `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` godkändes alla åtta offlinekontroller, inklusive förberedelse av datamängder, tokenisering, träning och sparande av modeller.

**ENDAST RÖKT TEST:** Tidigare versioner av dessa krav installerades med Python 3.13. Där kördes de sex TensorFlow Datasets-anteckningsböckerna och de sju PyTorch-anteckningsböckerna till och med sina sex första kodceller.

**KÖRDES INTE:** NLP-anteckningsböckerna kördes inte om fullständigt med den uppdaterade programvarustacken. Vissa laddar ner datamängder eller förtränade modeller (anteckningsboken om inbäddningar laddar ner cirka 1,7 GB), vilket kan kräva mycket diskutrymme och nätverksåtkomst.

> Du kan prova NLP med TensorFlow på [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Kommentarer om PyTorch-hjälpkoden

PyTorch-hjälpfunktionerna reserverar index 0 för utfyllnad och index 1 för okända ord i vokabulären för datamängden. Om du använder en extern vokabulär utan `<unk>`, ange ett `unk` index för `encode` och se till att modellen har en motsvarande rad i inbäddningsmatrisen. Den rapporterade epokförlusten är det provviktade medelvärdet av skalära batchförluster. Förlustfunktioner med summering som reduktion divideras med antalet exempel.

## GPU-varning

I det här avsnittet tränar vi några ganska stora modeller i vissa exempel.
* **Använd en dator med GPU**: Vi rekommenderar att du kör anteckningsböckerna på en dator med GPU för att minska väntetiden när du arbetar med stora modeller.
* **Begränsat GPU-minne**: När du kör på en GPU kan minnet ta slut, särskilt vid träning av stora modeller.
* **GPU-minnesförbrukning**: Hur mycket GPU-minne som används under träningen beror på flera faktorer, bland annat minibatchens storlek.
* **Minska minibatchens storlek**: Om du får problem med GPU-minnet kan du prova att minska minibatchens storlek i koden.
* **Frigöra GPU-minne i TensorFlow**: Äldre versioner av TensorFlow kanske inte frigör GPU-minnet korrekt när flera modeller tränas i samma Python-kärna. Du kan hantera GPU-minnesanvändningen effektivt genom att konfigurera TensorFlow så att det bara allokerar GPU-minne vid behov.
* **Inkludera kod**: Om du vill att TensorFlow bara ska utöka GPU-minnesallokeringen när det behövs lägger du till följande kod i anteckningsböckerna:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Om du vill lära dig NLP ur ett klassiskt ML-perspektiv kan du besöka [den här samlingen lektioner](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## I det här avsnittet
I det här avsnittet går vi igenom:

* [Representera text som tensorer](13-TextRep/README.md)
* [Ordinbäddningar](14-Embeddings/README.md)
* [Språkmodellering](15-LanguageModeling/README.md)
* [Rekurre ntnätverk](16-RNN/README.md)
* [Generativa nätverk](17-GenerativeNetworks/README.md)
* [Transformers](18-Transformers/README.md)
* [Igenkänning av namngivna entiteter](19-NER/README.md)
* [Förtränade stora språkmodeller](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->