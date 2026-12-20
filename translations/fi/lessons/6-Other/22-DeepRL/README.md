# Syvävahvistusoppiminen

Vahvistusoppiminen (RL) nähdään yhtenä koneoppimisen perusparadigmoista ohjatun ja ohjaamattoman oppimisen rinnalla. Ohjatussa oppimisessa käytämme tunnettujen tulosten aineistoa, kun taas RL perustuu **tekemällä oppimiseen**. Kun näemme esimerkiksi tietokonepelin ensimmäistä kertaa, alamme pelata, vaikka emme tuntisi sääntöjä. Pian pystymme parantamaan taitojamme pelkästään pelaamalla ja mukauttamalla toimintaamme.

## [Ennakkotietovisa](https://ff-quizzes.netlify.app/en/ai/quiz/43)

RL:n toteuttamiseen tarvitsemme:

* Ympäristön **ympäristön** tai **simulaattorin** , joka määrittää pelin säännöt. Meidän pitäisi voida suorittaa kokeita simulaattorissa ja tarkkailla tuloksia.
* Jonkinlaisen **palkkiofunktion**, , joka ilmaisee, kuinka hyvin kokeemme onnistui. Jos opettelemme pelaamaan tietokonepeliä, palkkio olisi lopullinen pistemäärämme.

Agentti käyttää palkkioita toimintansa säätämiseen useiden jaksojen aikana, vaikka yksittäisten jaksojen ei tarvitse parantua. Joissakin ympäristöissä palautetta annetaan jokaisen toiminnon jälkeen, kun taas toisissa palkkiot ovat harvassa tai viivästyneitä. Yksittäinen palkkio ei aina kerro, kuinka paljon aiempi toiminto vaikutti lopputulokseen.

Vahvistusoppimisessa suoritamme yleensä monia kokeita. Jokaisessa kokeessa meidän täytyy löytää tasapaino tähän asti oppimamme optimaalisen strategian noudattamisen (**hyödyntämisen**) ja uusien mahdollisten tilojen tutkimisen (**tutkimisen**).

## Gymnasium

