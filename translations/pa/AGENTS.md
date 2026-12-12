# AGENTS.md

## ਪ੍ਰੋਜੈਕਟ ਦੀ ਝਲਕ

AI for Beginners, ਕ੍ਰਿਤ੍ਰਿਮ ਬੁੱਧੀ ਦੇ ਬੁਨਿਆਦੀ ਸਿਧਾਂਤਾਂ ਨੂੰ ਸਮੇਟਣ ਵਾਲਾ 12 ਹਫ਼ਤਿਆਂ ਦਾ, 24 ਪਾਠਾਂ ਦਾ ਵਿਸਤ੍ਰਿਤ ਪਾਠਕ੍ਰਮ ਹੈ। ਇਸ ਵਿਦਿਅਕ ਰਿਪੋਜ਼ਿਟਰੀ ਵਿੱਚ Jupyter Notebooks, ਕਵਿਜ਼ ਅਤੇ ਵਿਹਾਰਕ ਲੈਬਾਂ ਰਾਹੀਂ ਅਮਲੀ ਪਾਠ ਸ਼ਾਮਲ ਹਨ। ਪਾਠਕ੍ਰਮ ਵਿੱਚ ਇਹ ਵਿਸ਼ੇ ਸ਼ਾਮਲ ਹਨ:

- ਗਿਆਨ ਦੀ ਪ੍ਰਤੀਨਿਧਤਾ ਅਤੇ ਮਾਹਿਰ ਪ੍ਰਣਾਲੀਆਂ ਨਾਲ ਪ੍ਰਤੀਕਾਤਮਕ AI
- TensorFlow ਅਤੇ PyTorch ਨਾਲ ਨਿਊਰਲ ਨੈੱਟਵਰਕ ਅਤੇ ਡੀਪ ਲਰਨਿੰਗ
- ਕੰਪਿਊਟਰ ਵਿਜ਼ਨ ਦੀਆਂ ਤਕਨੀਕਾਂ ਅਤੇ ਆਰਕੀਟੈਕਚਰ
- ਕੁਦਰਤੀ ਭਾਸ਼ਾ ਪ੍ਰੋਸੈਸਿੰਗ (NLP) ਜਿਸ ਵਿੱਚ ਟ੍ਰਾਂਸਫਾਰਮਰ ਅਤੇ BERT ਸ਼ਾਮਲ ਹਨ
- ਵਿਸ਼ੇਸ਼ ਵਿਸ਼ੇ: ਜੈਨੇਟਿਕ ਐਲਗੋਰਿਦਮ, ਰੀਇਨਫੋਰਸਮੈਂਟ ਲਰਨਿੰਗ, ਮਲਟੀ-ਏਜੰਟ ਸਿਸਟਮ
- AI ਨੈਤਿਕਤਾ ਅਤੇ ਜ਼ਿੰਮੇਵਾਰ AI ਦੇ ਸਿਧਾਂਤ

**ਮੁੱਖ ਤਕਨੀਕਾਂ:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (ਕਵਿਜ਼ ਐਪ ਲਈ)

**ਆਰਕੀਟੈਕਚਰ:** ਇਹ ਵਿਦਿਅਕ ਸਮੱਗਰੀ ਦੀ ਰਿਪੋਜ਼ਿਟਰੀ ਹੈ, ਜਿਸ ਵਿੱਚ Jupyter Notebooks ਵਿਸ਼ਿਆਂ ਅਨੁਸਾਰ ਸੰਗਠਿਤ ਹਨ। ਇਸ ਦੇ ਨਾਲ Vue.js-ਆਧਾਰਿਤ ਕਵਿਜ਼ ਐਪਲੀਕੇਸ਼ਨ ਅਤੇ ਕਈ ਭਾਸ਼ਾਵਾਂ ਲਈ ਵਿਸਤ੍ਰਿਤ ਸਹਾਇਤਾ ਵੀ ਹੈ।

## ਸੈਟਅੱਪ ਕਮਾਂਡਾਂ

### ਮੁੱਖ ਵਿਕਾਸ ਵਾਤਾਵਰਣ (Python/Jupyter)

