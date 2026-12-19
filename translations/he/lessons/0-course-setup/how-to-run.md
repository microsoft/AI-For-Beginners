# איך להריץ את הקוד

תוכנית הלימודים הזאת כוללת דוגמאות רבות להרצה ותרגילים מעשיים שתרצו להריץ. כדי לעשות זאת, עליכם להיות מסוגלים להריץ קוד Python במחברות Jupyter המסופקות כחלק מתוכנית הלימודים. יש כמה אפשרויות להרצת הקוד:

## הרצה מקומית במחשב

כדי להריץ את הקוד באופן מקומי במחשב, יש להתקין את Python. אחת ההמלצות היא להתקין את **[miniconda](https://conda.io/en/latest/miniconda.html)** — התקנה קלת משקל יחסית שתומכת ב `conda` מנהל חבילות עבור סביבות וירטואליות של Python שונות **סביבות וירטואליות**.

לאחר התקנת miniconda, שכפלו את המאגר וצרו סביבה וירטואלית לשימוש בקורס הזה:

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

הקורס משתמש ב-TensorFlow 2.21 עם NumPy 1.26, SciPy 1.13 ו-pandas 2.2.2. הקובץ `environment.yml` מציין את Python 3.12, וסביבת Binder משתמשת בגרסה 3.11. אם אתם יוצרים סביבה משלכם, השתמשו ב-Python 3.11 או 3.12 כדי שניתן יהיה להתקין יחד את כל החבילות שגרסאותיהן מקובעות.

חלק מהשיעורים נכתבו עבור גרסאות אחרות של TensorFlow או PyTorch, ובכמה מהם מצוין הדבר בקובץ README או במחברת. קראו הערות כאלה לפני התקנת חבילות נוספות. אם שיעור דורש גרסאות אחרות, צרו עבורו סביבה נפרדת במקום לשדרג חבילות ב `ai4beg`.

> **הערה למשתמשי Windows**: אם יצירת הסביבה נכשלת במהלך ההתקנה של `gdk-pixbuf` עם `UnicodeDecodeError` שמציין את `gbk` codec, הפעילו את מצב UTF-8 של Python במסוף ונסו שוב. השתמשו בתחביר המתאים למסוף שבו אתם משתמשים:
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **שורת הפקודה (`cmd.exe`) או Anaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Bash, כולל Git Bash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> אם הניסיון שנכשל השאיר את סביבת `ai4beg` מאחור, בטלו את הפעלתה והסירו אותה לפני שתנסו שוב. השתמשו קודם ב- `conda deactivate` כאשר סביבה פעילה:
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### שימוש ב-Visual Studio Code עם התוסף Python

פתחו את תוכנית הלימודים ב- [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) עם התוסף [Python](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) ו- [Jupyter](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

פתחו מחברת והשתמשו באפשרות **בחירת ליבה** בפינה הימנית העליונה שלה כדי לבחור את
שלכם `ai4beg` סביבה. ליבה היא תהליך Python שמריץ את תאי המחברת
; בחירה בליבה הנכונה מאפשרת להשתמש בחבילות שהתקנתם.
עיינו ב [מדריך המחברות של VS Code](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) אם הסביבה אינה מופיעה.

> **הערה**: אם VS Code מציע לכם לפתוח מחדש את המאגר במכולה, דחו את ההצעה כדי להשתמש בהתקנת Python המקומית. 

### שימוש ב-Jupyter בדפדפן

אפשר גם להשתמש ב-Jupyter Notebook או ב-JupyterLab בדפדפן במחשב שלכם.
שניהם מספקים סביבה אינטראקטיבית לעריכה ולהרצה של תאי מחברת.

כדי להפעיל את Jupyter באופן מקומי, הפעילו את הסביבה שלכם באמצעות `conda activate ai4beg`, עברו לתיקיית הקורס והריצו:

```bash
jupyter notebook
```
או
```bash
jupyter lab
```
לאחר מכן תוכלו לנווט לכל אחד מקובצי ה- `.ipynb` , לפתוח אותם ולהתחיל לעבוד.

בעת בדיקת דוגמה, הריצו את התאים מלמעלה למטה בליבה חדשה. פלטים ישנים אינם מראים אם הקוד הנוכחי פועל. בדקו את הקוד לפני הרצתו, ואל תפתחו מחברות או מודלים שהורדו ממקורות שאינכם סומכים עליהם.

> **למי שתורמים לפרויקט**: כדי לבדוק מחברות ולתעד את התוצאות, עיינו ב [מדריך להרצת מחברות](../../etc/notebook-tests/README.md).

### הרצה במכולה

חלופה אחת להתקנת Python היא להריץ את הקוד במכולה. מכיוון שהמאגר שלנו כולל תיקיית `.devcontainer` מיוחדת שמכילה הוראות לבניית מכולה עבור המאגר הזה, VS Code מציע לפתוח את הקוד מחדש במכולה. הדבר דורש התקנת Docker, וגם מורכב יותר, ולכן אנחנו ממליצים עליו למשתמשים מנוסים יותר.

## הרצה בענן

אם אינכם רוצים להתקין את Python באופן מקומי ויש לכם גישה למשאבי ענן, חלופה טובה היא להריץ את הקוד בענן. יש כמה דרכים לעשות זאת:

* שימוש ב- **[GitHub Codespaces](https://github.com/features/codespaces)**, שהיא סביבה וירטואלית שנוצרת עבורכם ב-GitHub ונגישה דרך ממשק דפדפן של VS Code. אם יש לכם גישה ל-Codespaces, תוכלו פשוט ללחוץ על הלחצן **Code** במאגר, להפעיל codespace ולהתחיל לעבוד בתוך זמן קצר.
* שימוש ב- **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) מציע משאבי מחשוב חינמיים בענן, כדי שאנשים כמוכם יוכלו לנסות קוד ב-GitHub. בעמוד הראשי יש לחצן לפתיחת המאגר ב-Binder — הוא אמור להעביר אתכם במהירות לאתר Binder, שיבנה מכולה ברקע ויפעיל עבורכם ממשק Jupyter באינטרנט ללא מאמץ.

> **הערה**: Binder חוסם גישה לחלק ממשאבי האינטרנט, ולכן ייתכן שמחברות שמורידות מודלים או מערכי נתונים לא יפעלו שם. במקום לנסות לעקוף את ההגבלות, השתמשו בסביבה מקומית תואמת או בשירות ענן שיש לכם גישה אליו. גם משאבי המחשוב של Binder מוגבלים, ולכן האימון עשוי להיות איטי בשיעורים מתקדמים.

## הרצה בענן עם GPU

חלק מהשיעורים המתקדמים בתוכנית הלימודים יפיקו תועלת רבה מתמיכה ב-GPU. אימון מודלים, למשל, עלול להיות איטי מאוד בלעדיה. יש כמה אפשרויות, במיוחד אם יש לכם גישה לענן דרך [Azure לתלמידים](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste), או דרך המוסד שלכם:

* צרו [מכונה וירטואלית למדעי הנתונים](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) והתחברו אליה באמצעות Jupyter. לאחר מכן תוכלו לשכפל את המאגר ישירות למכונה ולהתחיל ללמוד. למכונות וירטואליות מסדרת NC יש תמיכה ב-GPU.

> **הערה**: חלק מהמינויים, כולל Azure לתלמידים, אינם כוללים תמיכה ב-GPU כברירת מחדל. ייתכן שתצטרכו לבקש ליבות GPU נוספות באמצעות פנייה לתמיכה הטכנית.

* צרו [סביבת עבודה של Azure Machine Learning](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) ולאחר מכן השתמשו בתכונת המחברות שבה. [הסרטון הזה](https://azure-for-academics.github.io/quickstart/azureml-papers/) מראה כיצד לשכפל מאגר למחברת של Azure ML ולהתחיל להשתמש בה.

אפשר גם להשתמש ב-Google Colab, שמספק תמיכה מסוימת בחינם ב-GPU, ולהעלות אליו מחברות Jupyter כדי להריץ אותן אחת-אחת.

**לפני שמסתמכים על GPU**

* זמינות GPU תלויה בחומרה, במכסות השירות ובמינוי שלכם. בדקו את המחירים, והפסיקו את השימוש במשאבי מחשוב בענן כשתסיימו.
* TensorFlow 2.11 ואילך אינו יכול להשתמש ב-GPU של CUDA ב-Windows מקורי. השתמשו ב-WSL2 או ב-Linux, או הריצו על CPU.
* עיינו ב [מדריך ההתקנה של TensorFlow](https://www.tensorflow.org/install/pip) או ב [כלי לבחירת התקנת PyTorch](https://pytorch.org/get-started/locally/) עבור הפלטפורמה שלכם. אל תערבבו בין גרסאות של חבילות CUDA.

## אופציונלי: תוספות למודלי שפה

המיקום שבו Jupyter פועל והמיקום שבו פועל מודל שפה הם שתי בחירות נפרדות. תוכלו ללמוד את תוכנית הלימודים הבסיסית במחשב שלכם, ללא חשבון Azure, מינוי או מפתח API של מודל. אם תרצו לנסות מודל שפה לצד השיעורים, יש שתי תוספות אופציונליות: [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) מריץ מודל במחשב שלכם, ו- [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) משתמש בפריסת מודל במינוי Azure שלכם, שעשויה להיות כרוכה בתשלום.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->