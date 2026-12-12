# AGENTS.md

## प्रकल्पाचा आढावा

AI for Beginners हा कृत्रिम बुद्धिमत्तेच्या मूलभूत तत्त्वांचा समावेश करणारा १२ आठवड्यांचा, २४ धड्यांचा सर्वसमावेशक अभ्यासक्रम आहे. या शैक्षणिक रिपॉझिटरीमध्ये Jupyter Notebooks, प्रश्नमंजुषा आणि प्रत्यक्ष सराव प्रयोगशाळांच्या माध्यमातून शिकण्याची सुविधा आहे. अभ्यासक्रमात पुढील विषयांचा समावेश आहे:

- ज्ञानाचे प्रतिनिधित्व आणि तज्ज्ञ प्रणालींसह प्रतीकात्मक AI
- TensorFlow आणि PyTorch वापरून न्यूरल नेटवर्क आणि डीप लर्निंग
- संगणक दृष्टीची तंत्रे आणि संरचना
- नैसर्गिक भाषा प्रक्रिया (NLP) यामध्ये transformers आणि BERT यांचाही समावेश आहे
- विशेष विषय: जेनेटिक अल्गोरिदम, रिइन्फोर्समेंट लर्निंग, मल्टी-एजंट प्रणाली
- AI नीतिमत्ता आणि जबाबदार AI तत्त्वे

**मुख्य तंत्रज्ञान:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (प्रश्नमंजुषा ॲपसाठी)

**रचना:** विषयानुसार व्यवस्थित मांडलेल्या Jupyter Notebooks सह शैक्षणिक सामग्रीची रिपॉझिटरी; यासोबत Vue.js-आधारित प्रश्नमंजुषा ॲप आणि अनेक भाषांसाठी व्यापक समर्थन आहे.

## सेटअप आदेश

### प्राथमिक विकास वातावरण (Python/Jupyter)

हा अभ्यासक्रम Python आणि Jupyter Notebooks मध्ये चालण्यासाठी तयार केला आहे. miniconda वापरणे हा शिफारस केलेला पर्याय आहे:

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

### पर्यायी: devcontainer वापरणे

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### प्रश्नमंजुषा ॲप सेटअप

