# Toistuvat neuroverkot

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/31)

Edellisissä osioissa olemme käyttäneet tekstin rikkaita semanttisia esityksiä ja upotusten päällä olevaa yksinkertaista lineaarista luokittelijaa. Tämä arkkitehtuuri kokoaa yhteen lauseen sanojen merkitykset, mutta ei ota huomioon sanojen **järjestystä** , koska upotusten päällä oleva kokoamisoperaatio poistaa tämän tiedon alkuperäisestä tekstistä. Koska nämä mallit eivät pysty mallintamaan sanojen järjestystä, niillä ei voi ratkaista monimutkaisempia tai monitulkintaisia tehtäviä, kuten tekstin luontia tai kysymyksiin vastaamista.

Tekstijonon merkityksen tavoittamiseksi meidän on käytettävä toista neuroverkkoarkkitehtuuria, jota kutsutaan **toistuvaksi neuroverkoksi**, eli RNN:ksi. RNN:ssä syötämme lauseen verkkoon yksi symboli kerrallaan, ja verkko tuottaa jonkin **tilan**, , jonka syötämme sitten verkkoon uudelleen seuraavan symbolin kanssa.

![RNN](../../../../../translated_images/fi/rnn.27f5c29c53d727b5.webp)

> Kuvan tekijä on kirjoittaja

Kun syötejono koostuu tokeneista X<sub>0</sub>,...,X<sub>n</sub>, RNN luo neuroverkkolohkojen jonon ja kouluttaa tätä jonoa päästä päähän takaisinsyötöllä. Kukin verkkolohko ottaa syötteeksi parin (X<sub>i</sub>,S<sub>i</sub>) ja tuottaa tulokseksi S<sub>i+1</sub> . Lopullinen tila S<sub>n</sub> tai (tulos Y<sub>n</sub>) syötetään lineaariseen luokittelijaan tuloksen tuottamiseksi. Kaikilla verkkolohkoilla on samat painot, ja ne koulutetaan päästä päähän yhdellä takaisinsyöttökierroksella.

Koska tilavektorit S<sub>0</sub>,...,S<sub>n</sub> kulkevat verkon läpi, se pystyy oppimaan sanojen välisiä ajallisia riippuvuuksia. Esimerkiksi kun sana *ei* esiintyy jossakin kohtaa jonoa, verkko voi oppia kumoamaan tilavektorin tiettyjä osia, jolloin syntyy negaatio.

> ✅ Koska kaikki yllä olevassa kuvassa näkyvien RNN-lohkojen painot ovat samat, saman verkon voi esittää yhtenä lohkona (oikealla) ja siihen kuuluvalla takaisinkytkentäsilmukalla, joka syöttää verkon tulostilan takaisin syötteeksi.

## RNN-solun rakenne

Katsotaan, miten yksinkertainen RNN-solu on järjestetty. Se ottaa syötteikseen edellisen tilan S<sub>i-1</sub> ja nykyisen symbolin X<sub>i</sub> ja tuottaa tulostilaksi S<sub>i</sub> (. Joskus tarvitsemme myös jonkin muun tulosteen Y<sub>i</sub>, kuten generatiivisten verkkojen tapauksessa.).

Yksinkertaisen RNN-solun sisällä on kaksi painomatriisia: toinen muuntaa syötesymbolin (— kutsutaan sitä nimellä W)— ja toinen muuntaa syötetilan (H). Tässä tapauksessa verkon tulos lasketaan seuraavasti: &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b), missä &sigma; on aktivointifunktio ja b on lisäsiirtymä.

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/fi/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> Kuvan tekijä on kirjoittaja

Monissa tapauksissa syötetokenit kulkevat upotuskerroksen läpi ennen RNN:ään syöttämistä ulottuvuuden pienentämiseksi. Tässä tapauksessa, jos syötevektorien ulottuvuus on *emb_size*, ja tilavektorin ulottuvuus on *hid_size* — W:n koko on *emb_size*&times;*hid_size*, ja H:n koko on *hid_size*&times;*hid_size*.

## Pitkän lyhyen aikavälin muisti (LSTM)

Yksi klassisten RNN-verkkojen suurimmista ongelmista on niin sanottu **häviävien gradienttien** ongelma. Koska RNN-verkot koulutetaan päästä päähän yhdellä takaisinsyöttökierroksella, virheen välittäminen verkon ensimmäisiin kerroksiin on vaikeaa, joten verkko ei pysty oppimaan kaukana toisistaan olevien tokenien välisiä suhteita. Yksi tapa välttää tämä ongelma on ottaa käyttöön **tilan eksplisiittinen hallinta** käyttämällä niin sanottuja **portteja**. Tällaisia tunnettuja arkkitehtuureja on kaksi: **pitkän lyhyen aikavälin muisti** (LSTM) ja **portitettu toistoyksikkö** (GRU).

