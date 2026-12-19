# מבוא לרשתות עצביות: פרספטרון

## [בחן לפני השיעור](https://ff-quizzes.netlify.app/en/ai/quiz/5)

אחד הניסיונות הראשונים לממש משהו הדומה לרשת עצבית מודרנית נעשה בשנת 1957 על ידי פרנק רוזנבלט מהמעבדה האווירונאוטית של קורנל. זו הייתה מימוש בחומרה שנקרא "Mark-1", ונועד לזהות צורות גאומטריות בסיסיות, כגון משולשים, ריבועים ועיגולים.

|      |      |
|--------------|-----------|
|<img src='../../../../../translated_images/he/Rosenblatt-wikipedia.294821b285ac796d.webp' alt='Frank Rosenblatt'/> | <img src='../../../../../translated_images/he/Mark_I_perceptron_wikipedia.1f84eaa2d4b76ec9.webp' alt='The Mark 1 Perceptron' />|

> תמונות [מתוך ויקיפדיה](https://en.wikipedia.org/wiki/Perceptron)

תמונת הקלט יוצגה באמצעות מערך של 20x20 תאי צילום, ולכן לרשת העצבית היו 400 קלטים ופלט בינארי אחד. רשת פשוטה כללה נוירון אחד, המכונה גם **יחידת לוגיקה עם סף**. משקולות הרשת העצבית פעלו כמו פוטנציומטרים, שנדרשה התאמה ידנית שלהם במהלך שלב האימון.

> ✅ פוטנציומטר הוא רכיב המאפשר למשתמש לכוונן את ההתנגדות במעגל.

> הניו יורק טיימס כתב אז על הפרספטרון: *העובר של מחשב אלקטרוני ש [the Navy] מצפים שיוכל ללכת, לדבר, לראות, לכתוב, לשכפל את עצמו ולהיות מודע לקיומו.*

## מודל הפרספטרון

נניח שבמודל שלנו יש N תכונות, ובמקרה כזה וקטור הקלט יהיה וקטור בגודל N. פרספטרון הוא מודל של **סיווג בינארי** כלומר, הוא יכול להבחין בין שתי מחלקות של נתוני קלט. נניח שלכל וקטור קלט x, הפלט של הפרספטרון יהיה +1 או -1, בהתאם למחלקה. הפלט יחושב לפי הנוסחה:

y(x) = f(w<sup>T</sup>x)

כאשר f היא פונקציית אקטיבציה מדרגתית

<!-- img src="http://www.sciweavers.org/tex2img.php?eq=f%28x%29%20%3D%20%5Cbegin%7Bcases%7D%0A%20%20%20%20%20%20%20%20%20%2B1%20%26%20x%20%5Cgeq%200%20%5C%5C%0A%20%20%20%20%20%20%20%20%20-1%20%26%20x%20%3C%200%0A%20%20%20%20%20%20%20%5Cend%7Bcases%7D%20%5C%5C%0A&bc=White&fc=Black&im=jpg&fs=12&ff=arev&edit=0" align="center" border="0" alt="f(x) = \begin{cases} +1 & x \geq 0 \\ -1 & x < 0 \end{cases} \\" width="154" height="50" / -->
<img src="../../../../../translated_images/he/activation-func.b4924007c7ce7764.webp"/>

## אימון הפרספטרון

כדי לאמן פרספטרון, עלינו למצוא וקטור משקולות w שמסווג נכון את רוב הערכים, כלומר, שמביא לערך הנמוך ביותר של **שגיאה**. השגיאה E מוגדרת לפי **קריטריון הפרספטרון** באופן הבא:

E(w) = -&sum;w<sup>T</sup>x<sub>i</sub>t<sub>i</sub>

כאשר:

* הסכום מחושב על נקודות הנתונים i בקבוצת האימון שסווגו באופן שגוי
* x<sub>i</sub> הוא נתון הקלט, ו-t<sub>i</sub> הוא -1 או +1 עבור דוגמאות שליליות וחיוביות, בהתאמה.

קריטריון זה נחשב כפונקציה של המשקולות w, ועלינו למזער אותו. לעיתים קרובות משתמשים בשיטה שנקראת **ירידת גרדיאנט** ובה מתחילים במשקולות התחלתיות כלשהן w<sup>(0)</sup>, ואז בכל שלב מעדכנים את המשקולות לפי הנוסחה:

w<sup>(t+1)</sup> = w<sup>(t)</sup> - &eta;&nabla;E(w)

כאן &eta; הוא מה שמכונה **קצב הלמידה**, ו &nabla;E(w) מציין את **הגרדיאנט** של E. לאחר חישוב הגרדיאנט, נקבל

w<sup>(t+1)</sup> = w<sup>(t)</sup> + &sum;&eta;x<sub>i</sub>t<sub>i</sub>

האלגוריתם ב-Python נראה כך:

```python
def train(positive_examples, negative_examples, num_iterations = 100, eta = 1):

    weights = [0,0,0] # Initialize weights (almost randomly :)
        
    for i in range(num_iterations):
        pos = random.choice(positive_examples)
        neg = random.choice(negative_examples)

        z = np.dot(pos, weights) # compute perceptron output
        if z < 0: # positive example classified as negative
            weights = weights + eta*weights.shape

        z  = np.dot(neg, weights)
        if z >= 0: # negative example classified as positive
            weights = weights - eta*weights.shape

    return weights
```

## סיכום

בשיעור זה למדתם על פרספטרון, שהוא מודל של סיווג בינארי, ועל אופן האימון שלו באמצעות וקטור משקולות.

## 🚀 אתגר

אם תרצו לנסות לבנות פרספטרון משלכם, נסו את [הפניה לרכיב פרספטרון ממוצע לשתי מחלקות](https://learn.microsoft.com/azure/machine-learning/component-reference/two-class-averaged-perceptron?WT.mc_id=academic-77998-cacaste) ב [מעצב Azure ML](https://learn.microsoft.com/azure/machine-learning/concept-designer?WT.mc_id=academic-77998-cacaste).

## [בחן לאחר השיעור](https://ff-quizzes.netlify.app/en/ai/quiz/6)

## סקירה ולימוד עצמי

כדי לראות כיצד אפשר להשתמש בפרספטרון לפתרון בעיית צעצוע וגם בעיות מהחיים האמיתיים, ולהמשיך ללמוד, עברו אל [פרספטרון](Perceptron.ipynb) מחברת.

הנה [מאמר מעניין על פרספטרונים](https://towardsdatascience.com/what-is-a-perceptron-basics-of-neural-networks-c4cfea20c590
) גם.

## [מטלה](lab/README.md)

בשיעור זה מימשנו פרספטרון למשימת סיווג בינארי, והשתמשנו בו כדי לסווג בין שתי ספרות בכתב יד. במעבדה זו תתבקשו לפתור את בעיית סיווג הספרות במלואה, כלומר לקבוע איזו ספרה היא הסבירה ביותר עבור תמונה נתונה.

* [הוראות](lab/README.md)
* [מחברת](lab/PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->