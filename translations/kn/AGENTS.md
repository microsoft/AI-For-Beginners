# AGENTS.md

## ಪ್ರಾಜೆಕ್ಟ್ ಅವಲೋಕನ

AI for Beginners ಕೃತಕ ಬುದ್ಧಿಮತ್ತೆಯ ಮೂಲಭೂತ ವಿಷಯಗಳನ್ನು ಒಳಗೊಂಡ 12 ವಾರಗಳ, 24 ಪಾಠಗಳ ಸಮಗ್ರ ಪಠ್ಯಕ್ರಮವಾಗಿದೆ. ಈ ಶೈಕ್ಷಣಿಕ ರೆಪೊಸಿಟರಿಯಲ್ಲಿ Jupyter Notebooks, ರಸಪ್ರಶ್ನೆಗಳು ಮತ್ತು ಪ್ರಾಯೋಗಿಕ ಪ್ರಯೋಗಾಲಯಗಳನ್ನು ಬಳಸುವ ಅಭ್ಯಾಸಾತ್ಮಕ ಪಾಠಗಳಿವೆ. ಪಠ್ಯಕ್ರಮದಲ್ಲಿ ಇವು ಸೇರಿವೆ:

- ಜ್ಞಾನ ಪ್ರಾತಿನಿಧ್ಯ ಮತ್ತು ತಜ್ಞ ವ್ಯವಸ್ಥೆಗಳೊಂದಿಗೆ ಸಾಂಕೇತಿಕ AI
- TensorFlow ಮತ್ತು PyTorch ಬಳಸಿ ನ್ಯೂರಲ್ ನೆಟ್‌ವರ್ಕ್‌ಗಳು ಮತ್ತು ಆಳವಾದ ಕಲಿಕೆ
- ಕಂಪ್ಯೂಟರ್ ದೃಷ್ಟಿಯ ತಂತ್ರಗಳು ಮತ್ತು ವಾಸ್ತುಶಿಲ್ಪಗಳು
- ಸ್ವಾಭಾವಿಕ ಭಾಷಾ ಸಂಸ್ಕರಣೆ (NLP) ಟ್ರಾನ್ಸ್‌ಫಾರ್ಮರ್‌ಗಳು ಮತ್ತು BERT ಸೇರಿದಂತೆ
- ವಿಶೇಷ ವಿಷಯಗಳು: ಜೆನೆಟಿಕ್ ಅಲ್ಗಾರಿದಮ್‌ಗಳು, ಬಲವರ್ಧಿತ ಕಲಿಕೆ, ಬಹು-ಏಜೆಂಟ್ ವ್ಯವಸ್ಥೆಗಳು
- AI ನೈತಿಕತೆ ಮತ್ತು ಜವಾಬ್ದಾರಿಯುತ AI ತತ್ವಗಳು

**ಪ್ರಮುಖ ತಂತ್ರಜ್ಞಾನಗಳು:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್‌ಗಾಗಿ)

**ವಾಸ್ತುಶಿಲ್ಪ:** ವಿಷಯ ಕ್ಷೇತ್ರಗಳ ಪ್ರಕಾರ ಸಂಘಟಿಸಲಾದ Jupyter Notebooks ಹೊಂದಿರುವ ಶೈಕ್ಷಣಿಕ ವಿಷಯಗಳ ರೆಪೊಸಿಟರಿ; ಜೊತೆಗೆ Vue.js ಆಧಾರಿತ ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್ ಮತ್ತು ವ್ಯಾಪಕ ಬಹುಭಾಷಾ ಬೆಂಬಲವಿದೆ.

## ಸೆಟಪ್ ಆಜ್ಞೆಗಳು

### ಪ್ರಾಥಮಿಕ ಅಭಿವೃದ್ಧಿ ಪರಿಸರ (Python/Jupyter)

ಈ ಪಠ್ಯಕ್ರಮವನ್ನು Python ಮತ್ತು Jupyter Notebooks ಬಳಸಿ ನಡೆಸುವಂತೆ ವಿನ್ಯಾಸಗೊಳಿಸಲಾಗಿದೆ. miniconda ಬಳಸುವುದು ಶಿಫಾರಸು ಮಾಡಲಾದ ವಿಧಾನ:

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

