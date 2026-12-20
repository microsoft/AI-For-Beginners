# Autoenkodrar

När vi tränar CNN:er är ett av problemen att vi behöver mycket märkt data. Vid bildklassificering behöver vi dela in bilder i olika klasser, vilket kräver manuellt arbete.

## [Förhandsquiz](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Vi kanske däremot vill använda rå (omärkt) data för att träna CNN-funktionsutvinnare, vilket kallas **självsuperviserad inlärning**. I stället för etiketter använder vi träningsbilderna både som nätverkets indata och utdata. Huvudidén med en **autoenkoder** är att vi har ett **kodarnätverk** som omvandlar en indatabild till ett slags **latent rum** (vanligtvis bara en vektor av mindre storlek), och sedan ett **avkodarnätverk**, vars mål är att återskapa den ursprungliga bilden.

> ✅ En [autoenkoder](https://wikipedia.org/wiki/Autoencoder) är ”en typ av artificiellt neuronnätverk som används för att lära sig effektiva kodningar av omärkt data.”

Eftersom vi tränar en autoenkoder för att fånga så mycket information som möjligt från den ursprungliga bilden, så att den kan återskapas korrekt, försöker nätverket hitta den bästa **inbäddningen** av indatabilder för att fånga deras innebörd.

![Diagram över en autoenkoder](../../../../../translated_images/sv/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Bild från [Keras-bloggen](https://blog.keras.io/building-autoencoders-in-keras.html)

## Användningsområden för autoenkodrar

Även om det i sig inte verkar användbart att återskapa ursprungliga bilder, finns det några användningsområden där autoenkodrar är särskilt användbara:

* **Minska bilders dimension för visualisering** eller **träna bildinbäddningar**. Autoenkodrar ger vanligtvis bättre resultat än PCA, eftersom de tar hänsyn till bildernas rumsliga egenskaper och hierarkiska särdrag.
* **Brusreducering**, det vill säga att ta bort brus från bilden. Eftersom brus innehåller mycket oanvändbar information kan autoenkodern inte få plats med allt i ett relativt litet latent rum, och fångar därför bara de viktiga delarna av bilden. När vi tränar brusreducerare börjar vi med ursprungliga bilder och använder bilder med artificiellt tillagt brus som indata till autoenkodern.
* **Superupplösning**, öka bildernas upplösning. Vi börjar med högupplösta bilder och använder bilder med lägre upplösning som indata till autoenkodern.
* **Generativa modeller**. När vi har tränat autoenkodern kan avkodardelen användas för att skapa nya objekt med utgångspunkt från slumpmässiga latenta vektorer.

## Variational Autoencoders (VAE)

Traditionella autoenkodrar minskar på något sätt dimensionerna hos indatan och hittar de viktiga särdragen i indatabilderna. De latenta vektorerna är dock ofta svåra att tolka. Om vi tar MNIST-datasetet som exempel är det med andra ord inte lätt att avgöra vilka siffror olika latenta vektorer motsvarar, eftersom närliggande latenta vektorer inte nödvändigtvis motsvarar samma siffror.

Å andra sidan är det bättre att ha en viss förståelse för det latenta rummet när man tränar *generativa* modeller. Den här idén leder oss till **variational auto-encoder** (VAE).

VAE är en autoenkoder som lär sig att förutsäga en *statistisk fördelning* för de latenta parametrarna, den så kallade **latenta fördelningen**. Vi kanske till exempel vill att de latenta vektorerna ska vara normalfördelade med ett medelvärde z<sub>mean</sub> och en standardavvikelse z<sub>sigma</sub> (både medelvärdet och standardavvikelsen är vektorer med dimensionaliteten d). Kodaren i en VAE lär sig att förutsäga dessa parametrar, och därefter tar avkodaren en slumpmässig vektor från den här fördelningen för att återskapa objektet.

Sammanfattningsvis:

 * Från indatavektorn förutsäger vi `z_mean` och `z_log_sigma` (i stället för att förutsäga själva standardavvikelsen förutsäger vi dess logaritm)
 * Vi samplar en vektor `sample` från fördelningen N(z<sub>mean</sub>,exp(z<sub>log\_sigma</sub>))
 * Avkodaren försöker avkoda den ursprungliga bilden med `sample` som indatavektor

 <img src="../../../../../translated_images/sv/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Bild från [det här blogginlägget](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) av Isaak Dykeman

Variational autoencoders använder en komplex förlustfunktion som består av två delar:

* **Rekonstruktionsförlust** är den förlustfunktion som visar hur nära en återskapad bild ligger målbilden (den kan vara medelkvadratfelet, eller MSE). Det är samma förlustfunktion som i vanliga autoenkodrar.
* **KL-förlust**, som ser till att fördelningarna för den latenta variabeln förblir nära en normalfördelning. Den bygger på begreppet [Kullback-Leibler-divergens](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) – ett mått för att uppskatta hur lika två statistiska fördelningar är.

En viktig fördel med VAE:er är att de gör det relativt enkelt att generera nya bilder, eftersom vi vet vilken fördelning vi ska sampla latenta vektorer från. Om vi till exempel tränar en VAE med en 2D-latentvektor på MNIST kan vi sedan variera komponenterna i den latenta vektorn för att få olika siffror:

<img alt="vaemnist" src="../../../../../translated_images/sv/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Bild av [Dmitry Soshnikov](http://soshnikov.com)

Lägg märke till hur bilderna övergår i varandra när vi börjar hämta latenta vektorer från olika delar av det latenta parameterutrymmet. Vi kan också visualisera det här rummet i 2D:

<img alt="vaemnist cluster" src="../../../../../translated_images/sv/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Bild av [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Övningar: Autoenkodrar

Lär dig mer om autoenkodrar i följande tillhörande notebook-filer:

* [Autoenkodrar i TensorFlow](AutoencodersTF.ipynb)
* [Autoenkodrar i PyTorch](AutoEncodersPyTorch.ipynb)

VAE-avsnittet i TensorFlow-notebooken använder äldre API:er för grafläge och är inte kompatibelt med Keras 3. Använd följande för en aktuell implementation: [Keras VAE-exempel](https://keras.io/examples/generative/vae/).

## Autoenkodrars egenskaper

* **Dataspecifika** – de fungerar bara bra med den typ av bilder som de har tränats på. Om vi till exempel tränar ett nätverk för superupplösning på blommor fungerar det inte bra på porträtt. Det beror på att nätverket kan skapa en bild med högre upplösning genom att hämta fina detaljer från särdrag som det lärt sig från träningsdatasetet.
* **Förlustbehäftade** – den återskapade bilden är inte identisk med originalbilden. Förlustens egenskaper bestäms av den *förlustfunktion* som används under träningen
* Fungerar med **omärkt data**

## [Quiz efter föreläsningen](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Slutsats

I den här lektionen har du lärt dig om olika typer av autoenkodrar som AI-forskare kan använda. Du har lärt dig att bygga dem och använda dem för att återskapa bilder. Du har också lärt dig om VAE:er och hur de kan användas för att generera nya bilder.

## 🚀 Utmaning

I den här lektionen har du lärt dig hur autoenkodrar kan användas för bilder. Men de kan också användas för musik! Ta en titt på Magenta-projektets [MusicVAE](https://magenta.tensorflow.org/music-vae) projekt, som använder autoenkodrar för att lära sig återskapa musik. Gör några [experiment](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) med det här biblioteket för att se vad du kan skapa.

## [Quiz efter föreläsningen](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Repetition och självstudier

Läs mer om autoenkodrar i följande resurser:

* [Bygg autoenkodrar i Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Blogginlägg på NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Variational Autoencoders förklarade](https://kvfrans.com/variational-autoencoders-explained/)
* [Villkorade Variational Autoencoders](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Uppgift

I slutet av [den här notebook-filen med TensorFlow](AutoencodersTF.ipynb)hittar du en ”task” – använd den som din uppgift.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->