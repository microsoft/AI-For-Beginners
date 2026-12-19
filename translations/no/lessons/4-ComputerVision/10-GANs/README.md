# Generative adversarial-nettverk

I forrige del lærte vi om **generative modeller**: modeller som kan generere nye bilder som ligner på bildene i treningsdatasettet. VAE var et godt eksempel på en generativ modell.

## [Quiz før leksjonen](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Hvis vi derimot prøver å generere noe virkelig meningsfylt, som et maleri med rimelig oppløsning, med VAE, vil vi se at treningen ikke konvergerer godt. For dette bruksområdet bør vi lære om en annen arkitektur som er spesielt utviklet for generative modeller – **Generative adversarial-nettverk**, eller GAN-er.

Hovedideen bak en GAN er å ha to nevrale nettverk som trenes mot hverandre:

<img src="../../../../../translated_images/no/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Bilde av [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Litt terminologi:
> * **Generator** er et nettverk som tar inn en tilfeldig vektor og produserer et bilde
> * **Diskriminator** er et nettverk som tar inn et bilde, og skal avgjøre om det er et ekte bilde (fra treningsdatasettet), eller om det ble generert av en generator. Det er i hovedsak en bildek klassifikator.

### Diskriminator

Arkitekturen til en diskriminator skiller seg ikke fra et vanlig nettverk for bildekategorisering. I det enkleste tilfellet kan det være en fullt tilkoblet klassifikator, men det vil mest sannsynlig være et [konvolusjonsnettverk](../07-ConvNets/README.md).

