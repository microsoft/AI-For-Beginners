# Huomiointimekanismit ja Transformer-mallit

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/35)

Yksi NLP-alan tärkeimmistä ongelmista on **konekääntäminen**, olennainen tehtävä, joka on esimerkiksi Google Kääntäjän kaltaisten työkalujen taustalla. Tässä osiossa keskitymme konekääntämiseen tai yleisemmin mihin tahansa *sekvenssistä sekvenssiin* tehtävään (jota kutsutaan myös **lauseen transduktioksi**).

RNN-verkoissa sekvenssistä sekvenssiin -malli toteutetaan kahdella rekurrentilla verkolla. Toinen verkko, **enkooderi**, tiivistää syötesekvenssin piilotilaksi, kun taas toinen verkko, **dekooderi**, purkaa tämän piilotilan käännetyksi tulokseksi. Tähän lähestymistapaan liittyy muutamia ongelmia:

* Enkooderiverkon viimeisen tilan on vaikea muistaa lauseen alkua, mikä heikentää mallin laatua pitkien lauseiden kohdalla
* Kaikki sekvenssin sanat vaikuttavat tulokseen yhtä paljon. Todellisuudessa tietyt syötesekvenssin sanat vaikuttavat kuitenkin usein toisia enemmän sekventiaalisiin tuloksiin.

**Huomiointimekanismit** mahdollistavat sen, että RNN:n kukin syötevektori saa oman painonsa kunkin tulosennusteen kontekstissa. Tämä toteutetaan luomalla oikopolkuja syöte-RNN:n ja tulos-RNN:n välitilojen välille. Näin tulossymbolia y tuotettaessa<sub>t</sub>otamme huomioon kaikki syötteen piilotilat h<sub>i</sub>eri painokertoimilla &alpha;<sub>t,i</sub>.

![Kuva enkooderi-/dekooderimallista, jossa on additiivinen huomiointikerros](../../../../../translated_images/fi/encoder-decoder-attention.7a726296894fb567.webp)

