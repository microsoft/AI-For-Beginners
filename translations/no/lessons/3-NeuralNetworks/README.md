# Introduksjon til nevrale nettverk

![Sammendrag av innholdet om nevrale nettverk i en skisse](../../../../translated_images/no/ai-neuralnetworks.1c687ae40bc86e83.webp)

Som vi diskuterte i introduksjonen, er en av måtene å oppnå intelligens på å trene en **datamodell** eller en **kunstig hjerne**. Siden midten av 1900-tallet har forskere prøvd ulike matematiske modeller, helt til denne retningen de siste årene har vist seg å være svært vellykket. Slike matematiske modeller av hjernen kalles **nevrale nettverk**.

> Noen ganger kalles nevrale nettverk *kunstige nevrale nettverk*, ANN-er, for å vise at vi snakker om modeller og ikke ekte nettverk av nevroner.

## Maskinlæring

Nevrale nettverk er en del av et større fagområde som kalles **maskinlæring**, der målet er å bruke data til å trene datamodeller som kan løse problemer. Maskinlæring utgjør en stor del av kunstig intelligens, men vi dekker ikke klassisk maskinlæring i dette læreplanen.

> Besøk vårt separate læreplan om **[Maskinlæring for nybegynnere](http://github.com/microsoft/ml-for-beginners)** for å lære mer om klassisk maskinlæring.

I maskinlæring antar vi at vi har et datasett med eksempler **X**, og tilhørende utgangsverdier **Y**. Eksemplene er ofte N-dimensjonale vektorer som består av **egenskaper**, og utgangene kalles **etiketter**.

Vi skal se på de to vanligste maskinlæringsproblemene:

* **Klassifisering**, der vi må klassifisere et inndataobjekt i én eller flere klasser.
* **Regresjon**, der vi må forutsi et numerisk tall for hvert av inndataeksemplene.

> Når inndata og utdata representeres som tensorer, er inndatasettet en matrise med størrelse M&times;N, der M er antall eksempler og N er antall egenskaper. Utdataetikettene Y er en vektor med størrelse M.

I dette læreplanen skal vi bare fokusere på modeller av nevrale nettverk.

## En modell av et nevron

Fra biologien vet vi at hjernen vår består av nerveceller ((nevroner)), som hver har flere «innganger» (dendritter) og én «utgang» (akson). Både dendritter og aksoner kan lede elektriske signaler, og forbindelsene mellom dem – kjent som synapser – kan ha ulik ledeevne, som reguleres av nevrotransmittere.

![Modell av et nevron](../../../../translated_images/no/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Modell av et nevron](../../../../translated_images/no/artneuron.1a5daa88d20ebe6f.webp)
----|----
Ekte nevron *([Bilde](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) fra Wikipedia)* | Kunstig nevron *(Bilde av forfatteren)*

Dermed inneholder den enkleste matematiske modellen av et nevron flere innganger X<sub>1</sub>, ..., X<sub>N</sub> og en utgang Y, samt en rekke vekter W<sub>1</sub>, ..., W<sub>N</sub>. En utgang beregnes slik:

<img src="../../../../translated_images/no/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

der f er en ikke-lineær **aktiveringsfunksjon**.

> Tidlige modeller av nevroner ble beskrevet i den klassiske artikkelen [A logical calculus of the ideas immanent in nervous activity](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) av Warren McCullock og Walter Pitts i 1943. Donald Hebb foreslo i boken sin «[The Organization of Behavior: A Neuropsychological Theory](https://books.google.com/books?id=VNetYrB8EBoC)» hvordan slike nettverk kan trenes.

## I denne delen

I denne delen skal vi lære om:
* [Perceptron](03-Perceptron/README.md), en av de tidligste modellene av nevrale nettverk for klassifisering i to klasser
* [Nettverk med flere lag](04-OwnFramework/README.md) med en tilhørende notatbok [hvordan vi kan bygge vårt eget rammeverk](04-OwnFramework/OwnFramework.ipynb)
* [Rammeverk for nevrale nettverk](05-Frameworks/README.md), med disse notatbøkene: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) og [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Overtilpasning](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->