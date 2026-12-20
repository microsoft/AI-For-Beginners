# Välkända CNN-arkitekturer

### VGG-16

VGG-16 är ett nätverk som uppnådde 92,7 % träffsäkerhet i ImageNets topp-5-klassificering år 2014. Det har följande lagerstruktur:

![ImageNet-lager](../../../../../translated_images/sv/vgg-16-arch1.d901a5583b3a51ba.webp)

Som du ser följer VGG en traditionell pyramidarkitektur, som består av en sekvens av konvolutions- och poolningslager.

![ImageNet-pyramid](../../../../../translated_images/sv/vgg-16-arch.64ff2137f50dd49f.webp)

> Bild från [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet är en modellfamilj som föreslogs av Microsoft Research år 2015. Huvudidén med ResNet är att använda **residualblock**:

<img src="../../../../../translated_images/sv/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Bild från [den här artikeln](https://arxiv.org/pdf/1512.03385.pdf)

Anledningen till att identitetsgenomkoppling används är att vårt lager ska förutsäga **skillnaden** mellan resultatet från ett föregående lager och residualblockets utdata – därav namnet *residual*. De här blocken är mycket enklare att träna, och man kan bygga mycket djupa nätverk genom att stapla många sådana block (de vanligaste varianterna är ResNet-50, ResNet-101 och ResNet-152, där talet anger antalet lager).

Du kan också se det här nätverket som något som kan anpassa sin komplexitet efter datamängden. När du börjar träna nätverket är viktvärdena små, och det mesta av signalen passerar genom identitetslager med genomkoppling. Allteftersom träningen fortskrider och vikterna blir större ökar betydelsen av nätverksparametrarna, och nätverket anpassar sig för att uppnå den uttrycksförmåga som behövs för att klassificera träningsbilderna korrekt.

### Google Inception

Googles Inception-arkitektur tar den här idén ett steg längre och bygger varje nätverkslager som en kombination av flera olika banor:

<img src="../../../../../translated_images/sv/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Bild från [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Här behöver vi betona rollen hos 1x1-konvolutioner, eftersom de till en början inte verkar vettiga. Varför skulle vi behöva behandla bilden med ett 1x1-filter? Du måste dock komma ihåg att konvolutionsfilter också arbetar med flera djupkanaler (ursprungligen – RGB-färger, i efterföljande lager – kanaler för olika filter), och 1x1-konvolution används för att blanda dessa indatakanaler med hjälp av olika träningsbara vikter. Den kan också ses som nedsampling (poolning) längs kanaldimensionen.

Här är [ett bra blogginlägg](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) i ämnet, och [originalartikeln](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet är en modellfamilj med reducerad storlek, lämplig för mobila enheter. Använd dem om du har begränsade resurser och kan offra lite träffsäkerhet. Huvudidén bakom dem är den så kallade **djupvis separerbara konvolutionen**, som gör det möjligt att representera konvolutionsfilter som en kombination av rumsliga konvolutioner och 1x1-konvolution över djupkanaler. Detta minskar antalet parametrar avsevärt, vilket gör nätverket mindre och dessutom enklare att träna med mindre data.

Här är [ett bra blogginlägg om MobileNet](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Slutsats

I det här avsnittet har du lärt dig huvudkonceptet bakom neurala nätverk för datorseende – konvolutionsnätverk. Verkliga arkitekturer som används för bildklassificering, objektdetektering och till och med bildgenerering bygger alla på CNN:er, men har fler lager och några extra träningstekniker.

## 🚀 Utmaning

I de tillhörande anteckningsböckerna finns det längst ned anteckningar om hur du kan uppnå högre träffsäkerhet. Gör några experiment och se om du kan uppnå högre träffsäkerhet.

## [Frågesport efter föreläsningen](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Repetition och självstudier

CNN:er används oftast för uppgifter inom datorseende, men de är generellt bra på att extrahera mönster med fast storlek. Om vi till exempel arbetar med ljud kan vi också vilja använda CNN:er för att hitta specifika mönster i ljudsignalen – i så fall skulle filtren vara endimensionella (och detta CNN skulle kallas 1D-CNN). Ibland används även 3D-CNN för att extrahera egenskaper i flerdimensionella rum, till exempel vissa händelser i en video – CNN kan fånga vissa mönster i hur egenskaper förändras över tid. Läs på och repetera andra uppgifter som kan utföras med CNN:er.

## [Uppgift](lab/README.md)

I den här laborationen ska du klassificera olika katter och hundraser. Bilderna är mer komplexa och har högre dimensioner än MNIST-datamängden, och det finns fler än 10 klasser.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->