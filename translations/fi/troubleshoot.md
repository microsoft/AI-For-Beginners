# AI-For-Beginners-vianmääritysopas

Tämä opas auttaa ratkaisemaan yleisiä ongelmia, joita kohdataan [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) -tietovarastoa käytettäessä tai siihen osallistuttaessa. Jokaisesta ongelmasta kerrotaan sen tausta, oireet ja syyt sekä annetaan vaiheittaiset ratkaisuohjeet.

---

## Sisällysluettelo

- [Yleiset ongelmat](#general-issues)
- [Asennusongelmat](#installation-issues)
- [Määritysongelmat](#configuration-issues)
- [Muistikirjojen suorittaminen](#running-notebooks)
- [Suorituskykyongelmat](#performance-problems)
- [Oppikirjasivuston ongelmat](#textbook-website-problems)
- [Osallistumiseen liittyvät ongelmat](#contributing-issues)
- [Usein kysytyt kysymykset](#faq)
- [Ohjeen saaminen](#getting-help)

---

## Yleiset ongelmat

### 1. Tietovaraston kloonaus ei onnistu oikein

**Tausta:** Kloonaamalla voit kopioida tietovaraston omalle koneellesi.

**Oireet:**
- Virhe: `fatal: repository not found`
- Virhe: `Permission denied (publickey)`

**Mahdolliset syyt:**
- Tietovaraston URL-osoite on virheellinen
- Käyttöoikeudet eivät riitä
- SSH-avaimia ei ole määritetty

**Ratkaisut:**
1. **Tarkista tietovaraston URL-osoite.**  
   Käytä HTTPS-osoitetta:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **Siirry HTTPS-yhteyteen, jos SSH ei toimi.**  
   Jos näet `Permission denied (publickey)`, käytä yllä olevaa HTTPS-linkkiä SSH:n sijaan.
3. **Määritä SSH-avaimet (valinnainen).**  
   Jos haluat käyttää SSH:ta, noudata [GitHubin SSH-opasta](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## Asennusongelmat

### 2. Python-ympäristöongelmat

**Tausta:** Tietovarasto käyttää Pythonia ja useita kirjastoja.

**Oireet:**
- Virhe: `ModuleNotFoundError: No module named '<package>'`
- Tuo-operaatioihin liittyviä virheitä suoritettaessa skriptejä tai muistikirjoja

**Mahdolliset syyt:**
- Riippuvuuksia ei ole asennettu
- Väärä Python-versio

**Ratkaisut:**
1. **Määritä virtuaaliympäristö.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **Asenna riippuvuudet.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Tarkista Python-versio.**  
   Käytä Python-versiota 3.11 tai 3.12. Keras 3.15 ja Transformers 5.27 edellyttävät Python-versiota 3.11 tai uudempaa. Kurssin NumPy 1.26-, SciPy 1.13- ja pandas 2.2.2 -versiorajaukset eivät tarjoa valmiita paketteja Pythonin versiolle 3.13 tai uudemmille, vaikka uudemmat TensorFlow-versiot tukevat niitä.
   ```bash
   python --version
   ```

### 3. Jupyteria ei ole asennettu

**Tausta:** Muistikirjat ovat keskeinen oppimisresurssi.

**Oireet:**
- Virhe: `jupyter: command not found`
- Muistikirjat eivät käynnisty

**Mahdolliset syyt:**
- Jupyteria ei ole asennettu

**Ratkaisut:**
1. **Asenna Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   tai jos käytät Anacondaa:
   ```bash
   conda install notebook
   ```
2. **Käynnistä Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. Riippuvuuksien versioristiriidat

**Tausta:** Projektit voivat lakata toimimasta, jos pakettien versiot eivät täsmää.

**Oireet:**
- Virheitä tai varoituksia yhteensopimattomista versioista

**Mahdolliset syyt:**
- Vanhat tai keskenään ristiriitaiset Python-paketit

**Ratkaisut:**
1. **Asenna puhtaaseen ympäristöön.**  
   Poista vanha venv/- tai conda-ympäristö ja luo uusi.
2. **Käytä täsmällisiä versioita.**  
   Suorita aina:
   ```bash
   pip install -r requirements.txt
   ```
   Jos tämä ei onnistu, asenna puuttuvat paketit manuaalisesti README-tiedoston ohjeiden mukaan.
3. **`No module named 'importlib_resources'` kun muistikirja kutsuu `tfds.load`.**
   `tensorflow-datasets` tämä paketti tuodaan, mutta se määritetään vain Python-versioille, jotka ovat vanhempia kuin 3.9. Sekä päivitetyt kurssivaatimukset että NLP:n TensorFlow-vaatimukset sisältävät sen. Asenna nämä vaatimukset uudelleen tai suorita:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` kun tuot `tensorflow_datasets`.**
   Vanhemmissa kurssiympäristöissä käytettiin TensorFlow 2.17:ää, joka piti protobuf-version alle 5:n ja oli ristiriidassa uudempien TensorFlow Datasets -metatietojen kanssa. Luo uusi ympäristö päivitettyjen `requirements.txt`avulla sen sijaan, että päivittäisit vain protobufin. TensorFlow pysyy nyt versiossa 2.21, jotta se vastaa Binderin `tensorflow-text==2.21.1`versiota; myös erilliset NLP-vaatimukset pitävät `tf-keras` versiona 2.21. Älä päivitä näistä toista yksinään versioon 2.22.
5. **`ValueError: NoneType copy mode not allowed` Keras-mallia tallennettaessa.**
   Keras 3.16 välittää `copy=None` NumPylle painoja tallennettaessa, mutta kurssin NumPy 1.26 ei tue kyseistä argumentin arvoa. Vaatimuksissa on kiinnitetty Keras versioon 3.15, joka tallentaa ja lataa mallit uudelleen NumPy 1.26:n kanssa. Asenna päivitetyt vaatimukset uudelleen sen sijaan, että muuttaisit NumPy-versiota olemassa olevassa kurssiympäristössä.

---

## Määritysongelmat

### 5. Ympäristömuuttujia ei ole asetettu

**Tausta:** Jotkin moduulit saattavat edellyttää avaimia, tunnuksia tai määritysasetuksia.

**Oireet:**
- Virhe: `KeyError` tai varoituksia puuttuvista määrityksistä

**Mahdolliset syyt:**
- Pakollisia ympäristömuuttujia ei ole asetettu

**Ratkaisut:**
1. **Tarkista, onko käytettävissä `.env.example` tai vastaavia tiedostoja.**
2. **Luo `.env` tiedosto ja täytä siihen tarvittavat arvot.**
3. **Aseta ympäristömuuttujat ja käynnistä sitten pääte tai IDE uudelleen.**

---

## Muistikirjojen suorittaminen

### 6. Muistikirja ei avaudu tai suoritu

**Tausta:** Jupyter-muistikirjat on määritettävä oikein.

**Oireet:**
- Muistikirja ei käynnisty
- Selain ei avaudu automaattisesti

**Mahdolliset syyt:**
- Jupyteria ei ole asennettu
- Selaimen määritysongelmat

**Ratkaisut:**
1. **Asenna Jupyter (katso yllä oleva Asennusongelmat-osio).**
2. **Avaa muistikirjat manuaalisesti.**
   - Kopioi URL-osoite päätteestä (esim. `http://localhost:8888/?token=...`) ja liitä se selaimeen.

### 7. Ydin kaatuu tai jumiutuu

**Tausta:** Muistikirjojen ytimet voivat kaatua resurssirajoitusten tai koodivirheiden vuoksi.

**Oireet:**
- Ydin pysähtyy tai käynnistyy toistuvasti uudelleen
- Muisti loppuu -virheitä

**Mahdolliset syyt:**
- Suuret tietojoukot
- Yhteensopimaton koodi tai paketit

**Ratkaisut:**
1. **Käynnistä ydin uudelleen.**  
   Käytä Jupyterin ”Käynnistä ydin uudelleen” -painiketta.
2. **Tarkista muistin käyttö.**  
   Sulje tarpeettomat sovellukset.
3. **Suorita muistikirjoja pilvialustoilla.**  
   Käytä [Google Colabia](https://colab.research.google.com/) tai [Azure Machine Learningin muistikirjoja](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## Suorituskykyongelmat

### 8. Muistikirjat toimivat hitaasti

**Tausta:** Jotkin tekoälytehtävät vaativat paljon muistia ja prosessoritehoa.

**Oireet:**
- Hidas suoritus
- Kannettavan tietokoneen tuuletin käy kovalla

**Mahdolliset syyt:**
- Suuret tietojoukot tai mallit
- Järjestelmäresurssien rajallisuus

**Ratkaisut:**
1. **Käytä pilvialustaa.**
   - Lataa muistikirja Colabiin tai suorita se Azure Machine Learningin muistikirjoissa.
2. **Pienennä tietojoukon kokoa.**
   - Käytä harjoitteluun näytedata-aineistoa.
3. **Sulje tarpeettomat ohjelmat.**
   - Vapauta järjestelmän RAM-muistia.

### 9. TensorFlow-muistikirja näyttää juuttuvan konvoluutioon

**Tausta:** TensorFlow voi käyttää Intelin oneDNN-kirjastoa joidenkin suoritinoperaatioiden nopeuttamiseen. Se on oletusarvoisesti käytössä, ja TensorFlow tulostaa käynnistyessään rivin, joka alkaa `oneDNN custom operations are on` -merkkijonolla.

**Oireet:**
- Solu, joka suorittaa konvoluutioverkkoa suorittimella – esimerkiksi VGG16:n ensimmäinen ennuste `AdversarialCat_TF` siirto-oppimista käsittelevän oppitunnin muistikirjassa – kestää useita minuutteja, vaikka käytössä on vain yksi tai kaksi suoritinydintä
- Sama solu valmistuu toisella tietokoneella muutamassa sekunnissa

**Mahdolliset syyt:**
- Yhdellä mittaamallamme Windows-tietokoneella TensorFlow 2.22.0 käytti VGG16:n ensimmäiseen ennusteeseen oletusasetuksella 281 sekuntia ja oneDNN:n ollessa poissa käytöstä 0,5 sekuntia. Emme tiedä, mihin suorittimiin ja TensorFlow-versioihin tämä vaikuttaa, joten kokeile tätä tarvittaessa, mutta älä pidä sitä yleisenä sääntönä.
- Hidas ensimmäinen tuonti tai yhä latautuva malli. Kyseessä on eri ongelma: odota ensin, että lataus valmistuu.

**Ratkaisut:**
1. **Pysäytä muistikirja ja käynnistä ydin uudelleen.**
2. **Poista oneDNN käytöstä ennen TensorFlown tuontia.** Lisää nämä rivit ensimmäiseen soluun ennen ensimmäistä `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   Jos TensorFlow on jo tuotu tähän ytimeen, käynnistä ydin ensin uudelleen, sillä asetus luetaan vain kerran.
3. **Anna asetuksen olla, jos muistikirjasi toimivat normaalilla nopeudella.** Nämä kaksi asetusta suorittavat laskutoimitukset eri järjestyksessä, joten näkemäsi luvut voivat poiketa hieman.

---

## Oppikirjasivuston ongelmat

### 10. Lukua ei ladata

**Tausta:** Verkko-oppikirjassa näytetään oppitunteja ja lukuja.

**Oireet:**
- Luku (esim. Transformers/BERT) puuttuu tai ei avaudu

**Tunnettu ongelma:**  
- [Ongelma #303](https://github.com/microsoft/AI-For-Beginners/issues/303): ”18 Transformers. BERT. can't be opened on the textbook website.” Syynä tiedostonimen virhe (`READMEtransformers.md` eikä `README.md`).

**Ratkaisut:**
1. **Tarkista tiedostojen uudelleennimeämiseen liittyvät virheet.**  
   Jos osallistut projektiin, varmista, että lukujen tiedostojen nimet ovat `README.md`.
2. **Ilmoita puuttuvista tiedostoista.**  
   Avaa GitHub-ongelma ja lisää luvun nimi sekä virheen tiedot.

---

## Osallistumiseen liittyvät ongelmat

### 11. Pull-pyyntöä ei hyväksytä tai koonti epäonnistuu

**Tausta:** Osallistumisten on läpäistävä testit ja noudatettava ohjeita.

**Oireet:**
- Pull-pyyntö hylätään
- CI/CD-putken virheet

**Mahdolliset syyt:**
- Testit epäonnistuvat
- Koodauskäytäntöjä ei noudateta

**Ratkaisut:**
1. **Lue osallistumisohjeet.**
   - Noudata tietovaraston [CONTRIBUTING.md-tiedoston](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **ohjeita.**
3. **Suorita testit paikallisesti ennen muutosten lähettämistä.**

---

## Usein kysytyt kysymykset

### Mistä löydän apua tiettyihin moduuleihin?
- Jokaisella moduulilla on yleensä oma README-tiedostonsa. Aloita siitä, niin löydät asennus- ja käyttöohjeita.

### Miten ilmoitan virheestä tai pyydän uutta ominaisuutta?
- [Avaa GitHub-ongelma](https://github.com/microsoft/AI-For-Beginners/issues/new) ja kuvaile ongelma selkeästi sekä kerro, miten sen voi toistaa.

### Voinko pyytää apua, jos ongelmaani ei ole lueteltu?
- Kyllä! Etsi ensin olemassa olevista ongelmailmoituksista. Jos et löydä ongelmaasi, luo uusi ilmoitus.

---

## Ohjeen saaminen

- **Tarkista ongelmat:** [GitHub-ongelmat](https://github.com/microsoft/AI-For-Beginners/issues)
- **Esitä kysymyksiä:** Käytä GitHub Discussions -keskusteluja tai avaa ongelmailmoitus.
- **Yhteisö:** Katso tietovaraston linkeistä keskustelupalstan/foorumin vaihtoehdot.

---

_Päivitetty viimeksi: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->