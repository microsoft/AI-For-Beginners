# AGENTS.md

## סקירת הפרויקט

AI for Beginners היא תוכנית לימודים מקיפה בת 12 שבועות ו-24 שיעורים, המכסה את יסודות הבינה המלאכותית. המאגר החינוכי הזה כולל שיעורים מעשיים באמצעות Jupyter Notebooks, בחנים ומעבדות מעשיות. תוכנית הלימודים מכסה:

- בינה מלאכותית סימבולית עם ייצוג ידע ומערכות מומחה
- רשתות עצביות ולמידה עמוקה עם TensorFlow ו-PyTorch
- טכניקות וארכיטקטורות של ראייה ממוחשבת
- עיבוד שפה טבעית (NLP) כולל טרנספורמרים ו-BERT
- נושאים מיוחדים: אלגוריתמים גנטיים, למידת חיזוק, מערכות מרובות סוכנים
- אתיקה בבינה מלאכותית ועקרונות של בינה מלאכותית אחראית

**טכנולוגיות מרכזיות:** Python 3, Jupyter Notebooks, TensorFlow, PyTorch, Keras, OpenCV, Vue.js (עבור אפליקציית הבוחן)

**ארכיטקטורה:** מאגר תוכן לימודי עם Jupyter Notebooks המאורגנים לפי תחומי נושא, בתוספת אפליקציית בוחן המבוססת על Vue.js ותמיכה נרחבת בריבוי שפות.

## פקודות התקנה

### סביבת הפיתוח הראשית (Python/Jupyter)

תוכנית הלימודים מיועדת לפעול עם Python ו-Jupyter Notebooks. הגישה המומלצת היא שימוש ב-miniconda:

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

### חלופה: שימוש ב-devcontainer

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### הגדרת אפליקציית הבוחן

אפליקציית הבוחן היא אפליקציית Vue.js נפרדת שנמצאת ב- `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## תהליך העבודה בפיתוח

### עבודה עם Jupyter Notebooks

1. **פיתוח מקומי:**
   - הפעלת סביבת conda: `conda activate ai4beg`
   - הפעלת Jupyter: `jupyter notebook` או `jupyter lab`
   - ניווט לתיקיות השיעורים ופתיחת `.ipynb` קבצים
   - הרצת תאים באופן אינטראקטיבי כדי לעבור על השיעורים

2. **VS Code עם הרחבת Python:**
   - פתיחת המאגר ב-VS Code
   - התקנת הרחבת Python
   - VS Code מזהה אוטומטית את סביבת conda ומשתמש בה
   - פתיחת `.ipynb` קבצים ישירות ב-VS Code

3. **פיתוח בענן:**
   - **GitHub Codespaces:** לחצו על "Code" → "Codespaces" → "Create codespace on main"
   - **Binder:** השתמשו בתג Binder שב-README כדי להפעיל בדפדפן
   - הערה: ל-Binder יש משאבים מוגבלים והגבלות מסוימות על גישה לאינטרנט

### תמיכה ב-GPU לשיעורים מתקדמים

שיעורים מתקדמים יותר מפיקים תועלת משמעותית מהאצת GPU:

- **Azure Data Science VM:** השתמשו במכונות וירטואליות מסדרת NC עם תמיכה ב-GPU
- **Azure Machine Learning:** השתמשו בתכונות המחברת עם מחשוב GPU
- **Google Colab:** העלו מחברות בנפרד (כולל תמיכה חינמית ב-GPU)

### פיתוח אפליקציית הבוחן

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## הוראות בדיקה

זהו מאגר חינוכי המתמקד בתוכן לימודי ולא בבדיקות תוכנה. אין בו חבילת בדיקות מסורתית.

### גישות לאימות:

1. **Jupyter Notebooks:** הריצו את התאים ברצף כדי לוודא שדוגמאות הקוד פועלות
2. **בדיקת אפליקציית הבוחן:** בדיקה ידנית באמצעות שרת הפיתוח
3. **אימות תרגומים:** בדיקת תוכן מתורגם ב- `translations/` תיקייה
4. **בדיקת קוד של אפליקציית הבוחן:** `npm run lint` ב- `etc/quiz-app/`

### הרצת דוגמאות קוד:

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## סגנון קוד

### סגנון קוד Python

- מוסכמות Python סטנדרטיות לקוד לימודי
- קוד ברור וקריא שמעדיף למידה על פני אופטימיזציה
- הערות המסבירות מושגים מרכזיים
- התאמה ל-Jupyter Notebook: ככל האפשר, על התאים להיות עצמאיים
- אין דרישות מחמירות ל-linting של תוכן השיעורים

### JavaScript/Vue.js (אפליקציית הבוחן)

- הגדרות ESLint ב- `etc/quiz-app/eslint.config.js`
- הריצו `npm run lint` כדי לבדוק בעיות או `npm run lint -- --fix` כדי להחיל תיקונים
- מוסכמות Vue 3 Options API עם Vite ו-Node.js 24 LTS
- ארכיטקטורה מבוססת רכיבים

### ארגון הקבצים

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

## בנייה ופריסה

### תוכן Jupyter

אין צורך בתהליך בנייה — Jupyter Notebooks מורצים ישירות.

### אפליקציית הבוחן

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

### אתר התיעוד

המאגר משתמש ב-Docsify לתיעוד:
- `index.html` משמש כנקודת הכניסה
- אין צורך בבנייה — התוכן מוגש ישירות דרך GitHub Pages
- גישה בכתובת: https://microsoft.github.io/AI-For-Beginners/

## הנחיות לתרומה

### תהליך בקשת משיכה

1. **פורמט הכותרת:** כותרות ברורות ותיאוריות המתארות את השינוי
2. **דרישת CLA:** יש לחתום על Microsoft CLA (בדיקה אוטומטית)
3. **הנחיות לתוכן:**
   - שמרו על התמקדות חינוכית ועל גישה ידידותית למתחילים
   - בדקו את כל דוגמאות הקוד במחברות
   - ודאו שהמחברות פועלות מתחילתן ועד סופן
   - עדכנו את התרגומים בעת שינוי תוכן באנגלית
4. **שינויים באפליקציית הבוחן:** הריצו `npm run lint` לפני ביצוע commit

### תרומות תרגום

- התרגומים מתבצעים באופן אוטומטי באמצעות GitHub Actions עם co-op-translator
- יש להוסיף תרגומים ידניים אל `translations/<language-code>/`
- תרגומי הבוחן נמצאים ב- `etc/quiz-app/src/assets/translations/`
- שפות נתמכות: יותר מ-40 שפות (לרשימה המלאה ראו את README)

### תחומים שבהם ניתן לתרום כעת

ראו את `etc/CONTRIBUTING.md` לצרכים הנוכחיים:
- פרקים בנושא למידת חיזוק עמוקה
- שיפורים בזיהוי אובייקטים
- דוגמאות לזיהוי ישויות בעלות שם
- דוגמאות לאימון הטמעות מותאמות אישית

## הגדרת הסביבה

### תלויות נדרשות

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

### משתני סביבה

אין צורך במשתני סביבה מיוחדים לשימוש בסיסי.

לפריסות Azure (אפליקציית הבוחן):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (מוגדר אוטומטית על ידי Azure)

## ניפוי שגיאות ופתרון בעיות

### בעיות נפוצות

**בעיה:** יצירת סביבת conda נכשלת
- **פתרון:** עדכנו תחילה את conda: `conda update conda -y`
- ודאו שיש מספיק מקום בדיסק (מומלץ להקצות 50GB)

**בעיה:** ליבת Jupyter לא נמצאה
- **פתרון:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**בעיה:** ה-GPU לא זוהה במחברות
- **פתרון:** 
  - ודאו שההתקנה של CUDA תקינה: `nvidia-smi`
  - בדיקת ה-GPU של PyTorch: `python -c "import torch; print(torch.cuda.is_available())"`
  - בדיקת ה-GPU של TensorFlow: `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**בעיה:** אפליקציית הבוחן לא מופעלת
