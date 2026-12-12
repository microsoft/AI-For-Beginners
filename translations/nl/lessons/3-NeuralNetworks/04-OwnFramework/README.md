# Inleiding tot neurale netwerken. Meerlagige perceptron

In de vorige sectie heb je kennisgemaakt met het eenvoudigste neurale netwerkmodel: eenlagige perceptron, een lineair classificatiemodel voor twee klassen.

In deze sectie breiden we dit model uit tot een flexibeler raamwerk, waarmee we het volgende kunnen:

* uitvoeren **classificatie met meerdere klassen** naast classificatie met twee klassen
* oplossen **regressieproblemen** naast classificatie
* klassen scheiden die niet lineair scheidbaar zijn

We ontwikkelen ook ons eigen modulaire raamwerk in Python, waarmee we verschillende neurale-netwerkarchitecturen kunnen opzetten.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Formalisering van machinaal leren

Laten we beginnen met het formaliseren van het probleem van machinaal leren. Stel dat we een trainingsdataset hebben **X** met labels **Y**, en dat we een model moeten bouwen *f* dat zo nauwkeurig mogelijke voorspellingen doet. De kwaliteit van de voorspellingen wordt gemeten met de **verliesfunctie** &lagran;. De volgende verliesfuncties worden vaak gebruikt:

* Voor een regressieprobleem, waarbij we een getal moeten voorspellen, kunnen we de **absolute fout** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, of de **kwadratische fout** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Voor classificatie gebruiken we het **0-1-verlies** (dat in wezen hetzelfde is als de **nauwkeurigheid** van het model), of het **logistische verlies**.

Voor de eenlagige perceptron werd de functie *f* gedefinieerd als een lineaire functie *f(x)=wx+b* (hierbij *w* is de gewichtsmatrix, *x* is de vector met invoerkenmerken en *b* is de biasvector). Voor verschillende neurale-netwerkarchitecturen kan deze functie een complexere vorm aannemen.

> Bij classificatie is het vaak wenselijk dat het netwerk als uitvoer kansen voor de bijbehorende klassen geeft. Om willekeurige getallen om te zetten in kansen (bijvoorbeeld om de uitvoer te normaliseren), gebruiken we vaak de **softmax** functie &sigma;, en wordt de functie *f* als volgt *f(x)=&sigma;(wx+b)*

In de definitie van *f* hierboven *w* en *b* genoemd **parameters** &theta;=⟨*w,b*⟩. Gegeven de dataset ⟨**X**,**Y**⟩, kunnen we de totale fout over de hele dataset berekenen als functie van de parameters &theta;.

> ✅ **Het doel van het trainen van een neuraal netwerk is om de fout te minimaliseren door de parameters aan te passen &theta;**

## Optimalisatie met gradiëntafdaling

Er bestaat een bekende methode voor functieoptimalisatie, genaamd **gradiëntafdaling**. Het idee is dat we een afgeleide kunnen berekenen (in het multidimensionale geval de **gradiënt**) van de verliesfunctie ten opzichte van de parameters, en de parameters zo aanpassen dat de fout afneemt. Dit kunnen we als volgt formaliseren:

* Initialiseer de parameters met willekeurige waarden voor w<sup>(0)</sup>, b<sup>(0)</sup>
* Herhaal de volgende stap meerdere keren:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Tijdens het trainen worden de optimalisatiestappen berekend op basis van de volledige dataset (bedenk dat het verlies wordt berekend als de som over alle trainingsvoorbeelden). In de praktijk gebruiken we echter kleine delen van de dataset, die **minibatches**, worden genoemd, en berekenen we de gradiënten op basis van een deelverzameling van de gegevens. Omdat deze deelverzameling telkens willekeurig wordt gekozen, heet deze methode **stochastische gradiëntafdaling** (SGD).

## Meerlagige perceptrons en backpropagation

Zoals we hierboven hebben gezien, kan een netwerk met één laag klassen classificeren die lineair scheidbaar zijn. Om een rijker model te bouwen, kunnen we meerdere netwerklagen combineren. Wiskundig betekent dit dat de functie *f* een complexere vorm krijgt en in meerdere stappen wordt berekend:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Hierbij &alpha; is **een niet-lineaire activeringsfunctie**, &sigma; is een softmax-functie, en de parameters zijn &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Het gradiëntafdaling-algoritme blijft hetzelfde, maar het berekenen van de gradiënten wordt moeilijker. Met de kettingregel kunnen we de afgeleiden als volgt berekenen:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ De kettingregel wordt gebruikt om de afgeleiden van de verliesfunctie ten opzichte van de parameters te berekenen.

Merk op dat het meest linkse deel van al deze uitdrukkingen hetzelfde is. We kunnen de afgeleiden dus efficiënt berekenen door bij de verliesfunctie te beginnen en achterwaarts door de berekeningsgraaf te werken. Daarom wordt de methode voor het trainen van een meerlagige perceptron **backpropagation**, ofwel 'backprop' genoemd.

<img alt="compute graph" src="../../../../../translated_images/nl/ComputeGraphGrad.4626252c0de03507.webp"/>

> Afbeelding van [Dmitry Soshnikov](http://soshnikov.com)

> ✅ We behandelen backprop in ons notebookvoorbeeld veel uitgebreider.  

## Conclusie

In deze les hebben we onze eigen neurale-netwerkbibliotheek gebouwd en gebruikt voor een eenvoudige classificatietaak in twee dimensies.

## 🚀 Uitdaging

In het bijbehorende notebook implementeer je je eigen raamwerk voor het bouwen en trainen van meerlagige perceptrons. Je kunt in detail zien hoe moderne neurale netwerken werken.

Ga verder naar het [OwnFramework](OwnFramework.ipynb) -notebook en doorloop de opdrachten.

## [Quiz na afloop van de les](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Herhaling en zelfstudie

Backpropagation is een veelgebruikt algoritme in AI en ML dat het bestuderen waard is [in meer detail](https://wikipedia.org/wiki/Backpropagation)

## [Opdracht](lab/README.md)

In dit practicum gebruik je het raamwerk dat je in deze les hebt gebouwd om handgeschreven cijfers uit de MNIST-dataset te classificeren.

* [Instructies](lab/README.md)
* [Notebook](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->