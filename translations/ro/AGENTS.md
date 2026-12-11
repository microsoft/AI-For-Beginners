# AGENTS.md

## Prezentarea proiectului

AI for Beginners este un curriculum cuprinzător de 12 săptămâni și 24 de lecții, care acoperă fundamentele inteligenței artificiale. Acest depozit educațional include lecții practice cu Jupyter Notebooks, chestionare și laboratoare practice. Curriculumul acoperă:

- IA simbolică, reprezentarea cunoștințelor și sisteme expert
- Rețele neuronale și învățare profundă cu TensorFlow și PyTorch
- Tehnici și arhitecturi de viziune computerizată
- Procesarea limbajului natural (PLN) inclusiv transformere și BERT
- Subiecte specializate: algoritmi genetici, învățare prin recompensă, sisteme multi-agent
- Etica IA și principiile IA responsabile

**Tehnologii-cheie:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (pentru aplicația de chestionare)

**Arhitectură:** Depozit de conținut educațional cu Jupyter Notebooks organizate pe domenii tematice, completat de o aplicație de chestionare bazată pe Vue.js și de suport extins pentru mai multe limbi.

## Comenzi de configurare

### Mediul principal de dezvoltare (Python/Jupyter)

Curriculumul este conceput pentru a rula cu Python și Jupyter Notebooks. Abordarea recomandată este utilizarea miniconda:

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

### Alternativă: utilizarea devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Configurarea aplicației de chestionare

