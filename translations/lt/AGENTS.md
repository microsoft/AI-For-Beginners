# AGENTS.md

## Projekto apžvalga

„AI for Beginners“ – išsami 12 savaičių, 24 pamokų mokymo programa, apimanti dirbtinio intelekto pagrindus. Šioje mokomojoje saugykloje rasite praktinių pamokų su Jupyter Notebooks, viktorinų ir praktinių laboratorinių darbų. Mokymo programa apima:

- Simbolinį DI, žinių vaizdavimą ir ekspertines sistemas
- Neuroninius tinklus ir gilųjį mokymąsi naudojant TensorFlow ir PyTorch
- Kompiuterinės regos metodus ir architektūras
- Natūraliosios kalbos apdorojimą (NKA) įskaitant transformerius ir BERT
- Specializuotas temas: genetinius algoritmus, mokymąsi pastiprinant, daugelio agentų sistemas
- DI etiką ir atsakingo DI principus

**Pagrindinės technologijos:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (viktorinų programai)

**Architektūra:** Mokomojo turinio saugykla su pagal temas suskirstytais Jupyter Notebooks, papildyta Vue.js pagrindu sukurta viktorinų programa ir plačiu daugiakalbiu palaikymu.

## Sąrankos komandos

### Pagrindinė kūrimo aplinka (Python/Jupyter)

Mokymo programa skirta vykdyti naudojant Python ir Jupyter Notebooks. Rekomenduojama naudoti miniconda:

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

### Alternatyva: naudojant devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Viktorinų programos sąranka

