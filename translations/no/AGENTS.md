# AGENTS.md

## Prosjektoversikt

AI for Beginners er et omfattende 12-ukerspensum med 24 leksjoner som dekker grunnleggende kunstig intelligens. Dette pedagogiske repositoriet inneholder praktiske leksjoner med Jupyter Notebooks, quizer og praktiske laboratorieøvelser. Pensumet dekker:

- Symbolsk KI med kunnskapsrepresentasjon og ekspertsystemer
- Nevrale nettverk og dyp læring med TensorFlow og PyTorch
- Datavisjonsteknikker og -arkitekturer
- Naturlig språkbehandling (NLP) inkludert transformere og BERT
- Spesialiserte emner: genetiske algoritmer, forsterkende læring, multiagentsystemer
- KI-etikk og prinsipper for ansvarlig KI

**Nøkkelteknologier:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (for quizappen)

**Arkitektur:** Pedagogisk innholdsrepositorium med Jupyter Notebooks organisert etter emneområder, supplert med en quizapplikasjon basert på Vue.js og omfattende støtte for flere språk.

## Oppsettskommandoer

### Primært utviklingsmiljø (Python/Jupyter)

Pensumet er laget for å kjøres med Python og Jupyter Notebooks. Den anbefalte fremgangsmåten er å bruke miniconda:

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

### Alternativ: Bruk devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Oppsett av quizapplikasjonen

