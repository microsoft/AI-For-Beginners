# AGENTS.md

## ទិដ្ឋភាពទូទៅនៃគម្រោង

AI for Beginners គឺជាកម្មវិធីសិក្សាដ៏ទូលំទូលាយរយៈពេល ១២ សប្តាហ៍ មាន ២៤ មេរៀន ដែលគ្របដណ្តប់លើមូលដ្ឋានគ្រឹះនៃបញ្ញាសិប្បនិម្មិត។ ឃ្លាំងអប់រំនេះរួមមានមេរៀនអនុវត្តដោយប្រើ Jupyter Notebooks កម្រងសំណួរ និងលំហាត់អនុវត្តផ្ទាល់។ កម្មវិធីសិក្សាគ្របដណ្តប់លើ៖

- AI បែបនិមិត្តសញ្ញា ជាមួយការតំណាងចំណេះដឹង និងប្រព័ន្ធអ្នកជំនាញ
- បណ្តាញសរសៃប្រសាទ និងការរៀនស៊ីជម្រៅដោយប្រើ TensorFlow និង PyTorch
- បច្ចេកទេស និងស្ថាបត្យកម្មនៃចក្ខុវិស័យកុំព្យូទ័រ
- ដំណើរការភាសាធម្មជាតិ (NLP) រួមទាំង transformers និង BERT
- ប្រធានបទឯកទេស៖ ក្បួនដោះស្រាយហ្សែន ការរៀនពង្រឹង និងប្រព័ន្ធពហុភ្នាក់ងារ
- ក្រមសីលធម៌ AI និងគោលការណ៍ AI ប្រកបដោយការទទួលខុសត្រូវ

**បច្ចេកវិទ្យាសំខាន់ៗ:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (សម្រាប់កម្មវិធីកម្រងសំណួរ)

**ស្ថាបត្យកម្ម:** ឃ្លាំងមាតិកាអប់រំដែលមាន Jupyter Notebooks រៀបចំតាមផ្នែកប្រធានបទ បន្ថែមដោយកម្មវិធីកម្រងសំណួរដែលផ្អែកលើ Vue.js និងការគាំទ្រច្រើនភាសាយ៉ាងទូលំទូលាយ។

## ពាក្យបញ្ជារៀបចំ

### បរិស្ថានអភិវឌ្ឍន៍ចម្បង (Python/Jupyter)

កម្មវិធីសិក្សានេះត្រូវបានរៀបចំឡើងដើម្បីដំណើរការជាមួយ Python និង Jupyter Notebooks។ វិធីសាស្ត្រដែលណែនាំគឺប្រើ miniconda៖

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

### ជម្រើសផ្សេង៖ ប្រើ devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### រៀបចំកម្មវិធីកម្រងសំណួរ

