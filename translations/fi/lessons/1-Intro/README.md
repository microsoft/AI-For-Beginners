# Johdatus tekoälyyn

![Yhteenveto tekoälyä käsittelevästä sisällöstä piirroksessa](../../../../translated_images/fi/ai-intro.bf28d1ac4235881c.webp)

> Muistiinpanopiirros: [Tomomi Imura](https://twitter.com/girlie_mac)

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/1)

**Tekoäly** (lyhyesti AI) on kiehtova tieteenala, joka tutkii, miten tietokoneet voidaan saada käyttäytymään älykkäästi eli tekemään esimerkiksi asioita, joissa ihmiset ovat hyviä.

Alun perin tietokoneet keksi [Charles Babbage](https://en.wikipedia.org/wiki/Charles_Babbage) suorittamaan laskutoimituksia tarkasti määriteltyjen menettelyjen eli algoritmien mukaisesti. Vaikka nykyiset tietokoneet ovat huomattavasti kehittyneempiä kuin 1800-luvulla ehdotettu alkuperäinen malli, ne noudattavat edelleen samaa hallitun laskennan periaatetta. Siksi tietokoneen voi ohjelmoida tekemään jotakin, jos tiedämme täsmälleen, mitä vaiheita tavoitteen saavuttaminen edellyttää.

![Valokuva henkilöstä](../../../../translated_images/fi/dsh_age.d212a30d4e54fb5f.webp)

> Valokuvan ottanut [Vickie Soshnikova](http://twitter.com/vickievalerie)

> ✅ Ihmisen iän arvioimista valokuvasta on vaikea kuvata kattavana joukkona täsmällisiä sääntöjä. Arvio voi olla väärä tai puolueellinen, joten sitä ei pidä pitää henkilön varmennettuna ikänä.

---

On kuitenkin tehtäviä, joille on vaikea kirjoittaa kattavia sääntöjä. Ajatellaan esimerkiksi ihmisen iän arvioimista valokuvasta. Käsin kirjoitettujen sääntöjen sijaan tietokone voi oppia monista valokuvista, joiden yhteydessä on ilmoitettu oikea ikä. Tätä lähestymistapaa kutsutaan **koneoppimiseksi**, ja siihen tutustutaan myöhemmin tässä oppitunnissa. Sen arviotkin voivat silti olla epätarkkoja.

✅ Mieti tehtäviä, jotka voisit antaa tietokoneen hoidettaviksi ja joissa tekoälystä olisi hyötyä. Pohdi rahoituksen, lääketieteen ja taiteen aloja: miten ne hyötyvät tekoälystä nykyään?

## Heikko tekoäly ja vahva tekoäly

Heikko tekoäly | Vahva tekoäly
---------------------------------------|-------------------------------------
Heikolla tekoälyllä tarkoitetaan tekoälyjärjestelmiä, jotka on suunniteltu ja koulutettu tiettyä tehtävää tai rajattua tehtäväjoukkoa varten.|Vahvalla tekoälyllä eli yleisellä tekoälyllä (AGI)tarkoitetaan tekoälyjärjestelmiä, joilla on ihmisen tasoinen älykkyys ja ymmärrys.
Nämä tekoälyjärjestelmät pystyvät suorittamaan tehtäviä, joita varten ne on rakennettu tai koulutettu, usein erittäin hyvin, mutta se ei yksin osoita ihmisen tasoista yleistä älykkyyttä.|Määritelmät vaihtelevat, mutta AGI:llä tarkoitetaan yleensä kykyä oppia ja suorittaa monenlaisia älyllisiä tehtäviä. Tietoisuus on erillinen ja kiistanalainen kysymys, eikä sitä pidetä yksimielisesti vaatimuksena.
Heikon tekoälyn esimerkkejä ovat virtuaaliavustajat, kuten Siri ja Alexa, suoratoistopalvelujen käyttämät suosittelualgoritmit sekä tiettyjä asiakaspalvelutehtäviä varten suunnitellut chatbotit.|Vahvan tekoälyn saavuttaminen on tekoälytutkimuksen pitkän aikavälin tavoite. Se edellyttäisi sellaisten tekoälyjärjestelmien kehittämistä, jotka pystyvät päättelemään, oppimaan, ymmärtämään ja mukautumaan monenlaisiin tehtäviin ja tilanteisiin.
Heikko tekoäly on pitkälle erikoistunutta, eikä sillä ole ihmisen kaltaisia kognitiivisia kykyjä tai yleisiä ongelmanratkaisutaitoja oman rajatun toimialueensa ulkopuolella.|Vahva tekoäly on tällä hetkellä teoreettinen käsite, eikä yksikään tekoälyjärjestelmä ole saavuttanut tällaista yleisen älykkyyden tasoa.

Lisätietoja on aiheesta **[Yleinen tekoäly](https://en.wikipedia.org/wiki/Artificial_general_intelligence)** (AGI).
## Älykkyyden määritelmä ja Turingin testi

Yksi ongelmista, joita kohdataan käsiteltäessä käsitettä **[älykkyys](https://en.wikipedia.org/wiki/Intelligence)** on se, ettei käsitteelle ole selkeää määritelmää. Älykkyyden voi väittää liittyvän **abstraktiin ajatteluun**, tai **itsetietoisuuteen**, mutta emme pysty määrittelemään sitä kunnolla.

![Kuva kissasta](../../../../translated_images/fi/photo-cat.8c8e8fb760ffe457.webp)

> [Kuva:](https://unsplash.com/photos/75715CVEJhI) valokuvaaja [Amber Kipp](https://unsplash.com/@sadmax) Unsplashista

Havainnollistaaksesi käsitteen *älykkyys*, monitulkintaisuutta, yritä vastata kysymykseen: ”Onko kissa älykäs?” Eri ihmiset vastaavat tähän kysymykseen yleensä eri tavoin, sillä ei ole yleisesti hyväksyttyä testiä, jolla väitteen paikkansapitävyys voitaisiin todistaa. Ja jos uskot sellaisen olevan olemassa, kokeilepa tehdä kissallesi älykkyystesti...

✅ Mieti hetki, miten määrittelet älykkyyden. Onko labyrintin ratkaiseva ja ruoanhakureitin löytävä varis älykäs? Entä lapsi?

---

AGI:stä keskustellessaan tutkijat pohtivat, miten järjestelmän kykyjä voisi arvioida. [Alan Turing](https://en.wikipedia.org/wiki/Alan_Turing) esitti jäljittelyleikin, jota nykyään kutsutaan yleisesti **[Turingin testiksi](https://en.wikipedia.org/wiki/Turing_test)**. Eräässä testin versiossa ihmistuomari yrittää tekstikeskustelun avulla erottaa tietokoneen ihmisestä. Tulos mittaa suoriutumista kyseisessä tilanteessa, mutta se ei yksin osoita yleistä älykkyyttä tai tietoisuutta.

> Chatbot-niminen [Eugene Goostman](https://en.wikipedia.org/wiki/Eugene_Goostman), jota kehitettiin Pietarissa, pääsi lähelle Turingin testin läpäisemistä vuonna 2014 hyödyntämällä ovelaa persoonallisuustemppua. Se kertoi aluksi olevansa 13-vuotias ukrainalaispoika, mikä selittäisi tiedonpuutetta ja joitakin tekstin ristiriitaisuuksia. Bottiin uskoi 30 prosenttia tuomareista viiden minuutin keskustelun jälkeen. Turing arveli, että kone pystyisi läpäisemään tällaisen testin vuoteen 2000 mennessä. On kuitenkin ymmärrettävä, ettei tämä tarkoita, että olisimme luoneet älykkään järjestelmän tai että tietokone olisi huijannut ihmiskuulustelijaa: järjestelmä ei huijannut ihmisiä, vaan sen tekivät botin luojat.!

✅ Onko chatbot joskus saanut sinut luulemaan, että puhut ihmiselle? Miten se sai sinut vakuuttuneeksi?

## Tekoälyn erilaiset lähestymistavat

Jos haluamme tietokoneen käyttäytyvän ihmisen tavoin, meidän on jotenkin mallinnettava tietokoneessa ajattelutapamme. Siksi meidän on yritettävä ymmärtää, mikä tekee ihmisestä älykkään.

> Jotta voimme ohjelmoida koneeseen älykkyyttä, meidän on ymmärrettävä, miten omat päätöksentekoprosessimme toimivat. Jos tarkastelet hetken omaa ajatteluasi, huomaat, että jotkin prosessit tapahtuvat tiedostamatta – esimerkiksi pystymme erottamaan kissan koirasta ajattelematta asiaa – kun taas toiset edellyttävät päättelyä.

Tähän ongelmaan on kaksi mahdollista lähestymistapaa:

Ylhäältä alas -lähestymistapa (Symbolinen päättely) | Alhaalta ylös -lähestymistapa (Neuroverkot)
---------------------------------------|-------------------------------------
Ylhäältä alas -lähestymistavassa mallinnetaan sitä, miten ihminen päättelee ratkaistessaan ongelmaa. Siinä poimitaan ihmiseltä **tietoa** ja esitetään se tietokoneen ymmärtämässä muodossa. Lisäksi meidän on kehitettävä tapa mallintaa **päättelyä** tietokoneessa. | Alhaalta ylös -lähestymistavassa mallinnetaan ihmisaivojen rakennetta, joka koostuu valtavasta määrästä yksinkertaisia yksiköitä eli **hermosoluja**. Kukin hermosolu toimii kuin syötteidensä painotettu keskiarvo. Voimme kouluttaa hermosoluverkoston ratkaisemaan hyödyllisiä ongelmia antamalla sille **opetusdataa**.

Älykkyyteen on myös muita mahdollisia lähestymistapoja:

* Niin sanottu **emergentti**, **synerginen** tai **moniagenttinen lähestymistapa** perustuu siihen, että monimutkaista älykästä käyttäytymistä voi syntyä, kun suuri määrä yksinkertaisia agentteja toimii vuorovaikutuksessa. Evolutiivisen kybernetiikan mukaan [evolutiivinen kybernetiikka](https://en.wikipedia.org/wiki/Global_brain#Evolutionary_cybernetics)älykkyys voi *syntyä* yksinkertaisemmasta, reaktiivisesta käyttäytymisestä prosessissa, jota kutsutaan *metasysteemin siirtymäksi*.

* Niin sanottu **evolutiivinen lähestymistapa**, tai **geneettinen algoritmi** on evoluution periaatteisiin perustuva optimointiprosessi.

Tutustumme näihin lähestymistapoihin myöhemmin kurssilla, mutta keskitymme nyt kahteen pääsuuntaukseen: ylhäältä alas- ja alhaalta ylös -lähestymistapaan.

### Ylhäältä alas -lähestymistapa

Ylhäältä alas -lähestymistavassa **ylhäältä alas -lähestymistapa**, pyrimme mallintamaan päättelyämme. Koska pystymme seuraamaan ajatuksiamme päätellessämme, voimme yrittää muodostaa tästä prosessista täsmällisen kuvauksen ja ohjelmoida sen tietokoneeseen. Tätä kutsutaan **symboliseksi päättelyksi**.

Ihmisillä on usein mielessään sääntöjä, jotka ohjaavat päätöksentekoa. Kun lääkäri esimerkiksi tekee diagnoosia, hän saattaa huomata potilaalla kuumetta ja päätellä, että kehossa saattaa olla tulehdus. Soveltamalla suureen määrään sääntöjä tietyssä ongelmassa lääkäri voi päätyä lopulliseen diagnoosiin.

Tämä lähestymistapa nojaa vahvasti **tiedon esittämiseen** ja **päättelyyn**. Tiedon poimiminen ihmisasiantuntijalta voi olla vaikeaa, sillä ihmiset eivät aina osaa selittää päätöksensä jokaista vaihetta. Täydellisen ja luotettavan sääntökokonaisuuden kirjoittaminen voi olla erityisen haastavaa esimerkiksi silloin, kun ikää arvioidaan valokuvasta.

### Alhaalta ylös -lähestymistapa

Vaihtoehtoisesti voimme yrittää mallintaa aivojemme yksinkertaisimpia osia – hermosolua. Voimme rakentaa tietokoneeseen niin sanotun **keinotekoisen neuroverkon** ja yrittää sitten opettaa sen ratkaisemaan ongelmia antamalla sille esimerkkejä. Tämä muistuttaa sitä, miten vastasyntynyt lapsi oppii ympäristöstään havainnoimalla sitä.

✅ Tutki hieman, miten vauvat oppivat. Mitkä ovat vauvan aivojen perusosat?

> | Entä koneoppiminen?         |      |
> |--------------|-----------|
> | Tekoälyn osa-aluetta, jossa tietokone oppii ratkaisemaan ongelmia datan perusteella, kutsutaan **koneoppimiseksi**. Emme käsittele tällä kurssilla perinteistä koneoppimista. Tutustu sen sijaan erilliseen [Koneoppimista aloittelijoille](http://aka.ms/ml-beginners) -opintokokonaisuuteen. |   ![Koneoppimista aloittelijoille](../../../../translated_images/fi/ml-for-beginners.9e4fed176fd5817d.webp)    |

## Lyhyt tekoälyn historia

Tekoälystä tuli tieteenala 1900-luvun puolivälissä. Aluksi symbolinen päättely oli vallitseva lähestymistapa, ja se johti useisiin merkittäviin saavutuksiin, kuten asiantuntijajärjestelmiin – tietokoneohjelmiin, jotka pystyivät toimimaan asiantuntijan tavoin joillakin rajatuilla ongelma-alueilla. Pian kuitenkin huomattiin, ettei tällainen lähestymistapa skaalaudu hyvin. Asiantuntijan tiedon poimiminen, sen esittäminen tietokoneessa ja tietokannan pitäminen ajan tasalla osoittautuivat hyvin monimutkaisiksi tehtäviksi, jotka olivat monissa tapauksissa liian kalliita käytännön toteutukseen. Tämä johti niin sanottuun [tekoälyn talveen](https://en.wikipedia.org/wiki/AI_winter) 1970-luvulla.

<img alt="Brief History of AI" src="../../../../translated_images/fi/history-of-ai.7e83efa70b537f5a.webp" width="70%"/>

> Kuvan tekijä: [Dmitry Soshnikov](http://soshnikov.com)

Ajan myötä laskentateho halpeni ja dataa tuli saataville enemmän. Siksi neuroverkkopohjaiset lähestymistavat alkoivat osoittaa erinomaista suorituskykyä ihmisiin verrattuna monilla aloilla, kuten konenäössä ja puheen ymmärtämisessä. Viime vuosikymmenen aikana käsitettä tekoäly on käytetty pääasiassa neuroverkkojen synonyymina, sillä useimmat kuulemamme tekoälyn menestystarinat perustuvat niihin.

Lähestymistapojen muutosta voi tarkastella esimerkiksi shakkia pelaavan tietokoneohjelman kehityksessä:

* Varhaiset shakkiohjelmat perustuivat hakuihin: ohjelma yritti nimenomaisesti arvioida vastustajan mahdollisia siirtoja tietylle määrälle seuraavia siirtoja ja valitsi optimaalisen siirron sen perusteella, millaiseen asemaan muutamalla siirrolla voitiin päästä. Tämä johti niin sanotun [alpha-beta-karsinnan](https://en.wikipedia.org/wiki/Alpha%E2%80%93beta_pruning) hakualgoritmin kehittämiseen.
* Hakustrategiat toimivat hyvin pelin loppupuolella, kun mahdollisten siirtojen pieni määrä rajaa hakutilaa. Pelin alussa hakutila on kuitenkin valtava, ja algoritmia voidaan parantaa oppimalla ihmispelaajien aiemmista otteluista. Myöhemmissä kokeiluissa käytettiin niin sanottua [tapauspohjaista päättelyä](https://en.wikipedia.org/wiki/Case-based_reasoning), jossa ohjelma etsi tietokannasta tapauksia, jotka muistuttivat mahdollisimman paljon pelin nykyistä asemaa.
* Nykyaikaiset ihmiset voittavat ohjelmat perustuvat neuroverkkoihin ja [vahvistusoppimiseen](https://en.wikipedia.org/wiki/Reinforcement_learning), jossa ohjelmat oppivat pelaamaan pelaamalla pitkään itseään vastaan ja oppimalla omista virheistään – aivan kuten ihmiset oppivat pelaamaan shakkia. Tietokoneohjelma pystyy kuitenkin pelaamaan paljon enemmän pelejä huomattavasti lyhyemmässä ajassa, joten se voi oppia paljon nopeammin.

✅ Tutki hieman muita pelejä, joita tekoäly on pelannut.

Samoin voimme nähdä, miten ”puhuvien ohjelmien” luomiseen liittyvä lähestymistapa (eli ohjelmien, jotka saattaisivat läpäistä Turingin testin,) on muuttunut:

* Tällaiset varhaiset ohjelmat, kuten [Eliza](https://en.wikipedia.org/wiki/ELIZA), perustuivat hyvin yksinkertaisiin kielioppisääntöihin ja syötetyn lauseen muotoilemiseen uudelleen kysymykseksi.
* Ääniavustajat, kuten Siri ja Alexa, ovat hybridijärjestelmiä. Ne muuntavat puheen tekstiksi ja tunnistavat tarkoituksemme neuroverkkojen avulla sekä suorittavat sitten tarvittavat toiminnot jonkin päättelyn tai eksplisiittisten algoritmien avulla. Tämän alan tuotteet muuttuvat nopeasti: Microsoft lopetti Cortanan käytön vuosina 2023 ja 2024, ja Google alkoi korvata Google Assistantia Geminillä puhelimissa syyskuussa 2026.
* Nykyaikaiset suuret kielimallit pystyvät tuottamaan keskustelua monista aiheista. Sovelluksissa niitä voidaan yhdistää työkaluihin tai muihin osiin, mutta sujuvatkin vastaukset voivat olla virheellisiä.

<img alt="the Turing test's evolution" src="../../../../translated_images/fi/turing-test-evol.4184696701293ead.webp" width="70%"/>

> Kuvan tekijä: Dmitry Soshnikov, [valokuva:](https://unsplash.com/photos/r8LmVbUKgns) valokuvaaja [Marina Abrosimova](https://unsplash.com/@abrosimova_marina_foto), Unsplash

## Tekoälyn viimeaikainen tutkimus

Neuroverkkojen tutkimus alkoi kasvaa voimakkaasti noin vuonna 2010, kun suuria julkisia tietoaineistoja alkoi tulla saataville. Valtava kuvakokoelma nimeltä [ImageNet](https://en.wikipedia.org/wiki/ImageNet), joka sisältää noin 14 miljoonaa merkittyä kuvaa, synnytti [ImageNet Large Scale Visual Recognition Challenge](https://image-net.org/challenges/LSVRC/).

![ILSVRC-tarkkuus](../../../../lessons/1-Intro/images/ilsvrc.gif)

> Kuvan tekijä [Dmitry Soshnikov](http://soshnikov.com)

Vuonna 2012, [AlexNet](https://proceedings.neurips.cc/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html) osoitti syvien [konvoluutiohermoverkkojen](../4-ComputerVision/07-ConvNets/README.md) tehokkuuden ImageNet-luokittelussa. CNN:iä oli käytetty kuvien luokitteluun jo ennen vuotta 2012. Vuonna 2015 ResNet-arkkitehtuuri paransi ImageNet-luokittelun vertailutulosta entisestään ([ResNet-artikkeli](https://doi.org/10.1109/CVPR.2016.90)).

Sen jälkeen neuroverkot ovat menestyneet erittäin hyvin monissa tehtävissä:

---

Vuosi | Raportoidut vertailut ihmisiin vertailuarvioinneissa
-----|--------
2015 | [Kuvien luokittelu](https://doi.org/10.1109/ICCV.2015.123)
2016 | [Keskustelevan puheen tunnistus](https://arxiv.org/abs/1610.05256)
2018 | [Automaattinen konekäännös](https://arxiv.org/abs/1803.05567) (kiinasta englantiin)
2020 | [Kuvatekstien luominen](https://arxiv.org/abs/2009.13682)

Nämä vertailut koskevat tiettyjä tietojoukkoja, arviointimenetelmiä ja tehtäviä; ne eivät tarkoita, että järjestelmä vastaisi ihmisen kykyjä kaikissa tilanteissa.

Suuret kielimallit, kuten BERT ja GPT, koulutetaan suurilla tekstikokoelmilla, ja niitä voidaan mukauttaa tarkempiin tehtäviin. Niiden tuotoksia on arvioitava, varsinkin kun virheet voivat aiheuttaa haittaa. Opimme lisää aiheesta [Luonnollisen kielen käsittely](../5-NLP/README.md) myöhemmin tällä kurssilla.

## 🚀 Haaste

Tutki internetiä ja selvitä, missä tekoälyä mielestäsi käytetään tehokkaimmin. Onko se karttasovelluksessa, jossakin puheesta tekstiksi -palvelussa vai videopelissä? Selvitä, miten järjestelmä on rakennettu.

## [Luentojälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/2)

## Kertaus ja itsenäinen opiskelu

Kertaa tekoälyn ja koneoppimisen historia lukemalla läpi [tämä oppitunti](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/2-history-of-ML). Tutki tarkemmin jotakin tämän oppitunnin alussa olevan sketchnoten tai tämän oppitunnin elementtiä ymmärtääksesi sen kehitykseen vaikuttanutta kulttuurista kontekstia.

**Tehtävä**: [Pelijamit](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->