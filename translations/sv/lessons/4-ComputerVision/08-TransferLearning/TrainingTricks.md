# Knep för träning av djupa neurala nätverk

När neurala nätverk blir djupare blir träningsprocessen allt mer utmanande. Ett stort problem är de så kallade [försvinnande gradienterna](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) eller [exploderande gradienterna](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Det här inlägget](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) ger en bra introduktion till dessa problem.

För att göra träningen av djupa nätverk effektivare finns det några tekniker som kan användas.

## Hålla värden inom rimliga intervall

För att göra numeriska beräkningar stabilare vill vi se till att alla värden i vårt neurala nätverk ligger inom ett rimligt intervall, vanligtvis [-1..1] eller [0..1]. Det är inget särskilt strikt krav, men flyttalsberäkningarnas natur gör att värden med olika storleksordningar inte kan hanteras exakt tillsammans. Om vi till exempel adderar 10<sup>-10</sup> och 10<sup>10</sup>får vi sannolikt 10<sup>10</sup>eftersom det mindre värdet då "omvandlas" till samma storleksordning som det större, vilket gör att mantissan går förlorad.

De flesta aktiveringsfunktioner har icke-linjäriteter kring [-1..1]och därför är det rimligt att skala alla indata till intervallet [-1..1] eller [0..1] .

## Initialisering av vikter

Helst vill vi att värdena ska ligga inom samma intervall efter att de har passerat genom nätverkslagren. Därför är det viktigt att initiera vikterna på ett sätt som bevarar värdenas fördelning.

Normalfördelning **N(0,1)** är ingen bra idé, eftersom standardavvikelsen för utdata blir *n* om vi har *&radic;n*, indata, och värden kommer sannolikt att hamna utanför intervallet [0..1] .

Följande initialiseringar används ofta:

 * Likformig fördelning -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** garanterar att samma medelvärde och/standardavvikelse bevaras för indata med medelvärdet noll och standardavvikelsen 1
 * **N(0,&radic;2/(n_in+n_out))** -- den så kallade **Xavier-initialiseringen** (`glorot`), som hjälper till att hålla signalerna inom intervallet vid både framåt- och bakåtpropagering

## Batchnormalisering

Även med korrekt viktinitialisering kan vikterna bli godtyckligt stora eller små under träningen och föra signalerna utanför det lämpliga intervallet. Vi kan få signalerna tillbaka inom intervallet genom att använda en av **normaliserings-** teknikerna. Det finns flera sådana (vikt-normalisering, lagernormalisering), men den vanligaste är batchnormalisering.

Idén med **batchnormalisering** är att ta hänsyn till alla värden i minibatchen och utföra normalisering (det vill säga subtrahera medelvärdet och dividera med standardavvikelsen) baserat på dessa värden. Den implementeras som ett nätverkslager som utför normaliseringen efter att vikterna har tillämpats, men före aktiveringsfunktionen. Som ett resultat får vi sannolikt högre slutlig noggrannhet och snabbare träning.

