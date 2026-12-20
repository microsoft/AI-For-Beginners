# Trucjes voor het trainen van deep learning-modellen

Naarmate neurale netwerken dieper worden, wordt het trainen ervan steeds uitdagender. Een groot probleem is het zogenaamde [verdwijnende gradiënten](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) of [exploderende gradiënten](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Dit bericht](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) geeft een goede introductie tot deze problemen.

Om het trainen van diepe netwerken efficiënter te maken, kunnen enkele technieken worden gebruikt.

## Waarden binnen een redelijk bereik houden

Om numerieke berekeningen stabieler te maken, willen we ervoor zorgen dat alle waarden binnen ons neurale netwerk een redelijke schaal hebben, doorgaans [-1..1] of [0..1]. Dit is geen heel strikte eis, maar door de aard van drijvendekommagetalberekeningen kunnen waarden van verschillende ordes van grootte niet nauwkeurig samen worden verwerkt. Als we bijvoorbeeld 10<sup>-10</sup> en 10<sup>10</sup>optellen, krijgen we waarschijnlijk 10<sup>10</sup>, omdat de kleinere waarde wordt 'omgezet' naar dezelfde orde als de grotere, waardoor de mantisse verloren gaat.

De meeste activeringsfuncties hebben niet-lineariteiten rond [-1..1], dus is het zinvol om alle invoergegevens te schalen naar [-1..1] of [0..1] bereik.

## Gewichten aanvankelijk initialiseren

Idealiter willen we dat de waarden na doorgang door de netwerklagen binnen hetzelfde bereik blijven. Daarom is het belangrijk om gewichten zo te initialiseren dat de verdeling van waarden behouden blijft.

Normale verdeling **N(0,1)** is geen goed idee, want als we *n* invoeren hebben, is de standaardafwijking van de uitvoer *&radic;n*, en zullen waarden waarschijnlijk buiten het [0..1] bereik springen.

De volgende initialisaties worden vaak gebruikt:

 * Uniforme verdeling -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** garandeert dat voor invoer met gemiddelde nul en standaardafwijking 1 hetzelfde gemiddelde en dezelfde/standaardafwijking behouden blijven
 * **N(0,&radic;2/(n_in+n_out))** -- de zogenaamde **Xavier-initialisatie** (`glorot`), die helpt om de signalen binnen bereik te houden tijdens zowel voorwaartse als achterwaartse propagatie

## Batchnormalisatie

Zelfs met een goede gewichtsinitialisatie kunnen gewichten tijdens het trainen willekeurig groot of klein worden, waardoor signalen buiten het juiste bereik komen. We kunnen signalen terugbrengen met een van de **normalisatie-** technieken. Er zijn er verschillende (gewichtsnormalisatie, laagnormalisatie), maar batchnormalisatie wordt het vaakst gebruikt.

Het idee van **batchnormalisatie** is om rekening te houden met alle waarden in de minibatch en normalisatie uit te voeren (dat wil zeggen: het gemiddelde aftrekken en delen door de standaardafwijking) op basis van die waarden. Dit wordt geïmplementeerd als een netwerklaag die deze normalisatie uitvoert nadat de gewichten zijn toegepast, maar vóór de activeringsfunctie. Daardoor zien we waarschijnlijk een hogere uiteindelijke nauwkeurigheid en verloopt het trainen sneller.

