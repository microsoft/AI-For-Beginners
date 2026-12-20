# Autoenkodere

Når vi trener CNN-er, er et av problemene at vi trenger mye merkede data. Ved bildeklassifisering må vi dele bilder inn i ulike klasser, noe som krever manuelt arbeid.

## [Quiz før forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Vi kan imidlertid ønske å bruke rå (umerkede) data til å trene CNN-funksjonsuttrekkere. Dette kalles **selvveiledet læring**. I stedet for etiketter bruker vi treningsbilder både som nettverksinndata og -utdata. Hovedideen bak en **autoenkoder** er at vi har et **kodernettverk** som konverterer inndatabildet til et slags **latentrom** (som vanligvis bare er en vektor med en viss mindre dimensjon), og deretter et **dekodernettverk**, som skal rekonstruere det opprinnelige bildet.

> ✅ En [autoenkoder](https://wikipedia.org/wiki/Autoencoder) er «en type kunstig nevralt nettverk som brukes til å lære effektive kodinger av umerkede data».

Siden vi trener en autoenkoder til å fange opp så mye informasjon som mulig fra det opprinnelige bildet for å rekonstruere det nøyaktig, prøver nettverket å finne den beste **representasjonen** av inndataene for å fange opp betydningen.л.

![Diagram over en autoenkoder](../../../../../translated_images/no/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Bilde fra [Keras-bloggen](https://blog.keras.io/building-autoencoders-in-keras.html)

## Bruksområder for autoenkodere

Selv om det i seg selv ikke virker nyttig å rekonstruere de opprinnelige bildene, finnes det noen situasjoner der autoenkodere er spesielt nyttige:

* **Redusere dimensjonen til bilder for visualisering** eller **trening av bildeembeddinger**. Autoenkodere gir vanligvis bedre resultater enn PCA fordi de tar hensyn til bildenes romlige egenskaper og hierarkiske trekk.
* **Støyfjerning**, det vil si å fjerne støy fra bildet. Siden støy inneholder mye unyttig informasjon, kan ikke autoenkoderen tilpasse seg alt dette i et relativt lite latentrom, og fanger derfor bare opp den viktige delen av bildet. Når vi trener modeller for støyfjerning, begynner vi med originale bilder og bruker bilder med kunstig tilført støy som inndata til autoenkoderen.
* **Superoppløsning**, å øke bildeoppløsningen. Vi begynner med bilder med høy oppløsning og bruker et bilde med lavere oppløsning som inndata til autoenkoderen.
* **Generative modeller**. Når vi har trent autoenkoderen, kan dekoderdelen brukes til å lage nye objekter med utgangspunkt i tilfeldige latente vektorer.

## Variasjonelle autoenkodere (VAE)

Tradisjonelle autoenkodere reduserer på en eller annen måte dimensjonen til inndataene og finner de viktige egenskapene ved inndatabildene. De latente vektorene gir imidlertid ofte ikke særlig mening. Med MNIST-datasettet som eksempel er det med andre ord ikke enkelt å finne ut hvilke sifre som svarer til ulike latente vektorer, fordi nærliggende latente vektorer ikke nødvendigvis svarer til de samme sifrene.

Når vi derimot trener *generative* modeller, er det bedre å ha en viss forståelse av latentrommet. Denne ideen leder oss til **variasjonelle autoenkodere** (VAE).

VAE er autoenkoderen som lærer å predikere *statistisk fordeling* for de latente parameterne, den såkalte **latente fordelingen**. Vi kan for eksempel ønske at latente vektorer skal være normalfordelte med et gjennomsnitt z<sub>gjennomsnitt</sub> og et standardavvik z<sub>sigma</sub> (både gjennomsnittet og standardavviket er vektorer med en dimensjon d). Koderen i en VAE lærer å predikere disse parameterne, og dekoderen trekker deretter en tilfeldig vektor fra denne fordelingen for å rekonstruere objektet.

Kort oppsummert:

 * Fra inndatavektoren predikerer vi `z_mean` og `z_log_sigma` (i stedet for å predikere selve standardavviket predikerer vi logaritmen av det)
 * Vi trekker en vektor `sample` fra fordelingen N(z<sub>gjennomsnitt</sub>,exp(z<sub>log\_sigma</sub>))
 * Dekoderen prøver å dekode det opprinnelige bildet ved hjelp av `sample` som inndatavektor

 <img src="../../../../../translated_images/no/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Bilde fra [dette blogginnlegget](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) av Isaak Dykeman

Variasjonelle autoenkodere bruker en kompleks tapsfunksjon som består av to deler:

* **Rekonstruksjonstap** er tapsfunksjonen som viser hvor nær det rekonstruerte bildet er målbildet (det kan være gjennomsnittlig kvadratfeil (Mean Squared Error, MSE)). Det er den samme tapsfunksjonen som i vanlige autoenkodere.
* **KL-tap**, som sørger for at fordelingene til de latente variablene holder seg nær en normalfordeling. Det bygger på begrepet [Kullback–Leibler-divergens](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) – et mål på hvor like to statistiske fordelinger er.

En viktig fordel med VAE-er er at de gjør det relativt enkelt å generere nye bilder, fordi vi vet hvilken fordeling vi skal trekke latente vektorer fra. Hvis vi for eksempel trener en VAE med en 2D-latentvektor på MNIST, kan vi deretter variere komponentene i den latente vektoren for å få ulike sifre:

<img alt="vaemnist" src="../../../../../translated_images/no/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Bilde av [Dmitry Soshnikov](http://soshnikov.com)

Legg merke til hvordan bildene glir over i hverandre når vi begynner å hente latente vektorer fra ulike deler av det latente parameterrommet. Vi kan også visualisere dette rommet i 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/no/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Bilde av [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Øvelser: Autoenkodere

Lær mer om autoenkodere i disse tilhørende notatbøkene:

* [Autoenkodere i TensorFlow](AutoencodersTF.ipynb)
* [Autoenkodere i PyTorch](AutoEncodersPyTorch.ipynb)

VAE-delen av TensorFlow-notatboken bruker eldre API-er for grafmodus og er ikke kompatibel med Keras 3. For en oppdatert implementasjon kan du bruke [Keras-eksempelet på en VAE](https://keras.io/examples/generative/vae/).

## Egenskaper ved autoenkodere

* **Dataspesifikke** – de fungerer bare godt med den typen bilder de er trent på. Hvis vi for eksempel trener et nettverk for superoppløsning på blomster, vil det ikke fungere godt på portretter. Dette skyldes at nettverket kan lage bilder med høyere oppløsning ved å hente fine detaljer fra egenskaper det har lært fra treningsdatasettet.
* **Med tap** – det rekonstruerte bildet er ikke identisk med det opprinnelige bildet. Typen tap bestemmes av *tapsfunksjonen* som brukes under trening
* Fungerer med **umerkede data**

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Konklusjon

I denne leksjonen lærte du om de ulike typene autoenkodere som er tilgjengelige for KI-forskere. Du lærte å bygge dem og bruke dem til å rekonstruere bilder. Du lærte også om VAE-er og hvordan de kan brukes til å generere nye bilder.

## 🚀 Utfordring

I denne leksjonen lærte du om bruk av autoenkodere på bilder. De kan imidlertid også brukes på musikk! Ta en titt på Magenta-prosjektets [MusicVAE](https://magenta.tensorflow.org/music-vae) -prosjekt, som bruker autoenkodere til å lære å rekonstruere musikk. Gjør noen [eksperimenter](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) med dette biblioteket for å se hva du kan lage.

## [Quiz etter forelesningen](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Repetisjon og selvstudium

Les mer om autoenkodere i disse ressursene:

* [Bygging av autoenkodere i Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Blogginnlegg på NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Variasjonelle autoenkodere forklart](https://kvfrans.com/variational-autoencoders-explained/)
* [Betingede variasjonelle autoenkodere](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Oppgave

På slutten av [denne notatboken med TensorFlow](AutoencodersTF.ipynb)finner du en «oppgave» – bruk den som innleveringsoppgave.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->