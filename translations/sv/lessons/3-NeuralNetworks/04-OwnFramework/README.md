# Introduktion till neurala nätverk. Flerskiktsperceptron

I föregående avsnitt lärde du dig om den enklaste neurala nätverksmodellen – en perceptron med ett lager, en linjär modell för klassificering i två klasser.

I det här avsnittet utökar vi modellen till ett mer flexibelt ramverk som gör det möjligt för oss att:

* utföra **klassificering i flera klasser** utöver klassificering i två klasser
* lösa **regressionsproblem** utöver klassificering
* separera klasser som inte är linjärt separerbara

Vi utvecklar också ett eget modulärt ramverk i Python som gör det möjligt för oss att konstruera olika arkitekturer för neurala nätverk.

## [Förkunskapsquiz](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalisering av maskininlärning

Låt oss börja med att formalisera problemet inom maskininlärning. Anta att vi har en träningsdatauppsättning **X** med etiketter **Y**, och behöver bygga en modell *f* som gör så korrekta förutsägelser som möjligt. Förutsägelsernas kvalitet mäts med en **förlustfunktion** &lagran;. Följande förlustfunktioner används ofta:

* För ett regressionsproblem, där vi behöver förutsäga ett tal, kan vi använda **absolutfel** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, eller **kvadratiskt fel** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* För klassificering kan vi mäta **0–1-förlust**, andelen förutsägelser som är felaktiga. För vanlig klassificering med en etikett motsvarar den 1 minus träffsäkerheten. Vid träning med gradientnedstigning används i stället ofta en deriverbar förlustfunktion, till exempel **logistisk förlust** .

För en perceptron med ett lager definierades funktionen *f* som en linjär funktion *f(x)=wx+b* (där *w* är viktmatrisen, *x* är vektorn med indataegenskaper och *b* är biasvektorn). För olika arkitekturer för neurala nätverk kan den här funktionen ha en mer komplex form.

> Vid klassificering är det ofta önskvärt att nätverkets utdata utgörs av sannolikheter för respektive klass. För att omvandla godtyckliga tal till sannolikheter (t.ex. för att normalisera utdata), använder vi ofta **softmax** funktionen &sigma;, och funktionen *f* blir *f(x)=&sigma;(wx+b)*

I definitionen av *f* ovan *w* och *b* kallas **parametrar** &theta;=⟨*w,b*⟩. Givet datauppsättningen ⟨**X**,**Y**⟩, kan vi beräkna det totala felet för hela datauppsättningen som en funktion av parametrarna &theta;.

> ✅ **Målet med träning av neurala nätverk är att minimera felet genom att variera parametrarna &theta;**

## Optimering med gradientnedstigning

Det finns en välkänd metod för funktionsoptimering som kallas **gradientnedstigning**. Idén är att vi kan beräkna en derivata (som i fallet med flera dimensioner kallas **gradient**) av förlustfunktionen med avseende på parametrarna och variera parametrarna så att felet minskar. Detta kan formaliseras på följande sätt:

* Initiera parametrarna med några slumpmässiga värden w<sup>(0)</sup>, b<sup>(0)</sup>
* Upprepa följande steg många gånger:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Under träningen ska optimeringsstegen beräknas med hela datauppsättningen i åtanke (kom ihåg att förlusten beräknas som en summa över alla träningsexempel). I praktiken använder vi dock små delar av datauppsättningen, så kallade **minibatcher**, och beräknar gradienterna utifrån en delmängd av data. Eftersom delmängden väljs slumpmässigt varje gång kallas metoden **stokastisk gradientnedstigning** (SGD).

## Flerskiktsperceptroner och backpropagation

Ett nätverk med ett lager, som vi sett ovan, kan klassificera linjärt separerbara klasser. För att bygga en mer uttrycksfull modell kan vi kombinera flera lager i nätverket. Matematiskt innebär det att funktionen *f* får en mer komplex form och beräknas i flera steg:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Här är &alpha; en **icke-linjär aktiveringsfunktion**, &sigma; är en softmaxfunktion, och parametrarna &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritmen med gradientnedstigning förblir densamma, men det blir svårare att beräkna gradienterna. Med hjälp av kedjeregeln kan vi beräkna derivatorna så här:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Kedjeregeln används för att beräkna derivator av förlustfunktionen med avseende på parametrarna.

Observera att den vänstraste delen av alla dessa uttryck är densamma. Därför kan vi beräkna derivatorna effektivt genom att börja med förlustfunktionen och gå ”bakåt” genom beräkningsgrafen. Denna beräkning av gradienten kallas **backpropagation**, eller ”backprop”; därefter använder en optimerare, till exempel gradientnedstigning, gradienterna för att uppdatera parametrarna.

<img alt="compute graph" src="../../../../../translated_images/sv/ComputeGraphGrad.4626252c0de03507.webp"/>

> Bild av [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Vi går igenom backprop i mycket större detalj i vårt notebook-exempel.  

## Slutsats

I den här lektionen har vi byggt ett eget bibliotek för neurala nätverk och använt det för en enkel klassificeringsuppgift med två dimensioner.

## 🚀 Utmaning

I den tillhörande notebooken implementerar du ett eget ramverk för att bygga och träna flerskiktsperceptroner. Du får se i detalj hur moderna neurala nätverk fungerar.

Gå vidare till [OwnFramework](OwnFramework.ipynb) -notebooken och arbeta igenom den.

## [Efterföreläsningsquiz](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Repetition och självstudier

Backpropagation är en vanlig algoritm inom AI och ML som är värd att studera [mer i detalj](https://wikipedia.org/wiki/Backpropagation)

## [Uppgift](lab/README.md)

I den här laborationen ska du använda ramverket som du konstruerade i den här lektionen för att lösa uppgiften att klassificera handskrivna siffror i MNIST.

* [Instruktioner](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->