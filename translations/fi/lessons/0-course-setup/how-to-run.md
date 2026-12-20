# Kuinka koodi suoritetaan

Tämä opetuskokonaisuus sisältää paljon suoritettavia esimerkkejä ja harjoituksia, joita haluat ehkä ajaa. Tätä varten sinun on voitava suorittaa Python-koodia tämän opetuskokonaisuuden osana toimitettavissa Jupyter-muistikirjoissa. Koodin suorittamiseen on useita vaihtoehtoja:

## Suorittaminen paikallisesti tietokoneellasi

Jotta voit suorittaa koodin paikallisesti tietokoneellasi, tarvitset Python-asennuksen. Yksi suositus on asentaa **[miniconda](https://conda.io/en/latest/miniconda.html)** – se on melko kevyt asennus, joka tukee `conda` paketinhallintaa eri Python **virtuaaliympäristöille**.

Kun olet asentanut minicondan, kloonaa repositorio ja luo tälle kurssille käytettävä virtuaaliympäristö:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

Kurssilla käytetään TensorFlow 2.21:tä sekä NumPy 1.26:ta, SciPy 1.13:a ja pandas 2.2.2:ta. Tiedosto `environment.yml` lukitsee Python 3.12:n, ja Binder-ympäristö käyttää versiota 3.11. Jos luot sen sijaan oman ympäristösi, käytä Python 3.11:tä tai 3.12:ta, jotta kaikki lukitut paketit voidaan asentaa yhdessä.

Joissakin oppitunneissa käytetään TensorFlow'n tai PyTorchin muita versioita, ja muutamissa tästä mainitaan README-tiedostossa tai muistikirjassa. Lue tällainen huomautus ennen lisäpakettien asentamista. Jos oppitunti tarvitsee eri versioita, luo sille erillinen ympäristö sen sijaan, että päivittäisit paketteja ympäristössä `ai4beg`.

> **Windows-huomautus**: Jos ympäristön luominen epäonnistuu asennettaessa `gdk-pixbuf` ja näyttöön tulee virheilmoitus `UnicodeDecodeError` jossa mainitaan `gbk` -koodekki, ota Pythonin UTF-8-tila käyttöön päätteessä ja yritä uudelleen. Käytä käyttämällesi päätteelle sopivaa syntaksia:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Komentokehote (`cmd.exe`) tai Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, myös Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> Jos epäonnistunut yritys jätti `ai4beg` ympäristön jäljelle, poista se käytöstä ja poista kyseinen ympäristö ennen uutta yritystä. Käytä `conda deactivate` ensin, jos jokin ympäristö on aktiivinen:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Visual Studio Coden käyttö Python-laajennuksen kanssa

Avaa opetuskokonaisuus ohjelmassa [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) ja käytä sen [Python-laajennusta](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) sekä [Jupyter-laajennusta](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

Avaa muistikirja ja valitse **Select Kernel** sen oikeasta yläkulmasta valitaksesi
oman `ai4beg` ympäristösi. Ydin on Python-prosessi, joka suorittaa muistikirjan
soluja; oikean ytimen valitseminen tuo asentamasi paketit käyttöön.
Katso [VS Coden muistikirjaopasta](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) jos ympäristö ei näy.

> **Huomautus**: Jos VS Code ehdottaa, että avaat repositorion uudelleen kontissa, kieltäydy tästä, jotta voit käyttää paikallista Python-asennusta. 

### Jupyterin käyttö selaimessa

Voit käyttää Jupyter Notebookia tai JupyterLabia myös selaimessa omalla tietokoneellasi.
Molemmat tarjoavat vuorovaikutteisen ympäristön muistikirjan solujen muokkaamiseen ja suorittamiseen.

Käynnistä Jupyter paikallisesti aktivoimalla ympäristösi komennolla `conda activate ai4beg`, siirtymällä kurssin hakemistoon ja suorittamalla:

```bash
jupyter notebook
```
tai
```bash
jupyter lab
```
Sen jälkeen voit siirtyä mihin tahansa `.ipynb` tiedostoon, avata sen ja aloittaa työskentelyn.

Suorita solut ylhäältä alas uudessa ytimessä, kun tarkistat esimerkkiä. Vanhat tulosteet eivät kerro, toimiiko nykyinen koodi. Tarkista koodi ennen sen suorittamista äläkä avaa muistikirjoja tai ladattuja malleja lähteistä, joihin et luota.

> **Avustajille**: muistikirjojen testaamista ja tulosten tallentamista varten katso [muistikirjojen suorituksen opas](../../etc/notebook-tests/README.md).

### Suorittaminen kontissa

Yksi vaihtoehto Pythonin asentamiselle on suorittaa koodi kontissa. Koska repositoriossamme on erityinen `.devcontainer` kansio, jossa määritellään, miten tälle repositoriolle muodostetaan kontti, VS Code tarjoaa mahdollisuuden avata koodi uudelleen kontissa. Tämä edellyttää Dockerin asentamista ja on myös monimutkaisempaa, joten suosittelemme tätä kokeneemmille käyttäjille.

## Suorittaminen pilvessä

Jos et halua asentaa Pythonia paikallisesti ja sinulla on käytettävissäsi pilvipalveluresursseja, hyvä vaihtoehto on suorittaa koodi pilvessä. Voit tehdä tämän usealla tavalla:

* Käyttämällä **[GitHub Codespaces](https://github.com/features/codespaces)**, joka on sinulle GitHubissa luotu virtuaaliympäristö, johon pääsee VS Code -selainkäyttöliittymän kautta. Jos sinulla on Codespaces käytettävissäsi, napsauta vain repositoriossa olevaa **Code** painiketta, käynnistä codespace ja pääset nopeasti alkuun.
* Käyttämällä **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) tarjoaa maksuttomia pilvipalveluresursseja, joiden avulla voit kokeilla GitHubissa olevaa koodia. Etusivulla on painike, jolla repositorion voi avata Binderissa. Tämä vie sinut nopeasti Binder-sivustolle, joka luo taustalla kontin ja käynnistää sinulle vaivattomasti Jupyter-verkkokäyttöliittymän.

> **Huomautus**: Binder estää pääsyn joihinkin verkkoresursseihin, joten muistikirjat, jotka lataavat malleja tai tietojoukkoja, eivät ehkä toimi siellä. Käytä sen sijaan yhteensopivaa paikallista ympäristöä tai pilvipalvelua, johon sinulla on pääsy, äläkä yritä kiertää rajoituksia. Binderin laskentaresurssit ovat myös rajalliset, joten koulutus voi olla myöhemmissä oppitunneissa hidasta.

## Suorittaminen pilvessä GPU:ta käyttäen

Jotkin tämän opetuskokonaisuuden myöhemmistä oppitunneista hyötyisivät huomattavasti GPU-tuesta. Esimerkiksi mallien koulutus voi muuten olla tuskastuttavan hidasta. Käytettävissäsi on muutamia vaihtoehtoja, etenkin jos sinulla on pääsy pilvipalveluihin joko [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)-palvelun tai oppilaitoksesi kautta:

* Luo [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) ja muodosta siihen yhteys Jupyterin kautta. Voit sitten kloonata repositorion suoraan koneelle ja aloittaa opiskelun. NC-sarjan virtuaalikoneissa on GPU-tuki.

> **Huomautus**: Jotkin tilaukset, kuten Azure for Students, eivät tarjoa GPU-tukea automaattisesti. Sinun on ehkä pyydettävä lisää GPU-ytimiä teknisen tuen pyynnöllä.

* Luo [Azure Machine Learning -työtila](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) ja käytä sitten sen Notebook-ominaisuutta. [Tämä video](https://azure-for-academics.github.io/quickstart/azureml-papers/) näyttää, miten repositorio kloonataan Azure ML -muistikirjaan ja miten sen käyttö aloitetaan.

Voit käyttää myös Google Colabia, jossa on jonkin verran maksutonta GPU-tukea, ja ladata Jupyter-muistikirjoja sinne suoritettavaksi yksi kerrallaan.

**Ennen kuin luotat GPU:hun**

* GPU:n saatavuus riippuu laitteistostasi, palvelukiintiöistä ja tilauksestasi. Tarkista hinnoittelu ja pysäytä pilvilaskenta, kun olet valmis.
* TensorFlow 2.11 ja sitä uudemmat versiot eivät voi käyttää CUDA-GPU:ta natiivissa Windowsissa. Käytä WSL2:ta tai Linuxia tai suorita CPU:lla.
* Noudata [TensorFlow'n asennusopasta](https://www.tensorflow.org/install/pip) tai [PyTorchin asennusvalitsinta](https://pytorch.org/get-started/locally/) omalle alustallesi. Älä sekoita CUDA-pakettien versioita.

## Valinnaiset kielimallien lisäosat

Jupyterin suorituspaikka ja kielimallin suorituspaikka ovat erillisiä valintoja. Voit suorittaa kurssin ydinosan omalla tietokoneellasi ilman Azure-tiliä, tilausta tai mallin API-avainta. Jos haluat kokeilla kielimallia oppituntien yhteydessä, tarjolla on kaksi valinnaista lisäosaa: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) suorittaa mallin tietokoneellasi, ja [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) käyttää mallin käyttöönottoa omassa Azure-tilauksessasi, mistä voi aiheutua kustannuksia.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->