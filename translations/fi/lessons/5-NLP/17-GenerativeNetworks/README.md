# Generatiiviset verkot

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/33)

Recurrent Neural Networkit (RNN:t) ja niiden portitetut solumuunnelmat, kuten Long Short-Term Memory -solut (LSTM:t) ja Gated Recurrent Unit -yksiköt (GRU:t) tarjosivat mekanismin kielen mallintamiseen, sillä ne voivat oppia sanojen järjestyksen ja ennustaa sekvenssin seuraavan sanan. Näin voimme käyttää RNN:iä **generatiivisiin tehtäviin**, kuten tavallisen tekstin tuottamiseen, konekääntämiseen ja jopa kuvatekstien luomiseen.

> ✅ Mieti kaikkia niitä tilanteita, joissa olet hyötynyt generatiivisista tehtävistä, kuten tekstin täydentämisestä kirjoittaessasi. Tutki suosikkisovelluksiasi ja selvitä, hyödyntävätkö ne RNN:iä.

Edellisessä osiossa käsittelemässämme RNN-arkkitehtuurissa kukin RNN-yksikkö tuotti seuraavan piilotilan tulosteena. Voimme kuitenkin lisätä kuhunkin rekurrenttiin yksikköön myös toisen tulosteen, jolloin se voi tuottaa **sekvenssin** (jonka pituus vastaa alkuperäisen sekvenssin pituutta). Lisäksi voimme käyttää RNN-yksiköitä, jotka eivät ota syötettä jokaisessa vaiheessa, vaan saavat vain alkuperäisen tilavektorin ja tuottavat sitten tulostesekvenssin.

Tämä mahdollistaa erilaiset neuroverkkoarkkitehtuurit, jotka on esitetty alla olevassa kuvassa:

