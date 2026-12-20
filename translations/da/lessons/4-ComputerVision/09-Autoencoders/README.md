# Autoencodere

Når vi træner CNN'er, er et af problemerne, at vi har brug for en stor mængde mærkede data. Ved billedklassificering skal vi opdele billeder i forskellige klasser, hvilket kræver manuelt arbejde.

## [Quiz før lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Men vi vil måske gerne bruge rå (umærkede) data til træning af CNN-funktionsudtrækkere, hvilket kaldes **selvovervåget læring**. I stedet for mærkater bruger vi træningsbilleder både som netværkets input og output. Hovedidéen bag en **autoencoder** er, at vi har et **encodernetværk** der konverterer inputbilledet til et **latent rum** (normalt er det blot en vektor af en mindre størrelse), og derefter et **decodernetværk**, hvis mål er at rekonstruere det oprindelige billede.

> ✅ En [autoencoder](https://wikipedia.org/wiki/Autoencoder) er "en type kunstigt neuralt netværk, der bruges til at lære effektive kodninger af umærkede data."

Da vi træner en autoencoder til at indfange så meget information som muligt fra det oprindelige billede med henblik på en nøjagtig rekonstruktion, forsøger netværket at finde den bedste **indlejring** af inputbilleder, så betydningen indfanges.

![Diagram over en autoencoder](../../../../../translated_images/da/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Billede fra [Keras-bloggen](https://blog.keras.io/building-autoencoders-in-keras.html)

## Scenarier, hvor autoencodere kan bruges

Selvom det ikke umiddelbart virker nyttigt at rekonstruere oprindelige billeder, er der nogle scenarier, hvor autoencodere er særligt nyttige:

* **Reduktion af billeders dimensioner med henblik på visualisering** eller **træning af billedindlejringer**. Autoencodere giver som regel bedre resultater end PCA, fordi de tager højde for billedernes rumlige karakter og hierarkiske egenskaber.
* **Støjreduktion**, dvs. fjernelse af støj fra billedet. Da støj indeholder en masse ubrugelig information, kan en autoencoder ikke få plads til det hele i et relativt lille latent rum, og den indfanger derfor kun den vigtige del af billedet. Når vi træner modeller til støjreduktion, starter vi med oprindelige billeder og bruger billeder med kunstigt tilføjet støj som input til autoencoderen.
* **Superopløsning**, forøgelse af billedopløsningen. Vi starter med billeder i høj opløsning og bruger et billede med lavere opløsning som input til autoencoderen.
* **Generative modeller**. Når vi har trænet autoencoderen, kan dekoderdelen bruges til at skabe nye objekter ud fra tilfældige latente vektorer.

## Variationsbaserede autoencodere (VAE)

Traditionelle autoencodere reducerer på en eller anden måde dimensionen af inputdataene og finder de vigtige egenskaber ved inputbillederne. De latente vektorer giver dog ofte ikke meget mening. Hvis vi for eksempel tager MNIST-datasættet, er det ikke nogen enkel opgave at finde ud af, hvilke cifre der svarer til forskellige latente vektorer, fordi vektorer, der ligger tæt på hinanden, ikke nødvendigvis svarer til de samme cifre.

Når vi derimod skal træne *generative* modeller, er det bedre at have en vis forståelse af det latente rum. Denne idé fører os til en **variationsbaseret autoencoder** (VAE).

VAE er en autoencoder, der lærer at forudsige en *statistisk fordeling* af de latente parametre, den såkaldte **latente fordeling**. Vi ønsker for eksempel måske, at de latente vektorer skal være normalfordelte med et gennemsnit z<sub>mean</sub> og en standardafvigelse z<sub>sigma</sub> (både gennemsnittet og standardafvigelsen er vektorer med en vis dimensionalitet d). Encoderen i en VAE lærer at forudsige disse parametre, hvorefter dekoderen tager en tilfældig vektor fra denne fordeling for at rekonstruere objektet.

For at opsummere:

 * Ud fra inputvektoren forudsiger vi `z_mean` og `z_log_sigma` (i stedet for at forudsige selve standardafvigelsen forudsiger vi dens logaritme)
 * Vi sampler en vektor `sample` fra fordelingen N(z<sub>mean</sub>,exp(z<sub>log\_sigma</sub>))
 * Dekoderen forsøger at afkode det oprindelige billede ved hjælp af `sample` som inputvektor

 <img src="../../../../../translated_images/da/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Billede fra [dette blogindlæg](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) af Isaak Dykeman

Variationsbaserede autoencodere bruger en kompleks tabsfunktion, der består af to dele:

* **Rekonstruktionstab** er tabsfunktionen, der viser, hvor tæt et rekonstrueret billede er på målbilledet (det kan være middelkvadratfejl (MSE)). Det er den samme tabsfunktion som i almindelige autoencodere.
* **KL-tab**, som sikrer, at fordelingen af den latente variabel forbliver tæt på normalfordelingen. Den bygger på begrebet [Kullback-Leibler-divergens](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) - et mål til at estimere, hvor ens to statistiske fordelinger er.

En vigtig fordel ved VAE'er er, at de gør det relativt nemt at generere nye billeder, fordi vi ved, hvilken fordeling vi skal sample latente vektorer fra. Hvis vi for eksempel træner en VAE med en 2D-latent vektor på MNIST, kan vi derefter variere komponenterne i den latente vektor for at få forskellige cifre:

<img alt="vaemnist" src="../../../../../translated_images/da/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Billede af [Dmitry Soshnikov](http://soshnikov.com)

Bemærk, hvordan billederne glider over i hinanden, når vi begynder at hente latente vektorer fra forskellige dele af det latente parameterområde. Vi kan også visualisere dette rum i 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/da/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Billede af [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Øvelser: Autoencodere

Lær mere om autoencodere i disse tilhørende notebooks:

* [Autoencodere i TensorFlow](AutoencodersTF.ipynb)
* [Autoencodere i PyTorch](AutoEncodersPyTorch.ipynb)

VAE-afsnittet i TensorFlow-notebooken bruger forældede API'er til grafisk tilstand og er ikke kompatibelt med Keras 3. Brug [Keras' VAE-eksempel](https://keras.io/examples/generative/vae/).

## Egenskaber ved autoencodere

* **Dataspecifikke** - de fungerer kun godt med den type billeder, de er blevet trænet på. Hvis vi for eksempel træner et superopløsningsnetværk på blomster, fungerer det ikke godt på portrætter. Det skyldes, at netværket kan skabe billeder med højere opløsning ved at hente fine detaljer fra egenskaber, det har lært fra træningsdatasættet.
* **Med tab** - det rekonstruerede billede er ikke det samme som det oprindelige billede. Tabet afhænger af den *tabsfunktion* der bruges under træningen
* Fungerer på **umærkede data**

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Konklusion

I denne lektion har du lært om de forskellige typer autoencodere, som AI-forskere kan bruge. Du har lært at bygge dem og bruge dem til at rekonstruere billeder. Du har også lært om VAE'er, og hvordan man bruger dem til at generere nye billeder.

## 🚀 Udfordring

I denne lektion har du lært om at bruge autoencodere til billeder. Men de kan også bruges til musik! Se [MusicVAE](https://magenta.tensorflow.org/music-vae) -projektet fra Magenta-projektet, som bruger autoencodere til at lære at rekonstruere musik. Lav nogle [eksperimenter](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) med dette bibliotek for at se, hvad du kan skabe.

## [Quiz efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Gennemgang og selvstudium

Læs mere om autoencodere i disse ressourcer:

* [Bygning af autoencodere i Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Blogindlæg på NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Variationsbaserede autoencodere forklaret](https://kvfrans.com/variational-autoencoders-explained/)
* [Betingede variationsbaserede autoencodere](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Opgave

I slutningen af [denne notebook med TensorFlow](AutoencodersTF.ipynb)finder du en "opgave" – brug den som din afleveringsopgave.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->