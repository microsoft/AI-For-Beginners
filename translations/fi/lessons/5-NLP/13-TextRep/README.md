# Tekstin esittäminen tensoreina

## [Ennakkotietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/25)

## Tekstin luokittelu

Tämän osion ensimmäisessä osassa keskitymme **tekstin luokitteluun** tehtävässä. Käytämme [AG News](https://www.kaggle.com/amananandrai/ag-news-classification-dataset) -aineistoa, joka sisältää esimerkiksi seuraavanlaisia uutisartikkeleita:

* Kategoria: Tiede/Tekniikka
* Otsikko: Kentuckylainen yritys saa apurahan peptidien tutkimiseen (AP)
* Teksti: AP – Louisvillen yliopiston kemian tutkijan perustama yritys sai apurahan kehittääkseen...

Tavoitteenamme on luokitella uutinen johonkin kategorioista tekstin perusteella.

## Tekstin esittäminen

Jos haluamme ratkaista luonnollisen kielen käsittelyn (NLP) tehtäviä neuroverkoilla, tarvitsemme jonkin tavan esittää teksti tensoreina. Tietokoneet esittävät tekstimerkit jo numeroina, jotka yhdistetään näytöllä näkyviin fontteihin käyttämällä esimerkiksi ASCII- tai UTF-8-koodauksia.

<img alt="Image showing diagram mapping a character to an ASCII and binary representation" src="../../../../../translated_images/fi/ascii-character-map.18ed6aa7f3b0a7ff.webp" width="50%"/>

> [Kuvan lähde](https://www.seobility.net/en/wiki/ASCII)

Ihmisinä ymmärrämme, mitä kukin kirjain **tarkoittaa**, ja miten kaikki merkit yhdistyvät muodostaen lauseen sanoja. Tietokoneilla ei kuitenkaan itsessään ole tällaista ymmärrystä, vaan neuroverkon on opittava merkitys koulutuksen aikana.

Siksi voimme käyttää tekstin esittämiseen erilaisia lähestymistapoja:

* **Merkkitason esitys**, jossa teksti esitetään käsittelemällä jokaista merkkiä lukuna. Jos tekstikorpuksessamme on *C* erilaista merkkiä, sana *Hello* esitettäisiin 5×*C* -tensorina. Kukin kirjain vastaisi tensorin saraketta one-hot-koodauksessa.
* **Sanatason esitys**, jossa luomme kaikkien tekstimme sanojen **sanaston** ja esitämme sitten sanat one-hot-koodauksella. Tämä lähestymistapa on jossain määrin parempi, sillä yksittäisillä kirjaimilla ei ole paljon merkitystä, joten ylemmän tason semanttisten käsitteiden eli sanojen käyttö yksinkertaistaa neuroverkon tehtävää. Sanaston suuren koon vuoksi meidän on kuitenkin käsiteltävä korkeaulotteisia harvoja tensoreita.

Esitystavasta riippumatta teksti on ensin muunnettava **tokenien sekvenssiksi,**, jossa kukin token on joko merkki, sana tai joskus jopa sanan osa. Sen jälkeen token muunnetaan luvuksi, tavallisesti käyttämällä **sanastoa,**, ja tämä luku voidaan syöttää neuroverkkoon one-hot-koodausta käyttäen.

## N-grammit

Luonnollisessa kielessä sanojen täsmällinen merkitys voidaan määrittää vain asiayhteydessä. Esimerkiksi ilmausten *neuroverkko* ja *kalastusverkko* merkitykset ovat täysin erilaiset. Yksi tapa ottaa tämä huomioon on rakentaa mallimme sanapareille ja käsitellä sanapareja erillisinä sanaston tokeneina. Tällöin lause *Pidän kalastamisesta* esitetään seuraavana tokenien sekvenssinä: *Pidän kalastamisesta*, *kalastamisesta*, *kalastamisesta*, *kalastamisesta*. Tämän lähestymistavan ongelmana on, että sanaston koko kasvaa huomattavasti ja esimerkiksi ilmaukset *kalastamaan meneminen* ja *ostoksilla käyminen* esitetään eri tokeneina, joilla ei ole semanttista samankaltaisuutta, vaikka niissä käytetään samaa verbiä.  

Joissakin tapauksissa voimme käyttää myös trigrammeja eli kolmen sanan yhdistelmiä. Siksi tätä lähestymistapaa kutsutaan usein nimellä **n-grammit**. N-grammeja kannattaa käyttää myös merkkitason esityksen kanssa, jolloin n-grammit vastaavat suunnilleen eri tavuja.

## Sanapussi ja TF/IDF

Tekstin luokittelun kaltaisissa tehtävissä teksti on pystyttävä esittämään yhtenä kiinteän kokoisena vektorina, jota käytämme lopullisen tiheän luokittelijan syötteenä. Yksi yksinkertaisimmista tavoista tehdä tämä on yhdistää kaikkien yksittäisten sanojen esitykset esimerkiksi laskemalla ne yhteen. Jos laskemme yhteen kunkin sanan one-hot-esitykset, saamme vektorin, joka sisältää frekvenssit eli kertoo, kuinka monta kertaa kukin sana esiintyy tekstissä. Tätä tekstin esitystapaa kutsutaan nimellä **sanapussi** (BoW).

<img src="../../../../../translated_images/fi/bow.3811869cff59368d.webp" width="90%"/>

> Kuva: kirjoittaja

BoW-esitys kertoo käytännössä, mitä sanoja tekstissä esiintyy ja kuinka paljon, mikä voi hyvinkin antaa viitteitä tekstin aiheesta. Esimerkiksi politiikkaa käsittelevässä uutisartikkelissa esiintyy todennäköisesti sanoja kuten *presidentti* ja *maa,*, kun taas tieteellisessä julkaisussa voisi esiintyä esimerkiksi sanoja *törmäytin*, *löydetty*, ja niin edelleen. Sanatiheydet voivat siis monissa tapauksissa antaa hyvän kuvan tekstin sisällöstä.

BoW-esityksen ongelmana on, että jotkin yleiset sanat, kuten *ja*, *on*, ja niin edelleen, esiintyvät useimmissa teksteissä ja niillä on suurimmat frekvenssit, jolloin todella tärkeät sanat jäävät niiden varjoon. Voimme vähentää näiden sanojen merkitystä ottamalla huomioon, kuinka usein ne esiintyvät koko dokumenttikokoelmassa. Tämä on TF/IDF-menetelmän perusajatus. Sitä käsitellään tarkemmin tähän oppituntiin liittyvissä muistikirjoissa.

Mikään näistä lähestymistavoista ei kuitenkaan pysty ottamaan täysin huomioon tekstin **semantiikkaa** . Tähän tarvitaan tehokkaampia neuroverkkomalleja, joita käsittelemme myöhemmin tässä osiossa.

## ✍️ Harjoituksia: tekstin esittäminen

Jatka opiskelua seuraavissa muistikirjoissa:

* [Tekstin esittäminen PyTorchilla](TextRepresentationPyTorch.ipynb)
* [Tekstin esittäminen TensorFlow’lla](TextRepresentationTF.ipynb)

## Yhteenveto

Tähän mennessä olemme tutustuneet tekniikoihin, joilla eri sanoille voidaan antaa frekvenssipainoja. Ne eivät kuitenkaan pysty esittämään merkitystä tai sanojen järjestystä. Kuten kuuluisa kielitieteilijä J. R. Firth totesi vuonna 1935: ”Sanan koko merkitys on aina asiayhteydestä riippuvainen, eikä mitään asiayhteydestä irrallista merkityksen tutkimusta voi ottaa vakavasti.” Opimme kurssin myöhemmässä vaiheessa, miten tekstin asiayhteystietoa voidaan tallentaa kielimallinnuksen avulla.

## 🚀 Haaste

Kokeile muita harjoituksia sanapussiin ja erilaisiin datamalleihin liittyen. Voit saada inspiraatiota tästä [Kaggle-kilpailusta](https://www.kaggle.com/competitions/word2vec-nlp-tutorial/overview/part-1-for-beginners-bag-of-words)

## [Luentojälkeinen tietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/26)

## Kertaus ja itsenäinen opiskelu

Harjoittele tekstiesitysten ja sanapussitekniikoiden käyttöä [Microsoft Learnissä](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-pytorch/?WT.mc_id=academic-77998-cacaste)

## [Tehtävä: muistikirjat](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->