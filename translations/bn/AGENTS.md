# AGENTS.md

## প্রকল্পের সংক্ষিপ্ত বিবরণ

AI for Beginners হলো কৃত্রিম বুদ্ধিমত্তার মৌলিক বিষয় নিয়ে ১২ সপ্তাহের, ২৪টি পাঠের একটি পূর্ণাঙ্গ পাঠ্যক্রম। এই শিক্ষামূলক রিপোজিটরিতে Jupyter Notebook, কুইজ এবং হাতে-কলমে ল্যাবের মাধ্যমে ব্যবহারিক পাঠ অন্তর্ভুক্ত রয়েছে। পাঠ্যক্রমে রয়েছে:

- জ্ঞান উপস্থাপন ও বিশেষজ্ঞ সিস্টেমসহ প্রতীকী AI
- TensorFlow ও PyTorch দিয়ে নিউরাল নেটওয়ার্ক এবং ডিপ লার্নিং
- কম্পিউটার ভিশনের কৌশল ও আর্কিটেকচার
- প্রাকৃতিক ভাষা প্রক্রিয়াকরণ (NLP) ট্রান্সফর্মার এবং BERT-সহ
- বিশেষায়িত বিষয়: জেনেটিক অ্যালগরিদম, রিইনফোর্সমেন্ট লার্নিং, মাল্টি-এজেন্ট সিস্টেম
- AI নীতিশাস্ত্র এবং দায়িত্বশীল AI-এর নীতিমালা

**মূল প্রযুক্তি:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (কুইজ অ্যাপের জন্য)

**আর্কিটেকচার:** বিষয়ভিত্তিক এলাকায় সাজানো Jupyter Notebook-সহ শিক্ষামূলক বিষয়বস্তুর রিপোজিটরি, যার সঙ্গে রয়েছে Vue.js-ভিত্তিক কুইজ অ্যাপ্লিকেশন এবং বিস্তৃত বহুভাষিক সহায়তা।

## সেটআপ কমান্ড

### প্রধান ডেভেলপমেন্ট পরিবেশ (Python/Jupyter)

পাঠ্যক্রমটি Python ও Jupyter Notebook-এ চালানোর জন্য তৈরি। miniconda ব্যবহার করাই প্রস্তাবিত পদ্ধতি:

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

### বিকল্প: devcontainer ব্যবহার

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### কুইজ অ্যাপ সেটআপ

