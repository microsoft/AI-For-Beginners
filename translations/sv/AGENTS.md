# AGENTS.md

## Projektöversikt

AI for Beginners är en omfattande läroplan på 12 veckor och 24 lektioner som täcker grunderna i artificiell intelligens. Det här utbildningsarkivet innehåller praktiska lektioner med Jupyter-anteckningsböcker, frågesporter och praktiska laborationer. Läroplanen omfattar:

- Symbolisk AI med kunskapsrepresentation och expertsystem
- Neurala nätverk och djupinlärning med TensorFlow och PyTorch
- Datorseendetekniker och arkitekturer
- Bearbetning av naturligt språk (NLP) inklusive transformermodeller och BERT
- Specialiserade ämnen: genetiska algoritmer, förstärkningsinlärning och multiagentsystem
- AI-etik och principer för ansvarsfull AI

**Viktiga tekniker:** Python 3, Jupyter-anteckningsböcker, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (för frågesportsappen)

**Arkitektur:** Utbildningsinnehåll i ett arkiv med Jupyter-anteckningsböcker organiserade efter ämnesområden, kompletterat med en frågesportsapplikation baserad på Vue.js och omfattande stöd för flera språk.

## Installationskommandon

### Primär utvecklingsmiljö (Python/Jupyter)

Läroplanen är utformad för att köras med Python och Jupyter-anteckningsböcker. Vi rekommenderar att du använder miniconda:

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

### Alternativ: använda devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Konfiguration av frågesportsappen

