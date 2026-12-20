# Generatiiviset kilpailevat verkot

Edellisessä osiossa opimme **generatiivisista malleista**: eli malleista, jotka voivat luoda uusia kuvia, jotka muistuttavat koulutusdatan kuvia. VAE oli hyvä esimerkki generatiivisesta mallista.

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/19)

Jos kuitenkin yritämme luoda jotakin todella merkityksellistä, kuten maalauksen kohtuullisella tarkkuudella, VAE:n avulla, huomaamme, ettei koulutus konvergoi hyvin. Tässä käyttötapauksessa meidän kannattaa tutustua toiseen arkkitehtuuriin, joka on suunniteltu erityisesti generatiivisia malleja varten: **Generatiiviset kilpailevat verkot**, eli GAN-verkot.

GAN-verkon keskeinen ajatus on kouluttaa kahta neuroverkkoa toisiaan vastaan:

<img src="../../../../../translated_images/fi/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> Kuvan tekijä: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Pieni sanasto:
> * **Generaattori** on verkko, joka ottaa syötteeksi satunnaisen vektorin ja tuottaa tuloksena kuvan
> * **Erottelija** on verkko, joka ottaa syötteeksi kuvan ja jonka tehtävänä on tunnistaa, onko kuva oikea (koulutusdatasta)vai generaattorin luoma. Se on pohjimmiltaan kuvaluokitin.

### Erottelija

Erottelijan arkkitehtuuri ei poikkea tavallisesta kuvien luokitteluun tarkoitetusta verkosta. Yksinkertaisimmillaan se voi olla täysin yhdistetty luokitin, mutta todennäköisemmin se on [konvoluutioverkko](../07-ConvNets/README.md).

