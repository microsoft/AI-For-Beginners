# AGENTS.md

## منصوبے کا جائزہ

AI for Beginners مصنوعی ذہانت کے بنیادی تصورات پر مشتمل 12 ہفتوں کا جامع نصاب ہے، جس میں 24 اسباق شامل ہیں۔ اس تعلیمی ذخیرے میں Jupyter Notebooks، کوئزز اور عملی مشقوں کے ذریعے اسباق شامل ہیں۔ نصاب میں یہ موضوعات شامل ہیں:

- علم کی نمائندگی اور ماہر نظاموں کے ساتھ علامتی AI
- TensorFlow اور PyTorch کے ساتھ نیورل نیٹ ورکس اور ڈیپ لرننگ
- کمپیوٹر وژن کی تکنیکیں اور آرکیٹیکچرز
- قدرتی زبان کی پروسیسنگ (NLP) بشمول ٹرانسفارمرز اور BERT
- خصوصی موضوعات: جینیاتی الگورتھمز، ری اِنفورسمنٹ لرننگ، ملٹی ایجنٹ سسٹمز
- AI اخلاقیات اور ذمہ دار AI کے اصول

**اہم ٹیکنالوجیز:** Python 3، Jupyter Notebooks، TensorFlow، PyTorch، Keras، OpenCV، Vue.js (کوئز ایپ کے لیے)

**آرکیٹیکچر:** تعلیمی مواد کا ذخیرہ جس میں Jupyter Notebooks موضوعاتی حصوں میں منظم ہیں، اور ساتھ ہی Vue.js پر مبنی کوئز ایپلی کیشن اور متعدد زبانوں کی وسیع معاونت بھی شامل ہے۔

## سیٹ اپ کے احکامات

### بنیادی ترقیاتی ماحول (Python/Jupyter)

یہ نصاب Python اور Jupyter Notebooks کے ساتھ چلانے کے لیے تیار کیا گیا ہے۔ تجویز کردہ طریقہ miniconda استعمال کرنا ہے:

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

### متبادل: devcontainer استعمال کرنا

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### کوئز ایپ کا سیٹ اپ

