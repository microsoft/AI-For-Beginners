# AGENTS.md

## Pangkalahatang-ideya ng Proyekto

Ang AI for Beginners ay isang komprehensibong kurikulum na tumatagal ng 12 linggo at may 24 na aralin tungkol sa mga batayan ng Artificial Intelligence. Kasama sa pang-edukasyong repositoryong ito ang mga praktikal na aralin gamit ang Jupyter Notebooks, mga pagsusulit, at mga hands-on na laboratoryo. Saklaw ng kurikulum ang:

- Symbolic AI, Representasyon ng Kaalaman, at mga Expert System
- Mga Neural Network at Deep Learning gamit ang TensorFlow at PyTorch
- Mga teknik at arkitektura ng Computer Vision
- Pagproseso ng Likas na Wika (NLP) kabilang ang mga transformer at BERT
- Mga espesyalisadong paksa: Genetic Algorithms, Reinforcement Learning, Multi-Agent Systems
- Etika sa AI at mga prinsipyo ng Responsableng AI

**Mga Pangunahing Teknolohiya:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (para sa quiz app)

**Arkitektura:** Repositoryo ng pang-edukasyong nilalaman na may mga Jupyter Notebook na nakaayos ayon sa mga paksa, na dinagdagan ng quiz application na gumagamit ng Vue.js at malawak na suporta sa maraming wika.

## Mga Utos sa Pag-setup

### Pangunahing Kapaligiran sa Pag-develop (Python/Jupyter)

Idinisenyo ang kurikulum na gamitin kasama ng Python at Jupyter Notebooks. Inirerekomenda ang paggamit ng miniconda:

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

### Alternatibo: Paggamit ng devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Pag-setup ng Quiz Application

