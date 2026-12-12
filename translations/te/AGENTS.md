# AGENTS.md

## ప్రాజెక్ట్ అవలోకనం

AI for Beginners అనేది కృత్రిమ మేధస్సు ప్రాథమికాంశాలను కవర్ చేసే సమగ్ర 12 వారాల, 24 పాఠాల పాఠ్యప్రణాళిక. ఈ విద్యా రిపాజిటరీలో Jupyter Notebooks, క్విజ్‌లు, ప్రాయోగిక ల్యాబ్‌లను ఉపయోగించే పాఠాలు ఉన్నాయి. పాఠ్యప్రణాళికలో ఇవి ఉన్నాయి:

- జ్ఞాన ప్రాతినిధ్యం మరియు నిపుణ వ్యవస్థలతో సింబాలిక్ AI
- TensorFlow మరియు PyTorchతో న్యూరల్ నెట్‌వర్క్‌లు, డీప్ లెర్నింగ్
- కంప్యూటర్ విజన్ పద్ధతులు మరియు ఆర్కిటెక్చర్లు
- సహజ భాషా ప్రాసెసింగ్ (NLP) ట్రాన్స్‌ఫార్మర్లు మరియు BERT సహా
- ప్రత్యేక అంశాలు: జన్యు అల్గారిథమ్‌లు, రీఇన్‌ఫోర్స్‌మెంట్ లెర్నింగ్, బహుళ-ఏజెంట్ వ్యవస్థలు
- AI నైతికత మరియు బాధ్యతాయుత AI సూత్రాలు

**ముఖ్య సాంకేతికతలు:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (క్విజ్ యాప్ కోసం)

**ఆర్కిటెక్చర్:** విషయ ప్రాంతాల వారీగా నిర్వహించిన Jupyter Notebooks‌తో కూడిన విద్యా కంటెంట్ రిపాజిటరీ. దీనికి Vue.js ఆధారిత క్విజ్ అప్లికేషన్ మరియు విస్తృత బహుభాషా మద్దతు అదనంగా ఉన్నాయి.

## సెటప్ ఆదేశాలు

### ప్రధాన అభివృద్ధి వాతావరణం (Python/Jupyter)

ఈ పాఠ్యప్రణాళిక Python మరియు Jupyter Notebooksతో అమలు చేయడానికి రూపొందించబడింది. miniconda ఉపయోగించడం సిఫార్సు చేయబడిన విధానం:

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

### ప్రత్యామ్నాయం: devcontainer ఉపయోగించడం

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### క్విజ్ అప్లికేషన్ సెటప్