Viktorinų programa yra atskira Vue.js programa, esanti `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Kūrimo eiga

### Darbas su Jupyter Notebooks

1. **Vietinis kūrimas:**
   - Suaktyvinkite conda aplinką: `conda activate ai4beg`
   - Paleiskite Jupyter: `jupyter notebook` arba `jupyter lab`
   - Eikite į pamokų aplankus ir atidarykite `.ipynb` failus
   - Vykdykite langelius interaktyviai, kad galėtumėte sekti pamokas

2. **VS Code su Python plėtiniu:**
   - Atidarykite saugyklą VS Code
   - Įdiekite Python plėtinį
   - VS Code automatiškai aptinka ir naudoja conda aplinką
   - Atidarykite `.ipynb` failus tiesiogiai VS Code

3. **Kūrimas debesijoje:**
   - **GitHub Codespaces:** Spustelėkite „Code“ → „Codespaces“ → „Create codespace on main“
   - **Binder:** Naudokite README esančią Binder ženklelio nuorodą, kad paleistumėte naršyklėje
   - Pastaba: Binder ištekliai riboti, be to, taikomi tam tikri prieigos prie žiniatinklio apribojimai

### GPU palaikymas pažangesnėms pamokoms

Vėlesnėms pamokoms GPU spartinimas yra itin naudingas:

- **Azure Data Science VM:** Naudokite NC serijos virtualiąsias mašinas su GPU palaikymu
- **Azure Machine Learning:** Naudokite bloknotų funkcijas su GPU skaičiavimo ištekliais
- **Google Colab:** Įkelkite bloknotus atskirai (siūlo nemokamą GPU palaikymą)

### Viktorinų programos kūrimas

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Testavimo instrukcijos

Tai mokomojo turinio saugykla, skirta mokymuisi, o ne programinės įrangos testavimui. Įprasto testų rinkinio nėra.

### Tikrinimo būdai:

1. **Jupyter Notebooks:** Vykdykite langelius iš eilės ir patikrinkite, ar kodo pavyzdžiai veikia
2. **Viktorinų programos testavimas:** Rankinis testavimas naudojant kūrimo serverį
3. **Vertimų tikrinimas:** Patikrinkite išverstą turinį aplanke `translations/` aplanke
4. **Viktorinų programos statinė analizė:** `npm run lint` esančiame aplanke `etc/quiz-app/`

### Kodo pavyzdžių vykdymas:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Kodo stilius

### Python kodo stilius

- Laikykitės įprastų Python konvencijų, taikomų mokomajam kodui
- Rašykite aiškų, lengvai skaitomą kodą; mokymuisi teikite pirmenybę, o ne optimizavimui
- Komentaruose paaiškinkite pagrindines sąvokas
- Tinkamumas Jupyter Notebook: langeliai, jei įmanoma, turėtų būti savarankiški
- Griežtų pamokų turinio statinės analizės reikalavimų nėra

### JavaScript/Vue.js (viktorinų programa)

- ESLint konfigūracija faile `etc/quiz-app/eslint.config.js`
- Paleiskite `npm run lint` kad patikrintumėte problemas, arba `npm run lint -- --fix` kad jas ištaisytumėte
- Vue 3 Options API konvencijos su Vite ir Node.js 24 LTS
- Komponentais pagrįsta architektūra

### Failų organizavimas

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

## Kūrimas ir diegimas

### Jupyter turinys

Kūrimo proceso nereikia – Jupyter Notebooks vykdomi tiesiogiai.

### Viktorinų programa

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

### Dokumentacijos svetainė

Dokumentacijai saugykloje naudojama Docsify:
- `index.html` naudojamas kaip pradžios taškas
- Kurti nereikia – turinys pateikiamas tiesiogiai per GitHub Pages
- Prieiga: https://microsoft.github.io/AI-For-Beginners/

## Prisidėjimo gairės

### Pull request pateikimo procesas

1. **Pavadinimo formatas:** Aiškūs, informatyvūs pavadinimai, apibūdinantys pakeitimą
2. **CLA reikalavimas:** Būtina pasirašyti Microsoft CLA (automatinis patikrinimas)
3. **Turinio gairės:**
   - Išlaikykite mokomąjį pobūdį ir turinį pritaikykite pradedantiesiems
   - Išbandykite visus bloknotuose pateiktus kodo pavyzdžius
   - Įsitikinkite, kad bloknotai vykdomi nuo pradžios iki pabaigos
   - Jei keičiate turinį anglų kalba, atnaujinkite vertimus
4. **Viktorinų programos pakeitimai:** Paleiskite `npm run lint` prieš atlikdami pakeitimus

### Vertimų teikimas

- Vertimai automatizuojami naudojant GitHub Actions ir co-op-translator
- Rankinius vertimus įkelkite į `translations/<language-code>/`
- Viktorinų vertimus įkelkite į `etc/quiz-app/src/assets/translations/`
- Palaikomos kalbos: daugiau nei 40 (visą sąrašą rasite README)

### Aktyvios prisidėjimo sritys

Žr. `etc/CONTRIBUTING.md` dabartinius poreikius:
- Gilaus mokymosi pastiprinant skyriai
- Objektų aptikimo patobulinimai
- Vardinių esybių atpažinimo pavyzdžiai
- Pasirinktinių įterpinių mokymo pavyzdžiai

## Aplinkos konfigūracija

### Būtinos priklausomybės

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

### Aplinkos kintamieji

Paprastam naudojimui specialių aplinkos kintamųjų nereikia.

Diegiant Azure (viktorinų programai):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (nustatomas automatiškai Azure)

## Derinimas ir trikčių šalinimas

### Dažniausios problemos

**Problema:** Nepavyksta sukurti conda aplinkos
- **Sprendimas:** Pirmiausia atnaujinkite conda: `conda update conda -y`
- Įsitikinkite, kad diske yra pakankamai vietos (Rekomenduojama 50 GB)

**Problema:** Jupyter branduolys nerastas
- **Sprendimas:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problema:** Bloknotuose neaptinkamas GPU
- **Sprendimas:** 
  - Patikrinkite CUDA diegimą: `nvidia-smi`
  - Patikrinkite PyTorch GPU: `python -c "import torch; print(torch.cuda.is_available())"`
  - Patikrinkite TensorFlow GPU: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problema:** Nepavyksta paleisti viktorinų programos
- **Sprendimas:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problema:** Binder baigiasi skirtasis laikas arba blokuojami atsisiuntimai
- **Sprendimas:** Norėdami patikimiau pasiekti išteklius, naudokite GitHub Codespaces arba vietinę sąranką

### Atminties problemos

Kai kurioms pamokoms reikia daug RAM (Rekomenduojama 8 GB ar daugiau):
- Daug išteklių reikalaujančioms pamokoms naudokite debesijos virtualiąsias mašinas
- Mokydami modelius uždarykite kitas programas
- Jei trūksta atminties, sumažinkite bloknotuose naudojamų paketų dydžius

## Papildomos pastabos

### Kursų dėstytojams

- Žr. `lessons/0-course-setup/for-teachers.md` mokymo rekomendacijas
- Pamokos yra savarankiškos, jas galima dėstyti iš eilės arba pasirinkti atskirai
- Numatoma trukmė: 12 savaičių, po 2 pamokas per savaitę

### Debesijos ištekliai

- **Azure for Students:** Studentams suteikiami nemokami kreditai
- **Microsoft Learn:** Papildomi mokymosi keliai pateikiami visoje medžiagoje
- **Binder:** Nemokamas, tačiau ištekliai riboti ir taikomi tam tikri tinklo apribojimai

### Kodo vykdymo parinktys

1. **Vietinis vykdymas (Rekomenduojama):** Visiška kontrolė, geriausias našumas, GPU palaikymas
2. **GitHub Codespaces:** Debesijoje veikiantis VS Code, patogus greitai pasiekti
3. **Binder:** Naršyklėje veikiantis Jupyter, nemokamas, bet ribotas
4. **Azure ML Notebooks:** Įmonėms skirtas variantas su GPU palaikymu
5. **Google Colab:** Įkelkite bloknotus atskirai; yra nemokama GPU pakopa

### Darbas su bloknotais

- Bloknotai skirti mokymuisi, vykdant juos langelis po langelio
- Daugelis bloknotų pirmą kartą paleidus atsisiunčia duomenų rinkinius (tai gali užtrukti)
- Kai kuriems modeliams reikia GPU, kad mokymas truktų priimtiną laiką
- Jei įmanoma, naudojami iš anksto apmokyti modeliai, kad sumažėtų skaičiavimo išteklių poreikis

### Našumo aspektai

- Vėlesnėms kompiuterinės regos pamokoms (CNN, GAN) naudingas GPU
- NLP transformerių pamokoms gali reikėti daug RAM
- Mokymas nuo pradžių yra naudingas mokymuisi, bet užima daug laiko
- Perkėlimo mokymosi pavyzdžiai sutrumpina mokymo laiką

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Atsakomybės apribojimas**:
Šis dokumentas buvo išverstas naudojant dirbtinio intelekto vertimo paslaugą [Co-op Translator](https://github.com/Azure/co-op-translator). Nors siekiame tikslumo, prašome atkreipti dėmesį, kad automatiniai vertimai gali turėti klaidų ar netikslumų. Originalus dokumentas jo gimtąja kalba laikomas autoritetingu šaltiniu. Svarbiai informacijai rekomenduojama naudoti profesionalų žmogiškąjį vertimą. Mes neatsakome už jokius nesusipratimus ar neteisingą interpretaciją, kilusią naudojantis šiuo vertimu.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->