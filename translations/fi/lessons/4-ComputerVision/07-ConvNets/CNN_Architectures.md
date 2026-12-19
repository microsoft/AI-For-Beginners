# Tunnettuja CNN-arkkitehtuureja

### VGG-16

VGG-16 on verkko, joka saavutti 92,7 %:n tarkkuuden ImageNetin top-5-luokittelussa vuonna 2014. Sen kerrosrakenne on seuraava:

![ImageNet-kerrokset](../../../../../translated_images/fi/vgg-16-arch1.d901a5583b3a51ba.webp)

Kuten näet, VGG noudattaa perinteistä pyramidimallia, joka koostuu konvoluutio- ja pooling-kerrosten sarjasta.

![ImageNet-pyramidi](../../../../../translated_images/fi/vgg-16-arch.64ff2137f50dd49f.webp)

> Kuva lähteestä [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet on Microsoft Researchin vuonna 2015 esittelemä malliperhe. ResNetin keskeinen ajatus on käyttää **jäännöslohkoja**:

<img src="../../../../../translated_images/fi/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> Kuva lähteestä [tästä artikkelista](https://arxiv.org/pdf/1512.03385.pdf)

Identiteetin läpiviennin käytön syynä on saada kerros ennustamaan **ero** edellisen kerroksen tuloksen ja jäännöslohkon tulosteen välillä – siitä tulee nimi *jäännös*. Näitä lohkoja on paljon helpompi opettaa, ja pinoamalla niitä voidaan rakentaa hyvin syviä verkkoja (yleisimmät vaihtoehdot ovat ResNet-50, ResNet-101 ja ResNet-152, joissa numero ilmaisee kerrosten lukumäärän).

Tätä verkkoa voi myös ajatella sellaisena, että se pystyy mukauttamaan monimutkaisuuttaan aineiston mukaan. Kun aloitat verkon opettamisen, painojen arvot ovat aluksi pieniä, ja suurin osa signaalista kulkee identiteetin läpivientikerrosten kautta. Opetuksen edetessä painojen kasvaessa verkon parametrien merkitys lisääntyy, ja verkko mukautuu tarvittavaan ilmaisuvoimaan, jotta se luokittelisi opetuskuvat oikein.

### Google Inception

Google Inception -arkkitehtuuri vie tämän ajatuksen askeleen pidemmälle ja rakentaa jokaisen verkkokerroksen useiden erilaisten rinnakkaisten polkujen yhdistelmäksi:

<img src="../../../../../translated_images/fi/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> Kuva lähteestä [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

Tässä on syytä korostaa 1x1-konvoluutioiden merkitystä, sillä ne eivät aluksi tunnu järkeviltä. Miksi kuvan läpi pitäisi ajaa 1x1-suodatin? On kuitenkin muistettava, että konvoluutiosuodattimet toimivat myös useilla syvyyskanavilla (aluksi RGB-värikanavilla ja myöhemmissä kerroksissa eri suodattimien kanavilla), ja 1x1-konvoluutiota käytetään näiden syötekanavien sekoittamiseen eri opetettavien painojen avulla. Sen voi nähdä myös aliotantana ((pooling)) kanavaulottuvuudella.

Tässä on [hyvä blogikirjoitus](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) aiheesta, ja [alkuperäinen artikkeli](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet on pienikokoisten mallien perhe, joka sopii mobiililaitteisiin. Käytä niitä, jos resurssit ovat vähissä ja voit tinkiä hieman tarkkuudesta. Niiden keskeinen ajatus perustuu niin sanottuun **syvyyssuunnassa eroteltuun konvoluutioon**, jonka avulla konvoluutiosuodattimet voidaan esittää spatiaalisten konvoluutioiden ja syvyyskanavien yli tehtävän 1x1-konvoluution yhdistelmänä. Tämä vähentää parametrien määrää huomattavasti, pienentää verkon kokoa ja helpottaa sen opettamista vähäisemmällä datalla.

Tässä on [hyvä blogikirjoitus MobileNetistä](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## Yhteenveto

Tässä osiossa opit tietokonenäön neuroverkkojen keskeisen käsitteen: konvoluutioneuroverkot. Tosielämän arkkitehtuurit, joiden varaan kuvien luokittelu, kohteiden tunnistus ja jopa kuvien generointi perustuvat, käyttävät kaikki CNN:iä – niissä on vain enemmän kerroksia ja joitakin lisäopetusmenetelmiä.

## 🚀 Haaste

Oheisten muistikirjojen lopussa on vinkkejä tarkkuuden parantamiseen. Kokeile, pystytkö saavuttamaan paremman tarkkuuden.

## [Luennon jälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## Kertaus ja itsenäinen opiskelu

Vaikka CNN:iä käytetään useimmiten konenäkötehtävissä, ne soveltuvat yleisesti ottaen kiinteänkokoisten kuvioiden poimimiseen. Jos esimerkiksi käsittelemme ääniä, voimme haluta käyttää CNN:iä tiettyjen kuvioiden etsimiseen äänisignaalista – tällöin suodattimet olisivat yksiulotteisia (ja tätä CNN:ää kutsuttaisiin 1D-CNN:ksi). Joskus ominaisuuksien poimimiseen moniulotteisesta avaruudesta, kuten videolla tapahtuvista tietyistä tapahtumista, käytetään myös 3D-CNN:ää – CNN voi havaita tiettyjä ominaisuuksien ajallisen muuttumisen kuvioita. Kertaa ja perehdy itsenäisesti muihin tehtäviin, joissa CNN:iä voidaan käyttää.

## [Tehtävä](lab/README.md)

Tässä laboratoriotyössä tehtävänäsi on luokitella eri kissa- ja koirarotuja. Nämä kuvat ovat MNIST-aineiston kuvia monimutkaisempia ja ulottuvuuksiltaan suurempia, ja luokkia on yli 10.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->