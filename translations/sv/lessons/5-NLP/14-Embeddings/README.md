# Inbäddningar

## [Förberedande frågesport](https://ff-quizzes.netlify.app/en/ai/quiz/27)

När vi tränade klassificerare baserade på BoW eller TF/IDF arbetade vi med högdimensionella påse-av-ord-vektorer med längden `vocab_size`, och vi konverterade uttryckligen från lågdimensionella positionsrepresentationsvektorer till glesa one-hot-representationer. Den här one-hot-representationen är dock inte minneseffektiv. Dessutom behandlas varje ord oberoende av de andra, dvs. one-hot-kodade vektorer uttrycker ingen semantisk likhet mellan ord.

Idén med **inbäddning** är att representera ord med täta vektorer med lägre dimension, som på något sätt återspeglar ordets semantiska betydelse. Senare kommer vi att diskutera hur man skapar meningsfulla ordinbäddningar, men tills vidare kan vi se inbäddningar som ett sätt att minska dimensionen hos en ordvektor.

Inbäddningslagret tar alltså ett ord som indata och producerar en utdatavektor med en angiven `embedding_size`. På sätt och vis liknar det väldigt mycket ett `Linear` lager, men i stället för att ta en one-hot-kodad vektor kan det ta ett ordnummer som indata, vilket gör att vi slipper skapa stora one-hot-kodade vektorer.

Genom att använda ett inbäddningslager som det första lagret i vårt klassificerarnätverk kan vi gå från en påse-av-ord-modell till en **embedding bag** -modell, där vi först omvandlar varje ord i texten till motsvarande inbäddning och sedan beräknar någon aggregeringsfunktion över alla dessa inbäddningar, till exempel `sum`, `average` eller `max`.  

![Bild som visar en inbäddningsklassificerare för fem sekvensord.](../../../../../translated_images/sv/embedding-classifier-example.b77f021a7ee67eee.webp)

> Bild av författaren

## ✍️ Övningar: Inbäddningar

Fortsätt lära dig i följande anteckningsböcker:
* [Inbäddningar med PyTorch](EmbeddingsPyTorch.ipynb)
* [Inbäddningar med TensorFlow](EmbeddingsTF.ipynb)

## Semantiska inbäddningar: Word2Vec

Inbäddningslagret lärde sig att avbilda ord på vektorrepräsentationer, men dessa representationer hade inte nödvändigtvis någon större semantisk betydelse. Det vore bra att lära sig en vektorrepräsentation där liknande ord eller synonymer motsvaras av vektorer som ligger nära varandra enligt något vektoravstånd (t.ex. euklidiskt avstånd).

För att göra det behöver vi förträna vår inbäddningsmodell på en stor textsamling på ett visst sätt. Ett sätt att träna semantiska inbäddningar kallas [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Det bygger på två huvudarkitekturer som används för att skapa en distribuerad representation av ord:

 - **Kontinuerlig ordpåse** (CBoW) – i den här arkitekturen tränar vi modellen att förutsäga ett ord utifrån den omgivande kontexten. Givet n-grammet $(W_{-2},W_{-1},W_0,W_1,W_2)$, är modellens mål att förutsäga $W_0$ utifrån $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** vänder på CBoW-uppgiften: den använder det aktuella ordet för att förutsäga ord i den omgivande kontexten.

CBoW går snabbare, medan skip-gram är långsammare men bättre på att representera ovanliga ord.

![Bild som visar både CBoW- och Skip-Gram-algoritmer för att omvandla ord till vektorer.](../../../../../translated_images/sv/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Bild från [den här artikeln](https://arxiv.org/pdf/1301.3781.pdf)

Förtränade Word2Vec-inbäddningar (liksom andra liknande modeller, såsom GloVe,) kan också användas i stället för inbäddningslager i neurala nätverk. Vi måste dock hantera vokabulärer, eftersom vokabulären som används för att förträna Word2Vec/GloVe sannolikt skiljer sig från vokabulären i vår textkorpus. Titta i anteckningsböckerna ovan för att se hur det här problemet kan lösas.

## Kontextuella inbäddningar

En viktig begränsning hos traditionella förtränade inbäddningsrepresentationer, såsom Word2Vec, är problemet med att skilja mellan olika betydelser av ord. Förtränade inbäddningar kan fånga en del av ordens betydelse i sitt sammanhang, men varje möjlig betydelse hos ett ord kodas i samma inbäddning. Det kan orsaka problem i senare modeller, eftersom många ord, till exempel ordet ”play”, har olika betydelser beroende på sammanhanget de används i.

Ordet ”play” har till exempel ganska olika betydelser i de här två meningarna:

- Jag gick på en **föreställning** på teatern.
- John vill **leka** med sina vänner.

De förtränade inbäddningarna ovan representerar båda betydelserna av ordet ”play” i samma inbäddning. För att komma till rätta med den här begränsningen behöver vi skapa inbäddningar baserade på **språkmodellen**, som tränas på en stor textkorpus och *vet* hur ord kan sättas samman i olika sammanhang. En diskussion om kontextuella inbäddningar ligger utanför den här handledningens omfattning, men vi återkommer till dem när vi senare under kursen pratar om språkmodeller.

## Slutsats

I den här lektionen har du lärt dig att skapa och använda inbäddningslager i TensorFlow och PyTorch för att bättre återspegla ordens semantiska betydelser.

## 🚀 Utmaning

Word2Vec har använts i några intressanta tillämpningar, bland annat för att skapa sångtexter och poesi. Läs [den här artikeln](https://www.politetype.com/blog/word2vec-color-poems) som beskriver hur författaren använde Word2Vec för att skapa poesi. Titta också på [den här videon av Dan Shiffmann](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) för att ta del av en annan förklaring av tekniken. Försök sedan att tillämpa de här teknikerna på din egen textkorpus, kanske hämtad från Kaggle.

## Valfritt tillägg: Jämför inbäddningar på din egen dator

Om du vill se en modern inbäddningsmodell bredvid en vanlig påse med ord kan du prova det valfria [Jämför inbäddningar med en lokal modell](../../X-Extras/X4-Embeddings/README.md) laborationen. Den kör en liten modell med Foundry Local på din egen dator, kräver inget konto eller någon nyckel och laddar bara ned cirka 495 MB om du godkänner det. Inget annat i kursen är beroende av den.

## [Efterföreläsningsfrågesport](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Repetition och självstudier

Läs igenom den här artikeln om Word2Vec: [Effektiv uppskattning av ordrepresentationer i vektorrum](https://arxiv.org/pdf/1301.3781.pdf)

## [Uppgift: Anteckningsböcker](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->