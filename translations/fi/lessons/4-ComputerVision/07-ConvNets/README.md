# Konvoluutioneuroverkot

Olemme aiemmin nähneet, että neuroverkot käsittelevät kuvia varsin hyvin ja että jopa yksikerroksinen perceptron pystyy tunnistamaan MNIST-aineiston käsinkirjoitettuja numeroita kohtuullisen tarkasti. MNIST-aineisto on kuitenkin hyvin erityinen: kaikki numerot ovat kuvan keskellä, mikä tekee tehtävästä yksinkertaisemman.

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/13)

Todellisessa elämässä haluamme pystyä tunnistamaan kuvassa olevia kohteita niiden tarkasta sijainnista riippumatta. Tietokonenäkö eroaa yleisestä luokittelusta, sillä kun yritämme löytää kuvasta tietyn kohteen, käymme kuvaa läpi etsien tiettyjä **kuvioita** ja niiden yhdistelmiä. Esimerkiksi kissaa etsiessämme saatamme ensin etsiä vaakasuuntaisia viivoja, joista voi muodostua viikset. Tietynlainen viiksien yhdistelmä voi sitten kertoa meille, että kyseessä on kuva kissasta. Kuvioiden suhteellinen sijainti ja esiintyminen ovat tärkeitä, eivät niiden tarkat sijainnit kuvassa.

Kuvioiden poimimiseen käytämme käsitettä **konvoluutiosuodattimet**. Kuten tiedät, kuva esitetään 2D-matriisina tai värisyvyyden sisältävänä 3D-tensorina. Suodattimen käyttäminen tarkoittaa, että otamme suhteellisen pienen **suodatinydin** matriisin ja laskemme jokaiselle alkuperäisen kuvan pikselille painotetun keskiarvon sen naapuripisteistä. Tätä voi ajatella pienenä ikkunana, joka liukuu koko kuvan yli ja laskee kaikkien pikselien painotetun keskiarvon suodatinydinmatriisin painojen mukaisesti.

![Pystysuorien reunojen suodatin](../../../../../translated_images/fi/filter-vert.b7148390ca0bc356.webp) | ![Vaakasuorien reunojen suodatin](../../../../../translated_images/fi/filter-horiz.59b80ed4feb946ef.webp)
----|----

> Kuvan on tehnyt Dmitry Soshnikov

Jos esimerkiksi käytämme MNIST-numeroihin 3x3-kokoisia pystysuorien ja vaakasuorien reunojen suodattimia, saamme korostumia (esim. suuria arvoja) niissä kohdissa, joissa alkuperäisessä kuvassamme on pysty- ja vaakasuuntaisia reunoja. Näin näiden kahden suodattimen avulla voidaan etsiä reunoja. Samalla tavoin voimme suunnitella erilaisia suodattimia etsimään muita matalan tason kuvioita:

<img src="../../../../../translated_images/fi/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> Kuva lähteestä [Leung–Malik-suodatinpankki](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

Vaikka voimme suunnitella suodattimet poimimaan kuvioita käsin, voimme myös suunnitella verkon niin, että se oppii kuviot automaattisesti. Tämä on yksi CNN:n keskeisistä ajatuksista.

## CNN:n keskeiset ajatukset

CNN-verkkojen toiminta perustuu seuraaviin tärkeisiin ajatuksiin:

* Konvoluutiosuodattimet voivat poimia kuvioita
* Voimme suunnitella verkon niin, että suodattimet koulutetaan automaattisesti
* Voimme käyttää samaa lähestymistapaa kuvioiden etsimiseen korkeamman tason piirteistä, ei vain alkuperäisestä kuvasta. Näin CNN:n piirteiden poiminta toimii piirteiden hierarkiassa, alkaen matalan tason pikseliyhdistelmistä ja edeten kuvan osien korkeamman tason yhdistelmiin.

![Hierarkkinen piirteiden poiminta](../../../../../translated_images/fi/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> Kuva lähteestä [Hislop-Lynchin kirjoittama artikkeli](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d), joka perustuu [heidän tutkimukseensa](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ Harjoituksia: konvoluutioneuroverkot

Jatketaan konvoluutioneuroverkkojen toiminnan ja opetettavien suodattimien toteuttamisen tutkimista tutustumalla aiheeseen liittyviin muistikirjoihin:

* [Konvoluutioneuroverkot – PyTorch](ConvNetsPyTorch.ipynb)
* [Konvoluutioneuroverkot – TensorFlow](ConvNetsTF.ipynb)

## Pyramidiarkkitehtuuri

Useimmat kuvankäsittelyssä käytettävät CNN:t noudattavat niin sanottua pyramidiarkkitehtuuria. Alkuperäisiin kuviin sovellettavassa ensimmäisessä konvoluutiokerroksessa on yleensä melko vähän suodattimia (8-16), jotka vastaavat erilaisia pikseliyhdistelmiä, kuten vaakasuuntaisia/ja pystysuuntaisia viivayhdistelmiä. Seuraavalla tasolla verkon spatiaalista ulottuvuutta pienennetään ja suodattimien määrää kasvatetaan, jolloin saadaan enemmän mahdollisia yksinkertaisten piirteiden yhdistelmiä. Jokaisessa kerroksessa, kun etenemme kohti lopullista luokittelijaa, kuvan spatiaaliset ulottuvuudet pienenevät ja suodattimien määrä kasvaa.

Tarkastellaan esimerkiksi VGG-16-verkon arkkitehtuuria. Se saavutti vuonna 2014 ImageNetin top-5-luokittelussa 92,7 prosentin tarkkuuden:

![ImageNet-kerrokset](../../../../../translated_images/fi/vgg-16-arch1.d901a5583b3a51ba.webp)

![ImageNet-pyramidi](../../../../../translated_images/fi/vgg-16-arch.64ff2137f50dd49f.webp)

> Kuva lähteestä [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## Tunnetuimmat CNN-arkkitehtuurit

[Jatka tutustumista tunnetuimpiin CNN-arkkitehtuureihin](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->