క్విజ్ యాప్ అనేది ఇక్కడ ఉన్న ప్రత్యేక Vue.js అప్లికేషన్ `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## అభివృద్ధి విధానం

### Jupyter Notebooks‌తో పని చేయడం

1. **స్థానిక అభివృద్ధి:**
   - conda వాతావరణాన్ని సక్రియం చేయండి: `conda activate ai4beg`
   - Jupyterను ప్రారంభించండి: `jupyter notebook` లేదా `jupyter lab`
   - పాఠాల ఫోల్డర్‌లకు వెళ్లి `.ipynb` ఫైళ్లను తెరవండి
   - పాఠాలను అనుసరించడానికి సెల్‌లను ఇంటరాక్టివ్‌గా అమలు చేయండి

2. **Python ఎక్స్‌టెన్షన్‌తో VS Code:**
   - రిపాజిటరీని VS Codeలో తెరవండి
   - Python ఎక్స్‌టెన్షన్‌ను ఇన్‌స్టాల్ చేయండి
   - VS Code conda వాతావరణాన్ని స్వయంచాలకంగా గుర్తించి ఉపయోగిస్తుంది
   - ఫైళ్లను `.ipynb` నేరుగా VS Codeలో తెరవండి

3. **క్లౌడ్ అభివృద్ధి:**
   - **GitHub Codespaces:** "Code" → "Codespaces" → "Create codespace on main" ఎంచుకోండి
   - **Binder:** బ్రౌజర్‌లో ప్రారంభించడానికి READMEలోని Binder బ్యాడ్జ్‌ను ఉపయోగించండి
   - గమనిక: Binderలో వనరులు పరిమితం; వెబ్ యాక్సెస్‌పై కూడా కొన్ని ఆంక్షలు ఉన్నాయి

### అధునాతన పాఠాల కోసం GPU మద్దతు

తర్వాతి పాఠాలకు GPU వేగవంతీకరణ ఎంతో ఉపయోగకరంగా ఉంటుంది:

- **Azure Data Science VM:** GPU మద్దతు ఉన్న NC-సిరీస్ VMలను ఉపయోగించండి
- **Azure Machine Learning:** GPU కంప్యూట్‌తో నోట్‌బుక్ ఫీచర్‌లను ఉపయోగించండి
- **Google Colab:** నోట్‌బుక్‌లను ఒక్కొక్కటిగా అప్‌లోడ్ చేయండి (ఉచిత GPU మద్దతు ఉంది)

### క్విజ్ యాప్ అభివృద్ధి

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## పరీక్ష సూచనలు

ఇది సాఫ్ట్‌వేర్ పరీక్షల కంటే అభ్యాస కంటెంట్‌పై దృష్టి పెట్టిన విద్యా రిపాజిటరీ. ఇందులో సాంప్రదాయ పరీక్షా సూట్ లేదు.

### ధృవీకరణ విధానాలు:

1. **Jupyter Notebooks:** కోడ్ ఉదాహరణలు సరిగ్గా పనిచేస్తున్నాయో ధృవీకరించడానికి సెల్‌లను క్రమంగా అమలు చేయండి
2. **క్విజ్ యాప్ పరీక్ష:** అభివృద్ధి సర్వర్ ద్వారా మాన్యువల్ పరీక్ష
3. **అనువాద ధృవీకరణ:** అనువదించిన కంటెంట్‌ను తనిఖీ చేయండి `translations/` ఫోల్డర్‌లో
4. **క్విజ్ యాప్ లింటింగ్:** `npm run lint` లో `etc/quiz-app/`

### కోడ్ ఉదాహరణలను అమలు చేయడం:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## కోడ్ శైలి

### Python కోడ్ శైలి

- విద్యా కోడ్ కోసం ప్రామాణిక Python పద్ధతులు
- ఆప్టిమైజేషన్ కంటే అభ్యాసానికి ప్రాధాన్యతనిస్తూ స్పష్టమైన, చదవగలిగే కోడ్
- ముఖ్య భావనలను వివరించే వ్యాఖ్యలు
- Jupyter Notebook‌కు అనుకూలం: సాధ్యమైన చోట సెల్‌లు స్వతంత్రంగా ఉండాలి
- పాఠ్య కంటెంట్‌కు కఠినమైన లింటింగ్ నిబంధనలు లేవు

### JavaScript/Vue.js (క్విజ్ యాప్)

- లోని ESLint కాన్ఫిగరేషన్ `etc/quiz-app/eslint.config.js`
- అమలు చేయండి `npm run lint` సమస్యలను తనిఖీ చేయడానికి లేదా `npm run lint -- --fix` సరిచేయడానికి
- Vite మరియు Node.js 24 LTSతో Vue 3 Options API పద్ధతులు
- కాంపోనెంట్-ఆధారిత ఆర్కిటెక్చర్

### ఫైల్‌ల నిర్వహణ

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

## బిల్డ్ మరియు డిప్లాయ్‌మెంట్

### Jupyter కంటెంట్

బిల్డ్ ప్రక్రియ అవసరం లేదు - Jupyter Notebooks‌ను నేరుగా అమలు చేస్తారు.

### క్విజ్ అప్లికేషన్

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

### డాక్యుమెంటేషన్ సైట్

రిపాజిటరీ డాక్యుమెంటేషన్ కోసం Docsifyను ఉపయోగిస్తుంది:
- `index.html` ప్రవేశ బిందువుగా పనిచేస్తుంది
- బిల్డ్ అవసరం లేదు - GitHub Pages ద్వారా నేరుగా అందించబడుతుంది
- ఇక్కడ చూడండి: https://microsoft.github.io/AI-For-Beginners/

## సహకార మార్గదర్శకాలు

### పుల్ రిక్వెస్ట్ ప్రక్రియ

1. **శీర్షిక ఆకృతి:** మార్పును వివరించే స్పష్టమైన, వివరణాత్మక శీర్షికలు
2. **CLA అవసరం:** Microsoft CLAపై సంతకం చేయాలి (స్వయంచాలక తనిఖీ)
3. **కంటెంట్ మార్గదర్శకాలు:**
   - విద్యా దృష్టిని, ప్రారంభకులకు అనుకూలమైన విధానాన్ని కొనసాగించండి
   - నోట్‌బుక్‌లలోని అన్ని కోడ్ ఉదాహరణలను పరీక్షించండి
   - నోట్‌బుక్‌లు ప్రారంభం నుంచి చివరి వరకు అమలవుతున్నాయని నిర్ధారించండి
   - ఆంగ్ల కంటెంట్‌ను మార్చితే అనువాదాలను నవీకరించండి
4. **క్విజ్ యాప్ మార్పులు:** అమలు చేయండి `npm run lint` కమిట్ చేయడానికి ముందు

### అనువాద సహకారాలు

- co-op-translatorను ఉపయోగించి GitHub Actions ద్వారా అనువాదాలు స్వయంచాలకంగా చేయబడతాయి
- మాన్యువల్ అనువాదాలను ఇక్కడ ఉంచండి `translations/<language-code>/`
- క్విజ్ అనువాదాలను ఇక్కడ ఉంచండి `etc/quiz-app/src/assets/translations/`
- మద్దతు ఉన్న భాషలు: 40కి పైగా భాషలు (పూర్తి జాబితా కోసం README చూడండి)

### ప్రస్తుతం సహకారం అందించగల రంగాలు

చూడండి `etc/CONTRIBUTING.md` ప్రస్తుత అవసరాల కోసం:
- డీప్ రీఇన్‌ఫోర్స్‌మెంట్ లెర్నింగ్ విభాగాలు
- ఆబ్జెక్ట్ డిటెక్షన్ మెరుగుదలలు
- నేమ్డ్ ఎంటిటీ రికగ్నిషన్ ఉదాహరణలు
- కస్టమ్ ఎంబెడ్డింగ్ శిక్షణ నమూనాలు

## వాతావరణ కాన్ఫిగరేషన్

### అవసరమైన డిపెండెన్సీలు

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

### వాతావరణ వేరియబుల్స్

ప్రాథమిక వినియోగానికి ప్రత్యేక వాతావరణ వేరియబుల్స్ అవసరం లేదు.

Azure డిప్లాయ్‌మెంట్‌ల కోసం (క్విజ్ యాప్):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (Azure ద్వారా స్వయంచాలకంగా సెట్ చేయబడుతుంది)

## డీబగ్గింగ్ మరియు సమస్య పరిష్కారం

### సాధారణ సమస్యలు

**సమస్య:** Conda వాతావరణాన్ని సృష్టించడం విఫలమవుతోంది
- **పరిష్కారం:** ముందుగా condaను నవీకరించండి: `conda update conda -y`
- తగినంత డిస్క్ స్థలం ఉందని నిర్ధారించండి (50GB సిఫార్సు చేయబడింది)

**సమస్య:** Jupyter కెర్నల్ కనుగొనబడలేదు
- **పరిష్కారం:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**సమస్య:** నోట్‌బుక్‌లలో GPU గుర్తించబడలేదు
- **పరిష్కారం:** 
  - CUDA ఇన్‌స్టాలేషన్‌ను ధృవీకరించండి: `nvidia-smi`
  - PyTorch GPUని తనిఖీ చేయండి: `python -c "import torch; print(torch.cuda.is_available())"`
  - TensorFlow GPUని తనిఖీ చేయండి: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**సమస్య:** క్విజ్ యాప్ ప్రారంభం కావడం లేదు
- **పరిష్కారం:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**సమస్య:** Binder సమయం ముగుస్తోంది లేదా డౌన్‌లోడ్‌లను అడ్డుకుంటోంది
- **పరిష్కారం:** మెరుగైన వనరుల యాక్సెస్ కోసం GitHub Codespaces లేదా స్థానిక సెటప్‌ను ఉపయోగించండి

### మెమరీ సమస్యలు

కొన్ని పాఠాలకు గణనీయమైన RAM అవసరం (8GB లేదా అంతకంటే ఎక్కువ సిఫార్సు చేయబడింది):
- ఎక్కువ వనరులు అవసరమైన పాఠాల కోసం క్లౌడ్ VMలను ఉపయోగించండి
- మోడళ్లకు శిక్షణ ఇస్తున్నప్పుడు ఇతర అప్లికేషన్‌లను మూసివేయండి
- మెమరీ సరిపోకపోతే నోట్‌బుక్‌లలో బ్యాచ్ పరిమాణాలను తగ్గించండి

## అదనపు గమనికలు

### కోర్సు బోధకుల కోసం

- చూడండి `lessons/0-course-setup/for-teachers.md` బోధనా మార్గదర్శకాల కోసం
- పాఠాలు స్వతంత్రంగా ఉంటాయి; వాటిని వరుసగా లేదా విడివిడిగా బోధించవచ్చు
- అంచనా సమయం: వారానికి 2 పాఠాల చొప్పున 12 వారాలు

### క్లౌడ్ వనరులు

- **విద్యార్థుల కోసం Azure:** విద్యార్థులకు ఉచిత క్రెడిట్‌లు అందుబాటులో ఉన్నాయి
- **Microsoft Learn:** అనుబంధ అభ్యాస మార్గాలకు అక్కడక్కడ లింక్‌లు ఉన్నాయి
- **Binder:** ఉచితం, కానీ వనరులు పరిమితం; కొన్ని నెట్‌వర్క్ ఆంక్షలు ఉన్నాయి

### కోడ్ అమలు ఎంపికలు

1. **స్థానిక (సిఫార్సు చేయబడింది):** పూర్తి నియంత్రణ, ఉత్తమ పనితీరు, GPU మద్దతు
2. **GitHub Codespaces:** క్లౌడ్ ఆధారిత VS Code; త్వరిత యాక్సెస్‌కు అనుకూలం
3. **Binder:** బ్రౌజర్ ఆధారిత Jupyter; ఉచితం, కానీ పరిమితులు ఉన్నాయి
4. **Azure ML Notebooks:** GPU మద్దతుతో కూడిన ఎంటర్‌ప్రైజ్ ఎంపిక
5. **Google Colab:** నోట్‌బుక్‌లను ఒక్కొక్కటిగా అప్‌లోడ్ చేయండి; ఉచిత GPU స్థాయి అందుబాటులో ఉంది

### నోట్‌బుక్‌లతో పని చేయడం

- అభ్యాసం కోసం నోట్‌బుక్‌లను సెల్‌ల వారీగా అమలు చేసేలా రూపొందించారు
- చాలా నోట్‌బుక్‌లు మొదటిసారి అమలు చేసినప్పుడు డేటాసెట్‌లను డౌన్‌లోడ్ చేస్తాయి (దీనికి కొంత సమయం పట్టవచ్చు)
- సమంజసమైన శిక్షణ సమయాల కోసం కొన్ని మోడళ్లకు GPU అవసరం
- కంప్యూట్ అవసరాలను తగ్గించడానికి సాధ్యమైన చోట ముందే శిక్షణ ఇచ్చిన మోడళ్లను ఉపయోగిస్తారు

### పనితీరుకు సంబంధించిన అంశాలు

- తర్వాతి కంప్యూటర్ విజన్ పాఠాలు (CNNలు, GANలు) GPU వల్ల మెరుగ్గా పనిచేస్తాయి
- NLP ట్రాన్స్‌ఫార్మర్ పాఠాలకు గణనీయమైన RAM అవసరమవచ్చు
- మొదటి నుంచి శిక్షణ ఇవ్వడం విద్యాపరంగా ఉపయోగకరమైనా, సమయం తీసుకుంటుంది
- ట్రాన్స్‌ఫర్ లెర్నింగ్ ఉదాహరణలు శిక్షణ సమయాన్ని తగ్గిస్తాయి

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**అస్వీకరణ**:
ఈ పత్రం AI అనువాద సేవ [Co-op Translator](https://github.com/Azure/co-op-translator) ఉపయోగించి అనువదించబడింది. మేము ఖచ్చితత్వానికి ప్రయత్నిస్తున్నప్పటికీ, ఆటోమేటెడ్ అనువాదాలు తప్పులు లేదా అసమగ్రతలను కలిగి ఉండవచ్చు. దాని స్వదేశ భాషలో ఉన్న అసలు పత్రాన్ని అధికారం కలిగిన మూలంగా పరిగణించాలి. కీలకమైన సమాచారం కోసం, ప్రొఫెషనల్ మానవ అనువాదాన్ని సిఫారసు చేస్తాము. ఈ అనువాదం ఉపయోగం వల్ల కలిగే ఏవైనా అపార్థాలు లేదా తప్పుదారులు కోసం మేము బాధ్యత వహించము.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->