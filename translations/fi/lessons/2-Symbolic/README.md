# Tiedon esittäminen ja asiantuntijajärjestelmät

![Symbolisen tekoälyn sisältöä käsittelevän yhteenvedon](../../../../translated_images/fi/ai-symbolic.715a30cb610411a6.webp)

> Sketchnoten tekijä [Tomomi Imura](https://twitter.com/girlie_mac)

Tekoälyn tavoitteena on tiedon etsiminen, jotta maailmaa voitaisiin ymmärtää ihmisten tavoin. Mutta miten tämä onnistuu?

## [Ennakkovisa](https://ff-quizzes.netlify.app/en/ai/quiz/3)

Tekoälyn alkuaikoina ylhäältä alas -lähestymistapa älykkäiden järjestelmien luomiseen (edellisellä oppitunnilla käsitelty) oli suosittu. Ajatuksena oli poimia tieto ihmisiltä johonkin koneellisesti luettavaan muotoon ja käyttää sitä sitten ongelmien automaattiseen ratkaisemiseen. Tämä lähestymistapa perustui kahteen suureen ajatukseen:

* Tiedon esittäminen
* Päättely

## Tiedon esittäminen

Yksi symbolisen tekoälyn tärkeistä käsitteistä on **tieto**. On tärkeää erottaa tieto *informaatiosta* tai *datasta*. Voidaan esimerkiksi sanoa, että kirjat sisältävät tietoa, koska kirjoja tutkimalla voi tulla asiantuntijaksi. Kirjojen sisältöä kutsutaan kuitenkin oikeastaan *dataksi*, ja kirjoja lukemalla sekä integroimalla tämän datan maailmamalliimme muunnamme sen tiedoksi.

> ✅ **Tieto** on jotakin, mitä on päässämme ja mikä edustaa ymmärrystämme maailmasta. Se syntyy aktiivisen **oppimis** prosessin tuloksena, kun vastaanottamiamme tiedon osia integroidaan aktiiviseen maailmamalliimme.

Useimmiten emme määrittele tietoa tarkasti, vaan yhdistämme sen muihin siihen liittyviin käsitteisiin käyttämällä [DIKW-pyramidia](https://en.wikipedia.org/wiki/DIKW_pyramid). Se sisältää seuraavat käsitteet:

* **Data** on jotakin, joka on esitetty fyysisessä muodossa, kuten kirjoitettuna tekstinä tai puhuttuina sanoina. Data on olemassa ihmisistä riippumatta, ja sitä voidaan välittää ihmiseltä toiselle.
* **Informaatio** on sitä, miten tulkitsemme dataa mielessämme. Kun esimerkiksi kuulemme sanan *tietokone*, ymmärrämme jollakin tavalla, mistä on kyse.
* **Tieto** on informaatiota, joka on yhdistetty maailmamalliimme. Kun esimerkiksi opimme, mikä tietokone on, alamme saada käsityksen siitä, miten se toimii, paljonko se maksaa ja mihin sitä voi käyttää. Tämä toisiinsa liittyvien käsitteiden verkosto muodostaa tietomme.
* **Viisaus** on vielä yksi ymmärryksemme taso maailmasta, ja se edustaa *metatietoa*, eli esimerkiksi jonkinlaista käsitystä siitä, miten ja milloin tietoa pitäisi käyttää.

<img src="../../../../translated_images/fi/DIKW_Pyramid.94126f7d2bd8db5b.webp" width="30%" alt="DIKW pyramid: data, information, knowledge, and wisdom in ascending order"/>

*Kuva [Wikipediasta](https://commons.wikimedia.org/w/index.php?curid=37705247), Longlivetheuxin oma työ, CC BY-SA 4.0*

Näin ollen **tiedon esittämisen** ongelmana on löytää tehokas tapa esittää tietoa tietokoneessa datan muodossa, jotta sitä voidaan käyttää automaattisesti. Tätä voidaan tarkastella jatkumona:

![Tiedon esittämisen jatkumo](../../../../translated_images/fi/knowledge-spectrum.b60df631852c0217.webp)

> Kuvan tekijä: [Dmitry Soshnikov](http://soshnikov.com)

* Vasemmalla ovat hyvin yksinkertaiset tiedon esittämisen muodot, joita tietokoneet voivat käyttää tehokkaasti. Yksinkertaisin niistä on algoritminen esitystapa, jossa tieto esitetään tietokoneohjelmana. Tämä ei kuitenkaan ole paras tapa esittää tietoa, koska se ei ole joustava. Päässämme oleva tieto ei useinkaan ole algoritmista.
* Oikealla ovat esimerkiksi luonnollisella kielellä kirjoitetut esitykset. Ne ovat kaikkein ilmaisuvoimaisimpia, mutta niitä ei voi käyttää automaattiseen päättelyyn.

> ✅ Mieti hetki, miten esität tietoa mielessäsi ja muunnat sitä muistiinpanoiksi. Onko jokin tietty muoto, joka auttaa sinua muistamaan asiat?

## Tietokoneella toteutettavien tiedon esitystapojen luokittelu

Tietokoneella toteutettavat erilaiset tiedon esitystavat voidaan luokitella seuraaviin kategorioihin:

* **Verkkoesitykset** perustuvat siihen, että päässämme on toisiinsa liittyvien käsitteiden verkosto. Voimme yrittää luoda tietokoneeseen samanlaisia verkostoja graafina, niin sanottuna **semanttisena verkkona**.

1. **olio–ominaisuus–arvo-kolmikot** tai **ominaisuus–arvo-pareiksi**. Koska graafi voidaan esittää tietokoneessa solmujen ja särmien luettelona, semanttinen verkko voidaan esittää kolmikoiden luettelona. Kolmikot sisältävät olioita, ominaisuuksia ja arvoja. Voimme esimerkiksi muodostaa seuraavat ohjelmointikieliä koskevat kolmikot:

Olio | Ominaisuus | Arvo
-------|-----------|------
Python | on | dynaamisesti tyypitetty kieli
Python | keksijä | Guido van Rossum
Python | lohkojen syntaksi | sisennys
Dynaamisesti tyypitetty kieli | liittää | tyypit arvoihin suorituksen aikana

> ✅ Mieti, miten kolmikoita voidaan käyttää muunlaisen tiedon esittämiseen.

2. **Hierarkkiset esitystavat** korostavat sitä, että muodostamme usein mielessämme olioiden hierarkioita. Tiedämme esimerkiksi, että kanarialintu on lintu ja että kaikilla linnuilla on siivet. Meillä on myös jonkinlainen käsitys siitä, minkä värinen kanarialintu yleensä on ja kuinka nopeasti se lentää.

   - **Kehysesitys** perustuu siihen, että jokainen olio tai olioluokka esitetään **kehyksenä** joka sisältää **paikkoja**. Paikoilla voi olla oletusarvoja, arvorajoituksia tai tallennettuja aliohjelmia, joita voidaan kutsua paikan arvon saamiseksi. Kaikki kehykset muodostavat hierarkian, joka muistuttaa oliopohjaisten ohjelmointikielten oliohierarkiaa.
   - **Skenaariot** ovat erityisiä kehyksiä, jotka kuvaavat monimutkaisia tilanteita, jotka voivat kehittyä ajan myötä.

**Python**

Paikka | Arvo | Oletusarvo | Väli |
-----|-------|---------------|----------|
Nimi | Python | | |
On-tyyppiä | Dynaamisesti tyypitetty kieli | | |
Muuttujan kirjainkoko | | CamelCase | |
Ohjelman pituus | | | 5–5000 riviä |
Lohkojen syntaksi | Sisennys | | |

3. **Proseduraaliset esitystavat** perustuvat siihen, että tieto esitetään toimintojen luettelona, joka voidaan suorittaa tietyn ehdon täyttyessä.
   - Tuotantosäännöt ovat jos–niin-lauseita, joiden avulla voidaan tehdä päätelmiä. Esimerkiksi yksinkertainen sääntö voisi sanoa: **JOS** eläimellä on höyheniä **NIIN** luokittele se linnuksi. Todellisen maailman säännöissä on yleensä poikkeuksia, joten asiantuntijoiden on tarkistettava ne ennen kuin järjestelmä alkaa käyttää niitä.
   - Algoritmeja voidaan pitää toisena proseduraalisen esittämisen muotona, vaikka niitä käytetäänkin lähes koskaan suoraan tietopohjaisissa järjestelmissä.

4. **Logiikan** esitti alun perin Aristoteles keinona esittää yleismaailmallista inhimillistä tietoa.
   - Predikaattilogiikka on matemaattisena teoriana liian ilmaisuvoimainen, jotta sitä voitaisiin laskea, joten tavallisesti käytetään jotakin sen osajoukkoa, kuten Prologissa käytettäviä Hornin lausekkeita.
   - Kuvauslogiikka on loogisten järjestelmien perhe, jota käytetään oliohierarkioiden ja hajautettujen tiedon esitysten, kuten *semanttisen webin*.

## Asiantuntijajärjestelmät

Yksi symbolisen tekoälyn varhaisista menestyksistä olivat niin sanotut **asiantuntijajärjestelmät** – tietokonejärjestelmät, jotka suunniteltiin toimimaan asiantuntijana jollakin rajatulla ongelma-alueella. Ne perustuivat **tietämyskantaan** joka oli poimittu yhdeltä tai useammalta ihmisasiantuntijalta, ja niihin sisältyi **päättelykone** joka suoritti sen pohjalta päättelyä.

![Ihmisen rakenne](../../../../translated_images/fi/arch-human.5d4d35f1bba3ab1c.webp) | ![Tietopohjainen järjestelmä](../../../../translated_images/fi/arch-kbs.3ec5c150b09fa8da.webp)
---------------------------------------------|------------------------------------------------
Ihmisen hermoston yksinkertaistettu rakenne | Tietopohjaisen järjestelmän rakenne

Asiantuntijajärjestelmät rakennetaan ihmisen päättelyjärjestelmän kaltaisiksi. Siihen kuuluu **lyhytkestoinen muisti** ja **pitkäkestoinen muisti**. Samoin tietopohjaisissa järjestelmissä erotetaan seuraavat osat:

* **Ongelman muisti**: sisältää parhaillaan ratkaistavaa ongelmaa koskevan tiedon, kuten potilaan lämpötilan tai verenpaineen sekä tiedon siitä, onko hänellä tulehdus. Tätä tietoa kutsutaan myös **staattiseksi tiedoksi**, koska se sisältää tilannekuvan siitä, mitä tällä hetkellä tiedämme ongelmasta – niin sanotun *ongelmatilan*.
* **Tietämyskanta**: sisältää ongelma-aluetta koskevan pitkäaikaisen tiedon. Se poimitaan käsin ihmisasiantuntijoilta, eikä se muutu konsultaatiosta toiseen. Koska sen avulla voidaan siirtyä ongelmatilasta toiseen, sitä kutsutaan myös **dynaamiseksi tiedoksi**.
* **Päättelykone**: ohjaa koko prosessia, jossa etsitään ongelmatilan avaruudesta ja esitetään tarvittaessa kysymyksiä käyttäjälle. Se vastaa myös kussakin tilassa sovellettavien sääntöjen löytämisestä.

Tarkastellaan esimerkkinä seuraavaa asiantuntijajärjestelmää, joka määrittää eläimen sen fyysisten ominaisuuksien perusteella:

![JA-TAI-puu](../../../../translated_images/fi/AND-OR-Tree.5592d2c70187f283.webp)

> Kuvan tekijä: [Dmitry Soshnikov](http://soshnikov.com)

Tätä kaaviota kutsutaan **JA-TAI-puuksi**, ja se on tuotantosääntöjoukon graafinen esitys. Puun piirtäminen on hyödyllistä asiantuntijalta tiedon keräämisen alkuvaiheessa. Tiedon esittämiseen tietokoneessa on kätevämpää käyttää sääntöjä:

```
IF the animal eats meat
OR (animal has sharp teeth
    AND animal has claws
    AND animal has forward-looking eyes
) 
THEN the animal is a carnivore
```

Huomaa, että säännön vasemmalla puolella oleva kukin ehto ja toiminto ovat pohjimmiltaan olio–ominaisuus–arvo- (OAV-) kolmikoita. **Työmuisti** sisältää joukon OAV-kolmikoita, jotka liittyvät parhaillaan ratkaistavaan ongelmaan. **Sääntömoottori** etsii sääntöjä, joiden ehdot täyttyvät, ja soveltaa niitä lisäämällä työmuistiin uuden kolmikon.

> ✅ Piirrä oma JA-TAI-puu haluamastasi aiheesta!

### Eteenpäin- ja taaksepäin päättely

Edellä kuvattua prosessia kutsutaan **eteenpäin päättelyksi**. Se alkaa ongelmaa koskevasta alustavasta tiedosta työmuistissa ja suorittaa sitten seuraavan päättelysilmukan:

1. Jos tavoiteominaisuus on työmuistissa, pysäytä prosessi ja anna tulos
2. Etsi kaikki säännöt, joiden ehdot täyttyvät tällä hetkellä – muodosta **ristiriitajoukko** säännöistä.
3. Suorita **ristiriidanratkaisu** – valitse yksi sääntö suoritettavaksi tässä vaiheessa. Ristiriidan ratkaisemiseen voidaan käyttää erilaisia strategioita:
   - Valitse tietämyskannasta ensimmäinen soveltuva sääntö
   - Valitse satunnainen sääntö
   - Valitse *yksityiskohtaisempi* sääntö eli sääntö, joka täyttää eniten ehtoja ”vasemmalla puolella” (LHS)
4. Sovella valittua sääntöä ja lisää ongelmatilaan uusi tiedon osa
5. Toista vaiheesta 1.

Joissakin tapauksissa saatamme kuitenkin haluta aloittaa ilman mitään ongelmaa koskevaa tietoa ja esittää kysymyksiä, jotka auttavat pääsemään johtopäätökseen. Esimerkiksi lääketieteellisessä diagnoosissa emme yleensä tee kaikkia lääketieteellisiä analyysejä etukäteen ennen potilaan diagnosoinnin aloittamista. Sen sijaan haluamme tehdä analyysejä silloin, kun päätös on tehtävä.

Tämä prosessi voidaan mallintaa käyttämällä **taaksepäin päättelyä**. Sitä ohjaa **tavoite** – etsittävä ominaisuuden arvo:

1. Valitse kaikki säännöt, joilla tavoitteen arvo voidaan saada (eli säännöt, joissa tavoite on RHS-puolella (”oikealla puolella”)) – näin muodostuu ristiriitajoukko
1. Jos tälle ominaisuudelle ei ole sääntöjä tai säännön mukaan arvoa pitäisi kysyä käyttäjältä, kysy se. Muussa tapauksessa:
1. Valitse ristiriidanratkaisustrategialla yksi sääntö, jota käytetään *hypoteesina* – yritämme todistaa sen
1. Toista prosessi rekursiivisesti säännön LHS-puolen kaikille ominaisuuksille ja yritä todistaa ne tavoitteina
1. Jos prosessi epäonnistuu jossakin vaiheessa, käytä jotakin toista sääntöä vaiheessa 3.

> ✅ Missä tilanteissa eteenpäin päättely on sopivampaa? Entä taaksepäin päättely?

### Asiantuntijajärjestelmien toteuttaminen

Asiantuntijajärjestelmiä voidaan toteuttaa eri työkaluilla:

* Ohjelmoimalla ne suoraan jollakin korkean tason ohjelmointikielellä. Tämä ei ole paras idea, sillä tietopohjaisen järjestelmän tärkein etu on tiedon erottaminen päättelystä. Lisäksi ongelma-alueen asiantuntijan pitäisi mahdollisesti pystyä kirjoittamaan sääntöjä ymmärtämättä päättelyprosessin yksityiskohtia.
* Käyttämällä **asiantuntijajärjestelmäkuorta**, eli järjestelmää, joka on suunniteltu täytettäväksi tiedolla jollakin tiedon esityskielellä.

## ✍️ Harjoitus: eläimen päättely

Katso [Animals.ipynb](https://github.com/microsoft/AI-For-Beginners/blob/main/lessons/2-Symbolic/Animals.ipynb) esimerkki eteenpäin ja taaksepäin päättelyä käyttävän asiantuntijajärjestelmän toteutuksesta.

> **Huomaa**: Tämä esimerkki on melko yksinkertainen, ja se antaa vain käsityksen siitä, miltä asiantuntijajärjestelmä näyttää. Kun alat luoda tällaista järjestelmää, huomaat sen toimivan *älykkäästi* vasta, kun sääntöjä on tarpeeksi, noin 200 tai enemmän. Jossakin vaiheessa säännöistä tulee liian monimutkaisia, jotta ne kaikki voisi pitää mielessä, ja silloin saatat alkaa ihmetellä, miksi järjestelmä tekee tiettyjä päätöksiä. Tietopohjaisten järjestelmien tärkeä ominaisuus on kuitenkin se, että voit aina *selittää* täsmälleen, miten kukin päätös tehtiin.

## Ontologiat ja semanttinen web

1900-luvun lopulla käynnistettiin aloite, jossa tiedon esittämistä käytettiin internetresurssien merkitsemiseen, jotta hyvin täsmällisiä kyselyitä vastaavat resurssit voitaisiin löytää. Tätä aloitetta kutsuttiin **semanttiseksi webiksi**, ja se perustui useisiin käsitteisiin:

- Erityinen tiedon esitystapa, joka perustuu **[kuvauslogiikoihin](https://en.wikipedia.org/wiki/Description_logic)** (DL). Se muistuttaa kehystietämystä, koska siinä rakennetaan ominaisuuksia sisältävien olioiden hierarkia, mutta sillä on formaali looginen semantiikka ja päättely. Kuvauslogiikoita on kokonainen perhe, jonka jäsenet tasapainottavat ilmaisukykyä ja päättelyn algoritmista monimutkaisuutta.
- Hajautettu tiedon esitystapa, jossa kaikki käsitteet esitetään globaalilla tunnisteella, jota kutsutaan IRI:ksi. Näin voidaan luoda internetin laajuisia tietohierarkioita.
- Tietämyksen kuvaamiseen tarkoitettujen standardien perhe: RDF (Resurssikuvauskehys), RDFS (RDF-skeema)ja OWL (verkko-ontologiakieli). RDF voidaan kirjoittaa useissa tekstimuodoissa, kuten Turtle- ja RDF/XML-muodoissa, joten se ei rajoitu XML:ään.

Semanttisen webin keskeinen käsite on **ontologia**. Se tarkoittaa ongelma-alueen eksplisiittistä määrittelyä jollakin muodollisella tiedonesityksellä. Yksinkertaisin ontologia voi olla pelkkä ongelma-alueen kohteiden hierarkia, mutta monimutkaisempiin ontologioihin sisältyy myös päättelyyn käytettäviä sääntöjä.

RDF tallentaa jokaisen tosiasian **kolmikkona:**: subjekti, predikaatti, objekti. Subjektit ja predikaatit tunnistetaan yleensä IRI-tunnisteilla, jotka muistuttavat verkko-osoitteita. Objekti voi olla IRI tai tavallinen arvo, kuten päivämäärä. Esimerkiksi seuraavat havainnollistavat kolmikot ilmaisevat luontipäivän ja luojan:

<img src="../../../../translated_images/fi/triplet.4b9b332587593298.webp" width="30%" alt="Example RDF triples connecting the curriculum to its creation date and creator"/>

```
http://github.com/microsoft/ai-for-beginners http://www.example.com/terms/creation-date “Jan 1, 2022”
http://github.com/microsoft/ai-for-beginners http://purl.org/dc/elements/1.1/creator http://soshnikov.com
```

> ✅ Tunniste `example.com` on havainnollistava luontipäivän tunniste, ei standardoitu termi. Luojan tunniste on Dublin Core -sanaston termi.

RDF-kolmikot muistuttavat aiemmin tässä oppitunnissa esiteltyjä kohde–attribuutti–arvo-kolmikoita, mutta niiden nimet ovat erilaiset. RDF:n subjekti vastaa aiempaa kohdetta, predikaatti attribuuttia ja RDF:n objekti arvoa.

Monimutkaisemmassa tapauksessa voimme käyttää joitakin RDF:ssä määriteltyjä tietorakenteita, jos haluamme määrittää luojien luettelon.

<img src="../../../../translated_images/fi/triplet-complex.32094972c7b4441b.webp" width="40%" alt="RDF graph illustrating a list of creators"/>

> Yllä olevat kaaviot: [Dmitry Soshnikov](http://soshnikov.com)

Semanttisen webin kehitystä hidasti jossain määrin hakukoneiden ja luonnollisen kielen käsittelytekniikoiden menestys. Niiden avulla tekstistä voidaan poimia rakenteista tietoa. Joillakin aloilla ontologioiden ja tietämyskantojen ylläpitämiseksi tehdään kuitenkin edelleen merkittäviä ponnisteluja. Tässä muutamia mainitsemisen arvoisia projekteja:

* [WikiData](https://wikidata.org/) on Wikipediaan liittyvä koneellisesti luettavien tietämyskantojen kokoelma. Suurin osa tiedoista on poimittu Wikipediasta *tietolaatikoista*, eli Wikipedian sivujen rakenteisen sisällön osista. Voit [tehdä kyselyitä](https://query.wikidata.org/) Wikidataan SPARQL-kielellä, joka on Semanttisen webin erityinen kyselykieli. Tässä on esimerkkikysely, joka näyttää ihmisten suosituimmat silmien värit:

```sparql
#defaultView:BubbleChart
SELECT ?eyeColorLabel (COUNT(?human) AS ?count)
WHERE
{
  ?human wdt:P31 wd:Q5.       # human instance-of homo sapiens
  ?human wdt:P1340 ?eyeColor. # human eye-color ?eyeColor
  SERVICE wikibase:label { bd:serviceParam wikibase:language "en". }
}
GROUP BY ?eyeColorLabel
```

* [DBpedia](https://www.dbpedia.org/) on toinen samankaltainen hanke kuin WikiData.

> ✅ Jos haluat kokeilla omien ontologioiden rakentamista tai olemassa olevien avaamista, siihen on erinomainen visuaalinen ontologiaeditori nimeltä [Protégé](https://protege.stanford.edu/). Lataa se tai käytä sitä verkossa.

<img src="../../../../translated_images/fi/protege.274177ceeac13b38.webp" width="70%" alt="Web Protégé displaying the Romanov family ontology"/>

*Web Protégé -editori, jossa on avoinna Romanovien suvun ontologia. Kuvakaappaus: Dmitry Soshnikov*

## ✍️ Harjoitus: sukuontologia


Katso [sukuontologian muistikirjasta](FamilyOntology.ipynb) esimerkki siitä, miten Semanttisen webin tekniikoilla voidaan päätellä sukulaissuhteita. Käytämme GEDCOM-muodossa esitettyä sukupuuta ja sukulaissuhteiden ontologiaa sekä muodostamme niiden avulla graafin kaikkien sukulaisuussuhteiden löytämiseksi valitulle henkilöjoukolle.

## Microsoftin käsitegraafi

Useimmissa tapauksissa ontologiat luodaan huolellisesti käsin. Ontologioita on kuitenkin mahdollista myös **louhia** jäsentämättömästä aineistosta, esimerkiksi luonnollisen kielen teksteistä.

Microsoft Research teki yhden tällaisen kokeilun, jonka tuloksena syntyi [Microsoft Concept Graph](https://www.microsoft.com/en-us/research/project/probase/) (Probasen tutkimusprojekti).

Se on suuri kokoelma entiteettejä, jotka on ryhmitelty `is-a` periytymissuhteen avulla. Sen avulla voidaan vastata esimerkiksi kysymykseen ”Mikä Microsoft on?” Vastaukseksi saadaan jotain tällaista: ”yritys 0,87:n todennäköisyydellä ja brändi 0,75:n todennäköisyydellä”.

Alkuperäiseen projektiin kuului myös ladattava tekstitiedosto entiteettipareista. Alla olevassa harjoituksessa käytetään ConceptNetiä alkuperäisen Microsoft Concept Graph -rajapinnan sijasta.

## ✍️ Harjoitus: käsitegraafi

Kokeile [käsitegraafin muistikirjaa](MSConceptGraph.ipynb) ja tutki, miten ConceptNetin suhteet voivat auttaa ryhmittelemään uutisartikkeleita eri kategorioihin.

## Yhteenveto

Nykyään tekoälyä pidetään usein synonyymina käsitteelle *koneoppiminen* tai *neuroverkot*. Ihmisellä on kuitenkin myös kyky eksplisiittiseen päättelyyn, jota neuroverkot eivät tällä hetkellä osaa käsitellä. Käytännön projekteissa eksplisiittistä päättelyä käytetään yhä tehtävissä, joissa tarvitaan selityksiä tai järjestelmän toimintaa on voitava muuttaa hallitusti.

## 🚀 Haaste

Tähän oppituntiin liittyvässä sukuontologian muistikirjassa voit kokeilla myös muita sukulaisuussuhteita. Yritä löytää uusia yhteyksiä sukupuun ihmisten väliltä.

## [Luentojälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/4)

## Kertaus ja itsenäinen opiskelu

Tutki internetistä, millä aloilla ihmiset ovat yrittäneet mitata ja kodifioida tietoa. Tutustu Bloomin taksonomiaan ja perehdy historiaan nähdäksesi, miten ihmiset ovat yrittäneet ymmärtää maailmaansa. Tutki Linnaeuksen työtä eliöiden taksonomian luomiseksi ja tarkastele, miten Dmitri Mendelejev loi tavan kuvata ja ryhmitellä alkuaineita. Mitä muita kiinnostavia esimerkkejä löydät?

**Tehtävä**: [Rakenna ontologia](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->