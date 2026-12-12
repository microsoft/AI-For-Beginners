# AGENTS.md

## Projekti ülevaade

AI for Beginners on põhjalik 12-nädalane ja 24 õppetunnist koosnev õppekava, mis käsitleb tehisintellekti põhialuseid. See õppehoidla sisaldab praktilisi Jupyter Notebooki õppetunde, viktoriine ja laboritöid. Õppekava hõlmab järgmist:

- Sümboolne tehisintellekt teadmiste esituse ja ekspertsüsteemidega
- Närvivõrgud ja süvaõpe TensorFlow ja PyTorchiga
- Arvutinägemise tehnikad ja arhitektuurid
- Loomuliku keele töötlus (NLP) sh transformerid ja BERT
- Erialateemad: geneetilised algoritmid, tugevdusõpe, mitme agendiga süsteemid
- Tehisintellekti eetika ja vastutustundliku tehisintellekti põhimõtted

**Põhitehnoloogiad:** Python 3, Jupyter Notebookid, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (viktoriinirakenduse jaoks)

**Arhitektuur:** Õppematerjalide hoidla, mille Jupyter Notebookid on teemade kaupa korraldatud ning mida täiendavad Vue.js-il põhinev viktoriinirakendus ja ulatuslik mitmekeelne tugi.

## Seadistuskäsud

### Peamine arenduskeskkond (Python/Jupyter)

Õppekava on loodud kasutamiseks Pythoni ja Jupyter Notebookidega. Soovitatav on kasutada minicondat:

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

### Alternatiiv: devcontaineri kasutamine

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Viktoriinirakenduse seadistamine

