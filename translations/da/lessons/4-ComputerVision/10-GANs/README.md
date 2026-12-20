# Generative adversarial networks

I det foregående afsnit lærte vi om **generative modeller**: modeller, der kan generere nye billeder, som ligner billederne i træningsdatasættet. VAE var et godt eksempel på en generativ model.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Men hvis vi forsøger at generere noget virkelig meningsfuldt, som et maleri i en rimelig opløsning, med VAE, vil vi se, at træningen ikke konvergerer særlig godt. Til dette formål bør vi lære om en anden arkitektur, der er specifikt udviklet til generative modeller – **generative adversarial networks**, eller GAN'er.

Hovedidéen bag en GAN er at have to neurale netværk, der trænes mod hinanden:

<img src="../../../../../translated_images/da/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Billede af [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Lidt terminologi:
> * **Generator** er et netværk, der tager en tilfældig vektor som input og producerer et billede som resultat
> * **Diskriminator** er et netværk, der tager et billede som input og skal afgøre, om det er et rigtigt billede (fra træningsdatasættet)eller om det blev genereret af en generator. Det er i bund og grund en billedklassifikator.

### Diskriminator

Diskriminatorens arkitektur adskiller sig ikke fra et almindeligt netværk til billedklassifikation. I det enkleste tilfælde kan det være en fuldt forbundet klassifikator, men det vil højst sandsynligt være et [konvolutionsnetværk](../07-ConvNets/README.md).

