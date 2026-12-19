# Neuroverkkojen kehykset

Kuten olemme jo oppineet, neuroverkkojen tehokas kouluttaminen edellyttää kahta asiaa:

* Tensorien käsittelyä, esimerkiksi kertomista, yhteenlaskua ja funktioiden, kuten sigmoidin tai softmaxin, laskemista
* Kaikkien lausekkeiden gradienttien laskemista gradienttilaskennan avulla tehtävää optimointia varten

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/9)

Vaikka `numpy` kirjasto pystyy hoitamaan ensimmäisen osan, tarvitsemme mekanismin gradienttien laskemiseen. Teimme edellisessä osiossa kehittämässämme [kehyksessä](../04-OwnFramework/OwnFramework.ipynb) jokaisen derivaattafunktion ohjelmoinnin käsin `backward` menetelmän sisään, joka suorittaa vastavirtaetenemisen. Ihannetapauksessa kehys tarjoaisi meille mahdollisuuden laskea gradientit *mistä tahansa lausekkeesta* jonka voimme määritellä.

Toinen tärkeä asia on pystyä suorittamaan laskutoimituksia grafiikkasuorittimella (GPU) tai muilla erikoistuneilla laskentayksiköillä, kuten [TPU:lla](https://en.wikipedia.org/wiki/Tensor_Processing_Unit). Syvien neuroverkkojen kouluttaminen vaatii *paljon* laskutoimituksia, ja niiden rinnakkaistaminen grafiikkasuorittimilla on erittäin tärkeää.

> ✅ **Rinnakkaistaminen** tarkoittaa laskutoimituksen toisistaan riippumattomien osien suorittamista samanaikaisesti, esimerkiksi useilla grafiikkasuorittimen käsittely-yksiköillä tai useissa laitteissa.

Kaksi laajalti käytettyä neuroverkkojen kehystä ovat [TensorFlow](https://www.tensorflow.org/) ja [PyTorch](https://pytorch.org/). Molemmat tarjoavat tensoritoimintoja ja automaattisen derivoinnin. [Keras](https://keras.io/keras_3/) tarjoaa korkeamman tason rajapintoja mallien rakentamiseen ja kouluttamiseen; Keras 3 voi käyttää taustajärjestelmänään TensorFlow’ta, PyTorchia tai JAXia. [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/) tarjoaa PyTorchille korkeamman tason koulutustyökaluja.

Matalan tason API | [TensorFlow](https://www.tensorflow.org/) | [PyTorch](https://pytorch.org/)
--------------|-------------------------------------|--------------------------------
Korkean tason API| [Keras](https://keras.io/) | [PyTorch Lightning](https://lightning.ai/docs/pytorch/stable/)

> Keras 3 toimii myös PyTorchilla tai JAXilla, joten taulukossa esitetään tavallinen yhdistelmä, ei ainoa mahdollinen vaihtoehto.

**Molempien kehysten matalan tason API:t** mahdollistavat niin sanottujen **laskentagraafien**. rakentamisen. Graafi määrittää, miten tulos lasketaan (yleensä häviöfunktio) annetuilla syöteparametreilla, ja se voidaan lähettää laskettavaksi grafiikkasuorittimelle, jos sellainen on käytettävissä. Laskentagraafin derivoimiseen ja gradienttien laskemiseen on olemassa funktioita, joiden avulla mallin parametreja voidaan optimoida.

**Korkean tason API:t** helpottavat neuroverkkojen rakentamista ja kouluttamista. Yksinkertainen malli voi koostua peräkkäisistä kerroksista, kun taas monimutkaisemmissa malleissa voi olla haaroja tai jaettuja kerroksia. Keras tarjoaa `fit` menetelmän; muut kirjastot voivat järjestää koulutusrajapintansa eri tavoin.

Korkean tason API:n avulla voit rakentaa tavanomaisia neuroverkkoja nopeasti ilman, että sinun tarvitsee huolehtia lukuisista yksityiskohdista. Matalan tason API puolestaan tarjoaa paljon enemmän hallintaa koulutusprosessiin, minkä vuoksi sitä käytetään paljon tutkimuksessa, kun käsitellään uusia neuroverkkoarkkitehtuureja.

On myös tärkeää ymmärtää, että voit käyttää molempia API-rajapintoja yhdessä. Voit esimerkiksi kehittää oman verkkokerrosarkkitehtuurisi matalan tason API:lla ja käyttää sitä sitten korkean tason API:lla rakennetussa ja koulutetussa suuremmassa verkossa. Tai voit määritellä verkon korkean tason API:lla kerrosten sarjana ja käyttää sitten omaa matalan tason koulutussilmukkaasi optimointiin. Molemmat API:t perustuvat samoihin peruskäsitteisiin, ja ne on suunniteltu toimimaan hyvin yhdessä.

## Oppiminen

Tällä kurssilla suurin osa sisällöstä on saatavilla sekä PyTorchille että TensorFlow’lle. Voit valita haluamasi kehyksen ja käydä läpi vain sitä vastaavat muistikirjat. Jos et ole varma, kumman kehyksen valitsisit, tutustu verkossa käytyihin keskusteluihin aiheesta **PyTorch vai TensorFlow**. Voit myös tutustua molempiin kehyksiin saadaksesi niistä paremman käsityksen.

Käytämme mahdollisuuksien mukaan selkeyden vuoksi korkean tason API-rajapintoja. Mielestämme on kuitenkin tärkeää ymmärtää, miten neuroverkot toimivat perusteista lähtien, joten aloitamme matalan tason API:n ja tensorien parissa työskentelyllä. Jos kuitenkin haluat päästä nopeasti alkuun etkä halua käyttää paljon aikaa näiden yksityiskohtien opiskeluun, voit ohittaa ne ja siirtyä suoraan korkean tason API:n muistikirjoihin.

## ✍️ Harjoituksia: kehykset

Jatka opiskelua seuraavissa muistikirjoissa:

Matalan tason API | [TensorFlow+Keras-muistikirja](IntroKerasTF.ipynb) | [PyTorch](IntroPyTorch.ipynb)
--------------|-------------------------------------|--------------------------------
Korkean tason API| [Keras](IntroKeras.ipynb) | [PyTorch Lightning](IntroPyTorchLightning.ipynb)

Kun kehykset ovat hallussa, kerrataan ylisovittamisen käsite.

# Ylisovittaminen

Ylisovittaminen on koneoppimisessa erittäin tärkeä käsite, ja on erittäin tärkeää ymmärtää se oikein!

Tarkastellaan seuraavaa ongelmaa, jossa sovitetaan viisi pistettä (joita kuvaa `x` alla olevissa kaavioissa):

![lineaarinen](../../../../../translated_images/fi/overfit1.f24b71c6f652e59e.webp) | ![ylisovitettu](../../../../../translated_images/fi/overfit2.131f5800ae10ca5e.webp)
-------------------------|--------------------------
**Lineaarinen malli, 2 parametria** | **Epälineaarinen malli, 7 parametria**
Koulutusvirhe = 5,3 | Koulutusvirhe = 0
Validointivirhe = 5,1 | Validointivirhe = 20

* Vasemmalla näemme hyvän, suoran likiarvon. Parametrien määrä on sopiva, joten malli tunnistaa oikein pisteiden jakauman taustalla olevan idean.
* Oikealla malli on liian tehokas. Pisteitä on vain viisi ja mallissa on seitsemän parametria, joten se voi mukautua kulkemaan kaikkien pisteiden kautta, jolloin koulutusvirheeksi tulee nolla. Tämä kuitenkin estää mallia ymmärtämästä datan taustalla olevaa oikeaa rakennetta, joten validointivirhe on erittäin suuri.

Mallin monimutkaisuuden välille on erittäin tärkeää löytää oikea tasapaino (parametrien määrän) ja koulutusnäytteiden määrän välillä.

## Miksi ylisovittamista tapahtuu

  * Koulutusdataa ei ole tarpeeksi
  * Malli on liian tehokas
  * Syötedatassa on liikaa kohinaa

## Miten ylisovittaminen havaitaan

Kuten yllä olevasta kaaviosta näet, ylisovittamisen voi havaita erittäin pienestä koulutusvirheestä ja suuresta validointivirheestä. Tavallisesti koulutuksen aikana sekä koulutus- että validointivirhe alkavat pienentyä, mutta jossakin vaiheessa validointivirhe voi lakata pienenemästä ja alkaa kasvaa. Tämä on merkki ylisovittamisesta ja osoittaa, että koulutus kannattaa todennäköisesti lopettaa tässä vaiheessa (tai ainakin tallentaa mallin tilannekuva).

![ylisovittaminen](../../../../../translated_images/fi/Overfitting.408ad91cd90b4371.webp)

## Miten ylisovittamista ehkäistään

Jos huomaat ylisovittamista, voit toimia jollakin seuraavista tavoista:

 * Lisää koulutusdatan määrää
 * Vähennä mallin monimutkaisuutta
 * Käytä jotakin [regularisointimenetelmää](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md), kuten [Dropout-menetelmää](../../4-ComputerVision/08-TransferLearning/TrainingTricks.md#dropout), jota käsittelemme myöhemmin.

## Ylisovittaminen ja harhan ja varianssin kompromissi

Ylisovittaminen on itse asiassa esimerkki tilastotieteessä yleisemmästä ongelmasta, jota kutsutaan [harhan ja varianssin kompromissiksi](https://en.wikipedia.org/wiki/Bias%E2%80%93variance_tradeoff). Jos tarkastelemme mallimme mahdollisia virhelähteitä, voimme erottaa kaksi virhetyyppiä:

* **Harhavirheet** johtuvat siitä, ettei algoritmimme pysty tunnistamaan koulutusdatan välisiä suhteita oikein. Syynä voi olla se, ettei mallimme ole riittävän tehokas (**alisovittuminen**).
* **Varianssivirheet**, johtuvat siitä, että malli sovittaa syötedatan kohinaan merkityksellisen yhteyden sijaan (**ylisovittuminen**).

Harhan ja varianssin termein ilmaistuna suuren varianssin malli sovittaa koulutusdatan kohinaan, joten koulutusvirhe voi edelleen pienentyä samalla kun validointivirhe alkaa kasvaa. **Aikainen pysäyttäminen** tarkoittaa koulutuksen lopettamista, kun validointivirhe ei enää parane. Regularisointi on toinen tapa vähentää ylisovittamista. Kumpikaan menetelmä ei takaa, että malli yleistyy hyvin.

## Yhteenveto

Tässä oppitunnissa opit kahden suosituimman tekoälykehyksen, TensorFlow’n ja PyTorchin, erilaisten API-rajapintojen eroista. Lisäksi opit erittäin tärkeästä aiheesta: ylisovittamisesta.

## 🚀 Haaste

Oheisten muistikirjojen lopussa on tehtäviä. Käy muistikirjat läpi ja ratkaise tehtävät.

## [Oppitunnin jälkeinen kysely](https://ff-quizzes.netlify.app/en/ai/quiz/10)

## Kertaus ja itsenäinen opiskelu

Tutustu seuraaviin aiheisiin:

- TensorFlow
- PyTorch
- Ylisovittaminen

Pohdi seuraavia kysymyksiä:

- Mitä eroa on TensorFlow’lla ja PyTorchilla?
- Mitä eroa on ylisovittamisella ja alisovittamisella?

## [Tehtävä](lab/README.md)

Tässä harjoitustyössä ratkaiset kaksi luokitteluongelmaa PyTorchilla tai TensorFlow’lla käyttäen yksi- ja monikerroksisia, täysin yhdistettyjä verkkoja.

* [Ohjeet](lab/README.md)
* [Muistikirja](lab/LabFrameworks.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->