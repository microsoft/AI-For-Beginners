# AGENTS.md

## प्रोजेक्ट का अवलोकन

AI for Beginners, कृत्रिम बुद्धिमत्ता की मूलभूत बातों को समेटने वाला 12 सप्ताह और 24 पाठों का व्यापक पाठ्यक्रम है। इस शैक्षिक रिपॉज़िटरी में Jupyter Notebooks, क्विज़ और व्यावहारिक अभ्यासों के माध्यम से सीखने की सामग्री शामिल है। पाठ्यक्रम में शामिल हैं:

- ज्ञान निरूपण और विशेषज्ञ प्रणालियों के साथ प्रतीकात्मक AI
- TensorFlow और PyTorch के साथ न्यूरल नेटवर्क और डीप लर्निंग
- कंप्यूटर विज़न की तकनीकें और आर्किटेक्चर
- प्राकृतिक भाषा संसाधन (NLP) जिसमें ट्रांसफ़ॉर्मर और BERT शामिल हैं
- विशेष विषय: आनुवंशिक एल्गोरिदम, रीइन्फ़ोर्समेंट लर्निंग, मल्टी-एजेंट सिस्टम
- AI नैतिकता और ज़िम्मेदार AI के सिद्धांत

**प्रमुख तकनीकें:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (क्विज़ ऐप के लिए)

**आर्किटेक्चर:** शैक्षिक सामग्री वाली रिपॉज़िटरी, जिसमें Jupyter Notebooks विषय क्षेत्रों के अनुसार व्यवस्थित हैं। इसके साथ Vue.js पर आधारित क्विज़ ऐप और कई भाषाओं के लिए व्यापक समर्थन भी शामिल है।

## सेटअप कमांड

### प्राथमिक विकास परिवेश (Python/Jupyter)

यह पाठ्यक्रम Python और Jupyter Notebooks के साथ चलाने के लिए बनाया गया है। miniconda का उपयोग करना अनुशंसित तरीका है:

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

### वैकल्पिक: devcontainer का उपयोग

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### क्विज़ ऐप सेटअप

