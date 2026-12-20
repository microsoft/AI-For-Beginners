# Recurrente neurale netwerken

## [Quiz vooraf](https://ff-quizzes.netlify.app/en/ai/quiz/31)

In eerdere secties gebruikten we rijke semantische representaties van tekst en een eenvoudige lineaire classifier boven op de embeddings. Deze architectuur legt de geaggregeerde betekenis van woorden in een zin vast, maar houdt geen rekening met de **volgorde** van woorden, omdat de aggregatiebewerking boven op de embeddings deze informatie uit de oorspronkelijke tekst verwijdert. Omdat deze modellen de woordvolgorde niet kunnen modelleren, kunnen ze geen complexere of ambiguere taken uitvoeren, zoals tekst genereren of vragen beantwoorden.

Om de betekenis van een tekstsequentie vast te leggen, moeten we een andere neurale-netwerkarchitectuur gebruiken, die een **recurrent neuraal netwerk**, of RNN wordt genoemd. Bij een RNN voeren we onze zin symbool voor symbool door het netwerk, en het netwerk produceert een bepaalde **toestand**, die we vervolgens samen met het volgende symbool opnieuw aan het netwerk aanbieden.

![RNN](../../../../../translated_images/nl/rnn.27f5c29c53d727b5.webp)

> Afbeelding van de auteur

Gegeven de invoersequentie van tokens X<sub>0</sub>,...,X<sub>n</sub>, maakt een RNN een reeks neurale-netwerkblokken en traint deze reeks end-to-end met behulp van backpropagation. Elk netwerkblok neemt een paar (X<sub>i</sub>,S<sub>i</sub>) als invoer en produceert S<sub>i+1</sub> als resultaat. De uiteindelijke toestand S<sub>n</sub> of (uitvoer Y<sub>n</sub>) wordt naar een lineaire classifier gestuurd om het resultaat te produceren. Alle netwerkblokken delen dezelfde gewichten en worden end-to-end getraind met één backpropagation-pass.

Omdat toestandsvectoren S<sub>0</sub>,...,S<sub>n</sub> door het netwerk worden doorgegeven, kan het sequentiële afhankelijkheden tussen woorden leren. Als bijvoorbeeld het woord *niet* ergens in de sequentie voorkomt, kan het leren bepaalde elementen in de toestandsvector te ontkennen, wat resulteert in ontkenning.

> ✅ Omdat de gewichten van alle RNN-blokken in de bovenstaande afbeelding gedeeld worden, kan dezelfde afbeelding worden weergegeven als één blok (rechts) met een recursieve feedbacklus, die de uitvoertoestand van het netwerk terugvoert naar de invoer.

## Anatomie van een RNN-cel

Laten we bekijken hoe een eenvoudige RNN-cel is opgebouwd. Deze accepteert de vorige toestand S<sub>i-1</sub> en het huidige symbool X<sub>i</sub> als invoer, en moet de uitvoertoestand S<sub>i</sub> (produceren. Soms zijn we ook geïnteresseerd in een andere uitvoer Y<sub>i</sub>, zoals bij generatieve netwerken).

Een eenvoudige RNN-cel bevat twee gewichtsmatrices: de ene transformeert een invoersymbool (laten we deze W noemen), en de andere transformeert een invoertoestand (H). In dit geval wordt de uitvoer van het netwerk als volgt berekend: &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), waarbij &sigma; de activeringsfunctie is en b een extra bias is.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/nl/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Afbeelding van de auteur

In veel gevallen worden invoertokens door de embeddinglaag gevoerd voordat ze de RNN ingaan, om de dimensionaliteit te verkleinen. In dat geval, als de dimensie van de invoervectoren *emb_size*, is en de toestandsvector *hid_size* is, dan is de grootte van W *emb_size*&times;*hid_size*, en de grootte van H *hid_size*&times;*hid_size*.

## Long Short-Term Memory (LSTM)

Een van de belangrijkste problemen van klassieke RNN's is het zogenaamde probleem van **verdwijnende gradiënten** . Omdat RNN's end-to-end worden getraind in één backpropagation-pass, is het moeilijk om fouten naar de eerste lagen van het netwerk terug te voeren. Daardoor kan het netwerk geen verbanden tussen ver uit elkaar liggende tokens leren. Een manier om dit probleem te vermijden, is het introduceren van **expliciet toestandsbeheer** met behulp van zogenaamde **poorten**. Er zijn twee bekende architecturen van dit type: **Long Short-Term Memory** (LSTM) en **Gated Relay Unit** (GRU).

