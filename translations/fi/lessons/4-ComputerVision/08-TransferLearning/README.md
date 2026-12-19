# Esikoulutetut verkot ja siirto-oppiminen

CNN-verkkojen kouluttaminen voi viedä paljon aikaa, ja siihen tarvitaan paljon dataa. Suuri osa ajasta kuluu kuitenkin parhaiden matalan tason suodattimien oppimiseen, jotta verkko voi poimia kuvista hahmoja. Tästä herää luonteva kysymys: voimmeko käyttää yhdellä aineistolla koulutettua neuroverkkoa ja mukauttaa sen luokittelemaan erilaisia kuvia ilman koko koulutusprosessin toistamista?

## [Ennen luentoa tehtävä tietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/15)

Tätä lähestymistapaa kutsutaan **siirto-oppimiseksi**, koska siirrämme tietoa neuroverkkomallista toiseen. Siirto-oppimisessa aloitamme yleensä esikoulutetulla mallilla, joka on koulutettu suurella kuva-aineistolla, kuten **ImageNet**. Nämä mallit osaavat jo hyvin poimia erilaisia piirteitä yleisistä kuvista, ja monissa tapauksissa pelkän luokittelijan rakentaminen poimittujen piirteiden päälle voi tuottaa hyvän tuloksen.

> ✅ Siirto-oppiminen on termi, jota käytetään myös muilla tieteenaloilla, kuten kasvatustieteissä. Sillä tarkoitetaan prosessia, jossa yhdeltä alueelta hankittua tietoa sovelletaan toisella alueella.

## Esikoulutetut mallit piirteiden poimijoina

Edellisessä osiossa käsittelemämme konvoluutioneuroverkot koostuivat useista kerroksista, joiden kaikkien on tarkoitus poimia kuvasta joitakin piirteitä, alkaen matalan tason pikseliyhdistelmistä (kuten vaakasuuntaisista/ja pystysuuntaisista viivoista tai vedoista), aina korkeamman tason piirteiden yhdistelmiin asti, jotka vastaavat esimerkiksi silmää tai liekkiä. Jos koulutamme CNN:n riittävän suurella yleisten ja monipuolisten kuvien aineistolla, verkon pitäisi oppia poimimaan nämä yhteiset piirteet.

Sekä Kerasissa että PyTorchissa on funktioita, joilla yleisten arkkitehtuurien esikoulutetut neuroverkkojen painot on helppo ladata. Useimmat näistä malleista on koulutettu ImageNet-kuvilla. Yleisimmin käytetyt mallit on esitelty edellisen oppitunnin [CNN-arkkitehtuurit](../07-ConvNets/CNN_Architectures.md) -sivulla. Erityisesti kannattaa harkita jonkin seuraavista malleista käyttämistä:

* **VGG-16/VGG-19** ovat suhteellisen yksinkertaisia malleja, jotka tarjoavat silti hyvän tarkkuuden, joten ne ovat hyvä ensimmäinen kokeilu siirto-oppimisen toiminnan selvittämiseen. Ne ovat kuitenkin suuria (VGG-16:n painot ovat kooltaan noin 500 MB), joten oikeissa projekteissa uudemmilla malleilla, kuten ResNetillä, saa usein paremman tarkkuuden kokoon nähden.
* **ResNet** on Microsoft Researchin vuonna 2015 ehdottama malliperhe. Sen malleissa on enemmän kerroksia kuin VGG:ssä, mutta ne ovat yleensä tarkempia ja tarvitsevat vähemmän parametreja.
* **MobileNet** on pienikokoisten mallien perhe, joka soveltuu mobiililaitteisiin. Käytä niitä, jos resurssisi ovat rajalliset ja voit tinkiä hieman tarkkuudesta.

Tässä on esimerkkejä VGG-16-verkon kissakuvasta poimimista piirteistä:

![VGG-16:n poimimat piirteet](../../../../../translated_images/fi/features.6291f9c7ba3a0b95.webp)

## Kissat vastaan koirat -aineisto

