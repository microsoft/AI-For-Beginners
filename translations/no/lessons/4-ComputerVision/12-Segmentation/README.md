# Segmentering

Vi har tidligere lært om objektdeteksjon, som gjør det mulig for oss å lokalisere objekter i bildet ved å forutsi deres *avgrensningsbokser*. Men for noen oppgaver trenger vi ikke bare avgrensningsbokser, men også mer presis lokalisering av objekter. Denne oppgaven kalles  **segmentering**.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentering kan betraktes som **pikselklassifisering**, mens for **hver** piksel i bildet må vi forutsi klassen dens (*bakgrunn* som én av klassene). Det finnes to hovedalgoritmer for segmentering:

* **Semantisk segmentering** forteller bare hvilken klasse pikselen tilhører, og skiller ikke mellom ulike objekter av samme klasse
* **Instanssegmentering** deler klassene inn i ulike instanser.

For instanssegmentering er disse sauene ulike objekter, men i semantisk segmentering representeres alle sauene av én klasse.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/no/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Bilde fra [dette blogginnlegget](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Det finnes ulike nevrale arkitekturer for segmentering, men de har alle samme struktur. På en måte ligner den på autoenkoderen du lærte om tidligere, men i stedet for å dekonstruere originalbildet er målet vårt å dekonstruere en **maske**. En segmenteringsmodell består altså av følgende deler:

* **Koder** henter ut egenskaper fra inndataene
* **Dekoder** gjør disse egenskapene om til **maskebildet**, med samme størrelse og et antall kanaler som tilsvarer antallet klasser.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/no/segm.92442f2cb42ff4fa.webp" width="80%">

> Bilde fra [denne publikasjonen](https://arxiv.org/pdf/2001.05566.pdf)

Vi bør særlig nevne tapsfunksjonen som brukes til segmentering. Når vi bruker klassiske autoenkodere, må vi måle likheten mellom to bilder, og vi kan bruke gjennomsnittlig kvadratfeil (MSE) for å gjøre det. Ved segmentering representerer hver piksel i målmaskebildet klassenummeret (one-hot-kodet langs den tredje dimensjonen), så vi må bruke tapsfunksjoner som er spesifikke for klassifisering – kryssentropitap, beregnet som gjennomsnitt over alle pikslene. Hvis masken er binær, brukes **binært kryssentropitap** (BCE) .

> ✅ One-hot-koding er en måte å kode en klasseetikett som en vektor med lengde lik antallet klasser. Ta en titt på [denne artikkelen](https://datagy.io/sklearn-one-hot-encode/) om denne teknikken.

## Segmentering for medisinsk bildebehandling

I denne leksjonen skal vi se segmentering i praksis ved å trene modellen til å gjenkjenne menneskelige nevi (også kjent som føflekker) i medisinske bilder. Bildene er hentet fra PH²-dermoskopidatabasen, som er beskrevet i [artikkelen fra 2013 av Mendonça og kolleger](https://doi.org/10.1109/EMBC.2013.6610779). Koblingen til det tidligere arkivet er utilgjengelig, og en gjeldende autorisert nedlasting og vilkårene for den er ikke verifisert. Se merknaden om oppsett av datasettet i en av de to notatbøkene før du fortsetter. Datasettet inneholder 200 bilder fordelt på tre klasser: typisk nevus, atypisk nevus og melanom. Alle bildene inneholder også en tilhørende **maske** som avgrenser nevuset.

> ✅ Denne teknikken egner seg spesielt godt for denne typen medisinsk bildebehandling, men hvilke andre praktiske bruksområder kan du se for deg?

<img alt="navi" src="../../../../../translated_images/no/navi.2f20b727910110ea.webp"/>

> Bilde fra PH<sup>2</sup> -databasen

Vi skal trene en modell til å segmentere alle nevi fra bakgrunnen.

## ✍️ Øvelser: Semantisk segmentering

Åpne notatbøkene nedenfor for å lære mer om ulike arkitekturer for semantisk segmentering, øve på å bruke dem og se dem i praksis.

* [Semantisk segmentering med PyTorch](SemanticSegmentationPytorch.ipynb)
* [Semantisk segmentering med TensorFlow](SemanticSegmentationTF.ipynb)

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Konklusjon

Segmentering er en svært kraftig teknikk for bildeklassifisering, som går utover avgrensningsbokser og klassifiserer på pikselnivå. Teknikken brukes blant annet innen medisinsk bildebehandling.

## 🚀 Utfordring

Kroppssegmentering er bare én av de vanlige oppgavene vi kan utføre med bilder av mennesker. Andre viktige oppgaver omfatter **skjelettdeteksjon** og **poseregistrering**. Prøv [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) biblioteket for å se hvordan poseregistrering kan brukes.

## Gjennomgang og selvstudium

Denne [Wikipedia-artikkelen](https://wikipedia.org/wiki/Image_segmentation) gir en god oversikt over de ulike bruksområdene for denne teknikken. Les mer på egen hånd om underområdene instanssegmentering og panoptisk segmentering innen dette fagfeltet.

## [Oppgave](lab/README.md)

I denne laboratorieoppgaven kan du prøve **segmentering av menneskekroppen** ved hjelp av [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) fra Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->