# Syväoppimisen koulutuskikkoja

Neuroverkkojen syventyessä niiden kouluttamisesta tulee yhä haastavampaa. Yksi merkittävä ongelma ovat niin sanotut [katoavat gradientit](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) tai [räjähtävät gradientit](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Tämä kirjoitus](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) antaa hyvän johdatuksen näihin ongelmiin.

Syvien verkkojen koulutuksen tehostamiseen voidaan käyttää muutamia tekniikoita.

## Arvojen pitäminen järkevällä välillä

Jotta numeeriset laskutoimitukset olisivat vakaampia, haluamme varmistaa, että kaikki neuroverkon arvot pysyvät järkevissä rajoissa, tyypillisesti välillä [-1..1] tai [0..1]. Tämä ei ole kovin tiukka vaatimus, mutta liukulukulaskennan luonteeseen kuuluu, ettei erisuuruisia arvoja voida käsitellä tarkasti yhdessä. Jos esimerkiksi laskemme yhteen luvut 10<sup>-10</sup> ja 10<sup>10</sup>, tulokseksi saadaan todennäköisesti 10<sup>10</sup>, koska pienempi arvo "muunnetaan" samaan suuruusluokkaan suuremman kanssa, jolloin mantissa katoaa.

Useimmissa aktivointifunktioissa epälineaarisuus sijoittuu välille [-1..1], joten kaikkien syötetietojen skaalaaminen välille [-1..1] tai [0..1] on järkevää.

## Painojen alustaminen

Ihannetapauksessa haluamme, että arvot ovat samalla vaihteluvälillä myös verkkokerrosten läpi kulkemisen jälkeen. Siksi painot on tärkeää alustaa niin, että arvojen jakauma säilyy.

Normaalijakauma **N(0,1)** ei ole hyvä idea, sillä jos meillä on *n* syötettä, tuloksen keskihajonta olisi *&radic;n*, ja arvot hyppäävät todennäköisesti pois väliltä [0..1] .

Usein käytetään seuraavia alustustapoja:

 * Tasajakauma -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** takaa, että nollakeskiarvoisilla ja keskihajonnaltaan 1:n suuruisilla syötteillä sama keskiarvo ja/keskihajonta säilyvät
 * **N(0,&radic;2/(n_in+n_out))** -- niin sanottu **Xavier-alustus** (`glorot`), joka auttaa pitämään signaalit sopivalla vaihteluvälillä sekä etenemisessä että takaisinetenemisessä

## Eränormalisointi

Oikein alustetut painotkin voivat koulutuksen aikana kasvaa tai pienentyä mielivaltaisesti, jolloin signaalit siirtyvät pois oikealta vaihteluväliltä. Signaalit voidaan palauttaa sopivalle välille käyttämällä jotakin **normalisointitekniikkaa** . Niitä on useita, kuten (painonormalisointi ja kerrosnormalisointi), mutta yleisimmin käytetään eränormalisointia.

Menetelmän **eränormalisointi** ideana on huomioida kaikki minierän arvot ja normalisoida ne (eli vähentää keskiarvo ja jakaa keskihajonnalla) näiden arvojen perusteella. Se toteutetaan verkkokerroksena, joka normalisoi arvot painojen soveltamisen jälkeen mutta ennen aktivointifunktiota. Tämän ansiosta lopputarkkuus on todennäköisesti parempi ja koulutus nopeampaa.

