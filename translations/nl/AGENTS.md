# AGENTS.md

## Projectoverzicht

AI for Beginners is een uitgebreid curriculum van 12 weken en 24 lessen over de grondbeginselen van kunstmatige intelligentie. Deze educatieve repository bevat praktische lessen met Jupyter Notebooks, quizzen en praktijklabs. Het curriculum behandelt:

- Symbolische AI met kennisrepresentatie en expertsystemen
- Neurale netwerken en deep learning met TensorFlow en PyTorch
- Technieken en architecturen voor computer vision
- Natural Language Processing (NLP) waaronder transformers en BERT
- Gespecialiseerde onderwerpen: genetische algoritmen, reinforcement learning, multi-agentsystemen
- AI-ethiek en principes voor verantwoorde AI

**Belangrijke technologieën:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (voor de quizapp)

**Architectuur:** Educatieve contentrepository met Jupyter Notebooks, ingedeeld naar onderwerp, aangevuld met een quizapp op basis van Vue.js en uitgebreide ondersteuning voor meerdere talen.

## Installatieopdrachten

### Primaire ontwikkelomgeving (Python/Jupyter)

Het curriculum is bedoeld voor gebruik met Python en Jupyter Notebooks. De aanbevolen aanpak is het gebruik van miniconda:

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

### Alternatief: devcontainer gebruiken

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### De quizapp instellen

