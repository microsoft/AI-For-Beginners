# זיהוי אובייקטים

מודלי סיווג התמונות שבהם עסקנו עד כה קיבלו תמונה והפיקו תוצאה קטגורית, כגון המחלקה 'מספר' בבעיה של MNIST. עם זאת, במקרים רבים לא מספיק לנו לדעת שתמונה מציגה אובייקטים — אנחנו רוצים להיות מסוגלים לקבוע את מיקומם המדויק. בדיוק לשם כך נועד **זיהוי אובייקטים**.

## [בוחן לפני השיעור](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![זיהוי אובייקטים](../../../../../translated_images/he/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> תמונה מתוך [אתר YOLO v2](https://pjreddie.com/darknet/yolov2/)

## גישה נאיבית לזיהוי אובייקטים

נניח שאנחנו רוצים למצוא חתול בתמונה. גישה נאיבית מאוד לזיהוי אובייקטים תהיה זו:

1. נחלק את התמונה למספר אריחים
2. נריץ סיווג תמונות על כל אריח.
3. אפשר להתייחס לאריחים שמפיקים הפעלה גבוהה מספיק כאל כאלה שמכילים את האובייקט המבוקש.

![זיהוי אובייקטים נאיבי](../../../../../translated_images/he/naive-detection.e7f1ba220ccd08c6.webp)

> *תמונה מתוך [מחברת התרגול](ObjectDetection.ipynb)*

עם זאת, הגישה הזאת רחוקה מלהיות אידיאלית, משום שהיא מאפשרת לאלגוריתם לאתר את התיבה התוחמת של האובייקט בדיוק נמוך בלבד. כדי לאתר אותו בדיוק רב יותר, עלינו להריץ סוג כלשהו של **רגרסיה** כדי לחזות את הקואורדינטות של התיבות התוחמות — ולשם כך דרושים לנו מערכי נתונים ייעודיים.

## רגרסיה לזיהוי אובייקטים

[לפוסט הזה בבלוג](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) יש מבוא מצוין ונגיש לזיהוי צורות.

## מערכי נתונים לזיהוי אובייקטים