کوئز ایپ ایک الگ Vue.js ایپلی کیشن ہے جو یہاں موجود ہے `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## ترقیاتی ورک فلو

### Jupyter Notebooks کے ساتھ کام کرنا

1. **مقامی ترقی:**
   - conda ماحول فعال کریں: `conda activate ai4beg`
   - Jupyter شروع کریں: `jupyter notebook` یا `jupyter lab`
   - سبق کے فولڈرز پر جائیں اور کھولیں `.ipynb` فائلیں
   - اسباق پر عمل کرنے کے لیے سیلز کو انٹرایکٹو انداز میں چلائیں

2. **Python ایکسٹینشن کے ساتھ VS Code:**
   - ریپوزٹری کو VS Code میں کھولیں
   - Python ایکسٹینشن انسٹال کریں
   - VS Code خودکار طور پر conda ماحول کی شناخت کرکے اسے استعمال کرتا ہے
   - کھولیں `.ipynb` فائلیں براہِ راست VS Code میں

3. **کلاؤڈ میں ترقی:**
   - **GitHub Codespaces:** "Code" → "Codespaces" → "Create codespace on main" پر کلک کریں
   - **Binder:** براؤزر میں کھولنے کے لیے README پر موجود Binder بیج استعمال کریں
   - نوٹ: Binder کے وسائل محدود ہیں اور ویب تک رسائی پر کچھ پابندیاں ہیں

### اعلیٰ درجے کے اسباق کے لیے GPU کی معاونت

بعد کے اسباق میں GPU ایکسلریشن سے نمایاں فائدہ ہوتا ہے:

- **Azure Data Science VM:** GPU معاونت والی NC-series ورچوئل مشینیں استعمال کریں
- **Azure Machine Learning:** GPU کمپیوٹنگ کے ساتھ نوٹ بک کی خصوصیات استعمال کریں
- **Google Colab:** نوٹ بکس الگ الگ اپ لوڈ کریں (اس میں مفت GPU معاونت موجود ہے)

### کوئز ایپ کی ترقی

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## ٹیسٹنگ کی ہدایات

یہ تعلیمی ذخیرہ سافٹ ویئر کی ٹیسٹنگ کے بجائے سیکھنے کے مواد پر مرکوز ہے۔ اس میں روایتی ٹیسٹ سوٹ موجود نہیں ہے۔

### تصدیق کے طریقے:

1. **Jupyter Notebooks:** کوڈ کی مثالیں درست کام کرتی ہیں یا نہیں، یہ جانچنے کے لیے سیلز کو ترتیب وار چلائیں
2. **کوئز ایپ کی ٹیسٹنگ:** ترقیاتی سرور کے ذریعے دستی ٹیسٹنگ
3. **ترجمے کی تصدیق:** ترجمہ شدہ مواد دیکھیں `translations/` فولڈر
4. **کوئز ایپ کی Linting:** `npm run lint` میں `etc/quiz-app/`

### کوڈ کی مثالیں چلانا:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## کوڈ کا انداز

### Python کوڈ کا انداز

- تعلیمی کوڈ کے لیے Python کے معیاری اصول اپنائیں
- سیکھنے کو ترجیح دیتے ہوئے واضح اور قابلِ مطالعہ کوڈ لکھیں، نہ کہ اصلاح کو
- اہم تصورات کی وضاحت کرنے والے تبصرے
- Jupyter Notebook کے لیے موزوں: جہاں ممکن ہو، ہر سیل خود کفیل ہونا چاہیے
- سبق کے مواد کے لیے سخت linting تقاضے نہیں ہیں

### JavaScript/Vue.js (کوئز ایپ)

- میں ESLint کی ترتیبات `etc/quiz-app/eslint.config.js`
- چلائیں `npm run lint` مسائل کی جانچ کے لیے یا `npm run lint -- --fix` درستگیاں نافذ کرنے کے لیے
- Vite اور Node.js 24 LTS کے ساتھ Vue 3 Options API کے اصول
- اجزا پر مبنی آرکیٹیکچر

### فائلوں کی تنظیم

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

## بلڈ اور تعیناتی

### Jupyter مواد

کسی بلڈ کے عمل کی ضرورت نہیں — Jupyter Notebooks براہِ راست چلائی جاتی ہیں۔

### کوئز ایپلی کیشن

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

### دستاویزات کی سائٹ

ریپوزٹری دستاویزات کے لیے Docsify استعمال کرتی ہے:
- `index.html` ابتدائی نقطے کے طور پر کام کرتا ہے
- بلڈ کی ضرورت نہیں — GitHub Pages کے ذریعے براہِ راست پیش کیا جاتا ہے
- یہاں دیکھیں: https://microsoft.github.io/AI-For-Beginners/

## تعاون کے رہنما اصول

### Pull Request کا طریقۂ کار

1. **عنوان کی وضع:** واضح اور معلوماتی عنوانات جو تبدیلی کی وضاحت کریں
2. **CLA کی شرط:** Microsoft CLA پر دستخط ہونا لازمی ہیں (خودکار جانچ)
3. **مواد کے رہنما اصول:**
   - تعلیمی توجہ اور ابتدائی سیکھنے والوں کے لیے موزوں انداز برقرار رکھیں
   - نوٹ بکس میں کوڈ کی تمام مثالیں آزمائیں
   - یقینی بنائیں کہ نوٹ بکس ابتدا سے آخر تک چلتی ہیں
   - انگریزی مواد میں ترمیم کرنے پر ترجمے بھی اپ ڈیٹ کریں
4. **کوئز ایپ میں تبدیلیاں:** چلائیں `npm run lint` کمیٹ کرنے سے پہلے

### ترجمے میں تعاون

- ترجمے GitHub Actions کے ذریعے co-op-translator استعمال کرتے ہوئے خودکار ہیں
- دستی ترجمے یہاں رکھیں `translations/<language-code>/`
- کوئز کے ترجمے یہاں رکھیں `etc/quiz-app/src/assets/translations/`
- معاون زبانیں: 40 سے زیادہ زبانیں (مکمل فہرست کے لیے README دیکھیں)

### فعال تعاون کے شعبے

دیکھیں `etc/CONTRIBUTING.md` موجودہ ضروریات کے لیے:
- ڈیپ ری اِنفورسمنٹ لرننگ کے حصے
- آبجیکٹ ڈیٹیکشن میں بہتریاں
- نامیاتی ہستی کی شناخت کی مثالیں
- حسبِ ضرورت ایمبیڈنگ کی تربیت کے نمونے

## ماحول کی تشکیل

### ضروری انحصارات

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

### ماحولیاتی متغیرات

بنیادی استعمال کے لیے کسی خصوصی ماحولیاتی متغیر کی ضرورت نہیں۔

Azure کی تعیناتیوں کے لیے (کوئز ایپ):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (Azure خودکار طور پر ترتیب دیتا ہے)

## ڈیبگنگ اور مسائل کا ازالہ

### عام مسائل

**مسئلہ:** Conda ماحول بنانے میں ناکامی
- **حل:** پہلے conda اپ ڈیٹ کریں: `conda update conda -y`
- یقینی بنائیں کہ ڈسک میں کافی جگہ موجود ہے (50GB تجویز کیا جاتا ہے)

**مسئلہ:** Jupyter کرنل نہیں ملا
- **حل:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**مسئلہ:** نوٹ بکس میں GPU کی شناخت نہیں ہو رہی
- **حل:** 
  - CUDA کی تنصیب کی تصدیق کریں: `nvidia-smi`
  - PyTorch GPU چیک کریں: `python -c "import torch; print(torch.cuda.is_available())"`
  - TensorFlow GPU چیک کریں: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**مسئلہ:** کوئز ایپ شروع نہیں ہو رہی
- **حل:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**مسئلہ:** Binder کا وقت ختم ہو جاتا ہے یا ڈاؤن لوڈز روک دیتا ہے
- **حل:** وسائل تک بہتر رسائی کے لیے GitHub Codespaces یا مقامی سیٹ اپ استعمال کریں

### میموری کے مسائل

کچھ اسباق کے لیے کافی RAM درکار ہوتی ہے (8GB یا اس سے زیادہ تجویز کیا جاتا ہے):
- زیادہ وسائل استعمال کرنے والے اسباق کے لیے کلاؤڈ VMs استعمال کریں
- ماڈلز کی تربیت کے دوران دیگر ایپلی کیشنز بند کر دیں
- اگر میموری ختم ہو رہی ہو تو نوٹ بکس میں بیچ کا سائز کم کریں

## اضافی نوٹس

### کورس کے انسٹرکٹرز کے لیے

- دیکھیں `lessons/0-course-setup/for-teachers.md` تدریسی رہنمائی کے لیے
- اسباق خود کفیل ہیں اور انہیں ترتیب وار پڑھایا جا سکتا ہے یا انفرادی طور پر منتخب کیا جا سکتا ہے
- تخمینی دورانیہ: 12 ہفتے، ہر ہفتے 2 اسباق

### کلاؤڈ وسائل

- **طلبہ کے لیے Azure:** طلبہ کے لیے مفت کریڈٹس دستیاب ہیں
- **Microsoft Learn:** اضافی سیکھنے کے راستوں کے لنکس مختلف مقامات پر موجود ہیں
- **Binder:** مفت، مگر وسائل محدود ہیں اور نیٹ ورک پر کچھ پابندیاں ہیں

### کوڈ چلانے کے اختیارات

1. **مقامی (تجویز کردہ):** مکمل اختیار، بہترین کارکردگی، GPU معاونت
2. **GitHub Codespaces:** کلاؤڈ پر مبنی VS Code، فوری رسائی کے لیے موزوں
3. **Binder:** براؤزر پر مبنی Jupyter، مفت مگر محدود
4. **Azure ML Notebooks:** GPU معاونت کے ساتھ ادارہ جاتی اختیار
5. **Google Colab:** نوٹ بکس الگ الگ اپ لوڈ کریں، مفت GPU درجہ دستیاب ہے

### نوٹ بکس کے ساتھ کام کرنا

- نوٹ بکس کو سیکھنے کے لیے سیل بہ سیل چلانے کے انداز میں تیار کیا گیا ہے
- بہت سی نوٹ بکس پہلی بار چلانے پر ڈیٹاسیٹس ڈاؤن لوڈ کرتی ہیں (اس میں وقت لگ سکتا ہے)
- مناسب وقت میں تربیت کے لیے کچھ ماڈلز کو GPU درکار ہوتا ہے
- کمپیوٹنگ کی ضروریات گھٹانے کے لیے جہاں ممکن ہو پہلے سے تربیت یافتہ ماڈلز استعمال کیے جاتے ہیں

### کارکردگی سے متعلق امور

- بعد کے کمپیوٹر وژن کے اسباق (CNNs، GANs) GPU سے فائدہ اٹھاتے ہیں
- NLP ٹرانسفارمر اسباق کے لیے کافی RAM درکار ہو سکتی ہے
- شروع سے تربیت دینا تعلیمی اعتبار سے مفید، مگر وقت طلب ہے
- ٹرانسفر لرننگ کی مثالیں تربیت کا وقت کم کرتی ہیں

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->