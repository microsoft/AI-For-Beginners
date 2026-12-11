# AGENTS.md

## نمای کلی پروژه

AI for Beginners یک برنامهٔ درسی جامع ۱۲ هفته‌ای با ۲۴ درس است که مبانی هوش مصنوعی را پوشش می‌دهد. این مخزن آموزشی شامل درس‌های عملی با استفاده از Jupyter Notebook، آزمون‌ها و آزمایشگاه‌های عملی است. سرفصل‌ها شامل موارد زیر است:

- هوش مصنوعی نمادین با بازنمایی دانش و سامانه‌های خبره
- شبکه‌های عصبی و یادگیری عمیق با TensorFlow و PyTorch
- فنون و معماری‌های بینایی ماشین
- پردازش زبان طبیعی (پردازش زبان طبیعی) از جمله ترنسفورمرها و BERT
- موضوعات تخصصی: الگوریتم‌های ژنتیک، یادگیری تقویتی، سامانه‌های چندعاملی
- اخلاق هوش مصنوعی و اصول هوش مصنوعی مسئولانه

**فناوری‌های کلیدی:** Python 3، Jupyter Notebook، TensorFlow، PyTorch، Keras، OpenCV، Vue.js (برای برنامهٔ آزمون)

**معماری:** مخزنی از محتوای آموزشی با Jupyter Notebookهای سازمان‌دهی‌شده بر اساس حوزه‌های موضوعی، همراه با یک برنامهٔ آزمون مبتنی بر Vue.js و پشتیبانی گسترده از چندین زبان.

## دستورهای راه‌اندازی

### محیط توسعهٔ اصلی (Python/Jupyter)

این برنامهٔ درسی برای اجرا با Python و Jupyter Notebook طراحی شده است. روش پیشنهادی استفاده از miniconda است:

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

### جایگزین: استفاده از devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### راه‌اندازی برنامهٔ آزمون