ਇਹ ਪਾਠਕ੍ਰਮ Python ਅਤੇ Jupyter Notebooks ਨਾਲ ਚਲਾਉਣ ਲਈ ਤਿਆਰ ਕੀਤਾ ਗਿਆ ਹੈ। ਸਿਫ਼ਾਰਸ਼ੀ ਤਰੀਕਾ miniconda ਦੀ ਵਰਤੋਂ ਕਰਨਾ ਹੈ:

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

### ਵਿਕਲਪ: devcontainer ਦੀ ਵਰਤੋਂ

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### ਕਵਿਜ਼ ਐਪ ਦਾ ਸੈਟਅੱਪ

ਕਵਿਜ਼ ਐਪ ਇੱਕ ਵੱਖਰੀ Vue.js ਐਪਲੀਕੇਸ਼ਨ ਹੈ, ਜੋ ਇੱਥੇ ਸਥਿਤ ਹੈ `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## ਵਿਕਾਸ ਕਾਰਜ-ਪ੍ਰਵਾਹ

### Jupyter Notebooks ਨਾਲ ਕੰਮ ਕਰਨਾ

1. **ਸਥਾਨਕ ਵਿਕਾਸ:**
   - conda ਵਾਤਾਵਰਣ ਸਰਗਰਮ ਕਰੋ: `conda activate ai4beg`
   - Jupyter ਸ਼ੁਰੂ ਕਰੋ: `jupyter notebook` ਜਾਂ `jupyter lab`
   - ਪਾਠਾਂ ਵਾਲੇ ਫੋਲਡਰਾਂ ਵਿੱਚ ਜਾਓ ਅਤੇ ਖੋਲ੍ਹੋ `.ipynb` ਫ਼ਾਈਲਾਂ
   - ਪਾਠਾਂ ਦੀ ਪਾਲਣਾ ਕਰਨ ਲਈ ਸੈੱਲਾਂ ਨੂੰ ਇੰਟਰਐਕਟਿਵ ਢੰਗ ਨਾਲ ਚਲਾਓ

2. **Python ਐਕਸਟੈਂਸ਼ਨ ਨਾਲ VS Code:**
   - ਰਿਪੋਜ਼ਿਟਰੀ ਨੂੰ VS Code ਵਿੱਚ ਖੋਲ੍ਹੋ
   - Python ਐਕਸਟੈਂਸ਼ਨ ਸਥਾਪਤ ਕਰੋ
   - VS Code ਆਪਣੇ ਆਪ conda ਵਾਤਾਵਰਣ ਨੂੰ ਪਛਾਣ ਕੇ ਵਰਤਦਾ ਹੈ
   - ਖੋਲ੍ਹੋ `.ipynb` ਫ਼ਾਈਲਾਂ ਸਿੱਧੇ VS Code ਵਿੱਚ

3. **ਕਲਾਉਡ ਵਿੱਚ ਵਿਕਾਸ:**
   - **GitHub Codespaces:** "Code" → "Codespaces" → "Create codespace on main" 'ਤੇ ਕਲਿੱਕ ਕਰੋ
   - **Binder:** ਬ੍ਰਾਊਜ਼ਰ ਵਿੱਚ ਖੋਲ੍ਹਣ ਲਈ README ਉੱਤੇ Binder ਬੈਜ ਵਰਤੋ
   - ਨੋਟ: Binder ਦੇ ਸਰੋਤ ਸੀਮਿਤ ਹਨ ਅਤੇ ਵੈੱਬ ਤੱਕ ਪਹੁੰਚ ਉੱਤੇ ਕੁਝ ਪਾਬੰਦੀਆਂ ਹਨ

### ਉੱਨਤ ਪਾਠਾਂ ਲਈ GPU ਸਹਾਇਤਾ

ਅਗਲੇ ਪਾਠਾਂ ਵਿੱਚ GPU ਐਕਸਲਰੇਸ਼ਨ ਨਾਲ ਕਾਫ਼ੀ ਲਾਭ ਹੁੰਦਾ ਹੈ:

- **Azure Data Science VM:** GPU ਸਹਾਇਤਾ ਵਾਲੀਆਂ NC-ਸੀਰੀਜ਼ ਦੀਆਂ VM ਵਰਤੋ
- **Azure Machine Learning:** GPU ਕੰਪਿਊਟ ਵਾਲੀਆਂ ਨੋਟਬੁੱਕ ਵਿਸ਼ੇਸ਼ਤਾਵਾਂ ਵਰਤੋ
- **Google Colab:** ਨੋਟਬੁੱਕਾਂ ਨੂੰ ਇੱਕ-ਇੱਕ ਕਰਕੇ ਅੱਪਲੋਡ ਕਰੋ (ਇਸ ਵਿੱਚ ਮੁਫ਼ਤ GPU ਸਹਾਇਤਾ ਹੈ)

### ਕਵਿਜ਼ ਐਪ ਦਾ ਵਿਕਾਸ

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## ਟੈਸਟਿੰਗ ਹਦਾਇਤਾਂ

ਇਹ ਰਿਪੋਜ਼ਿਟਰੀ ਸਾਫ਼ਟਵੇਅਰ ਟੈਸਟਿੰਗ ਦੀ ਬਜਾਏ ਸਿੱਖਣ ਵਾਲੀ ਸਮੱਗਰੀ ਉੱਤੇ ਕੇਂਦ੍ਰਿਤ ਹੈ। ਇਸ ਵਿੱਚ ਕੋਈ ਰਵਾਇਤੀ ਟੈਸਟ ਸੂਟ ਨਹੀਂ ਹੈ।

### ਜਾਂਚ ਦੇ ਤਰੀਕੇ:

1. **Jupyter Notebooks:** ਕੋਡ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਜਾਂਚਣ ਲਈ ਸੈੱਲਾਂ ਨੂੰ ਕ੍ਰਮਵਾਰ ਚਲਾਓ
2. **ਕਵਿਜ਼ ਐਪ ਦੀ ਟੈਸਟਿੰਗ:** ਵਿਕਾਸ ਸਰਵਰ ਰਾਹੀਂ ਹੱਥੀਂ ਟੈਸਟਿੰਗ
3. **ਅਨੁਵਾਦ ਦੀ ਜਾਂਚ:** ਅਨੁਵਾਦ ਕੀਤੀ ਸਮੱਗਰੀ ਦੀ ਜਾਂਚ ਕਰੋ `translations/` ਫੋਲਡਰ
4. **ਕਵਿਜ਼ ਐਪ ਦੀ ਲਿੰਟਿੰਗ:** `npm run lint` ਵਿੱਚ `etc/quiz-app/`

### ਕੋਡ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਚਲਾਉਣਾ:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## ਕੋਡ ਸ਼ੈਲੀ

### Python ਕੋਡ ਸ਼ੈਲੀ

- ਵਿਦਿਅਕ ਕੋਡ ਲਈ ਮਿਆਰੀ Python ਰਵਾਇਤਾਂ
- ਸਿੱਖਣ ਨੂੰ ਤਰਜੀਹ ਦੇਣ ਵਾਲਾ ਸਾਫ਼ ਅਤੇ ਪੜ੍ਹਨਯੋਗ ਕੋਡ, ਨਾ ਕਿ ਅਨੁਕੂਲਨ
- ਮੁੱਖ ਧਾਰਨਾਵਾਂ ਸਮਝਾਉਣ ਵਾਲੀਆਂ ਟਿੱਪਣੀਆਂ
- Jupyter Notebook-ਅਨੁਕੂਲ: ਜਿੱਥੇ ਸੰਭਵ ਹੋਵੇ, ਸੈੱਲ ਆਪਣੇ ਆਪ ਵਿੱਚ ਪੂਰੇ ਹੋਣੇ ਚਾਹੀਦੇ ਹਨ
- ਪਾਠ ਸਮੱਗਰੀ ਲਈ ਲਿੰਟਿੰਗ ਦੀਆਂ ਕੋਈ ਸਖ਼ਤ ਲੋੜਾਂ ਨਹੀਂ ਹਨ

### JavaScript/Vue.js (ਕਵਿਜ਼ ਐਪ)

- ਵਿੱਚ ESLint ਸੰਰਚਨਾ `etc/quiz-app/eslint.config.js`
- ਚਲਾਓ `npm run lint` ਸਮੱਸਿਆਵਾਂ ਦੀ ਜਾਂਚ ਲਈ ਜਾਂ `npm run lint -- --fix` ਉਨ੍ਹਾਂ ਨੂੰ ਠੀਕ ਕਰਨ ਲਈ
- Vite ਅਤੇ Node.js 24 LTS ਨਾਲ Vue 3 Options API ਦੀਆਂ ਰਵਾਇਤਾਂ
- ਕੰਪੋਨੈਂਟ-ਆਧਾਰਿਤ ਆਰਕੀਟੈਕਚਰ

### ਫ਼ਾਈਲਾਂ ਦੀ ਵਿਵਸਥਾ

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

## ਬਿਲਡ ਅਤੇ ਡਿਪਲੌਇਮੈਂਟ

### Jupyter ਸਮੱਗਰੀ

ਕਿਸੇ ਬਿਲਡ ਪ੍ਰਕਿਰਿਆ ਦੀ ਲੋੜ ਨਹੀਂ — Jupyter Notebooks ਸਿੱਧੀਆਂ ਚਲਾਈਆਂ ਜਾਂਦੀਆਂ ਹਨ।

### ਕਵਿਜ਼ ਐਪਲੀਕੇਸ਼ਨ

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

### ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਸਾਈਟ

ਇਹ ਰਿਪੋਜ਼ਿਟਰੀ ਦਸਤਾਵੇਜ਼ੀਕਰਨ ਲਈ Docsify ਵਰਤਦੀ ਹੈ:
- `index.html` ਦਾਖ਼ਲਾ ਬਿੰਦੂ ਵਜੋਂ ਕੰਮ ਕਰਦਾ ਹੈ
- ਬਿਲਡ ਦੀ ਲੋੜ ਨਹੀਂ — GitHub Pages ਰਾਹੀਂ ਸਿੱਧਾ ਉਪਲਬਧ ਹੈ
- ਇੱਥੇ ਪਹੁੰਚੋ: https://microsoft.github.io/AI-For-Beginners/

## ਯੋਗਦਾਨ ਦੇਣ ਲਈ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼

### Pull Request ਦੀ ਪ੍ਰਕਿਰਿਆ

1. **ਸਿਰਲੇਖ ਦਾ ਫਾਰਮੈਟ:** ਬਦਲਾਅ ਦਾ ਸਪਸ਼ਟ ਅਤੇ ਵਰਣਨਾਤਮਕ ਸਿਰਲੇਖ
2. **CLA ਦੀ ਲੋੜ:** Microsoft CLA 'ਤੇ ਦਸਤਖ਼ਤ ਹੋਣੇ ਲਾਜ਼ਮੀ ਹਨ (ਸਵੈਚਾਲਿਤ ਜਾਂਚ)
3. **ਸਮੱਗਰੀ ਲਈ ਦਿਸ਼ਾ-ਨਿਰਦੇਸ਼:**
   - ਵਿਦਿਅਕ ਧਿਆਨ ਅਤੇ ਸ਼ੁਰੂਆਤੀਆਂ ਲਈ ਸੁਗਮ ਢੰਗ ਬਰਕਰਾਰ ਰੱਖੋ
   - ਨੋਟਬੁੱਕਾਂ ਵਿੱਚ ਕੋਡ ਦੀਆਂ ਸਾਰੀਆਂ ਉਦਾਹਰਨਾਂ ਦੀ ਜਾਂਚ ਕਰੋ
   - ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਨੋਟਬੁੱਕਾਂ ਸ਼ੁਰੂ ਤੋਂ ਅੰਤ ਤੱਕ ਚੱਲਦੀਆਂ ਹਨ
   - ਅੰਗਰੇਜ਼ੀ ਸਮੱਗਰੀ ਵਿੱਚ ਸੋਧ ਕਰਨ ਵੇਲੇ ਅਨੁਵਾਦ ਅੱਪਡੇਟ ਕਰੋ
4. **ਕਵਿਜ਼ ਐਪ ਵਿੱਚ ਬਦਲਾਅ:** ਚਲਾਓ `npm run lint` ਕਮਿਟ ਕਰਨ ਤੋਂ ਪਹਿਲਾਂ

### ਅਨੁਵਾਦ ਵਿੱਚ ਯੋਗਦਾਨ

- co-op-translator ਦੀ ਵਰਤੋਂ ਕਰਕੇ GitHub Actions ਰਾਹੀਂ ਅਨੁਵਾਦ ਸਵੈਚਾਲਿਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ
- ਹੱਥੀਂ ਕੀਤੇ ਅਨੁਵਾਦ ਇੱਥੇ ਰੱਖੋ `translations/<language-code>/`
- ਕਵਿਜ਼ ਦੇ ਅਨੁਵਾਦ ਇੱਥੇ ਰੱਖੋ `etc/quiz-app/src/assets/translations/`
- ਸਮਰਥਿਤ ਭਾਸ਼ਾਵਾਂ: 40 ਤੋਂ ਵੱਧ ਭਾਸ਼ਾਵਾਂ (ਪੂਰੀ ਸੂਚੀ ਲਈ README ਵੇਖੋ)

### ਯੋਗਦਾਨ ਦੇ ਸਰਗਰਮ ਖੇਤਰ

ਵੇਖੋ `etc/CONTRIBUTING.md` ਮੌਜੂਦਾ ਲੋੜਾਂ ਲਈ:
- ਡੀਪ ਰੀਇਨਫੋਰਸਮੈਂਟ ਲਰਨਿੰਗ ਦੇ ਭਾਗ
- ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਵਿੱਚ ਸੁਧਾਰ
- ਨਾਮਿਤ ਇਕਾਈ ਦੀ ਪਛਾਣ ਦੀਆਂ ਉਦਾਹਰਨਾਂ
- ਕਸਟਮ ਐਮਬੈਡਿੰਗ ਟ੍ਰੇਨਿੰਗ ਦੇ ਨਮੂਨੇ

## ਵਾਤਾਵਰਣ ਸੰਰਚਨਾ

### ਲੋੜੀਂਦੀਆਂ ਨਿਰਭਰਤਾਵਾਂ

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

### ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ

ਮੁੱਢਲੀ ਵਰਤੋਂ ਲਈ ਕਿਸੇ ਖ਼ਾਸ ਵਾਤਾਵਰਣ ਵੇਰੀਏਬਲ ਦੀ ਲੋੜ ਨਹੀਂ ਹੈ।

Azure ਡਿਪਲੌਇਮੈਂਟਾਂ ਲਈ (ਕਵਿਜ਼ ਐਪ):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (Azure ਵੱਲੋਂ ਆਪਣੇ ਆਪ ਸੈੱਟ ਕੀਤਾ ਜਾਂਦਾ ਹੈ)

## ਡੀਬੱਗਿੰਗ ਅਤੇ ਸਮੱਸਿਆ-ਨਿਵਾਰਣ

### ਆਮ ਸਮੱਸਿਆਵਾਂ

**ਸਮੱਸਿਆ:** Conda ਵਾਤਾਵਰਣ ਬਣਾਉਣਾ ਅਸਫਲ ਹੁੰਦਾ ਹੈ
- **ਹੱਲ:** ਪਹਿਲਾਂ conda ਅੱਪਡੇਟ ਕਰੋ: `conda update conda -y`
- ਯਕੀਨੀ ਬਣਾਓ ਕਿ ਡਿਸਕ ਵਿੱਚ ਕਾਫ਼ੀ ਥਾਂ ਹੈ (50GB ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ)

**ਸਮੱਸਿਆ:** Jupyter ਕਰਨਲ ਨਹੀਂ ਲੱਭਦਾ
- **ਹੱਲ:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**ਸਮੱਸਿਆ:** ਨੋਟਬੁੱਕਾਂ ਵਿੱਚ GPU ਨਹੀਂ ਲੱਭਦਾ
- **ਹੱਲ:** 
  - CUDA ਦੀ ਸਥਾਪਨਾ ਦੀ ਜਾਂਚ ਕਰੋ: `nvidia-smi`
  - PyTorch GPU ਦੀ ਜਾਂਚ ਕਰੋ: `python -c "import torch; print(torch.cuda.is_available())"`
  - TensorFlow GPU ਦੀ ਜਾਂਚ ਕਰੋ: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**ਸਮੱਸਿਆ:** ਕਵਿਜ਼ ਐਪ ਸ਼ੁਰੂ ਨਹੀਂ ਹੁੰਦੀ
- **ਹੱਲ:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**ਸਮੱਸਿਆ:** Binder ਦਾ ਸਮਾਂ ਮੁੱਕ ਜਾਂਦਾ ਹੈ ਜਾਂ ਡਾਊਨਲੋਡ ਰੋਕਦਾ ਹੈ
- **ਹੱਲ:** ਸਰੋਤਾਂ ਤੱਕ ਬਿਹਤਰ ਪਹੁੰਚ ਲਈ GitHub Codespaces ਜਾਂ ਸਥਾਨਕ ਸੈਟਅੱਪ ਵਰਤੋ

### ਮੈਮੋਰੀ ਦੀਆਂ ਸਮੱਸਿਆਵਾਂ

ਕੁਝ ਪਾਠਾਂ ਲਈ ਕਾਫ਼ੀ RAM ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ (8GB ਜਾਂ ਵੱਧ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ):
- ਵੱਧ ਸਰੋਤਾਂ ਵਾਲੇ ਪਾਠਾਂ ਲਈ ਕਲਾਉਡ VM ਵਰਤੋ
- ਮਾਡਲ ਟ੍ਰੇਨ ਕਰਦੇ ਸਮੇਂ ਹੋਰ ਐਪਲੀਕੇਸ਼ਨਾਂ ਬੰਦ ਕਰੋ
- ਜੇ ਮੈਮੋਰੀ ਘੱਟ ਪੈ ਰਹੀ ਹੋਵੇ ਤਾਂ ਨੋਟਬੁੱਕਾਂ ਵਿੱਚ ਬੈਚ ਦਾ ਆਕਾਰ ਘਟਾਓ

## ਵਾਧੂ ਨੋਟ

### ਕੋਰਸ ਦੇ ਇੰਸਟ੍ਰਕਟਰਾਂ ਲਈ

- ਵੇਖੋ `lessons/0-course-setup/for-teachers.md` ਪੜ੍ਹਾਉਣ ਬਾਰੇ ਮਾਰਗਦਰਸ਼ਨ ਲਈ
- ਪਾਠ ਆਪਣੇ ਆਪ ਵਿੱਚ ਪੂਰੇ ਹਨ; ਉਨ੍ਹਾਂ ਨੂੰ ਕ੍ਰਮਵਾਰ ਜਾਂ ਵੱਖ-ਵੱਖ ਚੁਣ ਕੇ ਪੜ੍ਹਾਇਆ ਜਾ ਸਕਦਾ ਹੈ
- ਅੰਦਾਜ਼ਨ ਸਮਾਂ: ਹਫ਼ਤੇ ਵਿੱਚ 2 ਪਾਠਾਂ ਦੇ ਹਿਸਾਬ ਨਾਲ 12 ਹਫ਼ਤੇ

### ਕਲਾਉਡ ਸਰੋਤ

- **Azure for Students:** ਵਿਦਿਆਰਥੀਆਂ ਲਈ ਮੁਫ਼ਤ ਕ੍ਰੈਡਿਟ ਉਪਲਬਧ ਹਨ
- **Microsoft Learn:** ਪਾਠਕ੍ਰਮ ਵਿੱਚ ਥਾਂ-ਥਾਂ ਦਿੱਤੇ ਪੂਰਕ ਸਿੱਖਣ ਮਾਰਗ
- **Binder:** ਮੁਫ਼ਤ, ਪਰ ਸਰੋਤ ਸੀਮਿਤ ਹਨ ਅਤੇ ਨੈੱਟਵਰਕ ਉੱਤੇ ਕੁਝ ਪਾਬੰਦੀਆਂ ਹਨ

### ਕੋਡ ਚਲਾਉਣ ਦੇ ਵਿਕਲਪ

1. **ਸਥਾਨਕ (ਸਿਫ਼ਾਰਸ਼ੀ):** ਪੂਰਾ ਕੰਟਰੋਲ, ਸਭ ਤੋਂ ਵਧੀਆ ਕਾਰਗੁਜ਼ਾਰੀ ਅਤੇ GPU ਸਹਾਇਤਾ
2. **GitHub Codespaces:** ਕਲਾਉਡ-ਆਧਾਰਿਤ VS Code, ਤੁਰੰਤ ਪਹੁੰਚ ਲਈ ਵਧੀਆ
3. **Binder:** ਬ੍ਰਾਊਜ਼ਰ-ਆਧਾਰਿਤ Jupyter, ਮੁਫ਼ਤ ਪਰ ਸੀਮਿਤ
4. **Azure ML Notebooks:** GPU ਸਹਾਇਤਾ ਵਾਲਾ ਐਂਟਰਪ੍ਰਾਈਜ਼ ਵਿਕਲਪ
5. **Google Colab:** ਨੋਟਬੁੱਕਾਂ ਨੂੰ ਇੱਕ-ਇੱਕ ਕਰਕੇ ਅੱਪਲੋਡ ਕਰੋ; ਮੁਫ਼ਤ GPU ਪੱਧਰ ਉਪਲਬਧ ਹੈ

### ਨੋਟਬੁੱਕਾਂ ਨਾਲ ਕੰਮ ਕਰਨਾ

- ਨੋਟਬੁੱਕਾਂ ਸਿੱਖਣ ਲਈ ਸੈੱਲ-ਦਰ-ਸੈੱਲ ਚਲਾਉਣ ਵਾਸਤੇ ਬਣਾਈਆਂ ਗਈਆਂ ਹਨ
- ਕਈ ਨੋਟਬੁੱਕਾਂ ਪਹਿਲੀ ਵਾਰ ਚਲਾਉਣ 'ਤੇ ਡਾਟਾਸੈੱਟ ਡਾਊਨਲੋਡ ਕਰਦੀਆਂ ਹਨ (ਇਸ ਵਿੱਚ ਸਮਾਂ ਲੱਗ ਸਕਦਾ ਹੈ)
- ਕੁਝ ਮਾਡਲਾਂ ਨੂੰ ਵਾਜਬ ਟ੍ਰੇਨਿੰਗ ਸਮੇਂ ਲਈ GPU ਦੀ ਲੋੜ ਹੁੰਦੀ ਹੈ
- ਕੰਪਿਊਟ ਦੀ ਲੋੜ ਘਟਾਉਣ ਲਈ ਜਿੱਥੇ ਸੰਭਵ ਹੋਵੇ, ਪਹਿਲਾਂ ਤੋਂ ਟ੍ਰੇਨ ਕੀਤੇ ਮਾਡਲ ਵਰਤੇ ਜਾਂਦੇ ਹਨ

### ਕਾਰਗੁਜ਼ਾਰੀ ਬਾਰੇ ਧਿਆਨਯੋਗ ਗੱਲਾਂ

- ਕੰਪਿਊਟਰ ਵਿਜ਼ਨ ਦੇ ਬਾਅਦ ਵਾਲੇ ਪਾਠ (CNNs, GANs) GPU ਨਾਲ ਲਾਭ ਪ੍ਰਾਪਤ ਕਰਦੇ ਹਨ
- NLP ਦੇ ਟ੍ਰਾਂਸਫਾਰਮਰ ਪਾਠਾਂ ਲਈ ਕਾਫ਼ੀ RAM ਦੀ ਲੋੜ ਹੋ ਸਕਦੀ ਹੈ
- ਸ਼ੁਰੂ ਤੋਂ ਟ੍ਰੇਨਿੰਗ ਕਰਨਾ ਸਿੱਖਿਆਦਾਇਕ ਹੈ, ਪਰ ਇਸ ਵਿੱਚ ਸਮਾਂ ਲੱਗਦਾ ਹੈ
- ਟ੍ਰਾਂਸਫ਼ਰ ਲਰਨਿੰਗ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਟ੍ਰੇਨਿੰਗ ਦਾ ਸਮਾਂ ਘਟਾਉਂਦੀਆਂ ਹਨ

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->