# גילוי אובייקטים

מודלי סיווג התמונות שבהם עסקנו עד כה קיבלו תמונה והפיקו תוצאה קטגורית, כגון המחלקה 'ספרה' בבעיה של MNIST. עם זאת, במקרים רבים איננו רוצים רק לדעת שהתמונה מציגה אובייקטים — אנחנו רוצים להיות מסוגלים לקבוע את מיקומם המדויק. בדיוק לשם כך נועד **גילוי אובייקטים**.

## [חידון לפני השיעור](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![גילוי אובייקטים](../../../../../translated_images/he/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> תמונה מתוך [אתר YOLO v2](https://pjreddie.com/darknet/yolov2/)

## גישה נאיבית לגילוי אובייקטים

נניח שנרצה למצוא חתול בתמונה. גישה נאיבית מאוד לגילוי אובייקטים תהיה כדלקמן:

1. נחלק את התמונה למספר אריחים
2. נפעיל סיווג תמונות על כל אריח.
3. אפשר להחשיב אריחים שמפיקים הפעלה גבוהה מספיק ככאלה שמכילים את האובייקט המבוקש.

![גילוי אובייקטים נאיבי](../../../../../translated_images/he/naive-detection.e7f1ba220ccd08c6.webp)

> *תמונה מתוך [מחברת התרגילים](ObjectDetection.ipynb)*

עם זאת, הגישה הזאת רחוקה מלהיות אידיאלית, משום שהיא מאפשרת לאלגוריתם לאתר את התיבה התוחמת של האובייקט רק באופן לא מדויק. כדי לאתר אותו בדיוק רב יותר, עלינו להפעיל סוג כלשהו של **רגרסיה** כדי לחזות את הקואורדינטות של התיבות התוחמות — ולשם כך דרושים לנו מערכי נתונים ייעודיים.

## רגרסיה לגילוי אובייקטים

[הפוסט הזה בבלוג](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) מציג מבוא מצוין ונגיש לזיהוי צורות.

## מערכי נתונים לגילוי אובייקטים

