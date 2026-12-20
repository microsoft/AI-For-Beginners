# Upotukset

## [Ennakkotentti](https://ff-quizzes.netlify.app/en/ai/quiz/27)

Luokittimia koulutettaessa BoW- tai TF/IDF-pohjaisten luokittimien koulutuksessa käsittelimme suurulotteisia pussisanavektoreita, joiden pituus oli `vocab_size`, ja muunsimme matalaulotteiset sijaintiesitysvektorit eksplisiittisesti harvoiksi one-hot-esityksiksi. Tämä one-hot-esitys ei kuitenkaan ole muistitehokas. Lisäksi jokaista sanaa käsitellään muista riippumattomana, eli one-hot-koodatut vektorit eivät ilmaise sanojen välistä semanttista samankaltaisuutta.

Upotuksen **upotuksen** ideana on esittää sanat pienempiulotteisilla tiheillä vektoreilla, jotka heijastavat jollakin tavalla sanan semanttista merkitystä. Keskustelemme myöhemmin siitä, miten mielekkäitä upotuksia voidaan luoda, mutta ajatellaan toistaiseksi upotuksia keinona pienentää sanavektorin ulottuvuutta.

Upotuskerros ottaisi siis syötteekseen sanan ja tuottaisi tulosvektorin, jonka ulottuvuus on määritetty `embedding_size`. Siinä mielessä se muistuttaa hyvin paljon `Linear` -kerrosta, mutta one-hot-koodatun vektorin sijaan se voi ottaa syötteeksi sanan numeron, jolloin meidän ei tarvitse luoda suuria one-hot-koodattuja vektoreita.

Kun käytämme upotuskerrosta luokitinverkon ensimmäisenä kerroksena, voimme siirtyä pussisanamallista **upotuspussi** malliin, jossa muunnamme ensin tekstimme jokaisen sanan sitä vastaavaksi upotukseksi ja laskemme sitten kaikista upotuksista jonkin koosteunktion, kuten `sum`, `average` tai `max`.  

![Kuva, jossa esitetään upotusluokitin viidelle sekvenssin sanalle.](../../../../../translated_images/fi/embedding-classifier-example.b77f021a7ee67eee.webp)

> Kuva tekijältä

## ✍️ Harjoituksia: upotukset

Jatka oppimista seuraavissa muistikirjoissa:
* [Upotukset PyTorchilla](EmbeddingsPyTorch.ipynb)
* [Upotukset TensorFlow’lla](EmbeddingsTF.ipynb)

## Semanttiset upotukset: Word2Vec

Upotuskerros oppi kuvaamaan sanat vektoreina, mutta tällä esityksellä ei välttämättä ollut kovinkaan paljon semanttista merkitystä. Olisi hyödyllistä oppia vektoriesitys, jossa samankaltaiset sanat tai synonyymit vastaavat toisiaan lähellä olevia vektoreita jonkin vektoreiden välisen etäisyyden mukaan (esim. euklidinen etäisyys).

