# اكتشاف الرؤوس باستخدام مجموعة بيانات Hollywood Heads Dataset

تكليف مختبري من [منهج الذكاء الاصطناعي للمبتدئين](https://github.com/microsoft/ai-for-beginners).

## المهمة

يُعدّ إحصاء عدد الأشخاص في بث كاميرا المراقبة بالفيديو مهمةً مهمة تتيح لنا تقدير عدد الزوار في المتاجر، وأوقات الازدحام في المطاعم، وما إلى ذلك. ولحل هذه المهمة، نحتاج إلى القدرة على اكتشاف رؤوس البشر من زوايا مختلفة. ولتدريب نموذج لاكتشاف الكائنات على اكتشاف رؤوس البشر، يمكننا استخدام [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## مجموعة البيانات

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) تتضمن 369,846 رأسًا بشريًا محددًا في 224,740 إطارًا من أفلام هوليوود. وهي مقدمة بتنسيق [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) حيث يوجد لكل صورة أيضًا ملف وصف XML يبدو كالتالي:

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

توجد في مجموعة البيانات هذه فئة واحدة فقط من الكائنات `head`، ولكل رأس تحصل على إحداثيات مربع الإحاطة. يمكنك تحليل XML باستخدام مكتبات Python، أو استخدام [هذه المكتبة](https://pypi.org/project/pascal-voc/) للتعامل مباشرةً مع تنسيق PASCAL VOC.

## تدريب نموذج لاكتشاف الكائنات 

يمكنك تدريب نموذج لاكتشاف الكائنات بإحدى الطرق التالية:

* استخدام [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste) وواجهة Python البرمجية الخاصة به لتدريب النموذج برمجيًا في السحابة. لن يتمكن Custom Vision من استخدام أكثر من بضع مئات من الصور لتدريب النموذج، لذا قد تحتاج إلى تقليص مجموعة البيانات.
* استخدام المثال الوارد في [الدرس التعليمي لـ Keras](https://keras.io/examples/vision/retinanet/) لتدريب نموذج RetinaNet.
* استخدام [torchvision.models.detection.RetinaNet](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html) الوحدة المضمنة في torchvision.
* ضبط كاشف مُدرَّب مسبقًا من torchvision بدقة، كما هو موضح في [الدرس التعليمي للضبط الدقيق لاكتشاف الكائنات في TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). هذه أسرع طريقة للحصول على نتيجة جيدة باستخدام مجموعة فرعية صغيرة من مجموعة البيانات؛ ويبيّن دفتر الملاحظات [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) كيفية تحميل هذا الكاشف وتشغيله.

## الخلاصة

اكتشاف الكائنات مهمة مطلوبة كثيرًا في المجال الصناعي. وعلى الرغم من وجود بعض الخدمات التي يمكن استخدامها لإجراء اكتشاف الكائنات (مثل [Azure Custom Vision](https://docs.microsoft.com/azure/cognitive-services/custom-vision-service/quickstarts/object-detection?tabs=visual-studio&WT.mc_id=academic-77998-cacaste))، فمن المهم فهم آلية عمل اكتشاف الكائنات والقدرة على تدريب نماذجك الخاصة.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->