![Afbeelding van een voorbeeld van een long short-term memory-cel](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Bron van de afbeelding nog te bepalen

Het LSTM-netwerk is op vergelijkbare wijze opgebouwd als een RNN, maar er zijn twee toestanden die van laag naar laag worden doorgegeven: de eigenlijke toestand C en de verborgen vector H. Bij elke eenheid wordt de verborgen vector H<sub>i</sub> samengevoegd met invoer X<sub>i</sub>, en bepalen ze via **poorten**. wat er met de toestand C gebeurt. Elke poort is een neuraal netwerk met een sigmoid-activering (met een uitvoer in het bereik [0,1]), die je als een bitsgewijs masker kunt beschouwen wanneer je deze met de toestandsvector vermenigvuldigt. Er zijn de volgende poorten (van links naar rechts in de bovenstaande afbeelding):

* De **vergeetpoort** neemt een verborgen vector en bepaalt welke componenten van vector C we moeten vergeten en welke we moeten behouden.
* De **invoerpoort** neemt informatie uit de invoer- en verborgen vectoren en voegt deze toe aan de toestand.
* De **uitvoerpoort** transformeert de toestand via een lineaire laag met een *tanh* -activering en selecteert vervolgens enkele componenten ervan met behulp van een verborgen vector H<sub>i</sub> om een nieuwe toestand C<sub>i+1</sub>.

te produceren. Je kunt de componenten van toestand C zien als vlaggen die aan- en uitgezet kunnen worden. Wanneer we bijvoorbeeld de naam *Alice* in de sequentie tegenkomen, kunnen we aannemen dat deze naar een vrouwelijk personage verwijst en de vlag in de toestand aanzetten die aangeeft dat er een vrouwelijk zelfstandig naamwoord in de zin staat. Wanneer we later de woordgroep *en Tom*, tegenkomen, zetten we de vlag aan die aangeeft dat er een meervoudig zelfstandig naamwoord is. Door de toestand te manipuleren kunnen we dus vermoedelijk de grammaticale eigenschappen van zinsdelen bijhouden.

> ✅ Een uitstekende bron om de werking van een LSTM van binnenuit te begrijpen, is dit geweldige artikel [Understanding LSTM Networks](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) van Christopher Olah.

## Bidirectionele en meerlagige RNN's

We hebben recurrente netwerken besproken die in één richting werken, van het begin van een sequentie tot het einde. Dat lijkt logisch, omdat het overeenkomt met de manier waarop we lezen en naar spraak luisteren. Omdat we in veel praktische situaties echter willekeurig toegang hebben tot de invoersequentie, kan het zinvol zijn om recurrente berekeningen in beide richtingen uit te voeren. Zulke netwerken worden **bidirectionele** RNN's genoemd. Bij een bidirectioneel netwerk hebben we twee verborgen toestandsvectoren nodig, één voor elke richting.

Een recurrent netwerk, unidirectioneel of bidirectioneel, legt bepaalde patronen in een sequentie vast en kan deze opslaan in een toestandsvector of doorgeven aan de uitvoer. Net als bij convolutionele netwerken kunnen we een andere recurrente laag boven op de eerste bouwen om patronen op een hoger niveau vast te leggen en voort te bouwen op de patronen op laag niveau die de eerste laag heeft geëxtraheerd. Dit brengt ons bij het concept van een **meerlagige RNN** die bestaat uit twee of meer recurrente netwerken, waarbij de uitvoer van de vorige laag als invoer aan de volgende laag wordt doorgegeven.

![Afbeelding van een meerlagige long short-term memory-RNN](../../../../../translated_images/nl/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Afbeelding uit [dit geweldige artikel](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) van Fernando López*

## ✍️ Oefeningen: Embeddings

Ga verder met je leertraject in de volgende notebooks:

* [RNN's met PyTorch](RNNPyTorch.ipynb)
* [RNN's met TensorFlow](RNNTF.ipynb)

## Conclusie

In deze eenheid hebben we gezien dat RNN's gebruikt kunnen worden voor sequentieclassificatie, maar in feite kunnen ze nog veel meer taken uitvoeren, zoals tekstgeneratie, automatische vertaling en meer. We behandelen die taken in de volgende eenheid.

## 🚀 Uitdaging

Lees wat literatuur over LSTM's en denk na over hun toepassingen:

- [Grid Long Short-Term Memory](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Show, Attend and Tell: Neural Image Caption
Generation with Visual Attention](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Quiz na afloop](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Herhaling en zelfstudie

- [Understanding LSTM Networks](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) van Christopher Olah.

## [Opdracht: Notebooks](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->