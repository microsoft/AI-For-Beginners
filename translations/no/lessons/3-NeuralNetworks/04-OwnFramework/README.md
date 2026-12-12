# Introduksjon til nevrale nettverk. Flerlagsperceptron

I forrige del lærte du om den enkleste nevrale nettverksmodellen – en perceptron med ett lag, en lineær modell for klassifisering i to klasser.

I denne delen utvider vi modellen til et mer fleksibelt rammeverk, slik at vi kan:

* utføre **klassifisering i flere klasser** i tillegg til klassifisering i to klasser
* løse **regresjonsproblemer** i tillegg til klassifisering
* skille mellom klasser som ikke er lineært separerbare

Vi skal også utvikle vårt eget modulære rammeverk i Python, som gjør det mulig å konstruere ulike nevrale nettverksarkitekturer.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalisering av maskinlæring

La oss begynne med å formalisere maskinlæringsproblemet. Anta at vi har et treningsdatasett **X** med etiketter **Y**, og at vi skal bygge en modell *f* som gir så nøyaktige prediksjoner som mulig. Prediksjonenes kvalitet måles med **tapsfunksjonen** &lagran;. Følgende tapsfunksjoner brukes ofte:

* For et regresjonsproblem, der vi skal predikere et tall, kan vi bruke **absolutt feil** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, eller **kvadratisk feil** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* For klassifisering bruker vi **0–1-tap** (som i hovedsak er det samme som **nøyaktigheten** til modellen), eller **logistisk tap**.

For en perceptron med ett lag ble funksjonen *f* definert som en lineær funksjon *f(x)=wx+b* (der *w* er vektmatrisen, *x* er vektoren med inndatafunksjoner, og *b* er skjevhetsvektoren). For ulike nevrale nettverksarkitekturer kan denne funksjonen ha en mer kompleks form.

> Ved klassifisering er det ofte ønskelig at nettverket gir sannsynligheter for de tilhørende klassene som utdata. For å konvertere vilkårlige tall til sannsynligheter (f.eks. for å normalisere utdataene), bruker vi ofte **softmax** funksjonen &sigma;, og funksjonen *f* blir *f(x)=&sigma;(wx+b)*

I definisjonen av *f* ovenfor *w* og *b* kalles **parametere** &theta;=⟨*w,b*⟩. Gitt datasettet ⟨**X**,**Y**⟩, kan vi beregne den samlede feilen på hele datasettet som en funksjon av parameterne &theta;.

> ✅ **Målet med trening av nevrale nettverk er å minimere feilen ved å variere parameterne &theta;**

## Optimalisering med gradientnedstigning

Det finnes en velkjent metode for funksjonsoptimalisering som kalles **gradientnedstigning**. Ideen er at vi kan beregne en derivasjon (som i flere dimensjoner kalles **gradienten**) til tapsfunksjonen med hensyn på parameterne, og variere parameterne slik at feilen reduseres. Dette kan formaliseres slik:

* Initialiser parameterne med noen tilfeldige verdier for w<sup>(0)</sup>, b<sup>(0)</sup>
* Gjenta følgende trinn mange ganger:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Under trening skal optimaliseringstrinnene beregnes med hele datasettet (husk at tapet beregnes som en sum over alle treningseksemplene). I praksis bruker vi imidlertid små deler av datasettet, kalt **minibatcher**, og beregner gradientene basert på et delsett av dataene. Fordi delsettet trekkes tilfeldig hver gang, kalles denne metoden **stokastisk gradientnedstigning** (SGD).

## Flerlagsperceptroner og tilbakepropagering

Et nettverk med ett lag kan, som vi har sett ovenfor, klassifisere lineært separerbare klasser. For å bygge en rikere modell kan vi kombinere flere lag i nettverket. Matematisk betyr det at funksjonen *f* får en mer kompleks form og beregnes i flere trinn:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Her er &alpha; en **ikke-lineær aktiveringsfunksjon**, &sigma; er en softmax-funksjon, og parameterne &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritmen for gradientnedstigning forblir den samme, men det blir vanskeligere å beregne gradientene. Ved hjelp av kjerneregelen kan vi beregne deriverte slik:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Kjerneregelen brukes til å beregne deriverte av tapsfunksjonen med hensyn på parameterne.

Merk at det ytterste leddet til venstre i alle disse uttrykkene er det samme. Derfor kan vi effektivt beregne de deriverte ved å starte med tapsfunksjonen og gå «bakover» gjennom beregningsgrafen. Metoden for å trene en flerlagsperceptron kalles derfor **tilbakepropagering**, eller «backprop».

<img alt="compute graph" src="../../../../../translated_images/no/ComputeGraphGrad.4626252c0de03507.webp"/>

> Bilde av [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Vi går grundigere gjennom backprop i eksempelet i notatboken vår.  

## Konklusjon

I denne leksjonen har vi bygget vårt eget bibliotek for nevrale nettverk og brukt det til en enkel todimensjonal klassifiseringsoppgave.

## 🚀 Utfordring

I den tilhørende notatboken skal du implementere ditt eget rammeverk for å bygge og trene flerlagsperceptroner. Du får se i detalj hvordan moderne nevrale nettverk fungerer.

Gå videre til [OwnFramework](OwnFramework.ipynb) -notatboken og jobb deg gjennom den.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Repetisjon og selvstudium

Tilbakepropagering er en vanlig algoritme som brukes innen KI og maskinlæring, og den er verdt å studere [grundigere](https://wikipedia.org/wiki/Backpropagation)

## [Oppgave](lab/README.md)

I denne laboratorieoppgaven skal du bruke rammeverket du bygget i denne leksjonen til å løse klassifisering av håndskrevne sifre fra MNIST.

* [Instruksjoner](lab/README.md)
* [Notatbok](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->