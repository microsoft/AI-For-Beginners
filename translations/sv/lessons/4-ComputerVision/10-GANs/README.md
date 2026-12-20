# Generativa adversariala nätverk

I föregående avsnitt lärde vi oss om **generativa modeller**: modeller som kan skapa nya bilder som liknar dem i träningsdatauppsättningen. VAE var ett bra exempel på en generativ modell.

## [Kunskapstest före lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Om vi däremot försöker skapa något verkligt meningsfullt, som en målning med rimlig upplösning, med VAE, ser vi att träningen inte konvergerar särskilt bra. För det här användningsområdet bör vi lära oss om en annan arkitektur som är särskilt inriktad på generativa modeller – **Generativa adversariala nätverk**, eller GAN.

Grundidén med en GAN är att låta två neurala nätverk tränas mot varandra:

<img src="../../../../../translated_images/sv/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Bild av [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Några begrepp:
> * **Generatorn** är ett nätverk som tar en slumpmässig vektor och skapar en bild som resultat
> * **Diskriminatorn** är ett nätverk som tar en bild och ska avgöra om den är en riktig bild (från träningsdatauppsättningen)eller om den skapades av en generator. Den är i grunden en bildklassificerare.

### Diskriminatorn

Diskriminatorns arkitektur skiljer sig inte från ett vanligt nätverk för bildklassificering. I det enklaste fallet kan det vara en fullständigt ansluten klassificerare, men troligare är att det är ett [konvolutionellt nätverk](../07-ConvNets/README.md).