Tässä esimerkissä käytämme aineistoa, joka sisältää [kissoja ja koiria](https://www.microsoft.com/download/details.aspx?id=54765&WT.mc_id=academic-77998-cacaste), ja vastaa hyvin tosielämän kuvien luokittelutilannetta.

## ✍️ Harjoitus: siirto-oppiminen

Katsotaan siirto-oppimista käytännössä vastaavissa muistikirjoissa:

* [Siirto-oppiminen – PyTorch](TransferLearningPyTorch.ipynb)
* [Siirto-oppiminen – TensorFlow](TransferLearningTF.ipynb)

## Vastustajakissan visualisointi

Esikoulutetun neuroverkon sisällä on sen *aivoissa*, erilaisia hahmoja, mukaan lukien käsitykset **ihannekissasta** (sekä ihannekoirasta, ihanneseeprasta jne.). Olisi kiinnostavaa jotenkin **visualisoida tämä kuva**. Tämä ei kuitenkaan ole helppoa, sillä hahmot ovat hajallaan ympäri verkon painoja ja lisäksi järjestäytyneet hierarkkiseen rakenteeseen.

Yksi mahdollinen lähestymistapa on aloittaa satunnaisesta kuvasta ja yrittää sitten käyttää **gradient descent -optimointitekniikkaa** kuvan säätämiseen niin, että verkko alkaa pitää sitä kissana. 

![Kuvan optimointisilmukka](../../../../../translated_images/fi/ideal-cat-loop.999fbb8ff306e044.webp)

Jos kuitenkin teemme näin, tuloksena on jotain hyvin satunnaista kohinaa muistuttavaa. Tämä johtuu siitä, että *verkon saa pitämään syötekuvaa kissana monella eri tavalla*, mukaan lukien tavoilla, joissa ei ole visuaalisesti mitään järkeä. Vaikka näissä kuvissa on paljon kissalle tyypillisiä hahmoja, mikään ei rajoita niitä visuaalisesti tunnistettaviksi.

Tuloksen parantamiseksi voimme lisätä häviöfunktioon toisen termin, jota kutsutaan **variaatiohäviöksi**. Se on mittari, joka kertoo, kuinka samanlaisia kuvan vierekkäiset pikselit ovat. Variaatiohäviön minimointi tekee kuvasta tasaisemman ja poistaa kohinaa, jolloin esiin tulee visuaalisesti miellyttävämpiä hahmoja. Tässä on esimerkkejä tällaisista ”ihannekuvista”, jotka luokitellaan suurella todennäköisyydellä kissaksi tai seepraksi:

![Ihannekissa](../../../../../translated_images/fi/ideal-cat.203dd4597643d6b0.webp) | ![Ihanneseepra](../../../../../translated_images/fi/ideal-zebra.7f70e8b54ee15a7a.webp)
-----|-----
 *Ihannekissa* | *Ihanneseepra*

Samankaltaista lähestymistapaa voidaan käyttää niin sanottujen **adversaaristen hyökkäysten** tekemiseen neuroverkkoa vastaan. Oletetaan, että haluamme huijata neuroverkkoa ja saada koiran näyttämään kissalta. Jos otamme koirakuvan, jonka verkko tunnistaa koiraksi, voimme muokata sitä hieman gradient descent -optimoinnin avulla, kunnes verkko alkaa luokitella sen kissaksi:

![Kuva koirasta](../../../../../translated_images/fi/original-dog.8f68a67d2fe0911f.webp) | ![Kuva koirasta, joka luokitellaan kissaksi](../../../../../translated_images/fi/adversarial-dog.d9fc7773b0142b89.webp)
-----|-----
*Alkuperäinen kuva koirasta* | *Kuva koirasta, joka luokitellaan kissaksi*

Katso seuraavasta muistikirjasta, miten yllä olevat tulokset voidaan tuottaa koodilla:

* [Ihanne- ja vastustajakissa – TensorFlow](AdversarialCat_TF.ipynb)
## Yhteenveto

Siirto-oppimisen avulla voit koota nopeasti luokittimen mukautettua kohteiden luokittelutehtävää varten ja saavuttaa hyvän tarkkuuden. Näet, että nyt ratkaisemamme monimutkaisemmat tehtävät vaativat enemmän laskentatehoa, eikä niitä voi ratkaista helposti suorittimella. Seuraavassa yksikössä kokeilemme kevyempää toteutusta saman mallin kouluttamiseen pienemmillä laskentaresursseilla, jolloin tarkkuus heikkenee vain hieman.

## 🚀 Haaste

Mukana olevien muistikirjojen alaosassa on muistiinpanoja siitä, miten tiedonsiirto toimii parhaiten silloin, kun koulutusdata on jossain määrin samankaltaista (esimerkiksi uuden eläinlajin kohdalla). Kokeile täysin uudenlaisia kuvia ja selvitä, miten hyvin tai huonosti tiedonsiirtomallisi suoriutuvat.

## [Luennon jälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Kertaus ja itsenäinen opiskelu

Lue [TrainingTricks.md](TrainingTricks.md) syventääksesi tietämystäsi joistakin muista tavoista kouluttaa mallejasi.

## [Tehtävä](lab/README.md)

Tässä harjoitustyössä käytämme tosielämän [Oxford-IIIT](https://www.robots.ox.ac.uk/~vgg/data/pets/) lemmikkieläinaineistoa, jossa on 37 kissa- ja koirarotua, ja rakennamme siirto-oppimiseen perustuvan luokittimen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->