![Kuva, jossa esitetään yleisiä rekurrenttien neuroverkkojen rakenteita.](../../../../../translated_images/fi/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> Kuva blogikirjoituksesta [Recurrent Neural Networksin hämmästyttävä tehokkuus](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) kirjoittanut [Andrej Karpaty](http://karpathy.github.io/)

* **Yhdestä yhteen** on perinteinen neuroverkko, jolla on yksi syöte ja yksi tuloste
* **Yhdestä moneen** on generatiivinen arkkitehtuuri, joka ottaa yhden syötearvon ja tuottaa tulostearvojen sekvenssin. Jos esimerkiksi haluamme kouluttaa **kuvatekstin luontiin tarkoitetun** verkon, joka tuottaa kuvasta tekstimuotoisen kuvauksen, voimme antaa kuvan syötteeksi, käsitellä sen CNN:llä piilotilan saamiseksi ja antaa sitten rekurrentin ketjun tuottaa kuvatekstin sana kerrallaan
* **Monesta yhteen** vastaa edellisessä osiossa kuvaamiamme RNN-arkkitehtuureja, kuten tekstin luokittelua
* **Monesta moneen**, tai **sekvenssistä sekvenssiksi** vastaa esimerkiksi tehtäviä, kuten **konekääntäminen**, jossa ensimmäinen RNN kerää kaiken syötesekvenssin tiedon piilotilaan ja toinen RNN-ketju purkaa tämän tilan tulostesekvenssiksi.

Tässä osiossa keskitymme yksinkertaisiin generatiivisiin malleihin, joiden avulla voimme tuottaa tekstiä. Yksinkertaisuuden vuoksi käytämme merkkitason tokenisointia.

Koulutamme tämän RNN:n tuottamaan tekstiä vaihe vaiheelta. Otamme jokaisessa vaiheessa merkkisekvenssin, jonka pituus on `nchars`, ja pyydämme verkkoa tuottamaan kullekin syötemerkille seuraavan tulostemerkin:

![Kuva, jossa esitetään esimerkki RNN:llä tuotetusta sanasta ”HELLO”.](../../../../../translated_images/fi/rnn-generate.56c54afb52f9781d.webp)

Tekstiä tuotettaessa (päättelyvaiheessa), aloitamme jollakin **kehotteella**, joka syötetään RNN-soluille niiden välitilan muodostamiseksi. Tämän jälkeen tekstin tuottaminen alkaa tästä tilasta. Tuotamme yhden merkin kerrallaan ja syötämme tilan sekä tuotetun merkin seuraavalle RNN-solulle, joka tuottaa seuraavan merkin. Tätä jatketaan, kunnes merkkejä on tuotettu riittävästi.

<img src="../../../../../translated_images/fi/rnn-generate-inf.5168dc65e0370eea.webp" width="60%"/>

> Kuva tekijältä

## ✍️ Harjoituksia: generatiiviset verkot

Jatka oppimistasi seuraavissa muistikirjoissa:

* [Generatiiviset verkot PyTorchilla](GenerativePyTorch.ipynb)
* [Generatiiviset verkot TensorFlow’lla](GenerativeTF.ipynb)

## Pehmeä tekstin tuottaminen ja lämpötila

Kunkin RNN-solun tuloste on merkkien todennäköisyysjakauma. Jos valitsemme tuotetun tekstin seuraavaksi merkiksi aina todennäköisimmän merkin, teksti voi usein jäädä kiertämään samoja merkkijonoja yhä uudelleen, kuten tässä esimerkissä:

```
today of the second the company and a second the company ...
```

Jos kuitenkin tarkastelemme seuraavan merkin todennäköisyysjakaumaa, muutaman todennäköisimmän vaihtoehdon erot eivät välttämättä ole suuria. Yhden merkin todennäköisyys voi esimerkiksi olla 0,2 ja toisen 0,19. Kun etsitään sekvenssin seuraavaa merkkiä '*play*', seuraava merkki voi yhtä hyvin olla välilyönti tai **e** (kuten sanassa *player*).

Tästä voidaan päätellä, ettei todennäköisimmän merkin valitseminen ole aina ”reilua”, sillä toiseksi todennäköisin vaihtoehto voi silti johtaa mielekkääseen tekstiin. Parempi vaihtoehto on **arpoa** merkkejä verkon tulosteen antamasta todennäköisyysjakaumasta. Voimme käyttää myös parametria, **lämpötila**, joka tasoittaa todennäköisyysjakaumaa, jos haluamme lisätä satunnaisuutta, tai jyrkentää sitä, jos haluamme suosia todennäköisimpiä merkkejä.

Tutustu siihen, miten tämä pehmeä tekstin tuottaminen toteutetaan yllä linkitetyissä muistikirjoissa.

## Yhteenveto

Vaikka tekstin tuottaminen voi olla hyödyllistä itsessään, sen suurimmat hyödyt liittyvät mahdollisuuteen tuottaa RNN:ien avulla tekstiä alkuperäisestä piirrevektorista. Tekstin tuottamista käytetään esimerkiksi konekääntämisessä (sekvenssistä sekvenssiksi -mallissa, jossa tilavektoria *enkooderista* käytetään tuottamaan eli *dekoodaamaan* käännetty viesti), tai kuvan tekstimuotoisen kuvauksen luomisessa (jolloin piirrevektori saadaan CNN-piirteiden irrottajasta).

## 🚀 Haaste

Suorita Microsoft Learnin oppitunteja tästä aiheesta

* Tekstin tuottaminen [PyTorchilla](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/6-generative-networks/?WT.mc_id=academic-77998-cacaste)/[TensorFlow’lla](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/5-generative-networks/?WT.mc_id=academic-77998-cacaste)

## [Jälkikysely](https://ff-quizzes.netlify.app/en/ai/quiz/34)

## Kertaus ja itsenäinen opiskelu

Tässä on artikkeleita, joiden avulla voit syventää osaamistasi

* Tekstin tuottamisen eri menetelmiä Markovin ketjulla, LSTM:llä ja GPT-2:lla: [blogikirjoitus](https://towardsdatascience.com/text-generation-gpt-2-lstm-markov-chain-9ea371820e1e)
* Esimerkki tekstin tuottamisesta [Keras-dokumentaatiossa](https://keras.io/examples/generative/lstm_character_level_text_generation/)

## [Tehtävä](lab/README.md)

Olemme nähneet, miten tekstiä tuotetaan merkki kerrallaan. Laboratoriossa tutustut sanatasoiseen tekstin tuottamiseen.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->