# AGENTS.md

## Projektoversigt

AI for Beginners er et omfattende pensum på 12 uger med 24 lektioner, der dækker grundlæggende kunstig intelligens. Dette undervisningsrepository indeholder praktiske lektioner med Jupyter Notebooks, quizzer og praktiske øvelser. Pensummet dækker:

- Symbolsk AI med vidensrepræsentation og ekspertsystemer
- Neurale netværk og deep learning med TensorFlow og PyTorch
- Computer vision-teknikker og -arkitekturer
- Natural Language Processing (NLP) herunder transformere og BERT
- Specialiserede emner: genetiske algoritmer, reinforcement learning, multiagentsystemer
- AI-etik og principper for ansvarlig AI

**Nøgleteknologier:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (til quizappen)

**Arkitektur:** Repository med undervisningsindhold i Jupyter Notebooks organiseret efter emneområder, suppleret med en Vue.js-baseret quizapplikation og omfattende understøttelse af flere sprog.

## Kommandoer til opsætning

### Primært udviklingsmiljø (Python/Jupyter)

Pensummet er beregnet til at blive brugt med Python og Jupyter Notebooks. Den anbefalede fremgangsmåde er at bruge miniconda:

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

### Alternativ: Brug devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Opsætning af quizapplikationen

Quizappen er en separat Vue.js-applikation, der findes i `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Udviklingsarbejdsgang

### Arbejde med Jupyter Notebooks

1. **Lokal udvikling:**
   - Aktivér conda-miljøet: `conda activate ai4beg`
   - Start Jupyter: `jupyter notebook` eller `jupyter lab`
   - Gå til lektionsmapperne, og åbn `.ipynb` filer
   - Kør cellerne interaktivt for at følge lektionerne

2. **VS Code med Python-udvidelsen:**
   - Åbn repository i VS Code
   - Installér Python-udvidelsen
   - VS Code registrerer og bruger automatisk conda-miljøet
   - Åbn `.ipynb` filerne direkte i VS Code

3. **Udvikling i skyen:**
   - **GitHub Codespaces:** Klik på "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** Brug Binder-mærket i README til at starte i browseren
   - Bemærk: Binder har begrænsede ressourcer og visse begrænsninger for internetadgang

### GPU-understøttelse til avancerede lektioner

Senere lektioner får stor gavn af GPU-acceleration:

- **Azure Data Science VM:** Brug VM'er i NC-serien med GPU-understøttelse
- **Azure Machine Learning:** Brug notebook-funktioner med GPU-beregning
- **Google Colab:** Upload notebooks enkeltvis (har gratis GPU-understøttelse)

### Udvikling af quizappen

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Testvejledning

Dette er et undervisningsrepository med fokus på læringsindhold frem for softwaretest. Der findes ingen traditionel testpakke.

### Valideringsmetoder:

1. **Jupyter Notebooks:** Kør cellerne sekventielt for at kontrollere, at kodeeksemplerne fungerer
2. **Test af quizappen:** Manuel test via udviklingsserveren
3. **Validering af oversættelser:** Kontrollér det oversatte indhold i `translations/` mappen
4. **Linting af quizappen:** `npm run lint` i `etc/quiz-app/`

### Kørsel af kodeeksempler:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Kodestil

### Kodestil for Python

- Standardkonventioner for Python i undervisningskode
- Tydelig og læsbar kode, hvor læring prioriteres over optimering
- Kommentarer, der forklarer centrale begreber
- Velegnet til Jupyter Notebook: Cellerne bør så vidt muligt kunne køres uafhængigt
- Ingen strenge lintingkrav til lektionsindhold

### JavaScript/Vue.js (Quizappen)

- ESLint-konfiguration i `etc/quiz-app/eslint.config.js`
- Kør `npm run lint` for at kontrollere problemer eller `npm run lint -- --fix` for at anvende rettelser
- Konventioner for Vue 3 Options API med Vite og Node.js 24 LTS
- Komponentbaseret arkitektur

### Filorganisering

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

## Bygning og implementering

### Jupyter-indhold

Ingen byggeproces er nødvendig – Jupyter Notebooks køres direkte.

### Quizapplikation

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

### Dokumentationswebsted

Repository bruger Docsify til dokumentation:
- `index.html` fungerer som indgangspunkt
- Ingen bygning nødvendig – vises direkte via GitHub Pages
- Tilgås på: https://microsoft.github.io/AI-For-Beginners/

## Retningslinjer for bidrag

### Proces for pull requests

1. **Titelformat:** Klare, beskrivende titler, der beskriver ændringen
2. **CLA-krav:** Microsoft CLA skal underskrives (automatisk kontrol)
3. **Retningslinjer for indhold:**
   - Fasthold det undervisningsmæssige fokus og en tilgang, der er egnet for begyndere
   - Test alle kodeeksempler i notebooks
   - Sørg for, at notebooks kan køres fra start til slut
   - Opdatér oversættelser, hvis du ændrer engelsk indhold
4. **Ændringer i quizappen:** Kør `npm run lint` før du committer

### Bidrag til oversættelser

- Oversættelser automatiseres via GitHub Actions med co-op-translator
- Manuelle oversættelser placeres i `translations/<language-code>/`
- Quizoversættelser i `etc/quiz-app/src/assets/translations/`
- Understøttede sprog: over 40 sprog (se README for den fulde liste)

### Aktive bidragsområder

Se `etc/CONTRIBUTING.md` for aktuelle behov:
- Afsnit om deep reinforcement learning
- Forbedringer af objektdetektion
- Eksempler på navngivne enhedsgenkendelse
- Eksempler på træning af brugerdefinerede indlejringer

## Miljøkonfiguration

### Påkrævede afhængigheder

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

### Miljøvariabler

Der kræves ingen særlige miljøvariabler til grundlæggende brug.

Til Azure-implementeringer (quizappen):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (indstilles automatisk af Azure)

## Fejlfinding og problemløsning

### Almindelige problemer

**Problem:** Oprettelse af conda-miljøet mislykkes
- **Løsning:** Opdatér først conda: `conda update conda -y`
- Sørg for at have tilstrækkelig diskplads (50 GB anbefales)

**Problem:** Jupyter-kernen blev ikke fundet
- **Løsning:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problem:** GPU blev ikke fundet i notebooks
- **Løsning:** 
  - Kontrollér CUDA-installationen: `nvidia-smi`
  - Kontrollér PyTorch-GPU: `python -c "import torch; print(torch.cuda.is_available())"`
  - Kontrollér TensorFlow-GPU: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problem:** Quizappen vil ikke starte
- **Løsning:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problem:** Binder får timeout eller blokerer downloads
- **Løsning:** Brug GitHub Codespaces eller en lokal opsætning for bedre adgang til ressourcer

### Problemer med hukommelse

Nogle lektioner kræver betydelig RAM (8 GB eller mere anbefales):
- Brug cloud-VM'er til ressourcekrævende lektioner
- Luk andre programmer, når du træner modeller
- Reducér batchstørrelserne i notebooks, hvis du løber tør for hukommelse

## Yderligere bemærkninger

### Til kursusinstruktører

- Se `lessons/0-course-setup/for-teachers.md` for vejledning i undervisningen
- Lektionerne er selvstændige og kan gennemgås i rækkefølge eller vælges enkeltvis
- Forventet varighed: 12 uger med 2 lektioner om ugen

### Cloudressourcer

- **Azure for Students:** Studerende kan få gratis kreditter
- **Microsoft Learn:** Supplerende læringsforløb er linket til undervejs
- **Binder:** Gratis, men med begrænsede ressourcer og visse netværksbegrænsninger

### Muligheder for kodekørsel

1. **Lokalt (Anbefalet):** Fuld kontrol, bedst ydeevne, GPU-understøttelse
2. **GitHub Codespaces:** VS Code i skyen, velegnet til hurtig adgang
3. **Binder:** Browserbaseret Jupyter, gratis, men begrænset
4. **Azure ML Notebooks:** Virksomhedsløsning med GPU-understøttelse
5. **Google Colab:** Upload notebooks enkeltvis; gratis GPU-niveau er tilgængeligt

### Arbejde med notebooks

- Notebooks er beregnet til at blive kørt celle for celle som en del af læringen
- Mange notebooks downloader datasæt første gang, de køres (kan tage tid)
- Nogle modeller kræver en GPU for at kunne trænes inden for en rimelig tid
- Fortrænede modeller bruges, hvor det er muligt, for at reducere behovet for beregningsressourcer

### Ydeevneovervejelser

- Senere lektioner i computer vision (CNN'er, GAN'er) får gavn af en GPU
- Lektioner om NLP-transformere kan kræve betydelig RAM
- Træning fra bunden er lærerigt, men tidskrævende
- Eksempler på transfer learning minimerer træningstiden

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->