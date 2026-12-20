# Toistettava muistikirjojen suoritus

Tämä suoritin auttaa osallistujia osoittamaan, mitkä muistikirjan solut todella suoritettiin, käyttäen
mitä lähdekoodin versiota ja Python-ympäristöä. Se tallentaa suoritetut muistikirjakopiot
ja JSON-raportin korvaamatta lähdemuistikirjoja.

Onnistunut suoritus ei todista mallin laatua. Tarkastele oppimistavoitteita,
arviointimenetelmää ja mitattuja tuloksia suoritusraportin lisäksi.
Käännöskansiot suljetaan aina pois.

## Valmistele eristetty ympäristö

Käytä sen oppitunnin tukemaa Python-versiota, jota tarkastelet. Virtuaaliympäristö
pitää sen paketit erillään muista oppitunneista ja järjestelmäsi
Pythonista. Asenna ensin oppitunnille yhteensopivat riippuvuudet ja sitten tämän kansion
testikehikon työkalut.

Esimerkiksi PowerShellissä tietovaraston juuresta:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

Käytä asennuksiin organisaatiosi hyväksymää pakettivarastoa tai reitityskäärettä.
Älä lisää sisäisten pakettivarastojen URL-osoitteita tai tunnistetietoja vaatimustiedostoihin.
Suoritin ei asenna paketteja eikä lataa PR-koodia puolestasi.

Testikehikon työkalut eivät sisällä PyTorchia, TensorFlow'ta, tietojoukkoja tai mallipainoja.
Käytä erillistä ympäristöä kullekin yhteensopimattomalle riippuvuuspinolle. Älä yhdistä
TensorFlow- ja PyTorch-oppituntien ympäristöjä vain ajaaksesi kaikki testisarjat yhdellä
komennolla.

## Suorita koko muistikirja

Tarkista ensin muistikirjan koodi: sen suorittaminen voi ladata dataa, luoda tiedostoja
oppitunnin hakemistoon ja käyttää ympäristöäsi. Suoritin ei ole hiekkalaatikko.
Kukin muistikirja saa uuden ytimen, joka käyttää samaa Python-suoritettavaa tiedostoa kuin
suoritin, muistikirjaan tallennetusta ytimen nimestä riippumatta.

Lähdekoodin juurihakemisto voi olla tämä työkopio tai erillinen työkopio täsmälleen saman PR:n
version. Valitse uusi tuloshakemisto **tämän työkopion** ulkopuolelta:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

Käytä `--notebook` useammin kuin kerran ajaaksesi useita muistikirjoja. Vaihtoehtoisesti valitse
yksi ennalta määritetty testisarja:

| Testisarja | Lähdekoodin kattavuus | Aiheeseen liittyvä PR |
|---|---|---|
| `nlp` | Seitsemän NLP:n PyTorch-muistikirjaa, mukaan lukien GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Lightning-johdanto | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim-upotukset | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

