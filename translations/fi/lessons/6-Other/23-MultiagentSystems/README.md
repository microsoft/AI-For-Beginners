# Moniagenttijärjestelmät

Yksi mahdollinen tapa saavuttaa älykkyyttä on niin sanottu **emergentti** (eli **synergistinen**) lähestymistapa, joka perustuu siihen, että monien suhteellisen yksinkertaisten agenttien yhteinen toiminta voi johtaa koko järjestelmän monimutkaisempaan (tai älykkääseen) toimintaan. Teoreettisesti tämä perustuu seuraavien periaatteisiin: [kollektiivinen älykkyys](https://en.wikipedia.org/wiki/Collective_intelligence), [emergentismi](https://en.wikipedia.org/wiki/Emergentism) ja [evolutionaarinen kybernetiikka](https://en.wikipedia.org/wiki/Global_brain), joiden mukaan ylemmän tason järjestelmät saavat jonkinlaista lisäarvoa, kun ne yhdistetään tarkoituksenmukaisesti alemman tason järjestelmistä (niin sanottu *metasysteemisiirtymän periaate*).

## [Ennakkokysely](https://ff-quizzes.netlify.app/en/ai/quiz/45)

Suuntauksena **moniagenttijärjestelmät** nousivat tekoälyssä esiin 1990-luvulla vastauksena Internetin ja hajautettujen järjestelmien kasvuun. Yksi klassisista tekoälyn oppikirjoista, [Artificial Intelligence: A Modern Approach](https://en.wikipedia.org/wiki/Artificial_Intelligence:_A_Modern_Approach), tarkastelee klassista tekoälyä moniagenttijärjestelmien näkökulmasta.

Moniagenttilähestymistavan keskeinen käsite on **agentti** – olio, joka elää jossakin **ympäristössä**, jonka se voi havaita ja johon se voi vaikuttaa. Tämä on hyvin laaja määritelmä, ja agenteista on monia erilaisia tyyppejä ja luokitteluja:

* Päättelykyvyn mukaan:
   - **Reaktiiviset** agentit toimivat yleensä yksinkertaisesti pyyntöön vastaamalla
   - **Deliberatiiviset** agentit käyttävät jonkinlaista loogista päättelyä ja/tai suunnittelukykyä
* Sen mukaan, missä agentti suorittaa koodinsa:
   - **Staattiset** agentit toimivat niille varatussa verkkosolmussa
   - **Liikkuvat** agentit voivat siirtää koodinsa verkkosolmusta toiseen
* Toimintatavan mukaan:
   - **Passiivisilla agenteilla** ei ole erityisiä tavoitteita. Tällaiset agentit voivat reagoida ulkoisiin ärsykkeisiin, mutta eivät käynnistä itse mitään toimintoja. 
   - **Aktiivisilla agenteilla** on tavoitteita, joita ne pyrkivät saavuttamaan
   - **Kognitiivisiin agentteihin** kuuluu monimutkaista suunnittelua ja päättelyä

Moniagenttijärjestelmiä käytetään nykyään monenlaisissa sovelluksissa:

* Peleissä monet ei-pelattavat hahmot hyödyntävät jonkinlaista tekoälyä, ja niitä voidaan pitää älykkäinä agentteina
* Videotuotannossa väkijoukkoja sisältävien monimutkaisten 3D-näkymien renderöinti tehdään tyypillisesti moniagenttisimulaatiolla
* Järjestelmien mallinnuksessa moniagenttilähestymistavalla simuloidaan monimutkaisen mallin toimintaa. Sitä on esimerkiksi käytetty menestyksekkäästi COVID-19-taudin leviämisen ennustamiseen maailmanlaajuisesti. Samalla tavoin voidaan mallintaa kaupungin liikennettä ja tarkastella, miten se reagoi liikennesääntöjen muutoksiin.
* Monimutkaisissa automaatiojärjestelmissä kukin laite voi toimia itsenäisenä agenttina, mikä tekee koko järjestelmästä vähemmän monoliittisen ja kestävämmän.

Emme käsittele moniagenttijärjestelmiä kovin syvällisesti, mutta tarkastelemme yhtä esimerkkiä **moniagenttimallinnuksesta**.

## NetLogo

[NetLogo](https://ccl.northwestern.edu/netlogo/) on moniagenttimallinnusympäristö, joka perustuu muokattuun versioon [Logo](https://en.wikipedia.org/wiki/Logo_(programming_language)) ohjelmointikielestä. Tämä kieli kehitettiin ohjelmointikäsitteiden opettamiseen lapsille, ja sen avulla voi ohjata agenttia nimeltä **turtle**, , joka voi liikkua ja jättää jälkeensä jäljen. Näin voidaan luoda monimutkaisia geometrisia kuvioita, mikä on hyvin havainnollinen tapa ymmärtää agentin toimintaa.

NetLogossa voimme luoda useita turtleja käyttämällä komentoa `create-turtles` . Sen jälkeen voimme käskeä kaikkia turtleja tekemään jotakin (alla olevassa esimerkissä jokainen turtle liikkuu 10 askelta eteenpäin):

```netlogo
create-turtles 10
ask turtles [
  forward 10
]
```

Ei tietenkään ole kiinnostavaa, jos kaikki turtlet tekevät samaa, joten voimme ryhmitellä turtleja `ask` esimerkiksi niitä, jotka ovat tietyn pisteen läheisyydessä. Voimme myös luoda eri *breeds* käyttämällä komentoa `breed [cats cat]` . Tässä `cat` on rodun nimi. Meidän on määritettävä sekä yksikkö- että monikkomuoto, koska eri komennoissa käytetään selkeyden vuoksi eri muotoja.

> ✅ Emme perehdy itse NetLogo-kieleen – jos haluat oppia lisää, tutustu erinomaiseen resurssiin [Beginner's Interactive NetLogo Dictionary](https://ccl.northwestern.edu/netlogo/bind/) .

Voit [ladata](https://ccl.northwestern.edu/netlogo/download.shtml) ja asentaa NetLogon kokeillaksesi sitä.

### Mallikirjasto

NetLogon hieno ominaisuus on sen kirjasto, joka sisältää toimivia malleja kokeiltavaksi. Siirry valikkoon **Tiedosto &rightarrow; Mallikirjasto**, ja voit valita useista malliluokista.

<img alt="NetLogo Models Library" src="../../../../../translated_images/fi/NetLogo-ModelLib.efe023afb4763c05.webp" width="60%"/>

> Kuvakaappaus mallikirjastosta, kuvan ottanut Dmitry Soshnikov

Voit avata jonkin malleista, esimerkiksi **Biologia &rightarrow; Parveilu**.

### Keskeiset periaatteet

Kun avaat mallin, päädyt NetLogon päänäkymään. Tässä on esimerkkimalli, joka kuvaa susi- ja lammaspopulaatiota rajallisten resurssien (ruohon).

![NetLogon päänäkymä](../../../../../translated_images/fi/NetLogo-Main.32653711ec1a01b3.webp)

> Kuvakaappaus: Dmitry Soshnikov

Tässä näkymässä näet:

* osion **Käyttöliittymä** , joka sisältää:
  - Pääkentän, jossa kaikki agentit toimivat
  - Erilaisia säätimiä, kuten painikkeita ja liukusäätimiä
  - Kaavioita, joilla voit esittää simulaation parametreja
* välilehden **Koodi** , jossa on editori NetLogo-ohjelman kirjoittamista varten

Useimmissa tapauksissa käyttöliittymässä on **Asetukset** painike, joka alustaa simulaation tilan, sekä **Käynnistä** painike, joka käynnistää suorituksen. Niitä käsitellään koodissa vastaavilla käsittelijöillä, jotka näyttävät tältä:

```netlogo
to go
...
end
```

NetLogon maailma koostuu seuraavista olioista:

* **Agentit** (turtlet) , jotka voivat liikkua kentällä ja tehdä jotakin. Agentteja ohjataan käyttämällä `ask turtles [...]` syntaksia, jolloin hakasulkeissa oleva koodi suoritetaan kaikille agenteille *turtle-tilassa*.
* **Laikut** ovat kentän neliönmuotoisia alueita, joilla agentit elävät. Voit viitata kaikkiin samalla laikulla oleviin agentteihin tai muuttaa laikun väriä ja joitakin muita ominaisuuksia. Voit myös käskeä laikkuja `ask patches` tekemään jotakin.
* **Tarkkailija** on ainutlaatuinen agentti, joka ohjaa maailmaa. Kaikki painikkeiden käsittelijät suoritetaan *tarkkailijatilassa*.

> **Huomautus:** NetLogossa `ask` antaa komennot ryhmän kullekin agentille (esimerkiksi kaikille turtleille) yksi kerrallaan satunnaisessa järjestyksessä, ei kaikille yhtä aikaa. Järjestys voi vaikuttaa tuloksiin (katso [NetLogon ohjelmointiopas](https://docs.netlogo.org/programming.html#ask)). Silti yksittäisille agenteille kirjoitettu pieni määrä koodia riittää luomaan monimutkaista toimintaa koko simulaatiossa.

### Parveilu

Tarkastellaan esimerkkinä moniagenttien toimintaa **[parveilua](https://en.wikipedia.org/wiki/Flocking_(behavior))**. . Se on monimutkainen ilmiö, joka muistuttaa hyvin paljon lintulaumojen lentämistä. Niiden lentoa katsellessa voi ajatella, että ne noudattavat jonkinlaista kollektiivista algoritmia tai niillä on jonkinlaista *kollektiivista älykkyyttä*. Tämä monimutkainen toiminta syntyy kuitenkin siitä, että kukin yksittäinen agentti (tässä tapauksessa *lintu*) havainnoi vain joitakin lähellä olevia muita agentteja ja noudattaa kolmea yksinkertaista sääntöä:

* **Samansuuntaisuus** – se ohjautuu naapurien keskimääräiseen kulkusuuntaan
* **Koheesio** – se pyrkii ohjautumaan naapureiden keskimääräistä sijaintia kohti (*pitkän kantaman vetovoima*)
* **Erottautuminen** – kun linnut tulevat liian lähelle toisiaan, ne yrittävät siirtyä kauemmas (*lyhyen kantaman hylkimisvoima*)

Voit käynnistää parveiluesimerkin ja tarkkailla toimintaa. Voit myös säätää parametreja, kuten *erottautumisen astetta*, tai *näköetäisyyttä*, , joka määrittää, kuinka kauas kukin lintu näkee. Huomaa, että jos pienennät näköetäisyyden nollaan, kaikki linnut sokeutuvat ja parveilu loppuu. Jos pienennät erottautumisen nollaan, kaikki linnut kerääntyvät suoraksi jonoksi.

> ✅ Siirry **Koodi** -välilehdelle ja katso, missä parveilun kolme sääntöä (samansuuntaisuus, koheesio ja erottautuminen) toteutetaan koodissa. Huomaa, että viittaamme vain niihin agentteihin, jotka ovat näköetäisyydellä.

### Muita tutustumisen arvoisia malleja

Voit kokeilla vielä muutamia kiinnostavia malleja:

* **Taide &rightarrow; Ilotulitus** havainnollistaa, miten ilotulitusta voidaan pitää yksittäisten tulivirtojen yhteisenä toimintana
* **Yhteiskuntatieteet &rightarrow; Liikenne – perustaso** ja **Yhteiskuntatieteet &rightarrow; Liikenne – ruudukko** mallintavat kaupunkiliikennettä yksi- ja kaksiulotteisessa ruudukossa liikennevaloilla tai ilman niitä. Jokainen simulaation auto noudattaa seuraavia sääntöjä:
   - Jos edessä oleva tila on tyhjä, kiihdytä (tiettyyn enimmäisnopeuteen asti)
   - Jos edessä on este, jarruta (ja voit säätää, kuinka kauas kuljettaja näkee)
* **Yhteiskuntatieteet &rightarrow; Juhlat** näyttää, miten ihmiset ryhmittyvät cocktailkutsuilla. Voit etsiä parametrien yhdistelmän, joka kasvattaa ryhmän onnellisuutta nopeimmin.

Kuten näistä esimerkeistä näkyy, moniagenttisimulaatiot voivat olla hyödyllinen tapa ymmärtää monimutkaisen järjestelmän toimintaa, kun se koostuu yksilöistä, jotka noudattavat samaa tai samankaltaista logiikkaa. Niillä voidaan ohjata myös virtuaalisia agentteja, kuten [NPC-hahmoja](https://en.wikipedia.org/wiki/NPC) tietokonepeleissä tai 3D-animoiduissa maailmoissa toimivia agentteja.

## Deliberatiiviset agentit

Edellä kuvatut agentit ovat hyvin yksinkertaisia: ne reagoivat ympäristön muutoksiin jonkin algoritmin avulla. Ne ovat siis **reaktiivisia agentteja**. . Joskus agentit kuitenkin pystyvät päättelemään ja suunnittelemaan toimintaansa, jolloin niitä kutsutaan **deliberatiivisiksi**.

Hypoteettinen esimerkki on henkilökohtainen agentti, jota pyydetään suunnittelemaan matka. Se voisi ottaa yhteyttä muihin agentteihin, joita sen sallitaan käyttää, kuten lentoyhtiöiden ja hotellien agentteihin, etsiä vapaita lentoja ja hotellihintoja sekä yrittää neuvotella hyvän hinnan. Ennen varaamista tai maksamista sen pitäisi näyttää suunnitelma omistajalleen ja odottaa nimenomaista hyväksyntää. Sen käyttöoikeuksien ja toimien pitäisi rajoittua siihen, mitä tehtävä edellyttää.

Tätä varten agenttien täytyy **viestiä**. Onnistunut viestintä edellyttää seuraavia asioita:

* Joitakin **tiedonvaihdon standardikieliä**, kuten [Knowledge Interchange Format](https://en.wikipedia.org/wiki/Knowledge_Interchange_Format) (KIF) ja [Knowledge Query and Manipulation Language](https://en.wikipedia.org/wiki/Knowledge_Query_and_Manipulation_Language) (KQML). Nämä kielet perustuvat [puheaktiteoriaan](https://en.wikipedia.org/wiki/Speech_act).
* Kieliin pitäisi sisältyä myös **neuvotteluprotokollia**, , jotka perustuvat erilaisiin **huutokauppatyyppeihin**.
* Yhteinen **ontologia** käytettäväksi, jotta agentit viittaavat samoihin käsitteisiin ja tuntevat niiden merkityksen
* Tapa **selvittää** eri agenttien toimintamahdollisuudet, myös jonkinlaisen ontologian perusteella

Deliberatiiviset agentit ovat paljon reaktiivisia monimutkaisempia, sillä ne eivät ainoastaan reagoi ympäristön muutoksiin, vaan niiden pitäisi myös pystyä *käynnistämään* toimintoja. Yksi ehdotetuista deliberatiivisten agenttien arkkitehtuureista on niin sanottu uskomus–halu–aikomus- (BDI) agentti:

* **Uskomukset** muodostavat joukon tietoa agentin ympäristöstä. Tieto voidaan järjestää tietämyskannaksi tai sääntöjoukoksi, jota agentti voi soveltaa ympäristön tietyssä tilanteessa.
* **Halut** määrittävät, mitä agentti haluaa tehdä eli sen tavoitteet. Esimerkiksi edellä mainitun henkilökohtaisen avustajan agentin tavoitteena on suunnitella matka, jonka omistaja hyväksyy, ja hotellin agentin tavoitteena on maksimoida voitto.
* **Aikomukset** ovat konkreettisia toimia, joilla agentti pyrkii saavuttamaan tavoitteensa. Toiminnot muuttavat tyypillisesti ympäristöä ja johtavat viestintään muiden agenttien kanssa.

Moniagenttijärjestelmien rakentamiseen on saatavilla alustoja, kuten [JADE](https://jade.tilab.com/). [Tämä artikkeli](https://arxiv.org/pdf/2007.08961) sisältää katsauksen moniagenttialustoihin sekä lyhyen historiikin moniagenttijärjestelmistä ja niiden erilaisista käyttökohteista.

## Yhteenveto

Moniagenttijärjestelmät voivat olla hyvin erilaisia ja niitä voidaan käyttää monenlaisissa sovelluksissa. 
Niissä keskitytään yleensä yksittäisen agentin yksinkertaiseen toimintaan, ja koko järjestelmän monimutkaisempi toiminta saavutetaan **synergisen vaikutuksen**.

## 🚀 Haaste

Vie tämä oppitunti käytäntöön ja yritä hahmotella ongelman ratkaiseva moniagenttijärjestelmä. Mitä moniagenttijärjestelmän pitäisi esimerkiksi tehdä koulubussin reitin optimoimiseksi? Miten sitä voitaisiin hyödyntää leipomossa?

## [Jälkikysely](https://ff-quizzes.netlify.app/en/ai/quiz/46)

## Kertaus ja itseopiskelu

Tutustu tämän järjestelmätyypin käyttöön teollisuudessa. Valitse jokin ala, kuten valmistava teollisuus tai videopeliteollisuus, ja selvitä, miten moniagenttijärjestelmiä voidaan käyttää erityislaatuisten ongelmien ratkaisemiseen.

## [NetLogo-tehtävä](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->