# Kendte CNN-arkitekturer

### VGG-16

VGG-16 er et netværk, der opnåede en nøjagtighed på 92,7 % i ImageNets top-5-klassifikation i 2014. Det har følgende lagstruktur:

![ImageNet-lag](../../../../../translated_images/da/vgg-16-arch1.d901a5583b3a51ba.webp)

Som du kan se, følger VGG en traditionel pyramidearkitektur, der består af en sekvens af konvolutions- og poolinglag.

![ImageNet-pyramide](../../../../../translated_images/da/vgg-16-arch.64ff2137f50dd49f.webp)

> Billede fra [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet er en familie af modeller, der blev foreslået af Microsoft Research i 2015. Hovedideen bag ResNet er at bruge **residualblokke**:

<img src="../../../../../translated_images/da/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Billede fra [denne artikel](https://arxiv.org/pdf/1512.03385.pdf)

Grunden til at bruge en identitetsgenvej er at få vores lag til at forudsige **forskellen** mellem resultatet fra et tidligere lag og outputtet fra residualblokken – deraf navnet *residual*. Disse blokke er meget nemmere at træne, og man kan konstruere meget dybe netværk ved at stable mange af dem oven på hinanden (de mest almindelige varianter er ResNet-50, ResNet-101 og ResNet-152, hvor tallet angiver antallet af lag).

Du kan også betragte dette netværk som et, der kan tilpasse sin kompleksitet til datasættet. Når du begynder at træne netværket, er vægtværdierne små, og det meste af signalet går gennem identitetslagene, der fungerer som genveje. Efterhånden som træningen skrider frem, og vægtene bliver større, øges betydningen af netværkets parametre, og netværket tilpasser sig den nødvendige udtrykskraft for at kunne klassificere træningsbillederne korrekt.

### Google Inception

Google Inception-arkitekturen går et skridt videre med denne idé og opbygger hvert netværkslag som en kombination af flere forskellige forløb:

<img src="../../../../../translated_images/da/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Billede fra [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Her skal vi understrege 1x1-konvolutionernes rolle, fordi de ved første øjekast ikke giver mening. Hvorfor skulle vi anvende et 1x1-filter på billedet? Du skal dog huske, at konvolutionsfiltre også arbejder med flere dybdekanaler (oprindeligt RGB-farver og i efterfølgende lag kanaler for forskellige filtre), og 1x1-konvolution bruges til at blande disse inputkanaler ved hjælp af forskellige trænbare vægte. Den kan også betragtes som nedsampling (pooling) over kanaldimensionen.

Her er [et godt blogindlæg](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) om emnet, og [den oprindelige artikel](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet er en familie af modeller med reduceret størrelse, der egner sig til mobile enheder. Brug dem, hvis du har begrænsede ressourcer og kan give afkald på en smule nøjagtighed. Hovedideen bag dem er den såkaldte **dybdevis separabel konvolution**, som gør det muligt at repræsentere konvolutionsfiltre som en sammensætning af rumlige konvolutioner og 1x1-konvolution over dybdekanalerne. Dette reducerer antallet af parametre betydeligt, så netværket bliver mindre og samtidig lettere at træne med færre data.

Her er [et godt blogindlæg om MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Konklusion

I dette modul har du lært hovedideen bag neurale netværk til computersyn – konvolutionsnetværk. Arkitekturer fra den virkelige verden, som driver billedklassifikation, objektdetektion og endda netværk til billedgenerering, er alle baseret på CNN'er, blot med flere lag og nogle ekstra træningstricks.

## 🚀 Udfordring

I de tilhørende notesbøger er der noter nederst om, hvordan du kan opnå større nøjagtighed. Lav nogle eksperimenter for at se, om du kan opnå en højere nøjagtighed.

## [Quiz efter forelæsningen](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Gennemgang og selvstudium

CNN'er bruges oftest til computersynsopgaver, men de er generelt gode til at udtrække mønstre med fast størrelse. Hvis vi for eksempel arbejder med lyde, kan vi også bruge CNN'er til at finde bestemte mønstre i lydsignalet – i så fald ville filtrene være endimensionelle (og denne CNN ville blive kaldt 1D-CNN). Nogle gange bruges 3D-CNN også til at udtrække egenskaber i et flerdimensionalt rum, f.eks. bestemte hændelser, der forekommer i en video – CNN kan registrere bestemte mønstre i, hvordan egenskaber ændrer sig over tid. Læs mere, og lav selvstudium om andre opgaver, der kan løses med CNN'er.

## [Opgave](lab/README.md)

I denne øvelse skal du klassificere forskellige katteracer og hunderacer. Disse billeder er mere komplekse end MNIST-datasættet og har højere dimensioner, og der er mere end 10 klasser.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->