Tätä varten meidän on esikoulutettava upotusmallimme suurella tekstikokoelmalla tietyllä tavalla. Eräs semanttisten upotusten koulutustapa tunnetaan nimellä [Word2Vec](https://en.wikipedia.org/wiki/Word2vec). Se perustuu kahteen pääarkkitehtuuriin, joita käytetään sanojen hajautetun esityksen tuottamiseen:

 - **Jatkuva pussisanamalli** (CBoW) — tässä arkkitehtuurissa malli koulutetaan ennustamaan sana ympäröivän kontekstin perusteella. Kun n-grammi on $(W_{-2},W_{-1},W_0,W_1,W_2)$, mallin tavoitteena on ennustaa $W_0$ vektorin $(W_{-2},W_{-1},W_1,W_2)$.
 - **Skip-gram** kääntää CBoW-tehtävän päinvastaiseksi: siinä käytetään nykyistä sanaa ympäröivässä kontekstissa olevien sanojen ennustamiseen.

CBoW on nopeampi, kun taas skip-gram on hitaampi mutta esittää harvinaiset sanat paremmin.

![Kuva, jossa näytetään, miten CBoW- ja Skip-Gram-algoritmit muuntavat sanat vektoreiksi.](../../../../../translated_images/fi/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Kuva lähteestä [tämä artikkeli](https://arxiv.org/pdf/1301.3781.pdf)

Word2Vec-esikoulutettuja upotuksia (sekä muita samankaltaisia malleja, kuten GloVeä,) voidaan käyttää myös neuroverkkojen upotuskerroksen sijasta. Meidän on kuitenkin huomioitava sanastot, sillä Word2Vec-mallin esikoulutuksessa käytetty sanasto/GloVen sanasto poikkeaa todennäköisesti tekstikorpuksemme sanastosta. Katso yllä olevista muistikirjoista, miten tämä ongelma voidaan ratkaista.

## Kontekstuaaliset upotukset

Yksi perinteisten esikoulutettujen upotusesitysten, kuten Word2Vecin, keskeinen rajoitus on sanojen merkitysten erottelun ongelma. Esikoulutetut upotukset voivat kuvata joitakin sanojen kontekstuaalisia merkityksiä, mutta sanan kaikki mahdolliset merkitykset koodataan samaan upotukseen. Tämä voi aiheuttaa ongelmia jatkomalleissa, sillä monilla sanoilla, kuten sanalla ”play”, on eri merkityksiä käyttöyhteydestä riippuen.

Esimerkiksi sanalla ”play” on näissä kahdessa virkkeessä aivan eri merkitys:

- Kävin katsomassa **näytelmän** teatterissa.
- John haluaa **leikkiä** ystäviensä kanssa.

Yllä esitetyt esikoulutetut upotukset esittävät sanan ”play” molemmat merkitykset samalla upotuksella. Tämän rajoituksen ylittämiseksi meidän on luotava upotukset **kielimallin**, avulla. Malli koulutetaan suurella tekstikorpuksella, ja se *osaa* yhdistää sanoja eri tavoin erilaisissa konteksteissa. Kontekstuaaliset upotukset eivät kuulu tämän opetusohjelman aihepiiriin, mutta palaamme niihin myöhemmin kurssin aikana, kun käsittelemme kielimalleja.

## Yhteenveto

Tässä oppitunnissa opit luomaan ja käyttämään upotuskerroksia TensorFlow’ssa ja PyTorchissa, jotta sanojen semanttiset merkitykset tulevat paremmin esiin.

## 🚀 Haaste

Word2Veciä on käytetty joihinkin kiinnostaviin sovelluksiin, kuten laulun sanoitusten ja runojen luomiseen. Tutustu [tähän artikkeliin](https://www.politetype.com/blog/word2vec-color-poems) jossa käydään läpi, miten kirjoittaja käytti Word2Veciä runojen luomiseen. Katso myös [tämä Dan Shiffmannin video](https://www.youtube.com/watch?v=LSS_bos_TPI&ab_channel=TheCodingTrain) ja tutustu samalla tämän tekniikan toisenlaiseen selitykseen. Kokeile sitten soveltaa näitä tekniikoita omaan tekstikorpukseesi, jonka voit hankkia vaikkapa Kagglesta.

## Valinnainen lisätehtävä: Upotusten vertailu omalla tietokoneella

Jos haluat verrata nykyaikaista upotusmallia tavalliseen pussisanamalliin, kokeile valinnaista [Upotusten vertailu paikallisella mallilla](../../X-Extras/X4-Embeddings/README.md) -harjoitusta. Se käyttää pientä Foundry Local -mallia omalla tietokoneellasi, eikä siihen tarvita tiliä tai avainta. Se lataa noin 495 Mt vain, jos annat siihen luvan. Mikään muu kurssilla ei riipu tästä harjoituksesta.

## [Lopputentti](https://ff-quizzes.netlify.app/en/ai/quiz/28)

## Kertaus ja itsenäinen opiskelu

Lue tämä Word2Vec-artikkeli: [Sanarepresentaatioiden tehokas estimointi vektoriavaruudessa](https://arxiv.org/pdf/1301.3781.pdf)

## [Tehtävä: muistikirjat](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->