- **פתרון:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**בעיה:** Binder פג תוקף או חוסם הורדות
- **פתרון:** השתמשו ב-GitHub Codespaces או בהתקנה מקומית כדי לקבל גישה טובה יותר למשאבים

### בעיות זיכרון

חלק מהשיעורים דורשים כמות משמעותית של RAM (מומלץ 8GB ומעלה):
- השתמשו במכונות וירטואליות בענן לשיעורים עתירי משאבים
- סגרו יישומים אחרים בעת אימון מודלים
- הקטינו את גדלי האצווה במחברות אם הזיכרון אוזל

## הערות נוספות

### למרצים בקורס

- ראו את `lessons/0-course-setup/for-teachers.md` להנחיות הוראה
- השיעורים עצמאיים וניתן ללמד אותם ברצף או לבחור שיעורים בנפרד
- משך משוער: 12 שבועות, בשני שיעורים בשבוע

### משאבי ענן

- **Azure for Students:** נקודות זכות בחינם זמינות לסטודנטים
- **Microsoft Learn:** מסלולי למידה משלימים המקושרים לאורך התוכן
- **Binder:** חינמי, אך עם משאבים מוגבלים והגבלות רשת מסוימות

### אפשרויות להרצת קוד

1. **מקומי (מומלץ):** שליטה מלאה, ביצועים מיטביים ותמיכה ב-GPU
2. **GitHub Codespaces:** VS Code מבוסס ענן, מתאים לגישה מהירה
3. **Binder:** Jupyter בדפדפן, חינמי אך מוגבל
4. **Azure ML Notebooks:** אפשרות ארגונית עם תמיכה ב-GPU
5. **Google Colab:** העלאת מחברות בנפרד; זמינה שכבת GPU בחינם

### עבודה עם מחברות

- המחברות מיועדות להרצה תא אחר תא לצורכי למידה
- מחברות רבות מורידות מערכי נתונים בהרצה הראשונה (הדבר עשוי להימשך זמן מה)
- מודלים מסוימים דורשים GPU כדי שזמני האימון יהיו סבירים
- במידת האפשר משתמשים במודלים שאומנו מראש כדי לצמצם את דרישות החישוב

### שיקולי ביצועים

- שיעורים מתקדמים יותר בראייה ממוחשבת (CNNs, GANs) מפיקים תועלת מ-GPU
- שיעורי NLP בנושא טרנספורמרים עשויים לדרוש כמות משמעותית של RAM
- אימון מאפס הוא לימודי, אך גוזל זמן
- דוגמאות ללמידת העברה מצמצמות את זמן האימון

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->