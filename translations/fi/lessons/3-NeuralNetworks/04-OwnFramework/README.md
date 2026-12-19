# Johdanto neuroverkkoihin: monikerroksinen perceptron

Edellisessä osiossa tutustuit yksinkertaisimpaan neuroverkkotyyppiin – yksikerroksiseen perceptroniin, lineaariseen kahden luokan luokittelumalliin.

Tässä osiossa laajennamme tätä mallia joustavammaksi viitekehykseksi, jonka avulla voimme:

* suorittaa **moniluokkaista luokittelua** kahden luokan luokittelun lisäksi
* ratkaista **regressio-ongelmia** luokittelun lisäksi
* erotella luokkia, jotka eivät ole lineaarisesti erotettavissa

Kehitämme myös oman modulaarisen viitekehyksemme Pythonilla, jotta voimme rakentaa erilaisia neuroverkkoarkkitehtuureja.

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## Koneoppimisen formalisointi

Aloitetaan formuloimalla koneoppimisen ongelma. Oletetaan, että meillä on harjoitusaineisto **X** ja sen tunnisteet ovat **Y**, ja meidän on rakennettava malli *f* joka tekee mahdollisimman tarkkoja ennusteita. Ennusteiden laatua mitataan **häviöfunktiolla** &lagran;. Usein käytetään seuraavia häviöfunktioita:

* Regressio-ongelmassa, jossa meidän on ennustettava luku, voimme käyttää **absoluuttista virhettä** &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|, tai **neliövirhettä** &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* Luokittelussa voimme mitata **0–1-häviötä**, eli virheellisten ennusteiden osuutta. Tavallisessa yhden tunnisteen luokittelussa se on yksi miinus tarkkuus. Gradienttilaskennassa käytetään sen sijaan yleensä derivoituvaa häviöfunktiota, kuten **logistista häviötä** .

Yksikerroksisessa perceptronissa funktio *f* määriteltiin lineaariseksi funktioksi *f(x)=wx+b* (tässä *w* on painomatriisi, *x* on syötepiirteiden vektori ja *b* on harhavektori). Eri neuroverkkoarkkitehtuureissa tämä funktio voi olla monimutkaisempi.

> Luokittelussa on usein hyödyllistä saada vastaavien luokkien todennäköisyydet verkon tulosteena. Jotta mielivaltaiset luvut voidaan muuntaa todennäköisyyksiksi (esim. tuloksen normalisoimiseksi), käytämme usein **softmax-** funktiota &sigma;, jolloin funktio *f* saa muodon *f(x)=&sigma;(wx+b)*

Yllä olevan funktion *f* määritelmässä *w* ja *b* kutsutaan **parametreiksi** &theta;=⟨*w,b*⟩. Kun aineisto ⟨**X**,**Y**⟩, on annettu, voimme laskea koko aineiston kokonaisvirheen parametrien funktiona &theta;.

> ✅ **Neuroverkon koulutuksen tavoitteena on minimoida virhe muuttamalla parametreja &theta;**

## Gradienttilaskennan optimointi

Tunnettu funktion optimointimenetelmä on **gradienttilaskenta**. Ajatuksena on, että voimme laskea derivaatan (jota moniulotteisessa tapauksessa kutsutaan **gradientiksi**) häviöfunktiolle parametrien suhteen ja muuttaa parametreja niin, että virhe pienenee. Tämä voidaan esittää muodollisesti seuraavasti:

* Alusta parametrit joillakin satunnaisilla w:n arvoilla<sup>(0)</sup>, b<sup>(0)</sup>
* Toista seuraavaa vaihetta monta kertaa:
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

Koulutuksen aikana optimointivaiheet on tarkoitus laskea koko aineiston perusteella (muista, että häviö lasketaan kaikkien harjoitusnäytteiden summana). Käytännössä käytämme kuitenkin pieniä aineiston osia, joita kutsutaan **minieriksi**, ja laskemme gradientit tietojen osajoukon perusteella. Koska osajoukko valitaan joka kerta satunnaisesti, menetelmää kutsutaan **stokastiseksi gradienttilaskennaksi** ((SGD).).

## Monikerroksiset perceptronit ja takaisinpropagointi

Kuten edellä näimme, yksikerroksinen verkko pystyy luokittelemaan lineaarisesti erotettavissa olevia luokkia. Monipuolisemman mallin rakentamiseksi voimme yhdistää useita verkkokerroksia. Matemaattisesti tämä tarkoittaa, että funktio *f* saa monimutkaisemman muodon ja lasketaan useassa vaiheessa:
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

Tässä &alpha; on **epälineaarinen aktivointifunktio**, &sigma; on softmax-funktio, ja parametrit ovat &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

Gradienttilaskenta-algoritmi pysyy samana, mutta gradienttien laskeminen on vaikeampaa. Ketjusäännön avulla voimme laskea derivaatat seuraavasti:

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ Ketjusääntöä käytetään häviöfunktion derivaattojen laskemiseen parametrien suhteen.

Huomaa, että kaikkien näiden lausekkeiden vasemmanpuoleinen osa on sama. Siksi voimme laskea derivaatat tehokkaasti aloittamalla häviöfunktiosta ja etenemällä laskentagraafissa "taaksepäin". Tätä gradientin laskentaa kutsutaan **takaisinpropagoinniksi**, eli backpropiksi; optimointialgoritmi, kuten gradienttilaskenta, käyttää sitten gradientteja parametrien päivittämiseen.

<img alt="compute graph" src="../../../../../translated_images/fi/ComputeGraphGrad.4626252c0de03507.webp"/>

> Kuvan tekijä: [Dmitry Soshnikov](http://soshnikov.com)

> ✅ Käsittelemme backpropia paljon yksityiskohtaisemmin muistikirjaesimerkissä.  

## Yhteenveto

Tässä oppitunnissa rakensimme oman neuroverkkokirjaston ja käytimme sitä yksinkertaiseen kaksiulotteiseen luokittelutehtävään.

## 🚀 Haaste

Oheisessa muistikirjassa toteutat oman viitekehyksen monikerroksisten perceptronien rakentamiseen ja kouluttamiseen. Näet yksityiskohtaisesti, miten nykyaikaiset neuroverkot toimivat.

Siirry [OwnFramework](OwnFramework.ipynb) -muistikirjaan ja käy sen sisältö läpi.

## [Jälkikysely](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## Kertaus ja itsenäinen opiskelu

Takaisinpropagointi on yleinen tekoälyssä ja koneoppimisessa käytetty algoritmi, johon kannattaa tutustua [tarkemmin](https://wikipedia.org/wiki/Backpropagation)

## [Tehtävä](lab/README.md)

Tässä harjoituksessa käytät tällä oppitunnilla rakentamaasi viitekehystä MNIST-käsinkirjoitettujen numeroiden luokitteluun.

* [Ohjeet](lab/README.md)
* [Muistikirja](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->