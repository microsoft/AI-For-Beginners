# Triks for trening av dype nettverk

Etter hvert som nevrale nettverk blir dypere, blir treningen stadig mer utfordrende. Et stort problem er det såkalte [forsvinnende gradienter](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) eller [eksploderende gradienter](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Dette innlegget](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) gir en god introduksjon til disse problemene.

For å gjøre trening av dype nettverk mer effektiv finnes det flere teknikker som kan brukes.

## Holde verdiene innenfor et rimelig intervall

For å gjøre numeriske beregninger mer stabile ønsker vi å sikre at alle verdiene i det nevrale nettverket vårt ligger innenfor et rimelig område, vanligvis [-1..1] eller [0..1]. Det er ikke et veldig strengt krav, men flyttallsberegninger er av en slik art at verdier med ulik størrelsesorden ikke kan behandles nøyaktig samtidig. Hvis vi for eksempel legger sammen 10<sup>-10</sup> og 10<sup>10</sup>, får vi sannsynligvis 10<sup>10</sup>, fordi den mindre verdien blir «konvertert» til samme størrelsesorden som den større, og dermed går mantissen tapt.

De fleste aktiveringsfunksjoner har ikke-linearitet rundt [-1..1], og derfor gir det mening å skalere alle inndata til [-1..1] eller [0..1] intervallet.

## Initialisering av startvekter

Ideelt sett ønsker vi at verdiene skal ligge innenfor det samme området etter å ha passert gjennom nettverkslagene. Derfor er det viktig å initialisere vektene på en slik måte at verdifordelingen bevares.

Normalfordelingen **N(0,1)** er ikke en god idé, fordi hvis vi har *n* inndata, vil standardavviket til utdata være *&radic;n*, og verdiene vil sannsynligvis havne utenfor [0..1] intervallet.

Følgende initialiseringer brukes ofte:

 * Uniform fordeling -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** sikrer at for inndata med gjennomsnitt lik null og standardavvik lik 1 forblir det samme gjennomsnittet/og standardavviket
 * **N(0,&radic;2/(n_in+n_out))** -- den såkalte **Xavier-initialiseringen** (`glorot`), som bidrar til å holde signalene innenfor området både under forover- og bakoverpropagering

## Batchnormalisering

Selv med riktig initialisering av vektene kan de bli vilkårlig store eller små under treningen, slik at signalene havner utenfor riktig område. Vi kan føre signalene tilbake ved å bruke en av **normaliserings** teknikkene. Det finnes flere av dem, som (vektnormalisering og lagnormalisering), men batchnormalisering er den mest brukte.

Tanken bak **batchnormalisering** er å ta hensyn til alle verdiene i minibatchen og utføre normalisering (det vil si å trekke fra gjennomsnittet og dele på standardavviket) basert på disse verdiene. Dette implementeres som et nettverkslag som utfører normaliseringen etter at vektene er brukt, men før aktiveringsfunksjonen. Resultatet er ofte høyere endelig nøyaktighet og raskere trening.