កម្មវិធីកម្រងសំណួរគឺជាកម្មវិធី Vue.js ដាច់ដោយឡែក ដែលស្ថិតនៅក្នុង `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## លំហូរការងារអភិវឌ្ឍន៍

### ការធ្វើការជាមួយ Jupyter Notebooks

1. **ការអភិវឌ្ឍន៍ក្នុងម៉ាស៊ីនផ្ទាល់ខ្លួន:**
   - បើកដំណើរការបរិស្ថាន conda៖ `conda activate ai4beg`
   - ចាប់ផ្តើម Jupyter៖ `jupyter notebook` ឬ `jupyter lab`
   - ចូលទៅកាន់ថតមេរៀន ហើយបើកឯកសារ `.ipynb` ឯកសារ
   - ដំណើរការក្រឡាកូដដោយអន្តរកម្ម ដើម្បីរៀនតាមមេរៀន

2. **VS Code ជាមួយ Python Extension:**
   - បើកឃ្លាំងនៅក្នុង VS Code
   - ដំឡើង Python extension
   - VS Code រកឃើញ និងប្រើបរិស្ថាន conda ដោយស្វ័យប្រវត្តិ
   - បើក `.ipynb` ឯកសារដោយផ្ទាល់ក្នុង VS Code

3. **ការអភិវឌ្ឍន៍លើពពក:**
   - **GitHub Codespaces:** ចុច "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** ប្រើស្លាក Binder នៅលើ README ដើម្បីបើកដំណើរការក្នុងកម្មវិធីរុករក
   - ចំណាំ៖ Binder មានធនធានកំណត់ និងការរឹតបន្តឹងមួយចំនួនលើការចូលប្រើគេហទំព័រ

### ការគាំទ្រ GPU សម្រាប់មេរៀនកម្រិតខ្ពស់

មេរៀននៅវគ្គក្រោយទទួលបានអត្ថប្រយោជន៍ច្រើនពីការបង្កើនល្បឿនដោយ GPU៖

- **Azure Data Science VM:** ប្រើ VM ស៊េរី NC ដែលគាំទ្រ GPU
- **Azure Machine Learning:** ប្រើមុខងារ notebook ជាមួយការគណនាដោយ GPU
- **Google Colab:** ផ្ទុកឡើង notebooks ម្តងមួយៗ (មានការគាំទ្រ GPU ឥតគិតថ្លៃ)

### ការអភិវឌ្ឍន៍កម្មវិធីកម្រងសំណួរ

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## សេចក្តីណែនាំអំពីការធ្វើតេស្ត

នេះជាឃ្លាំងអប់រំដែលផ្តោតលើមាតិកាសិក្សា មិនមែនលើការធ្វើតេស្តកម្មវិធីទេ។ វាមិនមានឈុតតេស្តបែបប្រពៃណីឡើយ។

### វិធីសាស្ត្រផ្ទៀងផ្ទាត់៖

1. **Jupyter Notebooks:** ដំណើរការក្រឡាកូដតាមលំដាប់ ដើម្បីផ្ទៀងផ្ទាត់ថាឧទាហរណ៍កូដដំណើរការបាន
2. **ការធ្វើតេស្តកម្មវិធីកម្រងសំណួរ:** ធ្វើតេស្តដោយដៃតាមរយៈម៉ាស៊ីនមេអភិវឌ្ឍន៍
3. **ការផ្ទៀងផ្ទាត់ការបកប្រែ:** ពិនិត្យមាតិកាដែលបានបកប្រែនៅក្នុងថត `translations/` ថត
4. **ការត្រួតពិនិត្យកូដកម្មវិធីកម្រងសំណួរ:** `npm run lint` នៅក្នុង `etc/quiz-app/`

### ដំណើរការឧទាហរណ៍កូដ៖

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## រចនាប័ទ្មកូដ

### រចនាប័ទ្មកូដ Python

- អនុវត្តតាមស្តង់ដារទូទៅរបស់ Python សម្រាប់កូដអប់រំ
- សរសេរកូដឱ្យច្បាស់ និងងាយអាន ដោយផ្តល់អាទិភាពដល់ការរៀនសូត្រជាងការបង្កើនប្រសិទ្ធភាព
- បន្ថែមមតិយោបល់ពន្យល់អំពីគោលគំនិតសំខាន់ៗ
- ងាយស្រួលប្រើជាមួយ Jupyter Notebook៖ ក្រឡានីមួយៗគួរតែដំណើរការដោយឯករាជ្យ ប្រសិនបើអាចធ្វើបាន
- មិនមានតម្រូវការតឹងរ៉ឹងអំពីការត្រួតពិនិត្យរចនាប័ទ្មកូដសម្រាប់មាតិកាមេរៀនទេ

### JavaScript/Vue.js (កម្មវិធីកម្រងសំណួរ)

- ការកំណត់រចនាសម្ព័ន្ធ ESLint នៅក្នុង `etc/quiz-app/eslint.config.js`
- ដំណើរការ `npm run lint` ដើម្បីពិនិត្យបញ្ហា ឬ `npm run lint -- --fix` ដើម្បីអនុវត្តការកែតម្រូវ
- អនុវត្តតាមអនុសញ្ញា Vue 3 Options API ជាមួយ Vite និង Node.js 24 LTS
- ស្ថាបត្យកម្មផ្អែកលើសមាសភាគ

### ការរៀបចំឯកសារ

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

## ការបង្កើត និងដាក់ឱ្យប្រើប្រាស់

### មាតិកា Jupyter

មិនត្រូវការដំណើរការបង្កើតទេ — Jupyter Notebooks ត្រូវបានដំណើរការដោយផ្ទាល់។

### កម្មវិធីកម្រងសំណួរ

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

### គេហទំព័រឯកសារណែនាំ

ឃ្លាំងនេះប្រើ Docsify សម្រាប់ឯកសារណែនាំ៖
- `index.html` ប្រើជាចំណុចចាប់ផ្តើម
- មិនចាំបាច់បង្កើតទេ — បង្ហោះដោយផ្ទាល់តាមរយៈ GitHub Pages
- ចូលប្រើនៅ៖ https://microsoft.github.io/AI-For-Beginners/

## គោលការណ៍ណែនាំសម្រាប់ការរួមចំណែក

### ដំណើរការស្នើសុំ Pull Request

1. **ទម្រង់ចំណងជើង:** ប្រើចំណងជើងច្បាស់លាស់ និងពិពណ៌នាអំពីការផ្លាស់ប្តូរ
2. **តម្រូវការ CLA:** ត្រូវចុះហត្ថលេខាលើ Microsoft CLA (ការត្រួតពិនិត្យដោយស្វ័យប្រវត្តិ)
3. **គោលការណ៍ណែនាំអំពីមាតិកា:**
   - រក្សាការផ្តោតលើការអប់រំ និងវិធីសាស្ត្រដែលងាយយល់សម្រាប់អ្នកចាប់ផ្តើមដំបូង
   - សាកល្បងឧទាហរណ៍កូដទាំងអស់ក្នុង notebooks
   - ធានាថា notebooks ដំណើរការបានតាំងពីដើមដល់ចប់
   - ធ្វើបច្ចុប្បន្នភាពការបកប្រែ ប្រសិនបើកែប្រែមាតិកាភាសាអង់គ្លេស
4. **ការផ្លាស់ប្តូរកម្មវិធីកម្រងសំណួរ:** ដំណើរការ `npm run lint` មុនពេលធ្វើ commit

### ការរួមចំណែកផ្នែកការបកប្រែ

- ការបកប្រែត្រូវបានដំណើរការដោយស្វ័យប្រវត្តិតាមរយៈ GitHub Actions ដោយប្រើ co-op-translator
- ដាក់ការបកប្រែដោយដៃនៅក្នុង `translations/<language-code>/`
- ការបកប្រែកម្រងសំណួរនៅក្នុង `etc/quiz-app/src/assets/translations/`
- ភាសាដែលគាំទ្រ៖ ជាង ៤០ ភាសា (មើលបញ្ជីពេញលេញនៅក្នុង README)

### ផ្នែកដែលកំពុងត្រូវការអ្នករួមចំណែក

មើល `etc/CONTRIBUTING.md` សម្រាប់តម្រូវការបច្ចុប្បន្ន៖
- ផ្នែកស្តីពីការរៀនពង្រឹងស៊ីជម្រៅ
- ការកែលម្អការរកឃើញវត្ថុ
- ឧទាហរណ៍ការសម្គាល់អង្គភាពមានឈ្មោះ
- ឧទាហរណ៍បណ្តុះបណ្តាល custom embedding

## ការកំណត់រចនាសម្ព័ន្ធបរិស្ថាន

### ភាពអាស្រ័យដែលត្រូវការ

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

### អថេរបរិស្ថាន

មិនត្រូវការអថេរបរិស្ថានពិសេសសម្រាប់ការប្រើប្រាស់មូលដ្ឋានទេ។

សម្រាប់ការដាក់ឱ្យប្រើប្រាស់នៅលើ Azure (កម្មវិធីកម្រងសំណួរ):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (ត្រូវបានកំណត់ដោយស្វ័យប្រវត្តិដោយ Azure)

## ការកែកំហុស និងដោះស្រាយបញ្ហា

### បញ្ហាទូទៅ

**បញ្ហា:** ការបង្កើតបរិស្ថាន conda បរាជ័យ
- **ដំណោះស្រាយ:** ធ្វើបច្ចុប្បន្នភាព conda ជាមុន៖ `conda update conda -y`
- ត្រូវប្រាកដថាមានទំហំថាសគ្រប់គ្រាន់ (ណែនាំឱ្យមាន 50GB)

**បញ្ហា:** រកមិនឃើញ Jupyter kernel
- **ដំណោះស្រាយ:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**បញ្ហា:** រកមិនឃើញ GPU នៅក្នុង notebooks
- **ដំណោះស្រាយ:** 
  - ផ្ទៀងផ្ទាត់ការដំឡើង CUDA៖ `nvidia-smi`
  - ពិនិត្យ GPU របស់ PyTorch៖ `python -c "import torch; print(torch.cuda.is_available())"`
  - ពិនិត្យ GPU របស់ TensorFlow៖ `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**បញ្ហា:** កម្មវិធីកម្រងសំណួរមិនដំណើរការ
