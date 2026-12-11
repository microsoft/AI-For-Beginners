# AGENTS.md

## Projektübersicht

AI for Beginners ist ein umfassender Lehrplan mit 12 Wochen und 24 Lektionen, der die Grundlagen der künstlichen Intelligenz behandelt. Dieses Bildungs-Repository umfasst praktische Lektionen mit Jupyter Notebooks, Quizzen und Übungen zum Mitmachen. Der Lehrplan behandelt:

- Symbolische KI mit Wissensrepräsentation und Expertensystemen
- Neuronale Netze und Deep Learning mit TensorFlow und PyTorch
- Computer-Vision-Techniken und -Architekturen
- Verarbeitung natürlicher Sprache (NLP) einschließlich Transformers und BERT
- Spezialisierte Themen: genetische Algorithmen, Reinforcement Learning, Multi-Agenten-Systeme
- KI-Ethik und Grundsätze für verantwortungsvolle KI

**Wichtige Technologien:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (für die Quiz-App)

**Architektur:** Repository mit Lerninhalten und nach Themenbereichen geordneten Jupyter Notebooks, ergänzt durch eine auf Vue.js basierende Quiz-Anwendung und umfassende Unterstützung für mehrere Sprachen.

## Einrichtungsbefehle

### Primäre Entwicklungsumgebung (Python/Jupyter)

Der Lehrplan ist für die Ausführung mit Python und Jupyter Notebooks konzipiert. Empfohlen wird die Verwendung von miniconda:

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

### Alternative: devcontainer verwenden

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Einrichtung der Quiz-Anwendung

