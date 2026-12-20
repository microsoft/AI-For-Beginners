# זיהוי ישויות בשם (NER)

מטלת מעבדה מתוך [תוכנית הלימודים של בינה מלאכותית למתחילים](https://github.com/microsoft/ai-for-beginners).

## המשימה

במעבדה הזו עליכם לאמן מודל לזיהוי ישויות בשם של מונחים רפואיים.

## מערך הנתונים

כדי לאמן מודל NER, אנו זקוקים למערך נתונים מתויג כראוי, הכולל ישויות רפואיות. [מערך הנתונים BC5CDR](https://biocreative.bioinformatics.udel.edu/tasks/biocreative-v/track-3-cdr/) כולל ישויות מתויגות של מחלות וכימיקלים מתוך יותר מ־1,500 מאמרים. תוכלו להוריד את מערך הנתונים לאחר ההרשמה באתר שלהם.

כך נראה מערך הנתונים BC5CDR:

```
6794356|t|Tricuspid valve regurgitation and lithium carbonate toxicity in a newborn infant.
6794356|a|A newborn with massive tricuspid regurgitation, atrial flutter, congestive heart failure, and a high serum lithium level is described. This is the first patient to initially manifest tricuspid regurgitation and atrial flutter, and the 11th described patient with cardiac disease among infants exposed to lithium compounds in the first trimester of pregnancy. Sixty-three percent of these infants had tricuspid valve involvement. Lithium carbonate may be a factor in the increasing incidence of congenital heart disease when taken during early pregnancy. It also causes neurologic depression, cyanosis, and cardiac arrhythmia when consumed prior to delivery.
6794356	0	29	Tricuspid valve regurgitation	Disease	D014262
6794356	34	51	lithium carbonate	Chemical	D016651
6794356	52	60	toxicity	Disease	D064420
...
```

במערך הנתונים הזה, בשתי השורות הראשונות מופיעים כותרת המאמר והתקציר, ולאחריהן מופיעות ישויות בודדות, עם מיקומי ההתחלה והסיום שלהן בתוך בלוק הכותרת והתקציר. בנוסף לסוג הישות, מקבלים גם את מזהה האונטולוגיה של הישות באונטולוגיה רפואית כלשהי.

יהיה עליכם לכתוב קוד Python כדי להמיר את הנתונים לקידוד BIO.

## הרשת

אפשר לבצע ניסיון ראשון בזיהוי ישויות בשם באמצעות רשת LSTM, כפי שראיתם בדוגמה שלנו במהלך השיעור. עם זאת, במשימות NLP, [ארכיטקטורת טרנספורמר](https://en.wikipedia.org/wiki/Transformer_(machine_learning_model)), ובפרט [מודלי השפה BERT](https://en.wikipedia.org/wiki/BERT_(language_model)) מציגים תוצאות טובות הרבה יותר. מודלי BERT שאומנו מראש מבינים את המבנה הכללי של שפה, וניתן לכוונן אותם למשימות ספציפיות באמצעות מערכי נתונים קטנים יחסית ובעלות חישובית נמוכה.

מכיוון שאנו מתכננים ליישם NER בתחום הרפואה, הגיוני להשתמש במודל BERT שאומן על טקסטים רפואיים. Microsoft Research פרסמה מודל שאומן מראש בשם [BiomedBERT](https://huggingface.co/microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract) (שנקרא בעבר *PubMedBERT*; ראו את [הפרסום](https://arxiv.org/abs/2007.15779)). המודל אומן מראש מאפס על תקצירים מתוך מאגר [PubMed](https://pubmed.ncbi.nlm.nih.gov/) .

ה *דה פקטו* סטנדרט לאימון מודלי טרנספורמר הוא ספריית [Hugging Face Transformers](https://huggingface.co/) . היא כוללת גם מאגר של מודלים שאומנו מראש ומתוחזקים על ידי הקהילה, ובכללם BiomedBERT. כדי לטעון את המודל הזה ולהשתמש בו, דרושות לנו רק כמה שורות קוד:

```python
model_name = "microsoft/BiomedNLP-BiomedBERT-base-uncased-abstract"
classes = ... # number of classes: 2*entities+1
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = BertForTokenClassification.from_pretrained(model_name, num_labels=classes)
```

הדבר נותן לנו את `model` עצמו, שנבנה עבור משימת סיווג אסימונים באמצעות `classes` מספר מחלקות, וכן את האובייקט `tokenizer` שיכול לפצל טקסט קלט לאסימונים. יהיה עליכם להמיר את מערך הנתונים לפורמט BIO, תוך התחשבות באופן שבו BiomedBERT מפצל לאסימונים. תוכלו להשתמש ב [קטע הקוד הזה ב-Python](https://gist.github.com/shwars/580b55684be3328eb39ecf01b9cbbd88) כהשראה.

## מסקנות

המשימה הזו דומה מאוד למשימה האמיתית שסביר שתיתקלו בה אם תרצו להפיק תובנות נוספות מכמויות גדולות של טקסטים בשפה טבעית. במקרה שלנו, נוכל להחיל את המודל שאימנו על [מערך הנתונים של מאמרים הקשורים ל-COVID](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge) ולראות אילו תובנות נוכל להפיק. [הפוסט הזה בבלוג](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/) ו [המאמר הזה](https://www.mdpi.com/2504-2289/6/1/4) מתארים את המחקר שאפשר לבצע על קורפוס המאמרים הזה באמצעות NER.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->