# Tricks til træning af deep learning-modeller

Efterhånden som neurale netværk bliver dybere, bliver træningen af dem mere og mere udfordrende. Et stort problem kaldes [forsvindende gradienter](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) eller [eksploderende gradienter](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Dette indlæg](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) giver en god introduktion til disse problemer.

For at gøre træning af dybe netværk mere effektiv kan man bruge flere teknikker.

## At holde værdier inden for et rimeligt interval

For at gøre numeriske beregninger mere stabile vil vi sikre os, at alle værdier i vores neurale netværk ligger inden for en rimelig størrelsesorden, typisk [-1..1] eller [0..1]. Det er ikke et særligt strengt krav, men flydende komma-beregninger er sådan indrettet, at værdier med forskellige størrelsesordener ikke kan behandles præcist sammen. Hvis vi for eksempel lægger 10<sup>-10</sup> til 10<sup>10</sup>, får vi sandsynligvis 10<sup>10</sup>, fordi den mindre værdi bliver "omdannet" til samme størrelsesorden som den større, og dermed går mantissen tabt.

De fleste aktiveringsfunktioner har ikke-linearitet omkring [-1..1], og derfor giver det mening at skalere alle inputdata til [-1..1] eller [0..1] intervallet.

## Indledende vægtinitialisering

Ideelt set ønsker vi, at værdierne ligger inden for det samme interval efter at have passeret gennem netværkets lag. Derfor er det vigtigt at initialisere vægtene på en sådan måde, at værdiernes fordeling bevares.

Normalfordeling **N(0,1)** er ikke en god idé, for hvis vi har *n* input, vil outputtets standardafvigelse være *&radic;n*, og værdierne vil sandsynligvis springe uden for [0..1] intervallet.

Følgende initialiseringer bruges ofte:

 * Jævn fordeling -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** sikrer, at når input har middelværdi 0 og standardafvigelse 1, forbliver den samme middelværdi/og standardafvigelse
 * **N(0,&radic;2/(n_in+n_out))** -- den såkaldte **Xavier-initialisering** (`glorot`), som hjælper med at holde signalerne inden for intervallet under både fremad- og tilbagespredning

## Batchnormalisering

Selv med korrekt vægtinitialisering kan vægtene blive vilkårligt store eller små under træningen, så signalerne kommer uden for det rette interval. Vi kan bringe signalerne tilbage ved at bruge en af **normaliserings-** teknikkerne. Der findes flere af dem (vægt- og lagnormalisering), men den mest anvendte er batchnormalisering.

Ideen bag **batchnormalisering** er at tage højde for alle værdier på tværs af minibatchen og udføre normalisering (dvs. trække middelværdien fra og dividere med standardafvigelsen) baseret på disse værdier. Den implementeres som et netværkslag, der udfører denne normalisering efter anvendelse af vægtene, men før aktiveringsfunktionen. Som følge heraf opnår vi sandsynligvis højere endelig nøjagtighed og hurtigere træning.