De quizapp is een afzonderlijke Vue.js-applicatie die zich bevindt in `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Ontwikkelworkflow

### Werken met Jupyter Notebooks

1. **Lokale ontwikkeling:**
   - Conda-omgeving activeren: `conda activate ai4beg`
   - Jupyter starten: `jupyter notebook` of `jupyter lab`
   - Navigeer naar de lesmappen en open `.ipynb` bestanden
   - Voer cellen interactief uit om de lessen te volgen

2. **VS Code met de Python-extensie:**
   - Open de repository in VS Code
   - Installeer de Python-extensie
   - VS Code detecteert en gebruikt automatisch de conda-omgeving
   - Open `.ipynb` bestanden rechtstreeks in VS Code

3. **Ontwikkeling in de cloud:**
   - **GitHub Codespaces:** Klik op "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** Gebruik de Binder-badge in README om de omgeving in de browser te starten
   - Let op: Binder heeft beperkte resources en sommige beperkingen voor webtoegang

### GPU-ondersteuning voor geavanceerde lessen

Latere lessen profiteren aanzienlijk van GPU-versnelling:

- **Azure Data Science VM:** Gebruik VM's uit de NC-serie met GPU-ondersteuning
- **Azure Machine Learning:** Gebruik notebookfuncties met GPU-rekenkracht
- **Google Colab:** Upload notebooks afzonderlijk (biedt gratis GPU-ondersteuning)

### Ontwikkeling van de quizapp

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Testinstructies

Dit is een educatieve repository die gericht is op leermateriaal en niet op softwaretests. Er is geen traditionele testsuite.

### Validatiemethoden:

1. **Jupyter Notebooks:** Voer cellen achtereenvolgens uit om te controleren of de codevoorbeelden werken
2. **Testen van de quizapp:** Handmatig testen via de ontwikkelserver
3. **Vertalingen valideren:** Controleer vertaalde content in de map `translations/` map
4. **Linting van de quizapp:** `npm run lint` in `etc/quiz-app/`

### Codevoorbeelden uitvoeren:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Codeconventies

### Python-codeconventies

- Gebruikelijke Python-conventies voor educatieve code
- Duidelijke, leesbare code waarbij leren belangrijker is dan optimalisatie
- Opmerkingen die belangrijke concepten uitleggen
- Geschikt voor Jupyter Notebooks: cellen moeten waar mogelijk zelfstandig uitvoerbaar zijn
- Er zijn geen strikte lintvereisten voor de lesinhoud

### JavaScript/Vue.js (quizapp)

- ESLint-configuratie in `etc/quiz-app/eslint.config.js`
- Voer uit `npm run lint` om problemen te controleren, of `npm run lint -- --fix` om oplossingen toe te passen
- Conventies van de Vue 3 Options API met Vite en Node.js 24 LTS
- Op componenten gebaseerde architectuur

### Bestandsorganisatie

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

## Bouwen en implementeren

### Jupyter-content

Er is geen bouwproces nodig: Jupyter Notebooks worden rechtstreeks uitgevoerd.

### Quizapplicatie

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

### Documentatiesite

De repository gebruikt Docsify voor de documentatie:
- `index.html` dient als ingangspunt
- Bouwen is niet nodig: de site wordt rechtstreeks via GitHub Pages aangeboden
- Te vinden op: https://microsoft.github.io/AI-For-Beginners/

## Richtlijnen voor bijdragen

### Pull-requestproces

1. **Titelopmaak:** Duidelijke, beschrijvende titels die de wijziging beschrijven
2. **CLA-vereiste:** De Microsoft CLA moet zijn ondertekend (geautomatiseerde controle)
3. **Richtlijnen voor content:**
   - Behoud de educatieve focus en houd de aanpak toegankelijk voor beginners
   - Test alle codevoorbeelden in notebooks
   - Controleer of notebooks van begin tot eind worden uitgevoerd
   - Werk vertalingen bij als je Engelstalige content wijzigt
4. **Wijzigingen in de quizapp:** Voer uit `npm run lint` voordat je commit

### Bijdragen aan vertalingen

- Vertalingen worden automatisch verwerkt via GitHub Actions met co-op-translator
- Handmatige vertalingen staan in `translations/<language-code>/`
- Vertalingen van de quiz staan in `etc/quiz-app/src/assets/translations/`
- Ondersteunde talen: meer dan 40 talen (zie README voor de volledige lijst)

### Actieve gebieden voor bijdragen

Zie `etc/CONTRIBUTING.md` voor actuele behoeften:
- Onderdelen over deep reinforcement learning
- Verbeteringen voor objectdetectie
- Voorbeelden van Named Entity Recognition
- Voorbeelden voor het trainen van aangepaste embeddings

## Omgevingsconfiguratie

### Vereiste afhankelijkheden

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

### Omgevingsvariabelen

Voor basisgebruik zijn geen speciale omgevingsvariabelen vereist.

Voor Azure-implementaties (quizapp):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (wordt automatisch door Azure ingesteld)

## Foutopsporing en probleemoplossing

### Veelvoorkomende problemen

**Probleem:** Het aanmaken van de conda-omgeving mislukt
- **Oplossing:** Werk conda eerst bij: `conda update conda -y`
- Zorg voor voldoende schijfruimte (50 GB aanbevolen)

**Probleem:** Jupyter-kernel niet gevonden
- **Oplossing:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Probleem:** GPU wordt niet herkend in notebooks
- **Oplossing:** 
  - Controleer de CUDA-installatie: `nvidia-smi`
  - Controleer de GPU van PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Controleer de GPU van TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Probleem:** De quizapp start niet
- **Oplossing:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Probleem:** Binder loopt vast of blokkeert downloads
- **Oplossing:** Gebruik GitHub Codespaces of een lokale installatie voor betere toegang tot resources

### Geheugenproblemen

Sommige lessen vereisen veel RAM (8 GB of meer aanbevolen):
- Gebruik cloud-VM's voor lessen die veel resources vereisen
- Sluit andere toepassingen tijdens het trainen van modellen
- Verklein de batchgrootte in notebooks als het geheugen opraakt

## Aanvullende opmerkingen

### Voor cursusdocenten

- Zie `lessons/0-course-setup/for-teachers.md` voor didactische richtlijnen
- De lessen zijn zelfstandig en kunnen in volgorde of afzonderlijk worden gegeven
- Geschatte duur: 12 weken met 2 lessen per week

### Cloudresources

- **Azure for Students:** Gratis tegoed beschikbaar voor studenten
- **Microsoft Learn:** Aanvullende leertrajecten waarnaar op verschillende plaatsen wordt verwezen
- **Binder:** Gratis, maar met beperkte resources en enkele netwerkbeperkingen

### Opties voor code-uitvoering

1. **Lokaal (Aanbevolen):** Volledige controle, beste prestaties en GPU-ondersteuning
2. **GitHub Codespaces:** VS Code in de cloud, handig voor snelle toegang
3. **Binder:** Jupyter in de browser, gratis maar beperkt
4. **Azure ML Notebooks:** Enterprise-optie met GPU-ondersteuning
5. **Google Colab:** Upload notebooks afzonderlijk; gratis GPU-laag beschikbaar

### Werken met notebooks

- Notebooks zijn bedoeld om cel voor cel uit te voeren tijdens het leren
- Veel notebooks downloaden datasets bij de eerste uitvoering (kan even duren)
- Voor sommige modellen is een GPU nodig om de training binnen redelijke tijd uit te voeren
- Waar mogelijk worden vooraf getrainde modellen gebruikt om de benodigde rekenkracht te beperken

### Prestatieoverwegingen

- Latere lessen over computer vision (CNN's, GAN's) profiteren van een GPU
- Lessen over NLP-transformers kunnen veel RAM vereisen
- Training vanaf nul is leerzaam, maar kost veel tijd
- Voorbeelden van transfer learning beperken de trainingstijd

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dit document is vertaald met behulp van de AI vertaaldienst [Co-op Translator](https://github.com/Azure/co-op-translator). Hoewel we streven naar nauwkeurigheid, dient u er rekening mee te houden dat geautomatiseerde vertalingen fouten of onnauwkeurigheden kunnen bevatten. Het originele document in de oorspronkelijke taal moet worden beschouwd als de gezaghebbende bron. Voor kritieke informatie wordt professionele menselijke vertaling aanbevolen. Wij zijn niet aansprakelijk voor eventuele misverstanden of verkeerde interpretaties die voortvloeien uit het gebruik van deze vertaling.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->