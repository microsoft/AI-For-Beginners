# Kielimallinnus

Semanttiset upotukset, kuten Word2Vec ja GloVe, ovat itse asiassa ensimmäinen askel kohti **kielimallinnusta** – mallien luomista, jotka jotenkin *ymmärtävät* (tai *kuvaavat*) kielen luonnetta.

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/29)

Kielimallinnuksen keskeinen idea on kouluttaa malleja merkitsemättömillä aineistoilla ohjaamattomasti. Tämä on tärkeää, koska merkitsemätöntä tekstiä on saatavilla valtavia määriä, kun taas merkityn tekstin määrä on aina rajallinen sen mukaan, kuinka paljon aikaa voimme käyttää merkitsemiseen. Useimmiten voimme rakentaa kielimalleja, jotka osaavat **ennustaa puuttuvia sanoja** tekstistä, sillä satunnaisen sanan peittäminen tekstistä ja sen käyttäminen harjoitusnäytteenä on helppoa.

## Upotusten kouluttaminen

Aiemmissa esimerkeissämme käytimme valmiiksi koulutettuja semanttisia upotuksia, mutta on kiinnostavaa nähdä, miten tällaisia upotuksia voidaan kouluttaa. Tähän voidaan käyttää useita eri menetelmiä:

* **N-grammi** kielimallinnus, jossa ennustamme tokenin tarkastelemalla N edellistä tokenia (N-grammi)
* **Jatkuva sanapussi (Continuous Bag-of-Words)** (CBoW), jossa ennustamme keskimmäisen tokenin $W_0$ tokenjonossa $W_{-N}$, ..., $W_N$.
* **Skip-gram**, jossa ennustamme joukon viereisiä tokeneita {$W_{-N},\dots, W_{-1}, W_1,\dots, W_N$} keskimmäisestä tokenista $W_0$.

![kuva artikkelista, jossa käsitellään sanojen muuntamista vektoreiksi](../../../../../translated_images/fi/example-algorithms-for-converting-words-to-vectors.fbe9207a726922f6.webp)

> Kuva lähteestä [tästä artikkelista](https://arxiv.org/pdf/1301.3781.pdf)

## ✍️ Esimerkkimuistikirjat: CBoW-mallin kouluttaminen

Jatka oppimista seuraavissa muistikirjoissa:

* [CBoW Word2Vecin kouluttaminen TensorFlow'lla](CBoW-TF.ipynb)
* [CBoW Word2Vecin kouluttaminen PyTorchilla](CBoW-PyTorch.ipynb)

## Word2Vecin ja FastTextin kouluttaminen Gensimillä

Kun olet kirjoittanut koulutussilmukan itse, kokeile kirjastoa, joka hoitaa silmukan puolestasi. [Word2Vecin ja FastTextin kouluttaminen Gensimillä](Embeddings-Gensim.ipynb), jonka alun perin toimitti @pravin-python, kouluttaa CBoW-, skip-gram- ja FastText-upotuksia AG News -aineistolla. Siinä tutkitaan samankaltaisia sanoja, visualisoidaan vektoreita, tallennetaan ja ladataan ne uudelleen sekä verrataan jäädytettyjä ja hienosäädettyjä upotuksia uutisluokittimessa.

Käytä Python 3.11:tä tai 3.12:ta Gensim 4.4.0:n kanssa. Asenna tämän muistikirjan [riippuvuudet](../../../../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) erilliseen ympäristöön; tiedosto pitää NumPyn 1.26.4:n ja SciPyn 1.17.1:n yhdessä. Täydelliset suoritukset CPU:lla Linux Dockerissa kestivät 2026-12-12 143 sekuntia Python 3.11.18:lla ja 151 sekuntia Python 3.12.16:lla, kun käytössä oli neljän CPU:n rajoitus sekä oletusarvoiset data- ja koulutusasetukset. Nämä ovat mittaustuloksia, eivät aikarajoja; muilla koneilla suoritus voi kestää kauemmin. Muistikirjassa kerrotaan, miten se käsittelee artikkeleita, joissa ei ole tunnettuja sanoja.

## Yhteenveto

Edellisessä oppitunnissa näimme, että sanojen upotukset toimivat kuin taikuus! Nyt tiedämme, ettei sanaupotusten kouluttaminen ole kovin monimutkaista, ja voimme tarvittaessa kouluttaa omia sanaupotuksia tietyn alan teksteille. 

## [Oppitunnin jälkeinen kysely](https://ff-quizzes.netlify.app/en/ai/quiz/30)

## Kertaus ja itsenäinen opiskelu

* [Virallinen PyTorch-opas kielimallinnukseen](https://pytorch.org/tutorials/beginner/nlp/word_embeddings_tutorial.html).
* [Virallinen TensorFlow-opas Word2Vec-mallin kouluttamiseen](https://www.TensorFlow.org/tutorials/text/word2vec).
* Katso [Gensimin Word2Vec-dokumentaatio](https://radimrehurek.com/gensim/models/word2vec.html) kirjaston koulutusparametreista.

## 🚀 [Tehtävä: Skip-Gram-mallin kouluttaminen](lab/README.md)

Harjoitustyössä haastamme sinut muokkaamaan tämän oppitunnin koodia niin, että koulutat CBoW-mallin sijaan skip-gram-mallin. [Lue lisätiedot](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->