Aplicația de chestionare este o aplicație Vue.js separată, aflată în `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Fluxul de lucru pentru dezvoltare

### Lucrul cu Jupyter Notebooks

1. **Dezvoltare locală:**
   - Activați mediul conda: `conda activate ai4beg`
   - Porniți Jupyter: `jupyter notebook` sau `jupyter lab`
   - Navigați la dosarele lecțiilor și deschideți `.ipynb` fișierele
   - Rulați celulele interactiv pentru a parcurge lecțiile

2. **VS Code cu extensia Python:**
   - Deschideți depozitul în VS Code
   - Instalați extensia Python
   - VS Code detectează și utilizează automat mediul conda
   - Deschideți `.ipynb` fișierele direct în VS Code

3. **Dezvoltare în cloud:**
   - **GitHub Codespaces:** Faceți clic pe „Code” → „Codespaces” → „Create codespace on main”
   - **Binder:** Utilizați insigna Binder din README pentru a lansa în browser
   - Notă: Binder are resurse limitate și unele restricții privind accesul la web

### Suport GPU pentru lecțiile avansate

Lecțiile ulterioare beneficiază semnificativ de accelerarea GPU:

- **Azure Data Science VM:** Utilizați VM-uri din seria NC cu suport GPU
- **Azure Machine Learning:** Utilizați funcțiile pentru notebookuri cu procesare GPU
- **Google Colab:** Încărcați notebookurile individual (oferă suport GPU gratuit)

### Dezvoltarea aplicației de chestionare

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Instrucțiuni de testare

Acesta este un depozit educațional axat pe conținutul de învățare, nu pe testarea software-ului. Nu există o suită tradițională de teste.

### Metode de validare:

1. **Jupyter Notebooks:** Executați celulele în ordine pentru a verifica dacă exemplele de cod funcționează
2. **Testarea aplicației de chestionare:** Testare manuală prin intermediul serverului de dezvoltare
3. **Validarea traducerilor:** Verificați conținutul tradus în dosarul `translations/` folder
4. **Linting pentru aplicația de chestionare:** `npm run lint` în `etc/quiz-app/`

### Rularea exemplelor de cod:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Stilul codului

### Stilul codului Python

- Convenții Python standard pentru codul educațional
- Cod clar și ușor de citit, cu prioritate acordată învățării în locul optimizării
- Comentarii care explică noțiunile-cheie
- Adaptat pentru Jupyter Notebook: celulele ar trebui să fie autonome, pe cât posibil
- Nu există cerințe stricte de linting pentru conținutul lecțiilor

### JavaScript/Vue.js (Aplicația de chestionare)

- Configurația ESLint din `etc/quiz-app/eslint.config.js`
- Rulați `npm run lint` pentru a verifica problemele sau `npm run lint -- --fix` pentru a aplica remedierile
- Convenții Vue 3 Options API cu Vite și Node.js 24 LTS
- Arhitectură bazată pe componente

### Organizarea fișierelor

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

## Compilare și implementare

### Conținut Jupyter

Nu este necesar niciun proces de compilare - Jupyter Notebooks se execută direct.

### Aplicația de chestionare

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

### Site-ul de documentație

Depozitul utilizează Docsify pentru documentație:
- `index.html` servește drept punct de intrare
- Nu este necesară compilarea - este servit direct prin GitHub Pages
- Accesați: https://microsoft.github.io/AI-For-Beginners/

## Ghid pentru contribuții

### Procesul de solicitare a modificărilor

1. **Formatul titlului:** Titluri clare și descriptive, care descriu modificarea
2. **Cerința CLA:** Trebuie semnat CLA-ul Microsoft (verificare automată)
3. **Ghid pentru conținut:**
   - Păstrați accentul pe educație și o abordare potrivită începătorilor
   - Testați toate exemplele de cod din notebookuri
   - Asigurați-vă că notebookurile rulează de la început până la sfârșit
   - Actualizați traducerile dacă modificați conținutul în engleză
4. **Modificări ale aplicației de chestionare:** Rulați `npm run lint` înainte de a face commit

### Contribuții la traduceri

- Traducerile sunt automatizate prin GitHub Actions folosind co-op-translator
- Traducerile manuale se adaugă în `translations/<language-code>/`
- Traducerile chestionarelor se adaugă în `etc/quiz-app/src/assets/translations/`
- Limbi acceptate: peste 40 de limbi (consultați README pentru lista completă)

### Domenii active de contribuție

Consultați `etc/CONTRIBUTING.md` pentru nevoile actuale:
- Secțiuni despre învățarea profundă prin recompensă
- Îmbunătățiri pentru detectarea obiectelor
- Exemple de recunoaștere a entităților numite
- Exemple de antrenare a embeddingurilor personalizate

## Configurarea mediului

### Dependențe necesare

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

### Variabile de mediu

Nu sunt necesare variabile de mediu speciale pentru utilizarea de bază.

Pentru implementările Azure (aplicația de chestionare):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (setat automat de Azure)

## Depanare și rezolvarea problemelor

### Probleme frecvente

**Problemă:** Crearea mediului Conda eșuează
- **Soluție:** Actualizați mai întâi conda: `conda update conda -y`
- Asigurați-vă că există suficient spațiu pe disc (Se recomandă 50 GB)

**Problemă:** Kernelul Jupyter nu a fost găsit
- **Soluție:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problemă:** GPU-ul nu este detectat în notebookuri
- **Soluție:** 
  - Verificați instalarea CUDA: `nvidia-smi`
  - Verificați GPU-ul PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Verificați GPU-ul TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problemă:** Aplicația de chestionare nu pornește
- **Soluție:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problemă:** Binder expiră sau blochează descărcările
- **Soluție:** Utilizați GitHub Codespaces sau configurarea locală pentru acces mai bun la resurse

### Probleme de memorie

Unele lecții necesită o cantitate semnificativă de memorie RAM (Se recomandă cel puțin 8 GB):
- Utilizați VM-uri în cloud pentru lecțiile care necesită multe resurse
- Închideți celelalte aplicații în timpul antrenării modelelor
- Reduceți dimensiunile loturilor în notebookuri dacă rămâneți fără memorie

## Note suplimentare

### Pentru instructorii cursului

- Consultați `lessons/0-course-setup/for-teachers.md` pentru îndrumări didactice
- Lecțiile sunt autonome și pot fi predate în ordine sau selectate individual
- Durată estimată: 12 săptămâni, cu 2 lecții pe săptămână

### Resurse cloud

- **Azure for Students:** Credite gratuite disponibile pentru studenți
- **Microsoft Learn:** Căi de învățare suplimentare, indicate pe parcurs
- **Binder:** Gratuit, dar cu resurse limitate și unele restricții de rețea

### Opțiuni de execuție a codului

1. **Local (Recomandat):** Control deplin, performanță optimă, suport GPU
2. **GitHub Codespaces:** VS Code în cloud, potrivit pentru acces rapid
3. **Binder:** Jupyter în browser, gratuit, dar cu resurse limitate
4. **Azure ML Notebooks:** Opțiune pentru companii, cu suport GPU
5. **Google Colab:** Încărcați notebookurile individual; este disponibil un nivel gratuit cu GPU

### Lucrul cu notebookuri

- Notebookurile sunt concepute pentru a fi rulate celulă cu celulă, în scopul învățării
- Multe notebookuri descarcă seturi de date la prima rulare (poate dura ceva timp)
- Unele modele necesită un GPU pentru durate de antrenare rezonabile
- Se folosesc modele preantrenate ori de câte ori este posibil, pentru a reduce necesarul de resurse de calcul

### Considerații privind performanța

- Lecțiile ulterioare de viziune computerizată (CNN-uri, GAN-uri) beneficiază de GPU
- Lecțiile despre transformere PLN pot necesita multă memorie RAM
- Antrenarea de la zero este educativă, dar consumă mult timp
- Exemplele de transfer learning reduc timpul de antrenare

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Declinare a responsabilității**:
Acest document a fost tradus folosind serviciul de traducere AI [Co-op Translator](https://github.com/Azure/co-op-translator). În timp ce ne străduim pentru acuratețe, vă rugăm să rețineți că traducerile automate pot conține erori sau inexactități. Documentul original în limba sa nativă trebuie considerat sursa autorizată. Pentru informații critice, se recomandă traducerea profesională realizată de un om. Nu ne asumăm responsabilitatea pentru eventualele neînțelegeri sau interpretări greșite care decurg din utilizarea acestei traduceri.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->