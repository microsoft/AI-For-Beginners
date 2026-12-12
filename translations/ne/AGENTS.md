# AGENTS.md

## परियोजना परिचय

AI for Beginners कृत्रिम बुद्धिमत्ताका आधारभूत विषय समेट्ने १२ हप्ता, २४ पाठको विस्तृत पाठ्यक्रम हो। यस शैक्षिक रिपोजिटरीमा Jupyter Notebooks, क्विजहरू र व्यावहारिक प्रयोगशालाहरूमार्फत सिकाइन्छ। पाठ्यक्रममा यी विषयहरू समेटिएका छन्:

- ज्ञान प्रतिनिधित्व र विशेषज्ञ प्रणालीसहितको प्रतीकात्मक AI
- TensorFlow र PyTorch सहितका न्युरल नेटवर्क र डीप लर्निङ
- कम्प्युटर भिजनका प्रविधि र संरचनाहरू
- प्राकृतिक भाषा प्रशोधन (NLP) ट्रान्सफर्मर र BERT लगायत
- विशेष विषयहरू: आनुवंशिक एल्गोरिदम, रिइन्फोर्समेन्ट लर्निङ, बहु-एजेन्ट प्रणाली
- AI नैतिकता र जिम्मेवार AI का सिद्धान्तहरू

**मुख्य प्रविधिहरू:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (क्विज एपका लागि)

**संरचना:** विषयअनुसार व्यवस्थित Jupyter Notebooks भएको शैक्षिक सामग्रीको रिपोजिटरी, जसलाई Vue.js मा आधारित क्विज एप्लिकेसन र विस्तृत बहुभाषिक समर्थनले पूरक बनाएको छ।

## सेटअप आदेशहरू

### प्राथमिक विकास वातावरण (Python/Jupyter)

यो पाठ्यक्रम Python र Jupyter Notebooks मा चलाउनका लागि तयार पारिएको हो। miniconda प्रयोग गर्नु सिफारिस गरिएको तरिका हो:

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

### वैकल्पिक: devcontainer प्रयोग गर्ने

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### क्विज एप सेटअप

