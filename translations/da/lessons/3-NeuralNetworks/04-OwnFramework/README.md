# Introduktion til neurale netværk. Fl lag-perceptron

I det foregående afsnit lærte du om den enkleste neurale netværksmodel – en enkeltlagsperceptron, en lineær klassifikationsmodel med to klasser.

I dette afsnit udvider vi modellen til en mere fleksibel ramme, der gør det muligt at:

* udføre **klassifikation med flere klasser** ud over klassifikation med to klasser
* løse **regressionsproblemer** ud over klassifikation
* adskille klasser, der ikke er lineært adskillelige

Vi udvikler også vores egen modulære ramme i Python, som gør det muligt for os at konstruere forskellige neurale netværksarkitekturer.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalisering af maskinlæring

Lad os begynde med at formalisere maskinlæringsproblemet. Antag, at vi har et træningsdatasæt **X** med etiketter **Y**, og skal bygge en model *f* der giver så præcise forudsigelser som muligt. Forudsigelsernes kvalitet måles ved hjælp af **tabsfunktionen** &lagran;. Følgende tabsfunktioner bruges ofte:

* Til regressionsproblemer, hvor vi skal forudsige et tal, kan vi bruge **absolut fejl** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, eller **kvadreret fejl** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Til klassifikation kan vi måle **0-1-tab**, andelen af forudsigelser, der er forkerte. For almindelig klassifikation med én etiket svarer det til 1 minus nøjagtigheden. Til træning med gradientnedstigning bruges ofte i stedet en differentiabel tabsfunktion som f.eks. **logistisk tab** .

For en perceptron med ét lag blev funktionen *f* defineret som en lineær funktion *f(x)=wx+b* (her *w* er vægtmatricen, *x* er vektoren af inputfunktioner, og *b* er biasvektoren). For forskellige neurale netværksarkitekturer kan denne funktion have en mere kompleks form.

> Ved klassifikation er det ofte ønskeligt, at netværket giver sandsynlighederne for de tilsvarende klasser som output. For at konvertere vilkårlige tal til sandsynligheder (f.eks. for at normalisere outputtet), bruger vi ofte **softmax** funktionen &sigma;, og funktionen *f* bliver til *f(x)=&sigma;(wx+b)*

I definitionen af *f* ovenfor *w* og *b* kaldes **parametre** &theta;=⟨*w,b*⟩. Givet datasættet ⟨**X**,**Y**⟩, kan vi beregne en samlet fejl på hele datasættet som en funktion af parametrene &theta;.

> ✅ **Målet med træning af neurale netværk er at minimere fejlen ved at variere parametrene &theta;**

## Optimering med gradientnedstigning

Der findes en velkendt metode til funktionsoptimering, som kaldes **gradientnedstigning**. Idéen er, at vi kan beregne en afledt (som i det flerdimensionale tilfælde kaldes **gradienten**) af tabsfunktionen med hensyn til parametrene og variere parametrene på en sådan måde, at fejlen bliver mindre. Dette kan formaliseres på følgende måde:

* Initialisér parametrene med nogle tilfældige værdier for w<sup>(0)</sup>, b<sup>(0)</sup>
* Gentag følgende trin mange gange:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Under træningen skal optimeringstrinnene beregnes ud fra hele datasættet (husk, at tabet beregnes som en sum over alle træningseksempler). I praksis bruger vi dog små dele af datasættet, som kaldes **minibatches**, og beregner gradienter ud fra et delmængde af dataene. Da delmængden udvælges tilfældigt hver gang, kaldes metoden **stokastisk gradientnedstigning** (SGD).

## Flere lag i perceptroner og backpropagation

Et netværk med ét lag kan, som vi har set ovenfor, klassificere lineært adskillelige klasser. For at opbygge en mere avanceret model kan vi kombinere flere lag i netværket. Matematisk betyder det, at funktionen *f* får en mere kompleks form og beregnes i flere trin:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Her er &alpha; en **ikke-lineær aktiveringsfunktion**, &sigma; er en softmax-funktion, og parametrene &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Algoritmen for gradientnedstigning forbliver den samme, men det bliver sværere at beregne gradienterne. Ved hjælp af kædereglen kan vi beregne de afledte som følger:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Kædereglen bruges til at beregne tabsfunktionens afledte med hensyn til parametrene.

Bemærk, at den del, der står længst til venstre i alle disse udtryk, er den samme, og derfor kan vi effektivt beregne de afledte ved at starte med tabsfunktionen og gå "baglæns" gennem beregningsgrafen. Denne beregning af gradienten kaldes **backpropagation**, eller 'backprop'; en optimizer som f.eks. gradientnedstigning bruger derefter gradienterne til at opdatere parametrene.

<img alt="compute graph" src="../../../../../translated_images/da/ComputeGraphGrad.4626252c0de03507.webp"/>

> Billede af [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Vi gennemgår backprop i meget større detaljer i vores notebookeksempel.  

## Konklusion

I denne lektion har vi bygget vores eget bibliotek til neurale netværk og brugt det til en simpel todimensional klassifikationsopgave.

## 🚀 Udfordring

I den tilhørende notebook implementerer du din egen ramme til at bygge og træne perceptroner med flere lag. Du får mulighed for at se i detaljer, hvordan moderne neurale netværk fungerer.

Gå videre til [OwnFramework](OwnFramework.ipynb) notebooken, og arbejd dig igennem den.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Gennemgang og selvstudium

Backpropagation er en almindeligt anvendt algoritme inden for AI og ML, som er værd at studere [nærmere](https://wikipedia.org/wiki/Backpropagation)

## [Opgave](lab/README.md)

I denne øvelse skal du bruge den ramme, du byggede i denne lektion, til at løse opgaven med klassifikation af håndskrevne cifre fra MNIST.

* [Vejledning](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->