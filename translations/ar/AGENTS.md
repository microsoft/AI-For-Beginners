# AGENTS.md

## نظرة عامة على المشروع

يمثل AI for Beginners منهجًا شاملًا يمتد على 12 أسبوعًا و24 درسًا، ويغطي أساسيات الذكاء الاصطناعي. يضم هذا المستودع التعليمي دروسًا عملية باستخدام دفاتر Jupyter واختبارات قصيرة ومختبرات تطبيقية. ويغطي المنهج ما يلي:

- الذكاء الاصطناعي الرمزي، وتمثيل المعرفة، والأنظمة الخبيرة
- الشبكات العصبية والتعلم العميق باستخدام TensorFlow وPyTorch
- تقنيات ورُسوميات الرؤية الحاسوبية
- معالجة اللغة الطبيعية (NLP) بما في ذلك المحوّلات وBERT
- موضوعات متخصصة: الخوارزميات الجينية، والتعلم المعزز، والأنظمة متعددة الوكلاء
- أخلاقيات الذكاء الاصطناعي ومبادئ الذكاء الاصطناعي المسؤول

**التقنيات الرئيسية:** Python 3 ودفاتر Jupyter وTensorFlow وPyTorch وKeras وOpenCV وVue.js (لتطبيق الاختبارات القصيرة)

**البنية:** مستودع للمحتوى التعليمي يضم دفاتر Jupyter منظمة حسب المجالات، ويكمّله تطبيق للاختبارات القصيرة قائم على Vue.js ودعم واسع للغات متعددة.

## أوامر الإعداد

### بيئة التطوير الأساسية (Python/Jupyter)

صُمم المنهج للعمل باستخدام Python ودفاتر Jupyter. والطريقة الموصى بها هي استخدام miniconda:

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

### بديل: استخدام devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### إعداد تطبيق الاختبارات القصيرة