Viktoriinirakendus on eraldiseisev Vue.js-i rakendus, mis asub kataloogis `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Arendustöövoog

### Jupyter Notebookidega töötamine

1. **Kohalik arendus:**
   - Aktiveeri conda keskkond: `conda activate ai4beg`
   - Käivita Jupyter: `jupyter notebook` või `jupyter lab`
   - Liigu õppetundide kaustadesse ja ava `.ipynb` failid
   - Järgi õppetunde, käivitades lahtreid interaktiivselt

2. **VS Code koos Pythoni laiendiga:**
   - Ava hoidla VS Code'is
   - Installi Pythoni laiend
   - VS Code tuvastab conda keskkonna automaatselt ja kasutab seda
   - Ava `.ipynb` failid otse VS Code'is

3. **Pilvearendus:**
   - **GitHub Codespaces:** Klõpsa „Code“ → „Codespaces“ → „Create codespace on main“
   - **Binder:** Käivita see brauseris, kasutades README-s olevat Binderi märki
   - Märkus: Binderi ressursid on piiratud ja veebijuurdepääsul on mõned piirangud

### GPU tugi edasijõudnute õppetundides

Hilisemates õppetundides on GPU kiirendusest märkimisväärselt kasu:

- **Azure Data Science VM:** Kasuta GPU toega NC-seeria virtuaalmasinaid
- **Azure Machine Learning:** Kasuta GPU-arvutusega sülearvutifunktsioone
- **Google Colab:** Laadi sülearvutid ükshaaval üles (pakub tasuta GPU tuge)

### Viktoriinirakenduse arendus

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Testimisjuhised

See on õppematerjalidele keskenduv õppehoidla, mitte tarkvara testimise projekt. Tavapärast testikomplekti pole.

### Valideerimisviisid:

1. **Jupyter Notebookid:** Käivita lahtrid järjest, et kontrollida koodinäidete toimimist
2. **Viktoriinirakenduse testimine:** Käsitsi testimine arendusserveri kaudu
3. **Tõlgete valideerimine:** Kontrolli tõlgitud sisu kaustas `translations/` kaust
4. **Viktoriinirakenduse lintimine:** `npm run lint` asukohas `etc/quiz-app/`

### Koodinäidete käivitamine:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Koodistiil

### Pythoni koodistiil

- Haridusliku koodi puhul järgi Pythoni tavasid
- Selge ja loetav kood, mille puhul on õppimine optimeerimisest olulisem
- Põhimõisteid selgitavad kommentaarid
- Jupyter Notebooki sobivus: võimaluse korral peaksid lahtrid olema iseseisvad
- Õppesisu puhul pole rangeid lintimisnõudeid

### JavaScript/Vue.js (Viktoriinirakendus)

- ESLinti konfiguratsioon failis `etc/quiz-app/eslint.config.js`
- Käivita `npm run lint` probleemide kontrollimiseks või `npm run lint -- --fix` paranduste rakendamiseks
- Vue 3 Options API tavad Vite'i ja Node.js 24 LTS-iga
- Komponendipõhine arhitektuur

### Failide korraldus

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

## Järk ja juurutamine

### Jupyteri sisu

Järku pole vaja luua – Jupyter Notebookid käivitatakse otse.

### Viktoriinirakendus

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

### Dokumentatsiooni veebisait

Hoidla kasutab dokumentatsiooni jaoks Docsifyt:
- `index.html` toimib sisenemispunktina
- Järku pole vaja luua – sisu avaldatakse otse GitHub Pagesi kaudu
- Juurdepääs: https://microsoft.github.io/AI-For-Beginners/

## Kaasamisjuhised

### Tõmbetaotluse protsess

1. **Pealkirja vorming:** Selged ja kirjeldavad pealkirjad, mis selgitavad muudatust
2. **CLA nõue:** Microsoft CLA peab olema allkirjastatud (automaatne kontroll)
3. **Sisujuhised:**
   - Säilita õppimisele keskenduv ja algajasõbralik lähenemine
   - Testi kõiki märkmike koodinäiteid
   - Veendu, et märkmikud töötavad algusest lõpuni
   - Uuenda tõlkeid, kui muudad ingliskeelset sisu
4. **Viktoriinirakenduse muudatused:** Käivita `npm run lint` enne sissekandmist

### Tõlkimises osalemine

- Tõlkimine toimub automaatselt GitHub Actionsi kaudu, kasutades co-op-translatorit
- Käsitsi tehtavad tõlked paiguta kataloogi `translations/<language-code>/`
- Viktoriini tõlked kataloogis `etc/quiz-app/src/assets/translations/`
- Toetatud keeled: üle 40 keele (täieliku loendi leiad README-st)

### Aktiivsed panustamisvaldkonnad

Vaata `etc/CONTRIBUTING.md` praeguste vajaduste kohta:
- Süvaõppega seotud tugevdusõppe jaotised
- Objektituvastuse täiustused
- Nimega olemi tuvastamise näited
- Kohandatud manuste treenimise näited

## Keskkonna seadistamine

### Nõutavad sõltuvused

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

### Keskkonnamuutujad

Põhikasutuseks pole erikeskkonnamuutujaid vaja.

Azure'i juurutuste puhul (viktoriinirakendus):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (määratakse Azure'is automaatselt)

## Silumine ja tõrkeotsing

### Levinud probleemid

**Probleem:** Conda keskkonna loomine nurjub
- **Lahendus:** Uuenda esmalt condat: `conda update conda -y`
- Veendu, et kettaruumi oleks piisavalt (Soovitatav on 50 GB)

**Probleem:** Jupyteri kernelit ei leita
- **Lahendus:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Probleem:** Märkmikud ei tuvasta GPU-d
- **Lahendus:** 
  - Kontrolli CUDA paigaldust: `nvidia-smi`
  - Kontrolli PyTorchi GPU tuge: `python -c "import torch; print(torch.cuda.is_available())"`
  - Kontrolli TensorFlow GPU tuge: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Probleem:** Viktoriinirakendus ei käivitu
- **Lahendus:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Probleem:** Binderi ühendus aegub või allalaadimised blokeeritakse
- **Lahendus:** Kasuta paremaks juurdepääsuks ressurssidele GitHub Codespacesi või kohalikku seadistust

### Mäluprobleemid

Mõned õppetunnid vajavad palju muutmälu (Soovitatav on vähemalt 8 GB):
- Kasuta palju ressursse nõudvate õppetundide jaoks pilve virtuaalmasinaid
- Sulge mudelite treenimise ajaks muud rakendused
- Kui mälu hakkab otsa saama, vähenda märkmikes pakisuurusi

## Lisamärkused

### Kursuse juhendajatele

- Vaata `lessons/0-course-setup/for-teachers.md` õpetamisjuhiseid
- Õppetunnid on iseseisvad ning neid saab läbida järjest või eraldi valitud järjekorras
- Eeldatav kestus: 12 nädalat, kaks õppetundi nädalas

### Pilveressursid

- **Azure for Students:** Õpilastele on saadaval tasuta krediit
- **Microsoft Learn:** Kogu materjalis on lingid täiendavatele õpiteedele
- **Binder:** Tasuta, kuid piiratud ressursside ja mõningate võrgupiirangutega

### Koodi käivitamise võimalused

1. **Kohalikult (Soovitatav):** Täielik kontroll, parim jõudlus ja GPU tugi
2. **GitHub Codespaces:** Pilvepõhine VS Code, sobib kiireks juurdepääsuks
3. **Binder:** Brauseripõhine Jupyter, tasuta, kuid piiratud
4. **Azure ML Notebooks:** Ettevõtetele mõeldud lahendus GPU toega
5. **Google Colab:** Laadi märkmikud ükshaaval üles; saadaval on tasuta GPU kasutustase

### Märkmike kasutamine

- Märkmikud on mõeldud õppimiseks lahtri kaupa käivitamiseks
- Paljud märkmikud laadivad esmakordsel käivitamisel alla andmestikud (see võib võtta aega)
- Mõne mudeli treenimine mõistliku ajaga nõuab GPU-d
- Arvutusvajaduse vähendamiseks kasutatakse võimaluse korral eeltreenitud mudeleid

### Jõudlusega seotud kaalutlused

- Hilisemates arvutinägemise õppetundides (CNN-id, GAN-id) on GPU-st kasu
- NLP transformeri õppetunnid võivad vajada palju muutmälu
- Nullist treenimine on õpetlik, kuid aeganõudev
- Siirdeõppe näited aitavad treeninguaega lühendada

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->