### ಪರ್ಯಾಯ: devcontainer ಬಳಸುವುದು

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್ ಸೆಟಪ್

ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್ ಪ್ರತ್ಯೇಕ Vue.js ಅಪ್ಲಿಕೇಶನ್ ಆಗಿದ್ದು, ಇಲ್ಲಿ ಇದೆ `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## ಅಭಿವೃದ್ಧಿ ಕಾರ್ಯವಿಧಾನ

### Jupyter Notebooks ಜೊತೆ ಕೆಲಸ ಮಾಡುವುದು

1. **ಸ್ಥಳೀಯ ಅಭಿವೃದ್ಧಿ:**
   - conda ಪರಿಸರವನ್ನು ಸಕ್ರಿಯಗೊಳಿಸಿ: `conda activate ai4beg`
   - Jupyter ಪ್ರಾರಂಭಿಸಿ: `jupyter notebook` ಅಥವಾ `jupyter lab`
   - ಪಾಠದ ಫೋಲ್ಡರ್‌ಗಳಿಗೆ ಹೋಗಿ `.ipynb` ಫೈಲ್‌ಗಳನ್ನು
   - ಪಾಠಗಳನ್ನು ಅನುಸರಿಸಲು ಸೆಲ್‌ಗಳನ್ನು ಸಂವಾದಾತ್ಮಕವಾಗಿ ಚಲಾಯಿಸಿ

2. **Python ವಿಸ್ತರಣೆಯೊಂದಿಗೆ VS Code:**
   - ರೆಪೊಸಿಟರಿಯನ್ನು VS Code ನಲ್ಲಿ ತೆರೆಯಿರಿ
   - Python ವಿಸ್ತರಣೆಯನ್ನು ಸ್ಥಾಪಿಸಿ
   - VS Code ಸ್ವಯಂಚಾಲಿತವಾಗಿ conda ಪರಿಸರವನ್ನು ಪತ್ತೆಹಚ್ಚಿ ಬಳಸುತ್ತದೆ
   - ಫೈಲ್‌ಗಳನ್ನು `.ipynb` VS Code ನಲ್ಲೇ ನೇರವಾಗಿ ತೆರೆಯಿರಿ

3. **ಕ್ಲೌಡ್ ಅಭಿವೃದ್ಧಿ:**
   - **GitHub Codespaces:** "Code" → "Codespaces" → "Create codespace on main" ಕ್ಲಿಕ್ ಮಾಡಿ
   - **Binder:** ಬ್ರೌಸರ್‌ನಲ್ಲಿ ಪ್ರಾರಂಭಿಸಲು README ನಲ್ಲಿರುವ Binder ಬ್ಯಾಡ್ಜ್ ಬಳಸಿ
   - ಗಮನಿಸಿ: Binder ಸಂಪನ್ಮೂಲಗಳು ಸೀಮಿತವಾಗಿವೆ ಮತ್ತು ವೆಬ್ ಪ್ರವೇಶಕ್ಕೆ ಕೆಲವು ನಿರ್ಬಂಧಗಳಿವೆ

### ಮುಂದುವರಿದ ಪಾಠಗಳಿಗೆ GPU ಬೆಂಬಲ

ನಂತರದ ಪಾಠಗಳಿಗೆ GPU ವೇಗವರ್ಧನೆಯಿಂದ ಬಹಳ ಪ್ರಯೋಜನವಾಗುತ್ತದೆ:

- **Azure Data Science VM:** GPU ಬೆಂಬಲವಿರುವ NC ಸರಣಿಯ VM ಗಳನ್ನು ಬಳಸಿ
- **Azure Machine Learning:** GPU ಕಂಪ್ಯೂಟ್‌ನೊಂದಿಗೆ ನೋಟ್‌ಬುಕ್ ವೈಶಿಷ್ಟ್ಯಗಳನ್ನು ಬಳಸಿ
- **Google Colab:** ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ಒಂದೊಂದಾಗಿ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ (ಉಚಿತ GPU ಬೆಂಬಲವಿದೆ)

### ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್ ಅಭಿವೃದ್ಧಿ

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## ಪರೀಕ್ಷಾ ಸೂಚನೆಗಳು

ಇದು ಸಾಫ್ಟ್‌ವೇರ್ ಪರೀಕ್ಷೆಗಿಂತ ಕಲಿಕಾ ವಿಷಯಗಳ ಮೇಲೆ ಗಮನಹರಿಸುವ ಶೈಕ್ಷಣಿಕ ರೆಪೊಸಿಟರಿಯಾಗಿದೆ. ಸಾಂಪ್ರದಾಯಿಕ ಪರೀಕ್ಷಾ ಸೂಟ್ ಇಲ್ಲ.

### ಮೌಲ್ಯೀಕರಣ ವಿಧಾನಗಳು:

1. **Jupyter Notebooks:** ಕೋಡ್ ಉದಾಹರಣೆಗಳು ಸರಿಯಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತಿವೆಯೇ ಎಂದು ಪರಿಶೀಲಿಸಲು ಸೆಲ್‌ಗಳನ್ನು ಕ್ರಮವಾಗಿ ಚಲಾಯಿಸಿ
2. **ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್ ಪರೀಕ್ಷೆ:** ಅಭಿವೃದ್ಧಿ ಸರ್ವರ್ ಮೂಲಕ ಕೈಯಾರೆ ಪರೀಕ್ಷಿಸಿ
3. **ಅನುವಾದ ಮೌಲ್ಯೀಕರಣ:** ಅನುವಾದಿತ ವಿಷಯವನ್ನು ಪರಿಶೀಲಿಸಿ `translations/` ಫೋಲ್ಡರ್‌ನಲ್ಲಿ
4. **ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್‌ನ ಲಿಂಟಿಂಗ್:** `npm run lint` ನಲ್ಲಿ `etc/quiz-app/`

### ಕೋಡ್ ಉದಾಹರಣೆಗಳನ್ನು ಚಲಾಯಿಸುವುದು:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## ಕೋಡ್ ಶೈಲಿ

### Python ಕೋಡ್ ಶೈಲಿ

- ಶೈಕ್ಷಣಿಕ ಕೋಡ್‌ಗಾಗಿ ಪ್ರಮಾಣಿತ Python ಸಂಪ್ರದಾಯಗಳನ್ನು ಅನುಸರಿಸಿ
- ಆಪ್ಟಿಮೈಜೇಶನ್‌ಗಿಂತ ಕಲಿಕೆಗೆ ಆದ್ಯತೆ ನೀಡುವ ಸ್ಪಷ್ಟ, ಓದಲು ಸುಲಭವಾದ ಕೋಡ್
- ಪ್ರಮುಖ ಪರಿಕಲ್ಪನೆಗಳನ್ನು ವಿವರಿಸುವ ಕಾಮೆಂಟ್‌ಗಳು
- Jupyter Notebook ಗೆ ಸೂಕ್ತವಾಗಿರಲಿ: ಸಾಧ್ಯವಾದಷ್ಟು ಸೆಲ್‌ಗಳು ಸ್ವಯಂ-ಪೂರ್ಣವಾಗಿರಬೇಕು
- ಪಾಠದ ವಿಷಯಕ್ಕೆ ಕಟ್ಟುನಿಟ್ಟಾದ ಲಿಂಟಿಂಗ್ ಅವಶ್ಯಕತೆಗಳಿಲ್ಲ

### JavaScript/Vue.js (ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್)

- ಇದರಲ್ಲಿರುವ ESLint ಸಂರಚನೆ `etc/quiz-app/eslint.config.js`
- ಚಲಾಯಿಸಿ `npm run lint` ಸಮಸ್ಯೆಗಳನ್ನು ಪರಿಶೀಲಿಸಲು ಅಥವಾ `npm run lint -- --fix` ತಿದ್ದುಪಡಿಗಳನ್ನು ಅನ್ವಯಿಸಲು
- Vite ಮತ್ತು Node.js 24 LTS ಜೊತೆಗೆ Vue 3 Options API ಸಂಪ್ರದಾಯಗಳು
- ಕಾಂಪೊನೆಂಟ್ ಆಧಾರಿತ ವಾಸ್ತುಶಿಲ್ಪ

### ಫೈಲ್ ಸಂಘಟನೆ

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

## ಬಿಲ್ಡ್ ಮತ್ತು ನಿಯೋಜನೆ

### Jupyter ವಿಷಯ

ಬಿಲ್ಡ್ ಪ್ರಕ್ರಿಯೆ ಅಗತ್ಯವಿಲ್ಲ - Jupyter Notebooks ಅನ್ನು ನೇರವಾಗಿ ಚಲಾಯಿಸಲಾಗುತ್ತದೆ.

### ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್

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

### ದಸ್ತಾವೇಜೀಕರಣ ಸೈಟ್

ದಸ್ತಾವೇಜೀಕರಣಕ್ಕಾಗಿ ರೆಪೊಸಿಟರಿಯು Docsify ಬಳಸುತ್ತದೆ:
- `index.html` ಪ್ರವೇಶ ಬಿಂದುವಾಗಿ ಕಾರ್ಯನಿರ್ವಹಿಸುತ್ತದೆ
- ಬಿಲ್ಡ್ ಅಗತ್ಯವಿಲ್ಲ - GitHub Pages ಮೂಲಕ ನೇರವಾಗಿ ಒದಗಿಸಲಾಗುತ್ತದೆ
- ಇಲ್ಲಿ ತೆರೆಯಿರಿ: https://microsoft.github.io/AI-For-Beginners/

## ಕೊಡುಗೆ ನೀಡುವ ಮಾರ್ಗಸೂಚಿಗಳು

### Pull Request ಪ್ರಕ್ರಿಯೆ

1. **ಶೀರ್ಷಿಕೆಯ ಸ್ವರೂಪ:** ಬದಲಾವಣೆಯನ್ನು ವಿವರಿಸುವ ಸ್ಪಷ್ಟ, ವಿವರಣಾತ್ಮಕ ಶೀರ್ಷಿಕೆಗಳು
2. **CLA ಅವಶ್ಯಕತೆ:** Microsoft CLA ಗೆ ಸಹಿ ಮಾಡಿರಬೇಕು (ಸ್ವಯಂಚಾಲಿತ ಪರಿಶೀಲನೆ)
3. **ವಿಷಯ ಮಾರ್ಗಸೂಚಿಗಳು:**
   - ಶೈಕ್ಷಣಿಕ ಗಮನ ಮತ್ತು ಆರಂಭಿಕರಿಗೆ ಸ್ನೇಹಪರ ವಿಧಾನವನ್ನು ಕಾಪಾಡಿಕೊಳ್ಳಿ
   - ನೋಟ್‌ಬುಕ್‌ಗಳಲ್ಲಿನ ಎಲ್ಲಾ ಕೋಡ್ ಉದಾಹರಣೆಗಳನ್ನು ಪರೀಕ್ಷಿಸಿ
   - ನೋಟ್‌ಬುಕ್‌ಗಳು ಆರಂಭದಿಂದ ಕೊನೆಯವರೆಗೆ ಚಲಿಸುತ್ತವೆ ಎಂಬುದನ್ನು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ
   - ಇಂಗ್ಲಿಷ್ ವಿಷಯವನ್ನು ಬದಲಾಯಿಸಿದರೆ ಅನುವಾದಗಳನ್ನು ನವೀಕರಿಸಿ
4. **ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್ ಬದಲಾವಣೆಗಳು:** ಚಲಾಯಿಸಿ `npm run lint` ಕಮಿಟ್ ಮಾಡುವ ಮೊದಲು

### ಅನುವಾದ ಕೊಡುಗೆಗಳು

- co-op-translator ಬಳಸಿ GitHub Actions ಮೂಲಕ ಅನುವಾದಗಳನ್ನು ಸ್ವಯಂಚಾಲಿತಗೊಳಿಸಲಾಗಿದೆ
- ಕೈಯಾರೆ ಮಾಡಿದ ಅನುವಾದಗಳನ್ನು ಇಲ್ಲಿ ಇರಿಸಿ `translations/<language-code>/`
- ರಸಪ್ರಶ್ನೆ ಅನುವಾದಗಳು ಇಲ್ಲಿ `etc/quiz-app/src/assets/translations/`
- ಬೆಂಬಲಿತ ಭಾಷೆಗಳು: 40ಕ್ಕೂ ಹೆಚ್ಚು ಭಾಷೆಗಳು (ಪೂರ್ಣ ಪಟ್ಟಿಗಾಗಿ README ನೋಡಿ)

### ಸಕ್ರಿಯ ಕೊಡುಗೆ ಕ್ಷೇತ್ರಗಳು

ಪ್ರಸ್ತುತ ಅಗತ್ಯಗಳಿಗಾಗಿ ನೋಡಿ `etc/CONTRIBUTING.md` ನಲ್ಲಿ:
- ಆಳವಾದ ಬಲವರ್ಧಿತ ಕಲಿಕೆ ವಿಭಾಗಗಳು
- ಆಬ್ಜೆಕ್ಟ್ ಡಿಟೆಕ್ಷನ್ ಸುಧಾರಣೆಗಳು
- ಹೆಸರಿಸಲಾದ ಘಟಕ ಗುರುತಿಸುವಿಕೆಯ ಉದಾಹರಣೆಗಳು
- ಕಸ್ಟಮ್ ಎಂಬೆಡಿಂಗ್ ತರಬೇತಿ ಮಾದರಿಗಳು

## ಪರಿಸರ ಸಂರಚನೆ

### ಅಗತ್ಯ ಅವಲಂಬನೆಗಳು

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

### ಪರಿಸರ ಚರಗಳು

ಮೂಲ ಬಳಕೆಗೆ ವಿಶೇಷ ಪರಿಸರ ಚರಗಳು ಅಗತ್ಯವಿಲ್ಲ.

Azure ನಿಯೋಜನೆಗಳಿಗಾಗಿ (ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (Azure ಮೂಲಕ ಸ್ವಯಂಚಾಲಿತವಾಗಿ ಹೊಂದಿಸಲಾಗುತ್ತದೆ)

## ಡೀಬಗ್ ಮಾಡುವುದು ಮತ್ತು ದೋಷನಿವಾರಣೆ

### ಸಾಮಾನ್ಯ ಸಮಸ್ಯೆಗಳು

**ಸಮಸ್ಯೆ:** Conda ಪರಿಸರ ರಚನೆ ವಿಫಲವಾಗುತ್ತದೆ
- **ಪರಿಹಾರ:** ಮೊದಲು conda ನವೀಕರಿಸಿ: `conda update conda -y`
- ಸಾಕಷ್ಟು ಡಿಸ್ಕ್ ಸ್ಥಳವಿದೆ ಎಂದು ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ (50GB ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ)

**ಸಮಸ್ಯೆ:** Jupyter ಕರ್ನಲ್ ಕಂಡುಬಂದಿಲ್ಲ
- **ಪರಿಹಾರ:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**ಸಮಸ್ಯೆ:** ನೋಟ್‌ಬುಕ್‌ಗಳಲ್ಲಿ GPU ಪತ್ತೆಯಾಗಿಲ್ಲ
- **ಪರಿಹಾರ:** 
  - CUDA ಸ್ಥಾಪನೆಯನ್ನು ಪರಿಶೀಲಿಸಿ: `nvidia-smi`
  - PyTorch GPU ಅನ್ನು ಪರಿಶೀಲಿಸಿ: `python -c "import torch; print(torch.cuda.is_available())"`
  - TensorFlow GPU ಅನ್ನು ಪರಿಶೀಲಿಸಿ: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**ಸಮಸ್ಯೆ:** ರಸಪ್ರಶ್ನೆ ಅಪ್ಲಿಕೇಶನ್ ಪ್ರಾರಂಭವಾಗುತ್ತಿಲ್ಲ
- **ಪರಿಹಾರ:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**ಸಮಸ್ಯೆ:** Binder ಸಮಯ ಮೀರಿಸುತ್ತದೆ ಅಥವಾ ಡೌನ್‌ಲೋಡ್‌ಗಳನ್ನು ನಿರ್ಬಂಧಿಸುತ್ತದೆ
- **ಪರಿಹಾರ:** ಉತ್ತಮ ಸಂಪನ್ಮೂಲ ಪ್ರವೇಶಕ್ಕಾಗಿ GitHub Codespaces ಅಥವಾ ಸ್ಥಳೀಯ ಸೆಟಪ್ ಬಳಸಿ

### ಮೆಮೊರಿ ಸಮಸ್ಯೆಗಳು

ಕೆಲವು ಪಾಠಗಳಿಗೆ ಗಣನೀಯ ಪ್ರಮಾಣದ RAM ಅಗತ್ಯವಿದೆ (8GB ಅಥವಾ ಹೆಚ್ಚಿನದು ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ):
- ಸಂಪನ್ಮೂಲ-ತೀವ್ರ ಪಾಠಗಳಿಗೆ ಕ್ಲೌಡ್ VM ಗಳನ್ನು ಬಳಸಿ
- ಮಾದರಿಗಳಿಗೆ ತರಬೇತಿ ನೀಡುವಾಗ ಇತರ ಅಪ್ಲಿಕೇಶನ್‌ಗಳನ್ನು ಮುಚ್ಚಿ
- ಮೆಮೊರಿ ಸಾಲದಿದ್ದರೆ ನೋಟ್‌ಬುಕ್‌ಗಳಲ್ಲಿನ ಬ್ಯಾಚ್ ಗಾತ್ರಗಳನ್ನು ಕಡಿಮೆ ಮಾಡಿ

## ಹೆಚ್ಚುವರಿ ಟಿಪ್ಪಣಿಗಳು

### ಕೋರ್ಸ್ ಬೋಧಕರಿಗಾಗಿ

- ನೋಡಿ `lessons/0-course-setup/for-teachers.md` ಬೋಧನಾ ಮಾರ್ಗದರ್ಶನಕ್ಕಾಗಿ
- ಪಾಠಗಳು ಸ್ವಯಂಪೂರ್ಣವಾಗಿದ್ದು, ಕ್ರಮವಾಗಿ ಅಥವಾ ಪ್ರತ್ಯೇಕವಾಗಿ ಆಯ್ದು ಬೋಧಿಸಬಹುದು
- ಅಂದಾಜು ಅವಧಿ: ವಾರಕ್ಕೆ 2 ಪಾಠಗಳಂತೆ 12 ವಾರಗಳು

### ಕ್ಲೌಡ್ ಸಂಪನ್ಮೂಲಗಳು

- **ವಿದ್ಯಾರ್ಥಿಗಳಿಗಾಗಿ Azure:** ವಿದ್ಯಾರ್ಥಿಗಳಿಗೆ ಉಚಿತ ಕ್ರೆಡಿಟ್‌ಗಳು ಲಭ್ಯವಿವೆ
- **Microsoft Learn:** ಪೂರಕ ಕಲಿಕಾ ಮಾರ್ಗಗಳಿಗೆ ಪಾಠಗಳಾದ್ಯಂತ ಲಿಂಕ್‌ಗಳಿವೆ
- **Binder:** ಉಚಿತವಾದರೂ ಸಂಪನ್ಮೂಲಗಳು ಸೀಮಿತವಾಗಿವೆ ಮತ್ತು ಕೆಲವು ನೆಟ್‌ವರ್ಕ್ ನಿರ್ಬಂಧಗಳಿವೆ

### ಕೋಡ್ ಕಾರ್ಯಗತಗೊಳಿಸುವ ಆಯ್ಕೆಗಳು

1. **ಸ್ಥಳೀಯ (ಶಿಫಾರಸು ಮಾಡಲಾಗಿದೆ):** ಪೂರ್ಣ ನಿಯಂತ್ರಣ, ಅತ್ಯುತ್ತಮ ಕಾರ್ಯಕ್ಷಮತೆ, GPU ಬೆಂಬಲ
2. **GitHub Codespaces:** ಕ್ಲೌಡ್ ಆಧಾರಿತ VS Code, ತ್ವರಿತ ಪ್ರವೇಶಕ್ಕೆ ಸೂಕ್ತ
3. **Binder:** ಬ್ರೌಸರ್ ಆಧಾರಿತ Jupyter, ಉಚಿತವಾದರೂ ಸೀಮಿತ
4. **Azure ML Notebooks:** GPU ಬೆಂಬಲವಿರುವ ಎಂಟರ್‌ಪ್ರೈಸ್ ಆಯ್ಕೆ
5. **Google Colab:** ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ಒಂದೊಂದಾಗಿ ಅಪ್‌ಲೋಡ್ ಮಾಡಿ; ಉಚಿತ GPU ಶ್ರೇಣಿ ಲಭ್ಯವಿದೆ

### ನೋಟ್‌ಬುಕ್‌ಗಳೊಂದಿಗೆ ಕೆಲಸ ಮಾಡುವುದು

- ಕಲಿಕೆಗಾಗಿ ನೋಟ್‌ಬುಕ್‌ಗಳನ್ನು ಸೆಲ್‌ಗಟ್ಟಲೆ ಚಲಾಯಿಸುವಂತೆ ವಿನ್ಯಾಸಗೊಳಿಸಲಾಗಿದೆ
- ಅನೇಕ ನೋಟ್‌ಬುಕ್‌ಗಳು ಮೊದಲ ಬಾರಿ ಚಲಾಯಿಸಿದಾಗ ಡೇಟಾಸೆಟ್‌ಗಳನ್ನು ಡೌನ್‌ಲೋಡ್ ಮಾಡುತ್ತವೆ (ಸಮಯ ತೆಗೆದುಕೊಳ್ಳಬಹುದು)
- ಕೆಲವು ಮಾದರಿಗಳಿಗೆ ಸಮಂಜಸವಾದ ತರಬೇತಿ ಸಮಯಕ್ಕಾಗಿ GPU ಅಗತ್ಯವಿದೆ
- ಕಂಪ್ಯೂಟ್ ಅವಶ್ಯಕತೆಗಳನ್ನು ಕಡಿಮೆ ಮಾಡಲು ಸಾಧ್ಯವಾದಲ್ಲಿ ಪೂರ್ವತರಬೇತಿಗೊಳಿಸಿದ ಮಾದರಿಗಳನ್ನು ಬಳಸಲಾಗುತ್ತದೆ

### ಕಾರ್ಯಕ್ಷಮತೆಯ ಪರಿಗಣನೆಗಳು

- ನಂತರದ ಕಂಪ್ಯೂಟರ್ ದೃಷ್ಟಿ ಪಾಠಗಳು (CNNಗಳು, GANಗಳು) GPU ನಿಂದ ಪ್ರಯೋಜನ ಪಡೆಯುತ್ತವೆ
- NLP ಟ್ರಾನ್ಸ್‌ಫಾರ್ಮರ್ ಪಾಠಗಳಿಗೆ ಗಣನೀಯ ಪ್ರಮಾಣದ RAM ಅಗತ್ಯವಿರಬಹುದು
- ಮೊದಲಿನಿಂದಲೇ ತರಬೇತಿ ನೀಡುವುದು ಶೈಕ್ಷಣಿಕವಾದರೂ ಸಮಯ ತೆಗೆದುಕೊಳ್ಳುತ್ತದೆ
- ಟ್ರಾನ್ಸ್‌ಫರ್ ಲರ್ನಿಂಗ್ ಉದಾಹರಣೆಗಳು ತರಬೇತಿ ಸಮಯವನ್ನು ಕಡಿಮೆ ಮಾಡುತ್ತವೆ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ಅಸ್ವೀಕಾರ**:
ಈ ದಸ್ತಾವೇಜು AI ಅನುವಾದ ಸೇವೆ [Co-op Translator](https://github.com/Azure/co-op-translator) ಬಳಸಿ ಅನುವಾದಿಸಲಾಗಿದೆ. ನಾವು ನಿಖರತೆಯನ್ನು ಸಾಧಿಸಲು ಪ್ರಯತ್ನಿಸುತ್ತಿದ್ದರೂ, ದಯವಿಟ್ಟು ಗಮನಿಸಿ, ಸ್ವಯಂಚಾಲಿತ ಅನುವಾದಗಳಲ್ಲಿ ದೋಷಗಳು ಅಥವಾ ಅಸಡ್ಡೆಗಳು ಇರಬಹುದು. ಮೂಲ ಭಾಷೆಯಲ್ಲಿರುವ ಮೂಲ ದಸ್ತಾವೇಜು ಪ್ರಾಮಾಣಿಕ ಮೂಲವೆಂದು ಪರಿಗಣಿಸಬೇಕು. ಪ್ರಮುಖ ಮಾಹಿತಿಗಾಗಿ, ವೃತ್ತಿಪರ ಮಾನವ ಅನುವಾದವನ್ನು ಶಿಫಾರಸು ಮಾಡಲಾಗುತ್ತದೆ. ಈ ಅನುವಾದವನ್ನು ಬಳಸುವ ಮೂಲಕ ಉಂಟಾಗುವ ಯಾವುದೇ ತಪ್ಪು ಅರ್ಥಗಳ ಅಥವಾ ತಪ್ಪು ವ್ಯಾಖ್ಯಾನಗಳ ಬಗ್ಗೆ ನಾವು ಹೊಣೆಗಾರರಲ್ಲ.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->