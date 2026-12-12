# Johdatus neuroverkkoihin: monikerroksinen perceptron

Edellisessä osiossa tutustuit yksinkertaisimpaan neuroverkkorakenteeseen – yksikerroksiseen perceptroniin, lineaariseen kahden luokan luokittelumalliin.

Tässä osiossa laajennamme tätä mallia joustavammaksi kehykseksi, jonka avulla voimme:

* suorittaa **moniluokkaista luokittelua** kahden luokan luokittelun lisäksi
* ratkaista **regressio-ongelmia** luokittelun lisäksi
* erotella luokkia, joita ei voida erottaa lineaarisesti

Kehitämme myös oman modulaarisen Python-kehyksen, jonka avulla voimme rakentaa erilaisia neuroverkkoarkkitehtuureja.

## [Ennakkotietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Koneoppimisen formalisointi

Aloitetaan koneoppimisongelman formalisoinnilla. Oletetaan, että meillä on koulutusaineisto **X** ja luokat **Y**, ja meidän täytyy rakentaa malli *f* joka tekee mahdollisimman tarkkoja ennusteita. Ennusteiden laatua mitataan **häviöfunktiolla** &lagran;. Usein käytetään seuraavia häviöfunktioita:

* Regressio-ongelmassa, jossa ennustetaan lukua, voidaan käyttää **absoluuttista virhettä** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, tai **neliövirhettä** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Luokittelussa käytetään **0–1-häviötä** (joka on käytännössä sama kuin mallin **tarkkuus** mallin), tai **logistista häviötä**.

Yksikerroksisessa perceptronissa funktio *f* määriteltiin lineaariseksi funktioksi *f(x)=wx+b* (missä *w* on painomatriisi, *x* on syötepiirteiden vektori ja *b* on biasvektori). Eri neuroverkkoarkkitehtuureissa tämä funktio voi olla monimutkaisempi.

> Luokittelussa on usein toivottavaa, että verkon tulosteena saadaan luokkien todennäköisyydet. Mielivaltaisten lukujen muuntamiseen todennäköisyyksiksi (esimerkiksi tulosteen normalisointiin), käytetään usein **softmax-** funktiota &sigma;, jolloin funktio *f* muuttuu muotoon *f(x)=&sigma;(wx+b)*

Edellä esitetyssä funktion *f* määritelmässä *w* ja *b* kutsutaan **parametreiksi** &theta;=⟨*w,b*⟩. Kun käytössä on aineisto ⟨**X**,**Y**⟩, voimme laskea koko aineiston kokonaisvirheen parametrien funktiona &theta;.

> ✅ **Neuroverkon koulutuksen tavoitteena on pienentää virhettä muuttamalla parametreja &theta;**

## Gradienttilaskun optimointi

Tunnettu funktion optimointimenetelmä on **gradienttilasku**. Ajatuksena on laskea häviöfunktion derivaatta (moniulotteisessa tapauksessa gradientiksi kutsuttu **gradientti**) parametrien suhteen ja muuttaa parametreja siten, että virhe pienenee. Tämä voidaan esittää muodollisesti seuraavasti:

* Alusta parametrit satunnaisilla arvoilla w<sup>(0)</sup>, b<sup>(0)</sup>
* Toista seuraavaa vaihetta monta kertaa:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Koulutuksen aikana optimointivaiheet on tarkoitus laskea koko aineiston perusteella (muista, että häviö lasketaan kaikkien koulutusesimerkkien yli summana). Käytännössä aineistosta kuitenkin otetaan pieniä osajoukkoja, joita kutsutaan **minieriksi**, ja gradientit lasketaan näiden dataosajoukkojen perusteella. Koska osajoukko valitaan joka kerta satunnaisesti, menetelmää kutsutaan **stokastiseksi gradienttilaskuksi** (SGD).

## Monikerroksiset perceptronit ja takaisinkytkentä

Kuten edellä nähtiin, yksikerroksinen verkko pystyy luokittelemaan lineaarisesti erotettavat luokat. Monipuolisemman mallin rakentamiseksi voimme yhdistää verkkoon useita kerroksia. Matemaattisesti tämä tarkoittaa, että funktio *f* on monimutkaisempi ja lasketaan useassa vaiheessa:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Tässä &alpha; on **epälineaarinen aktivointifunktio**, &sigma; on softmax-funktio, ja parametrit ovat &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradienttilaskualgoritmi pysyy samana, mutta gradienttien laskeminen on vaikeampaa. Ketjusäännön avulla voimme laskea derivaatat seuraavasti:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Ketjusääntöä käytetään laskettaessa häviöfunktion derivaattoja parametrien suhteen.

Huomaa, että kaikkien näiden lausekkeiden vasemmanpuoleinen osa on sama, joten voimme laskea derivaatat tehokkaasti aloittamalla häviöfunktiosta ja etenemällä laskentagraafissa ”taaksepäin”. Siksi monikerroksisen perceptronin koulutusmenetelmää kutsutaan **takaisinkytkennäksi**, tai backprop-menetelmäksi.

<img alt="compute graph" src="../../../../../translated_images/fi/ComputeGraphGrad.4626252c0de03507.webp"/>

> Kuvan tekijä: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Käsittelemme takaisinkytkentää huomattavasti tarkemmin esimerkkimuistikirjassamme.  

## Yhteenveto

Tässä oppitunnissa rakensimme oman neuroverkkokirjaston ja käytimme sitä yksinkertaisessa kaksiulotteisessa luokittelutehtävässä.

## 🚀 Haaste

Oheisessa muistikirjassa toteutat oman kehyksen monikerroksisten perceptronien rakentamiseen ja kouluttamiseen. Näet yksityiskohtaisesti, miten nykyaikaiset neuroverkot toimivat.

Siirry [OwnFramework](OwnFramework.ipynb) -muistikirjaan ja käy se läpi.

## [Oppitunnin jälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Kertaus ja itseopiskelu

Takaisinkytkentä on yleinen tekoälyssä ja koneoppimisessa käytettävä algoritmi, johon kannattaa perehtyä [tarkemmin](https://wikipedia.org/wiki/Backpropagation)

## [Tehtävä](lab/README.md)

Tässä harjoituksessa käytät tällä oppitunnilla rakentamaasi kehystä käsinkirjoitettujen MNIST-numeroiden luokitteluun.

* [Ohjeet](lab/README.md)
* [Muistikirja](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->