- **ដំណោះស្រាយ:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**បញ្ហា:** Binder អស់ពេល ឬរារាំងការទាញយក
- **ដំណោះស្រាយ:** ប្រើ GitHub Codespaces ឬរៀបចំក្នុងម៉ាស៊ីនផ្ទាល់ខ្លួន ដើម្បីទទួលបានធនធានប្រើប្រាស់ប្រសើរជាងមុន

### បញ្ហាអង្គចងចាំ

មេរៀនខ្លះត្រូវការអង្គចងចាំ RAM ច្រើន (ណែនាំឱ្យមាន 8GB ឬច្រើនជាងនេះ):
- ប្រើ VM លើពពកសម្រាប់មេរៀនដែលប្រើធនធានច្រើន
- បិទកម្មវិធីផ្សេងៗនៅពេលបណ្តុះបណ្តាលម៉ូដែល
- បន្ថយទំហំ batch នៅក្នុង notebooks ប្រសិនបើអង្គចងចាំមិនគ្រប់

## កំណត់ចំណាំបន្ថែម

### សម្រាប់អ្នកបង្រៀនវគ្គសិក្សា

- មើល `lessons/0-course-setup/for-teachers.md` សម្រាប់ការណែនាំអំពីការបង្រៀន
- មេរៀននីមួយៗមានលក្ខណៈឯករាជ្យ ហើយអាចបង្រៀនតាមលំដាប់ ឬជ្រើសរើសមេរៀននីមួយៗបាន
- រយៈពេលប៉ាន់ស្មាន៖ ១២ សប្តាហ៍ ដោយរៀន ២ មេរៀនក្នុងមួយសប្តាហ៍

