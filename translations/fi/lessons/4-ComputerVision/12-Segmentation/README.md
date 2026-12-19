# Segmentointi

Olemme aiemmin tutustuneet objektien tunnistukseen, jonka avulla voimme paikantaa kuvassa olevia objekteja ennustamalla niiden *rajalaatikot*. Joissakin tehtävissä emme kuitenkaan tarvitse pelkästään rajalaatikoita, vaan myös tarkempaa objektien paikannusta. Tätä tehtävää kutsutaan  **segmentoinniksi**.

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/23)

Segmentointia voidaan pitää **pikselien luokitteluna**, kun taas **jokaiselle** kuvan pikselille on ennustettava sen luokka (*taustan* ollessa yksi luokista). Segmentointialgoritmeja on kaksi päätyyppiä:

* **Semanttinen segmentointi** kertoo vain pikselin luokan eikä erottele saman luokan eri objekteja toisistaan
* **Instanssisegmentointi** jakaa luokat eri instansseihin.

Esimerkiksi instanssisegmentoinnissa nämä lampaat ovat eri objekteja, mutta semanttisessa segmentoinnissa kaikki lampaat esitetään yhtenä luokkana.

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/fi/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> Kuva lähteestä [tämä blogikirjoitus](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

Segmentointiin on erilaisia neuroverkkoarkkitehtuureja, mutta niissä kaikissa on sama rakenne. Tavallaan se muistuttaa aiemmin käsittelemääsi autoenkooderia, mutta alkuperäisen kuvan purkamisen sijaan tavoitteenamme on purkaa **maski**. Segmentointiverkossa on siis seuraavat osat:

* **Kooderi** poimii piirteitä syötekuvasta
* **Dekooderi** muuntaa nämä piirteet **maskikuvaksi**, jonka koko on sama ja kanavien määrä vastaa luokkien määrää.

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/fi/segm.92442f2cb42ff4fa.webp" width="80%">

> Kuva lähteestä [tämä julkaisu](https://arxiv.org/pdf/2001.05566.pdf)

Erityisesti on syytä mainita segmentoinnissa käytettävä häviöfunktio. Tavallisia autoenkoodereita käytettäessä meidän on mitattava kahden kuvan samankaltaisuutta, ja voimme käyttää siihen keskineliövirhettä (MSE) . Segmentoinnissa kohdemaskikuvan kukin pikseli esittää luokan numeroa (joka on one-hot-koodattu kolmannella ulottuvuudella), joten meidän on käytettävä luokitteluun tarkoitettuja häviöfunktioita – ristientropiahäviötä, joka lasketaan kaikkien pikselien keskiarvona. Jos maski on binäärinen, käytetään **binääristä ristientropiahäviötä** (BCE) .

> ✅ One-hot-koodaus on tapa koodata luokan tunniste vektoriksi, jonka pituus vastaa luokkien määrää. Tutustu [tähän artikkeliin](https://datagy.io/sklearn-one-hot-encode/) tekniikasta.

## Segmentointi lääketieteellisessä kuvantamisessa

Tässä oppitunnissa näemme segmentoinnin käytännössä kouluttamalla verkon tunnistamaan ihmisen luomet (joita kutsutaan myös neevuksiksi) lääketieteellisistä kuvista. Kuvat ovat peräisin PH²-dermoskooppisten kuvien tietokannasta, jota kuvataan julkaisussa [Mendonçan ja kollegoiden vuonna 2013 julkaisema artikkeli](https://doi.org/10.1109/EMBC.2013.6610779). Aiempi arkistolinkki ei ole käytettävissä, eikä ajantasaista, luvallista latausosoitetta tai sen ehtoja ole varmennettu. Tutustu kummankin muistikirjan aineiston käyttöönottoa koskevaan huomautukseen ennen jatkamista. Aineisto sisältää 200 kuvaa kolmesta luokasta: tavallinen neevus, epätyypillinen neevus ja melanooma. Kaikissa kuvissa on myös vastaava **maski** , joka rajaa neevuksen.

> ✅ Tämä tekniikka soveltuu erityisen hyvin tämäntyyppiseen lääketieteelliseen kuvantamiseen, mutta millaisia muita tosielämän sovelluksia keksit?

<img alt="navi" src="../../../../../translated_images/fi/navi.2f20b727910110ea.webp"/>

> Kuva PH<sup>2</sup> -tietokannasta

Koulutamme mallin segmentoimaan minkä tahansa neevuksen taustastaan.

## ✍️ Harjoitukset: semanttinen segmentointi

Avaa alla olevat muistikirjat, niin opit lisää erilaisista semanttisen segmentoinnin arkkitehtuureista, pääset harjoittelemaan niiden käyttöä ja näet ne käytännössä.

* [Semanttinen segmentointi Pytorchilla](SemanticSegmentationPytorch.ipynb)
* [Semanttinen segmentointi TensorFlowlla](SemanticSegmentationTF.ipynb)

## [Jälkikysely](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## Yhteenveto

Segmentointi on erittäin tehokas kuvien luokittelutekniikka, joka ulottuu rajalaatikoita pidemmälle pikselitason luokitteluun. Sitä käytetään muun muassa lääketieteellisessä kuvantamisessa.

## 🚀 Haaste

Ihmisen kehon segmentointi on vain yksi tavallisista tehtävistä, joita voimme tehdä ihmisiä esittävillä kuvilla. Muita tärkeitä tehtäviä ovat **luurangon tunnistus** ja **asennon tunnistus**. Kokeile [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) -kirjastoa nähdäksesi, miten asennon tunnistusta voidaan hyödyntää.

## Kertaus ja itsenäinen opiskelu

Tämä [Wikipedia-artikkeli](https://wikipedia.org/wiki/Image_segmentation) tarjoaa hyvän yleiskatsauksen tämän tekniikan erilaisiin sovelluksiin. Tutustu itsenäisesti tämän tutkimusalan alalajeihin: instanssisegmentointiin ja panoptiseen segmentointiin.

## [Tehtävä](lab/README.md)

Kokeile tässä harjoitustyössä **ihmiskehon segmentointia** käyttäen aineistoa [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) Kagglesta.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->