ייתכן שתיתקלו במערכי הנתונים הבאים עבור המשימה הזאת:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 מחלקות
* [COCO](http://cocodataset.org/#home) - אובייקטים נפוצים בהקשר. 80 מחלקות, תיבות תוחמות ומסכות סגמנטציה

![COCO](../../../../../translated_images/he/coco-examples.71bc60380fa6cceb.webp)

## מדדים לגילוי אובייקטים

### חיתוך על פני איחוד

בסיווג תמונות קל למדוד את ביצועי האלגוריתם, אך בגילוי אובייקטים עלינו למדוד הן את נכונות המחלקה והן את מידת הדיוק של מיקום התיבה התוחמת שחושב. עבור האחרונה, אנו משתמשים במדד שנקרא **חיתוך על פני איחוד** (IoU), שמודד עד כמה שתי תיבות (או שני אזורים שרירותיים) חופפים.

![IoU](../../../../../translated_images/he/iou_equation.9a4751d40fff4e11.webp)

> *איור 2 מתוך [הפוסט המצוין הזה בבלוג על IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

הרעיון פשוט — מחלקים את שטח החיתוך בין שתי צורות בשטח האיחוד שלהן. עבור שני אזורים זהים, ערך IoU יהיה 1, ואילו עבור אזורים שאינם חופפים כלל הוא יהיה 0. במקרים אחרים ערכו יהיה בין 0 ל-1. בדרך כלל מתחשבים רק בתיבות תוחמות שערך IoU שלהן גבוה מערך סף מסוים.

### דיוק ממוצע

נניח שאנחנו רוצים למדוד עד כמה מזוהה מחלקה נתונה של אובייקטים $C$ . כדי למדוד זאת, משתמשים במדדי **דיוק ממוצע** , המחושב באופן הבא:

1. נבחן את עקומת הדיוק-שליפה, המציגה את הדיוק כתלות בערך הסף לזיהוי (מ-0 עד 1).
2. בהתאם לערך הסף, יזוהו בתמונה יותר או פחות אובייקטים, ויתקבלו ערכים שונים של דיוק ושליפה.
3. העקומה תיראה כך:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *תמונה מתוך [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

הדיוק הממוצע עבור מחלקה נתונה $C$ הוא השטח שמתחת לעקומה הזאת. ליתר דיוק, ציר השליפה מחולק בדרך כלל ל-10 חלקים, והדיוק מחושב כממוצע בכל הנקודות האלה:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP ו-IoU

נתחשב רק בזיהויים שערך IoU שלהם גבוה מערך סף מסוים. לדוגמה, במערך הנתונים PASCAL VOC נהוג להניח שערך $\mbox{סף IoU} = 0.5$ הוא ערך הסף, ואילו ב-COCO מודדים AP עבור ערכים שונים של $\mbox{סף IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *תמונה מתוך [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### דיוק ממוצע על פני מחלקות - mAP

המדד העיקרי לגילוי אובייקטים נקרא **דיוק ממוצע על פני מחלקות**, או **mAP**. זהו ערך הדיוק הממוצע, המחושב כממוצע על פני כל מחלקות האובייקטים, ולעיתים גם על פני ערכי $\mbox{סף IoU}$. פרטים נוספים על אופן החישוב של **mAP** מופיעים
[בפוסט הזה בבלוג](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), וגם [כאן, עם דוגמאות קוד](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## דיכוי שאינו מקסימלי

גלאים בדרך כלל חוזים כמה תיבות חופפות עבור אותו אובייקט. כדי להשאיר רק תיבה אחת לכל אובייקט, כמעט כל גלאי מסיים בשלב של **דיכוי שאינו מקסימלי** (NMS):

1. ממיינים את התיבות לפי ציון הביטחון ומשאירים את הטובה ביותר.
2. משליכים את כל התיבות שנותרו וחופפות לתיבה שנשמרה, עם ערך IoU גבוה מערך הסף (למשל, 0.5) — סביר להניח שהן מתארות את אותו האובייקט.
3. חוזרים על הפעולה עם התיבות שנותרו.

ערך סף נפרד של **ציון** מסיר תיבות שרמת הביטחון שלהן נמוכה. יחד, שני הפרמטרים האלה שולטים באיזון בין החמצת אובייקטים לבין אזעקות שווא. אפשר לממש בעצמכם IoU,‏ NMS ו-AP ב [מחברת PyTorch](ObjectDetectionPyTorch.ipynb).

## גישות שונות לגילוי אובייקטים

יש שתי קטגוריות עיקריות של אלגוריתמים לגילוי אובייקטים:

* **רשתות להצעת אזורים** (R-CNN, Fast R-CNN, Faster R-CNN). הרעיון המרכזי הוא ליצור **אזורים בעלי עניין** (ROI) ולהריץ עליהם CNN בחיפוש אחר הפעלה מרבית. הדבר דומה במקצת לגישה הנאיבית, פרט לכך ש-ROI נוצרים באופן מתוחכם יותר. אחד החסרונות העיקריים של שיטות כאלה הוא שהן איטיות, משום שעלינו להעביר את התמונה פעמים רבות דרך מסווג CNN.
* **מעבר יחיד** (YOLO, SSD, RetinaNet) השיטות. בארכיטקטורות האלה מתכננים את הרשת כך שתחזה גם את המחלקות וגם את ה-ROI במעבר יחיד.

### R-CNN:‏ CNN מבוסס אזורים

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) משתמש ב [חיפוש סלקטיבי](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) כדי ליצור מבנה היררכי של אזורי ROI, שאותם מעבירים לאחר מכן דרך מחלצי מאפייני CNN ומסווגי SVM כדי לקבוע את מחלקת האובייקט, ובאמצעות רגרסיה ליניארית כדי לקבוע את קואורדינטות ה *תיבה התוחמת* . [המאמר הרשמי](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/he/rcnn1.cae407020dfb1d1f.webp)

> *תמונה מתוך van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/he/rcnn2.2d9530bb83516484.webp)

> *תמונות מתוך [הבלוג הזה](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN —‏ Fast R-CNN

הגישה הזאת דומה ל-R-CNN, אך האזורים מוגדרים לאחר החלת שכבות הקונבולוציה.

![FRCNN](../../../../../translated_images/he/f-rcnn.3cda6d9bb4188875.webp)

> תמונה מתוך [המאמר הרשמי](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

הרעיון המרכזי בגישה הזאת הוא להשתמש ברשת עצבית לחיזוי ROI — מה שנקרא *רשת להצעת אזורים*. [מאמר](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/he/faster-rcnn.8d46c099b87ef30a.webp)

> תמונה מתוך [המאמר הרשמי](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: רשת קונבולוציונית מלאה מבוססת אזורים

האלגוריתם הזה מהיר אפילו יותר מ-Faster R-CNN. הרעיון המרכזי הוא כדלקמן:

1. מחלצים מאפיינים באמצעות ResNet-101
1. המאפיינים מעובדים באמצעות **מפת ניקוד רגישה למיקום**. כל אובייקט מתוך מחלקות $C$ מחולק ל- $k\על k$ אזורים, ואנחנו מאמנים את הרשת לחזות חלקים של אובייקטים.
1. עבור כל חלק מתוך $k\על k$ האזורים, כל הרשתות מצביעות בעד מחלקות האובייקטים, והמחלקה שקיבלה את מספר הקולות המרבי נבחרת.

![תמונת r-fcn](../../../../../translated_images/he/r-fcn.13eb88158b99a3da.webp)

> תמונה מתוך [המאמר הרשמי](https://arxiv.org/abs/1605.06409)

### YOLO — אתה מסתכל רק פעם אחת

YOLO הוא אלגוריתם בזמן אמת הפועל במעבר יחיד. הרעיון המרכזי הוא כדלקמן:

 * התמונה מחולקת ל- $S\על S$ אזורים
 * עבור כל אזור, **CNN** חוזה $n$ אובייקטים אפשריים, *קואורדינטות של תיבה תוחמת ו* ו *הסתברות*=*ביטחון* * IoU.

 ![YOLO](../../../../../translated_images/he/yolo.a2648ec82ee8bb4e.webp)

> תמונה מתוך [המאמר הרשמי](https://arxiv.org/abs/1506.02640)

### אלגוריתמים נוספים

* RetinaNet: [המאמר הרשמי](https://arxiv.org/abs/1708.02002)
   - [מימוש PyTorch ב-Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [מימוש Keras](https://github.com/fizyr/keras-retinanet) (היסטורי, לא עודכן מאז מרץ 2023)
   - [גילוי אובייקטים באמצעות RetinaNet](https://keras.io/examples/vision/retinanet/) בדוגמאות של Keras
* SSD (גלאי במעבר יחיד): [המאמר הרשמי](https://arxiv.org/abs/1512.02325)

### גלאים מודרניים

תחום גילוי האובייקטים מתפתח במהירות, והארכיטקטורות שלעיל הן הבסיס לשיטות שבהן משתמשים כיום:

* משפחת **YOLO** המשיכה להתפתח הרבה מעבר לגרסה המקורית (YOLOv2, v3, ... והמודלים המתוחזקים של [Ultralytics YOLO](https://docs.ultralytics.com/) המודלים). המודלים האלה פופולריים ביישומים בזמן אמת, וקל להשתמש בהם באמצעות כמה שורות Python בלבד.
* **DETR** ([המאמר](https://arxiv.org/abs/2005.12872)) משתמש ב-Transformer כדי לחזות ישירות *קבוצה* בגודל קבוע של תיבות, ולכן אינו זקוק ל-NMS או להצעות אזורים שתוכננו ידנית. מודלי DETR מאומנים מראש זמינים בספריית [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* גלאי Faster R-CNN,‏ RetinaNet,‏ SSD ואחרים, שאומנו מראש על COCO, זמינים לשימוש מיידי ב- [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). בפועל, לרוב מתחילים עם מודל כזה ומכווננים אותו לנתונים שלכם.

## ✍️ תרגילים: גילוי אובייקטים

המשיכו ללמוד בעזרת המחברות הבאות:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - הגישה הנאיבית המבוססת על אריחים ומודל פשוט לרגרסיה של תיבות תוחמות ב-Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - מימוש IoU, דיכוי שאינו מקסימלי ודיוק ממוצע מאפס, והרצת גלאי אובייקטים שאומן מראש `torchvision` על תמונה אמיתית.

## סיכום

בשיעור הזה סקרתם במהירות את כל הדרכים השונות שבהן אפשר לבצע גילוי אובייקטים!

## 🚀 אתגר

קראו את המאמרים והמחברות האלה על YOLO. הם היסטוריים: הם עוסקים ב-YOLO המקורי וב-YOLOv2 ומשתמשים בקוד מתקופת Keras 2 ו-TensorFlow 1, שלא עודכן מאז 2023. לכן קראו אותם כדי להבין את הרעיונות, ולא כדי להריץ אותם. כדי להתנסות בעצמכם בגלאי, השתמשו במודלים שאומנו מראש ב-torchvision, המופיעים ב- [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) או במודלים המתוחזקים של [Ultralytics YOLO](https://docs.ultralytics.com/models/) .

* [פוסט טוב בבלוג](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) המתאר את YOLO (2018)
 * [האתר הרשמי](https://pjreddie.com/darknet/yolo/)
 * YOLO: [מימוש Keras](https://github.com/experiencor/keras-yolo2) (היסטורי, עודכן לאחרונה במרץ 2023), [מחברת הדרכה שלב אחר שלב](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * YOLO v2: [מימוש Keras](https://github.com/experiencor/keras-yolo2) (היסטורי), [מחברת הדרכה שלב אחר שלב](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [חידון לאחר השיעור](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## חזרה ולמידה עצמית

* [גילוי אובייקטים](https://tjmachinelearning.com/lectures/1718/obj/) מאת Nikhil Sardana
* [השוואה טובה בין אלגוריתמים לגילוי אובייקטים](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [סקירה של אלגוריתמי למידה עמוקה לגילוי אובייקטים](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [מבוא שלב אחר שלב לאלגוריתמים הבסיסיים לגילוי אובייקטים](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [מימוש של Faster R-CNN ב-Python לזיהוי אובייקטים](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [מטלה: זיהוי אובייקטים](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->