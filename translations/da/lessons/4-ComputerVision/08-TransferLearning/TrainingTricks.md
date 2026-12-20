# Tricks til træning af deep learning-modeller

Efterhånden som neurale netværk bliver dybere, bliver det stadig mere udfordrende at træne dem. Et stort problem er det såkaldte [forsvindende gradienter](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) eller [eksploderende gradienter](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Dette indlæg](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) giver en god introduktion til disse problemer.

For at gøre træning af dybe netværk mere effektiv er der nogle teknikker, man kan bruge.

## Hold værdier inden for et rimeligt interval

For at gøre numeriske beregninger mere stabile vil vi sikre os, at alle værdier i vores neurale netværk ligger inden for en rimelig størrelsesorden, typisk [-1..1] eller [0..1]. Det er ikke et særlig strengt krav, men flydende-komma-beregningers natur er sådan, at værdier med forskellig størrelsesorden ikke kan behandles nøjagtigt sammen. Hvis vi for eksempel lægger 10<sup>-10</sup> og 10<sup>10</sup>sammen, får vi sandsynligvis 10<sup>10</sup>, fordi den mindre værdi bliver "omregnet" til samme størrelsesorden som den større, og dermed går mantissen tabt.

De fleste aktiveringsfunktioner har ikke-linearitet omkring [-1..1], og derfor giver det mening at skalere alle inputdata til [-1..1] eller [0..1] intervallet.

## Initialisering af vægte

Ideelt set ønsker vi, at værdierne ligger inden for det samme interval, når de har passeret gennem netværkets lag. Derfor er det vigtigt at initialisere vægtene på en sådan måde, at værdiernes fordeling bevares.

Normalfordelingen **N(0,1)** er ikke en god idé, fordi hvis vi har *n* input, vil standardafvigelsen for output være *&radic;n*, og værdierne vil sandsynligvis falde uden for [0..1] intervallet.

Følgende initialiseringer bruges ofte:

 * Uniformfordeling -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** sikrer, at for input med middelværdi 0 og standardafvigelse 1 forbliver den samme middelværdi/og standardafvigelse
 * **N(0,&radic;2/(n_in+n_out))** -- den såkaldte **Xavier-initialisering** (`glorot`), som hjælper med at holde signalerne inden for intervallet under både fremad- og tilbagepropagering

## Batchnormalisering

Selv med korrekt vægtinitialisering kan vægtene blive vilkårligt store eller små under træningen, så signalerne kommer uden for det rette interval. Vi kan bringe signalerne tilbage ved at bruge en af **normaliserings-** teknikkerne. Der findes flere (vægt-normalisering, lag-normalisering), men den mest anvendte er batchnormalisering.

Idéen med **batchnormalisering** er at tage højde for alle værdier i minibatchen og udføre normalisering (dvs. trække middelværdien fra og dividere med standardafvigelsen) baseret på disse værdier. Den implementeres som et netværkslag, der udfører denne normalisering efter anvendelse af vægtene, men før aktiveringsfunktionen. Som følge heraf vil vi sandsynligvis opnå højere slutnøjagtighed og hurtigere træning.

