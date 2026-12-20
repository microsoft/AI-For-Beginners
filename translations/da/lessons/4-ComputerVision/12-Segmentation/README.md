# Segmentering

Vi har tidligere lært om objektgenkendelse, som gør det muligt at lokalisere objekter i billedet ved at forudsige deres *afgrænsningsbokse*. Men til nogle opgaver har vi ikke kun brug for afgrænsningsbokse, men også for en mere præcis lokalisering af objekter. Denne opgave kaldes  **segmentering**.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentering kan betragtes som **pixelklassifikation**, hvor **hver** pixel i billedet skal vi forudsige dens klasse (*baggrund* som er én af klasserne). Der er to hovedtyper af segmenteringsalgoritmer:

* **Semantisk segmentering** angiver kun pixelklassen og skelner ikke mellem forskellige objekter i samme klasse
* **Instanssegmentering** opdeler klasser i forskellige instanser.

Ved instanssegmentering er fårene forskellige objekter, men ved semantisk segmentering repræsenteres alle fårene af én klasse.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/da/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Billede fra [dette blogindlæg](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Der findes forskellige neurale arkitekturer til segmentering, men de har alle den samme struktur. På en måde minder det om den autoencoder, du tidligere har lært om, men i stedet for at dekonstruere det oprindelige billede er målet at dekonstruere et **maske**. En segmenteringsmodel består altså af følgende dele:

* **Encoder** udtrækker egenskaber fra inputbilledet
* **Decoder** omdanner disse egenskaber til **maskebilledet**, med samme størrelse og et antal kanaler, der svarer til antallet af klasser.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/da/segm.92442f2cb42ff4fa.webp" width="80%">

> Billede fra [denne publikation](https://arxiv.org/pdf/2001.05566.pdf)

Vi bør især nævne tabsfunktionen, der bruges til segmentering. Ved brug af klassiske autoencodere skal vi måle ligheden mellem to billeder, og vi kan bruge middelkvadratfejlen (MSE) til det. Ved segmentering repræsenterer hver pixel i målmaskebilledet klassenummeret (one-hot-kodet langs den tredje dimension), så vi skal bruge tabsfunktioner, der er specifikke for klassifikation – krydsentropitab, beregnet som gennemsnittet over alle pixels. Hvis masken er binær, bruges **binært krydsentropitab** (BCE) .

> ✅ One-hot-kodning er en måde at kode en klasseetiket som en vektor med en længde, der svarer til antallet af klasser. Se [denne artikel](https://datagy.io/sklearn-one-hot-encode/) om teknikken.

## Segmentering til medicinsk billedbehandling

I denne lektion ser vi segmentering i praksis ved at træne netværket til at genkende menneskelige nævi (også kendt som modermærker) på medicinske billeder. Billederne stammer fra den dermoskopiske billeddatabase PH², der beskrives i [Mendonça m.fl.s artikel fra 2013](https://doi.org/10.1109/EMBC.2013.6610779). Linket til det tidligere arkiv er ikke længere tilgængeligt, og en aktuel godkendt download samt dens vilkår er ikke blevet verificeret. Se noten om opsætning af datasættet i en af notesbøgerne, før du fortsætter. Dette datasæt indeholder 200 billeder med tre klasser: typisk nævus, atypisk nævus og melanom. Alle billeder indeholder også en tilhørende **maske** som afgrænser nævusset.

> ✅ Denne teknik er særligt velegnet til denne type medicinsk billedbehandling, men hvilke andre anvendelser i den virkelige verden kan du forestille dig?

<img alt="navi" src="../../../../../translated_images/da/navi.2f20b727910110ea.webp"/>

> Billede fra PH<sup>2</sup> databasen

Vi træner en model til at segmentere alle nævi fra deres baggrund.

## ✍️ Øvelser: Semantisk segmentering

Åbn notesbøgerne nedenfor for at lære mere om forskellige arkitekturer til semantisk segmentering, øve dig i at arbejde med dem og se dem i praksis.

* [Semantisk segmentering med Pytorch](SemanticSegmentationPytorch.ipynb)
* [Semantisk segmentering med TensorFlow](SemanticSegmentationTF.ipynb)

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Konklusion

Segmentering er en meget effektiv teknik til billedklassifikation, som går videre end afgrænsningsbokse og klassificerer på pixelniveau. Teknikken bruges blandt andet inden for medicinsk billedbehandling.

## 🚀 Udfordring

Segmentering af kroppen er blot én af de almindelige opgaver, vi kan udføre med billeder af mennesker. Andre vigtige opgaver omfatter **skeletregistrering** og **poseregistrering**. Prøv [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) biblioteket for at se, hvordan poseregistrering kan bruges.

## Gennemgang og selvstudium

Denne [Wikipedia-artikel](https://wikipedia.org/wiki/Image_segmentation) giver et godt overblik over de forskellige anvendelser af denne teknik. Lær mere på egen hånd om underområderne instanssegmentering og panoptisk segmentering inden for dette forskningsfelt.

## [Opgave](lab/README.md)

Prøv i denne øvelse **segmentering af menneskekroppen** med [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) fra Kaggle.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->