# AGENTS.md

## Projektin yleiskuva

AI for Beginners on kattava 12 viikon ja 24 oppitunnin opetussuunnitelma, joka kattaa tekoälyn perusteet. Tämä opetuksellinen repositorio sisältää käytännön oppitunteja Jupyter Notebookeilla, tietovisoja ja käytännön harjoituksia. Opetussuunnitelman aiheita ovat:

- Symbolinen tekoäly, tiedon esittäminen ja asiantuntijajärjestelmät
- Neuroverkot ja syväoppiminen TensorFlow'lla ja PyTorchilla
- Konenäön tekniikat ja arkkitehtuurit
- Luonnollisen kielen käsittely (NLP) mukaan lukien transformerit ja BERT
- Erikoisaiheet: geneettiset algoritmit, vahvistusoppiminen ja moniagenttijärjestelmät
- Tekoälyn etiikka ja vastuullisen tekoälyn periaatteet

**Keskeiset teknologiat:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (tietovisasovellusta varten)

**Arkkitehtuuri:** Opetussisällön repositorio, jonka aihealueisiin järjestettyjä Jupyter Notebookeja täydentävät Vue.js-pohjainen tietovisasovellus ja laaja monikielinen tuki.

## Asennuskomennot

### Ensisijainen kehitysympäristö (Python/Jupyter)

Opetussuunnitelma on suunniteltu käytettäväksi Pythonilla ja Jupyter Notebookeilla. Suositeltu tapa on käyttää minicondaa:

```bash
# Clone the repository
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners

# Create and activate conda environment
conda env create --name ai4beg --file environment.yml
conda activate ai4beg

# Start Jupyter Notebook
jupyter notebook
# OR
jupyter lab
```

### Vaihtoehto: devcontainerin käyttö

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Tietovisasovelluksen käyttöönotto

Tietovisasovellus on erillinen Vue.js-sovellus, joka sijaitsee kohteessa `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Kehitystyönkulku

### Jupyter Notebookien käyttö

1. **Paikallinen kehitys:**
   - Aktivoi conda-ympäristö: `conda activate ai4beg`
   - Käynnistä Jupyter: `jupyter notebook` tai `jupyter lab`
   - Siirry oppituntikansioihin ja avaa `.ipynb` tiedostot
   - Suorita solut vuorovaikutteisesti oppituntien seuraamiseksi

2. **VS Code ja Python-laajennus:**
   - Avaa repositorio VS Codessa
   - Asenna Python-laajennus
   - VS Code tunnistaa conda-ympäristön automaattisesti ja käyttää sitä
   - Avaa `.ipynb` tiedostot suoraan VS Codessa

3. **Pilvikehitys:**
   - **GitHub Codespaces:** Valitse "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** Käynnistä selainympäristö README-tiedostossa olevasta Binder-merkkikuvakkeesta
   - Huomautus: Binderin resurssit ovat rajalliset, ja verkkokäyttöä on rajoitettu

### GPU-tuki edistyneille oppitunneille

Myöhemmät oppitunnit hyötyvät huomattavasti GPU-kiihdytyksestä:

- **Azure Data Science VM:** Käytä GPU-tuettuja NC-sarjan virtuaalikoneita
- **Azure Machine Learning:** Käytä muistikirjaominaisuuksia GPU-laskennalla
- **Google Colab:** Lataa muistikirjat yksitellen (tarjoaa ilmaisen GPU-tuen)

### Tietovisasovelluksen kehitys

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Testausohjeet

Tämä on opetuksellinen repositorio, joka keskittyy oppimissisältöön ohjelmistotestauksen sijaan. Perinteistä testikokonaisuutta ei ole.

### Validointitavat:

1. **Jupyter Notebookit:** Suorita solut järjestyksessä varmistaaksesi, että koodiesimerkit toimivat
2. **Tietovisasovelluksen testaus:** Manuaalinen testaus kehityspalvelimen avulla
3. **Käännösten validointi:** Tarkista käännetty sisältö `translations/` kansiossa
4. **Tietovisasovelluksen linttaus:** `npm run lint` kohteessa `etc/quiz-app/`

### Koodiesimerkkien suorittaminen:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Koodityyli

### Python-koodin tyyli

- Noudata opetuskoodissa Pythonin yleisiä käytäntöjä
- Selkeä ja luettava koodi, jossa oppiminen asetetaan optimoinnin edelle
- Keskeisiä käsitteitä selittävät kommentit
- Jupyter Notebook -ystävällinen: solujen tulisi mahdollisuuksien mukaan olla itsenäisiä
- Oppituntien sisällölle ei ole tiukkoja linttausvaatimuksia

### JavaScript/Vue.js (tietovisasovellus)

- ESLint-määritys kohteessa `etc/quiz-app/eslint.config.js`
- Suorita `npm run lint` tarkistaaksesi ongelmat tai `npm run lint -- --fix` korjataksesi ne
- Vue 3:n Options API -käytännöt Viten ja Node.js 24 LTS:n kanssa
- Komponenttipohjainen arkkitehtuuri

### Tiedostojen järjestely

```
lessons/
  ├── 0-course-setup/          # Setup instructions
  ├── 1-Intro/                 # Introduction to AI
  ├── 2-Symbolic/              # Symbolic AI
  ├── 3-NeuralNetworks/        # Neural Networks basics
  ├── 4-ComputerVision/        # Computer Vision
  ├── 5-NLP/                   # Natural Language Processing
  ├── 6-Other/                 # Other AI techniques
  ├── 7-Ethics/                # AI Ethics
  └── X-Extras/                # Additional content

