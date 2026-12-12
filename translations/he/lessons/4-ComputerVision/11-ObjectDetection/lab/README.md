# זיהוי ראשים באמצעות מערך הנתונים Hollywood Heads

משימת מעבדה מתוך [תוכנית הלימודים AI for Beginners](https://github.com/microsoft/ai-for-beginners).

## משימה

ספירת מספר האנשים בזרם הווידאו של מצלמת מעקב היא משימה חשובה, שתאפשר לנו להעריך את מספר המבקרים בחנויות, את שעות העומס במסעדה וכו׳. כדי לפתור את המשימה, עלינו להיות מסוגלים לזהות ראשים של בני אדם מזוויות שונות. כדי לאמן מודל לזיהוי אובייקטים שיזהה ראשים של בני אדם, נוכל להשתמש ב [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## מערך הנתונים

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) כולל 369,846 ראשים של בני אדם שסומנו ב-224,740 פריימים מסרטי הוליווד. הוא מסופק בפורמט [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) , שבו לכל תמונה יש גם קובץ תיאור XML שנראה כך:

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

במערך הנתונים הזה יש רק מחלקה אחת של אובייקטים `head`, ולכל ראש מקבלים את הקואורדינטות של תיבת הגבול. אפשר לנתח XML באמצעות ספריות Python, או להשתמש ב [הספרייה הזו](https://pypi.org/project/pascal-voc/) כדי לעבוד ישירות עם פורמט PASCAL VOC.

## אימון לזיהוי אובייקטים 

אפשר לאמן מודל לזיהוי אובייקטים באחת מהדרכים הבאות:

* באמצעות [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) ובאמצעות ממשק ה-API שלה ל-Python, כדי לאמן את המודל בענן באופן תכנותי. Custom Vision לא תוכל להשתמש ביותר מכמה מאות תמונות לאימון המודל, ולכן ייתכן שתצטרכו להגביל את מערך הנתונים.
* באמצעות הדוגמה מתוך [מדריך Keras](https://keras.io/examples/vision/retinanet/) כדי לאמן מודל RetinaNet.
* באמצעות [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) מודול מובנה ב-torchvision.
* כוונון עדין של מודל זיהוי שעבר אימון מקדים מתוך torchvision, כפי שמתואר ב [מדריך הכוונון העדין לזיהוי אובייקטים של TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). זו הדרך המהירה ביותר להשיג תוצאה טובה בתת-קבוצה קטנה של מערך הנתונים; המחברת [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) מראה כיצד לטעון ולהפעיל מודל זיהוי כזה.

## מסקנות

זיהוי אובייקטים הוא משימה שנדרשת לעיתים קרובות בתעשייה. אמנם ישנם שירותים שאפשר להשתמש בהם לביצוע זיהוי אובייקטים (כגון [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste)), חשוב להבין כיצד זיהוי אובייקטים פועל ולהיות מסוגלים לאמן מודלים משלכם.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**כתב ויתור**:
מסמך זה תורגם באמצעות שירות תרגום אוטומטי [Co-op Translator](https://github.com/Azure/co-op-translator). למרות שאנו שואפים לדיוק, יש לקחת בחשבון שתרגומים אוטומטיים עלולים להכיל שגיאות או אי-דיוקים. יש להחשיב את המסמך המקורי בשפתו הטבעית כמקור הסמכות. למידע קריטי מומלץ להשתמש בתרגום מקצועי על ידי מתרגם אדם. אנו לא אחראים לכל אי-הבנה או פירוש שגוי הנובע מהשימוש בתרגום זה.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->