क्विज एप एउटा छुट्टै Vue.js एप्लिकेसन हो, जुन यहाँ अवस्थित छ `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## विकास कार्यप्रवाह

### Jupyter Notebooks सँग काम गर्ने

1. **स्थानीय विकास:**
   - conda वातावरण सक्रिय गर्नुहोस्: `conda activate ai4beg`
   - Jupyter सुरु गर्नुहोस्: `jupyter notebook` वा `jupyter lab`
   - पाठका फोल्डरहरूमा जानुहोस् र फाइलहरू खोल्नुहोस् `.ipynb` फाइलहरू
   - पाठहरू पछ्याउन सेलहरू अन्तरक्रियात्मक रूपमा चलाउनुहोस्

2. **Python एक्सटेन्सनसहितको VS Code:**
   - रिपोजिटरीलाई VS Code मा खोल्नुहोस्
   - Python एक्सटेन्सन स्थापना गर्नुहोस्
   - VS Code ले conda वातावरण स्वतः पत्ता लगाएर प्रयोग गर्छ
   - खोल्नुहोस् `.ipynb` फाइलहरू सिधै VS Code मा

3. **क्लाउडमा विकास:**
   - **GitHub Codespaces:** "Code" → "Codespaces" → "Create codespace on main" मा क्लिक गर्नुहोस्
   - **Binder:** ब्राउजरमा खोल्न README को Binder ब्याज प्रयोग गर्नुहोस्
   - ध्यान दिनुहोस्: Binder का स्रोतसाधन सीमित छन् र वेब पहुँचमा केही प्रतिबन्धहरू छन्

### उन्नत पाठहरूका लागि GPU समर्थन

पछिल्ला पाठहरूमा GPU एक्सेलेरेसनले निकै फाइदा पुर्‍याउँछ:

- **Azure Data Science VM:** GPU समर्थन भएका NC-श्रृङ्खलाका VM प्रयोग गर्नुहोस्
- **Azure Machine Learning:** GPU कम्प्युट सुविधा भएका नोटबुक सुविधाहरू प्रयोग गर्नुहोस्
- **Google Colab:** नोटबुकहरू छुट्टाछुट्टै अपलोड गर्नुहोस् (यसमा निःशुल्क GPU समर्थन छ)

### क्विज एप विकास

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## परीक्षण निर्देशनहरू

यो सफ्टवेयर परीक्षणभन्दा सिकाइ सामग्रीमा केन्द्रित शैक्षिक रिपोजिटरी हो। यसमा परम्परागत परीक्षण सुइट छैन।

### पुष्टिकरणका तरिकाहरू:

1. **Jupyter Notebooks:** कोडका उदाहरणहरू सही रूपमा चल्छन् कि भनेर जाँच्न सेलहरू क्रमैसँग चलाउनुहोस्
2. **क्विज एप परीक्षण:** विकास सर्भरमार्फत म्यानुअल परीक्षण
3. **अनुवाद प्रमाणीकरण:** अनुवाद गरिएको सामग्री जाँच गर्नुहोस् `translations/` फोल्डरमा
4. **क्विज एपको लिन्टिङ:** `npm run lint` मा `etc/quiz-app/`

### कोडका उदाहरणहरू चलाउने:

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

- शैक्षिक कोडका लागि मानक Python परम्पराहरू
- अनुकूलनभन्दा सिकाइलाई प्राथमिकता दिने स्पष्ट र पढ्न सजिलो कोड
- मुख्य अवधारणाहरू बुझाउने टिप्पणीहरू
- Jupyter Notebook अनुकूल: सम्भव भएसम्म सेलहरू आफैँमा पूर्ण हुनुपर्छ
- पाठ्यक्रम सामग्रीका लागि कडा लिन्टिङ आवश्यकताहरू छैनन्

### JavaScript/Vue.js (क्विज एप)

- ESLint कन्फिगरेसन यहाँ छ `etc/quiz-app/eslint.config.js`
- चलाउनुहोस् `npm run lint` समस्याहरू जाँच गर्न वा `npm run lint -- --fix` समाधानहरू लागू गर्न
- Vite र Node.js 24 LTS सहितका Vue 3 Options API परम्पराहरू
- कम्पोनेन्टमा आधारित संरचना

### फाइलको सङ्गठन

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

## बिल्ड र डिप्लोयमेन्ट

### Jupyter सामग्री

बिल्ड प्रक्रिया आवश्यक छैन — Jupyter Notebooks सिधै चलाइन्छन्।

### क्विज एप्लिकेसन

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

### कागजात साइट

रिपोजिटरीले कागजातका लागि Docsify प्रयोग गर्छ:
- `index.html` प्रवेश बिन्दुको रूपमा काम गर्छ
- बिल्ड आवश्यक छैन — GitHub Pages मार्फत सिधै उपलब्ध गराइन्छ
- यहाँ पहुँच गर्नुहोस्: https://microsoft.github.io/AI-For-Beginners/

## योगदान गर्ने दिशानिर्देशहरू

### पुल रिक्वेस्ट प्रक्रिया

1. **शीर्षकको ढाँचा:** परिवर्तन स्पष्ट रूपमा वर्णन गर्ने, बुझ्न सजिला शीर्षकहरू
2. **CLA आवश्यकता:** Microsoft CLA मा हस्ताक्षर गरेको हुनुपर्छ (स्वचालित जाँच)
3. **सामग्रीसम्बन्धी दिशानिर्देशहरू:**
   - शैक्षिक उद्देश्य र सुरुआतीका लागि सहज दृष्टिकोण कायम राख्नुहोस्
   - नोटबुकका सबै कोड उदाहरणहरू परीक्षण गर्नुहोस्
   - नोटबुकहरू सुरुदेखि अन्त्यसम्म चल्ने कुरा सुनिश्चित गर्नुहोस्
   - अङ्ग्रेजी सामग्री परिमार्जन गर्दा अनुवादहरू अद्यावधिक गर्नुहोस्
4. **क्विज एपका परिवर्तनहरू:** चलाउनुहोस् `npm run lint` कमिट गर्नुअघि

### अनुवादमा योगदान

- co-op-translator प्रयोग गरेर GitHub Actions मार्फत अनुवाद स्वचालित गरिन्छ
- म्यानुअल अनुवादहरू यहाँ राख्नुहोस् `translations/<language-code>/`
- क्विजका अनुवादहरू यहाँ राख्नुहोस् `etc/quiz-app/src/assets/translations/`
- समर्थित भाषाहरू: ४० भन्दा बढी भाषाहरू (पूरा सूचीका लागि README हेर्नुहोस्)

### सक्रिय योगदानका क्षेत्रहरू

हालका आवश्यकताहरूका लागि हेर्नुहोस् `etc/CONTRIBUTING.md` लाई:
- डीप रिइन्फोर्समेन्ट लर्निङका खण्डहरू
- वस्तु पहिचानमा सुधारहरू
- नामित एकाइ पहिचानका उदाहरणहरू
- आफूअनुकूल एम्बेडिङ तालिमका नमुनाहरू

## वातावरण कन्फिगरेसन

### आवश्यक निर्भरताहरू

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

### वातावरण चरहरू

आधारभूत प्रयोगका लागि विशेष वातावरण चर आवश्यक छैन।

Azure डिप्लोयमेन्टका लागि (क्विज एप):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (Azure ले स्वतः सेट गर्छ)

## डिबगिङ र समस्या निवारण

### सामान्य समस्याहरू

**समस्या:** Conda वातावरण सिर्जना असफल हुन्छ
- **समाधान:** पहिले conda अद्यावधिक गर्नुहोस्: `conda update conda -y`
- पर्याप्त डिस्क ठाउँ छ भनी सुनिश्चित गर्नुहोस् (५० GB सिफारिस गरिन्छ)

**समस्या:** Jupyter कर्नेल फेला परेन
- **समाधान:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**समस्या:** नोटबुकमा GPU पत्ता लागेन
- **समाधान:** 
  - CUDA स्थापना जाँच गर्नुहोस्: `nvidia-smi`
  - PyTorch GPU जाँच गर्नुहोस्: `python -c "import torch; print(torch.cuda.is_available())"`
  - TensorFlow GPU जाँच गर्नुहोस्: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**समस्या:** क्विज एप सुरु हुँदैन
- **समाधान:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**समस्या:** Binder को समय सकिन्छ वा डाउनलोडहरू अवरुद्ध हुन्छन्
- **समाधान:** स्रोतसाधनमा राम्रो पहुँचका लागि GitHub Codespaces वा स्थानीय सेटअप प्रयोग गर्नुहोस्

### मेमोरीसम्बन्धी समस्याहरू

केही पाठहरूमा धेरै RAM आवश्यक पर्छ (८ GB वा बढी सिफारिस गरिन्छ):
- धेरै स्रोतसाधन चाहिने पाठहरूका लागि क्लाउड VM प्रयोग गर्नुहोस्
- मोडेल तालिम दिँदा अन्य एप्लिकेसनहरू बन्द गर्नुहोस्
- मेमोरी अपुग भए नोटबुकमा ब्याच आकार घटाउनुहोस्

## थप टिप्पणीहरू

### पाठ्यक्रमका प्रशिक्षकहरूका लागि

- हेर्नुहोस् `lessons/0-course-setup/for-teachers.md` पाठनसम्बन्धी मार्गदर्शनका लागि
- पाठहरू आफैँमा पूर्ण छन्; तिनलाई क्रमैसँग वा छुट्टाछुट्टै छानेर पढाउन सकिन्छ
- अनुमानित अवधि: हप्तामा २ पाठका दरले १२ हप्ता

### क्लाउड स्रोतसाधनहरू

- **विद्यार्थीहरूका लागि Azure:** विद्यार्थीहरूलाई निःशुल्क क्रेडिट उपलब्ध
- **Microsoft Learn:** पूरक सिकाइका मार्गहरू विभिन्न ठाउँमा लिंक गरिएका छन्
- **Binder:** निःशुल्क, तर स्रोतसाधन सीमित छन् र नेटवर्कमा केही प्रतिबन्धहरू छन्

### कोड चलाउने विकल्पहरू

1. **स्थानीय (सिफारिस गरिएको):** पूर्ण नियन्त्रण, उत्कृष्ट कार्यसम्पादन, GPU समर्थन
2. **GitHub Codespaces:** क्लाउडमा आधारित VS Code, छिटो पहुँचका लागि उपयुक्त
3. **Binder:** ब्राउजरमा आधारित Jupyter, निःशुल्क तर सीमित
4. **Azure ML Notebooks:** GPU समर्थनसहितको उद्यम विकल्प
5. **Google Colab:** नोटबुकहरू छुट्टाछुट्टै अपलोड गर्नुहोस्; निःशुल्क GPU तह उपलब्ध छ

### Notebooks सँग काम गर्ने

- सिकाइका लागि नोटबुकहरूलाई सेलअनुसार चलाउन मिल्ने गरी बनाइएको छ
- धेरै नोटबुकहरूले पहिलो पटक चलाउँदा डेटासेटहरू डाउनलोड गर्छन् (यसमा समय लाग्न सक्छ)
- केही मोडेलहरूलाई उचित तालिम समयका लागि GPU आवश्यक पर्छ
- कम्प्युट आवश्यकताहरू घटाउन सम्भव भएसम्म पूर्वतालिम गरिएका मोडेलहरू प्रयोग गरिन्छ

### कार्यसम्पादनसम्बन्धी विचारहरू

- पछिल्ला कम्प्युटर भिजनका पाठहरू (CNNs, GANs) GPU बाट फाइदा लिन्छन्
- NLP ट्रान्सफर्मरका पाठहरूमा धेरै RAM आवश्यक पर्न सक्छ
- सुरुदेखि तालिम दिनु शैक्षिक भए पनि समय लाग्छ
- ट्रान्सफर लर्निङका उदाहरणहरूले तालिम समय घटाउँछन्

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->