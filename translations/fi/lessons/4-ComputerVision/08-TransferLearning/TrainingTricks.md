# Syväoppimisen koulutusniksit

Kun neuroverkot syvenevät, niiden koulutusprosessi muuttuu yhä haastavammaksi. Yksi merkittävä ongelma on niin sanotut [katoavat gradientit](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) tai [räjähtävät gradientit](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [Tämä julkaisu](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) antaa hyvän johdannon näihin ongelmiin.

Syvien verkkojen kouluttamiseksi tehokkaammin voidaan käyttää muutamia tekniikoita.

## Arvojen pitäminen järkevällä välillä

Numeeristen laskutoimitusten vakauttamiseksi haluamme varmistaa, että kaikki neuroverkkomme arvot ovat järkevällä asteikolla, tyypillisesti [-1..1] tai [0..1]. Tämä ei ole kovin tiukka vaatimus, mutta liukulukulaskennan luonteen vuoksi erisuuruisia arvoja ei voida käsitellä yhdessä tarkasti. Jos esimerkiksi laskemme yhteen 10<sup>-10</sup> ja 10<sup>10</sup>, saamme todennäköisesti 10<sup>10</sup>, koska pienempi arvo ”muunnetaan” samaan suuruusluokkaan kuin suurempi, jolloin mantissa katoaa.

Useimpien aktivointifunktioiden epälineaarisuudet sijaitsevat alueella [-1..1], joten kaikki syötedata kannattaa skaalata välille [-1..1] tai [0..1] väliin.

## Painojen alustus

Ihannetapauksessa haluamme arvojen olevan samalla alueella verkkokerrosten läpi kulkemisen jälkeen. Siksi on tärkeää alustaa painot siten, että arvojen jakauma säilyy.

Normaalijakauma **N(0,1)** ei ole hyvä idea, sillä jos meillä on *n* syötettä, tuloksen keskihajonta olisi *&radic;n*, ja arvot hyppäävät todennäköisesti pois väliltä [0..1] .

Seuraavia alustustapoja käytetään usein:

 * Tasajakauma -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** takaa, että nollakeskiarvoisilla ja keskihajonnaltaan 1:n suuruisilla syötteillä sama keskiarvo/ja keskihajonta säilyvät
 * **N(0,&radic;2/(n_in+n_out))** -- niin sanottu **Xavier-alustus** (`glorot`), joka auttaa pitämään signaalit sopivalla alueella sekä eteenpäin- että taaksepäin etenemisen aikana

## Eränormalisointi

Vaikka painot alustettaisiin oikein, ne voivat koulutuksen aikana kasvaa tai pienentyä mielivaltaisen paljon, jolloin signaalit siirtyvät pois sopivalta alueelta. Signaalit voidaan palauttaa oikealle alueelle käyttämällä jotakin **normalisointitekniikoista** . Niitä on useita (painonormalisointi, kerrosnormalisointi), mutta yleisimmin käytetty on eränormalisointi.

Eränormalisoinnin **idea** on ottaa huomioon kaikki minierän arvot ja normalisoida ne (eli vähentää keskiarvo ja jakaa keskihajonnalla) näiden arvojen perusteella. Se toteutetaan verkkokerroksena, joka normalisoi arvot painojen soveltamisen jälkeen mutta ennen aktivointifunktiota. Näin lopputarkkuus todennäköisesti paranee ja koulutus nopeutuu.

Tässä ovat [alkuperäinen artikkeli](https://arxiv.org/pdf/1502.03167.pdf) eränormalisoinnista, [Wikipedian selitys](https://en.wikipedia.org/wiki/Batch_normalization)ja [hyvä johdantoblogikirjoitus](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (sekä [venäjänkielinen versio](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** on mielenkiintoinen tekniikka, jossa satunnainen osuus neuroneista poistetaan käytöstä koulutuksen ajaksi. Se toteutetaan myös kerroksena, jolla on yksi parametri: (poistettavien neuronien osuus, tyypillisesti 10–50 %), ja koulutuksen aikana se asettaa satunnaiset syötevektorin alkiot nolliksi ennen niiden välittämistä seuraavalle kerrokselle.

Vaikka tämä saattaa kuulostaa oudolta ajatukselta, voit nähdä dropoutin vaikutuksen MNIST-numeroiden luokittelijan koulutukseen liittyvässä [`Dropout.ipynb`](Dropout.ipynb) -tiedostossa. Se nopeuttaa koulutusta ja auttaa saavuttamaan paremman tarkkuuden pienemmällä koulutusepookkien määrällä.

Tätä vaikutusta voidaan selittää usealla tavalla:

 * Sitä voidaan pitää malliin kohdistuvana satunnaisena tönäisynä, joka auttaa optimointia pääsemään pois paikallisesta minimistä
 * Sitä voidaan pitää *implisiittisenä mallien keskiarvoistamisena*, , sillä dropoutin aikana koulutamme hieman erilaista mallia

> *Jotkut sanovat, että kun humalainen yrittää oppia jotakin, hän muistaa sen seuraavana aamuna paremmin kuin selvä henkilö, koska aivot, joiden neuronit toimivat puutteellisesti, yrittävät sopeutua ja ymmärtää asian paremmin. Emme ole itse kokeilleet, pitääkö tämä paikkansa*

## Ylisovittamisen estäminen

Yksi syväoppimisen erittäin tärkeistä näkökohdista on kyky estää [ylisovittamista](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting). Vaikka voisi houkutella käyttää erittäin tehokasta neuroverkkomallia, mallin parametrien määrä on aina suhteutettava koulutusnäytteiden määrään.

> Varmista, että ymmärrät aiemmin esittelemämme [ylisovittamisen](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) käsitteen!

Ylisovittamista voi estää usealla tavalla:

 * Varhainen pysäytys -- seuraa jatkuvasti virhettä validointijoukossa ja lopeta koulutus, kun validointivirhe alkaa kasvaa.
 * Painojen eksplisiittinen vaimennus / Regularisointi -- häviöfunktioon lisätään ylimääräinen rangaistus painojen suurista itseisarvoista, mikä estää mallia tuottamasta hyvin epävakaita tuloksia
 * Mallien keskiarvoistaminen -- koulutetaan useita malleja ja lasketaan sitten tulosten keskiarvo. Tämä auttaa pienentämään varianssia.
 * Dropout (Implisiittinen mallien keskiarvoistaminen)

## Optimoijat / Koulutusalgoritmit

Toinen tärkeä koulutuksen osa-alue on hyvän koulutusalgoritmin valitseminen. Vaikka perinteinen **gradienttilaskeutuminen** on järkevä valinta, se voi joskus olla liian hidas tai aiheuttaa muita ongelmia.

Syväoppimisessa käytämme **stokastista gradienttilaskeutumista** (SGD), jossa gradienttilaskeutumista sovelletaan satunnaisesti koulutusjoukosta valittuihin minieriin. Painoja säädetään seuraavan kaavan mukaisesti:

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### Momentti

Momentilla **tehtävässä SGD:ssä**, säilytetään osa aiempien vaiheiden gradientista. Tämä muistuttaa liikkumista inertian vaikutuksesta: kun saamme tönäisyn toiseen suuntaan, liikeratamme ei muutu heti, vaan osa alkuperäisestä liikkeestä säilyy. Tässä otamme käyttöön toisen vektorin v, joka kuvaa *nopeutta*:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

Tässä parametri &gamma; ilmaisee, kuinka paljon inertia otetaan huomioon: &gamma;=0 vastaa perinteistä SGD:tä; &gamma;=1 on puhdas liikeyhtälö.

### Adam, Adagrad jne.

Koska kullakin kerroksella signaalit kerrotaan jollakin matriisilla W<sub>i</sub>, matriisista ||W<sub>i</sub>||riippuen gradientti voi joko pienentyä ja lähestyä nollaa tai kasvaa rajatta. Tämä on räjähtävien ja katoavien/gradienttien ongelman ydin.

Yksi ratkaisu tähän ongelmaan on käyttää yhtälössä vain gradientin suuntaa ja jättää itseisarvo huomiotta, eli

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||), missä ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

Tätä algoritmia kutsutaan nimellä **Adagrad**. Muita samaa ideaa käyttäviä algoritmeja: **RMSProp**, **Adam**

> **Adamia** pidetään erittäin tehokkaana algoritmina monissa sovelluksissa, joten jos et ole varma, mitä käyttää, valitse Adam.

### Gradientin leikkaus

Gradientin leikkaus on edellä kuvatun idean laajennus. Kun ||&nabla;&lagran;|| &le; &theta;, käytämme alkuperäistä gradienttia painojen optimoinnissa, ja kun ||&nabla;&lagran;|| > &theta; - jaamme gradientin sen normilla. Tässä &theta; on parametri; useimmissa tapauksissa voidaan valita &theta;=1 tai &theta;=10.

### Oppimisnopeuden vaimennus

Koulutuksen onnistuminen riippuu usein oppimisnopeusparametrista &eta;. On loogista olettaa, että suuremmat arvot &eta; johtavat nopeampaan koulutukseen, mitä yleensä haluamme koulutuksen alussa, ja pienemmät arvot &eta; auttavat hienosäätämään verkkoa. Siksi useimmissa tapauksissa haluamme pienentää arvoa &eta; koulutuksen aikana.

Tämä voidaan tehdä kertomalla &eta; jollakin luvulla (esim. 0,98) jokaisen koulutusepookin jälkeen tai käyttämällä monimutkaisempaa **oppimisnopeuden aikataulua**.

## Erilaiset verkkoarkkitehtuurit

Oikean verkkoarkkitehtuurin valitseminen ongelmaan voi olla hankalaa. Tavallisesti valitsemme arkkitehtuurin, jonka on osoitettu toimivan kyseisessä tehtävässä (tai samankaltaisessa tehtävässä). Tässä on [hyvä yleiskatsaus](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) tietokonenäön neuroverkkoarkkitehtuureihin.

> On tärkeää valita arkkitehtuuri, joka on riittävän tehokas käytettävissä olevien koulutusnäytteiden määrään nähden. Liian tehokkaan mallin valitseminen voi johtaa [ylisovittamiseen](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

Toinen hyvä tapa on käyttää arkkitehtuuria, joka mukautuu automaattisesti vaadittuun monimutkaisuuteen. Jossain määrin **ResNet-** arkkitehtuuri ja **Inception** mukautuvat itsenäisesti. [Lisää tietokonenäköarkkitehtuureista](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->