क्विज़ ऐप एक अलग Vue.js एप्लिकेशन है, जो यहाँ स्थित है `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## विकास कार्यप्रवाह

### Jupyter Notebooks के साथ काम करना

1. **स्थानीय विकास:**
   - conda परिवेश सक्रिय करें: `conda activate ai4beg`
   - Jupyter शुरू करें: `jupyter notebook` या `jupyter lab`
   - पाठ फ़ोल्डरों पर जाएँ और खोलें `.ipynb` फ़ाइलें
   - पाठों को समझने के लिए सेल को संवादात्मक रूप से चलाएँ

2. **Python एक्सटेंशन के साथ VS Code:**
   - VS Code में रिपॉज़िटरी खोलें
   - Python एक्सटेंशन इंस्टॉल करें
   - VS Code conda परिवेश को अपने-आप पहचानकर उपयोग करता है
   - खोलें `.ipynb` फ़ाइलें सीधे VS Code में

3. **क्लाउड में विकास:**
   - **GitHub Codespaces:** "Code" → "Codespaces" → "Create codespace on main" पर क्लिक करें
   - **Binder:** ब्राउज़र में खोलने के लिए README पर मौजूद Binder बैज का उपयोग करें
   - ध्यान दें: Binder के संसाधन सीमित हैं और वेब तक पहुँच पर कुछ प्रतिबंध हैं

### उन्नत पाठों के लिए GPU समर्थन

बाद के पाठों में GPU एक्सेलरेशन से काफ़ी लाभ होता है:

- **Azure Data Science VM:** GPU समर्थन वाली NC-सीरीज़ VM का उपयोग करें
- **Azure Machine Learning:** GPU कंप्यूट के साथ नोटबुक सुविधाओं का उपयोग करें
- **Google Colab:** नोटबुक को अलग-अलग अपलोड करें (इसमें मुफ़्त GPU समर्थन है)

### क्विज़ ऐप का विकास

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## परीक्षण संबंधी निर्देश

यह एक शैक्षिक रिपॉज़िटरी है, जो सॉफ़्टवेयर परीक्षण के बजाय सीखने की सामग्री पर केंद्रित है। इसमें पारंपरिक टेस्ट सूट नहीं है।

### सत्यापन के तरीके:

1. **Jupyter Notebooks:** कोड के उदाहरणों के काम करने की पुष्टि के लिए सेल क्रम से चलाएँ
2. **क्विज़ ऐप का परीक्षण:** विकास सर्वर के माध्यम से मैन्युअल परीक्षण
3. **अनुवाद का सत्यापन:** इसमें अनुवादित सामग्री देखें `translations/` फ़ोल्डर
4. **क्विज़ ऐप की लिंटिंग:** `npm run lint` में `etc/quiz-app/`

### कोड के उदाहरण चलाना:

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

- शैक्षिक कोड के लिए Python की मानक परंपराएँ अपनाएँ
- अनुकूलन के बजाय सीखने को प्राथमिकता देते हुए स्पष्ट और पढ़ने में आसान कोड लिखें
- मुख्य अवधारणाओं को समझाने वाली टिप्पणियाँ जोड़ें
- Jupyter Notebook के अनुकूल: जहाँ संभव हो, सेल स्व-निहित होने चाहिए
- पाठ्य सामग्री के लिए सख़्त लिंटिंग आवश्यकताएँ नहीं हैं

### JavaScript/Vue.js (क्विज़ ऐप)

- में ESLint कॉन्फ़िगरेशन `etc/quiz-app/eslint.config.js`
- चलाएँ `npm run lint` समस्याएँ जाँचने के लिए या `npm run lint -- --fix` सुधार लागू करने के लिए
- Vite और Node.js 24 LTS के साथ Vue 3 Options API की परंपराएँ
- कंपोनेंट-आधारित आर्किटेक्चर

### फ़ाइलों का संगठन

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

## बिल्ड और डिप्लॉयमेंट

### Jupyter सामग्री

बिल्ड प्रक्रिया की आवश्यकता नहीं है—Jupyter Notebooks सीधे चलाए जाते हैं।

### क्विज़ एप्लिकेशन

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

### दस्तावेज़ीकरण साइट

यह रिपॉज़िटरी दस्तावेज़ीकरण के लिए Docsify का उपयोग करती है:
- `index.html` प्रवेश बिंदु के रूप में काम करता है
- बिल्ड की आवश्यकता नहीं है—इसे सीधे GitHub Pages के ज़रिए उपलब्ध कराया जाता है
- यहाँ जाएँ: https://microsoft.github.io/AI-For-Beginners/

## योगदान संबंधी दिशानिर्देश

### पुल रिक्वेस्ट प्रक्रिया

1. **शीर्षक का प्रारूप:** बदलाव का वर्णन करने वाले स्पष्ट और सार्थक शीर्षक
2. **CLA की आवश्यकता:** Microsoft CLA पर हस्ताक्षर करना अनिवार्य है (स्वचालित जाँच)
3. **सामग्री संबंधी दिशानिर्देश:**
   - शैक्षिक उद्देश्य बनाए रखें और शुरुआती लोगों के अनुकूल दृष्टिकोण अपनाएँ
   - नोटबुक में सभी कोड उदाहरणों का परीक्षण करें
   - सुनिश्चित करें कि नोटबुक शुरू से अंत तक चलती हैं
   - अंग्रेज़ी सामग्री में बदलाव करने पर अनुवाद अपडेट करें
4. **क्विज़ ऐप में बदलाव:** चलाएँ `npm run lint` कमिट करने से पहले

### अनुवाद में योगदान

- अनुवाद GitHub Actions के ज़रिए co-op-translator का उपयोग करके स्वचालित किए जाते हैं
- मैन्युअल अनुवाद यहाँ रखें `translations/<language-code>/`
- क्विज़ के अनुवाद यहाँ रखें `etc/quiz-app/src/assets/translations/`
- समर्थित भाषाएँ: 40 से अधिक भाषाएँ (पूरी सूची के लिए README देखें)

### योगदान के सक्रिय क्षेत्र

वर्तमान ज़रूरतों के लिए देखें `etc/CONTRIBUTING.md` के लिए:
- डीप रीइन्फ़ोर्समेंट लर्निंग वाले अनुभाग
- ऑब्जेक्ट डिटेक्शन में सुधार
- Named Entity Recognition के उदाहरण
- कस्टम एम्बेडिंग प्रशिक्षण के नमूने

## परिवेश कॉन्फ़िगरेशन

### आवश्यक निर्भरताएँ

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

### परिवेश वेरिएबल

बुनियादी उपयोग के लिए किसी विशेष परिवेश वेरिएबल की आवश्यकता नहीं है।

Azure परिनियोजन के लिए (क्विज़ ऐप):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (Azure द्वारा अपने-आप सेट किया जाता है)

## डिबगिंग और समस्या निवारण

### आम समस्याएँ

**समस्या:** conda परिवेश बनाना विफल हो जाता है
- **समाधान:** पहले conda अपडेट करें: `conda update conda -y`
- पर्याप्त डिस्क स्थान सुनिश्चित करें (50GB की अनुशंसा की जाती है)

**समस्या:** Jupyter कर्नेल नहीं मिल रहा
- **समाधान:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**समस्या:** नोटबुक में GPU का पता नहीं चलता
- **समाधान:** 
  - CUDA इंस्टॉलेशन की पुष्टि करें: `nvidia-smi`
  - PyTorch GPU की जाँच करें: `python -c "import torch; print(torch.cuda.is_available())"`
  - TensorFlow GPU की जाँच करें: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**समस्या:** क्विज़ ऐप शुरू नहीं होता
- **समाधान:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**समस्या:** Binder का समय समाप्त हो जाता है या डाउनलोड रोक दिए जाते हैं
- **समाधान:** बेहतर संसाधन पहुँच के लिए GitHub Codespaces या स्थानीय सेटअप का उपयोग करें

### मेमोरी संबंधी समस्याएँ

कुछ पाठों के लिए काफ़ी RAM की आवश्यकता होती है (8GB या अधिक की अनुशंसा की जाती है):
- संसाधन-गहन पाठों के लिए क्लाउड VM का उपयोग करें
- मॉडल प्रशिक्षित करते समय अन्य एप्लिकेशन बंद करें
- मेमोरी कम पड़ने पर नोटबुक में बैच का आकार घटाएँ

## अतिरिक्त टिप्पणियाँ

### पाठ्यक्रम के प्रशिक्षकों के लिए

- शिक्षण संबंधी मार्गदर्शन के लिए देखें `lessons/0-course-setup/for-teachers.md` पाठों के लिए
- पाठ स्व-निहित हैं; इन्हें क्रम से या अलग-अलग चुनकर पढ़ाया जा सकता है
- अनुमानित अवधि: 12 सप्ताह, प्रति सप्ताह 2 पाठ

### क्लाउड संसाधन

- **Azure for Students:** छात्रों के लिए मुफ़्त क्रेडिट उपलब्ध हैं
- **Microsoft Learn:** पूरे पाठ्यक्रम में पूरक शिक्षण पथों के लिंक दिए गए हैं
- **Binder:** मुफ़्त, लेकिन संसाधन सीमित हैं और नेटवर्क पर कुछ प्रतिबंध हैं

### कोड चलाने के विकल्प

1. **स्थानीय (अनुशंसित):** पूरा नियंत्रण, बेहतरीन प्रदर्शन और GPU समर्थन
2. **GitHub Codespaces:** क्लाउड-आधारित VS Code, तुरंत पहुँच के लिए उपयोगी
3. **Binder:** ब्राउज़र-आधारित Jupyter, मुफ़्त लेकिन सीमित
4. **Azure ML Notebooks:** GPU समर्थन वाला एंटरप्राइज़ विकल्प
5. **Google Colab:** नोटबुक अलग-अलग अपलोड करें; मुफ़्त GPU स्तर उपलब्ध है

### नोटबुक के साथ काम करना

- नोटबुक इस तरह बनाई गई हैं कि सीखने के लिए उन्हें सेल-दर-सेल चलाया जाए
- कई नोटबुक पहली बार चलाने पर डेटासेट डाउनलोड करती हैं (इसमें समय लग सकता है)
- कुछ मॉडलों को उचित प्रशिक्षण समय के लिए GPU की आवश्यकता होती है
- कंप्यूट की ज़रूरत घटाने के लिए, जहाँ संभव हो, पहले से प्रशिक्षित मॉडल उपयोग किए जाते हैं

### प्रदर्शन संबंधी विचार

- कंप्यूटर विज़न के बाद के पाठ (CNNs, GANs) GPU से लाभान्वित होते हैं
- NLP के ट्रांसफ़ॉर्मर पाठों के लिए काफ़ी RAM की आवश्यकता हो सकती है
- शुरू से प्रशिक्षण देना शैक्षिक है, लेकिन इसमें समय लगता है
- ट्रांसफ़र लर्निंग के उदाहरण प्रशिक्षण समय घटाते हैं

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->