Her er [den oprindelige artikel](https://arxiv.org/pdf/1502.03167.pdf) om batchnormalisering, [forklaringen på Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization)og [et godt introducerende blogindlæg](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (samt det [på russisk](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** er en interessant teknik, der fjerner en vis procentdel af tilfældige neuroner under træningen. Den implementeres også som et lag med én parameter (procentdelen af neuroner, der skal fjernes, typisk 10 %-50 %), og under træningen sætter den tilfældige elementer i inputvektoren til nul, før den sender den videre til det næste lag.

Selvom det måske lyder som en mærkelig idé, kan du se effekten af dropout på træningen af en MNIST-cifferklassifikator i [`Dropout.ipynb`](Dropout.ipynb) notesbogen. Det fremskynder træningen og gør det muligt at opnå højere nøjagtighed med færre træningsepoker.

Denne effekt kan forklares på flere måder:

 * Det kan betragtes som en tilfældig forstyrrelse af modellen, der hjælper optimeringen ud af et lokalt minimum
 * Det kan betragtes som *implicit modelgennemsnit*, fordi man kan sige, at vi under dropout træner en lidt anderledes model

> *Nogle siger, at når en beruset person prøver at lære noget, vil vedkommende huske det bedre næste morgen end en ædru person, fordi en hjerne med nogle dysfunktionelle neuroner prøver bedre at tilpasse sig og forstå meningen. Vi har aldrig selv undersøgt, om det passer eller ej*

## Forebyggelse af overtilpasning

Et meget vigtigt aspekt af deep learning er at kunne forhindre [overtilpasning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Selvom det kan være fristende at bruge en meget kraftfuld neural netværksmodel, bør vi altid afveje antallet af modelparametre i forhold til antallet af træningseksempler.

> Sørg for, at du forstår begrebet [overtilpasning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) som vi tidligere har introduceret!

Der er flere måder at forhindre overtilpasning på:

 * Tidlig stopning -- overvåg løbende fejlen på valideringssættet, og stop træningen, når valideringsfejlen begynder at stige.
 * Eksplicit vægtdecay / Regularisering -- tilføj en ekstra straf til tabsfunktionen for store absolutte vægtværdier, så modellen ikke giver meget ustabile resultater
 * Modelgennemsnit -- træn flere modeller, og beregn derefter gennemsnittet af resultaterne. Det hjælper med at minimere variansen.
 * Dropout (Implicit modelgennemsnit)

## Optimeringsalgoritmer / Træningsalgoritmer

Et andet vigtigt aspekt af træningen er at vælge en god træningsalgoritme. Selvom klassisk **gradientnedstigning** er et rimeligt valg, kan det nogle gange være for langsomt eller føre til andre problemer.

Inden for deep learning bruger vi **stokastisk gradientnedstigning** (SGD), som er gradientnedstigning anvendt på minibatches, der er tilfældigt udvalgt fra træningssættet. Vægtene justeres med denne formel:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

I **momentum-SGD**, beholder vi en del af gradienten fra de foregående trin. Det svarer til, at vi bevæger os et sted hen med inerti og får et skub i en anden retning: vores bane ændres ikke øjeblikkeligt, men bevarer en del af den oprindelige bevægelse. Her indfører vi en ekstra vektor v, der repræsenterer *hastigheden*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Her angiver parameteren &gamma; i hvilken grad vi tager højde for inerti: &gamma;=0 svarer til klassisk SGD; &gamma;=1 er en ren bevægelsesligning.

### Adam, Adagrad osv.

Da vi i hvert lag multiplicerer signalerne med en matrix W<sub>i</sub>, afhængigt af ||W<sub>i</sub>||, kan gradienten enten aftage og nærme sig 0 eller vokse ubegrænset. Dette er kernen i problemet med eksploderende/og forsvindende gradienter.

En af løsningerne på dette problem er kun at bruge gradientens retning i ligningen og ignorere dens absolutte værdi, dvs.

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), hvor ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Denne algoritme kaldes **Adagrad**. Andre algoritmer, der bruger samme idé, er: **RMSProp**, **Adam**

> **Adam** betragtes som en meget effektiv algoritme til mange anvendelser, så hvis du er i tvivl om, hvilken du skal bruge, så brug Adam.

### Gradientklipning

Gradientklipning er en videreudvikling af idéen ovenfor. Når ||&nabla;&lagran;|| &le; &theta;, bruger vi den oprindelige gradient i vægtoptimeringen, og når ||&nabla;&lagran;|| > &theta; - dividerer vi gradienten med dens norm. Her er &theta; en parameter; i de fleste tilfælde kan vi vælge &theta;=1 eller &theta;=10.

### Læringsrateforfald

Træningens succes afhænger ofte af læringsrateparameteren &eta;. Det er logisk at antage, at større værdier af &eta; fører til hurtigere træning, hvilket typisk er ønskeligt i begyndelsen af træningen, mens mindre værdier af &eta; gør det muligt at finjustere netværket. Derfor ønsker vi i de fleste tilfælde at mindske &eta; i løbet af træningen.

Det kan gøres ved at gange &eta; med et tal (f.eks. 0,98) efter hver træningsepoke eller ved at bruge en mere kompliceret **læringsrateplan**.

## Forskellige netværksarkitekturer

Det kan være vanskeligt at vælge den rette netværksarkitektur til dit problem. Normalt ville vi vælge en arkitektur, der har vist sig at fungere til vores specifikke opgave (eller en lignende opgave). Her er en [god oversigt](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) over netværksarkitekturer til computer vision.

> Det er vigtigt at vælge en arkitektur, der er kraftig nok til det antal træningseksempler, vi har. Hvis man vælger en alt for kraftig model, kan det føre til [overtilpasning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

En anden god mulighed er at bruge en arkitektur, der automatisk tilpasser sig den nødvendige kompleksitet. I et vist omfang **ResNet-** arkitekturen og **Inception** tilpasser sig selv. [Mere om arkitekturer til computer vision](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->