Tässä on [alkuperäinen artikkeli](https://arxiv.org/pdf/1502.03167.pdf) eränormalisoinnista, [Wikipedian selitys](https://en.wikipedia.org/wiki/Batch_normalization)sekä [hyvä aihetta johdatteleva blogikirjoitus](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (ja sen [venäjänkielinen versio](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** on mielenkiintoinen tekniikka, jossa koulutuksen aikana poistetaan satunnainen osuus neuroneista. Se toteutetaan myös kerroksena, jolla on yksi parametri: (poistettavien neuronien osuus, yleensä 10–50 %), ja koulutuksen aikana se asettaa satunnaisia syötevektorin alkioita nollaksi ennen niiden siirtämistä seuraavalle kerrokselle.

Vaikka tämä saattaa kuulostaa oudolta idealta, voit nähdä dropoutin vaikutuksen MNIST-numeroiden luokittelijan koulutukseen tässä [`Dropout.ipynb`](Dropout.ipynb) muistikirjassa. Se nopeuttaa koulutusta ja auttaa saavuttamaan paremman tarkkuuden harvemmilla koulutusepookeilla.

Tätä vaikutusta voidaan selittää monella tavalla:

 * Sitä voidaan pitää satunnaisena häiriötekijänä, joka auttaa mallia pääsemään pois optimoinnin paikallisesta minimistä
 * Sitä voidaan pitää *implisiittisenä mallien keskiarvottamisena*, sillä dropoutin aikana voidaan ajatella koulutettavan hieman erilaista mallia

> *Jotkut sanovat, että humalainen oppii jonkin asian ja muistaa sen seuraavana aamuna selväpäistä paremmin, koska aivot yrittävät sopeutua merkityksen ymmärtämiseen, kun osa neuroneista toimii väärin. Emme ole itse kokeilleet, pitääkö tämä paikkansa*

## Ylisovittamisen ehkäiseminen

Yksi syväoppimisen tärkeistä osa-alueista on kyky ehkäistä [ylisovittamista](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Vaikka tehokkaan neuroverkon käyttö voi houkutella, mallin parametrien määrä on aina sovitettava koulutusesimerkkien määrään.

> Varmista, että ymmärrät aiemmin esittelemämme [ylisovittamisen](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) käsitteen!

Ylisovittamista voi ehkäistä monella tavalla:

 * Varhainen pysäyttäminen -- seuraa jatkuvasti virhettä validointijoukossa ja pysäytä koulutus, kun validointivirhe alkaa kasvaa.
 * Eksplisiittinen painojen vaimennus / Regularisointi -- häviöfunktioon lisätään ylimääräinen rangaistus painojen suurista itseisarvoista, mikä estää mallia tuottamasta erittäin epävakaita tuloksia
 * Mallien keskiarvottaminen -- koulutetaan useita malleja ja lasketaan niiden tulosten keskiarvo. Tämä auttaa pienentämään varianssia.
 * Dropout (Implisiittinen mallien keskiarvottaminen)

## Optimoijat / Koulutusalgoritmit

Toinen tärkeä koulutuksen osa-alue on hyvän koulutusalgoritmin valinta. Vaikka perinteinen **gradienttilaskeutuminen** on järkevä vaihtoehto, se voi joskus olla liian hidas tai aiheuttaa muita ongelmia.

Syväoppimisessa käytämme **stokastista gradienttilaskeutumista** (SGD), jossa gradienttilaskeutusta sovelletaan satunnaisesti koulutusjoukosta valittuihin minieriin. Painoja säädetään seuraavan kaavan mukaan:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Liikemäärä

Menetelmässä **liikemäärällinen SGD**, säilytämme osan edellisten vaiheiden gradientista. Tämä muistuttaa liikkumista hitauden vaikutuksesta: jos saamme iskun toiseen suuntaan, liikeratamme ei muutu heti, vaan osa alkuperäisestä liikkeestä säilyy. Tässä otamme käyttöön toisen vektorin v kuvaamaan *nopeutta*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Parametri &gamma; ilmaisee, kuinka paljon huomioimme hitauden: &gamma;=0 vastaa tavallista SGD:tä; &gamma;=1 vastaa puhdasta liikeyhtälöä.

### Adam, Adagrad jne.

Koska jokaisessa kerroksessa signaalit kerrotaan jollakin matriisilla W<sub>i</sub>, matriisista ||W<sub>i</sub>||riippuen gradientti voi joko pienentyä ja lähestyä nollaa tai kasvaa rajatta. Tämä on räjähtävien ja/katoavien gradienttien ongelman ydin.

Yksi ratkaisu tähän ongelmaan on käyttää yhtälössä vain gradientin suuntaa ja jättää sen itseisarvo huomioimatta, eli

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), missä ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Tätä algoritmia kutsutaan nimellä **Adagrad**. Muita samaa ideaa käyttäviä algoritmeja ovat **RMSProp**, **Adam**

> **Adam** on monissa sovelluksissa erittäin tehokas algoritmi, joten jos et ole varma, mitä käyttää, valitse Adam.

### Gradientin leikkaaminen

Gradientin leikkaaminen on edellä kuvatun idean laajennus. Kun ||&nabla;&lagran;|| &le; &theta;, käytämme painojen optimoinnissa alkuperäistä gradienttia, ja kun ||&nabla;&lagran;|| > &theta; , jaamme gradientin sen normilla. Tässä &theta; on parametri, jolle voidaan useimmissa tapauksissa valita &theta;=1 tai &theta;=10.

### Oppimisnopeuden pienentäminen

Koulutuksen onnistuminen riippuu usein oppimisnopeuden parametrista &eta;. On loogista olettaa, että suuremmat arvot parametrille &eta; nopeuttavat koulutusta, mitä yleensä haluamme koulutuksen alussa, ja pienempi arvo parametrille &eta; auttaa hienosäätämään verkkoa. Siksi useimmissa tapauksissa haluamme pienentää parametria &eta; koulutuksen aikana.

Tämä voidaan tehdä kertomalla parametri &eta; jollakin luvulla (esimerkiksi 0,98) jokaisen koulutusepookin jälkeen tai käyttämällä monimutkaisempaa **oppimisnopeuden aikataulutusta**.

## Erilaiset verkkoarkkitehtuurit

Oikean verkkoarkkitehtuurin valinta tehtävään voi olla hankalaa. Tavallisesti valitaan arkkitehtuuri, jonka on osoitettu toimivan juuri kyseisessä tehtävässä (tai samankaltaisessa tehtävässä). Tässä on [hyvä yleiskatsaus](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) tietokonenäön neuroverkkoarkkitehtuureihin.

> On tärkeää valita arkkitehtuuri, joka on riittävän tehokas käytettävissä olevien koulutusesimerkkien määrään nähden. Liian tehokkaan mallin valinta voi johtaa [ylisovittamiseen](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Toinen hyvä vaihtoehto on käyttää arkkitehtuuria, joka mukautuu automaattisesti tarvittavaan monimutkaisuuteen. Tietyssä määrin **ResNet-** arkkitehtuuri ja **Inception** mukautuvat itse. [Lisää tietokonenäön arkkitehtuureista](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->