Her er [den oprindelige artikel](https://arxiv.org/pdf/1502.03167.pdf) om batchnormalisering, [forklaringen på Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization)og [et godt introducerende blogindlæg](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (og det [på russisk](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** er en interessant teknik, der fjerner en vis procentdel af tilfældigt udvalgte neuroner under træningen. Den implementeres også som et lag med én parameter (procentdelen af neuroner, der skal fjernes, typisk 10%-50%), og under træningen nulstiller den tilfældige elementer i inputvektoren, inden den sendes videre til det næste lag.

Selvom det måske lyder som en mærkelig idé, kan du se effekten af dropout på træningen af en MNIST-cifferklassifikator i [`Dropout.ipynb`](Dropout.ipynb) notesbogen. Det fremskynder træningen og gør det muligt at opnå højere nøjagtighed med færre træningsepoker.

Denne effekt kan forklares på flere måder:

 * Det kan betragtes som en tilfældig forstyrrelse af modellen, der hjælper optimeringen ud af lokale minima
 * Det kan betragtes som *implicit modelgennemsnit*, fordi man kan sige, at vi under dropout træner en lidt anderledes model

> *Nogle siger, at når en beruset person forsøger at lære noget, vil vedkommende huske det bedre næste morgen end en ædru person, fordi en hjerne med nogle defekte neuroner forsøger bedre at tilpasse sig for at forstå meningen. Vi har aldrig selv undersøgt, om det er sandt eller ej*

## Forebyggelse af overtilpasning

Et af de meget vigtige aspekter ved deep learning er at kunne forhindre [overtilpasning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Selvom det kan være fristende at bruge en meget kraftfuld neural netværksmodel, bør vi altid afveje antallet af modelparametre i forhold til antallet af træningseksempler.

> Sørg for, at du forstår begrebet [overtilpasning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) som vi introducerede tidligere!

Der er flere måder at forhindre overtilpasning på:

 * Tidligt stop -- overvåg løbende fejlen på valideringssættet, og stop træningen, når valideringsfejlen begynder at stige.
 * Eksplicit vægtaffald / Regularisering -- tilføjelse af en ekstra straf til tabsfunktionen for vægtenes høje absolutte værdier, hvilket forhindrer modellen i at give meget ustabile resultater
 * Modelgennemsnit -- træning af flere modeller og derefter beregning af gennemsnittet af resultaterne. Det hjælper med at minimere variansen.
 * Dropout (Implicit modelgennemsnit)

## Optimeringsalgoritmer / Træningsalgoritmer

Et andet vigtigt aspekt af træningen er at vælge en god træningsalgoritme. Selvom klassisk **gradientnedstigning** er et fornuftigt valg, kan den nogle gange være for langsom eller føre til andre problemer.

I deep learning bruger vi **stokastisk gradientnedstigning** (SGD), som er gradientnedstigning anvendt på minibatches, der udvælges tilfældigt fra træningssættet. Vægtene justeres ved hjælp af denne formel:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

I **momentum-SGD**, beholder vi en del af gradienten fra de foregående trin. Det svarer til, at vi bevæger os et sted hen med inerti og bliver skubbet i en anden retning: vores bane ændres ikke med det samme, men fastholder en del af den oprindelige bevægelse. Her introducerer vi endnu en vektor, v, til at repræsentere *hastigheden*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Her angiver parameteren &gamma; i hvilken grad vi tager hensyn til inerti: &gamma;=0 svarer til klassisk SGD; &gamma;=1 er en ren bevægelsesligning.

### Adam, Adagrad osv.

Da vi i hvert lag multiplicerer signalerne med en matrix W<sub>i</sub>, afhængigt af ||W<sub>i</sub>||, kan gradienten enten aftage og nærme sig 0 eller vokse ubegrænset. Det er essensen af problemet med eksploderende/og forsvindende gradienter.

En af løsningerne på dette problem er kun at bruge gradientens retning i ligningen og se bort fra dens absolutte størrelse, dvs.

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), hvor ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Denne algoritme kaldes **Adagrad**. Andre algoritmer, der bruger samme idé: **RMSProp**, **Adam**

> **Adam** betragtes som en meget effektiv algoritme til mange anvendelser, så hvis du ikke er sikker på, hvilken du skal bruge, så brug Adam.

### Gradientbegrænsning

Gradientbegrænsning er en videreudvikling af ideen ovenfor. Når ||&nabla;&lagran;|| &le; &theta;, bruger vi den oprindelige gradient i vægtoptimeringen, og når ||&nabla;&lagran;|| > &theta; - dividerer vi gradienten med dens norm. Her er &theta; en parameter; i de fleste tilfælde kan vi vælge &theta;=1 eller &theta;=10.

### Faldende læringsrate

Træningens succes afhænger ofte af læringsrateparameteren &eta;. Det er logisk at antage, at større værdier af &eta; fører til hurtigere træning, hvilket typisk er det, vi ønsker i begyndelsen af træningen, mens en mindre værdi af &eta; giver os mulighed for at finjustere netværket. Derfor ønsker vi i de fleste tilfælde at mindske &eta; i løbet af træningen.

Dette kan gøres ved at gange &eta; med et tal (f.eks. 0.98) efter hver træningsepoke eller ved at bruge en mere kompliceret **læringsrateplan.**.

## Forskellige netværksarkitekturer

Det kan være vanskeligt at vælge den rette netværksarkitektur til dit problem. Normalt ville vi vælge en arkitektur, der har vist sig at fungere til netop vores opgave (eller en lignende opgave). Her er en [god oversigt](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) over netværksarkitekturer til computervision.

> Det er vigtigt at vælge en arkitektur, der er kraftig nok til det antal træningseksempler, vi har. Valg af en alt for kraftig model kan føre til [overtilpasning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

En anden god mulighed er at bruge en arkitektur, der automatisk tilpasser sig den nødvendige kompleksitet. I et vist omfang er **ResNet-** arkitekturen og **Inception** selvtilpassende. [Mere om arkitekturer til computervision](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->