![Kuvassa on esimerkki pitkän lyhyen aikavälin muistisolusta](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> Kuvan lähde puuttuu

LSTM-verkko on järjestetty RNN:n tapaan, mutta kerroksesta toiseen siirtyy kaksi tilaa: varsinainen tila C ja piilovektori H. Kussakin yksikössä piilovektori H<sub>i</sub> yhdistetään syötteeseen X<sub>i</sub>, ja ne ohjaavat porttien avulla sitä, mitä tilalle C tapahtuu **porttien**. Kukin portti on neuroverkko, jossa on sigmoid-aktivointi (ja jonka tulos on välillä [0,1]). Tulos voidaan ajatella bittikohtaiseksi maskiksi, kun se kerrotaan tilavektorilla. Portit ovat seuraavat (yllä olevan kuvan vasemmalta oikealle luettuina):

* Unohdusportti **Unohdusportti** ottaa piilovektorin ja määrittää, mitkä vektorin C osat unohdetaan ja mitkä päästetään läpi.
* Syöteportti **Syöteportti** ottaa tietoa syöte- ja piilovektoreista ja lisää sen tilaan.
* Tulosteportti **Tulosteportti** muuntaa tilan lineaarisen kerroksen kautta, jossa käytetään *tanh* -aktivointia, ja valitsee sitten osan sen komponenteista piilovektorin H avulla<sub>i</sub> uuden tilan C tuottamiseksi<sub>i+1</sub>.

Tilan C komponentteja voi ajatella lippuina, jotka voidaan asettaa päälle tai pois päältä. Kun esimerkiksi kohtaamme nimen *Alice* jonossa, voimme olettaa sen viittaavan naishahmoon ja asettaa tilaan lipun, joka ilmaisee lauseessa olevan feminiinisen substantiivin. Kun kohtaamme myöhemmin ilmauksia *ja Tom*, asetamme lipun, joka ilmaisee monikollisen substantiivin. Näin tilaa muokkaamalla voimme oletettavasti pitää kirjaa lauseenosien kieliopillisista ominaisuuksista.

> ✅ Erinomainen lähde LSTM:n sisäisen toiminnan ymmärtämiseen on tämä loistava artikkeli [LSTM-verkkojen toiminnan ymmärtäminen](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) Christopher Olahilta.

## Kaksisuuntaiset ja monikerroksiset RNN-verkot

Olemme käsitelleet toistuvia verkkoja, jotka toimivat yhteen suuntaan, jonon alusta loppuun. Tämä vaikuttaa luonnolliselta, koska se muistuttaa tapaamme lukea ja kuunnella puhetta. Monissa käytännön tilanteissa meillä on kuitenkin satunnainen pääsy syötejonoon, joten toistuvaa laskentaa voi olla järkevää tehdä molempiin suuntiin. Tällaisia verkkoja kutsutaan **kaksisuuntaisiksi** RNN-verkoiksi. Kaksisuuntaisessa verkossa tarvitaan kaksi piilotilavektoria, yksi kumpaakin suuntaa varten.

Toistuva verkko, joko yksi- tai kaksisuuntainen, tunnistaa jonosta tiettyjä malleja ja voi tallentaa ne tilavektoriin tai välittää ne tulosteeseen. Konvoluutioverkkojen tapaan voimme rakentaa ensimmäisen toistuvan kerroksen päälle toisen toistuvan kerroksen, joka tunnistaa korkeamman tason malleja ja rakentaa ensimmäisen kerroksen poimimien matalan tason mallien varaan. Näin päädymme käsitteeseen **monikerroksinen RNN** , joka koostuu kahdesta tai useammasta toistuvasta verkosta. Edellisen kerroksen tuloste syötetään seuraavalle kerrokselle.

![Kuvassa monikerroksinen pitkän lyhyen aikavälin muistiin perustuva RNN](../../../../../translated_images/fi/multi-layer-lstm.dd975e29bb2a59fe.webp)

*Kuva lähteestä [tästä erinomaisesta kirjoituksesta](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) jonka on kirjoittanut Fernando López*

## ✍️ Harjoituksia: upotukset

Jatka opiskelua seuraavissa muistikirjoissa:

* [RNN-verkot PyTorchilla](RNNPyTorch.ipynb)
* [RNN-verkot TensorFlow’lla](RNNTF.ipynb)

## Yhteenveto

Tässä osiossa näimme, että RNN-verkkoja voi käyttää jonojen luokitteluun, mutta ne pystyvät itse asiassa käsittelemään monia muitakin tehtäviä, kuten tekstin luontia, konekääntämistä ja muuta. Tarkastelemme näitä tehtäviä seuraavassa osiossa.

## 🚀 Haaste

Tutustu LSTM-verkkoja käsittelevään kirjallisuuteen ja pohdi niiden sovelluksia:

- [Ruudukkomuotoinen pitkän lyhyen aikavälin muisti](https://arxiv.org/pdf/1507.01526v1.pdf)
- [Näytä, kiinnitä huomiota ja kerro: neuroverkkoon perustuva kuvatekstin
luonti visuaalisen tarkkaavaisuuden avulla](https://arxiv.org/pdf/1502.03044v2.pdf)

## [Jälkikysely](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## Kertaus ja itsenäinen opiskelu

- [LSTM-verkkojen toiminnan ymmärtäminen](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) Christopher Olahilta.

## [Tehtävä: muistikirjat](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->