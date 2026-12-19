# Auto-encoders

Bij het trainen van CNN's is een van de problemen dat we veel gelabelde gegevens nodig hebben. Bij beeldclassificatie moeten we afbeeldingen in verschillende klassen indelen, wat handmatig werk vereist.

## [Quiz vóór de les](https://ff-quizzes.netlify.app/en/ai/quiz/17)

We kunnen echter ruwe (ongelabelde) gegevens willen gebruiken om CNN-kenmerkextractors te trainen; dit wordt **zelfbegeleerd leren**. genoemd. In plaats van labels gebruiken we trainingsafbeeldingen zowel als netwerkinvoer als -uitvoer. Het belangrijkste idee van een **auto-encoder** is dat we een **encodernetwerk** hebben dat de invoerafbeelding omzet in een bepaalde **latente ruimte** (meestal gewoon een vector met een kleinere omvang), en vervolgens het **decodernetwerk**, als doel heeft de oorspronkelijke afbeelding te reconstrueren.

> ✅ Een [auto-encoder](https://wikipedia.org/wiki/Autoencoder) is "een type kunstmatig neuraal netwerk dat wordt gebruikt om efficiënte coderingen van ongelabelde gegevens te leren".

Omdat we een auto-encoder trainen om zo veel mogelijk informatie uit de oorspronkelijke afbeelding vast te leggen voor een nauwkeurige reconstructie, probeert het netwerk de beste **embedding** van invoerafbeeldingen te vinden om de betekenis vast te leggen.

![Diagram van een auto-encoder](../../../../../translated_images/nl/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Afbeelding afkomstig van [de Keras-blog](https://blog.keras.io/building-autoencoders-in-keras.html)

## Toepassingen van auto-encoders

Hoewel het reconstrueren van oorspronkelijke afbeeldingen op zichzelf niet nuttig lijkt, zijn er enkele toepassingen waarvoor auto-encoders bijzonder geschikt zijn:

* **De dimensie van afbeeldingen verkleinen voor visualisatie** of voor **het trainen van beeldembeddings**. Auto-encoders geven doorgaans betere resultaten dan PCA, omdat ze rekening houden met het ruimtelijke karakter van afbeeldingen en met hiërarchische kenmerken.
* **Ruis verwijderen**, oftewel ruis uit de afbeelding verwijderen. Omdat ruis veel nutteloze informatie bevat, kan een auto-encoder die niet volledig in een relatief kleine latente ruimte onderbrengen en legt hij dus alleen de belangrijke delen van de afbeelding vast. Bij het trainen van ruisverwijderaars beginnen we met de oorspronkelijke afbeeldingen en gebruiken we afbeeldingen waaraan kunstmatig ruis is toegevoegd als invoer voor de auto-encoder.
* **Superresolutie**, de resolutie van afbeeldingen verhogen. We beginnen met afbeeldingen met een hoge resolutie en gebruiken de afbeelding met een lagere resolutie als invoer voor de auto-encoder.
* **Generatieve modellen**. Zodra we de auto-encoder hebben getraind, kan het decodergedeelte worden gebruikt om nieuwe objecten te maken op basis van willekeurige latente vectoren.

## Variational auto-encoders (VAE)

Traditionele auto-encoders verkleinen op de een of andere manier de dimensie van de invoergegevens en bepalen daarbij de belangrijke kenmerken van de invoerafbeeldingen. Latente vectoren hebben echter vaak weinig betekenis. Neem bijvoorbeeld de MNIST-dataset: het is niet eenvoudig om te bepalen welke cijfers bij verschillende latente vectoren horen, omdat dicht bij elkaar liggende latente vectoren niet noodzakelijk met dezelfde cijfers overeenkomen.

Aan de andere kant is het voor het trainen van *generatieve* modellen beter om enige kennis van de latente ruimte te hebben. Dit idee leidt ons tot de **variational auto-encoder** (VAE).

Een VAE is een auto-encoder die leert de *statistische verdeling* van de latente parameters te voorspellen, de zogenaamde **latente verdeling**. We willen bijvoorbeeld misschien dat latente vectoren normaal verdeeld zijn, met een bepaald gemiddelde z<sub>gemiddelde</sub> en een standaardafwijking z<sub>sigma</sub> (waarbij zowel het gemiddelde als de standaardafwijking vectoren zijn met een bepaalde dimensionaliteit d). De encoder in een VAE leert deze parameters te voorspellen, waarna de decoder een willekeurige vector uit deze verdeling neemt om het object te reconstrueren.

Samengevat:

 * We voorspellen op basis van de invoervector `z_mean` en `z_log_sigma` (in plaats van de standaardafwijking zelf te voorspellen, voorspellen we de logaritme ervan)
 * We nemen een vector `sample` uit de verdeling N(z<sub>gemiddelde</sub>,exp(z<sub>log\_sigma</sub>))
 * De decoder probeert de oorspronkelijke afbeelding te decoderen met `sample` als invoervector

 <img src="../../../../../translated_images/nl/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Afbeelding afkomstig uit [dit blogbericht](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) van Isaak Dykeman

Variational auto-encoders gebruiken een complexe verliesfunctie die uit twee delen bestaat:

* **Reconstructieverlies** is de verliesfunctie die aangeeft hoe dicht een gereconstrueerde afbeelding bij de doelafbeelding ligt (dit kan Mean Squared Error (MSE) zijn). Dit is dezelfde verliesfunctie als bij gewone auto-encoders.
* **KL-verlies**, dat ervoor zorgt dat de verdelingen van latente variabelen dicht bij een normale verdeling blijven. Het is gebaseerd op het begrip [Kullback-Leibler-divergentie](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) — een maat om in te schatten hoe vergelijkbaar twee statistische verdelingen zijn.

Een belangrijk voordeel van VAE's is dat we er relatief eenvoudig nieuwe afbeeldingen mee kunnen genereren, omdat we weten uit welke verdeling we latente vectoren moeten trekken. Als we bijvoorbeeld een VAE met een 2D-latente vector trainen op MNIST, kunnen we vervolgens de componenten van de latente vector variëren om verschillende cijfers te krijgen:

<img alt="vaemnist" src="../../../../../translated_images/nl/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Afbeelding van [Dmitry Soshnikov](http://soshnikov.com)

Let op hoe afbeeldingen in elkaar overvloeien wanneer we latente vectoren uit verschillende delen van de latente parameterruimte nemen. We kunnen deze ruimte ook in 2D visualiseren:

<img alt="vaemnist cluster" src="../../../../../translated_images/nl/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Afbeelding van [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Oefeningen: auto-encoders

Leer meer over auto-encoders in deze bijbehorende notebooks:

* [Auto-encoders in TensorFlow](AutoencodersTF.ipynb)
* [Auto-encoders in PyTorch](AutoEncodersPyTorch.ipynb)

De VAE-sectie in de TensorFlow-notebook gebruikt verouderde API's voor de grafiekmodus en is niet compatibel met Keras 3. Gebruik voor een actuele implementatie het [Keras VAE-voorbeeld](https://keras.io/examples/generative/vae/).

## Eigenschappen van auto-encoders

* **Datasetspecifiek** — ze werken alleen goed met het soort afbeeldingen waarop ze zijn getraind. Als we bijvoorbeeld een superresolutienetwerk trainen op bloemen, werkt het niet goed op portretten. Dit komt doordat het netwerk afbeeldingen met een hogere resolutie kan maken door fijne details te halen uit kenmerken die het uit de trainingsdataset heeft geleerd.
* **Met verlies** — de gereconstrueerde afbeelding is niet hetzelfde als de oorspronkelijke afbeelding. De aard van het verlies wordt bepaald door de *verliesfunctie* die tijdens het trainen wordt gebruikt
* Werkt met **ongelabelde gegevens**

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Conclusie

In deze les heb je kennisgemaakt met de verschillende soorten auto-encoders die beschikbaar zijn voor AI-wetenschappers. Je hebt geleerd hoe je ze bouwt en gebruikt om afbeeldingen te reconstrueren. Ook heb je geleerd over de VAE en hoe je die gebruikt om nieuwe afbeeldingen te genereren.

## 🚀 Uitdaging

In deze les heb je geleerd hoe je auto-encoders voor afbeeldingen gebruikt. Ze kunnen echter ook voor muziek worden gebruikt! Bekijk het project van Magenta: [MusicVAE](https://magenta.tensorflow.org/music-vae) ; dit project gebruikt auto-encoders om muziek te leren reconstrueren. Voer enkele [experimenten](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) uit met deze bibliotheek en ontdek wat je kunt maken.

## [Quiz na de les](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Herhaling en zelfstudie

Lees ter naslag meer over auto-encoders in deze bronnen:

* [Auto-encoders bouwen in Keras](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Blogbericht op NeuroHive](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Variational auto-encoders uitgelegd](https://kvfrans.com/variational-autoencoders-explained/)
* [Conditionele variational auto-encoders](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Opdracht

Aan het einde van [deze notebook met TensorFlow](AutoencodersTF.ipynb)vind je een 'task' — gebruik die als opdracht.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->