> ✅ En GAN basert på konvolusjonsnettverk kalles en [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

En CNN-diskriminator består av følgende lag: flere konvolusjoner + pooling (med avtakende romlig størrelse) og ett eller flere fullt tilkoblede lag for å få en «feature vector», samt en endelig binær klassifikator.

> ✅ «Pooling» er i denne sammenhengen en teknikk som reduserer bildestørrelsen. «Pooling-lag reduserer dimensjonene til data ved å kombinere utdataene fra grupper av nevroner i ett lag til ett enkelt nevron i det neste laget.» – [kilde](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generator

En generator er litt mer komplisert. Du kan se på den som en omvendt diskriminator. Den starter med en latent vektor (i stedet for en feature vector), og har et fullt tilkoblet lag som konverterer den til den nødvendige størrelsen/formen, etterfulgt av dekonvolusjoner + oppskalering. Dette ligner på *dekoder* delen av en [autoencoder](../09-Autoencoders/README.md).

> ✅ Siden konvolusjonslaget er implementert som et lineært filter som beveger seg over bildet, ligner dekonvolusjon i hovedsak på konvolusjon og kan implementeres med samme laglogikk.

<img src="../../../../../translated_images/no/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Bilde av [Dmitry Soshnikov](http://soshnikov.com)

### Trening av GAN-en

GAN-er kalles **adversarielle** fordi det er en konstant konkurranse mellom generatoren og diskriminatoren. I løpet av denne konkurransen blir både generatoren og diskriminatoren bedre, slik at nettverket lærer å lage stadig bedre bilder.

Treningen foregår i to trinn:

* **Trening av diskriminatoren**. Denne oppgaven er ganske enkel: Vi genererer en gruppe bilder med generatoren, merker dem med 0 for å angi at de er falske, og henter en gruppe bilder fra inndatasettet (med etiketten 1, som angir ekte bilder). Vi får et *diskriminatortap*, og utfører tilbakepropagering.
* **Trening av generatoren**. Dette er litt mer komplisert, fordi vi ikke kjenner det forventede resultatet for generatoren direkte. Vi tar hele GAN-nettverket, som består av en generator etterfulgt av en diskriminator, mater det med tilfeldige vektorer og forventer at resultatet skal være 1 (som tilsvarer ekte bilder). Deretter fryser vi diskriminatorens parametere (vi vil ikke at den skal trenes i dette trinnet)og utfører tilbakepropagering.

I løpet av denne prosessen synker verken generatorens eller diskriminatorens tap særlig mye. I en ideell situasjon bør de svinge, noe som gjenspeiler at begge nettverkene forbedrer ytelsen sin.

## ✍️ Øvelser: GAN-er

* [GAN-notatbok i TensorFlow/Keras](GANTF.ipynb)
* [GAN-notatbok i PyTorch](GANPyTorch.ipynb)

### Problemer med GAN-trening

GAN-er er kjent for å være spesielt vanskelige å trene. Her er noen problemer:

* **Moduskollaps**. Generatoren produserer et begrenset utvalg bilder som kan lure diskriminatoren, i stedet for å fange opp mangfoldet i treningsdataene.
* **Følsomhet for hyperparametere**. Ofte ser du at en GAN ikke konvergerer i det hele tatt, før en plutselig reduksjon av læringsraten fører til konvergens.
* Opprettholde en **balanse** mellom generatoren og diskriminatoren. I mange tilfeller kan diskriminatortapet raskt bli null, noe som gjør at generatoren ikke kan trenes videre. For å løse dette kan vi prøve å angi ulike læringsrater for generatoren og diskriminatoren, eller hoppe over trening av diskriminatoren hvis tapet allerede er svært lavt.
* Trening med **høy oppløsning**. I likhet med problemet med autoenkodere skyldes dette problemet at rekonstruksjon gjennom for mange lag i et konvolusjonsnettverk fører til artefakter. Dette problemet løses vanligvis med såkalt **progressiv oppbygging**, der først noen få lag trenes på bilder med lav oppløsning, før lag «låses opp» eller legges til. En annen løsning er å legge til ekstra forbindelser mellom lagene og trene på flere oppløsninger samtidig – se denne [artikkelen om Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) for mer informasjon.

## Stiloverføring

GAN-er er en flott måte å generere kunstneriske bilder på. En annen interessant teknikk kalles **stiloverføring**, som tar ett **innholdsbilde**, og tegner det på nytt i en annen stil ved å bruke filtre fra et **stilbilde**. 

Slik fungerer det:
* Vi starter med et tilfeldig støybilde (eller med et innholdsbilde, men for å forstå det er det enklere å starte med tilfeldig støy)
* Målet vårt er å lage et bilde som ligner både på innholdsbildet og stilbildet. Dette avgjøres av to tapsfunksjoner:
   - **Innholdstap** beregnes ut fra egenskapene som CNN-et trekker ut fra det gjeldende bildet og innholdsbildet i bestemte lag
   - **Stiltap** beregnes mellom det gjeldende bildet og stilbildet på en smart måte ved hjelp av Gram-matriser (du finner mer informasjon i [eksempelnotatboken](StyleTransfer.ipynb))
* For å gjøre bildet jevnere og fjerne støy legger vi også til **variasjonstap**, som beregner den gjennomsnittlige avstanden mellom nabopiksler
* Den viktigste optimaliseringssløyfen justerer det gjeldende bildet ved hjelp av gradientnedstigning (eller en annen optimaliseringsalgoritme) for å minimere det totale tapet, som er et vektet gjennomsnitt av alle de tre tapene. 

## ✍️ Eksempel: [Stiloverføring](StyleTransfer.ipynb)

## En moderne tilnærming: vertsbaserte bildemodeller

I dag er mange bildegeneratorer og bilderedigeringsverktøy bygget på diffusjonsmodeller i stedet for GAN-er. En diffusjonsmodell starter med tilfeldig støy og fjerner den trinnvis, veiledet av en tekstmelding. Hvis du vil prøve en vertsbasert modell av denne typen, viser den valgfrie [laboratorieøvelsen med MAI-bildemodeller](../X1-MAIVision/README.md) hvordan du kan generere og redigere bilder. Den krever en Azure-konto, koster penger per bilde og ble testet direkte på én modell 2026-12-11. Den erstatter ikke denne leksjonen: Her lærer du hvordan en generator og en diskriminator trenes mot hverandre.

## [Quiz etter leksjonen](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Konklusjon

I denne leksjonen lærte du om GAN-er og hvordan du trener dem. Du lærte også om de spesielle utfordringene denne typen nevrale nettverk kan møte, og noen strategier for å håndtere dem.

## 🚀 Utfordring

Gå gjennom [notatboken om stiloverføring](StyleTransfer.ipynb) med dine egne bilder.

## Repetisjon og selvstudium

Les mer om GAN-er i disse ressursene:

* Marco Pasini, [10 Lessons I Learned Training GANs for one Year](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), en *de facto* GAN-arkitektur det er verdt å se nærmere på
* [Creating Generative Art using GANs on Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Oppgave

Gå tilbake til en av de to notatbøkene som hører til denne leksjonen, og tren GAN-en på nytt med dine egne bilder. Hva kan du lage?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->