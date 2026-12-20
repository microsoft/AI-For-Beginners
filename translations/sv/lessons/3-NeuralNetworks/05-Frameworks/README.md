# Ramverk för neurala nätverk

Som vi redan har lärt oss behöver vi göra två saker för att kunna träna neurala nätverk effektivt:

* Utföra operationer på tensorer, t.ex. multiplicera, addera och beräkna vissa funktioner som sigmoid eller softmax
* Beräkna gradienter för alla uttryck för att utföra optimering med gradient descent

## [Quiz före lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Även om biblioteket `numpy` kan utföra den första delen behöver vi en mekanism för att beräkna gradienter. I [vårt ramverk](../04-OwnFramework/OwnFramework.ipynb) som vi utvecklade i föregående avsnitt var vi tvungna att manuellt programmera alla derivatafunktioner i `backward` metoden, som utför backpropagation. Helst bör ett ramverk ge oss möjlighet att beräkna gradienter för *vilket uttryck som helst* som vi kan definiera.

En annan viktig sak är att kunna utföra beräkningar på GPU eller andra specialiserade beräkningsenheter, till exempel [TPU](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Träning av djupa neurala nätverk kräver *många* beräkningar, och det är mycket viktigt att kunna parallellisera dem på GPU:er.

> ✅ Att **parallellisera** en beräkning innebär att utföra oberoende delar samtidigt, till exempel på många processorenheter inom en GPU eller på flera enheter.

Två ofta använda ramverk för neurala nätverk är [TensorFlow](https://www.tensorflow.org/) och [PyTorch](https://pytorch.org/). Båda tillhandahåller tensoroperationer och automatisk derivering. [Keras](https://keras.io/keras_3/) erbjuder API:er på högre nivå för att skapa och träna modeller; Keras 3 kan använda TensorFlow, PyTorch eller JAX som backend. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) tillhandahåller träningsverktyg på högre nivå för PyTorch.

API på låg nivå | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
API på hög nivå| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 kan också köras med PyTorch eller JAX, så tabellen visar den vanliga kombinationen, inte den enda möjliga.

**API:er på låg nivå** i båda ramverken gör det möjligt att skapa så kallade **beräkningsgrafer**. Den här grafen beskriver hur utdata beräknas (vanligtvis förlustfunktionen) utifrån givna indataparametrar och kan skickas för beräkning på en GPU, om en sådan finns tillgänglig. Det finns funktioner för att derivera beräkningsgrafen och beräkna gradienter, som sedan kan användas för att optimera modellparametrar.

**API:er på hög nivå** gör det enklare att skapa och träna neurala nätverk. En enkel modell kan bestå av en sekvens av lager, medan mer komplexa modeller kan ha förgreningar eller delade lager. Keras tillhandahåller en `fit` metod; andra bibliotek kan organisera sina träningsgränssnitt på andra sätt.

Med API:et på hög nivå kan du skapa typiska neurala nätverk mycket snabbt utan att behöva bekymra dig om en mängd detaljer. Samtidigt ger API:et på låg nivå mycket större kontroll över träningsprocessen och används därför ofta inom forskning, när man arbetar med nya arkitekturer för neurala nätverk.

Det är också viktigt att förstå att du kan använda båda API:erna tillsammans. Du kan till exempel utveckla en egen arkitektur för nätverkslager med API:et på låg nivå och sedan använda den i ett större nätverk som skapats och tränats med API:et på hög nivå. Eller så kan du definiera ett nätverk som en sekvens av lager med API:et på hög nivå och sedan använda en egen träningsloop på låg nivå för att utföra optimeringen. Båda API:erna bygger på samma grundläggande koncept och är utformade för att fungera bra tillsammans.

## Inlärning

I den här kursen erbjuder vi det mesta av innehållet både för PyTorch och TensorFlow. Du kan välja det ramverk du föredrar och bara gå igenom motsvarande notebook-filer. Om du är osäker på vilket ramverk du ska välja kan du läsa diskussioner på internet om **PyTorch kontra TensorFlow**. Du kan också titta närmare på båda ramverken för att få en bättre förståelse.

När det är möjligt använder vi API:er på hög nivå för enkelhetens skull. Vi anser dock att det är viktigt att förstå hur neurala nätverk fungerar från grunden, så i början arbetar vi med API:er på låg nivå och tensorer. Om du däremot vill komma igång snabbt och inte vill lägga mycket tid på att lära dig de här detaljerna kan du hoppa över dem och gå direkt till notebook-filerna med API:er på hög nivå.

## ✍️ Övningar: ramverk

Fortsätt dina studier i följande notebook-filer:

API på låg nivå | [TensorFlow+Keras-notebook](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
API på hög nivå| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

När vi nu har lärt oss ramverken kan vi repetera begreppet överanpassning.

# Överanpassning

Överanpassning är ett oerhört viktigt begrepp inom maskininlärning, och det är mycket viktigt att förstå det rätt!

Betrakta följande problem där 5 punkter ska approximeras (representerade av `x` i graferna nedan):

![linjär](../../../../../translated_images/sv/overfit1.f24b71c6f652e59e.webp) | ![överanpassad](../../../../../translated_images/sv/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Linjär modell, 2 parametrar** | **Icke-linjär modell, 7 parametrar**
Träningsfel = 5,3 | Träningsfel = 0
Valideringsfel = 5,1 | Valideringsfel = 20

* Till vänster ser vi en bra approximation med en rät linje. Eftersom antalet parametrar är lagom stort fångar modellen upp hur punkterna är fördelade.
* Till höger är modellen alltför kraftfull. Eftersom vi bara har 5 punkter och modellen har 7 parametrar kan den anpassas så att den går genom alla punkter, vilket ger ett träningsfel på 0. Det hindrar dock modellen från att förstå det korrekta mönstret i data, så valideringsfelet blir mycket högt.

Det är mycket viktigt att hitta rätt balans mellan modellens komplexitet (antalet parametrar) och antalet träningsprover.

## Varför överanpassning uppstår

  * För lite träningsdata
  * Alltför kraftfull modell
  * För mycket brus i indata

## Så upptäcker du överanpassning

Som du kan se i grafen ovan kan överanpassning upptäckas genom ett mycket lågt träningsfel och ett högt valideringsfel. Vanligtvis börjar både träningsfelet och valideringsfelet minska under träningen, men vid någon tidpunkt kan valideringsfelet sluta minska och börja öka. Det är ett tecken på överanpassning och en indikation på att vi förmodligen bör avsluta träningen då (eller åtminstone spara en ögonblicksbild av modellen).

![överanpassning](../../../../../translated_images/sv/Overfitting.408ad91cd90b4371.webp)

## Så förebygger du överanpassning

Om du ser att överanpassning uppstår kan du göra något av följande:

 * Öka mängden träningsdata
 * Minska modellens komplexitet
 * Använd någon [regulariseringsteknik](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), till exempel [Dropout](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), som vi går igenom senare.

## Överanpassning och bias-varians-avvägningen

Överanpassning är i själva verket ett fall av ett mer generellt statistiskt problem som kallas [bias-varians-avvägningen](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Om vi tittar på de möjliga felkällorna i vår modell ser vi två typer av fel:

* **Biasfel** orsakas av att vår algoritm inte kan fånga sambandet i träningsdata på rätt sätt. Det kan bero på att modellen inte är tillräckligt kraftfull (**underanpassning**).
* **Variansfel**, orsakas av att modellen approximerar brus i indatan i stället för meningsfulla samband (**överanpassning**).

I termer av bias och varians anpassar sig en modell med hög varians till bruset i träningsdata. Träningsfelet kan därför fortsätta minska samtidigt som valideringsfelet börjar öka. **Tidig avbrytning** innebär att avsluta träningen när valideringsfelet slutar förbättras. Regularisering är ett annat sätt att minska överanpassning. Inget av dessa tillvägagångssätt garanterar att modellen generaliserar väl.

## Sammanfattning

I den här lektionen har du lärt dig om skillnaderna mellan de olika API:erna för de två populäraste AI-ramverken, TensorFlow och PyTorch. Du har också lärt dig om ett mycket viktigt ämne: överanpassning.

## 🚀 Utmaning

I de tillhörande notebook-filerna hittar du ”uppgifter” längst ner. Gå igenom notebook-filerna och slutför uppgifterna.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Repetition och självstudier

Ta reda på mer om följande ämnen:

- TensorFlow
- PyTorch
- Överanpassning

Ställ dig själv följande frågor:

- Vad är skillnaden mellan TensorFlow och PyTorch?
- Vad är skillnaden mellan överanpassning och underanpassning?

## [Uppgift](lab/README.md)

I den här laborationen ska du lösa två klassificeringsproblem med hjälp av helkopplade nätverk med ett eller flera lager i PyTorch eller TensorFlow.

* [Instruktioner](lab/README.md)
* [Notebook](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->