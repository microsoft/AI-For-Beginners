# Introduksjon til nevrale nettverk. Flerlagsperseptron

I forrige del lærte du om den enkleste nevrale nettverksmodellen – en enlaget perseptron, en lineær klassifiseringsmodell for to klasser.

I denne delen skal vi utvide denne modellen til et mer fleksibelt rammeverk, slik at vi kan:

* utføre **flerklasseklassifisering** i tillegg til klassifisering i to klasser
* løse **regresjonsproblemer** i tillegg til klassifisering
* skille mellom klasser som ikke er lineært separerbare

Vi skal også utvikle vårt eget modulære rammeverk i Python, slik at vi kan konstruere ulike nevrale nettverksarkitekturer.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalisering av maskinlæring

La oss begynne med å formalisere maskinlæringsproblemet. Anta at vi har et treningsdatasett **X** med etiketter **Y**, og at vi må bygge en modell *f* som gir så nøyaktige prediksjoner som mulig. Kvaliteten på prediksjonene måles ved hjelp av **tapsfunksjonen** &lagran;. Følgende tapsfunksjoner brukes ofte:

* For et regresjonsproblem, der vi må forutsi et tall, kan vi bruke **absolutt feil** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, eller **kvadratisk feil** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* For klassifisering kan vi måle **0-1-tap**, andelen prediksjoner som er feil. For vanlig klassifisering med én etikett tilsvarer dette 1 minus nøyaktigheten. For å trene med gradientnedstigning brukes vanligvis et deriverbart tap, for eksempel **logistisk tap** , i stedet.

For en enlaget perseptron var funksjonen *f* definert som en lineær funksjon *f(x)=wx+b* (der *w* er vektmatrisen, *x* er vektoren med inndatafunksjoner, og *b* er skjevhetsvektoren). For ulike nevrale nettverksarkitekturer kan denne funksjonen ha en mer kompleks form.

> Ved klassifisering er det ofte ønskelig at nettverket gir sannsynligheter for de tilsvarende klassene som utdata. For å konvertere vilkårlige tall til sannsynligheter (for eksempel ved å normalisere utdataene), bruker vi ofte **softmax** -funksjonen &sigma;, og funksjonen *f* blir *f(x)=&sigma;(wx+b)*

I definisjonen av *f* ovenfor, *w* og *b* kalles **parametere** &theta;=⟨*w,b*⟩. Gitt datasettet ⟨**X**,**Y**⟩, kan vi beregne en samlet feil for hele datasettet som en funksjon av parametrene &theta;.

> ✅ **Målet med trening av nevrale nettverk er å minimere feilen ved å variere parametrene &theta;**

## Optimalisering med gradientnedstigning

Det finnes en velkjent metode for funksjonsoptimalisering som kalles **gradientnedstigning**. Ideen er at vi kan beregne en derivert (som i det flerdimensjonale tilfellet kalles **gradient**) av tapsfunksjonen med hensyn på parametrene, og variere parametrene slik at feilen blir mindre. Dette kan formaliseres slik:

* Initialiser parametrene med noen tilfeldige verdier w<sup>(0)</sup>, b<sup>(0)</sup>
* Gjenta følgende trinn mange ganger:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Under trening skal optimaliseringstrinnene beregnes med hele datasettet i betraktning (husk at tapet beregnes som en sum over alle treningsprøvene). I praksis tar vi imidlertid små deler av datasettet som kalles **minibatcher**, og beregner gradienter basert på et delsett av dataene. Fordi delsettet velges tilfeldig hver gang, kalles denne metoden **stokastisk gradientnedstigning** (SGD).

## Flerlagsperseptroner og bakoverpropagering

Et enlaget nettverk kan, som vi har sett ovenfor, klassifisere lineært separerbare klasser. For å bygge en mer uttrykksfull modell kan vi kombinere flere lag i nettverket. Matematisk betyr det at funksjonen *f* får en mer kompleks form og beregnes i flere trinn:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Her er &alpha; en **ikke-lineær aktiveringsfunksjon**, &sigma; en softmax-funksjon, og parametrene &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradientnedstigningsalgoritmen ville vært den samme, men det ville vært vanskeligere å beregne gradientene. Ved hjelp av kjerneregelen for derivasjon kan vi beregne de deriverte slik:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Kjerneregelen for derivasjon brukes til å beregne deriverte av tapsfunksjonen med hensyn på parametrene.

Merk at den venstre delen av alle disse uttrykkene er den samme, og derfor kan vi effektivt beregne deriverte med utgangspunkt i tapsfunksjonen og gå «bakover» gjennom beregningsgrafen. Denne gradientberegningen kalles **bakoverpropagering**, eller «backprop»; en optimaliseringsalgoritme som gradientnedstigning bruker deretter gradientene til å oppdatere parametrene.

<img alt="compute graph" src="../../../../../translated_images/no/ComputeGraphGrad.4626252c0de03507.webp"/>

> Bilde av [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Vi går gjennom backprop mye mer detaljert i notebook-eksempelet vårt.  

## Konklusjon

I denne leksjonen har vi bygget vårt eget bibliotek for nevrale nettverk, og brukt det til en enkel todimensjonal klassifiseringsoppgave.

## 🚀 Utfordring

I den tilhørende notebooken implementerer du ditt eget rammeverk for å bygge og trene flerlagsperseptroner. Du får se i detalj hvordan moderne nevrale nettverk fungerer.

Gå videre til [OwnFramework](OwnFramework.ipynb) -notebooken og arbeid deg gjennom den.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Repetisjon og selvstudium

Bakoverpropagering er en vanlig algoritme som brukes innen KI og maskinlæring, og som er verdt å studere [nærmere](https://wikipedia.org/wiki/Backpropagation)

## [Oppgave](lab/README.md)

I denne laboratorieoppgaven skal du bruke rammeverket du bygget i denne leksjonen til å løse oppgaven med å klassifisere håndskrevne sifre fra MNIST.

* [Instruksjoner](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->