برنامهٔ آزمون یک برنامهٔ جداگانهٔ Vue.js است که در مسیر `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## گردش‌کار توسعه

### کار با Jupyter Notebookها

1. **توسعهٔ محلی:**
   - فعال‌کردن محیط conda: `conda activate ai4beg`
   - اجرای Jupyter: `jupyter notebook` یا `jupyter lab`
   - به پوشه‌های درس بروید و فایل‌های `.ipynb` را باز کنید
   - سلول‌ها را به‌صورت تعاملی اجرا کنید تا درس‌ها را دنبال کنید

2. **VS Code به‌همراه افزونهٔ Python:**
   - مخزن را در VS Code باز کنید
   - افزونهٔ Python را نصب کنید
   - VS Code به‌طور خودکار محیط conda را شناسایی و استفاده می‌کند
   - فایل‌های `.ipynb` را مستقیماً در VS Code باز کنید

3. **توسعهٔ ابری:**
   - **GitHub Codespaces:** روی «Code» ← «Codespaces» ← «Create codespace on main» کلیک کنید
   - **Binder:** برای اجرا در مرورگر، از نشان Binder در README استفاده کنید
   - توجه: منابع Binder محدود هستند و دسترسی وب در آن با برخی محدودیت‌ها روبه‌رو است

### پشتیبانی از GPU برای درس‌های پیشرفته

درس‌های بعدی از شتاب‌دهی GPU به‌طور چشمگیری سود می‌برند:

- **Azure Data Science VM:** از ماشین‌های مجازی سری NC با پشتیبانی از GPU استفاده کنید
- **Azure Machine Learning:** از قابلیت‌های Notebook به‌همراه پردازش GPU استفاده کنید
- **Google Colab:** Notebookها را به‌صورت جداگانه بارگذاری کنید (از GPU رایگان پشتیبانی می‌کند)

### توسعهٔ برنامهٔ آزمون

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## دستورالعمل‌های آزمایش

این مخزن آموزشی بر محتوای یادگیری متمرکز است، نه آزمایش نرم‌افزار. مجموعه‌آزمایش سنتی‌ای وجود ندارد.

### روش‌های اعتبارسنجی:

1. **Jupyter Notebookها:** سلول‌ها را به‌ترتیب اجرا کنید تا مطمئن شوید نمونه‌کدها درست کار می‌کنند
2. **آزمایش برنامهٔ آزمون:** آزمایش دستی از طریق سرور توسعه
3. **اعتبارسنجی ترجمه:** محتوای ترجمه‌شده را در پوشهٔ `translations/` بررسی کنید
4. **بررسی کد برنامهٔ آزمون:** `npm run lint` در `etc/quiz-app/`

### اجرای نمونه‌کدها:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## سبک کدنویسی

### سبک کدنویسی Python

- قراردادهای رایج Python برای کدهای آموزشی
- کدی روشن و خوانا که یادگیری را بر بهینه‌سازی مقدم می‌داند
- توضیح مفاهیم کلیدی با استفاده از نظرها
- سازگار با Jupyter Notebook: سلول‌ها تا حد امکان باید مستقل باشند
- برای محتوای درس‌ها الزام سخت‌گیرانه‌ای به بررسی کد وجود ندارد

### JavaScript/Vue.js (برنامهٔ آزمون)

- پیکربندی ESLint در `etc/quiz-app/eslint.config.js`
- اجرا کنید `npm run lint` تا مشکلات را بررسی کنید، یا `npm run lint -- --fix` برای اعمال اصلاحات
- قراردادهای Vue 3 Options API به‌همراه Vite و Node.js 24 LTS
- معماری مبتنی بر مؤلفه

### سازمان‌دهی فایل‌ها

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

## ساخت و استقرار

### محتوای Jupyter

به فرایند ساخت نیازی نیست؛ Jupyter Notebookها مستقیماً اجرا می‌شوند.

### برنامهٔ آزمون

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

### وب‌سایت مستندات

این مخزن برای مستندسازی از Docsify استفاده می‌کند:
- `index.html` به‌عنوان نقطهٔ ورود عمل می‌کند
- نیازی به ساخت نیست؛ مستقیماً از طریق GitHub Pages ارائه می‌شود
- دسترسی از طریق: https://microsoft.github.io/AI-For-Beginners/

## راهنمای مشارکت

### روند درخواست ادغام (Pull Request)

1. **قالب عنوان:** عنوان‌های روشن و توصیفی که تغییر را شرح می‌دهند
2. **الزام CLA:** باید CLA مایکروسافت امضا شده باشد (بررسی خودکار)
3. **راهنمای محتوا:**
   - رویکرد آموزشی و مناسب برای مبتدیان را حفظ کنید
   - همهٔ نمونه‌کدهای داخل Notebookها را آزمایش کنید
   - مطمئن شوید Notebookها از ابتدا تا انتها اجرا می‌شوند
   - در صورت تغییر محتوای انگلیسی، ترجمه‌ها را به‌روزرسانی کنید
4. **تغییرات برنامهٔ آزمون:** اجرا کنید `npm run lint` پیش از ثبت تغییرات

### مشارکت در ترجمه

- ترجمه‌ها با استفاده از co-op-translator و از طریق GitHub Actions به‌صورت خودکار انجام می‌شوند
- ترجمه‌های دستی را در `translations/<language-code>/`
- ترجمه‌های آزمون را در `etc/quiz-app/src/assets/translations/`
- زبان‌های پشتیبانی‌شده: بیش از ۴۰ زبان (برای مشاهدهٔ فهرست کامل، README را ببینید)

### حوزه‌های فعال مشارکت

برای آگاهی از نیازهای فعلی، به `etc/CONTRIBUTING.md` مراجعه کنید:
- بخش‌های یادگیری تقویتی عمیق
- بهبودهای تشخیص اشیا
- نمونه‌های تشخیص موجودیت‌های نام‌دار
- نمونه‌های آموزش تعبیه‌سازی سفارشی

## پیکربندی محیط

### وابستگی‌های لازم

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

### متغیرهای محیطی

برای استفادهٔ پایه، به متغیرهای محیطی ویژه‌ای نیاز نیست.

برای استقرارهای Azure (برنامهٔ آزمون):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (به‌طور خودکار توسط Azure تنظیم می‌شود)

## اشکال‌زدایی و عیب‌یابی

### مشکلات رایج

**مشکل:** ایجاد محیط conda ناموفق است
- **راه‌حل:** ابتدا conda را به‌روزرسانی کنید: `conda update conda -y`
- از وجود فضای کافی روی دیسک مطمئن شوید (۵۰ گیگابایت پیشنهاد می‌شود)

**مشکل:** هستهٔ Jupyter پیدا نشد
- **راه‌حل:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**مشکل:** GPU در Notebookها شناسایی نمی‌شود
- **راه‌حل:** 
  - نصب CUDA را بررسی کنید: `nvidia-smi`
  - GPU در PyTorch را بررسی کنید: `python -c "import torch; print(torch.cuda.is_available())"`
  - GPU در TensorFlow را بررسی کنید: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**مشکل:** برنامهٔ آزمون اجرا نمی‌شود
- **راه‌حل:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**مشکل:** Binder زمان‌پایان می‌دهد یا جلوی بارگیری‌ها را می‌گیرد
- **راه‌حل:** برای دسترسی بهتر به منابع، از GitHub Codespaces یا راه‌اندازی محلی استفاده کنید

### مشکلات حافظه

برخی درس‌ها به مقدار زیادی RAM نیاز دارند (۸ گیگابایت یا بیشتر پیشنهاد می‌شود):
- برای درس‌های نیازمند منابع زیاد از ماشین‌های مجازی ابری استفاده کنید
- هنگام آموزش مدل‌ها، برنامه‌های دیگر را ببندید
- اگر حافظه کم آوردید، اندازهٔ دسته‌ها را در Notebookها کاهش دهید

## یادداشت‌های تکمیلی

### برای مدرسان دوره

- برای راهنمای تدریس، به `lessons/0-course-setup/for-teachers.md` مراجعه کنید
- درس‌ها مستقل هستند و می‌توان آن‌ها را به‌ترتیب یا به‌صورت جداگانه تدریس کرد
- زمان تخمینی: ۱۲ هفته، با ۲ درس در هر هفته

### منابع ابری

- **Azure for Students:** اعتبار رایگان برای دانشجویان در دسترس است
- **Microsoft Learn:** مسیرهای یادگیری تکمیلی در بخش‌های مختلف پیوند داده شده‌اند
- **Binder:** رایگان، اما با منابع محدود و برخی محدودیت‌های شبکه

### گزینه‌های اجرای کد

1. **محلی (پیشنهادی):** کنترل کامل، بهترین کارایی و پشتیبانی از GPU
2. **GitHub Codespaces:** VS Code مبتنی بر ابر، مناسب برای دسترسی سریع
3. **Binder:** Jupyter مبتنی بر مرورگر؛ رایگان اما محدود
4. **Azure ML Notebooks:** گزینهٔ سازمانی با پشتیبانی از GPU
5. **Google Colab:** بارگذاری Notebookها به‌صورت جداگانه؛ سطح رایگان با GPU در دسترس است

### کار با Notebookها

- Notebookها برای اجرا و یادگیری، سلول‌به‌سلول طراحی شده‌اند
- بسیاری از Notebookها در نخستین اجرا مجموعه‌داده‌ها را بارگیری می‌کنند (ممکن است زمان‌بر باشد)
- برای آموزش برخی مدل‌ها با زمان معقول، به GPU نیاز است
- در صورت امکان از مدل‌های ازپیش‌آموزش‌دیده استفاده می‌شود تا نیازهای پردازشی کاهش یابد

### ملاحظات کارایی

- درس‌های بعدی بینایی ماشین (شبکه‌های عصبی کانولوشنی (CNN)، شبکه‌های مولد تخاصمی (GAN)) از GPU سود می‌برند
- درس‌های ترنسفورمر در پردازش زبان طبیعی ممکن است به RAM زیادی نیاز داشته باشند
- آموزش از ابتدا آموزشی است، اما زمان زیادی می‌برد
- نمونه‌های یادگیری انتقالی زمان آموزش را به حداقل می‌رسانند

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->