Här är [originalartikeln](https://arxiv.org/pdf/1502.03167.pdf) om batchnormalisering, [förklaringen på Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization)och [ett bra introducerande blogginlägg](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (och det [på ryska](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** är en intressant teknik som tar bort en viss andel slumpmässiga neuroner under träningen. Den implementeras också som ett lager med en parameter (andelen neuroner som ska tas bort, vanligtvis 10–50 %), och under träningen nollställer den slumpmässiga element i indatavektorn innan den skickas vidare till nästa lager.

Även om det här kan låta som en märklig idé kan du se effekten av dropout på träningen av en MNIST-sifferklassificerare i [`Dropout.ipynb`](Dropout.ipynb) anteckningsboken. Den snabbar upp träningen och gör att vi kan uppnå högre noggrannhet på färre epoker.

Denna effekt kan förklaras på flera sätt:

 * Det kan betraktas som en slumpmässig störningsfaktor för modellen, som hjälper optimeringen att ta sig ur ett lokalt minimum
 * Det kan betraktas som *implicit medelvärdesbildning av modeller*, eftersom vi kan säga att vi under dropout tränar en något annorlunda modell

> *Vissa säger att när en berusad person försöker lära sig något kommer hen ihåg det bättre nästa morgon än en nykter person, eftersom en hjärna med några funktionsstörda neuroner försöker anpassa sig bättre för att förstå innebörden. Vi har aldrig själva testat om det stämmer eller inte*

## Förhindra överanpassning

En mycket viktig aspekt av djupinlärning är att kunna förhindra [överanpassning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Även om det kan vara frestande att använda en mycket kraftfull modell av ett neuralt nätverk bör vi alltid balansera antalet modellparametrar mot antalet träningsexempel.

> Se till att du förstår begreppet [överanpassning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) som vi introducerade tidigare!

Det finns flera sätt att förhindra överanpassning:

 * Tidig avbrytning -- övervaka kontinuerligt felet på valideringsmängden och avbryt träningen när valideringsfelet börjar öka.
 * Explicit viktförfall / Regularisering -- lägga till ett extra straff i förlustfunktionen för stora absoluta viktvärden, vilket hindrar modellen från att ge mycket instabila resultat
 * Medelvärdesbildning av modeller -- träna flera modeller och sedan beräkna medelvärdet av resultaten. Detta hjälper till att minimera variansen.
 * Dropout (Implicit medelvärdesbildning av modeller)

## Optimerare / träningsalgoritmer

En annan viktig aspekt av träningen är att välja en bra träningsalgoritm. Även om klassisk **gradientnedstigning** är ett rimligt val kan den ibland vara för långsam eller leda till andra problem.

Inom djupinlärning använder vi **stokastisk gradientnedstigning** (SGD), vilket är gradientnedstigning som tillämpas på minibatcher som väljs slumpmässigt från träningsmängden. Vikterna justeras med följande formel:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

Med **momentum-SGD**, behåller vi en del av gradienten från tidigare steg. Det liknar att röra sig någonstans med tröghet och få en knuff i en annan riktning: banan ändras inte omedelbart, utan en del av den ursprungliga rörelsen bevaras. Här introducerar vi en annan vektor v för att representera *hastigheten*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Här anger parametern &gamma; hur mycket vi tar hänsyn till trögheten: &gamma;=0 motsvarar klassisk SGD; &gamma;=1 är en ren rörelseekvation.

### Adam, Adagrad osv.

Eftersom vi i varje lager multiplicerar signalerna med någon matris W<sub>i</sub>, beroende på ||W<sub>i</sub>||, kan gradienten antingen avta och närma sig 0 eller öka utan gräns. Det är kärnan i problemet med exploderande/och försvinnande gradienter.

En lösning på det här problemet är att i ekvationen endast använda gradientens riktning och bortse från dess absoluta värde, det vill säga

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), där ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Den här algoritmen kallas **Adagrad**. Andra algoritmer som använder samma idé är: **RMSProp**, **Adam**

> **Adam** anses vara en mycket effektiv algoritm för många tillämpningar, så om du är osäker på vilken du ska använda – använd Adam.

### Gradientklippning

Gradientklippning är en vidareutveckling av idén ovan. När ||&nabla;&lagran;|| &le; &theta;tar vi hänsyn till den ursprungliga gradienten vid viktoptimeringen, och när ||&nabla;&lagran;|| > &theta; delar vi gradienten med dess norm. Här är &theta; en parameter; i de flesta fall kan vi välja &theta;=1 eller &theta;=10.

### Avklingande inlärningshastighet

Träningens framgång beror ofta på parametern för inlärningshastighet &eta;. Det är logiskt att anta att större värden på &eta; ger snabbare träning, vilket vi vanligtvis vill ha i början av träningen, medan ett mindre värde på &eta; gör att vi kan finjustera nätverket. Därför vill vi i de flesta fall minska &eta; under träningens gång.

Detta kan göras genom att multiplicera &eta; med ett tal (till exempel 0,98) efter varje träningsepok eller genom att använda ett mer komplicerat **schema för inlärningshastigheten**.

## Olika nätverksarkitekturer

Att välja rätt nätverksarkitektur för ditt problem kan vara knepigt. Vanligtvis skulle vi välja en arkitektur som har visat sig fungera för just vår uppgift (eller en liknande). Här är en [bra översikt](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) över neurala nätverksarkitekturer för datorseende.

> Det är viktigt att välja en arkitektur som är tillräckligt kraftfull för det antal träningsexempel vi har. Om vi väljer en alltför kraftfull modell kan det leda till [överanpassning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Ett annat bra sätt är att använda en arkitektur som automatiskt anpassar sig till den komplexitet som krävs. Till viss del är **ResNet** -arkitekturen och **Inception** självanpassande. [Mer om arkitekturer för datorseende](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->