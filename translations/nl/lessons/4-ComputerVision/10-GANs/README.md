# Generatieve adversarialnetwerken

In de vorige sectie hebben we geleerd over **generatieve modellen**: modellen die nieuwe afbeeldingen kunnen genereren die lijken op de afbeeldingen in de trainingsdataset. VAE was een goed voorbeeld van een generatief model.

## [Quiz voorafgaand aan de les](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Als we echter met VAE iets echt betekenisvols proberen te genereren, zoals een schilderij met een redelijke resolutie, zien we dat de training niet goed convergeert. Voor deze toepassing moeten we een andere architectuur leren kennen die specifiek is gericht op generatieve modellen: de **Generatieve adversarialnetwerken**, of GAN's.

Het belangrijkste idee achter een GAN is dat twee neurale netwerken tegen elkaar worden getraind:

<img src="../../../../../translated_images/nl/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Afbeelding van [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Een paar begrippen:
> * **Generator** is een netwerk dat een willekeurige vector als invoer neemt en daaruit een afbeelding genereert
> * **Discriminator** is een netwerk dat een afbeelding als invoer neemt en moet bepalen of het een echte afbeelding is (uit de trainingsdataset)of dat deze door een generator is gegenereerd. Het is in feite een afbeeldingsclassificator.

### Discriminator

De architectuur van de discriminator verschilt niet van die van een gewoon netwerk voor afbeeldingsclassificatie. In het eenvoudigste geval kan het een volledig verbonden classificator zijn, maar waarschijnlijk is het een [convolutioneel netwerk](../07-ConvNets/README.md).

