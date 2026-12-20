# Konvolutionelle neurale netværk

Vi har tidligere set, at neurale netværk er ret gode til at håndtere billeder, og at selv et perceptron med ét lag kan genkende håndskrevne cifre fra MNIST-datasættet med rimelig nøjagtighed. MNIST-datasættet er dog meget specielt, og alle cifrene er centreret i billedet, hvilket gør opgaven enklere.

## [Quiz før forelæsningen](https://ff-quizzes.netlify.app/en/ai/quiz/13)

I virkelige situationer vil vi kunne genkende objekter på et billede uanset deres præcise placering. Computer vision adskiller sig fra generel klassifikation, fordi vi, når vi prøver at finde et bestemt objekt på billedet, gennemgår billedet på udkig efter bestemte **mønstre** og deres kombinationer. Når vi for eksempel leder efter en kat, kan vi først kigge efter vandrette linjer, der kan danne knurhår, og derefter kan en bestemt kombination af knurhår fortælle os, at det faktisk er et billede af en kat. Mønstrenes relative placering og tilstedeværelse er vigtig, ikke deres præcise placering på billedet.

For at udtrække mønstre bruger vi begrebet **konvolutionsfiltre**. Som du ved, repræsenteres et billede af en 2D-matrix eller en 3D-tensor med farvedybde. Når vi anvender et filter, tager vi en relativt lille **filterkernel** matrix og beregner for hver pixel i det oprindelige billede det vægtede gennemsnit med de nærliggende punkter. Vi kan se det som et lille vindue, der glider hen over hele billedet og beregner gennemsnittet af alle pixels i henhold til vægtene i filterkernelmatricen.

![Lodret kantfilter](../../../../../translated_images/da/filter-vert.b7148390ca0bc356.webp) | ![Vandret kantfilter](../../../../../translated_images/da/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Billede af Dmitry Soshnikov

Hvis vi for eksempel anvender lodrette og vandrette kantfiltre på 3x3 på MNIST-cifrene, kan vi få fremhævet (f.eks. høje værdier) de steder, hvor der er lodrette og vandrette kanter i det oprindelige billede. De to filtre kan altså bruges til at "lede efter" kanter. På samme måde kan vi udforme forskellige filtre til at lede efter andre mønstre på lavt niveau:

<img src="../../../../../translated_images/da/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Billede fra [Leung-Malik-filterbanken](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Selvom vi kan udforme filtre manuelt til at udtrække bestemte mønstre, kan vi også udforme netværket, så det lærer mønstrene automatisk. Dette er en af hovedidéerne bag CNN.

## Hovedidéerne bag CNN

CNN'er fungerer ud fra følgende vigtige idéer:

* Konvolutionsfiltre kan udtrække mønstre
* Vi kan udforme netværket, så filtrene trænes automatisk
* Vi kan bruge den samme tilgang til at finde mønstre i funktioner på højt niveau, ikke kun i det oprindelige billede. CNN'ers funktionsudtrækning foregår derfor hierarkisk, fra kombinationer af pixels på lavt niveau til kombinationer af billeddele på højere niveau.

![Hierarkisk funktionsudtrækning](../../../../../translated_images/da/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Billede fra [en artikel af Hislop-Lynch](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), baseret på [deres forskning](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Øvelser: Konvolutionelle neurale netværk

Lad os fortsætte med at undersøge, hvordan konvolutionelle neurale netværk fungerer, og hvordan vi kan opnå filtre, der kan trænes, ved at arbejde med de tilsvarende notesbøger:

* [Konvolutionelle neurale netværk - PyTorch](ConvNetsPyTorch.ipynb)
* [Konvolutionelle neurale netværk - TensorFlow](ConvNetsTF.ipynb)

## Pyramidearkitektur

De fleste CNN'er, der bruges til billedbehandling, følger en såkaldt pyramidearkitektur. Det første konvolutionslag, der anvendes på de oprindelige billeder, har typisk et relativt lille antal filtre (8-16), som svarer til forskellige kombinationer af pixels, såsom vandrette/og lodrette streglinjer. På det næste niveau reducerer vi netværkets rumlige dimension og øger antallet af filtre, hvilket svarer til flere mulige kombinationer af simple egenskaber. For hvert lag, efterhånden som vi nærmer os den endelige klassifikator, mindskes billedets rumlige dimensioner, og antallet af filtre vokser.

Lad os som eksempel se på arkitekturen i VGG-16, et netværk, der opnåede en nøjagtighed på 92.7% i ImageNets top-5-klassifikation i 2014:

![ImageNet-lag](../../../../../translated_images/da/vgg-16-arch1.d901a5583b3a51ba.webp)

![ImageNet-pyramide](../../../../../translated_images/da/vgg-16-arch.64ff2137f50dd49f.webp)

> Billede fra [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## De mest kendte CNN-arkitekturer

[Fortsæt med at studere de mest kendte CNN-arkitekturer](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->