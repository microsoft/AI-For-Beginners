# Triks for trening av dype nevrale nettverk

Etter hvert som nevrale nettverk blir dypere, blir treningen av dem stadig mer utfordrende. Et stort problem er de såkalte [forsvinnende gradientene](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) eller [eksploderende gradientene](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Dette innlegget](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) gir en god introduksjon til disse problemene.

For å gjøre treningen av dype nettverk mer effektiv finnes det noen teknikker som kan brukes.

## Holde verdier innenfor et rimelig intervall

For å gjøre numeriske beregninger mer stabile vil vi sørge for at alle verdier i det nevrale nettverket vårt ligger innenfor en rimelig skala, vanligvis [-1..1] eller [0..1]. Dette er ikke et særlig strengt krav, men egenskapene til flyttallsberegninger gjør at verdier med ulik størrelsesorden ikke kan behandles nøyaktig sammen. Hvis vi for eksempel legger sammen 10<sup>-10</sup> og 10<sup>10</sup>, får vi sannsynligvis 10<sup>10</sup>, fordi den mindre verdien blir «konvertert» til samme størrelsesorden som den større, og dermed går mantissen tapt.

De fleste aktiveringsfunksjoner har ikke-linearitet rundt [-1..1], og derfor er det fornuftig å skalere alle inndata til [-1..1] eller [0..1] intervallet.

## Initialisering av vekter

Ideelt sett ønsker vi at verdiene skal ligge innenfor det samme området etter at de har passert gjennom nettverkslagene. Derfor er det viktig å initialisere vektene slik at verdifordelingen bevares.

Normalfordeling **N(0,1)** er ingen god idé, fordi hvis vi har *n* inndata, vil standardavviket til utdata være *&radic;n*, og verdiene vil sannsynligvis havne utenfor [0..1] intervallet.

Følgende initialiseringer brukes ofte:

 * Uniform fordeling -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** sikrer at inndata med gjennomsnitt 0 og standardavvik 1 beholder det samme gjennomsnittet/og standardavviket
 * **N(0,&radic;2/(n_in+n_out))** -- den såkalte **Xavier-initialiseringen** (`glorot`), som bidrar til å holde signalene innenfor området både ved forover- og bakoverpropagering

## Batchnormalisering

Selv med riktig initialisering av vektene kan de bli vilkårlig store eller små under treningen, og dermed føre signalene utenfor det riktige området. Vi kan føre signalene tilbake ved å bruke en av **normaliserings** teknikkene. Det finnes flere slike (vektsnormalisering, lagnormalisering), men batchnormalisering er den som brukes oftest.

Ideen bak **batchnormalisering** er å ta hensyn til alle verdiene i minibatchen og utføre normalisering (det vil si å trekke fra gjennomsnittet og dele på standardavviket) basert på disse verdiene. Dette implementeres som et nettverkslag som utfører normaliseringen etter at vektene er brukt, men før aktiveringsfunksjonen. Resultatet er ofte høyere sluttpresisjon og raskere trening.