ייתכן שתיתקלו במערכי הנתונים הבאים עבור משימה זו:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 מחלקות
* [COCO](http://cocodataset.org/#home) - אובייקטים נפוצים בהקשר. 80 מחלקות, תיבות תוחמות ומסכות פילוח

![COCO](../../../../../translated_images/he/coco-examples.71bc60380fa6cceb.webp)

## מדדים לזיהוי אובייקטים

### חיתוך על פני איחוד

בסיווג תמונות קל למדוד את ביצועי האלגוריתם, אך בזיהוי אובייקטים עלינו למדוד גם את נכונות המחלקה וגם את מידת הדיוק של מיקום התיבה התוחמת שחזינו. כדי למדוד את האחרון, משתמשים במדד שנקרא **חיתוך על פני איחוד** (IoU), שמודד עד כמה שתי תיבות (או שני אזורים שרירותיים) חופפים.

![IoU](../../../../../translated_images/he/iou_equation.9a4751d40fff4e11.webp)

> *איור 2 מתוך [הפוסט המצוין הזה בבלוג על IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

הרעיון פשוט — מחלקים את שטח החיתוך בין שתי צורות בשטח האיחוד שלהן. עבור שני אזורים זהים, IoU יהיה 1, ואילו עבור אזורים שאינם חופפים כלל הוא יהיה 0. אחרת, ערכו יהיה בין 0 ל-1. בדרך כלל מתחשבים רק בתיבות תוחמות שעבורן IoU גדול מערך סף מסוים.

### דיוק ממוצע

נניח שאנחנו רוצים למדוד עד כמה מזוהה מחלקה נתונה של אובייקטים $C$ . כדי למדוד זאת, משתמשים במדדי **דיוק ממוצע** , שמחושב כך:

1. נתבונן בעקומת הדיוק-שליפה, המציגה את הדיוק כתלות בערך סף הזיהוי (מ-0 עד 1).
2. בהתאם לסף, נקבל מספר גדול או קטן יותר של אובייקטים שזוהו בתמונה, וכן ערכים שונים של דיוק ושליפה.
3. העקומה תיראה כך:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *תמונה מתוך [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

הדיוק הממוצע עבור מחלקה נתונה $C$ הוא השטח שמתחת לעקומה הזו. ליתר דיוק, בדרך כלל מחלקים את ציר השליפה ל-10 חלקים ומחשבים את ממוצע הדיוק בכל הנקודות האלה:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{דיוק}(\mbox{שליפה}={i\over10})
$$

### AP ו-IoU

נתחשב רק בזיהויים שעבורם IoU גבוה מערך סף מסוים. לדוגמה, במערך הנתונים PASCAL VOC נהוג להניח ש- $\mbox{סף IoU} = 0.5$ ואילו ב-COCO מודדים AP בערכים שונים של $\mbox{סף IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *תמונה מתוך [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### דיוק ממוצע ממוצע - mAP

המדד המרכזי לזיהוי אובייקטים נקרא **דיוק ממוצע ממוצע**, או **mAP**. זהו ערך הדיוק הממוצע על פני כל מחלקות האובייקטים, ולעיתים גם על פני $\mbox{סף IoU}$. ביתר פירוט, תהליך החישוב של **mAP** מתואר
[בפוסט הזה בבלוג](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), וגם [כאן, עם דוגמאות קוד](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## דיכוי לא-מרבי

גלאים בדרך כלל חוזים כמה תיבות חופפות עבור אותו אובייקט. כדי להשאיר רק תיבה אחת לכל אובייקט, כמעט כל גלאי מסיים בהפעלת **דיכוי לא-מרבי** (NMS):

1. ממיינים את התיבות לפי ציון הביטחון ומשאירים את הטובה ביותר.
2. משליכים את כל התיבות הנותרות שחופפות לתיבה שנשמרה, ושערך ה-IoU שלהן גבוה מערך סף (למשל, 0.5) — סביר להניח שהן מתארות את אותו אובייקט.
3. חוזרים על התהליך עם התיבות שנותרו.

ערך סף נפרד של **ציון** מסיר תיבות עם רמת ביטחון נמוכה. יחד, שני הפרמטרים האלה שולטים באיזון בין אובייקטים שלא זוהו לבין אזעקות שווא. תוכלו לממש בעצמכם IoU,‏ NMS ו-AP ב- [מחברת PyTorch](ObjectDetectionPyTorch.ipynb).

## גישות שונות לזיהוי אובייקטים

יש שתי קטגוריות עיקריות של אלגוריתמים לזיהוי אובייקטים:

* **רשתות להצעת אזורים** (R-CNN, Fast R-CNN, Faster R-CNN). הרעיון המרכזי הוא ליצור **אזורים מעניינים** (ROI) ולהריץ עליהם CNN כדי לחפש הפעלה מרבית. זה דומה במקצת לגישה הנאיבית, פרט לכך שה-ROI נוצרים בדרך חכמה יותר. אחד החסרונות העיקריים של שיטות כאלה הוא שהן איטיות, משום שעלינו להעביר את התמונה דרך מסווג CNN פעמים רבות.
* **מעבר יחיד** (YOLO, SSD, RetinaNet) שיטות. בארכיטקטורות האלה מתכננים את הרשת כך שתחזה גם את המחלקות וגם את אזורי ה-ROI במעבר יחיד.

### R-CNN:‏ CNN מבוסס אזורים

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) משתמש ב- [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) כדי ליצור מבנה היררכי של אזורי ROI, שאותם מעבירים לאחר מכן דרך מחלצי תכונות של CNN ומסווגי SVM כדי לקבוע את מחלקת האובייקט, ודרך רגרסיה ליניארית כדי לקבוע את קואורדינטות ה- *תיבה התוחמת* . [המאמר הרשמי](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/he/rcnn1.cae407020dfb1d1f.webp)

> *תמונה מתוך van de Sande ואחרים, ICCV’11*

![RCNN-1](../../../../../translated_images/he/rcnn2.2d9530bb83516484.webp)

> *תמונות מתוך [הבלוג הזה](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN — Fast R-CNN

הגישה הזאת דומה ל-R-CNN, אך האזורים מוגדרים לאחר החלת שכבות הקונבולוציה.

![FRCNN](../../../../../translated_images/he/f-rcnn.3cda6d9bb4188875.webp)

> תמונה מתוך [המאמר הרשמי](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

הרעיון המרכזי בגישה זו הוא להשתמש ברשת נוירונים כדי לחזות אזורי ROI — מה שנקרא *רשת להצעת אזורים*. [המאמר](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/he/faster-rcnn.8d46c099b87ef30a.webp)

> תמונה מתוך [המאמר הרשמי](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: רשת קונבולוציונית מלאה מבוססת אזורים

האלגוריתם הזה מהיר אפילו יותר מ-Faster R-CNN. הרעיון המרכזי הוא כדלקמן:

1. מחלצים תכונות באמצעות ResNet-101
1. מעבדים את התכונות באמצעות **מפת ציונים רגישה למיקום**. כל אובייקט מתוך $C$ המחלקות מחולק ל- $k\כפול k$ אזורים, ואנחנו מאמנים את הרשת לחזות חלקים של אובייקטים.
1. עבור כל חלק מתוך $k\כפול k$ האזורים, כל הרשתות מצביעות עבור מחלקות האובייקטים, ובוחרים את מחלקת האובייקט שקיבלה את מספר ההצבעות המרבי.

![תמונה של r-fcn](../../../../../translated_images/he/r-fcn.13eb88158b99a3da.webp)

> תמונה מתוך [המאמר הרשמי](https://arxiv.org/abs/1605.06409)

### YOLO — אתה מסתכל פעם אחת בלבד

YOLO הוא אלגוריתם בזמן אמת שפועל במעבר יחיד. הרעיון המרכזי הוא כדלקמן:

 * מחלקים את התמונה ל- $S\כפול S$ אזורים
 * עבור כל אזור, **CNN** חוזה $n$ אובייקטים אפשריים, *קואורדינטות של התיבה התוחמת ו-* ו- *ביטחון*=*הסתברות* * IoU.

 ![YOLO](../../../../../translated_images/he/yolo.a2648ec82ee8bb4e.webp)

> תמונה מתוך [המאמר הרשמי](https://arxiv.org/abs/1506.02640)

### אלגוריתמים אחרים

* RetinaNet: [המאמר הרשמי](https://arxiv.org/abs/1708.02002)
   - [מימוש PyTorch ב-Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [מימוש Keras](https://github.com/fizyr/keras-retinanet)
   - [זיהוי אובייקטים באמצעות RetinaNet](https://keras.io/examples/vision/retinanet/) בדוגמאות Keras
* SSD (גלאי במעבר יחיד): [המאמר הרשמי](https://arxiv.org/abs/1512.02325)

### גלאים מודרניים

תחום זיהוי האובייקטים מתפתח במהירות, והארכיטקטורות שלמעלה הן הבסיס לשיטות שנמצאות כיום בשימוש:

* משפחת **YOLO** המשיכה להתפתח הרבה מעבר לגרסה המקורית (YOLOv2,‏ v3, ... וגם דגמי [Ultralytics YOLO](https://docs.ultralytics.com/) המתוחזקים). הדגמים האלה פופולריים ביישומים בזמן אמת, וקל להשתמש בהם באמצעות כמה שורות Python בלבד.
* **DETR** ([המאמר](https://arxiv.org/abs/2005.12872)) משתמש בטרנספורמר כדי לחזות קבוצה בגודל קבוע של *קבוצה* תיבות ישירות, ולכן אינו זקוק ל-NMS או להצעות אזורים שתוכננו ידנית. דגמי DETR שאומנו מראש זמינים בספריית [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* דגמי Faster R-CNN,‏ RetinaNet,‏ SSD וגלאים אחרים שאומנו מראש על COCO זמינים לשימוש מיידי ב- [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). בפועל, לעיתים קרובות מתחילים מדגם כזה ומבצעים לו כוונון עדין על הנתונים שלכם.

## ✍️ תרגילים: זיהוי אובייקטים

המשיכו ללמוד באמצעות המחברות הבאות:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - הגישה הנאיבית המבוססת על אריחים ומודל פשוט של רגרסיית תיבות תוחמות ב-Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - מימוש IoU, דיכוי לא-מרבי ודיוק ממוצע מאפס, והרצת גלאי אובייקטים שאומן מראש `torchvision` על תמונה אמיתית.

## סיכום

בשיעור הזה סקרתם במהירות את הדרכים השונות שבהן אפשר לבצע זיהוי אובייקטים!

## 🚀 אתגר

קראו את המאמרים והמחברות האלה על YOLO ונסו אותם בעצמכם

* [פוסט טוב בבלוג](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) שמתאר את YOLO
 * [האתר הרשמי](https://pjreddie.com/darknet/yolo/)
 * Yolo: [מימוש Keras](https://github.com/experiencor/keras-yolo2), [מחברת הדרכה שלב אחר שלב](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [מימוש Keras](https://github.com/experiencor/keras-yolo2), [מחברת הדרכה שלב אחר שלב](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [בוחן לאחר השיעור](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## חזרה ולימוד עצמי

* [זיהוי אובייקטים](https://tjmachinelearning.com/lectures/1718/obj/) מאת Nikhil Sardana
* [השוואה טובה בין אלגוריתמים לזיהוי אובייקטים](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [סקירה של אלגוריתמי למידה עמוקה לזיהוי אובייקטים](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [מבוא שלב אחר שלב לאלגוריתמים הבסיסיים לזיהוי אובייקטים](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [מימוש Faster R-CNN ב-Python לזיהוי אובייקטים](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [מטלה: זיהוי אובייקטים](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->