> ✅ En GAN baseret på konvolutionsnetværk kaldes en [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

En CNN-diskriminator består af følgende lag: flere konvolutions- og poolinglag (med en gradvist mindre rumlig størrelse) og et eller flere fuldt forbundne lag til at udtrække en »featurevektor« samt en endelig binær klassifikator.

> ✅ »Pooling« er i denne sammenhæng en teknik, der reducerer billedets størrelse. »Poolinglag reducerer dataenes dimensioner ved at kombinere outputtet fra grupper af neuroner i ét lag til én enkelt neuron i det næste lag.« – [kilde](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generator

En generator er lidt mere kompliceret. Man kan betragte den som en omvendt diskriminator. Med udgangspunkt i en latent vektor (i stedet for en featurevektor)har den et fuldt forbundet lag, der konverterer den til den nødvendige størrelse/og form, efterfulgt af dekonvolutioner og opskalering. Dette svarer til *dekoder* -delen af en [autoencoder](../09-Autoencoders/README.md).

> ✅ Da konvolutionslaget er implementeret som et lineært filter, der bevæger sig hen over billedet, minder dekonvolution grundlæggende om konvolution og kan implementeres ved hjælp af den samme laglogik.

<img src="../../../../../translated_images/da/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Billede af [Dmitry Soshnikov](http://soshnikov.com)

### Træning af GAN'en

GAN'er kaldes **adversarielle** fordi der er en konstant konkurrence mellem generatoren og diskriminatoren. Under denne konkurrence forbedres både generatoren og diskriminatoren, så netværket lærer at producere stadig bedre billeder.

Træningen foregår i to trin:

* **Træning af diskriminatoren**. Denne opgave er ret ligetil: Vi genererer et batch af billeder med generatoren og mærker dem med 0, som står for falske billeder, og tager et batch af billeder fra inputdatasættet (med mærkaten 1, som står for rigtige billeder). Vi får et *diskriminatortab*, og udfører backpropagation.
* **Træning af generatoren**. Dette er lidt mere kompliceret, fordi vi ikke kender det forventede output for generatoren direkte. Vi tager hele GAN-netværket, der består af en generator efterfulgt af en diskriminator, giver det nogle tilfældige vektorer som input og forventer, at resultatet er 1 (svarende til rigtige billeder). Derefter fryser vi diskriminatorens parametre (da vi ikke ønsker, at den trænes på dette trin)og udfører backpropagation.

Under denne proces falder hverken generatorens eller diskriminatorens tab nævneværdigt. I den ideelle situation bør de svinge, hvilket afspejler, at begge netværk forbedrer deres ydeevne.

## ✍️ Øvelser: GAN'er

* [GAN-notebook i TensorFlow/Keras](GANTF.ipynb)
* [GAN-notebook i PyTorch](GANPyTorch.ipynb)

### Problemer med træning af GAN'er

GAN'er er kendt for at være særligt svære at træne. Her er nogle af udfordringerne:

* **Tilstandskollaps**. Generatoren producerer et begrænset udvalg af billeder, der kan narre diskriminatoren, i stedet for at indfange mangfoldigheden i træningsdataene.
* **Følsomhed over for hyperparametre**. Ofte kan man se, at en GAN slet ikke konvergerer, hvorefter en pludselig sænkning af indlæringsraten fører til konvergens.
* At opretholde en **balance** mellem generatoren og diskriminatoren. I mange tilfælde kan diskriminatortabet hurtigt falde til nul, hvilket gør, at generatoren ikke kan trænes yderligere. For at løse dette kan vi prøve at indstille forskellige indlæringsrater for generatoren og diskriminatoren eller springe træningen af diskriminatoren over, hvis tabet allerede er meget lavt.
* Træning i **høj opløsning**. Dette problem afspejler det samme problem som med autoencodere og opstår, fordi rekonstruktion gennem for mange konvolutionslag fører til artefakter. Problemet løses typisk med såkaldt **progressiv vækst**, hvor først nogle få lag trænes på billeder med lav opløsning, hvorefter lag »låses op« eller tilføjes. En anden løsning er at tilføje ekstra forbindelser mellem lagene og træne flere opløsninger på én gang – se denne artikel om [Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) for flere oplysninger.

## Stiloverførsel

GAN'er er en fantastisk måde at generere kunstneriske billeder på. En anden interessant teknik kaldes **stiloverførsel**, hvor man tager et **indholdsbillede**, og tegner det på ny i en anden stil ved at anvende filtre fra et **stilsbillede**. 

Det fungerer på følgende måde:
* Vi starter med et tilfældigt støjbillede (eller med et indholdsbillede, men for at gøre det lettere at forstå er det nemmere at starte med tilfældig støj)
* Målet er at skabe et billede, der ligner både indholdsbilledet og stilsbilledet. Dette bestemmes af to tabsfunktioner:
   - **Indholdstab** beregnes ud fra de features, som CNN'et udtrækker fra det aktuelle billede og indholdsbilledet i bestemte lag
   - **Stilstab** beregnes mellem det aktuelle billede og stilsbilledet på en smart måde ved hjælp af Gram-matricer (flere oplysninger i [eksempelnotebooken](StyleTransfer.ipynb))
* For at gøre billedet mere jævnt og fjerne støj tilføjer vi også **variations-tab**, som beregner den gennemsnitlige afstand mellem nabopixels
* Den primære optimeringsløkke justerer det aktuelle billede ved hjælp af gradientnedstigning (eller en anden optimeringsalgoritme) for at minimere det samlede tab, som er en vægtet sum af alle tre tab. 

## ✍️ Eksempel: [Stiloverførsel](StyleTransfer.ipynb)

## En moderne tilgang: hostede billedmodeller

I dag er mange billedgeneratorer og -redigeringsværktøjer baseret på diffusionsmodeller i stedet for GAN'er. En diffusionsmodel starter med tilfældig støj og fjerner den trin for trin med vejledning fra en tekstprompt. Hvis du vil prøve en hostet model af denne type, viser det valgfrie [laboratorium for MAI-billedmodeller](../X1-MAIVision/README.md) hvordan man genererer og redigerer billeder. Det kræver en Azure-konto, koster penge for hvert billede og blev testet live på én model den 2026-12-11. Det erstatter ikke denne lektion: Her lærer du, hvordan en generator og en diskriminator trænes mod hinanden.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Konklusion

I denne lektion lærte du om GAN'er, og hvordan man træner dem. Du lærte også om de særlige udfordringer, som denne type neurale netværk kan møde, og om nogle strategier til at håndtere dem.

## 🚀 Udfordring

Gennemgå [notebooken om stiloverførsel](StyleTransfer.ipynb) med dine egne billeder.

## Gennemgang og selvstudium

Læs mere om GAN'er i disse ressourcer:

* Marco Pasini, [10 lektioner, jeg lærte af at træne GAN'er i ét år](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), en *de facto* GAN-arkitektur, der er værd at se nærmere på
* [Skab generativ kunst med GAN'er på Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Opgave

Gå tilbage til en af de to notebooks, der hører til denne lektion, og genoptræn GAN'en på dine egne billeder. Hvad kan du skabe?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->