Hier is het [oorspronkelijke artikel](https://arxiv.org/pdf/1502.03167.pdf) over batchnormalisatie, de [uitleg op Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization), en [een goede blogpost voor beginners](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (en die [in het Russisch](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** is een interessante techniek waarbij tijdens het trainen een bepaald percentage willekeurige neuronen wordt verwijderd. Dit wordt ook geïmplementeerd als een laag met één parameter: (percentage neuronen dat wordt verwijderd, doorgaans 10%-50%), en tijdens het trainen worden willekeurige elementen van de invoervector op nul gezet voordat deze naar de volgende laag wordt doorgegeven.

Hoewel dit misschien een vreemd idee lijkt, kun je het effect van dropout op het trainen van een MNIST-cijferclassifier zien in het [`Dropout.ipynb`](Dropout.ipynb) notitieboek. Het versnelt het trainen en stelt ons in staat om met minder trainingsepochs een hogere nauwkeurigheid te bereiken.

Dit effect kan op verschillende manieren worden verklaard:

 * Het kan worden gezien als een willekeurige schokfactor voor het model, die de optimalisatie uit een lokaal minimum haalt
 * Het kan worden gezien als *impliciete modelmiddeling*, omdat we kunnen zeggen dat we tijdens dropout een iets ander model trainen

> *Sommige mensen zeggen dat wanneer een dronken persoon iets probeert te leren, hij zich dit de volgende ochtend beter zal herinneren dan een nuchter persoon, omdat een brein met enkele niet-functionerende neuronen zich beter probeert aan te passen om de betekenis te vatten. We hebben zelf nooit getest of dit waar is of niet*

## Overfitting voorkomen

Een van de zeer belangrijke aspecten van deep learning is het kunnen voorkomen van [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Hoewel het verleidelijk kan zijn om een zeer krachtig neuraal netwerkmodel te gebruiken, moeten we het aantal modelparameters altijd afstemmen op het aantal trainingsvoorbeelden.

> Zorg dat je het concept van [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) dat we eerder hebben geïntroduceerd begrijpt!

Er zijn verschillende manieren om overfitting te voorkomen:

 * Vroegtijdig stoppen -- controleer voortdurend de fout op de validatieset en stop het trainen wanneer de validatiefout begint toe te nemen.
 * Expliciete gewichtsverval / Regularisatie -- voeg een extra strafterm toe aan de verliesfunctie voor hoge absolute waarden van gewichten, om te voorkomen dat het model zeer instabiele resultaten oplevert
 * Modelmiddeling -- train meerdere modellen en neem vervolgens het gemiddelde van de resultaten. Dit helpt de variantie te minimaliseren.
 * Dropout (Impliciete modelmiddeling)

## Optimalisatoren / Trainingsalgoritmen

Een ander belangrijk aspect van trainen is het kiezen van een goed trainingsalgoritme. Hoewel klassieke **gradiëntafdaling** een redelijke keuze is, kan deze soms te langzaam zijn of andere problemen veroorzaken.

Bij deep learning gebruiken we **stochastische gradiëntafdaling** (SGD), een gradiëntafdaling die wordt toegepast op minibatches die willekeurig uit de trainingsset zijn geselecteerd. Gewichten worden met deze formule aangepast:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

Bij **momentum-SGD**, behouden we een deel van de gradiënt uit eerdere stappen. Dit is vergelijkbaar met ergens heen bewegen met traagheid en een klap in een andere richting krijgen: ons traject verandert niet onmiddellijk, maar behoudt een deel van de oorspronkelijke beweging. Hier introduceren we een andere vector v om de *snelheid*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Hier geeft de parameter &gamma; aan in hoeverre we rekening houden met traagheid: &gamma;=0 komt overeen met klassieke SGD; &gamma;=1 is een zuivere bewegingsvergelijking.

### Adam, Adagrad, enz.

Omdat we in elke laag signalen vermenigvuldigen met een matrix W<sub>i</sub>, afhankelijk van ||W<sub>i</sub>||, kan de gradiënt afnemen en bijna 0 worden, of onbeperkt toenemen. Dit is de kern van het probleem van exploderende// verdwijnende gradiënten.

Een oplossing voor dit probleem is om in de vergelijking alleen de richting van de gradiënt te gebruiken en de absolute waarde te negeren, d.w.z.

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), waarbij ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Dit algoritme heet **Adagrad**. Andere algoritmen die hetzelfde idee gebruiken: **RMSProp**, **Adam**

> **Adam** wordt beschouwd als een zeer efficiënt algoritme voor veel toepassingen, dus als je niet weet welke je moet gebruiken, gebruik dan Adam.

### Gradiëntafkapping

Gradiëntafkapping is een uitbreiding van het bovenstaande idee. Wanneer ||&nabla;&lagran;|| &le; &theta;, gebruiken we de oorspronkelijke gradiënt bij de gewichtsoptimalisatie, en wanneer ||&nabla;&lagran;|| > &theta; - delen we de gradiënt door zijn norm. Hierbij &theta; is een parameter; in de meeste gevallen kunnen we nemen &theta;=1 of &theta;=10.

### Leersnelheidsverval

Het succes van het trainen hangt vaak af van de leersnelheidsparameter &eta;. Het is logisch om aan te nemen dat grotere waarden van &eta; leiden tot sneller trainen, wat we doorgaans aan het begin van het trainen willen, terwijl een kleinere waarde van &eta; ons in staat stelt het netwerk verder af te stellen. Daarom willen we in de meeste gevallen &eta; tijdens het trainen verlagen.

Dit kan door &eta; te vermenigvuldigen met een getal (bijvoorbeeld 0.98) na elke trainingsepoch, of door een ingewikkelder **leersnelheidsschema**.

## Verschillende netwerkarchitecturen

De juiste netwerkarchitectuur voor je probleem kiezen kan lastig zijn. Normaal gesproken zouden we een architectuur kiezen waarvan is bewezen dat die werkt voor onze specifieke taak (of een vergelijkbare taak). Hier is een [goed overzicht](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) van neurale netwerkarchitecturen voor computervisie.

> Het is belangrijk een architectuur te kiezen die krachtig genoeg is voor het aantal trainingsvoorbeelden dat we hebben. Een te krachtig model kiezen kan leiden tot [overfitting](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Een andere goede aanpak is een architectuur te gebruiken die zich automatisch aanpast aan de vereiste complexiteit. Tot op zekere hoogte zijn **ResNet** architectuur en **Inception** zelfaanpassend. [Meer over architecturen voor computervisie](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->