Her er [den opprinnelige artikkelen](https://arxiv.org/pdf/1502.03167.pdf) om batchnormalisering, [forklaringen på Wikipedia](https://en.wikipedia.org/wiki/Batch_normalization)og [et godt introduksjonsinnlegg på en blogg](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (og det [på russisk](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** er en interessant teknikk som fjerner en viss prosentandel tilfeldige nevroner under treningen. Den implementeres også som et lag med én parameter (prosentandelen nevroner som skal fjernes, vanligvis 10–50 %), og under treningen setter den tilfeldige elementer i inngangsvektoren til null før den sendes videre til neste lag.

Selv om dette kanskje høres ut som en merkelig idé, kan du se effekten av dropout på treningen av en MNIST-klassifikator for sifre i [`Dropout.ipynb`](Dropout.ipynb) notatboken. Det gjør treningen raskere og lar oss oppnå høyere presisjon med færre treningsepoker.

Denne effekten kan forklares på flere måter:

 * Det kan betraktes som en tilfeldig forstyrrende faktor for modellen, som hjelper optimaliseringen ut av lokale minima
 * Det kan betraktes som *implisitt modellgjennomsnittsberegning*, fordi vi kan si at vi trener en litt forskjellig modell under dropout

> *Noen sier at når en beruset person prøver å lære noe, husker vedkommende det bedre neste morgen enn en edru person, fordi en hjerne med noen nevroner som ikke fungerer som de skal, prøver å tilpasse seg bedre for å forstå meningen. Vi har aldri selv undersøkt om dette stemmer eller ikke*

## Forebygge overtilpasning

Et svært viktig aspekt ved dyp læring er å kunne forebygge [overtilpasning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Selv om det kan være fristende å bruke en svært kraftig nevralt nettverksmodell, bør vi alltid balansere antallet modellparametere mot antallet treningseksempler.

> Sørg for at du forstår begrepet [overtilpasning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) som vi introduserte tidligere!

Det finnes flere måter å forebygge overtilpasning på:

 * Tidlig avslutning -- overvåk feilen på valideringssettet kontinuerlig, og avslutt treningen når valideringsfeilen begynner å øke.
 * Eksplisitt vektreduksjon / Regularisering -- legg til en ekstra straff i tapsfunksjonen for høye absolutte vektverdier, slik at modellen ikke får svært ustabile resultater
 * Modellgjennomsnittsberegning -- tren flere modeller og beregn deretter gjennomsnittet av resultatene. Dette bidrar til å redusere variansen.
 * Dropout (Implisitt modellgjennomsnittsberegning)

## Optimerere / Treningsalgoritmer

Et annet viktig aspekt ved trening er å velge en god treningsalgoritme. Selv om klassisk **gradientnedstigning** er et fornuftig valg, kan det noen ganger være for langsomt eller føre til andre problemer.

I dyp læring bruker vi **stokastisk gradientnedstigning** (SGD), som er gradientnedstigning brukt på minibatcher som velges tilfeldig fra treningssettet. Vektene justeres med denne formelen:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentum

Med **momentum-SGD**, beholder vi en del av gradienten fra tidligere trinn. Det ligner på å bevege seg et sted med treghet og så få et slag i en annen retning: banen endres ikke umiddelbart, men beholder en del av den opprinnelige bevegelsen. Her innfører vi en ny vektor v for å representere *hastigheten*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Her &gamma; angir parameteren hvor mye vi tar hensyn til tregheten: &gamma;=0 tilsvarer klassisk SGD; &gamma;=1 er en ren bevegelseslikning.

### Adam, Adagrad osv.

Siden vi i hvert lag multipliserer signalene med en matrise W<sub>i</sub>, avhengig av ||W<sub>i</sub>||, kan gradienten enten avta og nærme seg 0 eller vokse uten grenser. Dette er essensen i problemet med eksploderende/og forsvinnende gradienter.

En løsning på dette problemet er å bare bruke gradientens retning i ligningen og se bort fra den absolutte verdien, det vil si

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), der ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Denne algoritmen kalles **Adagrad**. Andre algoritmer som bruker samme idé, er **RMSProp**, **Adam**

> **Adam** regnes som en svært effektiv algoritme for mange bruksområder, så hvis du er usikker på hvilken du skal bruke, velg Adam.

### Gradientklipping

Gradientklipping er en videreføring av ideen ovenfor. Når ||&nabla;&lagran;|| &le; &theta;, bruker vi den opprinnelige gradienten i vektoptimaliseringen, og når ||&nabla;&lagran;|| > &theta; – deler vi gradienten på normen dens. Her er &theta; en parameter; i de fleste tilfeller kan vi velge &theta;=1 eller &theta;=10.

### Nedtrapping av læringsraten

Hvor godt treningen lykkes, avhenger ofte av parameteren for læringsrate &eta;. Det er rimelig å anta at høyere verdier av &eta; gir raskere trening, noe vi vanligvis ønsker i begynnelsen av treningen, mens lavere verdier av &eta; lar oss finjustere nettverket. Derfor ønsker vi i de fleste tilfeller å redusere &eta; i løpet av treningen.

Dette kan gjøres ved å multiplisere &eta; med et tall (for eksempel 0,98) etter hver treningsepoke, eller ved å bruke en mer avansert **plan for læringsraten**.

## Ulike nettverksarkitekturer

Det kan være vanskelig å velge riktig nettverksarkitektur for problemet ditt. Vanligvis velger vi en arkitektur som har vist seg å fungere for den aktuelle oppgaven (eller en lignende oppgave). Her er en [god oversikt](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) over arkitekturer for nevrale nettverk innen datasyn.

> Det er viktig å velge en arkitektur som er kraftig nok for antallet treningseksempler vi har. Hvis vi velger en for kraftig modell, kan det føre til [overtilpasning](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

En annen god løsning er å bruke en arkitektur som automatisk tilpasser seg den nødvendige kompleksiteten. Til en viss grad **ResNet-** arkitekturen og **Inception** tilpasser seg selv. [Mer om arkitekturer for datasyn](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->