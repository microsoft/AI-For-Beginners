# Luonnollisen kielen käsittely

![Yhteenveto NLP-tehtävistä piirrosmuodossa](../../../../translated_images/fi/ai-nlp.b22dcb8ca4707cea.webp)

Tässä osiossa keskitymme neuroverkkojen käyttöön tehtävissä, jotka liittyvät **luonnollisen kielen käsittelyyn (NLP)**. On monia NLP-ongelmia, jotka haluamme tietokoneiden pystyvän ratkaisemaan:

* **Tekstin luokittelu** on tyypillinen tekstijonoihin liittyvä luokitteluongelma. Esimerkkejä ovat sähköpostiviestien luokitteleminen roskapostiksi tai muuksi viestiksi sekä artikkelien luokitteleminen esimerkiksi urheilu-, talous- tai politiikka-artikkeleiksi. Myös keskustelubotteja kehittäessämme meidän on usein ymmärrettävä, mitä käyttäjä halusi sanoa – tässä tapauksessa kyse on **aikomuksen luokittelusta**. Aikomuksen luokittelussa on usein käsiteltävä useita luokkia.
* **Tunnekannan analyysi** tunnistaa tekstin tunnekannan. Se voi olla luokittelutehtävä, jossa ennustetaan (esimerkiksi myönteinen tai kielteinen luokka) tai regressiotehtävä, jossa (ennustetaan jatkuva pistemäärä). **Näkökohtakohtaisessa tunnekannan analyysissä** (ABSA:ssa)tunnekanta liitetään eri näkökohtiin, esimerkiksi: *Pidin tämän ravintolan ruoasta, mutta tunnelma oli kamala*.
* **Nimettyjen entiteettien tunnistaminen** (NER) tarkoittaa tiettyjen entiteettien poimimista tekstistä. Esimerkiksi lauseessa *Minun täytyy lentää huomenna Pariisiin* sana *huomenna* viittaa päivämäärään ja *Pariisi* sijaintiin.  
* **Avainsanojen poiminta** muistuttaa NER:ää, mutta siinä poimitaan automaattisesti lauseen merkityksen kannalta tärkeät sanat ilman ennakkokoulutusta tiettyjen entiteettityyppien tunnistamiseen.
* **Tekstin klusterointi** voi olla hyödyllistä, kun haluamme ryhmitellä samankaltaisia lauseita, esimerkiksi teknisen tuen keskusteluissa esitettyjä samankaltaisia pyyntöjä.
* **Kysymyksiin vastaaminen** tarkoittaa mallin kykyä vastata tiettyyn kysymykseen. Mallille annetaan syötteeksi tekstikatkelma ja kysymys, ja sen on annettava tekstistä kohta, jossa vastaus kysymykseen on (tai joskus tuotettava vastausteksti).
* **Tekstin generointi** tarkoittaa mallin kykyä tuottaa uutta tekstiä. Sitä voidaan pitää luokittelutehtävänä, jossa ennustetaan seuraavaa kirjainta/tai sanaa jonkin *tekstikehotteen perusteella*. Edistyneet tekstigenerointimallit, joita kutsutaan suuriksi kielimalleiksi (GPT-malliperhe on yksi esimerkki; katso [oppitunti 20](./20-LangModels/README.md)), pystyvät ratkaisemaan muita NLP-tehtäviä, kuten luokittelua, tekniikalla, jota kutsutaan [kehotteiden ohjelmoinniksi](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) tai [kehotetekniikaksi](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* **Tekstin tiivistäminen** on menetelmä, jolla tietokone saadaan ”lukemaan” pitkä teksti ja tiivistämään se muutamaan lauseeseen.
* **Konekäännös** voidaan nähdä yhdistelmänä tekstin ymmärtämistä yhdellä kielellä ja tekstin tuottamista toisella kielellä.

Aluksi useimmat NLP-tehtävät ratkaistiin perinteisillä menetelmillä, kuten kieliopeilla. Esimerkiksi konekäännöksessä jäsenninohjelmilla muunnettiin lähtölause syntaksipuuksi, minkä jälkeen lauseen merkitystä kuvaavat korkeamman tason semanttiset rakenteet poimittiin puusta. Lopuksi tulos tuotettiin tämän merkityksen ja kohdekielen kieliopin perusteella. Nykyään monet NLP-tehtävät ratkaistaan tehokkaammin neuroverkoilla.

> Monet klassiset NLP-menetelmät on toteutettu [Natural Language Processing Toolkit -työkalupaketissa (NLTK)](https://www.nltk.org) Python-kirjastona. Verkossa on saatavilla erinomainen [NLTK-kirja](https://www.nltk.org/book/) , jossa käsitellään eri NLP-tehtävien ratkaisemista NLTK:n avulla.

Kurssilla keskitymme enimmäkseen neuroverkkojen käyttöön NLP:ssä ja käytämme NLTK:ta tarvittaessa.

Olemme jo oppineet käyttämään neuroverkkoja taulukkomuotoisen datan ja kuvien käsittelyyn. Näiden tietotyyppien ja tekstin keskeinen ero on se, että teksti on vaihtelevan pituinen jono, kun taas kuvien syötteen koko tiedetään etukäteen. Konvoluutioneuroverkot pystyvät poimimaan syötetystä datasta kuvioita, mutta tekstin kuviot ovat monimutkaisempia. Esimerkiksi kielto voi olla mielivaltaisen monen sanan päässä kohteesta (esim. *En pidä appelsiineista*, vrt. *En pidä noista suurista, värikkäistä ja maukkaista appelsiineista*), ja se pitäisi silti tulkita yhdeksi kuvioksi. Kielen käsittelyyn tarvitaan siis uudenlaisia neuroverkkoja, kuten *toistuvia neuroverkkoja* ja *muuntajia*.

## Kirjastojen asentaminen

PyTorchin vaatimuksia (`requirements-pytorch.txt`) ja TensorFlow'n vaatimuksia (`requirements-tf.txt`) on päivitetty nykyisiä muistikirjoja varten. Erityisesti:

* PyTorch-muistikirjoissa ei enää käytetä `torchtext`, jonka [kehitys on päättynyt](https://docs.pytorch.org/text/stable/). Niissä ladataan data ja muodostetaan sanastot kunkin oppitunnin kansiossa olevalla pienellä `nlpdata.py` apufunktiolla, ja upotuksia käsittelevän muistikirjan GloVe-vektorit tulevat lähteestä `gensim.downloader`.
* TensorFlow-muistikirjoissa käytetään Keras 3:a, ja versiot on lukittu tiedostossa [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (TensorFlow 2.21, Keras 3.15, Gensim 4). Tiedostossa ei ole Hugging Face Transformers -kirjastoa: [Transformers v5 poistaa TensorFlow-taustajärjestelmän](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax), joten TensorFlow-muuntajamuistikirjassa rakennetaan oma muuntajalohko eikä hienosäädetä Hugging Face BERT -malleja. Käytä tähän PyTorch-muistikirjaa.
* `tensorflow_text` ei sisällä Windows-paketteja, joten se asennetaan vain Linuxissa ja macOS:ssä. Mikään TensorFlow-muistikirjoista ei tarvitse sitä.
* `tensorflow-datasets` tuo moduulin `importlib_resources` , mutta määrittää sen riippuvuudeksi vain Pythonin versioille, jotka ovat vanhempia kuin 3.9. Siksi se on lueteltu sekä tässä tiedostossa että kurssin vaatimuksissa. Niissä määritetään myös PyArrow 25.0.0, jotta yhteensopivuus kurssin NumPy 1.26 -ympäristön kanssa säilyy. Juurihakemiston vaatimuksissa käytetään nyt samaa TensorFlow 2.21 -versioperhettä; vanhemmissa TensorFlow 2.17 -ympäristöissä voi ilmetä protobuf-riippuvuusristiriita (katso [troubleshoot.md](../../troubleshoot.md)).
* TensorFlow'n nimettyjen entiteettien tunnistamista käsittelevä muistikirja tarvitsee tiedoston `ner_dataset.csv` lähteestä [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus), ja se on ladattava muistikirjan kansioon.

Käytä eristettyä ympäristöä ja tarkista valitsemasi muistikirjan riippuvuudet. Näillä kahdella viitekehyksellä on erilliset vaatimuksensa.

**SUORITETTU – KATTAVASTI:** Nykyiset TensorFlow-vaatimukset asennettiin kurssin ja Binderin vaatimusten rinnalle Linux Dockerissa Python 3.11.18- ja 3.12.16-versioilla sekä NumPy 1.26.4- ja SciPy 1.13.1 -versioilla. Suoritettaessa komento repositorion juurihakemistossa `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` kaikki kahdeksan offline-tarkistusta läpäistiin. Tarkistuksiin kuuluivat muun muassa aineiston valmistelu, tokenisointi, koulutus ja mallin tallentaminen.

**SUORITETTU – PIKATARKISTUS:** Näiden vaatimusten aiemmat versiot asennettiin Python 3.13:een. Kuusi TensorFlow Datasets -muistikirjaa ja seitsemän PyTorch-muistikirjaa suoritettiin tällöin niiden kuuden ensimmäisen koodisolun läpi.

**EI SUORITETTU:** NLP-muistikirjoja ei suoritettu kokonaan uudelleen päivitetyssä ohjelmistoympäristössä. Jotkin muistikirjat lataavat aineistoja tai esikoulutettuja malleja (upotuksia käsittelevä muistikirja lataa noin 1,7 Gt), joten ne saattavat vaatia runsaasti levytilaa ja verkkoyhteyden.

> Voit kokeilla NLP:tä TensorFlow'n avulla osoitteessa [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## Huomioita PyTorch-apukoodista

PyTorch-apufunktiot varaavat aineiston sanastossa indeksin 0 täytesanoille ja indeksin 1 tuntemattomille sanoille. Jos käytät ulkoista sanastoa ilman `<unk>`, anna `unk` indeksi ja välitä se `encode` -funktiolle. Varmista myös, että mallissa on sitä vastaava upotusrivi. Raportoitu epookin häviö on eräkohtaisten skalaaristen häviöiden otospainotettu keskiarvo; sum-reduced-häviöt jaetaan esimerkkien lukumäärällä.

## Varoitus GPU:n käytöstä

Tässä osiossa koulutamme joissakin esimerkeissä melko suuria malleja.
* **Käytä GPU:lla varustettua tietokonetta**: Muistikirjat kannattaa suorittaa GPU:lla varustetulla tietokoneella, jotta suurten mallien käsittelyyn kuluu vähemmän aikaa.
* **GPU-muistin rajoitukset**: GPU:n käyttö voi johtaa tilanteisiin, joissa GPU-muisti loppuu, etenkin suuria malleja koulutettaessa.
* **GPU-muistin kulutus**: Koulutuksen aikana käytettävän GPU-muistin määrä riippuu useista tekijöistä, kuten minierän koosta.
* **Pienennä minierän kokoa**: Jos GPU-muistiin liittyy ongelmia, kokeile pienentää koodin minierän kokoa.
* **TensorFlow'n GPU-muistin vapauttaminen**: TensorFlow'n vanhemmat versiot eivät välttämättä vapauta GPU-muistia oikein, kun samassa Python-ytimessä koulutetaan useita malleja. Voit hallita GPU-muistin käyttöä tehokkaasti määrittämällä TensorFlow'n varaamaan GPU-muistia vain tarpeen mukaan.
* **Koodin lisääminen**: Voit määrittää TensorFlow'n kasvattamaan GPU-muistin varausta vain tarpeen mukaan lisäämällä muistikirjoihin seuraavan koodin:

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

Jos haluat oppia NLP:tä klassisen koneoppimisen näkökulmasta, tutustu tähän [oppituntikokonaisuuteen](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## Tässä osiossa
Tässä osiossa opimme seuraavista aiheista:

* [Tekstin esittäminen tensoreina](13-TextRep/README.md)
* [Sana upotukset](14-Embeddings/README.md)
* [Kielimallinnus](15-LanguageModeling/README.md)
* [Toistuvat neuroverkot](16-RNN/README.md)
* [Generatiiviset verkot](17-GenerativeNetworks/README.md)
* [Muuntajat](18-Transformers/README.md)
* [Nimettyjen entiteettien tunnistaminen](19-NER/README.md)
* [Esikoulutetut suuret kielimallit](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->