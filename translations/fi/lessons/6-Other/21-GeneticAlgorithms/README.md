# Geneettiset algoritmit

## [Ennen luentoa tehtävä tietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/41)

**Geneettiset algoritmit** (GA) perustuvat **evolutiiviseen lähestymistapaan** tekoälyyn, jossa ehdokasratkaisujen joukko kehittyy etsiessään hyvää ratkaisua. Geneettiset algoritmit eivät takaa optimaalista tulosta. Menetelmän esitti vuonna 1975 [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

Geneettiset algoritmit perustuvat seuraaviin ajatuksiin:

* Ongelman kelvolliset ratkaisut voidaan esittää **geeneinä**
* **Risteytys** mahdollistaa kahden ratkaisun yhdistämisen uudeksi kelvolliseksi ratkaisuksi
* **Valintaa** käytetään optimaalisten ratkaisujen valitsemiseen jonkin **sovitusfunktion**
* **Mutaatioita** tehdään optimoinnin horjuttamiseksi ja paikallisesta minimistä pääsemiseksi

Jos haluat toteuttaa geneettisen algoritmin, tarvitset seuraavat asiat:

 * Ratkaisujemme koodaustavan löytäminen **geeneinä** g&in;&Gamma;
 * Geenien joukossa &Gamma; meidän on määriteltävä **sovitusfunktio** fit: &Gamma;&rightarrow;**R**. Funktion pienemmät arvot vastaavat parempia ratkaisuja.
 * Määritellään **risteytys** mekanismi kahden geenin yhdistämiseksi uuden kelvollisen ratkaisun saamiseksi crossover: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * Määritellään **mutaatio** mekanismi mutate: &Gamma;&rightarrow;&Gamma;.

Monissa tapauksissa risteytys ja mutaatio ovat melko yksinkertaisia algoritmeja, joilla geenejä muokataan numeerisina jonoina tai bittivektoreina.

Geneettisen algoritmin tarkka toteutus voi vaihdella tapauksesta toiseen, mutta yleinen rakenne on seuraava:

1. Valitse alkupopulaatio G&subset;&Gamma;
2. Valitse satunnaisesti yksi tässä vaiheessa suoritettavista operaatioista: risteytys tai mutaatio
3. **Risteytys**:
  * Valitse satunnaisesti kaksi geeniä g<sub>1</sub>, g<sub>2</sub> &in; G
  * Laske risteytys g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * Jos fit(g)<fit(g<sub>1</sub>) tai fit(g)<fit(g<sub>2</sub>) - korvaa vastaava geeni populaatiossa geenillä g.
4. **Mutaatio** - valitse satunnainen geeni g&in;G ja korvaa se funktion mutate tuloksella(g)
5. Toista vaiheesta 2, kunnes fit-arvo on riittävän pieni tai vaiheiden määräraja saavutetaan.

## Tyypillisiä tehtäviä

Geneettisillä algoritmeilla ratkaistaan tyypillisesti seuraavia tehtäviä:

1. Aikataulujen optimointi
1. Optimaalinen pakkaaminen
1. Optimaalinen leikkaaminen
1. Kattavan haun nopeuttaminen

## ✍️ Harjoitukset: Geneettiset algoritmit

Jatka opiskelua seuraavissa muistikirjoissa:

Siirry [tähän muistikirjaan](Genetic.ipynb) nähdäksesi kaksi esimerkkiä geneettisten algoritmien käytöstä:

1. Aarrejaon oikeudenmukaisuus
1. 8 kuningattaren ongelma

## Yhteenveto

Geneettisiä algoritmeja käytetään monien ongelmien, kuten logistiikka- ja hakuongelmien, ratkaisemiseen. Ala sai innoituksensa tutkimuksesta, jossa yhdistyivät psykologian ja tietojenkäsittelytieteen aiheet. 

## 🚀 Haaste

"Geneettiset algoritmit on helppo toteuttaa, mutta niiden toimintaa on vaikea ymmärtää." [lähde](https://wikipedia.org/wiki/Genetic_algorithm) Tutki, miten geneettistä algoritmia sovelletaan esimerkiksi Sudokun ratkaisemiseen, ja selitä sen toiminta luonnoksena tai vuokaaviona.

## [Luennon jälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## Kertaus ja itsenäinen opiskelu

Katso [tämä hieno video](https://www.youtube.com/watch?v=qv6UVOQ0F44) jossa kerrotaan, miten tietokone voidaan opettaa pelaamaan Super Mariota geneettisillä algoritmeilla koulutettujen neuroverkkojen avulla. Opimme lisää tietokoneen opettamisesta pelaamaan tällaisia pelejä [seuraavassa osiossa](../22-DeepRL/README.md).

## [Tehtävä: Diofantoksen yhtälö](Diophantine.ipynb)

Tavoitteesi on ratkaista niin sanottu **Diofantoksen yhtälö** – yhtälö, jonka juuret ovat kokonaislukuja. Tarkastellaan esimerkiksi yhtälöä a+2b+3c+4d=30. Sinun on löydettävä kokonaislukuratkaisut, jotka toteuttavat tämän yhtälön.

*Tämä tehtävä on saanut innoituksensa [tästä julkaisusta](https://habr.com/post/128704/).*

Vinkkejä:

1. Voit olettaa juurten olevan välillä [0;30]
1. Geeninä voit käyttää juurten arvojen luetteloa

Käytä [Diophantine.ipynb](Diophantine.ipynb) lähtökohtana.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->