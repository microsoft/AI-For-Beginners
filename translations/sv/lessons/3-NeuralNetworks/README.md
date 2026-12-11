# Introduktion till neurala nätverk

![Sammanfattning av innehållet om neurala nätverk i en klotterillustration](../../../../translated_images/sv/ai-neuralnetworks.1c687ae40bc86e83.webp)

Som vi diskuterade i introduktionen är ett av sätten att uppnå intelligens att träna en **datormodell** eller en **artificiell hjärna**. Sedan mitten av 1900-talet har forskare prövat olika matematiska modeller, tills detta tillvägagångssätt under de senaste åren visat sig vara mycket framgångsrikt. Sådana matematiska modeller av hjärnan kallas **neurala nätverk**.

> Ibland kallas neurala nätverk för *artificiella neurala nätverk*, ANN, för att visa att vi talar om modeller och inte verkliga nätverk av neuroner.

## Maskininlärning

Neurala nätverk är en del av ett större område som kallas **maskininlärning**, vars mål är att använda data för att träna datormodeller som kan lösa problem. Maskininlärning utgör en stor del av artificiell intelligens, men vi behandlar inte klassisk maskininlärning i den här läroplanen.

> Besök vår separata läroplan **[Maskininlärning för nybörjare](http://github.com/microsoft/ml-for-beginners)** för att lära dig mer om klassisk maskininlärning.

Inom maskininlärning utgår vi från att vi har en datamängd med exempel **X**, och motsvarande utdatavärden **Y**. Exempel är ofta N-dimensionella vektorer som består av **egenskaper**, och utdata kallas **etiketter**.

Vi kommer att ta upp de två vanligaste problemen inom maskininlärning:

* **Klassificering**, där vi behöver klassificera ett indat objekt i en eller flera klasser.
* **Regression**, där vi behöver förutsäga ett numeriskt värde för vart och ett av indataexemplen.

> När indata och utdata representeras som tensorer är indatamängden en matris med storleken M&times;N, där M är antalet exempel och N är antalet egenskaper. Utdatamängden Y är en vektor med storleken M.

I den här läroplanen fokuserar vi enbart på neurala nätverksmodeller.

## En modell av en neuron

Från biologin vet vi att hjärnan består av nervceller (neuroner), som var och en har flera ”indata” (dendriter) och en enda ”utdata” (axon). Både dendriter och axoner kan leda elektriska signaler, och förbindelserna mellan dem – så kallade synapser – kan ha varierande grad av ledningsförmåga, som regleras av signalsubstanser.

![Modell av en neuron](../../../../translated_images/sv/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Modell av en neuron](../../../../translated_images/sv/artneuron.1a5daa88d20ebe6f.webp)
----|----
Verklig neuron *([Bild](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) från Wikipedia)* | Artificiell neuron *(Bild av författaren)*

Den enklaste matematiska modellen av en neuron innehåller alltså flera indata X<sub>1</sub>, ..., X<sub>N</sub> och en utdata Y samt en serie vikter W<sub>1</sub>, ..., W<sub>N</sub>. En utdata beräknas så här:

<img src="../../../../translated_images/sv/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

där f är någon icke-linjär **aktiveringsfunktion**.

> Tidiga modeller av neuroner beskrevs i den klassiska artikeln [En logisk kalkyl av de idéer som finns inneboende i nervaktivitet](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) av Warren McCullock och Walter Pitts från 1943. Donald Hebb föreslog i sin bok ”[Beteendets organisation: en neuropsykologisk teori](https://books.google.com/books?id=VNetYrB8EBoC)” hur sådana nätverk kan tränas.

## I det här avsnittet

I det här avsnittet lär vi oss om:
* [Perceptron](03-Perceptron/README.md), en av de tidigaste modellerna av neurala nätverk för klassificering i två klasser
* [Flernivånätverk](04-OwnFramework/README.md) med tillhörande notebook [hur vi bygger vårt eget ramverk](04-OwnFramework/OwnFramework.ipynb)
* [Ramverk för neurala nätverk](05-Frameworks/README.md), med dessa notebook-filer: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) och [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Överanpassning](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->