# Trick för träning av djupa neurala nätverk

När neurala nätverk blir djupare blir träningsprocessen allt mer utmanande. Ett stort problem är de så kallade [försvinnande gradienterna](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) eller [exploderande gradienterna](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Det här inlägget](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) ger en bra introduktion till dessa problem.

För att effektivisera träningen av djupa nätverk finns det några tekniker som kan användas.

## Hålla värden inom rimliga intervall

För att göra numeriska beräkningar stabilare vill vi se till att alla värden i det neurala nätverket ligger inom ett rimligt intervall, vanligtvis [-1..1] eller [0..1]. Det är inget särskilt strikt krav, men flyttalsberäkningar fungerar så att värden med olika storleksordning inte kan hanteras korrekt tillsammans. Om vi till exempel adderar 10<sup>-10</sup> och 10<sup>10</sup>kommer vi sannolikt att få 10<sup>10</sup>, eftersom det mindre värdet ”omvandlas” till samma storleksordning som det större, vilket gör att mantissan går förlorad.

De flesta aktiveringsfunktioner har olinjäriteter kring [-1..1], och därför är det rimligt att skala alla indata till intervallet [-1..1] eller [0..1] .

## Initialisering av vikter

Helst vill vi att värdena ska ligga inom samma intervall efter att de passerat genom nätverkslagren. Därför är det viktigt att initialisera vikterna på ett sätt som bevarar värdenas fördelning.

Normalfördelning **N(0,1)** är ingen bra idé, eftersom standardavvikelsen hos utdata blir *n* indata *&radic;n*, och värdena sannolikt hamnar utanför intervallet [0..1] .

Följande initialiseringar används ofta:

 * Likformig fördelning -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** garanterar att medelvärdet för indata med medelvärdet noll och standardavvikelsen 1 förblir detsamma/och att standardavvikelsen förblir
 * **N(0,&radic;2/(n_in+n_out))** -- den så kallade **Xavier-initieringen** (`glorot`), som hjälper till att hålla signalerna inom intervallet under både framåt- och bakåtpropagering

## Batchnormalisering

Även med korrekt viktinitialisering kan vikterna bli godtyckligt stora eller små under träningen och föra signalerna utanför det lämpliga intervallet. Vi kan återföra signalerna till intervallet med en av följande **normaliserings** tekniker. Det finns flera sådana (vikt- och lagernormalisering), men den vanligaste är batchnormalisering.

Tanken med **batchnormalisering** är att ta hänsyn till alla värden i minibatchen och normalisera dem (det vill säga dra bort medelvärdet och dividera med standardavvikelsen) utifrån dessa värden. Den implementeras som ett nätverkslager som utför normaliseringen efter att vikterna tillämpats, men före aktiveringsfunktionen. Resultatet blir sannolikt högre slutlig träffsäkerhet och snabbare träning.

