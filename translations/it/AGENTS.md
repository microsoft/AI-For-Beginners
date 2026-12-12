# AGENTS.md

## Panoramica del progetto

AI for Beginners è un programma completo di 12 settimane e 24 lezioni che tratta i fondamenti dell'intelligenza artificiale. Questo repository didattico include lezioni pratiche con Jupyter Notebooks, quiz e laboratori pratici. Il programma tratta:

- IA simbolica con rappresentazione della conoscenza e sistemi esperti
- Reti neurali e deep learning con TensorFlow e PyTorch
- Tecniche e architetture di computer vision
- Elaborazione del linguaggio naturale (NLP) inclusi transformer e BERT
- Argomenti specialistici: algoritmi genetici, apprendimento per rinforzo, sistemi multi-agente
- Etica dell'IA e principi di IA responsabile

**Tecnologie principali:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (per l'app dei quiz)

**Architettura:** Repository di contenuti didattici con Jupyter Notebooks organizzati per aree tematiche, integrato da un'applicazione quiz basata su Vue.js e da un ampio supporto multilingue.

## Comandi di configurazione

### Ambiente di sviluppo principale (Python/Jupyter)

Il programma è progettato per essere eseguito con Python e Jupyter Notebooks. L'approccio consigliato è usare miniconda:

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

### Alternativa: usare devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Configurazione dell'app dei quiz

L'app dei quiz è un'applicazione Vue.js separata, situata in `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Flusso di lavoro di sviluppo

### Lavorare con Jupyter Notebooks

1. **Sviluppo locale:**
   - Attiva l'ambiente conda: `conda activate ai4beg`
   - Avvia Jupyter: `jupyter notebook` oppure `jupyter lab`
   - Passa alle cartelle delle lezioni e apri `.ipynb` file
   - Esegui le celle in modo interattivo per seguire le lezioni

2. **VS Code con l'estensione Python:**
   - Apri il repository in VS Code
   - Installa l'estensione Python
   - VS Code rileva e utilizza automaticamente l'ambiente conda
   - Apri `.ipynb` file direttamente in VS Code

3. **Sviluppo nel cloud:**
   - **GitHub Codespaces:** Fai clic su "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** Usa il badge Binder nel README per avviare il progetto nel browser
   - Nota: Binder dispone di risorse limitate e presenta alcune restrizioni sull'accesso al Web

### Supporto GPU per le lezioni avanzate

Le lezioni successive traggono notevoli vantaggi dall'accelerazione GPU:

- **Azure Data Science VM:** Usa VM della serie NC con supporto GPU
- **Azure Machine Learning:** Usa le funzionalità dei notebook con elaborazione GPU
- **Google Colab:** Carica i notebook singolarmente (offre supporto GPU gratuito)

### Sviluppo dell'app dei quiz

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Istruzioni per i test

Questo è un repository didattico incentrato sui contenuti formativi, non sui test software. Non è presente una suite di test tradizionale.

### Approcci di convalida:

1. **Jupyter Notebooks:** Esegui le celle in sequenza per verificare che gli esempi di codice funzionino
2. **Test dell'app dei quiz:** Test manuali tramite il server di sviluppo
3. **Convalida delle traduzioni:** Controlla i contenuti tradotti nella `translations/` cartella
4. **Lint dell'app dei quiz:** `npm run lint` in `etc/quiz-app/`

### Esecuzione degli esempi di codice:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Stile del codice

### Stile del codice Python

- Convenzioni standard di Python per il codice didattico
- Codice chiaro e leggibile, privilegiando l'apprendimento rispetto all'ottimizzazione
- Commenti che spiegano i concetti chiave
- Compatibilità con Jupyter Notebook: quando possibile, le celle devono essere autonome
- Nessun requisito rigoroso di lint per i contenuti delle lezioni

### JavaScript/Vue.js (App dei quiz)

- Configurazione ESLint in `etc/quiz-app/eslint.config.js`
- Esegui `npm run lint` per verificare la presenza di problemi oppure `npm run lint -- --fix` per applicare le correzioni
- Convenzioni dell'Options API di Vue 3 con Vite e Node.js 24 LTS
- Architettura basata su componenti

### Organizzazione dei file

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

## Build e distribuzione

### Contenuti Jupyter

Non è necessario alcun processo di build: i Jupyter Notebooks vengono eseguiti direttamente.

### Applicazione quiz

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

### Sito della documentazione

Il repository utilizza Docsify per la documentazione:
- `index.html` funge da punto di ingresso
- Non è necessaria alcuna build: il sito viene pubblicato direttamente tramite GitHub Pages
- Accedi a: https://microsoft.github.io/AI-For-Beginners/

## Linee guida per i contributi

### Procedura per le pull request

1. **Formato del titolo:** Titoli chiari e descrittivi che illustrino la modifica
2. **Requisito CLA:** È necessario firmare il CLA Microsoft (controllo automatico)
3. **Linee guida per i contenuti:**
   - Mantieni l'attenzione sugli aspetti didattici e un approccio adatto ai principianti
   - Testa tutti gli esempi di codice nei notebook
   - Verifica che i notebook vengano eseguiti dall'inizio alla fine
   - Aggiorna le traduzioni se modifichi i contenuti in inglese
4. **Modifiche all'app dei quiz:** Esegui `npm run lint` prima del commit

### Contributi alle traduzioni

- Le traduzioni sono automatizzate tramite GitHub Actions usando co-op-translator
- Inserisci le traduzioni manuali in `translations/<language-code>/`
- Traduzioni dei quiz in `etc/quiz-app/src/assets/translations/`
- Lingue supportate: oltre 40 lingue (consulta il README per l'elenco completo)

### Aree di contribuzione attive

Consulta `etc/CONTRIBUTING.md` per le necessità attuali:
- Sezioni sull'apprendimento per rinforzo profondo
- Miglioramenti al rilevamento degli oggetti
- Esempi di riconoscimento di entità nominate
- Esempi di addestramento di embedding personalizzati

## Configurazione dell'ambiente

### Dipendenze richieste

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

### Variabili d'ambiente

Per l'uso di base non sono necessarie variabili d'ambiente speciali.

Per le distribuzioni Azure (app dei quiz):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (impostato automaticamente da Azure)

## Debug e risoluzione dei problemi

### Problemi comuni

**Problema:** La creazione dell'ambiente conda non riesce
- **Soluzione:** Aggiorna prima conda: `conda update conda -y`
- Assicurati di avere spazio sufficiente su disco (Si consigliano 50 GB)

**Problema:** Kernel Jupyter non trovato
- **Soluzione:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problema:** La GPU non viene rilevata nei notebook
- **Soluzione:** 
  - Verifica l'installazione di CUDA: `nvidia-smi`
  - Verifica la GPU di PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - Verifica la GPU di TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problema:** L'app dei quiz non si avvia
- **Soluzione:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problema:** Binder scade o blocca i download
- **Soluzione:** Per un accesso migliore alle risorse, usa GitHub Codespaces o una configurazione locale

### Problemi di memoria

Alcune lezioni richiedono una quantità significativa di RAM (Si consigliano almeno 8 GB):
- Usa VM cloud per le lezioni che richiedono molte risorse
- Chiudi le altre applicazioni durante l'addestramento dei modelli
- Riduci le dimensioni dei batch nei notebook se la memoria si esaurisce

## Note aggiuntive

### Per i docenti del corso

- Consulta `lessons/0-course-setup/for-teachers.md` per indicazioni didattiche
- Le lezioni sono autonome e possono essere svolte in sequenza o selezionate singolarmente
- Durata stimata: 12 settimane, con 2 lezioni a settimana

### Risorse cloud

- **Azure for Students:** Crediti gratuiti disponibili per gli studenti
- **Microsoft Learn:** Percorsi di apprendimento supplementari collegati in tutto il materiale
- **Binder:** Gratuito, ma con risorse limitate e alcune restrizioni di rete

### Opzioni di esecuzione del codice

1. **Locale (Consigliato):** Controllo completo, prestazioni ottimali, supporto GPU
2. **GitHub Codespaces:** VS Code basato sul cloud, pratico per l'accesso rapido
3. **Binder:** Jupyter nel browser, gratuito ma limitato
4. **Azure ML Notebooks:** Opzione aziendale con supporto GPU
5. **Google Colab:** Carica i notebook singolarmente; è disponibile un livello gratuito con GPU

### Lavorare con i notebook

- I notebook sono progettati per essere eseguiti cella per cella a scopo didattico
- Molti notebook scaricano i set di dati alla prima esecuzione (può richiedere tempo)
- Alcuni modelli richiedono una GPU per tempi di addestramento ragionevoli
- Quando possibile, si usano modelli preaddestrati per ridurre i requisiti di calcolo

### Considerazioni sulle prestazioni

- Le lezioni successive di computer vision (CNN, GAN) traggono vantaggio dalla GPU
- Le lezioni sui transformer NLP possono richiedere molta RAM
- L'addestramento da zero è istruttivo, ma richiede tempo
- Gli esempi di transfer learning riducono al minimo i tempi di addestramento

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Questo documento è stato tradotto utilizzando il servizio di traduzione AI [Co-op Translator](https://github.com/Azure/co-op-translator). Sebbene ci impegniamo per garantire la precisione, si prega di notare che le traduzioni automatizzate possono contenere errori o imprecisioni. Il documento originale nella sua lingua nativa deve essere considerato la fonte autorevole. Per informazioni critiche, si raccomanda una traduzione professionale effettuata da un essere umano. Non siamo responsabili per eventuali malintesi o interpretazioni errate derivanti dall’uso di questa traduzione.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->