Nämä testisarjat määrittävät polut, eivät hyväksyttyjä tai yhdistettyjä toteutuksia. Muistikirja,
jota valitussa työkopiossa ei ole, aiheuttaa nimenomaisen virheen ohittamisen sijaan.
Osoita `--root` asianmukaiseen tarkastettuun PR-työkopioon, kun testaat lisäystä.
Säilytä testikehikon komentosarja tällä haaralla ja suorita se erillistä lähdekoodia vasten:

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` on aikaraja sekunteina **kullekin solulle**, mukaan lukien koulutus-/lataus
solut. Virhe tai aikakatkaisu saa komennon päättymään nollasta poikkeavalla koodilla ja säilyttää osittain suoritetun muistikirjan. Olemassa olevia tuloshakemistoja ei koskaan ylikirjoiteta.
Muistikirjan tunnisteet, kuten
tai `skip-execution` eivät peitä virheitä. `raises-exception` Käytä savutestien tuloksia rehellisesti

## Savutesti suorittaa vain muutaman ensimmäisen ei-tyhjän koodisolun. Se voi paljastaa

tuonti- tai määritysvirheen nopeasti, mutta se ei osoita, että koulutus,
arviointi tai myöhemmät harjoitukset toimivat.
Raportissa lukee

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

, ei koskaan `smoke_passed`, vaikka muistikirja olisi lyhyempi `passed`kuin savutestin raja. Täysi suoritus ei koskaan hyväksy
. Kumpikaan tila ei `--max-cells`muokkaa huomaamatta malleja, vähennä epookkien määrää tai korvaa puuttuvia aineistoja.
Tulkitse näyttöä

## Lue

yhdessä kohdassa suoritettujen muistikirjojen kanssa `report.json` Raporteissa on Git-versio ja muutosten tilan ilmaisin, lähteen SHA-256-tiivisteet, Pythonin `notebooks/`.
suoritettavan tiedoston
versio, asennettujen pakettien versiot, pyydetty satunnaissiemen,/laite, solujen/määrät, kulunut aika, riippuvuuksien yhdenmukaisuus ja suoritusvirheet.
Suoritin tyhjentää tallennetut tulosteet ennen suoritusta, vaatii, että

läpäistään, `pip check` käyttää oletuksena CUDA-asetuksia, joissa CPU on näkyvissä, sekä alustaa Pythonin ja kaikki asennetut
NumPy
PyTorch-paketit ennen kutakin muistikirjaa. Käytä asetusta/säilyttääksesi ympäristösi `--device auto` GPU:n näkyvyyden ja
muuttaaksesi alkuperäistä satunnaissiemenlukua. Muistikirjan `--seed` koodi voi ohittaa nämä asetukset; dokumentoi sen toiminta. Pelkät satunnaissiemenet eivät
takaa samoja tuloksia eri laitteistoilla, pakettiversioilla tai tietojoukoilla.
Toistettavuutta varten käytä puhdasta työkopiota ja säilytä yhteensopiva ympäristön

määritys sekä versioinventaario. Muutosten tilan ilmaisin varoittaa, että
pelkkä commit ei riitä lähteen toistamiseen: säilytä myös tarkasteltu korjaustiedosto.
Paketti-inventaarioissa on nimet
ja versiot, ei yksityisten rekisterien URL-osoitteita./Suoritetut tulosteet ja virheilmoitukset voivat silti sisältää arkaluonteisia tietoja;
tarkista aineistot ennen niiden jakamista.
Käytä näitä lisätarkistuksia tarkasteltuihin kontribuutioihin:

Osa-alue

| Tarkasteltava näyttö onnistuneen suorituksen lisäksi | NLP-riippuvuudet |
|---|---|
| Tuettu Python-versio, puhdas riippuvuuksien ratkaisu, käytetyt todelliset mallit ja mahdolliset pois jätetyt esikoulutettujen vektorien lataukset. Muokattu tai osittainen suoritus ei ole muuttamaton täysi suoritus. | DQN |
| Koulutuksen | ja arvioinnin palkkiot, episodien määrä, siemen ja mitattu CPU-suoritusaika. Älä päättele konvergenssia siitä, ettei poikkeuksia ilmennyt./NER |
| Virheellisten | tai orpojen BIO-tunnisteiden johdonmukainen käsittely entiteettidekooderin ja arvioinnin välillä; pieni eksplisiittinen esimerkki sekä pidätetyn aineiston entiteettitason pisteet./Lightning |
| Todelliset koulutus-, validointi- ja testisilmukan kutsut; loggerin | kaaviotuloste./ei suorita testisilmukkaa. `trainer.fit(...)` Gensim |
| Vain tuntemattomia sanoja sisältävät artikkelit, tyhjä eräajo ja toisistaan riippumattomat alkuupotukset kullekin vertailulle. | Suoritin tallentaa tapahtumat; se ei automaattisesti varmista näitä |

tieteellisiä tarkistuksia eikä julista tukemattomia pakettiyhdistelmiä turvallisiksi.
Testaa testikehikko

## Suorittimen testit ajavat pieniä luotuja muistikirjoja väliaikaisissa Git-tietovarastoissa.

Muut oppituntien logiikkatestit lataavat varsinaiset määritelmät PyTorchin
johdanto- ja geneettisten algoritmien muistikirjoista käyttäen tarvittaessa kevyitä tensorien jäljitelmiä.
Ne tarvitsevat testikehikon riippuvuudet, mutta eivät ML-paketteja,
tietojoukkoja tai mallien latauksia.
Testit kattavat lähteen säilymisen, tulkin

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

työhakemiston valinnan,/uudet ytimet, näkyvät solujen virheet ja aikakatkaisut, puuttuvat muistikirjat, eksplisiittisen savutestiraportoinnin, riippuvuusristiriidat ja poissuljetut polut.
Oppituntitarkistukset kattavat parametrien
gradienttipäivitykset, N-kuningattarien backtrackingin ja
PyTorch-segmentointimallien tulosteen. Jälkimmäisessä ne lukevat/muistikirjan lähdekoodin ja tarkistavat, että mallit palauttavat raakapisteet, kuten häviöfunktio ja
maskin kynnysarvo edellyttävät. Ne eivät osoita todellista PyTorch-suoritusta tai
koulutuksen konvergenssia.
NLP-apuohjelman ja NER:n regressiotestit edellyttävät lisäksi oppitunnin riippuvuuksista NumPya,
mutta eivät PyTorchia, TensorFlow'ta, tietojoukkoja tai mallien latauksia:

Nämä lataavat varsinaiset apufunktiot ja muistikirjan valmistelun
arviointisolut.

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

Kevyet kehysjäljitelmät tarkistavat näytepainotetut häviöt, tuntemattomat/tokenit, pidätetyn aineiston lausejaot ja täytemaskit; koko kehyksen suoritus
on edelleen erillinen validointivaihe.
Nämä testit lataavat varsinaiset apufunktiot ja muistikirjan valmistelun
arviointisolut.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->