تطبيق الاختبارات القصيرة هو تطبيق Vue.js منفصل موجود في `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## سير عمل التطوير

### العمل باستخدام دفاتر Jupyter

1. **التطوير المحلي:**
   - فعّل بيئة conda: `conda activate ai4beg`
   - ابدأ Jupyter: `jupyter notebook` أو `jupyter lab`
   - انتقل إلى مجلدات الدروس وافتح `.ipynb` الملفات
   - شغّل الخلايا تفاعليًا لمتابعة الدروس

2. **VS Code مع إضافة Python:**
   - افتح المستودع في VS Code
   - ثبّت إضافة Python
   - يكتشف VS Code بيئة conda ويستخدمها تلقائيًا
   - افتح `.ipynb` الملفات مباشرةً في VS Code

3. **التطوير السحابي:**
   - **GitHub Codespaces:** انقر على "Code" ← "Codespaces" ← "Create codespace on main"
   - **Binder:** استخدم شارة Binder في README لفتح المحتوى في المتصفح
   - ملاحظة: موارد Binder محدودة، كما توجد بعض القيود على الوصول إلى الويب

### دعم GPU للدروس المتقدمة

تستفيد الدروس اللاحقة كثيرًا من تسريع GPU:

- **Azure Data Science VM:** استخدم أجهزة NC الافتراضية الداعمة لـ GPU
- **Azure Machine Learning:** استخدم ميزات الدفاتر مع الحوسبة عبر GPU
- **Google Colab:** حمّل الدفاتر كلًا على حدة (يوفر دعمًا مجانيًا لـ GPU)

### تطوير تطبيق الاختبارات القصيرة

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## تعليمات الاختبار

هذا مستودع تعليمي يركز على محتوى التعلم وليس على اختبار البرمجيات. ولا يتضمن مجموعة اختبارات تقليدية.

### أساليب التحقق:

1. **دفاتر Jupyter:** نفّذ الخلايا بالتتابع للتحقق من عمل أمثلة التعليمات البرمجية
2. **اختبار تطبيق الاختبارات القصيرة:** اختبار يدوي عبر خادم التطوير
3. **التحقق من الترجمة:** تحقق من المحتوى المترجم في `translations/` المجلد
4. **فحص تطبيق الاختبارات القصيرة:** `npm run lint` في `etc/quiz-app/`

### تشغيل أمثلة التعليمات البرمجية:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## أسلوب كتابة التعليمات البرمجية

### أسلوب كتابة Python

- اتباع أعراف Python القياسية في التعليمات البرمجية التعليمية
- كتابة تعليمات برمجية واضحة وسهلة القراءة، مع إعطاء الأولوية للتعلم على حساب التحسين
- تعليقات تشرح المفاهيم الأساسية
- ملائمة لدفاتر Jupyter: ينبغي أن تكون الخلايا مستقلة قدر الإمكان
- لا توجد متطلبات صارمة لفحص محتوى الدروس

### JavaScript/Vue.js (تطبيق الاختبارات القصيرة)

- إعداد ESLint في `etc/quiz-app/eslint.config.js`
- شغّل `npm run lint` للتحقق من المشكلات أو `npm run lint -- --fix` لتطبيق الإصلاحات
- اتباع أعراف Vue 3 Options API مع Vite وNode.js 24 LTS
- بنية قائمة على المكونات

### تنظيم الملفات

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

## البناء والنشر

### محتوى Jupyter

لا حاجة إلى عملية بناء؛ إذ تُنفّذ دفاتر Jupyter مباشرةً.

### تطبيق الاختبارات القصيرة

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

### موقع التوثيق

يستخدم المستودع Docsify للتوثيق:
- `index.html` يُستخدم كنقطة دخول
- لا حاجة إلى بناء؛ يُعرض مباشرةً عبر GitHub Pages
- يمكن الوصول إليه على: https://microsoft.github.io/AI-For-Beginners/

## إرشادات المساهمة

### إجراءات طلب السحب

1. **تنسيق العنوان:** استخدم عناوين واضحة وواصفة تلخص التغيير
2. **متطلب CLA:** يجب توقيع اتفاقية Microsoft CLA (فحص آلي)
3. **إرشادات المحتوى:**
   - حافظ على التركيز التعليمي واجعل المحتوى ملائمًا للمبتدئين
   - اختبر جميع أمثلة التعليمات البرمجية في الدفاتر
   - تأكد من تشغيل الدفاتر من البداية إلى النهاية
   - حدّث الترجمات عند تعديل المحتوى الإنجليزي
4. **تغييرات تطبيق الاختبارات القصيرة:** شغّل `npm run lint` قبل الإيداع

### المساهمة في الترجمة

- تُؤتمت الترجمات عبر GitHub Actions باستخدام co-op-translator
- أضف الترجمات اليدوية إلى `translations/<language-code>/`
- ترجمات الاختبارات القصيرة في `etc/quiz-app/src/assets/translations/`
- اللغات المدعومة: أكثر من 40 لغة (راجع README للاطلاع على القائمة الكاملة)

### مجالات المساهمة الحالية

راجع `etc/CONTRIBUTING.md` للاطلاع على الاحتياجات الحالية:
- أقسام التعلم المعزز العميق
- تحسينات اكتشاف الكائنات
- أمثلة على التعرف على الكيانات المسماة
- عينات تدريب تضمينات مخصصة

## إعداد البيئة

### التبعيات المطلوبة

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

### متغيرات البيئة

لا يلزم إعداد متغيرات بيئة خاصة للاستخدام الأساسي.

لنشر Azure (تطبيق الاختبارات القصيرة):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (يُضبط تلقائيًا بواسطة Azure)

## تصحيح الأخطاء واستكشافها وإصلاحها

### المشكلات الشائعة

**المشكلة:** فشل إنشاء بيئة conda
- **الحل:** حدّث conda أولًا: `conda update conda -y`
- تأكد من توفر مساحة كافية على القرص (يوصى بمساحة 50GB)

**المشكلة:** تعذّر العثور على نواة Jupyter
- **الحل:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**المشكلة:** لم يتم اكتشاف GPU في الدفاتر
- **الحل:** 
  - تحقق من تثبيت CUDA: `nvidia-smi`
  - تحقق من GPU في PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - تحقق من GPU في TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**المشكلة:** تعذّر تشغيل تطبيق الاختبارات القصيرة
- **الحل:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**المشكلة:** انتهت مهلة Binder أو حظر التنزيلات
- **الحل:** استخدم GitHub Codespaces أو الإعداد المحلي للاستفادة من موارد أفضل

### مشكلات الذاكرة

تتطلب بعض الدروس قدرًا كبيرًا من ذاكرة الوصول العشوائي (يوصى بذاكرة 8GB أو أكثر):
- استخدم أجهزة افتراضية سحابية للدروس التي تستهلك موارد كثيرة
- أغلق التطبيقات الأخرى أثناء تدريب النماذج
- قلّل أحجام الدُفعات في الدفاتر إذا نفدت الذاكرة

## ملاحظات إضافية

### لمدرّسي المقرر

- راجع `lessons/0-course-setup/for-teachers.md` للحصول على إرشادات التدريس
- الدروس مستقلة بذاتها ويمكن تدريسها بالتتابع أو اختيارها كلٌّ على حدة
- المدة التقديرية: 12 أسبوعًا بمعدل درسين أسبوعيًا

### الموارد السحابية

- **Azure for Students:** أرصدة مجانية متاحة للطلاب
- **Microsoft Learn:** مسارات تعلم تكميلية مرتبطة في أنحاء المحتوى
- **Binder:** مجاني، لكن موارده محدودة وتوجد بعض قيود الشبكة

### خيارات تنفيذ التعليمات البرمجية

1. **محلي (موصى به):** تحكم كامل وأفضل أداء ودعم لـ GPU
2. **GitHub Codespaces:** VS Code سحابي، مناسب للوصول السريع
3. **Binder:** Jupyter عبر المتصفح، مجاني لكنه محدود
4. **Azure ML Notebooks:** خيار للمؤسسات مع دعم لـ GPU
5. **Google Colab:** حمّل الدفاتر كلًا على حدة، مع توفر فئة مجانية تدعم GPU

### العمل باستخدام الدفاتر

- صُممت الدفاتر لتُشغّل خليةً تلو الأخرى بغرض التعلم
- تنزّل دفاتر كثيرة مجموعات البيانات عند تشغيلها لأول مرة (وقد يستغرق ذلك وقتًا)
- تتطلب بعض النماذج GPU للحصول على أوقات تدريب معقولة
- تُستخدم النماذج المدرّبة مسبقًا كلما أمكن لتقليل متطلبات الحوسبة

### اعتبارات الأداء

- دروس الرؤية الحاسوبية المتقدمة (مثل CNNs وGANs) تستفيد من GPU
- قد تتطلب دروس محوّلات NLP قدرًا كبيرًا من ذاكرة الوصول العشوائي
- التدريب من الصفر مفيد تعليميًا لكنه يستغرق وقتًا طويلًا
- تقلل أمثلة التعلم بالنقل من وقت التدريب

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->