Frågesportsappen är en separat Vue.js-applikation som finns i `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Arbetsflöde för utveckling

### Arbeta med Jupyter-anteckningsböcker

1. **Lokal utveckling:**
   - Aktivera conda-miljön: `conda activate ai4beg`
   - Starta Jupyter: `jupyter notebook` eller `jupyter lab`
   - Gå till lektionsmapparna och öppna `.ipynb` filer
   - Kör cellerna interaktivt för att följa lektionerna

2. **VS Code med Python-tillägget:**
   - Öppna arkivet i VS Code
   - Installera Python-tillägget
   - VS Code identifierar och använder automatiskt conda-miljön
   - Öppna `.ipynb` filer direkt i VS Code

3. **Molnbaserad utveckling:**
   - **GitHub Codespaces:** Klicka på ”Code” → ”Codespaces” → ”Create codespace on main”
   - **Binder:** Använd Binder-märket i README för att starta i webbläsaren
   - Obs! Binder har begränsade resurser och vissa begränsningar för webbtillgång

### GPU-stöd för avancerade lektioner

Senare lektioner har stor nytta av GPU-acceleration:

- **Azure Data Science VM:** Använd virtuella NC-seriemaskiner med GPU-stöd
- **Azure Machine Learning:** Använd anteckningsboksfunktioner med GPU-beräkning
- **Google Colab:** Ladda upp anteckningsböcker en i taget (har kostnadsfritt GPU-stöd)

### Utveckling av frågesportsappen

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Testinstruktioner

Det här är ett utbildningsarkiv med fokus på läromaterial snarare än programvarutestning. Det finns ingen traditionell testsvit.

### Valideringsmetoder:

1. **Jupyter-anteckningsböcker:** Kör cellerna i ordning för att kontrollera att kodexemplen fungerar
2. **Testning av frågesportsappen:** Manuell testning via utvecklingsservern
3. **Validering av översättningar:** Kontrollera det översatta innehållet i `translations/` mappen
4. **Lintning av frågesportsappen:** `npm run lint` i `etc/quiz-app/`

### Köra kodexempel:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Kodstil

### Kodstil för Python

- Följ standardkonventioner för Python i utbildningskod
- Skriv tydlig och lättläst kod med fokus på inlärning snarare än optimering
- Kommentarer som förklarar viktiga begrepp
- Anpassade för Jupyter-anteckningsböcker: cellerna bör vara fristående när det är möjligt
- Inga strikta krav på lintning för lektionsinnehåll

### JavaScript/Vue.js (frågesportsappen)

- ESLint-konfiguration i `etc/quiz-app/eslint.config.js`
- Kör `npm run lint` för att kontrollera problem eller `npm run lint -- --fix` för att åtgärda dem
- Konventioner för Vue 3 Options API med Vite och Node.js 24 LTS
- Komponentbaserad arkitektur

### Filorganisation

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

## Bygg och driftsättning

### Jupyter-innehåll

Ingen byggprocess krävs – Jupyter-anteckningsböcker körs direkt.

### Frågesportsapplikation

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

### Dokumentationswebbplats

Arkivet använder Docsify för dokumentationen:
- `index.html` fungerar som startpunkt
- Ingen byggprocess krävs – innehållet publiceras direkt via GitHub Pages
- Besök: https://microsoft.github.io/AI-For-Beginners/

## Riktlinjer för bidrag

### Process för pull requests

1. **Titelns format:** Tydliga och beskrivande titlar som beskriver ändringen
2. **Krav på CLA:** Microsofts CLA måste undertecknas (automatisk kontroll)
3. **Riktlinjer för innehåll:**
   - Behåll det pedagogiska fokuset och anpassa innehållet för nybörjare
   - Testa alla kodexempel i anteckningsböckerna
   - Kontrollera att anteckningsböckerna körs från början till slut
   - Uppdatera översättningarna om du ändrar engelskt innehåll
4. **Ändringar i frågesportsappen:** Kör `npm run lint` innan du gör en commit

### Bidrag till översättningar

- Översättningar automatiseras via GitHub Actions med co-op-translator
- Manuella översättningar läggs i `translations/<language-code>/`
- Översättningar av frågesporten i `etc/quiz-app/src/assets/translations/`
- Över 40 språk stöds (se README för den fullständiga listan)

### Aktuella områden för bidrag

Se `etc/CONTRIBUTING.md` för aktuella behov:
- Avsnitt om djup förstärkningsinlärning
- Förbättringar av objektdetektering
- Exempel på namngiven entitetsigenkänning
- Exempel på träning av anpassade inbäddningar

## Miljökonfiguration

### Nödvändiga beroenden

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

### Miljövariabler

Inga särskilda miljövariabler krävs för grundläggande användning.

För Azure-distributioner (frågesportsappen):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (ställs in automatiskt av Azure)

## Felsökning och problemhantering

### Vanliga problem

**Problem:** Det går inte att skapa conda-miljön
- **Lösning:** Uppdatera conda först: `conda update conda -y`
- Se till att det finns tillräckligt med diskutrymme (50 GB rekommenderas)

**Problem:** Jupyter-kärnan hittas inte
- **Lösning:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problem:** GPU:n identifieras inte i anteckningsböckerna
- **Lösning:** 
  - Kontrollera CUDA-installationen: `nvidia-smi`
  - Kontrollera PyTorch-GPU: `python -c "import torch; print(torch.cuda.is_available())"`
  - Kontrollera TensorFlow-GPU: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problem:** Frågesportsappen startar inte
- **Lösning:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problem:** Binder får tidsgräns eller blockerar nedladdningar
- **Lösning:** Använd GitHub Codespaces eller en lokal konfiguration för bättre tillgång till resurser

### Minnesproblem

Vissa lektioner kräver mycket RAM (8 GB eller mer rekommenderas):
- Använd virtuella molnmaskiner för resurskrävande lektioner
- Stäng andra program när du tränar modeller
- Minska batchstorlekarna i anteckningsböckerna om minnet tar slut

## Ytterligare information

### För kurslärare

- Se `lessons/0-course-setup/for-teachers.md` för vägledning om undervisning
- Lektionerna är fristående och kan undervisas i ordning eller väljas ut individuellt
- Beräknad tidsåtgång: 12 veckor med 2 lektioner per vecka

### Molnresurser

- **Azure for Students:** Kostnadsfria krediter finns tillgängliga för studenter
- **Microsoft Learn:** Kompletterande lärvägar länkas till på olika ställen
- **Binder:** Kostnadsfritt, men med begränsade resurser och vissa nätverksbegränsningar

### Alternativ för kodkörning

1. **Lokalt (Rekommenderas):** Full kontroll, bäst prestanda och GPU-stöd
2. **GitHub Codespaces:** Molnbaserat VS Code, bra för snabb åtkomst
3. **Binder:** Webbläsarbaserad Jupyter, kostnadsfritt men begränsat
4. **Azure ML Notebooks:** Företagsalternativ med GPU-stöd
5. **Google Colab:** Ladda upp anteckningsböcker en i taget; kostnadsfri GPU-nivå finns tillgänglig

### Arbeta med anteckningsböcker

- Anteckningsböckerna är utformade för att köras cell för cell som en del av inlärningen
- Många anteckningsböcker laddar ned datauppsättningar första gången de körs (kan ta tid)
- Vissa modeller kräver en GPU för att träningstiderna ska bli rimliga
- Förtränade modeller används när det är möjligt för att minska beräkningskraven

### Prestandaöverväganden

- Senare lektioner i datorseende (CNN:er, GAN:er) har nytta av GPU
- Lektioner om NLP-transformermodeller kan kräva mycket RAM
- Träning från grunden är lärorikt men tidskrävande
- Exempel på transfer learning minimerar träningstiden

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->