> ✅ En GAN som bygger på konvolutionella nätverk kallas en [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

En CNN-diskriminator består av följande lager: flera konvolutioner och poolinglager (med minskande rumslig storlek) och ett eller flera fullständigt anslutna lager för att skapa en ”egenskapsvektor” samt en slutlig binär klassificerare.

> ✅ ”Pooling” är i det här sammanhanget en teknik som minskar bildens storlek. ”Poolinglager minskar datans dimensioner genom att kombinera utdata från grupper av neuroner i ett lager till en enda neuron i nästa lager.” – [källa](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generatorn

En generator är lite mer komplicerad. Du kan se den som en omvänd diskriminator. Med start från en latent vektor (i stället för en egenskapsvektor), har den ett fullständigt anslutet lager som omvandlar den till önskad storlek/och form, följt av dekonvolutioner och uppskalning. Det liknar *avkodardelen* av en [autoencoder](../09-Autoencoders/README.md).

> ✅ Eftersom konvolutionslagret är implementerat som ett linjärt filter som passerar över bilden, liknar dekonvolution i grunden konvolution och kan implementeras med samma lagerlogik.

<img src="../../../../../translated_images/sv/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Bild av [Dmitry Soshnikov](http://soshnikov.com)

### Träna GAN-nätverket

GAN:er kallas **adversariala** eftersom det pågår en ständig tävlan mellan generatorn och diskriminatorn. Under den här tävlan blir både generatorn och diskriminatorn bättre, vilket gör att nätverket lär sig att skapa allt bättre bilder.

Träningen sker i två steg:

* **Träna diskriminatorn**. Den här uppgiften är ganska enkel: vi genererar en omgång bilder med generatorn och märker dem med 0, vilket står för falsk bild, och hämtar en omgång bilder från indatauppsättningen (med etiketten 1, riktig bild). Vi får en *diskriminatorförlust*, och utför backpropagation.
* **Träna generatorn**. Det här är lite mer komplicerat, eftersom vi inte direkt känner till generatorns förväntade utdata. Vi tar hela GAN-nätverket, som består av en generator följd av en diskriminator, matar det med några slumpmässiga vektorer och förväntar oss resultatet 1 (som motsvarar riktiga bilder). Sedan fryser vi diskriminatorns parametrar (eftersom vi inte vill träna den i det här steget)och utför backpropagation.

Under den här processen minskar varken generatorns eller diskriminatorns förlust särskilt mycket. I en idealisk situation bör de pendla, vilket motsvarar att båda nätverken förbättrar sina prestanda.

## ✍️ Övningar: GAN

* [GAN-anteckningsbok i TensorFlow/Keras](GANTF.ipynb)
* [GAN-anteckningsbok i PyTorch](GANPyTorch.ipynb)

### Problem med GAN-träning

GAN:er är kända för att vara särskilt svåra att träna. Här är några problem:

* **Lägeskollaps**. Generatorn skapar en begränsad variation av bilder som kan lura diskriminatorn, i stället för att fånga träningsdatans mångfald.
* **Känslighet för hyperparametrar**. Ofta kan man se att en GAN inte konvergerar alls, men sedan plötsligt konvergerar när inlärningshastigheten minskas.
* Att upprätthålla en **balans** mellan generatorn och diskriminatorn. I många fall kan diskriminatorns förlust snabbt sjunka till noll, vilket gör att generatorn inte kan fortsätta tränas. För att komma till rätta med detta kan vi prova att använda olika inlärningshastigheter för generatorn och diskriminatorn eller hoppa över träningen av diskriminatorn om förlusten redan är tillräckligt låg.
* Träning med **hög upplösning**. Precis som med autoencoders uppstår det här problemet eftersom det leder till artefakter att återskapa alltför många lager i ett konvolutionellt nätverk. Problemet löses vanligtvis med så kallad **progressiv utökning**, där några lager först tränas på bilder med låg upplösning och sedan ”avblockeras” eller läggs till. En annan lösning är att lägga till extra kopplingar mellan lager och träna flera upplösningar samtidigt – se den här artikeln om [Multi-Scale Gradient GANs](https://arxiv.org/abs/1903.06048) för mer information.

## Stilöverföring

GAN:er är ett utmärkt sätt att skapa konstnärliga bilder. En annan intressant teknik kallas **stilöverföring**, och använder en **innehållsbild**, som ritas om i en annan stil genom att filter från en **stilbild**. 

Så här fungerar det:
* Vi börjar med en bild med slumpmässigt brus (eller med en innehållsbild, men för att förstå metoden är det lättare att börja med slumpmässigt brus)
* Målet är att skapa en bild som liknar både innehållsbilden och stilbilden. Det avgörs med hjälp av två förlustfunktioner:
   - **Innehållsförlust** beräknas utifrån egenskaper som CNN-nätverket extraherar från den aktuella bilden och innehållsbilden i vissa lager
   - **Stilförlust** beräknas mellan den aktuella bilden och stilbilden på ett smart sätt med hjälp av Gram-matriser (mer information finns i [exempelanteckningsboken](StyleTransfer.ipynb))
* För att göra bilden jämnare och ta bort brus lägger vi också till **variationsförlust**, som beräknar det genomsnittliga avståndet mellan närliggande bildpunkter
* Den huvudsakliga optimeringsslingan justerar den aktuella bilden med hjälp av gradientnedstigning (eller någon annan optimeringsalgoritm) för att minimera den totala förlusten, som är en viktad summa av alla tre förlusterna. 

## ✍️ Exempel: [Stilöverföring](StyleTransfer.ipynb)

## Ett modernt alternativ: värdbaserade bildmodeller

I dag bygger många bildgeneratorer och bildredigerare på diffusionsmodeller i stället för GAN:er. En diffusionsmodell börjar med slumpmässigt brus och tar bort det steg för steg, styrd av en textprompt. Om du vill prova en värdbaserad modell av det här slaget visar det valfria labbet [MAI-bildmodeller](../X1-MAIVision/README.md) hur du skapar och redigerar bilder. Det kräver ett Azure-konto, kostar pengar per bild och testades live med en modell den 2026-12-11. Det ersätter inte den här lektionen: här lär du dig hur en generator och en diskriminator tränas mot varandra.

## [Kunskapstest efter lektionen](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Sammanfattning

I den här lektionen har du lärt dig om GAN:er och hur man tränar dem. Du har också lärt dig om de särskilda utmaningar som den här typen av neurala nätverk kan ställas inför och några strategier för att övervinna dem.

## 🚀 Utmaning

Gå igenom [anteckningsboken om stilöverföring](StyleTransfer.ipynb) med dina egna bilder.

## Repetition och självstudier

Läs mer om GAN:er i följande resurser:

* Marco Pasini, [10 Lessons I Learned Training GANs for one Year](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), en *de facto* GAN-arkitektur att ta i beaktande
* [Skapa generativ konst med GAN:er i Azure ML](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Uppgift

Gå tillbaka till en av de två anteckningsböckerna som hör till den här lektionen och träna GAN-nätverket på nytt med dina egna bilder. Vad kan du skapa?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->