Quizappen er en separat Vue.js-applikasjon som ligger i `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Utviklingsarbeidsflyt

### Arbeid med Jupyter Notebooks

1. **Lokal utvikling:**
   - Aktiver conda-miljøet: `conda activate ai4beg`
   - Start Jupyter: `jupyter notebook` eller `jupyter lab`
   - Gå til leksjonsmappene og åpne `.ipynb` filene
   - Kjør cellene interaktivt for å følge leksjonene

2. **VS Code med Python-utvidelsen:**
   - Åpne repositoriet i VS Code
   - Installer Python-utvidelsen
   - VS Code finner og bruker conda-miljøet automatisk
   - Åpne `.ipynb` filene direkte i VS Code

3. **Skybasert utvikling:**
   - **GitHub Codespaces:** Klikk på «Code» → «Codespaces» → «Create codespace on main»
   - **Binder:** Bruk Binder-merket i README for å åpne i nettleseren
   - Merk: Binder har begrensede ressurser og enkelte begrensninger for nettilgang

### GPU-støtte for avanserte leksjoner

Senere leksjoner har stor nytte av GPU-akselerasjon:

- **Azure Data Science VM:** Bruk virtuelle maskiner i NC-serien med GPU-støtte
- **Azure Machine Learning:** Bruk notatbokfunksjonene med GPU-beregning
- **Google Colab:** Last opp notatbøkene enkeltvis (har gratis GPU-støtte)

### Utvikling av quizappen

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Instruksjoner for testing

Dette er et pedagogisk repositorium med fokus på læringsinnhold snarere enn programvaretesting. Det finnes ingen tradisjonell testpakke.

### Valideringsmetoder:

1. **Jupyter Notebooks:** Kjør cellene i rekkefølge for å kontrollere at kodeeksemplene fungerer
2. **Testing av quizappen:** Manuell testing via utviklingsserveren
3. **Validering av oversettelser:** Kontroller det oversatte innholdet i `translations/` mappen
4. **Linting av quizappen:** `npm run lint` i `etc/quiz-app/`

### Kjøring av kodeeksempler:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Kodestil

### Python-kodestil

- Følg vanlige Python-konvensjoner for pedagogisk kode
- Skriv tydelig og lesbar kode, og prioriter læring fremfor optimalisering
- Kommentarer som forklarer viktige konsepter
- Tilpasset Jupyter Notebook: cellene bør være selvstendige der det er mulig
- Det stilles ingen strenge krav til linting av leksjonsinnhold

### JavaScript/Vue.js (Quizapp)

- ESLint-konfigurasjon i `etc/quiz-app/eslint.config.js`
- Kjør `npm run lint` for å se etter problemer, eller `npm run lint -- --fix` for å rette dem
- Vue 3-konvensjoner for Options API med Vite og Node.js 24 LTS
- Komponentbasert arkitektur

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

## Bygging og distribusjon

### Jupyter-innhold

Ingen byggeprosess er nødvendig – Jupyter Notebooks kjøres direkte.

### Quizapplikasjon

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

### Dokumentasjonsnettsted

Repositoriet bruker Docsify til dokumentasjonen:
- `index.html` fungerer som inngangspunkt
- Ingen bygging er nødvendig – innholdet publiseres direkte via GitHub Pages
- Gå til: https://microsoft.github.io/AI-For-Beginners/

## Retningslinjer for bidrag

### Prosess for pull requests

1. **Tittelformat:** Bruk tydelige og beskrivende titler som forklarer endringen
2. **Krav om CLA:** Microsoft CLA må være signert (automatisert kontroll)
3. **Retningslinjer for innhold:**
   - Behold det pedagogiske fokuset og en tilnærming som passer for nybegynnere
   - Test alle kodeeksempler i notatbøkene
   - Kontroller at notatbøkene kjører fra start til slutt
   - Oppdater oversettelsene hvis du endrer engelsk innhold
4. **Endringer i quizappen:** Kjør `npm run lint` før du committer

### Bidrag til oversettelser

- Oversettelser automatiseres via GitHub Actions med co-op-translator
- Manuelle oversettelser legges i `translations/<language-code>/`
- Quizoversettelser i `etc/quiz-app/src/assets/translations/`
- Støttede språk: over 40 språk (se README for hele listen)

### Aktive bidragsområder

Se `etc/CONTRIBUTING.md` for aktuelle behov:
- Deler om dyp forsterkende læring
- Forbedringer av objektdeteksjon
- Eksempler på navngitt enhetsgjenkjenning
- Eksempler på trening av egendefinerte embedding-er

## Miljøkonfigurasjon

### Nødvendige avhengigheter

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

Ingen spesielle miljøvariabler er nødvendige for grunnleggende bruk.

For Azure-distribusjoner (quizappen):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (settes automatisk av Azure)

## Feilsøking

### Vanlige problemer

**Problem:** Oppretting av conda-miljøet mislykkes
- **Løsning:** Oppdater conda først: `conda update conda -y`
- Sørg for at det er nok diskplass (50 GB anbefales)

**Problem:** Jupyter-kjernen ble ikke funnet
- **Løsning:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problem:** GPU-en oppdages ikke i notatbøkene
- **Løsning:** 
  - Kontroller CUDA-installasjonen: `nvidia-smi`
  - Kontroller PyTorch GPU: `python -c "import torch; print(torch.cuda.is_available())"`
  - Kontroller TensorFlow GPU: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problem:** Quizappen starter ikke
- **Løsning:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problem:** Binder får tidsavbrudd eller blokkerer nedlastinger
- **Løsning:** Bruk GitHub Codespaces eller et lokalt oppsett for bedre tilgang til ressurser

### Minneproblemer

Noen leksjoner krever mye RAM (8 GB eller mer anbefales):
- Bruk virtuelle maskiner i skyen til ressurskrevende leksjoner
- Lukk andre programmer når du trener modeller
- Reduser batchstørrelsene i notatbøkene hvis du går tom for minne

## Ytterligere merknader

### For kursinstruktører

- Se `lessons/0-course-setup/for-teachers.md` for veiledning om undervisning
- Leksjonene er selvstendige og kan undervises i rekkefølge eller velges enkeltvis
- Anslått tidsbruk: 12 uker med 2 leksjoner per uke

### Skyressurser

- **Azure for Students:** Gratis kreditter er tilgjengelige for studenter
- **Microsoft Learn:** Supplerende læringsløp er lenket til gjennom hele materialet
- **Binder:** Gratis, men med begrensede ressurser og enkelte nettverksbegrensninger

### Alternativer for kodekjøring

1. **Lokalt (Anbefalt):** Full kontroll, best ytelse og GPU-støtte
2. **GitHub Codespaces:** Skybasert VS Code, godt egnet for rask tilgang
3. **Binder:** Nettleserbasert Jupyter, gratis, men begrenset
4. **Azure ML Notebooks:** Bedriftsalternativ med GPU-støtte
5. **Google Colab:** Last opp notatbøkene enkeltvis; gratis GPU-nivå er tilgjengelig

### Arbeid med notatbøker

- Notatbøkene er laget for å kjøres celle for celle som del av læringen
- Mange notatbøker laster ned datasett første gang de kjøres (kan ta tid)
- Noen modeller krever GPU for å kunne trenes på rimelig tid
- Forhåndstrente modeller brukes der det er mulig, for å redusere beregningsbehovet

### Ytelseshensyn

- Senere leksjoner i datavisjon (CNN-er, GAN-er) har nytte av GPU
- Leksjoner om NLP-transformere kan kreve mye RAM
- Trening fra bunnen av er lærerikt, men tidkrevende
- Eksempler på overføringslæring reduserer treningstiden

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->