Her er [den opprinnelige artikkelen](https://arxiv.org/pdf/1502.03167.pdf) om batchnormalisering, [forklaringen på Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization)og [et godt introduksjonsinnlegg på en blogg](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (samt det [på russisk](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** er en interessant teknikk som fjerner en viss prosentandel av tilfeldige nevroner under trening. Den implementeres også som et lag med én parameter (prosentandelen nevroner som skal fjernes, vanligvis 10–50 %), og under trening setter det tilfeldige elementer i inndatavektoren til null før den sendes videre til neste lag.

Selv om dette kan høres ut som en merkelig idé, kan du se effekten av dropout på treningen av en MNIST-sifferklassifikator i denne [`Dropout.ipynb`](Dropout.ipynb) notatboken. Det øker treningshastigheten og gjør at vi oppnår høyere nøyaktighet med færre treningsepoker.

Denne effekten kan forklares på flere måter:

 * Det kan betraktes som en tilfeldig forstyrrelse av modellen, som hjelper optimaliseringen ut av lokale minima
 * Det kan betraktes som *implisitt modellgjennomsnitt*, fordi vi kan si at vi under dropout trener en litt annerledes modell

> *Noen sier at når en beruset person prøver å lære noe, husker vedkommende det bedre neste morgen enn en edru person, fordi en hjerne med noen feilfungerende nevroner prøver å tilpasse seg bedre for å forstå meningen. Vi har ikke selv testet om dette stemmer eller ikke*

## Forebygge overtilpasning

Et svært viktig aspekt ved dyp læring er å kunne forebygge [overtilpasning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Selv om det kan være fristende å bruke en svært kraftig nevralt nettverksmodell, bør vi alltid balansere antallet modellparametere mot antallet treningsprøver.

> Sørg for at du forstår begrepet [overtilpasning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) som vi introduserte tidligere!

Det finnes flere måter å forebygge overtilpasning på:

 * Tidlig stopp – følg kontinuerlig med på feilen på valideringssettet, og stopp treningen når valideringsfeilen begynner å øke.
 * Eksplisitt vektnedskalering / Regularisering – legg til en ekstra straff i tapsfunksjonen for store absolutte vektverdier. Dette hindrer modellen i å gi svært ustabile resultater
 * Modellgjennomsnitt – tren flere modeller og beregn deretter gjennomsnittet av resultatene. Dette bidrar til å minimere variansen.
 * Dropout (Implisitt modellgjennomsnitt)

## Optimalisatorer / treningsalgoritmer

Et annet viktig aspekt ved trening er å velge en god treningsalgoritme. Selv om klassisk **gradientnedstigning** er et rimelig valg, kan den noen ganger være for langsom eller føre til andre problemer.

I dyp læring bruker vi **stokastisk gradientnedstigning** (SGD), som er gradientnedstigning brukt på minibatcher som velges tilfeldig fra treningssettet. Vektene justeres ved hjelp av denne formelen:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

Med **SGD med momentum**, beholder vi en del av gradienten fra tidligere trinn. Det ligner på at vi beveger oss et sted med treghet og får et dytt i en annen retning: banen vår endres ikke umiddelbart, men beholder en del av den opprinnelige bevegelsen. Her innfører vi en ny vektor v for å representere *hastigheten*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Her angir parameteren &gamma; i hvilken grad vi tar tregheten med i beregningen: &gamma;=0 tilsvarer klassisk SGD; &gamma;=1 er en ren bevegelseslikning.

### Adam, Adagrad osv.

Siden vi i hvert lag multipliserer signalene med en matrise W<sub>i</sub>, avhengig av ||W<sub>i</sub>||, kan gradienten enten avta og nærme seg 0 eller øke ubegrenset. Dette er kjernen i problemet med eksploderende/og forsvinnende gradienter.

En av løsningene på dette problemet er å bruke bare gradientens retning i likningen og se bort fra den absolutte verdien, det vil si

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), der ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Denne algoritmen kalles **Adagrad**. Andre algoritmer som bruker den samme ideen, er **RMSProp**, **Adam**

> **Adam** regnes som en svært effektiv algoritme for mange bruksområder, så hvis du er usikker på hvilken du skal bruke, velg Adam.

### Gradientklipping

Gradientklipping er en videreføring av ideen ovenfor. Når ||&nabla;&lagran;|| &le; &theta;, bruker vi den opprinnelige gradienten i vektoptimaliseringen, og når ||&nabla;&lagran;|| > &theta; , deler vi gradienten på normen dens. Her er &theta; en parameter; i de fleste tilfeller kan vi velge &theta;=1 eller &theta;=10.

### Nedtrapping av læringsraten

Hvor godt treningen lykkes, avhenger ofte av parameteren for læringsrate &eta;. Det er logisk å anta at høyere verdier av &eta; gir raskere trening, noe vi vanligvis ønsker i begynnelsen av treningen, mens en lavere verdi av &eta; gjør det mulig å finjustere nettverket. Derfor ønsker vi i de fleste tilfeller å redusere &eta; i løpet av treningen.

Dette kan gjøres ved å multiplisere &eta; med et tall (f.eks. 0,98) etter hver treningsepoke, eller ved å bruke en mer avansert **plan for læringsraten**.

## Ulike nettverksarkitekturer

Det kan være vanskelig å velge riktig nettverksarkitektur for problemet ditt. Vanligvis velger vi en arkitektur som har vist seg å fungere for den aktuelle oppgaven (eller en lignende oppgave). Her er en [god oversikt](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) over nettverksarkitekturer for datasyn.

> Det er viktig å velge en arkitektur som er kraftig nok for antallet treningsprøver vi har. Hvis vi velger en altfor kraftig modell, kan det føre til [overtilpasning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

En annen god løsning er å bruke en arkitektur som automatisk tilpasser seg den nødvendige kompleksiteten. Til en viss grad **ResNet-** arkitekturen og **Inception** tilpasser seg selv. [Mer om arkitekturer for datasyn](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->