Hiwalay na Vue.js application ang quiz app na matatagpuan sa `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Daloy ng Pag-develop

### Paggamit ng Jupyter Notebooks

1. **Lokal na Pag-develop:**
   - I-activate ang conda environment: `conda activate ai4beg`
   - Simulan ang Jupyter: `jupyter notebook` o `jupyter lab`
   - Pumunta sa mga folder ng aralin at buksan ang `.ipynb` mga file
   - Patakbuhin ang mga cell nang interaktibo upang sundan ang mga aralin

2. **VS Code kasama ang Python Extension:**
   - Buksan ang repositoryo sa VS Code
   - I-install ang Python extension
   - Awtomatikong nakikita at ginagamit ng VS Code ang conda environment
   - Buksan ang `.ipynb` mga file nang direkta sa VS Code

3. **Pag-develop sa Cloud:**
   - **GitHub Codespaces:** I-click ang "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** Gamitin ang badge ng Binder sa README upang buksan ito sa browser
   - Tandaan: Limitado ang mga mapagkukunan ng Binder at may ilang paghihigpit sa pag-access sa web

### Suporta sa GPU para sa mga Mas Abanteng Aralin

Malaki ang pakinabang ng mga susunod na aralin sa pagpapabilis gamit ang GPU:

- **Azure Data Science VM:** Gumamit ng mga NC-series VM na may suporta sa GPU
- **Azure Machine Learning:** Gamitin ang mga feature ng notebook na may GPU compute
- **Google Colab:** I-upload ang mga notebook nang paisa-isa (may libreng suporta sa GPU)

### Pag-develop ng Quiz App

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Mga Tagubilin sa Pagsubok

Isa itong pang-edukasyong repositoryo na nakatuon sa nilalaman ng pag-aaral sa halip na pagsubok ng software. Wala itong tradisyonal na test suite.

### Mga Paraan ng Pag-validate:

1. **Jupyter Notebooks:** Patakbuhin ang mga cell nang sunod-sunod upang matiyak na gumagana ang mga halimbawa ng code
2. **Pagsubok sa Quiz App:** Manu-manong pagsubok gamit ang development server
3. **Pag-validate ng mga Salin:** Suriin ang isinaling nilalaman sa `translations/` folder
4. **Linting ng Quiz App:** `npm run lint` sa `etc/quiz-app/`

### Pagpapatakbo ng mga Halimbawa ng Code:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Estilo ng Code

### Estilo ng Python Code

- Mga pamantayang kumbensiyon ng Python para sa pang-edukasyong code
- Malinaw at madaling basahing code na inuuna ang pagkatuto kaysa pag-optimize
- Mga komentong nagpapaliwanag ng mahahalagang konsepto
- Angkop sa Jupyter Notebook: dapat magkakahiwalay na mapatakbo ang mga cell hangga't maaari
- Walang mahihigpit na kinakailangan sa linting para sa nilalaman ng aralin

### JavaScript/Vue.js (Quiz App)

- Konpigurasyon ng ESLint sa `etc/quiz-app/eslint.config.js`
- Patakbuhin ang `npm run lint` upang tingnan ang mga isyu o `npm run lint -- --fix` upang ilapat ang mga pag-aayos
- Mga kumbensiyon ng Vue 3 Options API gamit ang Vite at Node.js 24 LTS
- Arkitekturang batay sa mga component

### Pagkakaayos ng mga File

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

## Pagbuo at Pag-deploy

### Nilalaman ng Jupyter

Hindi kailangan ng proseso ng pagbuo—direktang pinapatakbo ang mga Jupyter Notebook.

### Quiz Application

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

### Site ng Dokumentasyon

Gumagamit ang repositoryo ng Docsify para sa dokumentasyon:
- `index.html` nagsisilbing entry point
- Hindi kailangan ng build—direktang inihahatid sa pamamagitan ng GitHub Pages
- I-access sa: https://microsoft.github.io/AI-For-Beginners/

## Mga Alituntunin sa Pag-aambag

### Proseso ng Pull Request

1. **Pormat ng Pamagat:** Malinaw at mapaglarawang mga pamagat na naglalarawan sa pagbabago
2. **Kinakailangan ang CLA:** Dapat mapirmahan ang Microsoft CLA (awtomatikong pagsusuri)
3. **Mga Alituntunin sa Nilalaman:**
   - Panatilihin ang pokus sa edukasyon at angkop sa mga nagsisimula
   - Subukan ang lahat ng halimbawa ng code sa mga notebook
   - Tiyaking tumatakbo ang mga notebook mula simula hanggang wakas
   - I-update ang mga salin kapag binago ang nilalamang Ingles
4. **Mga Pagbabago sa Quiz App:** Patakbuhin ang `npm run lint` bago mag-commit

### Mga Kontribusyon sa Pagsasalin

- Awtomatikong ginagawa ang mga pagsasalin sa pamamagitan ng GitHub Actions gamit ang co-op-translator
- Ilagay ang mga manu-manong salin sa `translations/<language-code>/`
- Mga salin ng quiz sa `etc/quiz-app/src/assets/translations/`
- Mga sinusuportahang wika: mahigit 40 wika (tingnan ang buong listahan sa README)

### Mga Aktibong Larangan ng Kontribusyon

Tingnan ang `etc/CONTRIBUTING.md` para sa kasalukuyang mga pangangailangan:
- Mga seksyon tungkol sa Deep Reinforcement Learning
- Mga pagpapahusay sa Object Detection
- Mga halimbawa ng Named Entity Recognition
- Mga halimbawa ng pagsasanay ng custom embedding

## Konpigurasyon ng Kapaligiran

### Mga Kinakailangang Dependency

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

### Mga Environment Variable

Walang kinakailangang espesyal na environment variable para sa karaniwang paggamit.

Para sa mga Azure deployment (quiz app):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (awtomatikong itinatakda ng Azure)

## Pag-debug at Pag-troubleshoot

### Mga Karaniwang Isyu

**Isyu:** Nabibigo ang paggawa ng conda environment
- **Solusyon:** I-update muna ang conda: `conda update conda -y`
- Tiyaking may sapat na espasyo sa disk (Inirerekomenda ang 50GB)

**Isyu:** Hindi makita ang Jupyter kernel
- **Solusyon:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Isyu:** Hindi makita ang GPU sa mga notebook
- **Solusyon:** 
  - Tiyakin ang pagkaka-install ng CUDA: `nvidia-smi`
  - Suriin ang GPU ng PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Suriin ang GPU ng TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Isyu:** Hindi nagsisimula ang quiz app
- **Solusyon:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Isyu:** Nagti-time out ang Binder o hinaharangan nito ang mga download
- **Solusyon:** Gumamit ng GitHub Codespaces o lokal na setup para sa mas mahusay na pag-access sa mga mapagkukunan

### Mga Isyu sa Memorya

Nangangailangan ng malaking RAM ang ilang aralin (Inirerekomenda ang 8GB o higit pa):
- Gumamit ng mga cloud VM para sa mga araling nangangailangan ng maraming mapagkukunan
- Isara ang iba pang application habang nagsasanay ng mga modelo
- Bawasan ang laki ng batch sa mga notebook kapag nauubusan ng memorya

## Mga Karagdagang Tala

### Para sa mga Tagapagturo ng Kurso

- Tingnan ang `lessons/0-course-setup/for-teachers.md` para sa gabay sa pagtuturo
- Kayang tumayo nang mag-isa ang mga aralin at maaaring ituro nang sunod-sunod o piliin nang paisa-isa
- Tinatayang tagal: 12 linggo, na may 2 aralin bawat linggo

### Mga Mapagkukunan sa Cloud

- **Azure for Students:** May libreng credit para sa mga estudyante
- **Microsoft Learn:** Mga karagdagang landas sa pag-aaral na naka-link sa buong kurso
- **Binder:** Libre ngunit limitado ang mga mapagkukunan at may ilang paghihigpit sa network

### Mga Opsyon sa Pagpapatakbo ng Code

1. **Lokal (Inirerekomenda):** Ganap na kontrol, pinakamahusay na performance, at suporta sa GPU
2. **GitHub Codespaces:** VS Code na nakabatay sa cloud, mainam para sa mabilis na pag-access
3. **Binder:** Jupyter na nakabatay sa browser, libre ngunit limitado
4. **Azure ML Notebooks:** Opsyon para sa enterprise na may suporta sa GPU
5. **Google Colab:** I-upload ang mga notebook nang paisa-isa; may libreng antas na may GPU

### Paggamit ng mga Notebook

- Dinisenyo ang mga notebook upang patakbuhin nang paisa-isang cell para sa pag-aaral
- Maraming notebook ang nagda-download ng mga dataset sa unang pagtakbo (maaaring matagalan)
- Nangangailangan ng GPU ang ilang modelo upang makatapos ng pagsasanay sa makatuwirang oras
- Gumagamit ng mga paunang sinanay na modelo kung maaari upang mabawasan ang kinakailangang compute

### Mga Pagsasaalang-alang sa Performance

- Mga susunod na aralin sa computer vision (CNN, GAN) ay nakikinabang sa GPU
- Maaaring mangailangan ng malaking RAM ang mga aralin tungkol sa NLP transformer
- Kapaki-pakinabang sa pag-aaral ang pagsasanay mula sa simula ngunit matagal itong gawin
- Pinaiikli ng mga halimbawa ng transfer learning ang oras ng pagsasanay

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Pagtatanggi**:
Ang dokumentong ito ay isinalin gamit ang serbisyo ng AI translation na [Co-op Translator](https://github.com/Azure/co-op-translator). Bagama't nagsusumikap kami para sa katumpakan, pakatandaan na ang awtomatikong pagsasalin ay maaaring maglaman ng mga pagkakamali o hindi pagkakatugma. Ang orihinal na dokumento sa orihinal nitong wika ang dapat ituring na pangunahing sanggunian. Para sa mahahalagang impormasyon, inirerekomenda ang propesyonal na pagsasalin ng tao. Hindi kami mananagot sa anumang maling pagkakaintindi o maling interpretasyon na nagmula sa paggamit ng pagsasaling ito.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->