etc/
  ├── quiz-app/                # Vue.js quiz application
  └── quiz-src/                # Quiz source files

translations/                  # Multi-language translations
```

## Koonti ja käyttöönotto

### Jupyter-sisältö

Koontiprosessia ei tarvita – Jupyter Notebookit suoritetaan suoraan.

### Tietovisasovellus

```bash
cd etc/quiz-app

# Development
npm run serve

# Production build
npm run build  # Outputs to etc/quiz-app/dist/

# Deploy to Azure Static Web Apps
# Azure automatically creates GitHub Actions workflow
# See etc/quiz-app/README.md for detailed deployment instructions
```

### Dokumentaatiosivusto

Repositorio käyttää dokumentaatiossa Docsifyä:
- `index.html` toimii aloituspisteenä
- Koontia ei tarvita – sivusto julkaistaan suoraan GitHub Pagesissa
- Avaa osoitteessa: https://microsoft.github.io/AI-For-Beginners/

## Osallistumisohjeet

### Pull request -prosessi

1. **Otsikon muoto:** Käytä selkeitä ja kuvaavia otsikoita, jotka kertovat muutoksesta
2. **CLA-vaatimus:** Microsoft CLA on allekirjoitettava (automaattinen tarkistus)
3. **Sisältöohjeet:**
   - Pidä sisältö opetuksellisena ja aloittelijoille sopivana
   - Testaa kaikki muistikirjojen koodiesimerkit
   - Varmista, että muistikirjat toimivat alusta loppuun
   - Päivitä käännökset, jos muokkaat englanninkielistä sisältöä
4. **Tietovisasovelluksen muutokset:** Suorita `npm run lint` ennen muutosten tallentamista

### Käännöksiin osallistuminen

- Käännökset automatisoidaan GitHub Actionsilla co-op-translatorin avulla
- Manuaaliset käännökset tallennetaan kohteeseen `translations/<language-code>/`
- Tietovisan käännökset kohteessa `etc/quiz-app/src/assets/translations/`
- Tuetut kielet: yli 40 kieltä (katso täydellinen luettelo README-tiedostosta)

### Aktiiviset osallistumisalueet

Katso `etc/CONTRIBUTING.md` ajankohtaiset tarpeet:
- Syvän vahvistusoppimisen osiot
- Olioiden tunnistuksen parannukset
- Nimettyjen entiteettien tunnistamisen esimerkit
- Mukautetun upotuksen koulutusesimerkit

## Ympäristön määritys

### Vaaditut riippuvuudet

```bash
# Core Python packages (from requirements.txt)
tensorflow==2.17.0
torch (via conda)
torchvision (via conda)
keras==3.5.0
opencv (via conda)
scikit-learn
numpy==1.26
pandas==2.2.2
matplotlib==3.9
jupyter
```

### Ympäristömuuttujat

Peruskäyttö ei vaadi erityisiä ympäristömuuttujia.

Azure-käyttöönottoja varten (tietovisasovellus):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (asettaa automaattisesti Azure)

## Virheenkorjaus ja vianmääritys

### Yleiset ongelmat

**Ongelma:** Conda-ympäristön luominen epäonnistuu
- **Ratkaisu:** Päivitä ensin conda: `conda update conda -y`
- Varmista, että levytilaa on riittävästi (Suositus: 50 Gt)

**Ongelma:** Jupyter-ydintä ei löydy
- **Ratkaisu:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Ongelma:** GPU:ta ei tunnisteta muistikirjoissa
- **Ratkaisu:** 
  - Tarkista CUDA-asennus: `nvidia-smi`
  - Tarkista PyTorchin GPU-tuki: `python -c "import torch; print(torch.cuda.is_available())"`
  - Tarkista TensorFlow'n GPU-tuki: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Ongelma:** Tietovisasovellus ei käynnisty
- **Ratkaisu:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Ongelma:** Binderin aikakatkaisu tai latausten estäminen
- **Ratkaisu:** Käytä GitHub Codespacesia tai paikallista ympäristöä, niin resurssit ovat paremmin käytettävissä

### Muistiongelmat

Jotkin oppitunnit vaativat paljon RAM-muistia (Suositus: vähintään 8 Gt):
- Käytä paljon resursseja vaativissa oppitunneissa pilvivirtuaalikoneita
- Sulje muut sovellukset mallien koulutuksen ajaksi
- Pienennä muistikirjojen eräkokoja, jos muisti loppuu

## Lisähuomautuksia

### Kurssin opettajille

- Katso `lessons/0-course-setup/for-teachers.md` opetusohjeet
- Oppitunnit ovat itsenäisiä, ja ne voidaan opettaa järjestyksessä tai valikoidusti
- Arvioitu kesto: 12 viikkoa, 2 oppituntia viikossa

### Pilviresurssit

- **Azure for Students:** Opiskelijoille on tarjolla ilmaisia krediittejä
- **Microsoft Learn:** Täydentäviä oppimispolkuja on linkitetty sisältöön
- **Binder:** Ilmainen, mutta resurssit ovat rajalliset ja verkon käyttöä on rajoitettu

### Koodin suoritusvaihtoehdot

1. **Paikallinen (Suositeltu):** Täysi hallinta, paras suorituskyky ja GPU-tuki
2. **GitHub Codespaces:** Pilvipohjainen VS Code, sopii nopeaan käyttöön
3. **Binder:** Selainpohjainen Jupyter, ilmainen mutta rajallinen
4. **Azure ML Notebooks:** Yrityskäyttöön tarkoitettu vaihtoehto, jossa on GPU-tuki
5. **Google Colab:** Lataa muistikirjat yksitellen; saatavilla on ilmainen GPU-taso

### Muistikirjojen käyttö

- Muistikirjat on suunniteltu suoritettaviksi solu kerrallaan oppimista varten
- Monet muistikirjat lataavat aineistot ensimmäisellä käyttökerralla (lataaminen voi kestää)
- Jotkin mallit tarvitsevat GPU:n, jotta koulutusajat pysyvät kohtuullisina
- Laskentavaatimuksia pienennetään mahdollisuuksien mukaan esikoulutetuilla malleilla

### Suorituskykyä koskevia huomioita

- Myöhemmät konenäön oppitunnit (CNN:t, GAN:t) hyötyvät GPU:sta
- NLP:n transformer-oppitunnit voivat vaatia paljon RAM-muistia
- Mallin kouluttaminen alusta alkaen on opettavaista, mutta aikaa vievää
- Siirto-oppimisen esimerkit lyhentävät koulutusaikaa

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Vastuuvapauslauseke**:
Tämä asiakirja on käännetty käyttämällä tekoälypohjaista käännöspalvelua [Co-op Translator](https://github.com/Azure/co-op-translator). Vaikka pyrimme tarkkuuteen, otathan huomioon, että automaattiset käännökset saattavat sisältää virheitä tai epätarkkuuksia. Alkuperäinen asiakirja sen alkuperäiskielellä on virallinen lähde. Tärkeissä asioissa suositellaan ammattimaista ihmiskäännöstä. Emme ole vastuussa tämän käännöksen käytöstä aiheutuvista väärinymmärryksistä tai tulkinnoista.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->