### ធនធានលើពពក

- **Azure for Students:** មានឥណទានឥតគិតថ្លៃសម្រាប់សិស្សនិស្សិត
- **Microsoft Learn:** មានតំណភ្ជាប់ទៅកាន់ផ្លូវសិក្សាបន្ថែមនៅទូទាំងមេរៀន
- **Binder:** ឥតគិតថ្លៃ ប៉ុន្តែមានធនធានកំណត់ និងការរឹតបន្តឹងបណ្តាញមួយចំនួន

### ជម្រើសដំណើរការកូដ

1. **ក្នុងម៉ាស៊ីនផ្ទាល់ខ្លួន (ណែនាំ):** គ្រប់គ្រងបានពេញលេញ ដំណើរការល្អបំផុត និងគាំទ្រ GPU
2. **GitHub Codespaces:** VS Code លើពពក ងាយស្រួលសម្រាប់ការចូលប្រើរហ័ស
3. **Binder:** Jupyter តាមកម្មវិធីរុករក ឥតគិតថ្លៃ ប៉ុន្តែមានកម្រិត
4. **Azure ML Notebooks:** ជម្រើសសម្រាប់សហគ្រាស ដែលគាំទ្រ GPU
5. **Google Colab:** ផ្ទុកឡើង notebooks ម្តងមួយៗ និងមានជម្រើស GPU ឥតគិតថ្លៃ

### ការធ្វើការជាមួយ Notebooks

- Notebooks ត្រូវបានរៀបចំឡើងឱ្យដំណើរការម្តងមួយក្រឡា ដើម្បីជួយដល់ការរៀនសូត្រ
- notebooks ជាច្រើនទាញយកសំណុំទិន្នន័យនៅពេលដំណើរការលើកដំបូង (អាចចំណាយពេលខ្លះ)
- ម៉ូដែលខ្លះត្រូវការ GPU ដើម្បីឱ្យរយៈពេលបណ្តុះបណ្តាលសមស្រប
- ប្រើម៉ូដែលដែលបានបណ្តុះបណ្តាលរួចនៅពេលអាចធ្វើបាន ដើម្បីកាត់បន្ថយតម្រូវការគណនា

### ការពិចារណាអំពីប្រសិទ្ធភាព

- មេរៀនចក្ខុវិស័យកុំព្យូទ័រនៅវគ្គក្រោយ (CNNs, GANs) ទទួលបានអត្ថប្រយោជន៍ពី GPU
- មេរៀន NLP transformer អាចត្រូវការអង្គចងចាំ RAM ច្រើន
- ការបណ្តុះបណ្តាលពីដំបូងមានប្រយោជន៍សម្រាប់ការរៀន ប៉ុន្តែចំណាយពេលច្រើន
- ឧទាហរណ៍នៃការរៀនផ្ទេរជួយកាត់បន្ថយពេលវេលាបណ្តុះបណ្តាល

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ការបដិសេធ**:
ឯកសារនេះត្រូវបានបម្លែងភាសា ដោយប្រើសេវាបម្លែងភាសា AI [Co-op Translator](https://github.com/Azure/co-op-translator)។ ទោះយើងខ្ញុំមានក្តីប្រាថ្នាឱ្យបានច្បាស់លាស់ តែសូមយល់ដឹងថាការបម្លែងដោយស្វ័យប្រវត្តិក៏អាចមានកំហុសឬភាពមិនត្រឹមត្រូវ។ ឯកសារដើមជាភាសាទីតាំងគួរត្រូវបានគេប្រើជាប្រភពច្បាស់លាស់។ សម្រាប់ព័ត៌មានសំខាន់ៗ សូមណែនាំឱ្យប្រើប្រាស់ការប្រែដោយមនុស្សជំនាញ។ យើងខ្ញុំមិនទទួលខុសត្រូវចំពោះការយល់ច្រឡំ ឬការបកស្រាយខុសបន្ទាប់ពីការប្រើប្រាស់ការបម្លែងនេះនោះទេ។
<!-- CO-OP TRANSLATOR DISCLAIMER END -->