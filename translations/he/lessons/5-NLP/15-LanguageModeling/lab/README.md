# אימון מודל Skip-Gram

תרגיל מעבדה מתוך [תוכנית הלימודים AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## המשימה

במעבדה זו, האתגר הוא לאמן מודל Word2Vec באמצעות טכניקת Skip-Gram. אמנו רשת עם הטמעה כדי לחזות מילים שכנות בתוך חלון Skip-Gram ברוחב של $N$אסימונים. אפשר להשתמש ב [בקוד מהשיעור הזה](../CBoW-TF.ipynb)ולשנות אותו מעט.

## מערך הנתונים

אפשר להשתמש בכל ספר. תוכלו למצוא טקסטים רבים בחינם באתר [Project Gutenberg](https://www.gutenberg.org/), למשל, הנה קישור ישיר ל [Alice's Adventures in Wonderland](https://www.gutenberg.org/files/11/11-0.txt)) מאת לואיס קרול. לחלופין, אפשר להשתמש במחזות של שייקספיר, שאותם ניתן להשיג באמצעות הקוד הבא:

```python
path_to_file = tf.keras.utils.get_file(
   'shakespeare.txt', 
   'https://storage.googleapis.com/download.tensorflow.org/data/shakespeare.txt')
text = open(path_to_file, 'rb').read().decode(encoding='utf-8')
```

## התעמקו!

אם יש לכם זמן ואתם רוצים להעמיק בנושא, נסו לחקור כמה דברים:

* כיצד גודל ההטמעה משפיע על התוצאות?
* כיצד סגנונות טקסט שונים משפיעים על התוצאה?
* בחרו כמה סוגים שונים מאוד של מילים ואת המילים הנרדפות שלהן, קבלו את הייצוגים הווקטוריים שלהן, השתמשו ב-PCA כדי לצמצם את הממדים ל-2, ושרטטו אותן במרחב דו־ממדי. האם אתם רואים דפוסים כלשהם?

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->