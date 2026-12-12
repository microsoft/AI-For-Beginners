# AGENTS.md

## Project Overview

AI for Beginners na complete 12-week, 24-lesson curriculum wey cover Artificial Intelligence fundamentals. Dis educational repository get practical lessons wey dey use Jupyter Notebooks, quizzes, and hands-on labs. Di curriculum cover:

- Symbolic AI wit Knowledge Representation and Expert Systems
- Neural Networks and Deep Learning wit TensorFlow and PyTorch
- Computer Vision methods and architectures
- Natural Language Processing (NLP) wey include transformers and BERT
- Special topics: Genetic Algorithms, Reinforcement Learning, Multi-Agent Systems
- AI Ethics and Responsible AI principles

**Key Technologies:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (for quiz app)

**Architecture:** Educational content repository wey get Jupyter Notebooks wey dem arrange by topic, plus Vue.js-based quiz application and plenty language support.

## Setup Commands

### Main Development Environment (Python/Jupyter)

Dem design di curriculum to run wit Python and Jupyter Notebooks. Di recommended way na to use miniconda:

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

### Another option: Use devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### Quiz Application Setup

Di quiz app na separate Vue.js application wey dey inside `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## Development Workflow

### How to Work wit Jupyter Notebooks

1. **Local Development:**
   - Activate conda environment: `conda activate ai4beg`
   - Start Jupyter: `jupyter notebook` or `jupyter lab`
   - Go to di lesson folders and open `.ipynb` files
   - Run cells one by one to follow di lessons

2. **VS Code wit Python Extension:**
   - Open di repository for VS Code
   - Install Python extension
   - VS Code go detect and use di conda environment automatically
   - Open `.ipynb` files straight inside VS Code

3. **Cloud Development:**
   - **GitHub Codespaces:** Click "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** Use di Binder badge for README to open am for browser
   - Note: Binder get limited resources and some restrictions on web access

### GPU Support for Advanced Lessons

Later lessons go benefit well-well from GPU acceleration:

- **Azure Data Science VM:** Use NC-series VMs wey get GPU support
- **Azure Machine Learning:** Use notebook features wit GPU compute
- **Google Colab:** Upload notebooks one by one (get free GPU support)

### Quiz App Development

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## Testing Instructions

Dis na educational repository wey focus on learning content instead of software testing. E no get traditional test suite.

### Ways to Check Am:

1. **Jupyter Notebooks:** Run cells one after another to confirm say code examples dey work
2. **Quiz App Testing:** Test am manually through development server
3. **Translation Validation:** Check di translated content for `translations/` folder
4. **Quiz App Linting:** `npm run lint` inside `etc/quiz-app/`

### How to Run Code Examples:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## Code Style

### Python Code Style

- Follow standard Python conventions for educational code
- Code make e clear and easy to read, and learning dey more important pass optimization
- Comments wey explain important concepts
- Jupyter Notebook-friendly: cells suppose fit work on their own as much as possible
- No strict linting rules for lesson content

### JavaScript/Vue.js (Quiz App)

- ESLint configuration inside `etc/quiz-app/eslint.config.js`
- Run `npm run lint` to check problems or `npm run lint -- --fix` to apply fixes
- Follow Vue 3 Options API conventions wit Vite and Node.js 24 LTS
- Component-based architecture

### File Organization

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

## Build and Deployment

### Jupyter Content

No build process dey needed - Jupyter Notebooks dey run directly.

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

### Documentation Site

Di repository dey use Docsify for documentation:
- `index.html` na im be entry point
- No build dey needed - GitHub Pages dey serve am directly
- Open am for: https://microsoft.github.io/AI-For-Beginners/

## Contributing Guidelines

### Pull Request Process

1. **Title Format:** Use clear, descriptive titles wey explain di change
2. **CLA Requirement:** You must sign Microsoft CLA (automated check)
3. **Content Guidelines:**
   - Make sure di focus na education and say e beginner-friendly
   - Test all code examples for notebooks
   - Make sure notebooks run from beginning to end
   - Update translations if you change English content
4. **Quiz App Changes:** Run `npm run lint` before you commit

### Translation Contributions

- GitHub Actions dey automate translations wit co-op-translator
- Put manual translations inside `translations/<language-code>/`
- Quiz translations inside `etc/quiz-app/src/assets/translations/`
- Languages wey dem support: over 40 languages (check README for di full list)

### Areas Wey Need Contributions

Check `etc/CONTRIBUTING.md` to see wetin dem need now:
- Deep Reinforcement Learning sections
- Object Detection improvements
- Named Entity Recognition examples
- Custom embedding training samples

## Environment Configuration

### Dependencies Wey You Need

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

### Environment Variables

No special environment variables dey needed for basic use.

For Azure deployments (quiz app):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (Azure dey set am automatically)

## Debugging and Troubleshooting

### Common Issues

**Problem:** Conda environment creation no dey work
- **Solution:** Update conda first: `conda update conda -y`
- Make sure say disk space dey enough (Dem recommend 50GB)

**Problem:** Jupyter kernel no dey show
- **Solution:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**Problem:** Notebooks no dey detect GPU
- **Solution:** 
  - Check say CUDA installation dey okay: `nvidia-smi`
  - Check PyTorch GPU: `python -c "import torch; print(torch.cuda.is_available())"`
  - Check TensorFlow GPU: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**Problem:** Quiz app no go start
- **Solution:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**Problem:** Binder dey time out or block downloads
- **Solution:** Use GitHub Codespaces or local setup to get better access to resources

### Memory Issues

Some lessons need plenty RAM (Dem recommend 8GB+):
- Use cloud VMs for lessons wey need plenty resources
- Close other applications when you dey train models
- Reduce batch sizes for notebooks if memory no dey enough

## Extra Notes

### For Course Instructors

- Check `lessons/0-course-setup/for-teachers.md` for teaching guidance
- Each lesson dey self-contained, so you fit teach dem one after another or choose dem one by one
- Estimated time: 12 weeks, with 2 lessons every week

### Cloud Resources

- **Azure for Students:** Students fit get free credits
- **Microsoft Learn:** Extra learning paths wey dem link throughout
- **Binder:** E free, but resources limited and some network restrictions dey

### Code Execution Options

1. **Local (Dem recommend am):** Full control, best performance, GPU support
2. **GitHub Codespaces:** Cloud-based VS Code, good for quick access
3. **Binder:** Jupyter for browser, e free but limited
4. **Azure ML Notebooks:** Enterprise option wey get GPU support
5. **Google Colab:** Upload notebooks one by one; free GPU tier dey available

### How to Work wit Notebooks

- Dem design notebooks so learners fit run dem cell by cell
- Plenty notebooks dey download datasets the first time dem run am (e fit take time)
- Some models need GPU so training time go reasonable
- Dem dey use pre-trained models when possible to reduce compute requirements

### Performance Considerations

- Later computer vision lessons (CNNs, GANs) dey benefit from GPU
- NLP transformer lessons fit need plenty RAM
- Training from scratch dey teach well, but e dey take time
- Transfer learning examples dey reduce training time

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->