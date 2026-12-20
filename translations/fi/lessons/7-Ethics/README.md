# Eettinen ja vastuullinen tekoäly

Olet melkein suorittanut tämän kurssin, ja toivon, että nyt näet selvästi, että tekoäly perustuu useisiin muodollisiin matemaattisiin menetelmiin, joiden avulla voimme löytää datasta yhteyksiä ja kouluttaa malleja jäljittelemään joitakin ihmisen käyttäytymisen piirteitä. Tällä hetkellä pidämme tekoälyä erittäin tehokkaana työkaluna, jolla voidaan poimia datasta malleja ja soveltaa niitä uusien ongelmien ratkaisemiseen.

## [Ennakkotietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/47/)

Tieteiskirjallisuudessa näemme kuitenkin usein tarinoita, joissa tekoäly uhkaa ihmiskuntaa. Tavallisesti tarinoissa kuvataan jonkinlaista tekoälyn kapinaa, jossa tekoäly päättää asettua ihmisiä vastaan. Tämä antaa ymmärtää, että tekoälyllä on jonkinlaisia tunteita tai että se voi tehdä kehittäjiensä ennakoimattomia päätöksiä.

Todelliset riskit ovat arkisempia. Monet tällä kurssilla käsitellyistä malleista oppivat tunnistamaan malleja numeerisen laskennan avulla, kun taas muut tekoälyjärjestelmät käyttävät symbolisia sääntöjä. Molemmat voivat aiheuttaa vahinkoa väärinkäytön tai virheiden ja suunnitteluratkaisujen vuoksi, vaikka kukaan ei tarkoittaisi aiheuttaa vahinkoa.

## Vastuullisen tekoälyn periaatteet

Tekoälyn tahattoman tai tarkoituksellisen väärinkäytön välttämiseksi Microsoft esittää tärkeät [Vastuullisen tekoälyn periaatteet](https://www.microsoft.com/ai/responsible-ai?WT.mc_id=academic-77998-cacaste). Periaatteita on kuusi:

* **Oikeudenmukaisuus**: Tekoälyjärjestelmien tulee kohdella kaikkia ihmisiä oikeudenmukaisesti. Aiempiin rekrytointipäätöksiin perustuvalla datalla koulutettu rekrytointimalli voi toistaa aiempaa syrjintää. Tarkista koulutusdata ja tulokset eri ihmisryhmien osalta ja ota mukaan ne ihmiset, joihin järjestelmä vaikuttaa. Pelkkä datan tasapainottaminen ei tee järjestelmästä oikeudenmukaista.
* **Luotettavuus ja turvallisuus**: Tekoälyjärjestelmien tulee toimia luotettavasti ja turvallisesti. Mallit tekevät virheitä, ja ne voivat käyttäytyä eri tavoin sellaisen datan kanssa, joka poikkeaa datasta, jolla niitä testattiin. Testaa mallia siinä ympäristössä, jossa sitä käytetään. Pohdi, miten se voi epäonnistua, ja lisää mahdollisiin haittoihin sopivat suojatoimet. Mallin antama pistemäärä ei aina vastaa todellista todennäköisyyttä: malli, joka sanoo olevansa ”90-prosenttisen varma”, voi olla oikeassa alle 90 prosentissa tapauksista.
* **Yksityisyys ja tietoturva**: Tekoälyjärjestelmien tulee olla turvallisia ja kunnioittaa yksityisyyttä. Malli voi painaa mieleensä osia koulutusdatastaan ja paljastaa niitä myöhemmin. Kerää vain tarvitsemasi arkaluonteiset tiedot, rajoita niiden käyttöoikeuksia ja arvioi riskejä järjestelmän koko elinkaaren ajan. Mallin kouluttaminen datalla ei tee kyseisestä datasta yksityistä.
* **Osallistavuus**: Tekoälyjärjestelmien tulee tarjota kaikille mahdollisuuksia ja osallistaa kaikki taustasta riippumatta. Ota järjestelmän suunnitteluun ja testaukseen mukaan ihmisiä, joilla on erilaisia tarpeita ja taustoja, myös vammaisia ihmisiä. Tarkista, että järjestelmä on helppokäyttöinen ja toimii hyvin sellaisten ryhmien kohdalla, joita datassa esiintyy harvoin.
* **Läpinäkyvyys**: Tekoälyjärjestelmien tulee olla ymmärrettäviä. Kerro ihmisille, milloin tekoälyä käytetään, mihin tarkoitukseen ja mitkä ovat sen rajoitukset. Tulkittava malli on sellainen, jonka päätökset ihmiset pystyvät selittämään. Se on hyödyllistä, mutta ei yksin osoita, että järjestelmä olisi turvallinen tai oikeudenmukainen.
* **Vastuullisuus**: Ihmisten tulee kantaa vastuu tekoälyjärjestelmistä. Määritä, ketkä ihmiset ja organisaatiot vastaavat päätöksistä, valvonnasta ja ongelmien korjaamisesta. Ihmisen valvonta toimii vain, jos näillä ihmisillä on valtuudet kyseenalaistaa tai korjata tulos. Pelkkä ihmisen lisääminen työnkulkuun ei riitä.

## Vastuullisen tekoälyn työkalut

Microsoft on kehittänyt [Responsible AI Toolbox](https://github.com/microsoft/responsible-ai-toolbox) , joka sisältää joukon työkaluja:

* Tulkittavuuden hallintapaneeli (InterpretML)
* Oikeudenmukaisuuden hallintapaneeli (FairLearn)
* Virheanalyysin hallintapaneeli
* Vastuullisen tekoälyn hallintapaneeli, joka sisältää

   - EconML – kausaalianalyysin työkalu, joka keskittyy mitä jos -kysymyksiin
   - DiCE – kontrafaktuaalisen analyysin työkalu, jonka avulla näet, mitä ominaisuuksia on muutettava, jotta mallin päätös muuttuu

Lisätietoja tekoälyn etiikasta saat tutustumalla [tähän oppituntiin](https://github.com/microsoft/ML-For-Beginners/tree/main/1-Introduction/3-fairness?WT.mc_id=academic-77998-cacaste) koneoppimisen opetussuunnitelmassa, johon sisältyy tehtäviä.

## Kertaus ja itsenäinen opiskelu

Suorita tämä [Learn-moduuli](https://learn.microsoft.com/en-us/training/modules/embrace-responsible-ai-principles-practices/?WT.mc_id=academic-77998-cacaste) oppia lisää vastuullisesta tekoälystä.

## [Lopputietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/48/)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->