> Enkooderi-dekooderimalli, jossa on additiivinen huomiointimekanismi, teoksessa [Bahdanau ym., 2015](https://arxiv.org/pdf/1409.0473.pdf), lainattu [tästä blogikirjoituksesta](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

Huomiointimatriisi {&alpha;<sub>i,j</sub>} kuvaisi sitä, kuinka paljon tietyt syötesanat vaikuttavat tietyn sanan tuottamiseen tulosssekvenssissä. Alla on esimerkki tällaisesta matriisista:

![Kuva esimerkkikohdistuksesta, jonka RNNsearch-50 löysi; lähde: Bahdanau – arviz.org](../../../../../translated_images/fi/bahdanau-fig3.09ba2d37f202a6af.webp)

> Kuva lähteestä [Bahdanau ym., 2015](https://arxiv.org/pdf/1409.0473.pdf) (kuva 3)

Huomiointimekanismit ovat merkittävässä roolissa NLP:n nykyisessä ja lähes nykyisessä huipputasossa. Huomioinnin lisääminen kasvattaa kuitenkin huomattavasti mallin parametrien määrää, mikä johti RNN-verkkojen skaalautuvuusongelmiin. RNN-verkkojen skaalaamisen keskeinen rajoite on mallien rekurrentti luonne, joka vaikeuttaa koulutuksen eräajoa ja rinnakkaistamista. RNN-verkossa sekvenssin jokainen alkio on käsiteltävä järjestyksessä, joten käsittelyä ei voi helposti rinnakkaistaa.

![Enkooderi lukee kiinalaisia merkkejä, kun taas dekooderi tuottaa englanninkielisen ilmauksen "Knowledge is power".](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> Kuva lähteestä [Googlen blogi](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

Huomiointimekanismien käyttöönotto yhdessä tämän rajoitteen kanssa johti nykyisin tuntemiemme ja käyttämiemme Transformer-mallien kehittämiseen, BERTistä (2018) suurten kielimallien GPT-perheeseen.

## Transformer-mallit

Yksi Transformereiden keskeisistä ajatuksista on välttää RNN-verkkojen sekventiaalinen luonne ja luoda malli, jonka koulutus voidaan rinnakkaistaa. Tämä toteutetaan kahdella tavalla:

* paikkakoodaus
* käyttämällä itsehuomiointimekanismia kuvioiden tunnistamiseen RNN-verkkojen sijaan (tai CNN-verkkojen) (siksi Transformerit esittelevän artikkelin nimi on *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### Paikkakoodaus/upotus

Paikkakoodauksen idea on seuraava. 
1. RNN-verkkoja käytettäessä tokenien suhteellinen sijainti esitetään askelten määrällä, joten sitä ei tarvitse esittää erikseen. 
2. Kun siirrymme käyttämään huomiointia, meidän on kuitenkin tiedettävä tokenien suhteelliset sijainnit sekvenssissä. 
3. Paikkakoodaus muodostetaan lisäämällä tokenisekvenssiin toinen sekvenssi, joka sisältää tokenien sijainnit sekvenssissä (eli lukujonon 0, 1, 2, ...; alla olevassa kuvassa laskenta alkaa luvusta 1, mutta tapa toimii samalla tavalla).
4. Tämän jälkeen yhdistämme tokenin sijainnin tokenin upotusvektoriin. Muuntaaksemme sijainnin (kokonaisluvun) vektoriksi voimme käyttää erilaisia lähestymistapoja:

* Opittava upotus, joka muistuttaa tokenin upotusta. Tässä käytämme tätä lähestymistapaa. Käytämme upotuskerroksia sekä tokeneille että niiden sijainneille, jolloin saadaan samankokoiset upotusvektorit, jotka sitten lasketaan yhteen.
* Kiinteä paikkakoodausfunktio, kuten alkuperäisessä artikkelissa ehdotetaan.

<img src="../../../../../translated_images/fi/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> Kuva: kirjoittaja

Paikkaupottamisen tuloksena saamme upotuksen, joka sisältää sekä alkuperäisen tokenin että sen sijainnin sekvenssissä.

### Monipäinen itsehuomiointi

Seuraavaksi meidän on tunnistettava sekvenssin kuvioita. Tätä varten Transformerit käyttävät **itsehuomiointi** mekanismia, joka on käytännössä huomiointia, jota sovelletaan samaan sekvenssiin sekä syötteenä että tuloksena. Itsehuomioinnin avulla voimme ottaa huomioon **kontekstin** lauseessa ja havaita, mitkä sanat liittyvät toisiinsa. Sen avulla voimme esimerkiksi nähdä, mihin sanoihin koreferenssit viittaavat, kuten sana *se*, ja ottaa huomioon myös kontekstin:

![Lauseessa "Eläin ei ylittänyt katua, koska se oli liian väsynyt" sanan "se" huomio kohdistuu vahvimmin sanaan "eläin". Kun "väsynyt" vaihtuu sanaksi "leveä", huomio kohdistuu vahvimmin sanaan "katu".](../../../../../translated_images/fi/CoreferenceResolution.861924d6d384a7d6.webp)

> Kuva lähteestä [Google Blog](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

Transformereissa käytämme **monipäistä huomiointia** jotta verkko pystyy tunnistamaan useita erilaisia riippuvuuksia, kuten pitkän ja lyhyen aikavälin sanasuhteita, koreferensseja ja muita yhteyksiä.

[TensorFlow-muistikirja](TransformersTF.ipynb) sisältää lisätietoja Transformer-kerrosten toteutuksesta.

### Enkooderi-dekooderi-huomiointi

Transformereissa huomiointia käytetään kahdessa kohdassa:

* syötetextin kuvioiden tunnistamiseen itsehuomioinnin avulla
* sekvenssin kääntämiseen – kyseessä on enkooderin ja dekooderin välinen huomiointikerros.

Enkooderi-dekooderi-huomiointi muistuttaa hyvin paljon RNN-verkoissa käytettävää huomiointimekanismia, joka kuvattiin tämän osion alussa. Tämä animoitu kaavio havainnollistaa enkooderi-dekooderi-huomioinnin toimintaa.

![Animoitu GIF-kuva, joka näyttää, miten arvioinnit tehdään Transformer-malleissa.](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

Koska kukin syötepaikka yhdistetään itsenäisesti kuhunkin tulospaikkaan, Transformerit voidaan rinnakkaistaa paremmin kuin RNN-verkot. Tämä mahdollistaa paljon suuremmat ja ilmaisuvoimaisemmat kielimallit. Kutakin huomiointipäätä voidaan käyttää oppimaan erilaisia sanasuhteita, mikä parantaa jatkokäsittelyn NLP-tehtäviä.

## BERT

**BERT** (Bidirectional Encoder Representations from Transformers) on erittäin suuri, 12-kerroksinen monikerroksinen Transformer-verkko, jossa on *BERT-base-mallissa*, ja 24 kerrosta *BERT-large-mallissa*. Malli esikoulutetaan ensin suurella tekstiaineistolla (Wikipedialla ja kirjoilla) käyttäen ohjaamatonta koulutusta (ennustamalla lauseen peitettyjä sanoja). Esikoulutuksen aikana malli omaksuu huomattavan määrän kielitietoa, jota voidaan sen jälkeen hyödyntää muiden aineistojen kanssa hienosäädön avulla. Tätä prosessia kutsutaan **siirto-oppimiseksi**.

![BERT saa syötteeksi lauseen, jossa yksi sana on peitetty, ja ennustaa sanan peitetyn kohdan tuloksen perusteella.](../../../../../translated_images/fi/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> Kuva [lähde](http://jalammar.github.io/illustrated-bert/)

## ✍️ Harjoitukset: Transformer-mallit

Jatka opiskelua seuraavissa muistikirjoissa:

* [Transformer-mallit PyTorchissa](TransformersPyTorch.ipynb)
* [Transformer-mallit TensorFlow'ssa](TransformersTF.ipynb)

## Yhteenveto

Tässä oppitunnissa tutustuit Transformereihin ja huomiointimekanismeihin, jotka ovat olennaisia työkaluja NLP:n työkalupakissa. Transformer-arkkitehtuureista on monia muunnelmia, kuten BERT, DistilBERT, BigBird ja GPT, joita voidaan hienosäätää. Paketti [HuggingFace](https://github.com/huggingface/) tarjoaa arkiston monien näiden arkkitehtuurien kouluttamiseen PyTorchilla. Transformers v5 ei enää tue TensorFlow'ta, joten [TensorFlow-muistikirjassa](TransformersTF.ipynb) toteutetaan Kerasilla Transformer-lohko eikä siinä käytetä Hugging Face -malleja.

## 🚀 Haaste

## [Jälkikysely](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## Kertaus ja itsenäinen opiskelu

* [Blogikirjoitus](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/), jossa selitetään klassinen artikkeli [Attention is all you need](https://arxiv.org/abs/1706.03762) Transformereista.
* [Blogikirjoitusten sarja](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) Transformereista, jonka arkkitehtuuri selitetään yksityiskohtaisesti.

## [Tehtävä](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->