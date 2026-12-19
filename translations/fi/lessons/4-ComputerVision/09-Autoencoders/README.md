# Autoenkooderit

CNN-verkkoja koulutettaessa yksi ongelmista on se, että tarvitsemme paljon merkittyä dataa. Kuvien luokittelussa kuvat on jaettava eri luokkiin, mikä vaatii manuaalista työtä.

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/17)

Voisimme kuitenkin haluta käyttää raakaa (merkitsemätöntä) dataa CNN-verkkojen piirteiden erottimien kouluttamiseen. Tätä kutsutaan **itseohjautuvaksi oppimiseksi**. Merkintöjen sijaan käytämme harjoituskuvia sekä verkon syötteinä että tulosteina. Keskeinen ajatus **autoenkooderissa** on se, että siinä on **kooderiverkko** joka muuntaa syötekuvan johonkin **latenttiin avaruuteen** (joka on yleensä vain pienemmän kokoinen vektori), minkä jälkeen **dekooderiverkon**, tavoitteena on rekonstruoida alkuperäinen kuva.

> ✅ [Autoenkooderi](https://wikipedia.org/wiki/Autoencoder) on ”keinotekoinen neuroverkko, jota käytetään oppimaan merkitsemättömän datan tehokkaita esityksiä.”

Koska koulutamme autoenkooderin tallentamaan mahdollisimman paljon tietoa alkuperäisestä kuvasta, jotta se voidaan rekonstruoida tarkasti, verkko pyrkii löytämään parhaan **upotuksen** syötekuville niiden merkityksen tallentamiseksi.

![Autoenkooderin kaavio](../../../../../translated_images/fi/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> Kuva lähteestä [Keras-blogi](https://blog.keras.io/building-autoencoders-in-keras.html)

## Autoenkooderien käyttökohteita

Vaikka alkuperäisten kuvien rekonstruointi ei vaikuta itsessään hyödylliseltä, autoenkooderit ovat erityisen hyödyllisiä muutamissa tilanteissa:

* **Kuvien ulottuvuuden pienentäminen visualisointia varten** tai **kuvien upotusten kouluttaminen**. Yleensä autoenkooderit tuottavat parempia tuloksia kuin PCA, koska ne ottavat huomioon kuvien spatiaalisen rakenteen ja hierarkkiset piirteet.
* **Kohinanpoisto**, eli kohinan poistaminen kuvasta. Koska kohina sisältää paljon hyödytöntä tietoa, autoenkooderi ei pysty sovittamaan sitä kaikkea suhteellisen pieneen latenttiin avaruuteen, joten se tallentaa vain kuvan tärkeän osan. Kohinanpoistomalleja koulutettaessa käytämme alkuperäisiä kuvia ja syötämme autoenkooderille kuvia, joihin on lisätty keinotekoisesti kohinaa.
* **Superresoluutio**, eli kuvan tarkkuuden parantaminen. Käytämme korkearesoluutioisia kuvia ja syötämme autoenkooderille matalamman resoluution kuvan.
* **Generatiiviset mallit**. Kun autoenkooderi on koulutettu, dekooderiosaa voidaan käyttää uusien kohteiden luomiseen satunnaisista latenteista vektoreista.

## Variaatioautoenkooderit (VAE)

Perinteiset autoenkooderit pienentävät syötedatan ulottuvuutta jollakin tavalla ja selvittävät, mitkä syötekuvien piirteet ovat tärkeitä. Latenttivektoreissa ei kuitenkaan usein ole järkeä. Jos esimerkiksi tarkastelemme MNIST-aineistoa, ei ole helppoa selvittää, mitä numeroita eri latenttivektorit vastaavat, sillä lähekkäiset latenttivektorit eivät välttämättä vastaa samoja numeroita.

Toisaalta *generatiivisten* mallien kouluttamiseksi latentin avaruuden ymmärtäminen on hyödyllistä. Tämä ajatus johtaa meidät **variaatioautoenkooderiin** (VAE).

VAE on autoenkooderi, joka oppii ennustamaan latentin parametrien *tilastollista jakaumaa* , niin kutsuttua **latenttia jakaumaa**. Esimerkiksi voimme haluta latenttivektorien noudattavan normaalijakaumaa, jonka keskiarvo on z<sub>mean</sub> ja keskihajonta z<sub>sigma</sub> (sekä keskiarvo että keskihajonta ovat d-ulotteisia vektoreita). VAE:n kooderi oppii ennustamaan nämä parametrit, minkä jälkeen dekooderi ottaa tästä jakaumasta satunnaisen vektorin ja rekonstruoi kohteen.

Yhteenveto:

 * Ennustamme syötevektorista `z_mean` ja `z_log_sigma` (keskihajonnan sijaan ennustamme sen logaritmin)
 * Otamme näytteen vektorista `sample` jakaumasta N(z<sub>mean</sub>,exp(z<sub>log\_sigma</sub>))
 * Dekooderi yrittää dekoodata alkuperäisen kuvan käyttäen `sample` syötevektorina

 <img src="../../../../../translated_images/fi/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> Kuva lähteestä [tämä blogikirjoitus](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) kirjoittanut Isaak Dykeman

Variaatioautoenkooderien häviöfunktio on monimutkainen ja koostuu kahdesta osasta:

* **Rekonstruktiovirhe** on häviöfunktio, joka kuvaa rekonstruoidun kuvan samankaltaisuutta kohdekuvan kanssa (se voi olla keskineliövirhe eli MSE). Se on sama häviöfunktio kuin tavallisissa autoenkoodereissa.
* **KL-häviö**, varmistaa, että latenttimuuttujien jakaumat pysyvät lähellä normaalijakaumaa. Se perustuu käsitteeseen [Kullback–Leiblerin divergenssi](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) – mittari, jolla arvioidaan kahden tilastollisen jakauman samankaltaisuutta.

Yksi VAE-mallien tärkeä etu on se, että niiden avulla voimme luoda uusia kuvia suhteellisen helposti, koska tiedämme, mistä jakaumasta latenttivektorit arvotaan. Jos esimerkiksi koulutamme VAE:n MNIST-aineistolla käyttäen kaksiulotteista latenttivektoria, voimme muunnella latenttivektorin komponentteja ja saada erilaisia numeroita:

<img alt="vaemnist" src="../../../../../translated_images/fi/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> Kuvan tekijä [Dmitry Soshnikov](http://soshnikov.com)

Huomaa, kuinka kuvat sulautuvat toisiinsa, kun alamme ottaa latenttivektoreita latentin parametrien avaruuden eri alueilta. Voimme myös visualisoida tämän avaruuden kaksiulotteisena:

<img alt="vaemnist cluster" src="../../../../../translated_images/fi/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> Kuvan tekijä [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ Harjoitukset: autoenkooderit

Tutustu autoenkoodereihin näissä aiheeseen liittyvissä muistikirjoissa:

* [Autoenkooderit TensorFlow’lla](AutoencodersTF.ipynb)
* [Autoenkooderit PyTorchilla](AutoEncodersPyTorch.ipynb)

TensorFlow-muistikirjan VAE-osiossa käytetään vanhentuneita graph mode -rajapintoja, jotka eivät ole yhteensopivia Keras 3:n kanssa. Käytä ajantasaista toteutusta varten [Kerasin VAE-esimerkkiä](https://keras.io/examples/generative/vae/).

## Autoenkooderien ominaisuudet

* **Dataan sidonnaisia** – ne toimivat hyvin vain sellaisten kuvien kanssa, joilla ne on koulutettu. Jos esimerkiksi koulutamme kukkien superresoluutiomallin, se ei toimi hyvin muotokuvilla. Tämä johtuu siitä, että verkko voi tuottaa tarkempia kuvia käyttämällä harjoitusdatasta oppimiaan piirteitä ja niiden hienoja yksityiskohtia.
* **Häviöllisiä** – rekonstruoitu kuva ei ole sama kuin alkuperäinen kuva. Häviön luonne määräytyy *häviöfunktion* mukaan, ja sitä käytetään koulutuksen aikana
* Toimivat **merkitsemättömällä datalla**

## [Lopputesti](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## Yhteenveto

Tässä oppitunnissa tutustuit erilaisiin tekoälytutkijan käytettävissä oleviin autoenkoodereihin. Opit rakentamaan niitä ja käyttämään niitä kuvien rekonstruointiin. Opit myös, mikä VAE on ja miten sitä käytetään uusien kuvien luomiseen.

## 🚀 Haaste

Tässä oppitunnissa opit käyttämään autoenkoodereita kuvien käsittelyyn. Niitä voidaan kuitenkin käyttää myös musiikin käsittelyyn! Tutustu Magenta-projektin [MusicVAE](https://magenta.tensorflow.org/music-vae) projektiin, jossa autoenkoodereilla opitaan rekonstruoimaan musiikkia. Tee joitakin [kokeiluja](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) tällä kirjastolla ja selvitä, mitä voit luoda.

## [Lopputesti](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## Kertaus ja itsenäinen opiskelu

Lue lisätietoja autoenkoodereista näistä lähteistä:

* [Autoenkooderien rakentaminen Kerasilla](https://blog.keras.io/building-autoencoders-in-keras.html)
* [Blogikirjoitus NeuroHivessä](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [Variaatioautoenkooderit selitettynä](https://kvfrans.com/variational-autoencoders-explained/)
* [Ehdolliset variaatioautoenkooderit](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## Tehtävä

Lopusta [tästä TensorFlow’ta käyttävästä muistikirjasta](AutoencodersTF.ipynb), löydät tehtävän – käytä sitä tehtävänäsi.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->