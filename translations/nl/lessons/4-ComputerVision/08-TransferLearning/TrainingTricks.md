# Trucs voor het trainen van deep learning

Naarmate neurale netwerken dieper worden, wordt het trainingsproces steeds uitdagender. Een groot probleem is het zogenaamde [verdwijnende gradiënten](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) of [exploderende gradiënten](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Dit artikel](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) geeft een goede introductie tot deze problemen.

Om het trainen van diepe netwerken efficiënter te maken, kunnen enkele technieken worden toegepast.

## Waarden binnen een redelijk bereik houden

Om numerieke berekeningen stabieler te maken, willen we ervoor zorgen dat alle waarden in ons neurale netwerk binnen een redelijke schaal blijven, doorgaans [-1..1] of [0..1]. Dit is geen zeer strikte eis, maar bij berekeningen met drijvende-kommagetallen kunnen waarden van verschillende grootte niet nauwkeurig samen worden bewerkt. Als we bijvoorbeeld 10<sup>-10</sup> en 10<sup>10</sup>optellen, krijgen we waarschijnlijk 10<sup>10</sup>, omdat de kleinere waarde wordt ‘omgezet’ naar dezelfde orde als de grotere waarde, waardoor de mantisse verloren gaat.

De meeste activatiefuncties hebben niet-lineariteiten rond [-1..1]en daarom is het zinvol om alle invoergegevens te schalen naar [-1..1] of [0..1] bereik.

## Gewichten initialiseren

Idealiter willen we dat de waarden na doorgang door de netwerklagen binnen hetzelfde bereik blijven. Daarom is het belangrijk om de gewichten zo te initialiseren dat de verdeling van de waarden behouden blijft.

Een normale verdeling **N(0,1)** is geen goed idee, want als we *n* invoerwaarden hebben, is de standaardafwijking van de uitvoer *&radic;n*, en springen de waarden waarschijnlijk buiten het [0..1] bereik.

De volgende initialisatiemethoden worden vaak gebruikt:

 * Uniforme verdeling -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** garandeert dat voor invoerwaarden met een gemiddelde van nul en een standaardafwijking van 1 hetzelfde gemiddelde en dezelfde/standaardafwijking behouden blijven
 * **N(0,&radic;2/(n_in+n_out))** -- de zogenaamde **Xavier-initialisatie** (`glorot`), die helpt om de signalen binnen bereik te houden tijdens zowel de voorwaartse als de achterwaartse propagatie

## Batchnormalisatie

Zelfs met een goede initialisatie van de gewichten kunnen deze tijdens de training willekeurig groot of klein worden, waardoor signalen buiten het juiste bereik komen. We kunnen signalen weer binnen bereik brengen met een van de **normalisatie** technieken. Er zijn er verschillende (Weight Normalization, Layer Normalization), maar Batch Normalization wordt het vaakst gebruikt.

Het idee van **batchnormalisatie** is om rekening te houden met alle waarden in de minibatch en normalisatie uit te voeren (dat wil zeggen: het gemiddelde aftrekken en delen door de standaardafwijking) op basis van die waarden. Dit wordt geïmplementeerd als een netwerklaag die deze normalisatie toepast nadat de gewichten zijn toegepast, maar vóór de activatiefunctie. Daardoor zien we waarschijnlijk een hogere uiteindelijke nauwkeurigheid en verloopt de training sneller.