কুইজ অ্যাপটি একটি পৃথক Vue.js অ্যাপ্লিকেশন, যা এখানে অবস্থিত `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## ডেভেলপমেন্টের কর্মপ্রবাহ

### Jupyter Notebook নিয়ে কাজ করা

1. **স্থানীয় ডেভেলপমেন্ট:**
   - conda পরিবেশ সক্রিয় করুন: `conda activate ai4beg`
   - Jupyter চালু করুন: `jupyter notebook` অথবা `jupyter lab`
   - পাঠের ফোল্ডারে যান এবং খুলুন `.ipynb` ফাইলগুলো
   - পাঠ অনুসরণ করতে সেলগুলো একে একে চালান

2. **Python এক্সটেনশনসহ VS Code:**
   - VS Code-এ রিপোজিটরি খুলুন
   - Python এক্সটেনশন ইনস্টল করুন
   - VS Code স্বয়ংক্রিয়ভাবে conda পরিবেশ শনাক্ত করে ব্যবহার করে
   - খুলুন `.ipynb` ফাইলগুলো সরাসরি VS Code-এ

3. **ক্লাউডে ডেভেলপমেন্ট:**
   - **GitHub Codespaces:** "Code" → "Codespaces" → "Create codespace on main"-এ ক্লিক করুন
   - **Binder:** ব্রাউজারে চালু করতে README-তে থাকা Binder ব্যাজ ব্যবহার করুন
   - দ্রষ্টব্য: Binder-এর রিসোর্স সীমিত এবং ওয়েবে প্রবেশের ক্ষেত্রে কিছু বিধিনিষেধ রয়েছে

### উন্নত পাঠের জন্য GPU সহায়তা

পরবর্তী পাঠগুলোতে GPU ত্বরণ উল্লেখযোগ্যভাবে উপকারী:

- **Azure Data Science VM:** GPU-সমর্থিত NC-সিরিজ VM ব্যবহার করুন
- **Azure Machine Learning:** GPU কম্পিউট-সহ নোটবুকের সুবিধা ব্যবহার করুন
- **Google Colab:** নোটবুকগুলো একেকটি করে আপলোড করুন (এতে বিনামূল্যে GPU সহায়তা রয়েছে)

### কুইজ অ্যাপ ডেভেলপমেন্ট

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## পরীক্ষার নির্দেশনা

এটি সফটওয়্যার পরীক্ষা নয়, বরং শিক্ষার বিষয়বস্তুর ওপর গুরুত্ব দেওয়া একটি শিক্ষামূলক রিপোজিটরি। এখানে প্রচলিত কোনো টেস্ট স্যুট নেই।

### যাচাইয়ের পদ্ধতি:

1. **Jupyter Notebook:** কোডের উদাহরণগুলো কাজ করছে কি না যাচাই করতে সেলগুলো ক্রমানুসারে চালান
2. **কুইজ অ্যাপ পরীক্ষা:** ডেভেলপমেন্ট সার্ভারের মাধ্যমে ম্যানুয়ালি পরীক্ষা করুন
3. **অনুবাদ যাচাই:** অনূদিত বিষয়বস্তু পরীক্ষা করুন `translations/` ফোল্ডারে
4. **কুইজ অ্যাপের লিন্টিং:** `npm run lint` এখানে `etc/quiz-app/`

### কোডের উদাহরণ চালানো:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## কোড স্টাইল

### Python কোড স্টাইল

- শিক্ষামূলক কোডের জন্য Python-এর প্রচলিত রীতিনীতি অনুসরণ করুন
- শেখাকে অপ্টিমাইজেশনের চেয়ে অগ্রাধিকার দিয়ে পরিষ্কার ও সহজে পাঠযোগ্য কোড লিখুন
- মূল ধারণাগুলো ব্যাখ্যা করে এমন মন্তব্য লিখুন
- Jupyter Notebook-উপযোগী: সম্ভব হলে সেলগুলো স্বয়ংসম্পূর্ণ হওয়া উচিত
- পাঠের বিষয়বস্তুর জন্য কঠোর লিন্টিংয়ের কোনো শর্ত নেই

### JavaScript/Vue.js (কুইজ অ্যাপ)

- ESLint কনফিগারেশন এখানে `etc/quiz-app/eslint.config.js`
- চালান `npm run lint` সমস্যা পরীক্ষা করতে অথবা `npm run lint -- --fix` সমাধান প্রয়োগ করতে
- Vite ও Node.js 24 LTS-সহ Vue 3 Options API-এর রীতিনীতি
- কম্পোনেন্ট-ভিত্তিক আর্কিটেকচার

### ফাইল বিন্যাস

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

## বিল্ড ও ডিপ্লয়মেন্ট

### Jupyter বিষয়বস্তু

কোনো বিল্ড প্রক্রিয়ার প্রয়োজন নেই—Jupyter Notebook সরাসরি চালানো হয়।

### কুইজ অ্যাপ্লিকেশন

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

### ডকুমেন্টেশন সাইট

রিপোজিটরিতে ডকুমেন্টেশনের জন্য Docsify ব্যবহার করা হয়:
- `index.html` প্রবেশদ্বার হিসেবে কাজ করে
- বিল্ডের প্রয়োজন নেই—GitHub Pages-এর মাধ্যমে সরাসরি পরিবেশিত হয়
- এখানে দেখুন: https://microsoft.github.io/AI-For-Beginners/

## অবদান রাখার নির্দেশিকা

### Pull Request প্রক্রিয়া

1. **শিরোনামের বিন্যাস:** পরিবর্তনটি স্পষ্টভাবে বর্ণনা করে এমন শিরোনাম দিন
2. **CLA-এর শর্ত:** Microsoft CLA-তে স্বাক্ষর করতে হবে (স্বয়ংক্রিয় পরীক্ষা)
3. **বিষয়বস্তুর নির্দেশিকা:**
   - শিক্ষামূলক লক্ষ্য বজায় রাখুন এবং নতুনদের জন্য সহজবোধ্য রাখুন
   - নোটবুকের কোডের সব উদাহরণ পরীক্ষা করুন
   - নিশ্চিত করুন, নোটবুকগুলো শুরু থেকে শেষ পর্যন্ত চলে
   - ইংরেজি বিষয়বস্তু পরিবর্তন করলে অনুবাদ হালনাগাদ করুন
4. **কুইজ অ্যাপের পরিবর্তন:** চালান `npm run lint` কমিট করার আগে

### অনুবাদে অবদান

- co-op-translator ব্যবহার করে GitHub Actions-এর মাধ্যমে অনুবাদ স্বয়ংক্রিয় করা হয়
- ম্যানুয়াল অনুবাদ এখানে রাখুন `translations/<language-code>/`
- কুইজের অনুবাদ এখানে `etc/quiz-app/src/assets/translations/`
- সমর্থিত ভাষা: ৪০টিরও বেশি (সম্পূর্ণ তালিকার জন্য README দেখুন)

### অবদানের সক্রিয় ক্ষেত্র

দেখুন `etc/CONTRIBUTING.md` বর্তমান প্রয়োজনের জন্য:
- ডিপ রিইনফোর্সমেন্ট লার্নিংয়ের বিভাগ
- অবজেক্ট ডিটেকশনের উন্নতি
- নেমড এন্টিটি রিকগনিশনের উদাহরণ
- কাস্টম এমবেডিং প্রশিক্ষণের নমুনা

## পরিবেশ কনফিগারেশন

### প্রয়োজনীয় নির্ভরতা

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

### পরিবেশ ভেরিয়েবল

মৌলিক ব্যবহারের জন্য বিশেষ কোনো পরিবেশ ভেরিয়েবল প্রয়োজন নেই।

Azure-এ ডিপ্লয়মেন্টের জন্য (কুইজ অ্যাপ):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (Azure স্বয়ংক্রিয়ভাবে সেট করে)

## ডিবাগিং ও সমস্যা সমাধান

### সাধারণ সমস্যা

**সমস্যা:** Conda পরিবেশ তৈরি করা ব্যর্থ হয়
- **সমাধান:** প্রথমে conda হালনাগাদ করুন: `conda update conda -y`
- পর্যাপ্ত ডিস্ক স্পেস আছে কি না নিশ্চিত করুন (৫০GB সুপারিশ করা হয়)

**সমস্যা:** Jupyter কার্নেল খুঁজে পাওয়া যাচ্ছে না
- **সমাধান:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**সমস্যা:** নোটবুকে GPU শনাক্ত হচ্ছে না
- **সমাধান:** 
  - CUDA ইনস্টলেশন যাচাই করুন: `nvidia-smi`
  - PyTorch GPU পরীক্ষা করুন: `python -c "import torch; print(torch.cuda.is_available())"`
  - TensorFlow GPU পরীক্ষা করুন: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**সমস্যা:** কুইজ অ্যাপ চালু হচ্ছে না
- **সমাধান:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**সমস্যা:** Binder-এর সময়সীমা শেষ হয়ে যায় বা ডাউনলোড আটকে দেয়
- **সমাধান:** আরও ভালোভাবে রিসোর্স ব্যবহারের জন্য GitHub Codespaces অথবা স্থানীয় সেটআপ ব্যবহার করুন

### মেমরির সমস্যা

কিছু পাঠের জন্য উল্লেখযোগ্য পরিমাণ RAM প্রয়োজন (৮GB বা তার বেশি সুপারিশ করা হয়):
- বেশি রিসোর্স লাগে এমন পাঠের জন্য ক্লাউড VM ব্যবহার করুন
- মডেল প্রশিক্ষণের সময় অন্যান্য অ্যাপ্লিকেশন বন্ধ করুন
- মেমরি শেষ হয়ে গেলে নোটবুকে ব্যাচের আকার কমান

## অতিরিক্ত তথ্য

### কোর্স প্রশিক্ষকদের জন্য

- দেখুন `lessons/0-course-setup/for-teachers.md` পাঠদানের নির্দেশনার জন্য
- পাঠগুলো স্বয়ংসম্পূর্ণ; ধারাবাহিকভাবে অথবা আলাদাভাবে বেছে নিয়ে পড়ানো যায়
- আনুমানিক সময়: সপ্তাহে ২টি পাঠ ধরে ১২ সপ্তাহ

### ক্লাউড রিসোর্স

- **শিক্ষার্থীদের জন্য Azure:** শিক্ষার্থীদের জন্য বিনামূল্যের ক্রেডিট পাওয়া যায়
- **Microsoft Learn:** পুরো কোর্সজুড়ে সম্পূরক শেখার পথের লিংক রয়েছে
- **Binder:** বিনামূল্যে, তবে রিসোর্স সীমিত এবং নেটওয়ার্কে কিছু বিধিনিষেধ রয়েছে

### কোড চালানোর বিকল্প

1. **স্থানীয় (প্রস্তাবিত):** সম্পূর্ণ নিয়ন্ত্রণ, সর্বোত্তম পারফরম্যান্স, GPU সহায়তা
2. **GitHub Codespaces:** ক্লাউড-ভিত্তিক VS Code, দ্রুত ব্যবহারের জন্য উপযোগী
3. **Binder:** ব্রাউজার-ভিত্তিক Jupyter; বিনামূল্যে, তবে সীমিত
4. **Azure ML Notebooks:** GPU সহায়তাসহ এন্টারপ্রাইজ বিকল্প
5. **Google Colab:** নোটবুকগুলো একেকটি করে আপলোড করুন; বিনামূল্যের GPU স্তর উপলভ্য

### নোটবুক নিয়ে কাজ করা

- শেখার সুবিধার্থে নোটবুকগুলো সেল ধরে ধরে চালানোর জন্য তৈরি
- অনেক নোটবুক প্রথমবার চালানোর সময় ডেটাসেট ডাউনলোড করে (এতে সময় লাগতে পারে)
- যুক্তিসংগত সময়ে প্রশিক্ষণের জন্য কিছু মডেলে GPU দরকার
- কম্পিউটের চাহিদা কমাতে সম্ভব হলে আগে থেকে প্রশিক্ষিত মডেল ব্যবহার করা হয়

### পারফরম্যান্স বিবেচনা

- কম্পিউটার ভিশনের পরবর্তী পাঠগুলো (CNN, GAN) GPU থেকে উপকৃত হয়
- NLP-এর ট্রান্সফর্মার পাঠগুলোতে উল্লেখযোগ্য পরিমাণ RAM লাগতে পারে
- শুরু থেকে প্রশিক্ষণ শিক্ষামূলক, তবে সময়সাপেক্ষ
- ট্রান্সফার লার্নিংয়ের উদাহরণ প্রশিক্ষণের সময় কমায়

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->