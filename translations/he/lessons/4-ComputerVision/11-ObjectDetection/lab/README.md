# זיהוי ראשים באמצעות מערך הנתונים Hollywood Heads Dataset

מטלת מעבדה מתוך [תוכנית הלימודים AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## המשימה

ספירת האנשים בזרם הווידאו ממצלמת מעקב היא משימה חשובה, המאפשרת לנו להעריך את מספר המבקרים בחנויות, את שעות העומס במסעדה וכדומה. כדי לפתור את המשימה הזאת, עלינו להיות מסוגלים לזהות ראשים של בני אדם מזוויות שונות. כדי לאמן מודל לזיהוי אובייקטים שיזהה ראשים של בני אדם, נוכל להשתמש ב [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## מערך הנתונים

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) מכיל 369,846 ראשים של בני אדם שסומנו ב-224,740 פריימים מסרטים הוליוודיים. הוא מסופק בפורמט [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , שבו לכל תמונה יש גם קובץ תיאור XML שנראה כך:

```xml
<annotation>
	<folder>HollywoodHeads</folder>
	<filename>mov_021_149390.jpeg</filename>
	<source>
		<database>HollywoodHeads 2015 Database</database>
		<annotation>HollywoodHeads 2015</annotation>
		<image>WILLOW</image>
	</source>
	<size>
		<width>608</width>
		<height>320</height>
		<depth>3</depth>
	</size>
	<segmented>0</segmented>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>201</xmin>
			<ymin>1</ymin>
			<xmax>480</xmax>
			<ymax>263</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
	<object>
		<name>head</name>
		<bndbox>
			<xmin>3</xmin>
			<ymin>4</ymin>
			<xmax>241</xmax>
			<ymax>285</ymax>
		</bndbox>
		<difficult>0</difficult>
	</object>
</annotation>
```

במערך הנתונים הזה יש רק מחלקה אחת של אובייקטים `head`, ולכל ראש מתקבלות הקואורדינטות של תיבת התחימה. אפשר לנתח את קובצי ה-XML באמצעות ספריות Python, או להשתמש ב [בספרייה הזאת](https://pypi.org/project/pascal-voc/) כדי לעבוד ישירות עם פורמט PASCAL VOC.

## אימון מודל לזיהוי אובייקטים 

אפשר לאמן מודל לזיהוי אובייקטים באחת מהדרכים הבאות:

* שימוש בדוגמה מתוך [המדריך של Keras](https://keras.io/examples/vision/retinanet/) כדי לאמן מודל RetinaNet.
* שימוש במודל RetinaNet של [torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* כוונון עדין של גלאי שאומן מראש מתוך torchvision, כפי שמתואר במדריך [לכוונון עדין של זיהוי אובייקטים ב-TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). המחברת [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) מדגימה כיצד לטעון גלאי שאומן מראש ולהפעיל אותו.

Azure Custom Vision הייתה אפשרות עננית נוספת, אך Microsoft תפרוש אותה ב-25 בספטמבר 2028. ראו את [הנחיות ההעברה](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) אם אתם כבר משתמשים בה. הגישות המקומיות שלעיל אינן דורשות מנוי לשירות ענן.

## מסקנות

לעיתים קרובות נדרש זיהוי אובייקטים בתעשייה. הבנת אופן פעולתו עוזרת לכם להעריך ולאמן מודלים עבור הנתונים שלכם.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->