Hier vind je het [oorspronkelijke artikel](https://arxiv.org/pdf/1502.03167.pdf) over batchnormalisatie, de [uitleg op Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization)en [een goede inleidende blogpost](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (en de [Russische versie](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** is een interessante techniek waarbij tijdens de training een bepaald percentage willekeurige neuronen wordt verwijderd. Dit wordt ook geïmplementeerd als een laag met één parameter (het percentage neuronen dat moet worden verwijderd, doorgaans 10%-50%), en tijdens de training worden willekeurige elementen van de invoervector op nul gezet voordat deze naar de volgende laag wordt doorgegeven.

Hoewel dit misschien een vreemd idee lijkt, kun je het effect van dropout op de training van een MNIST-classificatiemodel voor cijfers zien in het [`Dropout.ipynb`](Dropout.ipynb) notebook. Het versnelt de training en stelt ons in staat om met minder trainingsepochs een hogere nauwkeurigheid te bereiken.

Dit effect kan op verschillende manieren worden verklaard:

 * Je kunt het zien als een willekeurige schok voor het model, waardoor de optimalisatie uit een lokaal minimum wordt gehaald
 * Je kunt het zien als *impliciete modelmiddeling*, omdat we kunnen zeggen dat we tijdens dropout een iets ander model trainen

> *Sommigen zeggen dat wanneer een dronken persoon iets probeert te leren, hij zich dat de volgende ochtend beter zal herinneren dan een nuchter persoon, omdat een brein met enkele niet-functionerende neuronen zich beter aanpast om de betekenis te vatten. We hebben zelf nooit getest of dit waar is*

## Overfitting voorkomen

Een van de zeer belangrijke aspecten van deep learning is het kunnen voorkomen van [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Hoewel het verleidelijk kan zijn om een zeer krachtig neuraal netwerkmodel te gebruiken, moeten we het aantal modelparameters altijd afwegen tegen het aantal trainingsvoorbeelden.

> Zorg ervoor dat je het concept van [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) dat we eerder hebben geïntroduceerd begrijpt!

Er zijn verschillende manieren om overfitting te voorkomen:

 * Vroegtijdig stoppen -- controleer voortdurend de fout op de validatieset en stop de training wanneer de validatiefout begint toe te nemen.
 * Expliciete weight decay / Regularisatie -- voeg een extra strafterm toe aan de verliesfunctie voor grote absolute waarden van de gewichten, zodat het model geen zeer instabiele resultaten oplevert
 * Modelmiddeling -- train verschillende modellen en neem vervolgens het gemiddelde van de resultaten. Dit helpt de variantie te minimaliseren.
 * Dropout (Impliciete modelmiddeling)

## Optimizers / Trainingsalgoritmen

Een ander belangrijk aspect van training is het kiezen van een goed trainingsalgoritme. Hoewel klassieke **gradiëntafdaling** een redelijke keuze is, kan deze soms te traag zijn of andere problemen veroorzaken.

Bij deep learning gebruiken we **Stochastic Gradient Descent** (SGD), een gradiëntafdaling die wordt toegepast op minibatches die willekeurig uit de trainingsset zijn geselecteerd. De gewichten worden met deze formule aangepast:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

Bij **momentum-SGD**, behouden we een deel van de gradiënt uit eerdere stappen. Dit lijkt op bewegen met traagheid: als we een klap in een andere richting krijgen, verandert onze baan niet meteen, maar blijft een deel van de oorspronkelijke beweging behouden. Hier introduceren we een andere vector v om de *snelheid*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Hier geeft de parameter &gamma; aan in hoeverre we rekening houden met de traagheid: &gamma;=0 komt overeen met klassieke SGD; &gamma;=1 is een zuivere bewegingsvergelijking.

### Adam, Adagrad, enz.

Omdat we in elke laag signalen vermenigvuldigen met een matrix W<sub>i</sub>, kan de gradiënt, afhankelijk van ||W<sub>i</sub>||, afnemen tot bijna 0 of onbeperkt toenemen. Dit is de kern van het probleem van exploderende/en verdwijnende gradiënten.

Een oplossing voor dit probleem is om in de vergelijking alleen de richting van de gradiënt te gebruiken en de absolute waarde te negeren, oftewel

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), waarbij ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Dit algoritme heet **Adagrad**. Andere algoritmen die hetzelfde idee gebruiken zijn: **RMSProp**, **Adam**

> **Adam** wordt beschouwd als een zeer efficiënt algoritme voor veel toepassingen. Weet je dus niet zeker welke je moet gebruiken, kies dan Adam.

### Gradiëntclipping

Gradiëntclipping is een uitbreiding van het bovenstaande idee. Wanneer de ||&nabla;&lagran;|| &le; &theta;, gebruiken we de oorspronkelijke gradiënt bij de gewichtsoptimalisatie; wanneer ||&nabla;&lagran;|| > &theta; - delen we de gradiënt door zijn norm. Hierbij is &theta; een parameter; in de meeste gevallen kunnen we nemen &theta;=1 of &theta;=10.

### Leersnelheidsafname

Het succes van de training hangt vaak af van de parameter voor de leersnelheid &eta;. Het is logisch om aan te nemen dat grotere waarden van &eta; leiden tot een snellere training, wat we doorgaans aan het begin van de training willen; kleinere waarden van &eta; stellen ons in staat het netwerk verder af te stellen. Daarom willen we in de meeste gevallen &eta; tijdens de training verlagen.

Dit kan door &eta; te vermenigvuldigen (met een getal) bijvoorbeeld 0.98 **na elke trainingsepoch, of door een ingewikkelder schema voor de leersnelheid te gebruiken.**.

## Verschillende netwerkarchitecturen

De juiste netwerkarchitectuur voor je probleem kiezen kan lastig zijn. Normaal gesproken kiezen we een architectuur waarvan is aangetoond dat die werkt voor onze specifieke taak (of een vergelijkbare taak). Hier is een [goed overzicht](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) van neurale-netwerkarchitecturen voor computervisie.

> Het is belangrijk om een architectuur te kiezen die krachtig genoeg is voor het aantal trainingsvoorbeelden dat we hebben. Het kiezen van een te krachtig model kan leiden tot [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Een andere goede aanpak is een architectuur te gebruiken die zich automatisch aanpast aan de vereiste complexiteit. Tot op zekere hoogte **ResNet** architectuur en **Inception** passen zich automatisch aan. [Meer over architecturen voor computervisie](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->