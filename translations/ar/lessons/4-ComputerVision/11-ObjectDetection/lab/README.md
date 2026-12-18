# اكتشاف الرؤوس باستخدام مجموعة بيانات Hollywood Heads

تكليف مختبري من [منهج الذكاء الاصطناعي للمبتدئين](https://github.com/microsoft/ai-for-beginners).

## المهمة

يُعدّ إحصاء عدد الأشخاص في بثّ فيديو كاميرا مراقبة مهمة مهمة، إذ يتيح لنا تقدير عدد الزوار في المتاجر، وأوقات الذروة في المطاعم، وما إلى ذلك. ولحل هذه المهمة، نحتاج إلى القدرة على اكتشاف رؤوس الأشخاص من زوايا مختلفة. ولتدريب نموذج اكتشاف كائنات على اكتشاف رؤوس الأشخاص، يمكننا استخدام [Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/).

## مجموعة البيانات

[Hollywood Heads Dataset](https://www.di.ens.fr/willow/research/headdetection/release/HollywoodHeads.zip) تتضمن 369,846 رأسًا بشريًا موضّحًا في 224,740 إطارًا من أفلام هوليوود. وهي مقدمة بتنسيق [PASCAL VOC](https://host.robots.ox.ac.uk/pascal/VOC/) حيث يوجد لكل صورة ملف وصف XML يبدو بهذا الشكل:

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

في مجموعة البيانات هذه، توجد فئة واحدة فقط من الكائنات `head`، ولكل رأس تحصل على إحداثيات المربع المحيط. يمكنك تحليل XML باستخدام مكتبات Python، أو استخدام [هذه المكتبة](https://pypi.org/project/pascal-voc/) للتعامل مباشرةً مع تنسيق PASCAL VOC.

## تدريب اكتشاف الكائنات 

يمكنك تدريب نموذج لاكتشاف الكائنات بإحدى الطرق التالية:

* استخدام المثال الوارد في [دليل Keras التعليمي](https://keras.io/examples/vision/retinanet/) لتدريب نموذج RetinaNet.
* استخدام نموذج [RetinaNet من torchvision](https://pytorch.org/vision/stable/models/retinanet.html).
* ضبط كاشف مُدرَّب مسبقًا من torchvision، كما هو موضح في [الدليل التعليمي لضبط نموذج اكتشاف الكائنات في TorchVision](https://pytorch.org/tutorials/intermediate/torchvision_tutorial.html). يوضح دفتر الملاحظات [ObjectDetectionPyTorch.ipynb](../ObjectDetectionPyTorch.ipynb) كيفية تحميل كاشف مُدرَّب مسبقًا وتشغيله.

كان Azure Custom Vision خيارًا سحابيًا آخر، لكن Microsoft ستتقاعد منه في 25 سبتمبر 2028. راجع [إرشادات الترحيل](https://learn.microsoft.com/en-us/azure/ai-services/custom-vision-service/migration-options) إذا كنت تستخدمه بالفعل. لا تتطلب الطرق المحلية المذكورة أعلاه اشتراكًا سحابيًا.

## الخلاصة

غالبًا ما يكون اكتشاف الكائنات مطلوبًا في الصناعة. ويساعدك فهم آلية عمله على تقييم النماذج وتدريبها باستخدام بياناتك الخاصة.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->