Die Quiz-App ist eine separate Vue.js-Anwendung und befindet sich in `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Entwicklungsablauf

### Arbeiten mit Jupyter Notebooks

1. **Lokale Entwicklung:**
   - Conda-Umgebung aktivieren: `conda activate ai4beg`
   - Jupyter starten: `jupyter notebook` oder `jupyter lab`
   - Zu den Lektionen-Ordnern navigieren und die `.ipynb` Dateien
   - Zellen interaktiv ausführen, um den Lektionen zu folgen

2. **VS Code mit der Python-Erweiterung:**
   - Repository in VS Code öffnen
   - Python-Erweiterung installieren
   - VS Code erkennt die Conda-Umgebung automatisch und verwendet sie
   - Dateien direkt in VS Code `.ipynb` öffnen

3. **Cloud-Entwicklung:**
   - **GitHub Codespaces:** Auf "Code" → "Codespaces" → "Create codespace on main" klicken
   - **Binder:** Das Binder-Badge in der README verwenden, um die Umgebung im Browser zu starten
   - Hinweis: Binder bietet nur begrenzte Ressourcen und unterliegt einigen Einschränkungen beim Webzugriff

### GPU-Unterstützung für fortgeschrittene Lektionen

Spätere Lektionen profitieren erheblich von der GPU-Beschleunigung:

- **Azure Data Science VM:** NC-VMs mit GPU-Unterstützung verwenden
- **Azure Machine Learning:** Notebook-Funktionen mit GPU-Rechenleistung verwenden
- **Google Colab:** Notebooks einzeln hochladen (bietet kostenlose GPU-Unterstützung)

### Entwicklung der Quiz-App

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Testanweisungen

Dieses Repository ist auf Lerninhalte statt auf Softwaretests ausgerichtet. Es gibt keine herkömmliche Testsuite.

### Validierungsansätze:

1. **Jupyter Notebooks:** Zellen nacheinander ausführen, um zu überprüfen, ob die Codebeispiele funktionieren
2. **Testen der Quiz-App:** Manuelle Tests über den Entwicklungsserver
3. **Validierung der Übersetzungen:** Übersetzte Inhalte im `translations/` Ordner überprüfen
4. **Linting der Quiz-App:** `npm run lint` in `etc/quiz-app/`

### Codebeispiele ausführen:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Codestil

### Python-Codestil

- Übliche Python-Konventionen für Lerncode
- Klarer, gut lesbarer Code, bei dem das Lernen Vorrang vor der Optimierung hat
- Kommentare, die wichtige Konzepte erklären
- Jupyter-Notebook-freundlich: Zellen sollten nach Möglichkeit eigenständig ausführbar sein
- Keine strengen Linting-Anforderungen für Lerninhalte

### JavaScript/Vue.js (Quiz-App)

- ESLint-Konfiguration in `etc/quiz-app/eslint.config.js`
- Ausführen `npm run lint` um Probleme zu überprüfen, oder `npm run lint -- --fix` um Korrekturen anzuwenden
- Konventionen der Vue-3-Options-API mit Vite und Node.js 24 LTS
- Komponentenbasierte Architektur

### Dateiorganisation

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

## Erstellen und Bereitstellen

### Jupyter-Inhalte

Es ist kein Build-Prozess erforderlich – Jupyter Notebooks werden direkt ausgeführt.

### Quiz-Anwendung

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

### Dokumentationswebsite

Das Repository verwendet Docsify für die Dokumentation:
- `index.html` dient als Einstiegspunkt
- Kein Build erforderlich – die Inhalte werden direkt über GitHub Pages bereitgestellt
- Zugriff unter: https://microsoft.github.io/AI-For-Beginners/

## Richtlinien für Beiträge

### Ablauf für Pull Requests

1. **Titelformat:** Klare, aussagekräftige Titel, die die Änderung beschreiben
2. **CLA-Anforderung:** Die Microsoft-CLA muss unterzeichnet werden (automatisierte Prüfung)
3. **Richtlinien für Inhalte:**
   - Den Bildungsfokus und die anfängerfreundliche Ausrichtung beibehalten
   - Alle Codebeispiele in den Notebooks testen
   - Sicherstellen, dass die Notebooks vollständig und ohne Unterbrechungen ausgeführt werden können
   - Übersetzungen aktualisieren, wenn englische Inhalte geändert werden
4. **Änderungen an der Quiz-App:** Ausführen `npm run lint` vor dem Committen

### Beiträge zu Übersetzungen

- Übersetzungen werden mithilfe von co-op-translator über GitHub Actions automatisiert
- Manuelle Übersetzungen gehören in `translations/<language-code>/`
- Quiz-Übersetzungen in `etc/quiz-app/src/assets/translations/`
- Unterstützte Sprachen: über 40 Sprachen (Die vollständige Liste findest du in der README)

### Aktuelle Bereiche für Beiträge

Siehe `etc/CONTRIBUTING.md` für den aktuellen Bedarf:
- Abschnitte zu Deep Reinforcement Learning
- Verbesserungen bei der Objekterkennung
- Beispiele zur Erkennung benannter Entitäten
- Beispiele für das Training eigener Embeddings

## Umgebungskonfiguration

### Erforderliche Abhängigkeiten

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

### Umgebungsvariablen

Für die grundlegende Nutzung sind keine besonderen Umgebungsvariablen erforderlich.

Für Azure-Bereitstellungen (der Quiz-App):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (wird automatisch von Azure festgelegt)

## Debugging und Fehlerbehebung

### Häufige Probleme

**Problem:** Erstellung der Conda-Umgebung schlägt fehl
- **Lösung:** Conda zuerst aktualisieren: `conda update conda -y`
- Ausreichend Speicherplatz sicherstellen (50 GB empfohlen)

**Problem:** Jupyter-Kernel nicht gefunden
- **Lösung:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problem:** GPU wird in Notebooks nicht erkannt
- **Lösung:** 
  - CUDA-Installation überprüfen: `nvidia-smi`
  - PyTorch-GPU überprüfen: `python -c "import torch; print(torch.cuda.is_available())"`
  - TensorFlow-GPU überprüfen: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problem:** Quiz-App startet nicht
- **Lösung:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problem:** Bei Binder kommt es zu Zeitüberschreitungen oder Downloads werden blockiert
- **Lösung:** Für besseren Zugriff auf Ressourcen GitHub Codespaces oder eine lokale Einrichtung verwenden

### Speicherprobleme

Einige Lektionen erfordern viel Arbeitsspeicher (Mindestens 8 GB empfohlen):
- Für ressourcenintensive Lektionen Cloud-VMs verwenden
- Beim Trainieren von Modellen andere Anwendungen schließen
- Bei knappem Arbeitsspeicher die Batch-Größen in den Notebooks reduzieren

## Zusätzliche Hinweise

### Für Kursleitende

- Siehe `lessons/0-course-setup/for-teachers.md` für Hinweise zum Unterrichten
- Die Lektionen sind eigenständig und können der Reihe nach oder einzeln unterrichtet werden
- Geschätzter Zeitaufwand: 12 Wochen bei 2 Lektionen pro Woche

### Cloud-Ressourcen

- **Azure for Students:** Kostenlose Guthaben für Studierende verfügbar
- **Microsoft Learn:** Ergänzende Lernpfade sind im gesamten Lehrplan verlinkt
- **Binder:** Kostenlos, aber mit begrenzten Ressourcen und einigen Netzwerkeinschränkungen

### Optionen zur Codeausführung

1. **Lokal (Empfohlen):** Volle Kontrolle, beste Leistung, GPU-Unterstützung
2. **GitHub Codespaces:** Cloudbasiertes VS Code, gut für den schnellen Zugriff
3. **Binder:** Jupyter im Browser, kostenlos, aber mit Einschränkungen
4. **Azure ML Notebooks:** Unternehmensoption mit GPU-Unterstützung
5. **Google Colab:** Notebooks einzeln hochladen; kostenlose GPU-Stufe verfügbar

### Arbeiten mit Notebooks

- Notebooks sind so konzipiert, dass sie zum Lernen Zelle für Zelle ausgeführt werden
- Viele Notebooks laden Datensätze beim ersten Ausführen herunter (das kann einige Zeit dauern)
- Für einige Modelle ist eine GPU erforderlich, damit die Trainingszeiten angemessen bleiben
- Wo möglich werden vortrainierte Modelle verwendet, um den Rechenaufwand zu verringern

### Überlegungen zur Leistung

- Spätere Lektionen zur Computer Vision (CNNs, GANs) profitieren von einer GPU
- Lektionen zu NLP-Transformern können viel Arbeitsspeicher erfordern
- Das Training von Grund auf ist lehrreich, aber zeitaufwendig
- Beispiele zum Transfer Learning verkürzen die Trainingszeit

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Haftungsausschluss**:
Dieses Dokument wurde mit dem KI-Übersetzungsdienst [Co-op Translator](https://github.com/Azure/co-op-translator) übersetzt. Obwohl wir uns um Genauigkeit bemühen, beachten Sie bitte, dass automatisierte Übersetzungen Fehler oder Ungenauigkeiten enthalten können. Das Originaldokument in seiner Ursprungssprache gilt als maßgebliche Quelle. Bei kritischen Informationen wird eine professionelle menschliche Übersetzung empfohlen. Wir übernehmen keine Haftung für Missverständnisse oder Fehlinterpretationen, die aus der Verwendung dieser Übersetzung entstehen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->