Här är [originalartikeln](https://arxiv.org/pdf/1502.03167.pdf) om batchnormalisering, [förklaringen på Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization)och [ett bra introducerande blogginlägg](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (och det [på ryska](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** är en intressant teknik som under träningen tar bort en viss andel slumpmässigt valda neuroner. Den implementeras också som ett lager med en parameter (andelen neuroner som ska tas bort, vanligtvis 10–50 %), och under träningen sätter den slumpmässigt valda element i indatavektorn till noll innan den skickas vidare till nästa lager.

Även om det här kan låta som en märklig idé kan du se effekten av dropout på träningen av en MNIST-sifferklassificerare i [`Dropout.ipynb`](Dropout.ipynb) anteckningsboken. Det snabbar upp träningen och gör att vi kan uppnå högre träffsäkerhet på färre träningsepoker.

Effekten kan förklaras på flera sätt:

 * Det kan ses som en slumpmässig störningsfaktor för modellen, som hjälper optimeringen att ta sig ur lokala minima
 * Det kan ses som *implicit modellmedelvärdesbildning*, eftersom vi kan säga att vi under dropout tränar en något annorlunda modell

> *Vissa säger att när en berusad person försöker lära sig något kommer hen ihåg det bättre nästa morgon än en nykter person, eftersom en hjärna med vissa neuroner ur funktion försöker anpassa sig bättre för att förstå innebörden. Vi har aldrig själva testat om det stämmer eller inte*

## Förhindra överanpassning

En mycket viktig aspekt av djupinlärning är att kunna förhindra [överanpassning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Även om det kan vara frestande att använda en mycket kraftfull modell för neurala nätverk bör vi alltid balansera antalet modellparametrar mot antalet tränings exempel.

> Se till att du förstår begreppet [överanpassning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) som vi introducerade tidigare!

Det finns flera sätt att förhindra överanpassning:

 * Tidig avbrytning -- övervaka kontinuerligt felet på valideringsmängden och stoppa träningen när valideringsfelet börjar öka.
 * Explicit viktavklingning / Regularisering -- lägg till en extra straffterm i förlustfunktionen för stora absolutvärden på vikterna, vilket hindrar modellen från att ge mycket instabila resultat
 * Modellmedelvärdesbildning -- träna flera modeller och beräkna sedan medelvärdet av resultaten. Det hjälper till att minimera variansen.
 * Dropout (Implicit modellmedelvärdesbildning)

## Optimerare / Träningsalgoritmer

En annan viktig aspekt av träningen är att välja en bra träningsalgoritm. Även om klassisk **gradientnedstigning** är ett rimligt val kan den ibland vara för långsam eller leda till andra problem.

Inom djupinlärning använder vi **stokastisk gradientnedstigning** (SGD), det vill säga gradientnedstigning som tillämpas på minibatcher som slumpmässigt valts från träningsmängden. Vikterna justeras med följande formel:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Rörelsemängd

Med **SGD med rörelsemängd**, behåller vi en del av gradienten från tidigare steg. Det liknar att vi rör oss någonstans med tröghet och får en knuff i en annan riktning: vår bana ändras inte omedelbart, utan behåller en del av den ursprungliga rörelsen. Här introducerar vi en annan vektor v för att representera *hastigheten*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Här anger parametern &gamma; i vilken grad vi tar hänsyn till trögheten: &gamma;=0 motsvarar klassisk SGD; &gamma;=1 är en ren rörelseekvation.

### Adam, Adagrad med flera

Eftersom vi i varje lager multiplicerar signaler med en matris W<sub>i</sub>, beroende på ||W<sub>i</sub>||, kan gradienten antingen avta och närma sig 0 eller växa obegränsat. Det är kärnan i problemet med exploderande/och försvinnande gradienter.

En lösning på problemet är att bara använda gradientens riktning i ekvationen och bortse från dess absolutvärde, det vill säga

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), där ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Den här algoritmen kallas **Adagrad**. Andra algoritmer som använder samma idé är **RMSProp**, **Adam**

> **Adam** anses vara en mycket effektiv algoritm för många tillämpningar, så om du är osäker på vilken du ska använda – välj Adam.

### Gradientklippning

Gradientklippning är en vidareutveckling av idén ovan. När ||&nabla;&lagran;|| &le; &theta;tar vi hänsyn till den ursprungliga gradienten vid viktoptimeringen, och när ||&nabla;&lagran;|| > &theta; delar vi gradienten med dess norm. Här är &theta; en parameter; i de flesta fall kan vi välja &theta;=1 eller &theta;=10.

### Avtagande inlärningshastighet

Framgångsrik träning beror ofta på parametern för inlärningshastighet &eta;. Det är logiskt att anta att högre värden på &eta; leder till snabbare träning, vilket vi vanligtvis vill ha i början av träningen, medan ett lägre värde på &eta; låter oss finjustera nätverket. Därför vill vi i de flesta fall minska &eta; under träningens gång.

Detta kan göras genom att multiplicera &eta; med ett tal (till exempel 0,98) efter varje träningsepok, eller genom att använda ett mer avancerat **schema för inlärningshastighet**.

## Olika nätverksarkitekturer

Det kan vara knepigt att välja rätt nätverksarkitektur för problemet. Vanligtvis väljer vi en arkitektur som har visat sig fungera för just den aktuella uppgiften (eller en liknande). Här är en [bra översikt](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) över nätverksarkitekturer för datorseende.

> Det är viktigt att välja en arkitektur som är tillräckligt kraftfull för antalet tränings exempel vi har. Att välja en alltför kraftfull modell kan leda till [överanpassning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Ett annat bra sätt är att använda en arkitektur som automatiskt anpassar sig till den nödvändiga komplexiteten. I viss mån **ResNet-** arkitekturen och **Inception** anpassar sig själva. [Mer om arkitekturer för datorseende](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->