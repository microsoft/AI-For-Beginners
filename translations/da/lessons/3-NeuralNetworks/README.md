# Introduktion til neurale netværk

![Resumé af indholdet om introduktion til neurale netværk som en doodle](../../../../translated_images/da/ai-neuralnetworks.1c687ae40bc86e83.webp)

Som vi diskuterede i introduktionen, er en af måderne at opnå intelligens på at træne en **computermodel** eller en **kunstig hjerne**. Siden midten af det 20. århundrede har forskere prøvet forskellige matematiske modeller, indtil denne tilgang i de senere år har vist sig at være meget succesfuld. Sådanne matematiske modeller af hjernen kaldes **neurale netværk**.

> Neurale netværk kaldes nogle gange *kunstige neurale netværk*, ANN'er for at angive, at vi taler om modeller og ikke virkelige netværk af neuroner.

## Maskinlæring

Neurale netværk er en del af et større fagområde, der kaldes **maskinlæring**, hvis mål er at bruge data til at træne computermodeller, der kan løse problemer. Maskinlæring udgør en stor del af kunstig intelligens, men vi behandler ikke klassisk ML i dette undervisningsforløb.

> Besøg vores separate undervisningsforløb om **[maskinlæring for begyndere](http://github.com/microsoft/ml-for-beginners)** for at lære mere om klassisk maskinlæring.

Inden for maskinlæring antager vi, at vi har et datasæt med eksempler **X**, og tilsvarende outputværdier **Y**. Eksempler er ofte N-dimensionelle vektorer, der består af **egenskaber**, og output kaldes **etiketter**.

Vi ser på de to mest almindelige maskinlæringsproblemer:

* **Klassifikation**, hvor vi skal klassificere et inputobjekt i to eller flere klasser.
* **Regression**, hvor vi skal forudsige et numerisk tal for hver af inputprøverne.

> Når input og output repræsenteres som tensorer, er inputdatasættet en matrix med størrelsen M&times;N, hvor M er antallet af prøver, og N er antallet af egenskaber. Outputetiketterne Y er en vektor med størrelsen M.

I dette undervisningsforløb fokuserer vi kun på neurale netværksmodeller.

## En model af en neuron

Fra biologien ved vi, at vores hjerne består af nerveceller (neuroner), som hver har flere "input" (dendritter) og et enkelt "output" (axon). Både dendritter og axoner kan lede elektriske signaler, og forbindelserne mellem dem – kendt som synapser – kan have forskellige grader af ledningsevne, som reguleres af neurotransmittere.

![Model af en neuron](../../../../translated_images/da/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![Model af en neuron](../../../../translated_images/da/artneuron.1a5daa88d20ebe6f.webp)
----|----
Ægte neuron *([Billede](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) fra Wikipedia)* | Kunstig neuron *(Billede af forfatteren)*

Den enkleste matematiske model af en neuron indeholder altså flere input X<sub>1</sub>, ..., X<sub>N</sub> og et output Y samt en række vægte W<sub>1</sub>, ..., W<sub>N</sub>. Et output beregnes således:

<img src="../../../../translated_images/da/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

hvor f er en ikke-lineær **aktiveringsfunktion**.

> Tidlige modeller af neuroner blev beskrevet i den klassiske artikel [En logisk beregning af de ideer, der er iboende i nerveaktivitet](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) af Warren McCullock og Walter Pitts fra 1943. Donald Hebb foreslog i sin bog "[Adfærdens organisering: En neuropsykologisk teori](https://books.google.com/books?id=VNetYrB8EBoC)" en måde, hvorpå disse netværk kan trænes.

## I dette afsnit

I dette afsnit lærer vi om:
* [Perceptron](03-Perceptron/README.md), en af de tidligste neurale netværksmodeller til klassifikation i to klasser
* [netværk med flere lag](04-OwnFramework/README.md) med en tilhørende notesbog om [hvordan vi kan bygge vores eget framework](04-OwnFramework/OwnFramework.ipynb)
* [frameworks til neurale netværk](05-Frameworks/README.md), med disse notesbøger: [PyTorch](05-Frameworks/IntroPyTorch.ipynb) og [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [Overtilpasning](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->