# Konvolusjonelle nevrale nettverk

Vi har tidligere sett at nevrale nettverk er ganske gode til å håndtere bilder, og at selv et perceptron med ett lag kan gjenkjenne håndskrevne sifre fra MNIST-datasettet med rimelig god nøyaktighet. MNIST-datasettet er imidlertid svært spesielt, og alle sifrene er sentrert i bildet, noe som gjør oppgaven enklere.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/13)

I virkeligheten vil vi kunne gjenkjenne objekter i et bilde uavhengig av nøyaktig hvor de befinner seg. Datasyn skiller seg fra generell klassifisering fordi vi, når vi prøver å finne et bestemt objekt i bildet, skanner bildet på jakt etter bestemte **mønstre** og kombinasjoner av dem. Når vi for eksempel leter etter en katt, kan vi først se etter vannrette linjer som kan danne værhår. Deretter kan en bestemt kombinasjon av værhår fortelle oss at bildet faktisk viser en katt. Den relative plasseringen og tilstedeværelsen av bestemte mønstre er viktig, ikke den nøyaktige plasseringen i bildet.

For å hente ut mønstre skal vi bruke begrepet **konvolusjonsfiltre**. Som du vet, representeres et bilde av en 2D-matrise eller en 3D-tensor med fargedybde. Å bruke et filter betyr at vi tar en forholdsvis liten **filterkjernematrise** og for hver piksel i originalbildet beregner det vektede gjennomsnittet av nabopunktene. Vi kan se for oss at et lite vindu glir over hele bildet og beregner gjennomsnittet av alle pikslene i henhold til vektene i filterkjernematrisen.

![Filter for vertikale kanter](../../../../../translated_images/no/filter-vert.b7148390ca0bc356.webp) | ![Filter for horisontale kanter](../../../../../translated_images/no/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Bilde av Dmitry Soshnikov

Hvis vi for eksempel bruker 3x3-filtre for vertikale og horisontale kanter på MNIST-sifrene, kan vi få frem markeringer (f.eks. høye verdier) der det finnes vertikale og horisontale kanter i originalbildet. Disse to filtrene kan altså brukes til å «lete etter» kanter. På samme måte kan vi utforme ulike filtre for å lete etter andre enkle mønstre:

<img src="../../../../../translated_images/no/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Bilde fra [Leung-Malik-filterbanken](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Selv om vi kan utforme filtrene manuelt for å hente ut bestemte mønstre, kan vi også utforme nettverket slik at det lærer mønstrene automatisk. Dette er en av hovedideene bak CNN-er.

## Hovedideene bak CNN-er

CNN-er fungerer ut fra følgende viktige ideer:

* Konvolusjonsfiltre kan hente ut mønstre
* Vi kan utforme nettverket slik at filtrene trenes automatisk
* Vi kan bruke den samme fremgangsmåten til å finne mønstre i egenskaper på høyt nivå, ikke bare i originalbildet. CNN-er henter dermed ut egenskaper hierarkisk, fra kombinasjoner av piksler på lavt nivå til kombinasjoner av bildedeler på høyere nivå.

![Hierarkisk uttrekking av egenskaper](../../../../../translated_images/no/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Bilde fra [en artikkel av Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), basert på [forskningen deres](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Øvelser: Konvolusjonelle nevrale nettverk

La oss fortsette å utforske hvordan konvolusjonelle nevrale nettverk fungerer, og hvordan vi kan lage filtre som kan trenes, ved å arbeide oss gjennom de tilhørende notatbøkene:

* [Konvolusjonelle nevrale nettverk – PyTorch](ConvNetsPyTorch.ipynb)
* [Konvolusjonelle nevrale nettverk – TensorFlow](ConvNetsTF.ipynb)

## Pyramidearkitektur

De fleste CNN-er som brukes til bildebehandling, følger en såkalt pyramidearkitektur. Det første konvolusjonslaget som brukes på originalbildene, har vanligvis et relativt lite antall filtre (8-16), som svarer til ulike pikselkombinasjoner, for eksempel horisontale/og vertikale linjer i streker. På neste nivå reduserer vi nettverkets romlige dimensjon og øker antallet filtre, som svarer til flere mulige kombinasjoner av enkle egenskaper. For hvert lag vi beveger oss gjennom mot den endelige klassifikatoren, blir bildets romlige dimensjoner mindre, mens antallet filtre øker.

La oss se på arkitekturen til VGG-16 som eksempel. Dette nettverket oppnådde 92,7 % nøyaktighet i ImageNets topp-5-klassifisering i 2014:

![ImageNet-lag](../../../../../translated_images/no/vgg-16-arch1.d901a5583b3a51ba.webp)

![ImageNet-pyramide](../../../../../translated_images/no/vgg-16-arch.64ff2137f50dd49f.webp)

> Bilde fra [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## De mest kjente CNN-arkitekturene

[Fortsett å lære om de mest kjente CNN-arkitekturene](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->