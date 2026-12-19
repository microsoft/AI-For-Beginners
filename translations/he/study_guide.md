# מדריך לימוד

המדריך הזה עוזר לכם לתכנן את הלמידה בקורס AI for Beginners. הוא מציג מאיפה להתחיל, מה לעשות בכל שיעור, כמה זמן להקצות ואיך לדעת שאתם מוכנים לשלב הבא. הוא אינו מחליף את השיעורים. עמודי השיעורים והמחברות הם תמיד מקור המידע הקובע.

בדיקת קישורים: הקישורים במדריך הזה נבדקו ב-11 בדצמבר 2026.

עמודים קשורים: [README של הקורס](./README.md), [מדריך לפתרון בעיות](./troubleshoot.md)וגם [מדריך ההתקנה](./lessons/0-course-setup/setup.md).

## תוכן העניינים

- [בחרו את המסלול שלכם](#choose-your-path)
- [לפני שמתחילים](#before-you-begin)
- [מסלול הלמידה](#learning-path)
- [עצות ללמידה](#study-tips)
- [המשיכו ללמוד](#keep-learning)
- [בעיות נפוצות](#common-problems)

## בחרו את המסלול שלכם

בחרו את השורה שהכי מתאימה לכם. אפשר לשנות מסלול בכל עת.

| אם אתם... | התחילו כאן | ואז |
| -- | -- | -- |
| חדשים בתחום ה-AI | [שיעור 1](./lessons/1-Intro/README.md), ואז המשיכו לפי [מסלול הלמידה](#learning-path) לפי הסדר | עשו שיעור אחד בכל פעם. השלימו את החידונים ומחברת אחת לכל שיעור. |
| קצרים בזמן | מסלול [מזורז](#fast-track) בהמשך | חזרו בהמשך לשיעורים שדילגתם עליהם. |
| כבר שולטים בלמידת מכונה | [כבר מכירים למידת מכונה?](#already-know-ml) בהמשך | עברו ברפרוף על השיעורים שאתם מכירים. עצרו כדי לעבוד במחברות שחדשות לכם. |
| בלי GPU או חשבון ענן | [בלי GPU ובלי חשבון ענן](#no-gpu-no-cloud-account) בהמשך | התחילו באופן מקומי. אין צורך בחשבון כדי להתחיל. |
| בחירה בין TensorFlow ל-PyTorch | [TensorFlow או PyTorch?](#tensorflow-or-pytorch) בהמשך | בחרו באחד והמשיכו איתו. |
| סקרנים לגבי מודלי שפה מתארחים | [מודלים מקומיים או מתארחים](#local-or-hosted-ai-models) בהמשך | השלימו קודם את שיעורי הליבה. מודלים מתארחים הם בגדר רשות. |

### חדשים בתחום ה-AI

1. קראו את הסעיף [לפני שמתחילים](#before-you-begin) במדריך הזה.
2. חימום אופציונלי: [הדוגמאות למתחילים](./examples/README.md) הן תוכניות קצרות ועצמאיות. בדקו בעמוד הזה איזו גרסת Python נדרשת. למחברות הקורס נדרשת Python 3.11 או 3.12.
3. המשיכו לפי [מסלול הלמידה](#learning-path) משיעור 1. הקורס מתוכנן ל-12 שבועות, עם כשני שיעורים בשבוע, אבל אפשר להתקדם לאט יותר.

### מסלול מזורז

הרצף הזה שומר על חוט מקשר לאורך הקורס: יסודות של רשתות עצביות, ראייה ממוחשבת, טקסט, מודלי שפה ואתיקה. הוא מדלג על השיעור הסימבולי, השיעור על בניית מסגרת משלכם ושיעורי הראייה הממוחשבת המאוחרים יותר.

| סדר | שיעור | למה הוא במסלול המזורז |
| -- | -- | -- |
| 1 | [שיעור 1: מבוא להיסטוריה של ה-AI](./lessons/1-Intro/README.md) | מקנה את אוצר המילים הדרוש לכל השאר. |
| 2 | [שיעור 3: פרספטרון](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | המודל הראשון שלכם שאפשר לאמן. |
| 3 | [שיעור 5: מבוא למסגרות עבודה ולהתאמת יתר](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | מציג את מסגרת העבודה שבחרתם ואת התאמת היתר. |
| 4 | [שיעור 7: רשתות עצביות קונבולוציוניות](./lessons/4-ComputerVision/07-ConvNets/README.md) | הרעיון המרכזי שמאחורי מודלי תמונה מודרניים. |
| 5 | [שיעור 8: רשתות מאומנות מראש ולמידת העברה](./lessons/4-ComputerVision/08-TransferLearning/README.md) | שימוש חוזר במודלים קיימים הוא נקודת המוצא של רוב הפרויקטים. |
| 6 | [שיעור 13: ייצוג טקסט](./lessons/5-NLP/13-TextRep/README.md) | איך טקסט הופך למספרים. |
| 7 | [שיעור 14: הטמעות](./lessons/5-NLP/14-Embeddings/README.md) | מילים כווקטורים. |
| 8 | [שיעור 16: רשתות עצביות חוזרות](./lessons/5-NLP/16-RNN/README.md) | מודלים לרצפים. |
| 9 | [שיעור 18: טרנספורמרים](./lessons/5-NLP/18-Transformers/README.md) | הארכיטקטורה שמאחורי מודלי השפה העכשוויים. |
| 10 | [שיעור 20: מודלי שפה גדולים מאומנים מראש](./lessons/5-NLP/20-LangModels/README.md) | שימוש במודל שפה שאומן מראש. |
| 11 | [שיעור 24: אתיקה של AI ובינה מלאכותית אחראית](./lessons/7-Ethics/README.md) | אל תדלגו על השיעור הזה. |

הערכת זמן לרצף כולו: כ-12 עד 21 שעות, ללא מעבדות. ההסבר להערכות מופיע בסעיף [לפני שמתחילים](#before-you-begin).

### כבר מכירים למידת מכונה?

אפשר להצטרף לקורס באמצע. השיעורים מבוססים על הרעיונות שבחלק III (רשתות עצביות), לכן עברו תחילה ברפרוף על שיעורים 3 עד 5. בשיעור 5 מוצגות המחברות של מסגרות העבודה, כך שתוכלו להכיר במהירות את סגנון העבודה של הקורס עם TensorFlow או PyTorch.

| המטרה שלכם | התחילו ב- | הערות |
| -- | -- | -- |
| ראייה ממוחשבת | [שיעור 7: רשתות עצביות קונבולוציוניות](./lessons/4-ComputerVision/07-ConvNets/README.md) | שיעור 6 עוסק בעיבוד תמונה באמצעות OpenCV. עשו אותו אם עדיין לא השתמשתם ב-OpenCV. |
| עיבוד שפה טבעית | [שיעור 13: ייצוג טקסט](./lessons/5-NLP/13-TextRep/README.md) | קראו תחילה את [README של מקטע ה-NLP](./lessons/5-NLP/README.md) הוא מפרט הסתייגויות הנוגעות לספריות. |
| מודלי שפה | [שיעור 18: טרנספורמרים](./lessons/5-NLP/18-Transformers/README.md), ואז [שיעור 20](./lessons/5-NLP/20-LangModels/README.md) | שיעורים 14 ו-16 מספקים רקע מועיל. |
| למידת חיזוק, אלגוריתמים גנטיים או סוכנים | [חלק VI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | השיעורים האלה עצמאיים במידה רבה מהשיעורים האחרים. |

### בלי GPU ובלי חשבון ענן

אפשר ללמוד את כל הקורס במחשב שלכם. בעמוד [איך להריץ את הקוד](./lessons/0-course-setup/how-to-run.md) מצוין שאפשר ללמוד ללא חשבון Azure, מנוי או מפתח API של מודל.

- התחילו בשיעורים הראשונים. הם משתמשים בדוגמאות קטנות.
- בשיעורים המאוחרים יותר בראייה ממוחשבת וב-NLP מאמנים מודלים גדולים יותר. בטקסט של השיעור מצוין שחלק מהמשימות "אינן ניתנות לפתרון בקלות באמצעות CPU" (בשיעור 8), ו-README של מקטע ה-NLP ממליץ על GPU למודלים גדולים. אם האימון איטי, השתמשו באפשרות קטנה יותר (ראו [עצות ללמידה](#study-tips)) או קראו את הפלט השמור במחברת במקום להריץ אותה מחדש.
- ב-Windows מקורי, TensorFlow 2.11 ואילך אינו תומך ב-GPU עם CUDA. בעמוד ההוראות להרצת הקוד מומלץ להשתמש ב-WSL2, ב-Linux או ב-CPU.
- Binder חוסם גישה מסוימת לאינטרנט, ולכן מחברות שמורידות מערכי נתונים או מודלים עלולות להיכשל שם.
- יש אפשרויות GPU בחינם, כגון Google Colab, אבל אין צורך בהן כדי להתחיל.

### TensorFlow או PyTorch?

ברוב השיעורים יש גרסאות של המחברת לשתי המסגרות. בשיעור 5 נאמר שאפשר לבחור את מסגרת העבודה המועדפת עליכם ולעבור רק על המחברות המתאימות לה. עם זאת, קראו לפחות גרסה אחת במלואה, כי גם המחברות כוללות חומר תיאורטי.

| שיעור | מה קיים |
| -- | -- |
| 2, 3, 4, 6, 21 | אין הפרדה בין PyTorch ל-TensorFlow. המחברות האלה אינן מייבאות אף אחת מהמסגרות. |
| 5 | PyTorch, TensorFlow עם Keras (ברמה נמוכה), ו-Keras (ברמה גבוהה). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | מחברת PyTorch ומחברת TensorFlow. |
| 8 | למידת העברה ב-PyTorch וב-TensorFlow. מחברת "Adversarial Cat" זמינה ב-TensorFlow בלבד. |
| 11 | שתי מחברות שמלמדות דברים שונים. מחברת TensorFlow עוסקת בגישה נאיבית המבוססת על אריחים וברגרסיית תיבות תוחמות ב-Keras. מחברת PyTorch בונה IoU, דיכוי לא-מרבי ו-Average Precision ומריצה גלאי שאומן מראש. קראו את שתיהן. |
| 19 | TensorFlow בלבד. |
| 20 | PyTorch בלבד. |
| 23, 24 | ללא מסגרת עבודה. שיעור 23 משתמש ב-NetLogo. שיעור 24 הוא לקריאה. |

בדקו את עמוד השיעור לפני התקנת דבר כלשהו. לדוגמה, לשיעורי ה-NLP יש קובץ דרישות אחד למחברות PyTorch ואחר למחברות TensorFlow, ומחברת זיהוי הישויות בשם TensorFlow דורשת מערך נתונים שיש להוריד תחילה מ-Kaggle.

### מודלי AI מקומיים או מתארחים

הדבר תואם לסעיף "בחרו את המסלול שלכם" ב- [README של הקורס](./README.md).

| | מסלול מקומי (התחילו כאן) | מסלול מתארח (אופציונלי) |
| -- | -- | -- |
| היכן המודל פועל | במחשב שלכם | בפרויקט Microsoft Foundry משלכם |
| מה נדרש | אין צורך בחשבון Azure, במנוי או במפתח API | מנוי Azure וכניסה באמצעות Microsoft Entra ID |
| עלות | החומרה שלכם | השימוש עשוי לעלות כסף |
| מי מנהל את המודל | אתם | השירות. הוא מוציא מודלים משימוש לפי לוח זמנים שפורסם. |

שיעורי הליבה אינם דורשים שימוש במסלול המתארח. המחברת לדוגמה בשיעור 20 מריצה מודל באופן מקומי. השיעורים על מודלים מתארחים הם אופציונליים: [מעבדת מודל התמונות MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) דורשת חשבון Azure, כרוכה בתשלום לכל תמונה ולא נבדקה מול שירות פעיל. אם תנסו מודל מתארח, בדקו תחילה את [לוח הזמנים להוצאה משימוש](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) ועיינו בשיעור כדי לראות מהו המודל העדכני.

## לפני שמתחילים

### מה צריך לדעת

- **יסודות Python.** עליכם לדעת לקרוא סקריפטים קצרים: משתנים, לולאות, פונקציות ורשימות. אין צורך להיות מומחים.
- **מתמטיקה ברמת בית ספר.** ממוצעים, הסתברות פשוטה והרעיון של גרף מספיקים כדי להתחיל. השיעורים מסבירים את השאר תוך כדי, כולל ירידת מפל.
- **סקרנות.** תשנו קוד ותראו מה קורה.

הקורס אינו מלמד מתמטיקה מתקדמת. ה-README מפנה לספר לימוד בנושא.

### הכינו את המחשב שלכם

1. קראו את [תחילת העבודה עם תוכנית הלימודים הזו](./lessons/0-course-setup/setup.md).
2. פעלו לפי ההוראות ב- [איך להריץ את הקוד](./lessons/0-course-setup/how-to-run.md). המסלול המקומי משתמש ב-miniconda ובסביבה בשם `ai4beg`.
3. השתמשו ב-Python 3.11 או 3.12. ב- [מדריך לפתרון בעיות](./troubleshoot.md) מצוין שהגרסאות המקובעות של Keras, TensorFlow ו-Gensim אינן מותקנות בגרסאות Python ישנות או חדשות יותר.
4. השאירו תלויות שאינן תואמות זו לזו בסביבות נפרדות, כפי שמומלץ בעמוד ההוראות להרצת הקוד.

אם אתם מעדיפים עדיין לא להתקין דבר, תוכלו לקרוא את השיעורים ב-GitHub ולעיין בפלט השמור במחברות.

### פירוש הרמות במדריך הזה

השיעורים אינם מסומנים לפי רמות. המדריך הזה משתמש בשלוש תוויות ככלי עזר לתכנון:

| תווית | משמעות |
| -- | -- |
| מתחילים | בעיקר קריאה ושינויים קטנים בקוד. הרצה מהירה במחשב נייד. |
| בינוני | מאמנים מודל או עובדים עם מערך נתונים גדול יותר. צפו להמתנה. |
| מתקדם | ספריות נוספות, הורדות גדולות או GPU עשויים לעזור מאוד. |

### על הערכות הזמן

כל הזמנים במדריך הזה הם הערכות לצורכי תכנון, ולא הבטחות. אלה טווחים המבוססים על היקף הקריאה ומספר המחברות בכל שיעור. ההערכות מניחות:

- קריאת עמוד שיעור וביצוע החידונים: 20 עד 40 דקות.
- עבודה במחברת אחת: 45 עד 90 דקות.
- מעבדות: הוסיפו שעה עד 3 שעות.

ההערכות אינן כוללות התקנה, הורדת מערכי נתונים ומודלים או הרצות אימון ממושכות. משך הזמן שלכם תלוי בחומרה.

### חידונים

בכל שיעור יש חידון לפני ההרצאה וחידון אחריה. מטרתם אינה לתת ציון חשוב. החידון הראשון מכין אתכם לנושא, והשני עוזר לזכור אותו. כל החידונים נמצאים ב- [אפליקציית החידונים המקוונת](https://ff-quizzes.netlify.app/), ולכל שיעור יש קישור משלו. אפשר גם להריץ את אפליקציית החידונים באופן מקומי מתוך התיקייה `etc/quiz-app` , כפי שמוסבר ב- [README של הקורס](./README.md#quizzes) .

### מה עלול לעלות כסף

- אפשר ללמוד את קורס הליבה במחשב שלכם בלי שירות בתשלום.
- מסלולים המשתמשים במודלים מתארחים הם אופציונליים ועשויים לחייב את חשבון Azure שלכם. מעבדת התמונות MAI כרוכה בתשלום לכל תמונה.
- מכונות GPU בענן (למשל, מכונות וירטואליות של Azure) עלולות גם הן לחייב אתכם. בדקו את המחירים וכבו את המכונה כשתסיימו.

## מסלול הלמידה

המסלול עוקב אחר חלקי הקורס. בכל טבלה, העמודה "עשו זאת" מפרטת את הפעילויות שבתיקיית השיעור. אפשר לדלג על פריטים שמסומנים כ- **אופציונלי** או כ- **הרחבה** .

בכל שיעור, שגרת העבודה שב- [שלבים ללמידה עצמית](./lessons/0-course-setup/setup.md) יעילה:

1. בצעו את בוחן הקדם של השיעור.
2. קראו את דף השיעור.
3. הריצו מחברת ונסו את האתגר שבה.
4. בצעו את בוחן הסיכום של השיעור.
5. בצעו את המעבדה או המטלה, אם יש כזו.

### שלב 1: יסודות (שיעורים 1 ו־2)

**מטרה:** להבין מהי בינה מלאכותית, כיצד היא התפתחה וכיצד בינה מלאכותית סימבולית מייצגת ידע.

**דרישות מקדימות:** אין צורך בהתקנה כדי לקרוא את שיעור 1. בשיעור 2 יש מחברות, לכן השלימו את [ההתקנה](#set-up-your-computer) תחילה.

| סדר | שיעור | מה לעשות | מסגרות עבודה | זמן משוער |
| -- | -- | -- | -- | -- |
| 1 | [מבוא להיסטוריה של הבינה המלאכותית](./lessons/1-Intro/README.md) | בחנים, קריאה, אתגר. מטלה (רשות): [Game Jam](./lessons/1-Intro/assignment.md), מאמר קצר. | ללא | 20 עד 40 דקות, ועוד כשעה למאמר |
| 2 | [ייצוג ידע ומערכות מומחה](./lessons/2-Symbolic/README.md) | בחנים, קריאה. מחברות: [בעלי חיים](./lessons/2-Symbolic/Animals.ipynb) (מערכת מומחה), [אונטולוגיית משפחה](./lessons/2-Symbolic/FamilyOntology.ipynb), [גרף מושגים](./lessons/2-Symbolic/MSConceptGraph.ipynb). מטלה (רשות): [בניית אונטולוגיה](./lessons/2-Symbolic/assignment.md). | ללא | שעתיים עד 4 שעות לכל שלוש המחברות |

**נקודת ביקורת.** אפשר להמשיך כשאתם מסוגלים:

- להסביר את ההבדל בין בינה מלאכותית חלשה לחזקה ולתאר את מבחן טיורינג.
- להבחין בין הגישה מלמעלה למטה לגישה מלמטה למעלה בבינה מלאכותית.
- להסביר את ההבדל בין הסקה קדימה להסקה לאחור במערכת מומחה.
- לתאר מהי אונטולוגיה ולתת דוגמה קטנה.

### שלב 2: רשתות נוירונים (שיעורים 3 עד 5)

**מטרה:** לבנות רשת נוירונים ביד, ואז לראות כיצד מסגרות עבודה מקלות על כך. ללמוד לזהות התאמת יתר.

**דרישות מקדימות:** Python ו־Jupyter פועלים במחשב שלכם. בחרו עכשיו בין TensorFlow ל־PyTorch.

| סדר | שיעור | מה לעשות | מסגרות עבודה | זמן משוער |
| -- | -- | -- | -- | -- |
| 3 | [פרספטרון](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | בחנים, קריאה, [מחברת הפרספטרון](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb). מעבדה: [סיווג רב־מחלקתי](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | מחברת אחת | שעה עד שעתיים, ועוד שעה עד 3 שעות למעבדה |
| 4 | [פרספטרון רב־שכבתי ויצירת מסגרת עבודה משלנו](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | בחנים, קריאה, [מחברת OwnFramework](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb). מעבדה: [MNIST עם מסגרת העבודה שלכם](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | מחברת אחת | שעה עד שעתיים, ועוד שעה עד 3 שעות למעבדה |
| 5 | [מבוא למסגרות עבודה ולהתאמת יתר](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | בחנים, קריאה. אחת מבין: [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [TensorFlow עם Keras](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb), או [Keras (ברמה גבוהה)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb). מעבדה: [סיווג עם PyTorch או TensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch, TensorFlow, Keras | שעה וחצי עד 3 שעות, ועוד שעה עד 3 שעות למעבדה |

ה [סקירת השלב](./lessons/3-NeuralNetworks/README.md) מציגה את מודל הנוירון. אם תרצו להתקדם במהירות, שיעור 5 מציין שאפשר לדלג על המחברות ברמה נמוכה ולעבור ישירות למחברת ברמה גבוהה.

**נקודת ביקורת.** אפשר להמשיך כשאתם מסוגלים:

- לתאר נוירון מלאכותי באמצעות קלטים, משקולות ופונקציית הפעלה.
- להסביר במילים שלכם מה עושות ירידת מפל ושגיאה לאחור.
- לאמן מודל על ספרות MNIST ולדווח על הדיוק שלו.
- לומר כיצד אפשר לזהות התאמת יתר ולציין דרך אחת להפחית אותה.

### שלב 3: ראייה ממוחשבת (שיעורים 6 עד 12, בתוספת חומרי העשרה)

**מטרה:** לעבוד עם תמונות: לעבד אותן, לסווג אותן, ליצור אותן, למצוא בהן אובייקטים ולתייג בהן פיקסלים.

**דרישות מקדימות:** נוחות עם נקודת הביקורת של שלב 2. כמה מהמחברות כאן מורידות מערכי נתונים או מודלים שאומנו מראש.

| סדר | שיעור | מה לעשות | מסגרות עבודה | זמן משוער |
| -- | -- | -- | -- | -- |
| 6 | [מבוא לראייה ממוחשבת. OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [מחברת OpenCV](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb). מעבדה: [זיהוי תנועה באמצעות זרימה אופטית](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | שעה עד שעתיים, ועוד שעה עד 3 שעות למעבדה |
| 7 | [רשתות נוירונים קונבולוציוניות](./lessons/4-ComputerVision/07-ConvNets/README.md) | מחברת אחת: [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) או [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb). קריאה: [ארכיטקטורות CNN](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md). מעבדה: [פנים של חיות מחמד](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch, TensorFlow | שעה עד שעתיים, ועוד שעה עד 3 שעות למעבדה |
| 8 | [רשתות שאומנו מראש ולמידת העברה](./lessons/4-ComputerVision/08-TransferLearning/README.md) | מחברת אחת: [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) או [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb). קריאה: [טריקים לאימון](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md). תוספת: [חתול עוין](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow). מעבדה: [חיות מחמד מאוקספורד](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch, TensorFlow | שעה וחצי עד 3 שעות, ועוד שעה עד 3 שעות למעבדה |
| 9 | [מקודדים אוטומטיים ו־VAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | מחברת אחת: [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) או [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb). המטלה היא המשימה שבסוף מחברת TensorFlow. | PyTorch, TensorFlow | שעה עד שעתיים |
| 10 | [רשתות יריבות גנרטיביות והעברת סגנון](./lessons/4-ComputerVision/10-GANs/README.md) | מחברת אחת: [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) או [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb). רשות: [העברת סגנון](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch, TensorFlow | שעה וחצי עד 3 שעות |
| 11 | [זיהוי אובייקטים](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | שתי המחברות מלמדות דברים שונים: [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) ו־ [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb). מעבדה: [זיהוי ראשים](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch, TensorFlow | שעה עד שעתיים לכל מחברת, ועוד שעה עד 3 שעות למעבדה |
| 12 | [סגמנטציה סמנטית. U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | מחברת אחת: [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) או [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb). מעבדה: [סגמנטציה של גוף](./lessons/4-ComputerVision/12-Segmentation/lab/README.md), שמצריכה הורדה ידנית של מערך נתונים מ־Kaggle. | PyTorch, TensorFlow | שעה עד שעתיים, ועוד שעה עד 3 שעות למעבדה |
| רשות | [יצירת תמונות ועריכתן באמצעות מודל תמונות של MAI](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [מחברת MAI](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb). מתארח, מצריך חשבון Azure, כרוך בתשלום לכל תמונה ואינו מאומת בזמן אמת. ראו בשיעור את המודל העדכני. | מודל מתארח | שעה עד שעתיים, בתוספת הגדרת Azure |
| העשרה | [רשתות רב־מודאליות, CLIP ו־VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [מחברת CLIP](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | עיינו בשיעור | שעה עד שעתיים |

הערות לשלב הזה:

- שיעור 15 מציע גם [לאמן את Word2Vec ואת FastText באמצעות Gensim](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb). הוא מאמן את וקטורי המילים שלכם ומשווה ביניהם במסווג חדשות. השתמשו בקובצי [הדרישות הנפרדים](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) עם Python 3.11 או 3.12.
- ה [README של שיעור 9](./lessons/4-ComputerVision/09-Autoencoders/README.md) מציין שמקטע ה־VAE במחברת TensorFlow משתמש בממשקי API מדור קודם ש־Keras 3 אינו תומך בהם, ומפנה במקום זאת לדוגמה של Keras.
- ה [README של שיעור 11](./lessons/4-ComputerVision/11-ObjectDetection/README.md) מסמן את המאמרים על YOLO כמידע היסטורי. קראו אותם כדי ללמוד את הרעיונות.
- מעבדת MAI יוצרת תמונות ועורכת אותן. היא אינה מסווגת או מזהה, ולכן אינה מחליפה את שיעורים 7 עד 12.

**נקודת ביקורת.** אפשר להמשיך כשאתם מסוגלים:

- לטעון תמונה באמצעות OpenCV ולהחיל עליה מסנן או פעולה פשוטים.
- להסביר מה עושים המסננים של רשת קונבולוציונית ומהי ארכיטקטורת פירמידה.
- לתאר למידת העברה ולהשתמש ברשת שאומנה מראש כמחלץ מאפיינים.
- להסביר כיצד גנרטור ומבדיל מתאמנים זה מול זה.
- להגדיר IoU ודיכוי לא־מרבי, ולומר מה מוסיפה הסגמנטציה לזיהוי.

### שלב 4: עיבוד שפה טבעית (שיעורים 13 עד 20)

**מטרה:** להמיר טקסט למספרים, ללמוד הטמעות מילים, ואז להתקדם מרשתות חוזרות לשנאים ולמודלים של שפה.

**דרישות מקדימות:** קראו את [קובץ ה־README של שלב NLP](./lessons/5-NLP/README.md) לפני התקנת דבר כלשהו. הוא מסביר הסתייגויות הנוגעות לספריות וטיפים לזיכרון GPU. לפי הכתוב בו, קובצי הדרישות של השיעורים היסטוריים ואין להתקין אותם כפי שהם.

| סדר | שיעור | מה לעשות | מסגרות עבודה | זמן משוער |
| -- | -- | -- | -- | -- |
| 13 | [ייצוג טקסט. BoW ו־TF-IDF](./lessons/5-NLP/13-TextRep/README.md) | מחברת אחת: [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) או [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb). מטלה: [מחברות](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch, TensorFlow | שעה עד שעתיים |
| 14 | [הטמעות. Word2Vec ו־GloVe](./lessons/5-NLP/14-Embeddings/README.md) | מחברת אחת: [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) או [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb). מטלה: [מחברות](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch, TensorFlow | שעה עד שעתיים |
| 15 | [מודל שפה](./lessons/5-NLP/15-LanguageModeling/README.md) | מחברת CBoW אחת: [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) או [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb). מעבדה: [אימון מודל skip-gram](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch, TensorFlow | שעה עד שעתיים, ועוד שעה עד 3 שעות למעבדה |
| 16 | [רשתות נוירונים חוזרות](./lessons/5-NLP/16-RNN/README.md) | מחברת אחת: [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) או [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb). מטלה: [מחברות](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch, TensorFlow | שעה עד שעתיים |
| 17 | [רשתות חוזרות גנרטיביות](./lessons/5-NLP/17-GenerativeNetworks/README.md) | מחברת אחת: [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) או [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb). מעבדה: [יצירת טקסט ברמת מילה](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch, TensorFlow | שעה עד שעתיים, ועוד שעה עד 3 שעות למעבדה |
| 18 | [שנאים ו־BERT](./lessons/5-NLP/18-Transformers/README.md) | מחברת אחת: [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) או [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb). מטלה: [עיינו בשיעור](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch, TensorFlow | שעה עד שעתיים |
| 19 | [זיהוי ישויות בעלות שם](./lessons/5-NLP/19-NER/README.md) | [מחברת NER](./lessons/5-NLP/19-NER/NER-TF.ipynb). מעבדה: [ישויות רפואיות](./lessons/5-NLP/19-NER/lab/README.md), שמצריכות מערך נתונים שתורידו לאחר הרשמה. | TensorFlow בלבד | שעה עד שעתיים, ועוד שעה עד 3 שעות למעבדה |
| 20 | [מודלי שפה גדולים שאומנו מראש](./lessons/5-NLP/20-LangModels/README.md) | [מחברת GPT](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb). היא מריצה מודל מקומי. האפשרות המתארחת שבשיעור היא רשות. | PyTorch בלבד | שעה עד שעתיים |

הערות לשלב הזה:

- שיעור 20 מציג כמה מודלים כחלק מההיסטוריה. הם מדגימים כיצד התחום התפתח. למודל מתארח עדכני, עיינו בשיעור ובלוח הזמנים לסיום התמיכה שאליו הוא מפנה.
- קובץ ה-README של פרק ה-NLP ממליץ להשתמש ב-GPU עבור מודלים גדולים, ומציע עצות להתמודדות עם בעיות בזיכרון ה-GPU.

**נקודת בדיקה.** אפשר להמשיך כשאתם מסוגלים:

- להפוך משפט לווקטור של שקית מילים או TF-IDF, ולהסביר מדוע TF-IDF מפחית את המשקל של מילים נפוצות.
- להסביר מהי הטמעת מילים ולהשתמש בהטמעות שאומנו מראש.
- לתאר כיצד תא חוזר ו-LSTM זוכרים מילים קודמות.
- להסביר באופן כללי מהי תשומת לב עצמית ולציין במה BERT שונה מרשת חוזרת.
- להסביר מה מודדת פרפלכסיטי, ומה ההבדל בין מודל מקומי למודל מתארח.

### שלב 5: טכניקות נוספות (שיעורים 21 עד 23)

**מטרה:** להכיר גישות שמחוץ לזרם המרכזי של רשתות עצביות: אבולוציה, למידה מבוססת תגמול וקבוצות של סוכנים.

**ידע מקדים:** שיעורים 21 ו-23 דורשים מעט ידע מהשלבים הקודמים. שיעור 22 מבוסס על שיעורי הרשתות העצביות.

| סדר | שיעור | מה עושים | מסגרות עבודה | זמן משוער |
| -- | -- | -- | -- | -- |
| 21 | [אלגוריתמים גנטיים](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [מחברת בנושא גנטיקה](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb). מטלה: [משוואה דיופנטית](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | מחברת אחת | שעה עד שעתיים |
| 22 | [למידת חיזוק עמוקה](./lessons/6-Other/22-DeepRL/README.md) | מחברת CartPole אחת: [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) או [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb). מעבדה: [אימון Mountain Car](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch, TensorFlow | שעה וחצי עד 3 שעות, מעבדה נוספת: שעה עד 3 שעות |
| 23 | [מערכות מרובות סוכנים](./lessons/6-Other/23-MultiagentSystems/README.md) | קריאה ומודלים של NetLogo. מטלה: [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | אין | שעה עד שעתיים |

שיעור 22 משתמש ב-Gymnasium. לאחר שתנסו מחברת של גרדיאנט מדיניות או שחקן-מבקר, השוו אותה ל- [רשתות Q עמוקות ב-PyTorch](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb), שלומדות את הערך של כל פעולה. הקצו זמן נוסף ל-400 אפיזודות האימון שלה. ציור הסביבה על המסך דורש ספריות נוספות ותצוגה. תוצאות מהרצה אחת עם זרע קבוע אינן מוכיחות אמינות בין הרצות שונות.

**נקודת בדיקה.** אפשר להמשיך כשאתם מסוגלים:

- לתאר את השלבים של אלגוריתם גנטי: אוכלוסייה, בחירה, שחלוף ומוטציה.
- להסביר במילים שלכם מהי מדיניות ומהו תגמול בלמידת חיזוק.
- להריץ סביבת Gymnasium ולתאר מה הסוכן צופה בו ומה הוא עושה.
- לתאר מה מודל NetLogo מדמה ומהן מגבלותיו.

### שלב 6: אתיקה (שיעור 24)

**מטרה:** ללמוד את עקרונות הבינה המלאכותית האחראית ולהבין מדוע הם חשובים למה שאתם בונים.

**ידע מקדים:** בטקסט של השיעור נאמר שבשלב הזה כמעט סיימתם את הקורס, לכן מומלץ ללמוד אותו כשיעור האחרון. אם תרצו, תוכלו לקרוא אותו מוקדם יותר.

| סדר | שיעור | מה עושים | מסגרות עבודה | זמן משוער |
| -- | -- | -- | -- | -- |
| 24 | [אתיקה בבינה מלאכותית ובינה מלאכותית אחראית](./lessons/7-Ethics/README.md) | שאלונים, קריאה ומסלול הלמידה העצמית של Microsoft Learn שמקושר בשיעור. | אין | 20 עד 40 דקות |

**נקודת בדיקה.** אפשר לסיים את הקורס כשאתם מסוגלים:

- למנות את ששת העקרונות של בינה מלאכותית אחראית שמופיעים בשיעור ולתת דוגמה לכל אחד מהם.
- להסביר מדוע איזון הנתונים בלבד אינו מבטיח הוגנות.
- לנקוב בשני כלים מתוך Responsible AI Toolbox.

## עצות ללמידה

1. **להפעיל מחדש ולהריץ הכול.** לפני שאתם סומכים על מחברת, הפעילו מחדש את הליבה והריצו את כל התאים מההתחלה. מדריך ההפעלה ממליץ על כך, משום שפלטים ישנים אינם מראים אם הקוד הנוכחי פועל.
2. **לשנות דבר אחד בכל פעם.** במחברות רבות יש אתגרים שמבקשים מכם לשנות את הקוד. שנו הגדרה אחת, הריצו את הקוד ורשמו מה השתנה.
3. **לנהל יומן למידה.** אחרי כל שיעור, כתבו שלוש שורות: מה למדתם, מה בלבל אתכם ומה תרצו לנסות בהמשך.
4. **לענות על השאלונים.** השאלון הראשון מציין למה כדאי לשים לב. השני מראה מה נקלט.
5. **לבחור מסגרת עבודה אחת.** בשיעורים נאמר שאפשר להתקדם עם מסגרת עבודה אחת. מעבר ביניהן באמצע מקשה על ההשוואה.
6. **להשתמש באפשרות קטנה יותר כשהאימון איטי.** מדריך פתרון הבעיות מציע להשתמש בנתוני דוגמה, וקובץ ה-README של NLP מציע להקטין את גודל האצווה הזעירה כשנגמר הזיכרון. אם אינכם יכולים להמתין, קראו את הפלטים השמורים במחברת.
7. **לקרוא לפני שמריצים.** בדקו את הקוד לפני הרצתו, ואל תטענו מחברות או קובצי מודל ממקורות שאינכם סומכים עליהם.
8. **להפריד בין סביבות.** אם שיעור דורש גרסה אחרת של ספרייה, צרו סביבה חדשה. אל תשדרגו את כל החבילות בסביבת הקורס.

## להמשיך ללמוד

### Microsoft Learn

קובץ ה-README של הקורס מקשר למודולים ולאוספים האלה:

- [אוסף Microsoft Learn עבור הקורס הזה](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [מבוא לראייה ממוחשבת עם TensorFlow](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [מבוא לעיבוד שפה טבעית עם TensorFlow](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [לאמץ עקרונות ושיטות עבודה של בינה מלאכותית אחראית](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [תחילת העבודה עם יישומי בינה מלאכותית וסוכנים ב-Azure](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [פיתוח אפליקציות של בינה מלאכותית יוצרת ב-Microsoft Foundry](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### תוכניות לימודים אחרות

קובץ ה-README של הקורס מציג קורסים קשורים מאותו צוות. אלה צעדים טובים להמשך:

| אם ברצונכם ללמוד על... | נסו את |
| -- | -- |
| למידת מכונה קלאסית | [ML for Beginners](https://aka.ms/ml-beginners) |
| עבודה עם נתונים | [Data Science for Beginners](https://aka.ms/datascience-beginners) |
| יישומים של בינה מלאכותית יוצרת | [Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) |
| סוכנים | [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners) |
| פרוטוקול Model Context | [MCP for Beginners](https://github.com/microsoft/mcp-for-beginners) |

עיינו בסעיף "תוכניות לימודים אחרות" ב- [קובץ ה-README של הקורס](./README.md) לרשימה המלאה.

### קהילה

- הצטרפו אל [שרת Discord של Microsoft Foundry](https://discord.gg/nTYy5BXMWG) כדי לפגוש לומדים אחרים.
- שאלו שאלות על המוצרים ב- [פורום המפתחים של Microsoft Foundry](https://aka.ms/foundry/forum).
- הצטרפו ל- [דיונים על הקורס](https://github.com/microsoft/AI-For-Beginners/discussions) או [פתחו דיווח על בעיה](https://github.com/microsoft/AI-For-Beginners/issues) אם מצאתם טעות.

## בעיות נפוצות

הרשומות האלה מופיעות ב- [מדריך פתרון הבעיות](./troubleshoot.md). התחילו שם לקבלת השלבים.

| אם מופיעים... | קראו את |
| -- | -- |
| `ModuleNotFoundError` שגיאות או שגיאות ייבוא, או גרסת Python שגויה | בעיות בסביבת Python (סעיף 2) |
| `jupyter: command not found` | Jupyter לא מותקן (סעיף 3) |
| התנגשויות גרסאות או אזהרות על חבילות שאינן תואמות | התנגשויות בגרסאות של תלויות (סעיף 4) |
| הגדרה חסרה או `KeyError` עבור הגדרה | משתני סביבה לא הוגדרו (סעיף 5) |
| מחברת שאינה נפתחת | המחברת לא נפתחת או לא פועלת (סעיף 6) |
| הליבה קורסת או מופעלת מחדש, או שנגמר לכם הזיכרון | הליבה קורסת או קופאת (סעיף 7) |
| מחברות איטיות | מחברות פועלות לאט (סעיף 8) |
| השכפול נכשל | המאגר לא משוכפל כראוי (סעיף 1) |

עדיין לא הצלחתם? חפשו תחילה ב- [דיווחים קיימים](https://github.com/microsoft/AI-For-Beginners/issues) ואז פתחו דיווח חדש עם שם השיעור והודעת השגיאה המלאה.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->