> ✅ Konvoluutioverkkoihin perustuvaa GAN-verkkoa kutsutaan [DCGANiksi](https://arxiv.org/pdf/1511.06434.pdf)

CNN-erottelija koostuu seuraavista kerroksista: useista konvoluutio- ja poolauskerroksista (joiden spatiaalinen koko pienenee) sekä yhdestä tai useammasta täysin yhdistetystä kerroksesta, joilla saadaan ”piirrevektori”, ja lopuksi binääriluokittimesta.

> ✅ Tässä yhteydessä ”poolaus” tarkoittaa menetelmää, jolla kuvan kokoa pienennetään. ”Poolauskerrokset pienentävät datan ulottuvuuksia yhdistämällä yhden kerroksen neuroniryhmien tulokset seuraavan kerroksen yhdeksi neuroniksi.” – [lähde](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### Generaattori

Generaattori on hieman monimutkaisempi. Voit ajatella sitä käänteisenä erottelijana. Se alkaa latenttivektorista (piirrevektorin sijasta), ja siinä on täysin yhdistetty kerros, joka muuntaa sen tarvittavan kokoiseksi/muodoksi, minkä jälkeen tulevat dekonvoluutiot ja suurennus. Tämä muistuttaa *dekooderiosaa* autoenkooderista [autoenkooderi](../09-Autoencoders/README.md).

> ✅ Koska konvoluutiokerros toteutetaan kuvassa liikkuvana lineaarisena suodattimena, dekonvoluutio on pohjimmiltaan samankaltainen kuin konvoluutio, ja se voidaan toteuttaa saman kerroslogiikan avulla.

<img src="../../../../../translated_images/fi/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> Kuvan tekijä: [Dmitry Soshnikov](http://soshnikov.com)

### GAN-verkon kouluttaminen

GAN-verkkoja kutsutaan **kilpaileviksi** koska generaattorin ja erottelijan välillä käydään jatkuvaa kilpailua. Kilpailun aikana sekä generaattori että erottelija kehittyvät, jolloin verkko oppii tuottamaan yhä parempia kuvia.

Koulutus tapahtuu kahdessa vaiheessa:

* **Erottelijan kouluttaminen**. Tämä tehtävä on melko suoraviivainen: luomme generaattorilla erän kuvia ja merkitsemme ne arvolla 0 eli väärennöksiksi. Lisäksi otamme syötedatasta erän kuvia (ja merkitsemme ne arvolla 1 eli oikeiksi kuviksi). Näin saamme *erottelijan häviön*, ja suoritamme virheen takaisinkuljetuksen.
* **Generaattorin kouluttaminen**. Tämä on hieman monimutkaisempaa, koska emme tiedä generaattorin odotettua tulosta suoraan. Käytämme koko GAN-verkkoa, jossa generaattorin perässä on erottelija, syötämme siihen satunnaisia vektoreita ja odotamme tulokseksi arvoa 1 (joka vastaa oikeita kuvia). Tämän jälkeen jäädytämme erottelijan parametrit (koska emme halua kouluttaa sitä tässä vaiheessa)ja suoritamme virheen takaisinkuljetuksen.

Tämän prosessin aikana generaattorin ja erottelijan häviöt eivät pienene merkittävästi. Ihannetapauksessa ne vaihtelisivat, mikä kuvastaisi molempien verkkojen suorituskyvyn paranemista.

## ✍️ Harjoituksia: GAN-verkot

* [GAN-muistikirja TensorFlow/Kerasilla/Keras](GANTF.ipynb)
* [GAN-muistikirja PyTorchilla](GANPyTorch.ipynb)

### GAN-verkkojen koulutuksen ongelmat

GAN-verkkojen kouluttaminen on tunnetusti erityisen vaikeaa. Tässä on muutamia ongelmia:

* **Tilan romahtaminen**. Generaattori tuottaa vain suppean valikoiman kuvia, jotka hämäävät erottelijaa, sen sijaan että se kuvaisi koulutusdatan monimuotoisuutta.
* **Hyperparametriherkkyys**. Usein GAN-verkko ei konvergoi lainkaan, mutta oppimisnopeuden äkillinen pienentäminen johtaa sitten konvergenssiin.
* Generaattorin ja erottelijan välisen **tasapainon** ylläpitäminen. Monissa tapauksissa erottelijan häviö voi laskea nopeasti nollaan, jolloin generaattori ei pysty enää oppimaan. Tämän välttämiseksi voimme kokeilla generaattorille ja erottelijalle eri oppimisnopeuksia tai ohittaa erottelijan koulutuksen, jos sen häviö on jo hyvin pieni.
* Kouluttaminen **suurella tarkkuudella**. Tämä ongelma muistuttaa autoenkoodereiden vastaavaa ongelmaa: liian monen konvoluutiokerroksen rekonstruointi aiheuttaa artefakteja. Ongelma ratkaistaan yleensä niin sanotulla **progressiivisella kasvattamisella**, jossa ensin koulutetaan muutamia kerroksia matalan tarkkuuden kuvilla ja sitten kerroksia ”vapautetaan” tai lisätään. Toinen ratkaisu on lisätä kerrosten välisiä yhteyksiä ja kouluttaa useita tarkkuustasoja yhtä aikaa – lisätietoja tästä artikkelista: [Multi-Scale Gradient GANs -artikkeli](https://arxiv.org/abs/1903.06048) lisätietoja varten.

## Tyylin siirto

GAN-verkot ovat erinomainen tapa luoda taiteellisia kuvia. Toinen kiinnostava tekniikka on niin sanottu **tyylin siirto**, jossa otetaan yksi **sisältökuva**, ja piirretään se uudelleen eri tyylillä käyttäen suodattimia **tyylikuvasta**. 

Se toimii seuraavasti:
* Aloitamme satunnaisesta kohinakuvasta (tai sisältökuvasta, mutta asian ymmärtämisen kannalta satunnaisesta kohinasta aloittaminen on helpompaa)
* Tavoitteena on luoda kuva, joka muistuttaa sekä sisältökuvaa että tyylikuvaa. Tätä arvioidaan kahdella häviöfunktiolla:
   - **Sisältöhäviö** lasketaan vertaamalla nykyisestä kuvasta ja sisältökuvasta CNN:n tietyissä kerroksissa poimittuja piirteitä
   - **Tyylinhäviö** lasketaan nykyisen kuvan ja tyylikuvan välillä näppärällä tavalla Gram-matriisien avulla (lisätietoja on [esimerkkimuistikirjassa](StyleTransfer.ipynb))
* Jotta kuvasta tulisi tasaisempi ja kohina vähenisi, lisäämme myös **variaatiohäviön**, joka laskee vierekkäisten pikselien keskimääräisen etäisyyden
* Pääoptimointisilmukka säätää nykyistä kuvaa gradienttilaskulla (tai jollakin muulla optimointialgoritmilla) kaikkien kolmen häviön painotetun summan minimoimiseksi. 

## ✍️ Esimerkki: [Tyylin siirto](StyleTransfer.ipynb)

## Uusi suunta: verkossa käytettävät kuvamallit

Nykyään monet kuvageneraattorit ja -editorit perustuvat GAN-verkkojen sijaan diffuusiomalleihin. Diffuusiomalli aloittaa satunnaisesta kohinasta ja poistaa sitä vaihe vaiheelta tekstikehotteen ohjaamana. Jos haluat kokeilla tällaista verkossa käytettävää mallia, vapaaehtoinen [MAI-kuvamallien työpaja](../X1-MAIVision/README.md) näyttää, miten kuvia luodaan ja muokataan. Se vaatii Azure-tilin, jokainen kuva maksaa, ja se testattiin käytännössä yhdellä mallilla 2026-12-11. Se ei korvaa tätä oppituntia: täällä opit, miten generaattori ja erottelija koulutetaan toisiaan vastaan.

## [Oppitunnin jälkeinen kysely](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## Yhteenveto

Tässä oppitunnissa opit GAN-verkoista ja niiden kouluttamisesta. Opit myös erityishaasteista, joita tämän tyyppiset neuroverkot voivat kohdata, sekä strategioista niiden ratkaisemiseksi.

## 🚀 Haaste

Käy läpi [Tyylin siirto -muistikirja](StyleTransfer.ipynb) käyttäen omia kuviasi.

## Kertaus ja itsenäinen opiskelu

Lue lisätietoja GAN-verkoista näistä lähteistä:

* Marco Pasini, [10 opetusta, jotka opin kouluttaessani GAN-verkkoja vuoden ajan](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
* [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN), eräs *tosiasiallinen* GAN-arkkitehtuuri, johon kannattaa tutustua
* [Generatiivisen taiteen luominen GAN-verkoilla Azure ML:ssä](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## Tehtävä

Palaa jompaankumpaan tähän oppituntiin liittyvistä muistikirjoista ja kouluta GAN-verkko uudelleen omilla kuvillasi. Mitä voit luoda?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->