[Gymnasium](https://gymnasium.farama.org/) on ylläpidetty jatkoversio OpenAI Gymistä. Se tarjoaa yhteisen rajapinnan ympäristöihin, kuten CartPoleen ja Mountain Cariin; jotkin ympäristöt vaativat lisäpaketteja. Katso [peruskäyttöoppaasta](https://gymnasium.farama.org/introduction/basic_usage/) asennusohjeet.

> Alla olevissa CartPole-muistikirjoissa käytetään Gymnasiumia. Yhdessä käytetään TensorFlow'ta ja kahdessa PyTorchia. Valinnainen visualisointi vaatii paketin `classic-control` lisäosan (`pip install "gymnasium[classic-control]"`) ja näytön. Harjoittelutulokset vaihtelevat suorituksesta toiseen, ja agentti saattaa tarvita lisää harjoittelua, ennen kuin se pystyy pitämään tangon tasapainossa.

## CartPolen tasapainottaminen

Olette luultavasti kaikki nähneet moderneja tasapainottavia laitteita, kuten *Segwayn* tai *tasapainoskoottereita*. Ne pystyvät tasapainottamaan itsensä automaattisesti säätämällä pyöriään kiihtyvyysmittarilta tai gyroskoopilta saadun signaalin perusteella. Tässä osiossa opimme ratkaisemaan samankaltaisen ongelman: tangon tasapainottamisen. Se muistuttaa tilannetta, jossa sirkustaiteilija tasapainottelee tangolla kädessään – mutta tässä tangon tasapainottaminen tapahtuu vain yhdessä ulottuvuudessa.

Yksinkertaistettua tasapainotusongelmaa kutsutaan **CartPole** ongelmaksi. CartPole-ympäristössä on vaakasuora vaunu, joka voi liikkua vasemmalle tai oikealle, ja tavoitteena on pitää vaunun päällä oleva pystysuora tanko tasapainossa vaunun liikkuessa.

<img alt="a cartpole" src="../../../../../translated_images/fi/cartpole.f52a67f27e058170.webp" width="200"/>

Tämän ympäristön luomiseen ja käyttämiseen tarvitaan muutama rivi Python-koodia:

```python
import gymnasium as gym
env = gym.make("CartPole-v1")

# The seeds make this random run repeatable.
observation, info = env.reset(seed=42)
env.action_space.seed(42)
done = False
total_reward = 0
while not done:
    action = env.action_space.sample()
    observation, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    done = terminated or truncated

print(f"Total reward: {total_reward}")
env.close()
```

Jokaista ympäristöä käytetään täsmälleen samalla tavalla:
* `env.reset()` aloittaa jakson. Se palauttaa ensimmäisen havainnon ja `info` sanakirjan, jossa on lisätietoja.
* `env.step(action)` suorittaa toiminnon ja palauttaa viisi arvoa: seuraavan havainnon, palkkion, `terminated`, `truncated` sekä `info`.
  * `terminated` ilmaisee `True` tehtävän päättymisen. CartPole-ympäristössä näin käy, kun tanko kallistuu liikaa tai vaunu liikkuu liian kauas keskikohdasta.
  * `truncated` ilmaisee `True` tilanteen, jossa ulkoinen raja, kuten askelten enimmäismäärä, päättää jakson.
  * Kumpikin päättää jakson, joten jatkamme silmukassa, kunnes `terminated or truncated`.

Miksi tarvitaan kaksi lippua? Aikarajan täyttyessä tanko olisi voinut jatkaa tasapainottelua, joten oppimisalgoritmi saattaa käyttää omaa arviotaan vielä saatavissa olevasta palkkiosta. Tulevaisuuden palkkion arvioon perustuvaa oppimista, jossa ei odoteta todellisia palkkioita, kutsutaan **bootstrap-oppimiseksi**. Kaatumisen jälkeen palkkiota ei voi enää saada, joten mitään ei ole arvioitavana. Näet tämän idean uudelleen actor-critic-muistikirjoissa.

Tämä esimerkki toimii ilman näyttöä ja käyttää satunnaista politiikkaa, joten siinä ei harjoiteta agenttia. Graafista ikkunaa varten luo erillinen ympäristö, jossa on `render_mode="human"`; renderöinti vaatii yhteensopivan näytön ja classic-control-riippuvuudet.

> Monet vanhemmat opetusohjelmat on kirjoitettu `gym` paketin aiemmille versioille, joissa `step()` palauttaa neljä arvoa. Jos näet `ValueError: too many values to unpack (expected 4)`, koodi odottaa neljää arvoa; Gymnasium palauttaa viisi, kuten yllä näkyy.

Yllä olevassa esimerkissä suoritamme jokaisessa vaiheessa satunnaisen toiminnon, minkä vuoksi kokeilujakso jää hyvin lyhyeksi:

![tasapainoton CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-nobalance.gif)

RL-algoritmin tavoitteena on kouluttaa malli, niin sanottu **politiikka** &pi; joka palauttaa toiminnon annetun tilan perusteella. Politiikkaa voidaan pitää myös todennäköisyyspohjaisena: esimerkiksi kullekin tilalle *s* ja toiminnolle *a* se palauttaa todennäköisyyden &pi;(*a*|*s*) , että meidän pitäisi suorittaa toiminto *a* tilassa *s*.

## Politiikkagradienttialgoritmi

Ilmeisin tapa mallintaa politiikkaa on luoda neuroverkko, joka ottaa syötteeksi tilat ja palauttaa niitä vastaavat toiminnot (tai oikeammin kaikkien toimintojen todennäköisyydet). Se muistuttaisi tavallista luokittelutehtävää, mutta siinä on merkittävä ero: emme tiedä etukäteen, mitä toimintoja kussakin vaiheessa pitäisi valita.

Tässä ideana on arvioida näitä todennäköisyyksiä. Laskemme jokaiselle vaiheelle **diskontatun tuoton**: , joka on kyseisen vaiheen palkkio lisättynä tulevilla palkkioilla, joita painotetaan peräkkäisillä potensseilla luvusta &gamma; (esimerkiksi 0,99). Siksi kauempana tulevaisuudessa saatavien palkkioiden paino on pienempi kyseisen vaiheen näkökulmasta. Politiikan päivitys kasvattaa suurempiin tuottoihin liittyvien toimintojen todennäköisyyttä.

> Lue lisää politiikkagradienttialgoritmista ja katso se käytännössä [esimerkkimuistikirjasta](CartPole-RL-TF.ipynb).

## Actor-critic-algoritmi

Politiikkagradienttimenetelmän parannettua versiota kutsutaan nimellä **actor-critic**. Sen keskeinen ajatus on kouluttaa neuroverkko palauttamaan kaksi asiaa:

* Politiikka, joka määrittää valittavan toiminnon. Tätä osaa kutsutaan **actoriksi**
* Arvio kokonaispalkkiosta, jonka voimme saada tässä tilassa – tätä osaa kutsutaan **criticiksi**.

Toisin kuin [GANin](../../4-ComputerVision/10-GANs/README.md)vastakkaiset roolit, actor ja critic toimivat yhteistyössä: critic arvioi odotetun tuoton ja auttaa actorin kouluttamisessa. Niillä voi olla yhteisiä verkkokerroksia.

Koska tiedämme sekä todelliset kumulatiiviset palkkiot että criticin kokeen aikana palauttamat tulokset, niiden välisen eron minimoivan häviöfunktion rakentaminen on suhteellisen helppoa. Näin saamme **critic-häviön**. Voimme laskea **actor-häviön** käyttämällä samaa lähestymistapaa kuin politiikkagradienttialgoritmissa.

Kun jokin näistä algoritmeista on suoritettu, voimme odottaa CartPolen käyttäytyvän näin:

![tasapainottava CartPole](../../../../../lessons/6-Other/22-DeepRL/images/cartpole-balance.gif)

## Arvopohjainen vahvistusoppiminen: syvät Q-verkot (DQN)

Politiikkagradienttimenetelmät, actor-critic mukaan lukien, oppivat **politiikan** suoraan. Toisessa vahvistusoppimisalgoritmien ryhmässä opitaan, kuinka **arvokas** kukin toiminto on, ja politiikka johdetaan näistä arvoista.

Keskeinen käsite on **Q-funktio** (Q tarkoittaa sanaa *laatu*). *Q*(*s*, *a*) on diskontattu kokonaispalkkio, jonka odotamme saavavamme, jos suoritamme toiminnon *a* tilassa *s*, ja jatkamme sitten pelaamista mahdollisimman hyvin. Jos tietäisimme *Q:n*, politiikan valinta olisi yksinkertaista: jokaisessa tilassa valitsisimme vain toiminnon, jolla on korkein arvo:

```
π(s) = argmax over a of Q(s, a)
```

> ✅ Actor-critic-osiossa *critic* arvioi tilan **arvoa** *V*(*s*). Q-funktio on samankaltainen, mutta se arvioi **tila-toimintoparin**, arvoa, minkä ansiosta voimme valita toimintojen välillä ilman erillistä actoria.

### Bellmanin yhtälö

Q-funktiolla on hyödyllinen rekursiivinen ominaisuus. Toiminnon *a* suorittamisen arvo tilassa *s* on välitön palkkio *r* sekä seuraavan tilan parhaan toiminnon diskontattu arvo *s'*:

```
Q(s, a) = r + γ · max over a' of Q(s', a')
```

Tässä &gamma; on sama diskonttaustekijä, jota käytimme politiikkagradienteissa. Perinteinen **Q-oppiminen** tallentaa *Q:n* taulukkoon (yhden rivin kutakin tilaa ja yhden sarakkeen kutakin toimintoa kohden) ja siirtää toistuvasti kutakin merkintää kohti tämän yhtälön oikeaa puolta. Oppimisnopeus &alpha; määrää kunkin päivityksen suuruuden:

```
Q(s, a) ← Q(s, a) + α · ( r + γ · max over a' of Q(s', a') - Q(s, a) )
```

Taulukko toimii vain, kun tiloja on vähän. CartPole-ympäristössä tila koostuu neljästä jatkuvasta luvusta, joten mahdollisia tiloja on äärettömän monta. Syvän Q-verkon **Deep Q-Network (DQN)** ideana on korvata taulukko neuroverkolla, joka ottaa syötteeksi tilan ja palauttaa jokaiselle toiminnolle yhden Q-arvon (CartPole-ympäristössä kaksi arvoa: ”työnnä vasemmalle” ja ”työnnä oikealle”). Verkkoa koulutetaan regressiomallin tavoin, ja kohdearvo saadaan Bellmanin yhtälöstä:

```
target = r + γ · max over a' of Q_target(s', a')      (just r if terminated, but still bootstrap if only time-limit truncated)
loss   = smooth_l1_loss(Q(s, a), target)
```

Muistikirjassa käytetään **Huber-häviötä** (`smooth_l1_loss` sen oletuskynnyksellä 1): pienillä virheillä häviö on neliöllinen ja suurilla lineaarinen, joten yksittäiset suuret virheet vaikuttavat vähemmän kuin neliövirhettä käytettäessä. Vain `terminated` päättää tulevan palkkion huomioimisen. Aikarajan katkaisu päättää jakson silmukan, mutta mahdollistaa silti bootstrap-arvon laskemisen viimeisestä havainnosta.

### DQN:n toimivuutta parantavia niksejä

Verkon kouluttaminen sen omien ennusteiden avulla on epävakaata, koska kohde muuttuu jatkuvasti oppimisen aikana ja koska saman jakson peräkkäiset vaiheet ovat vahvasti korreloituneita (toisin kuin tavallisen aineiston satunnaisesti sekoitetut esimerkit). DQN-algoritmi, jonka teki tunnetuksi [DeepMindin tulokset Atari-peleissä](https://www.nature.com/articles/nature14236), käyttää kolmea keinoa tämän ongelman ratkaisemiseen:

* **Toistopuskuri**. Tallennamme jokaisen siirtymän (*s*, *a*, *r*, *s'*, *päättynyt*) suureen muistiin ja koulutamme verkkoa sen satunnaisilla pienillä erillä. Tämä vähentää erän esimerkkien keskinäistä korrelaatiota ja mahdollistaa kunkin kokemuksen käyttämisen uudelleen useita kertoja.
* **Kohdeverkko**. Pidämme verkosta toista kopiota, jota käytetään vain kohdearvojen laskemiseen, ja päivitämme sitä hitaasti (kopioimalla painot silloin tällöin tai sekoittamalla niitä hieman mukaan jokaisessa vaiheessa). Kohde pysyy jonkin aikaa muuttumattomana, mikä vakauttaa regressio-ongelmaa huomattavasti.
* **&epsilon;-ahne tutkiminen**. Todennäköisyydellä &epsilon; valitsemme satunnaisen toiminnon; muuten valitsemme toiminnon, jolla on korkein Q-arvo. Aloitamme arvolla &epsilon; lähellä yhtä (enimmäkseen **tutkimista**) ja vähennämme sitä vähitellen (yhä enemmän **hyödyntämisen**), mikä vastaa juuri tasapainoa, josta puhuimme tämän oppitunnin alussa.

### Arvopohjaisten ja politiikkapohjaisten menetelmien vertailu

| | **Arvopohjaiset** (Q-oppiminen, DQN) | **Politiikkapohjaiset** (Politiikkagradientit, actor-critic) |
|---|---|---|
| Mitä verkko oppii | Kunkin toiminnon Q-arvon | Kunkin toiminnon todennäköisyyden (ja actor-criticissä myös tilan arvon) |
| Miten toiminto valitaan | Korkein Q-arvo (politiikka on *implisiittinen*) | Otos politiikkaverkosta (politiikka on *eksplisiittinen*) |
| Toiminta-avaruus | Vain diskreetit toiminnot (toiminnoista on etsittävä maksimi) | Diskreetit tai jatkuvat |
| Tutkiminen | &epsilon;-ahne menetelmä, lisättävä käsin | Perustuu politiikan omaan satunnaisuuteen |
| Datan uudelleenkäyttö | Runsasta – vanhoista kokemuksista on yhä hyötyä (toistopuskuri) | Vähäistä – tavallisesti kutakin kokemusta käytetään yhdessä päivityksessä |
| Tyypillinen heikkous | Voi olla epävakaa ja herkkä hyperparametreille | Suuri varianssi; tarvitaan monta jaksoa |

**Minkä niistä valitsisit?** DQN soveltuu pieneen joukkoon diskreettejä toimintoja, kuten CartPole-vaunun työntämiseen vasemmalle tai oikealle. Jatkuvien toimintojen, kuten robotin nivelen vääntömomentin, kohdalla kannattaa harkita jatkuville toiminnoille suunniteltua politiikkagradientti- tai actor-critic-menetelmää. Taulukko kuvaa näiden menetelmien alkeistoteutuksia, ei kaikkia niiden muunnelmia.

## ✍️ Harjoitukset: politiikkagradientit, actor-critic ja DQN

Jatka opiskelua seuraavissa muistikirjoissa:

* [RL TensorFlow'lla](CartPole-RL-TF.ipynb)
* [RL PyTorchilla](CartPole-RL-PyTorch.ipynb)
* [Syvä Q-verkko (DQN) PyTorchilla](CartPole-DQN-PyTorch.ipynb)

### DQN-suoritustietue

**SUORITETTU KOKONAAN, 12. joulukuuta 2026:** Kaikki 11 koodisolua suoritettiin uudessa Linux Docker -säilössä ilman verkkoyhteyttä käyttäen Python 3.12.16:ta ja PyTorch 2.15.0+cu132:ta (Vain suoritin), Gymnasium 1.4.0:aa, NumPy 1.26.4:ää ja Matplotlib 3.9.4:ää. Säilön käyttö oli rajoitettu kahteen suoritinydimeen; PyTorch käytti yhtä suoritinsäiettä. Satunnaissiemenellä 0 tehty harjoittelu suoritti kaikki 400 jaksoa ja 46 301 ympäristöaskelta. Harjoittelun seinäkelloaika oli 83,2 sekuntia; koko muistikirjan suoritus kesti 89,688 sekuntia.

Valitun tarkistuspisteen paras 20 jakson harjoittelukeskiarvo oli 282,4. Kymmenessä erillisessä arviointijaksossa (siemenillä 10000–10009), ahne politiikka sai keskimääräiseksi palkkioksi 277,6, keskihajonnaksi 60,3 ja vaihteluväliksi 188–420. 50 jakson satunnaisvertailutaso (siemenillä 10000–10049) sai keskimäärin 20,2, keskihajonnan ollessa 8,0 ja vaihteluvälin 9–50. Muistikirja sisältää todelliset tulosteet ja harjoittelukaavion. Tämä ajoitus suoriutui satunnaistoimintoja paremmin, mutta ei **ratkaissut** CartPolea sen 500 askeleen rajalla.

**EI SUORITETTU:** GPU-suoritus, vuorovaikutteinen renderöinti, muut käyttöjärjestelmät ja valinnaiset haastetehtävät. Nämä tulokset kuvaavat yhtä harjoittelusiementä, eivät luotettavuutta eri siemenillä tai takuuta toimivuudesta toisella tietokoneella.

## Muita RL-tehtäviä

Vahvistusoppiminen on nykyään nopeasti kasvava tutkimusala. Esimerkkejä kiinnostavista vahvistusoppimisen sovelluksista ovat:

* Tietokoneen opettaminen pelaamaan **Atari-pelejä**. Agentti voi käyttää ruutukuvia havaintoina ja CNN-verkkoa ominaisuuksien poimimiseen; ympäristö antaa palkkion. Atari-ympäristöt vaativat erillisen `ale-py` paketin; katso [Arcade Learning Environmentin asennusopas](https://ale.farama.org/getting-started/).
* Tietokoneen opettaminen pelaamaan lautapelejä, kuten shakkia ja Go:ta. Vuonna 2017 **AlphaZero** oppi shakkia, shogia ja Go:ta alusta alkaen pelaamalla itseään vastaan ja kehittymällä jokaisella askeleella.
* Teollisuudessa vahvistusoppimista käytetään simulaatioon perustuvien ohjausjärjestelmien luomiseen. Microsoftin Project Bonsai kehitettiin tätä varten, mutta se ei ole enää saatavilla (sen tuotesivu on poistettu).

## Yhteenveto

Olemme esitelleet kolme tapaa kouluttaa agentteja palkkioiden avulla: politiikkagradientit, actor-critic-oppimisen ja Deep Q-Networks-menetelmät. Tulokset riippuvat ympäristöstä, algoritmista ja satunnaistekijöistä, joten harjoittelukerta ei aina onnistu. Se on vahvistusoppimisessa normaalia, ja uudelleen yrittäminen pidemmällä harjoittelulla tai muilla asetuksilla kuuluu työhön.

Arvioidaksesi agenttia oikeudenmukaisesti:

* Kirjaa käyttämäsi kirjastoversiot, hyperparametrit, ympäristö ja satunnaissiemenet.
* Testaa koulutettua politiikkaa erillisissä jaksoissa käyttäen siemeniä, joita et käyttänyt harjoittelussa.
* Vertaa sitä agenttiin, joka valitsee toimintoja satunnaisesti.
* Raportoi tuottojen keskiarvo ja hajonta useiden jaksojen ja harjoittelukertojen perusteella, älä vain parasta tulosta.

Siementen avulla ajon toistaminen on helpompaa, mutta tulokset voivat silti vaihdella eri laitteistoilla tai ohjelmistoilla.

Tämä on vasta RL-matkasi alkua. Alla oleva haaste ja tehtävä tarjoavat harjoitusta, ja erillinen kurssi on paras tapa syventyä aiheeseen.

## 🚀 Haaste

Tutustu kohdassa ”Muita RL-tehtäviä” lueteltuihin sovelluksiin ja kokeile toteuttaa niistä yksi!

## [Luentokysely](https://ff-quizzes.netlify.app/en/ai/quiz/44)

## Kertaus ja itsenäinen opiskelu

Lue lisää klassisesta vahvistusoppimisesta kurssillamme [Machine Learning for Beginners Curriculum](https://github.com/microsoft/ML-For-Beginners/blob/main/8-Reinforcement/README.md).

Katso [tämä hieno video](https://www.youtube.com/watch?v=qv6UVOQ0F44) jossa kerrotaan, miten tietokone voi oppia pelaamaan Super Mariota.

## Tehtävä: [Kouluta Mountain Car](lab/README.md)

Tämän tehtävän tavoitteena on kouluttaa agentti toisessa Gymnasium-ympäristössä: [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->