प्रश्नमंजुषा ॲप हे स्वतंत्र Vue.js ॲप्लिकेशन आहे, जे येथे स्थित आहे `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## विकास कार्यपद्धती

### Jupyter Notebooks सोबत काम करणे

1. **स्थानिक विकास:**
   - conda वातावरण सक्रिय करा: `conda activate ai4beg`
   - Jupyter सुरू करा: `jupyter notebook` किंवा `jupyter lab`
   - धड्यांच्या फोल्डरमध्ये जा आणि `.ipynb` फाइल्स
   - धडे समजून घेण्यासाठी सेल एकेक करून चालवा

2. **Python Extension सह VS Code:**
   - VS Code मध्ये रिपॉझिटरी उघडा
   - Python extension स्थापित करा
   - VS Code आपोआप conda वातावरण ओळखून वापरते
   - फाइल्स `.ipynb` थेट VS Code मध्ये

3. **क्लाउड विकास:**
   - **GitHub Codespaces:** "Code" → "Codespaces" → "Create codespace on main" वर क्लिक करा
   - **Binder:** ब्राउझरमध्ये सुरू करण्यासाठी README वरील Binder बॅज वापरा
   - टीप: Binder मध्ये संसाधने मर्यादित आहेत आणि वेब प्रवेशावर काही निर्बंध आहेत

### प्रगत धड्यांसाठी GPU समर्थन

पुढील धड्यांमध्ये GPU प्रवेगाचा मोठा फायदा होतो:

- **Azure Data Science VM:** GPU समर्थन असलेले NC-series VM वापरा
- **Azure Machine Learning:** GPU संगणनासह नोटबुक वैशिष्ट्ये वापरा
- **Google Colab:** नोटबुक स्वतंत्रपणे अपलोड करा (यात विनामूल्य GPU समर्थन आहे)

### प्रश्नमंजुषा ॲप विकास

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## चाचणी सूचना

ही सॉफ्टवेअर चाचणीपेक्षा शिकण्याच्या सामग्रीवर केंद्रित असलेली शैक्षणिक रिपॉझिटरी आहे. यात पारंपरिक चाचणी संच नाही.

### पडताळणीचे मार्ग:

1. **Jupyter Notebooks:** कोडची उदाहरणे योग्यरीत्या चालतात याची खात्री करण्यासाठी सेल क्रमाने चालवा
2. **प्रश्नमंजुषा ॲपची चाचणी:** विकास सर्व्हरद्वारे हाताने चाचणी करा
3. **भाषांतर पडताळणी:** भाषांतरित सामग्री तपासा `translations/` फोल्डर
4. **प्रश्नमंजुषा ॲपचे Linting:** `npm run lint` मध्ये `etc/quiz-app/`

### कोड उदाहरणे चालवणे:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## कोड शैली

### Python कोड शैली

- शैक्षणिक कोडसाठी मानक Python पद्धती
- कार्यक्षमतेपेक्षा शिकण्याला प्राधान्य देणारा स्पष्ट, वाचनीय कोड
- मुख्य संकल्पना स्पष्ट करणाऱ्या टिप्पण्या
- Jupyter Notebook-स्नेही: शक्यतो प्रत्येक सेल स्वतंत्रपणे वापरता येण्याजोगा असावा
- धड्यांच्या सामग्रीसाठी कठोर linting आवश्यकता नाहीत

### JavaScript/Vue.js (प्रश्नमंजुषा ॲप)

- मधील ESLint संरचना `etc/quiz-app/eslint.config.js`
- चालवा `npm run lint` समस्या तपासण्यासाठी किंवा `npm run lint -- --fix` दुरुस्त्या लागू करण्यासाठी
- Vite आणि Node.js 24 LTS सह Vue 3 Options API पद्धती
- घटक-आधारित संरचना

### फाइलची मांडणी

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

## बिल्ड आणि उपयोजन

### Jupyter सामग्री

बिल्ड प्रक्रिया आवश्यक नाही - Jupyter Notebooks थेट चालवली जातात.

### प्रश्नमंजुषा ॲप्लिकेशन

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

### दस्तऐवजीकरण साइट

दस्तऐवजीकरणासाठी रिपॉझिटरी Docsify वापरते:
- `index.html` प्रवेशबिंदू म्हणून काम करते
- बिल्ड आवश्यक नाही - GitHub Pages द्वारे थेट उपलब्ध
- येथे प्रवेश करा: https://microsoft.github.io/AI-For-Beginners/

## योगदान मार्गदर्शक तत्त्वे

### Pull Request प्रक्रिया

1. **शीर्षकाचे स्वरूप:** बदलाचे वर्णन करणारी स्पष्ट आणि नेमकी शीर्षके
2. **CLA आवश्यकता:** Microsoft CLA वर स्वाक्षरी केलेली असणे आवश्यक आहे (स्वयंचलित तपासणी)
3. **सामग्रीसाठी मार्गदर्शक तत्त्वे:**
   - शैक्षणिक उद्देश आणि नवशिक्यांसाठी अनुकूल दृष्टिकोन कायम ठेवा
   - नोटबुकमधील सर्व कोड उदाहरणांची चाचणी करा
   - नोटबुक सुरुवातीपासून शेवटपर्यंत चालतात याची खात्री करा
   - इंग्रजी सामग्रीत बदल केल्यास भाषांतरे अद्ययावत करा
4. **प्रश्नमंजुषा ॲपमधील बदल:** चालवा `npm run lint` कमिट करण्यापूर्वी

### भाषांतर योगदान

- co-op-translator वापरून GitHub Actions द्वारे भाषांतरे स्वयंचलित केली जातात
- हाताने केलेली भाषांतरे येथे ठेवा `translations/<language-code>/`
- प्रश्नमंजुषेची भाषांतरे येथे `etc/quiz-app/src/assets/translations/`
- समर्थित भाषा: ४० हून अधिक भाषा (संपूर्ण यादीसाठी README पहा)

### सक्रिय योगदान क्षेत्रे

पहा `etc/CONTRIBUTING.md` सध्याच्या गरजांसाठी:
- डीप रिइन्फोर्समेंट लर्निंग विभाग
- ऑब्जेक्ट डिटेक्शनमधील सुधारणा
- Named Entity Recognition ची उदाहरणे
- सानुकूल embedding प्रशिक्षणाचे नमुने

## वातावरण संरचना

### आवश्यक अवलंबने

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

### वातावरणीय चल

मूलभूत वापरासाठी विशेष वातावरणीय चलांची आवश्यकता नाही.

Azure उपयोजनांसाठी (प्रश्नमंजुषा ॲप):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (Azure द्वारे आपोआप सेट केले जाते)

## डीबगिंग आणि समस्यानिवारण

### सामान्य समस्या

**समस्या:** Conda वातावरण तयार करण्यात अयशस्वी
- **उपाय:** प्रथम conda अद्ययावत करा: `conda update conda -y`
- पुरेशी डिस्क जागा असल्याची खात्री करा (५० GB ची शिफारस आहे)

**समस्या:** Jupyter kernel सापडत नाही
- **उपाय:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**समस्या:** नोटबुकमध्ये GPU आढळत नाही
- **उपाय:** 
  - CUDA इंस्टॉलेशन तपासा: `nvidia-smi`
  - PyTorch GPU तपासा: `python -c "import torch; print(torch.cuda.is_available())"`
  - TensorFlow GPU तपासा: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**समस्या:** प्रश्नमंजुषा ॲप सुरू होत नाही
- **उपाय:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**समस्या:** Binder ची वेळ संपते किंवा डाउनलोड रोखले जातात
- **उपाय:** संसाधनांपर्यंत अधिक चांगला प्रवेश मिळवण्यासाठी GitHub Codespaces किंवा स्थानिक सेटअप वापरा

### मेमरी समस्या

काही धड्यांसाठी भरपूर RAM आवश्यक आहे (८ GB किंवा अधिकची शिफारस आहे):
- संसाधनांची मोठी गरज असलेल्या धड्यांसाठी क्लाउड VM वापरा
- मॉडेलचे प्रशिक्षण घेताना इतर ॲप्लिकेशन्स बंद करा
- मेमरी अपुरी पडत असल्यास नोटबुकमधील batch size कमी करा

## अतिरिक्त नोंदी

### अभ्यासक्रमाच्या शिक्षकांसाठी

- पहा `lessons/0-course-setup/for-teachers.md` अध्यापन मार्गदर्शनासाठी
- धडे स्वतंत्रपणे पूर्ण करता येतात आणि क्रमाने किंवा निवडक स्वरूपात शिकवता येतात
- अंदाजे कालावधी: दर आठवड्याला २ धडे या दराने १२ आठवडे

### क्लाउड संसाधने

- **विद्यार्थ्यांसाठी Azure:** विद्यार्थ्यांसाठी विनामूल्य क्रेडिट उपलब्ध
- **Microsoft Learn:** संपूर्ण अभ्यासक्रमात पूरक शिक्षण मार्गांच्या दुव्यांचा समावेश आहे
- **Binder:** विनामूल्य, पण संसाधने मर्यादित आणि नेटवर्कवर काही निर्बंध

### कोड चालवण्याचे पर्याय

1. **स्थानिक (शिफारस केलेले):** पूर्ण नियंत्रण, सर्वोत्तम कार्यक्षमता आणि GPU समर्थन
2. **GitHub Codespaces:** क्लाउड-आधारित VS Code; पटकन प्रवेश करण्यासाठी उपयुक्त
3. **Binder:** ब्राउझर-आधारित Jupyter; विनामूल्य, पण मर्यादित
4. **Azure ML Notebooks:** GPU समर्थनासह एंटरप्राइझ पर्याय
5. **Google Colab:** नोटबुक स्वतंत्रपणे अपलोड करा; विनामूल्य GPU स्तर उपलब्ध

### नोटबुकसोबत काम करणे

- शिकण्यासाठी नोटबुक सेलनुसार एकेक करून चालवण्याच्या दृष्टीने तयार केली आहेत
- अनेक नोटबुक पहिल्यांदा चालवल्यावर डेटासेट डाउनलोड करतात (यासाठी वेळ लागू शकतो)
- काही मॉडेलना वाजवी प्रशिक्षण वेळ मिळण्यासाठी GPU आवश्यक आहे
- संगणकीय संसाधनांची गरज कमी करण्यासाठी शक्य तिथे पूर्वप्रशिक्षित मॉडेल वापरली आहेत

### कार्यक्षमतेविषयी विचार

- संगणक दृष्टीचे पुढील धडे (CNNs, GANs) GPU मुळे अधिक चांगली कामगिरी करतात
- NLP transformer धड्यांसाठी भरपूर RAM आवश्यक असू शकते
- शून्यापासून प्रशिक्षण देणे शैक्षणिकदृष्ट्या उपयुक्त असले तरी वेळखाऊ आहे
- ट्रान्सफर लर्निंगची उदाहरणे प्रशिक्षणाचा वेळ कमी करतात

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
हा दस्तऐवज AI भाषांतर सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) चा वापर करून अनुवादित केला आहे. जरी आम्ही अचूकतेसाठी प्रयत्न करतो, तरी कृपया लक्षात घ्या की स्वयंचलित भाषांतरांमध्ये त्रुटी किंवा अचूकतेची कमतरता असू शकते. मूळ दस्तऐवज त्याच्या मूळ भाषेत अधिकृत स्रोत मानला पाहिजे. महत्त्वाची माहिती असल्यास, व्यावसायिक मानवी भाषांतराची शिफारस केली जाते. या भाषांतराच्या वापरामुळे उद्भवणाऱ्या कोणत्याही गैरसमज किंवा चुकीच्या अर्थलावणीसाठी आम्ही जबाबदार नाही.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->