> ✅ Een GAN op basis van convolutionele netwerken wordt een [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

Een CNN-discriminator bestaat uit de volgende lagen: meerdere convoluties en poolinglagen (met een afnemende ruimtelijke omvang) en een of meer volledig verbonden lagen om een 'featurevector' te verkrijgen, gevolgd door een binaire eindclassificator.

> ✅ 'Pooling' is in deze context een techniek om de afbeelding kleiner te maken. 'Poolinglagen verkleinen de dimensies van gegevens door de uitvoer van groepen neuronen in de ene laag samen te voegen tot één neuron in de volgende laag.' - [bron](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generator

Een generator is iets ingewikkelder. Je kunt deze beschouwen als een omgekeerde discriminator. Beginnend met een latente vector (in plaats van een featurevector)heeft deze een volledig verbonden laag om de vector om te zetten naar de vereiste grootte/en vorm, gevolgd door deconvoluties en opschaling. Dit is vergelijkbaar met het *decoder* gedeelte van een [autoencoder](../09-Autoencoders/README.md).

> ✅ Omdat een convolutielaag is geïmplementeerd als een lineair filter dat over de afbeelding beweegt, lijkt deconvolutie in wezen op convolutie en kan deze met dezelfde laaglogica worden geïmplementeerd.

<img src="../../../../../translated_images/nl/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Afbeelding van [Dmitry Soshnikov](http://soshnikov.com)

### De GAN trainen

GAN's worden **adversarieel** genoemd omdat er voortdurend een competitie is tussen de generator en de discriminator. Tijdens deze competitie verbeteren zowel de generator als de discriminator, waardoor het netwerk steeds betere afbeeldingen leert maken.

De training verloopt in twee fasen:

* **De discriminator trainen**. Deze taak is vrij eenvoudig: we genereren een batch afbeeldingen met de generator en labelen deze met 0, wat staat voor een nepafbeelding. Daarnaast nemen we een batch afbeeldingen uit de invoerdataset (met label 1, een echte afbeelding). We berekenen een bepaalde *discriminator-loss*, en voeren backpropagation uit.
* **De generator trainen**. Dit is iets ingewikkelder, omdat we de verwachte uitvoer van de generator niet rechtstreeks kennen. We nemen het volledige GAN-netwerk, dat bestaat uit een generator gevolgd door een discriminator, voeren er enkele willekeurige vectoren aan toe en verwachten als resultaat 1 (wat overeenkomt met echte afbeeldingen). Vervolgens bevriezen we de parameters van de discriminator (we willen niet dat deze tijdens deze stap wordt getraind)en voeren backpropagation uit.

Tijdens dit proces dalen de losses van zowel de generator als de discriminator niet veel. In de ideale situatie zouden ze schommelen, wat aangeeft dat beide netwerken hun prestaties verbeteren.

## ✍️ Oefeningen: GAN's

* [GAN-notebook in TensorFlow/Keras](GANTF.ipynb)
* [GAN-notebook in PyTorch](GANPyTorch.ipynb)

### Problemen bij het trainen van GAN's

GAN's staan erom bekend bijzonder moeilijk te trainen te zijn. Dit zijn enkele problemen:

* **Mode collapse**. De generator produceert een beperkte variatie aan afbeeldingen die de discriminator kunnen misleiden, in plaats van de diversiteit van de trainingsgegevens vast te leggen.
* **Gevoeligheid voor hyperparameters**. Vaak zie je dat een GAN helemaal niet convergeert en dat een plotselinge verlaging van de leersnelheid vervolgens tot convergentie leidt.
* Een **evenwicht** bewaren tussen de generator en de discriminator. In veel gevallen kan de discriminator-loss snel tot nul dalen, waardoor de generator niet verder kan worden getraind. Om dit te voorkomen, kunnen we proberen verschillende leersnelheden voor de generator en discriminator in te stellen, of de training van de discriminator over te slaan als de loss al erg laag is.
* Trainen op **hoge resolutie**. Net als bij autoencoders ontstaat dit probleem doordat het reconstrueren van te veel lagen van een convolutioneel netwerk tot artefacten leidt. Dit probleem wordt doorgaans opgelost met de zogenaamde **progressieve groei**, waarbij eerst enkele lagen worden getraind met afbeeldingen met een lage resolutie en daarna lagen worden 'gedeblokkeerd' of toegevoegd. Een andere oplossing is om extra verbindingen tussen lagen toe te voegen en meerdere resoluties tegelijk te trainen. Zie dit artikel over [Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) voor meer informatie.

## Stijloverdracht

GAN's zijn een uitstekende manier om artistieke afbeeldingen te genereren. Een andere interessante techniek is de zogenaamde **stijloverdracht**, waarbij een **inhoudsafbeelding**, wordt genomen en opnieuw wordt getekend in een andere stijl, met filters uit een **stijlafbeelding**. 

De werkwijze is als volgt:
* We beginnen met een afbeelding met willekeurige ruis (of met een inhoudsafbeelding, maar om het goed te begrijpen is het eenvoudiger om met willekeurige ruis te beginnen)
* We willen een afbeelding maken die zowel op de inhoudsafbeelding als op de stijlafbeelding lijkt. Dit wordt bepaald door twee loss-functies:
   - **Inhoudsverlies** wordt berekend op basis van de kenmerken die de CNN in bepaalde lagen uit de huidige afbeelding en de inhoudsafbeelding haalt
   - **Stijlverlies** wordt op een slimme manier berekend tussen de huidige afbeelding en de stijlafbeelding met behulp van Gram-matrices (meer informatie in het [voorbeeldnotebook](StyleTransfer.ipynb))
* Om de afbeelding vloeiender te maken en ruis te verwijderen, introduceren we ook **Variatieverlies**, dat de gemiddelde afstand tussen aangrenzende pixels berekent
* De belangrijkste optimalisatielus past de huidige afbeelding aan met behulp van gradiëntafdaling (of een ander optimalisatiealgoritme) om de totale loss te minimaliseren, die een gewogen som van alle drie de losses is. 

## ✍️ Voorbeeld: [Stijloverdracht](StyleTransfer.ipynb)

## Een moderne aanpak: gehoste afbeeldingsmodellen

Tegenwoordig zijn veel afbeeldingsgeneratoren en -bewerkers gebaseerd op diffus modellen in plaats van GAN's. Een diffusmodel begint met willekeurige ruis en verwijdert die stap voor stap, gestuurd door een tekstprompt. Als je een gehost model van dit type wilt uitproberen, laat het optionele [MAI image models lab](../X1-MAIVision/README.md) zien hoe je afbeeldingen kunt genereren en bewerken. Hiervoor is een Azure-account nodig, het kost geld per afbeelding en het is op 2026-12-11 live getest met één model. Het vervangt deze les niet: hier leer je hoe een generator en een discriminator tegen elkaar worden getraind.

## [Quiz na afloop van de les](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Conclusie

In deze les heb je geleerd over GAN's en hoe je ze traint. Je hebt ook geleerd over de bijzondere uitdagingen waarmee dit type neuraal netwerk te maken kan krijgen en over enkele strategieën om die het hoofd te bieden.

## 🚀 Uitdaging

Doorloop het [notebook over stijloverdracht](StyleTransfer.ipynb) met je eigen afbeeldingen.

## Herhaling en zelfstudie

Lees voor meer informatie over GAN's deze bronnen:

* Marco Pasini, [10 lessen die ik heb geleerd tijdens een jaar GAN's trainen](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), een *de facto* GAN-architectuur om te bekijken
* [Generatieve kunst maken met GAN's op Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Opdracht

Ga opnieuw aan de slag met een van de twee notebooks bij deze les en train de GAN opnieuw met je eigen afbeeldingen. Wat kun je maken?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->