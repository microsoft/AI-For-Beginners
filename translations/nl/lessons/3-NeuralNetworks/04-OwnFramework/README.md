# Inleiding tot neurale netwerken: meerlagige perceptron

In het vorige gedeelte heb je kennisgemaakt met het eenvoudigste neurale netwerkmodel: het perceptron met één laag, een lineair classificatiemodel voor twee klassen.

In dit gedeelte breiden we dit model uit tot een flexibeler raamwerk, waarmee we:

* uitvoeren **classificatie met meerdere klassen** naast classificatie met twee klassen
* oplossen **regressieproblemen** naast classificatie
* klassen scheiden die niet lineair scheidbaar zijn

We ontwikkelen ook ons eigen modulaire raamwerk in Python, waarmee we verschillende neurale-netwerkarchitecturen kunnen opbouwen.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalisering van machine learning

Laten we beginnen met het formaliseren van het machinelearningprobleem. Stel dat we een trainingsdataset **X** met labels **Y**, hebben en een model moeten bouwen *f* dat zo nauwkeurig mogelijke voorspellingen doet. De kwaliteit van de voorspellingen wordt gemeten met de **verliesfunctie** &lagran;. De volgende verliesfuncties worden vaak gebruikt:

* Voor een regressieprobleem, waarbij we een getal moeten voorspellen, kunnen we **de absolute fout** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, of **de kwadratische fout** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Voor classificatie kunnen we de **0-1-verliesfunctie**, meten: het aandeel voorspellingen dat onjuist is. Bij gewone classificatie met één label is dit gelijk aan 1 minus de nauwkeurigheid. Voor training met gradiëntafdaling wordt doorgaans een differentieerbare verliesfunctie gebruikt, zoals de **logistische verliesfunctie** in plaats daarvan.

Bij een perceptron met één laag werd de functie *f* gedefinieerd als een lineaire functie *f(x)=wx+b* (waarbij *w* de gewichtsmatrix is, *x* de vector met invoerkenmerken is en *b* de biasvector is). Bij verschillende neurale-netwerkarchitecturen kan deze functie een complexere vorm aannemen.

> Bij classificatie is het vaak wenselijk dat de uitvoer van het netwerk de kansen op de bijbehorende klassen geeft. Om willekeurige getallen om te zetten in kansen (bijvoorbeeld om de uitvoer te normaliseren), gebruiken we vaak de **softmaxfunctie** en &sigma;, waarna de functie *f* wordt *f(x)=&sigma;(wx+b)*

In de definitie van *f* hierboven *w* en *b* worden **parameters** &theta;=⟨*w,b*⟩. Gegeven de dataset ⟨**X**,**Y**⟩, kunnen we de totale fout op de hele dataset berekenen als functie van de parameters &theta;.

> ✅ **Het doel van het trainen van een neuraal netwerk is de fout te minimaliseren door de parameters aan te passen &theta;**

## Optimalisatie met gradiëntafdaling

Er bestaat een bekende methode voor functieoptimalisatie, genaamd **gradiëntafdaling**. Het idee is dat we een afgeleide kunnen berekenen (in het meerdimensionale geval de **gradiënt**) van de verliesfunctie ten opzichte van de parameters, en de parameters zo kunnen aanpassen dat de fout afneemt. Dit kunnen we als volgt formaliseren:

* Initialiseer de parameters met willekeurige waarden w<sup>(0)</sup>, b<sup>(0)</sup>
* Herhaal de volgende stap vele malen:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Tijdens de training zouden de optimalisatiestappen moeten worden berekend op basis van de volledige dataset (onthoud dat de verliesfunctie wordt berekend als een som over alle trainingsvoorbeelden). In de praktijk nemen we echter kleine delen van de dataset, genaamd **minibatches**, en berekenen we gradiënten op basis van een deelverzameling van de gegevens. Omdat deze deelverzameling telkens willekeurig wordt gekozen, heet deze methode **stochastische gradiëntafdaling** (SGD).

## Meerlagige perceptrons en backpropagation

Zoals we hierboven hebben gezien, kan een netwerk met één laag klassen classificeren die lineair scheidbaar zijn. Om een rijker model op te bouwen, kunnen we meerdere lagen van het netwerk combineren. Wiskundig betekent dit dat de functie *f* een complexere vorm krijgt en in meerdere stappen wordt berekend:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Hier is &alpha; een **niet-lineaire activeringsfunctie**, &sigma; een softmaxfunctie, en de parameters &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Het algoritme voor gradiëntafdaling blijft hetzelfde, maar het berekenen van de gradiënten wordt lastiger. Met de kettingregel kunnen we de afgeleiden als volgt berekenen:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ De kettingregel wordt gebruikt om de afgeleiden van de verliesfunctie ten opzichte van de parameters te berekenen.

Merk op dat het meest linkse deel van al deze uitdrukkingen hetzelfde is. We kunnen de afgeleiden dus efficiënt berekenen door te beginnen bij de verliesfunctie en achterwaarts door de computationele graaf te gaan. Deze berekening van de gradiënt heet **backpropagation**, of 'backprop'; een optimizer zoals gradiëntafdaling gebruikt de gradiënten vervolgens om de parameters bij te werken.

<img alt="compute graph" src="../../../../../translated_images/nl/ComputeGraphGrad.4626252c0de03507.webp"/>

> Afbeelding van [Dmitry Soshnikov](http://soshnikov.com)

> ✅ We behandelen backprop in ons notebookvoorbeeld veel uitgebreider.  

## Conclusie

In deze les hebben we onze eigen bibliotheek voor neurale netwerken gebouwd en die gebruikt voor een eenvoudige classificatietaak met twee dimensies.

## 🚀 Uitdaging

In het bijbehorende notebook implementeer je je eigen raamwerk voor het bouwen en trainen van meerlagige perceptrons. Je kunt daar in detail zien hoe moderne neurale netwerken werken.

Ga verder naar het [OwnFramework](OwnFramework.ipynb) -notebook en werk het door.

## [Quiz na afloop van de les](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Herhaling en zelfstudie

Backpropagation is een veelgebruikt algoritme in AI en ML dat de moeite waard is om [nader te bestuderen](https://wikipedia.org/wiki/Backpropagation)

## [Opdracht](lab/README.md)

In dit practicum gebruik je het raamwerk dat je in deze les hebt gemaakt om handgeschreven cijfers uit MNIST te classificeren.

* [Instructies](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->