# Introduktion til neurale netværk. Flerlagsperceptron

I det forrige afsnit lærte du om den enkleste neurale netværksmodel – enlaget perceptron, en lineær model til klassifikation i to klasser.

I dette afsnit udvider vi modellen til en mere fleksibel ramme, så vi kan:

* udføre **klassifikation i flere klasser** ud over klassifikation i to klasser
* løse **regressionsproblemer** ud over klassifikation
* adskille klasser, der ikke kan adskilles lineært

Vi udvikler også vores egen modulære ramme i Python, som gør det muligt at konstruere forskellige neurale netværksarkitekturer.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalisering af maskinlæring

Lad os begynde med at formalisere maskinlæringsproblemet. Antag, at vi har et træningsdatasæt **X** med etiketter **Y**, og skal bygge en model *f* der giver så præcise forudsigelser som muligt. Forudsigelsernes kvalitet måles ved hjælp af **tabsfunktionen** &lagran;. Følgende tabsfunktioner bruges ofte:

* Til et regressionsproblem, hvor vi skal forudsige et tal, kan vi bruge **absolut fejl** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, eller **kvadratisk fejl** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Til klassifikation bruger vi **0-1-tab** (som i bund og grund er det samme som **modellens nøjagtighed** for modellen), eller **logistisk tab**.

For enlaget perceptron blev funktionen *f* defineret som en lineær funktion *f(x)=wx+b* (hvor *w* er vægtmatricen, *x* er vektoren med inputfunktioner, og *b* er biasvektoren). For forskellige neurale netværksarkitekturer kan denne funktion have en mere kompleks form.

> I forbindelse med klassifikation er det ofte ønskeligt, at netværket giver sandsynlighederne for de tilsvarende klasser som output. For at omdanne vilkårlige tal til sandsynligheder (f.eks. for at normalisere outputtet), bruger vi ofte **softmax-** funktionen &sigma;, og funktionen *f* bliver til *f(x)=&sigma;(wx+b)*

I definitionen af *f* ovenfor *w* og *b* kaldes **parametre** &theta;=⟨*w,b*⟩. Givet datasættet ⟨**X**,**Y**⟩, kan vi beregne den samlede fejl på hele datasættet som en funktion af parametrene &theta;.

> ✅ **Målet med træning af neurale netværk er at minimere fejlen ved at variere parametrene &theta;**

## Optimering med gradientnedstigning

Der findes en velkendt metode til funktionsoptimering, som kaldes **gradientnedstigning**. Ideen er, at vi kan beregne en afledt (i det flerdimensionelle tilfælde kaldet **gradienten**) af tabsfunktionen med hensyn til parametrene og variere parametrene på en sådan måde, at fejlen mindskes. Dette kan formuleres således:

* Initialisér parametrene med nogle tilfældige værdier for w<sup>(0)</sup>, b<sup>(0)</sup>
* Gentag følgende trin mange gange:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Under træningen skal optimeringstrinnene beregnes ud fra hele datasættet (husk, at tabet beregnes som en sum over alle træningseksempler). I praksis bruger vi dog små dele af datasættet, som kaldes **minibatches**, og beregner gradienter ud fra et delmængde af dataene. Da delmængden udvælges tilfældigt hver gang, kaldes metoden **stokastisk gradientnedstigning** (SGD).

## Flerlagsperceptroner og backpropagation

Som vi har set ovenfor, kan et netværk med ét lag klassificere lineært adskillelige klasser. For at bygge en mere avanceret model kan vi kombinere flere lag i netværket. Matematisk betyder det, at funktionen *f* får en mere kompleks form og beregnes i flere trin:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Her er &alpha; en **ikke-lineær aktiveringsfunktion**, &sigma; er en softmax-funktion, og parametrene &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradientnedstigningsalgoritmen forbliver den samme, men det bliver vanskeligere at beregne gradienter. Ved hjælp af kædedifferentiationsreglen kan vi beregne de afledte således:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Kædedifferentiationsreglen bruges til at beregne tabsfunktionens afledte med hensyn til parametrene.

Bemærk, at det led, der står længst til venstre i alle disse udtryk, er det samme, og derfor kan vi effektivt beregne de afledte med udgangspunkt i tabsfunktionen og gå "baglæns" gennem beregningsgrafen. Derfor kaldes metoden til træning af en flerlagsperceptron **backpropagation**, eller 'backprop'.

<img alt="compute graph" src="../../../../../translated_images/da/ComputeGraphGrad.4626252c0de03507.webp"/>

> Billede af [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Vi gennemgår backprop i langt flere detaljer i vores notebookeksempel.  

## Konklusion

I denne lektion har vi bygget vores eget bibliotek til neurale netværk og brugt det til en simpel todimensional klassifikationsopgave.

## 🚀 Udfordring

I den tilhørende notebook implementerer du din egen ramme til at bygge og træne flerlagsperceptroner. Du får mulighed for at se i detaljer, hvordan moderne neurale netværk fungerer.

Gå videre til [OwnFramework](OwnFramework.ipynb) -notebooken, og arbejd dig igennem den.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Gennemgang og selvstudium

Backpropagation er en almindeligt anvendt algoritme inden for AI og ML, som er værd at studere [mere indgående](https://wikipedia.org/wiki/Backpropagation)

## [Opgave](lab/README.md)

I denne øvelse skal du bruge den ramme, du konstruerede i denne lektion, til at løse opgaven med klassifikation af håndskrevne cifre fra MNIST.

* [Instruktioner](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->