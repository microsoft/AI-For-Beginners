# اكتشاف الكائنات

كانت نماذج تصنيف الصور التي تعاملنا معها حتى الآن تأخذ صورةً وتنتج نتيجةً فئوية، مثل الفئة «رقم» في مسألة MNIST. لكننا في كثير من الحالات لا نريد معرفة أن الصورة تصوّر كائنات فحسب، بل نريد أن نتمكن من تحديد مواقعها بدقة. وهذا هو بالضبط الهدف من **اكتشاف الكائنات**.

## [اختبار ما قبل المحاضرة](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![اكتشاف الكائنات](../../../../../translated_images/ar/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> صورة من [موقع YOLO v2](https://pjreddie.com/darknet/yolov2/)

## نهج ساذج لاكتشاف الكائنات

لنفترض أننا نريد العثور على قطة في صورة؛ سيكون النهج الساذج جدًا لاكتشاف الكائنات كما يلي:

1. قسّم الصورة إلى عدد من المربعات
2. نفّذ تصنيف الصور على كل مربع.
3. يمكن اعتبار المربعات التي تحقق تنشيطًا مرتفعًا بما يكفي محتويةً على الكائن المعني.

![اكتشاف الكائنات بالنهج الساذج](../../../../../translated_images/ar/naive-detection.e7f1ba220ccd08c6.webp)

> *صورة من [دفتر التمارين](ObjectDetection.ipynb)*

لكن هذا النهج بعيد عن المثالية، لأنه لا يتيح للخوارزمية تحديد المربع المحيط بالكائن إلا بدقة متدنية جدًا. ولتحديد الموقع بدقة أكبر، نحتاج إلى تنفيذ نوع من **الانحدار** للتنبؤ بإحداثيات المربعات المحيطة، ولهذا نحتاج إلى مجموعات بيانات خاصة.

## الانحدار لاكتشاف الكائنات

[هذه المقالة في المدونة](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) تقدم مقدمة مبسطة رائعة عن اكتشاف الأشكال.

## مجموعات بيانات لاكتشاف الكائنات

قد تصادف مجموعات البيانات التالية لهذه المهمة:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 فئة
* [COCO](http://cocodataset.org/#home) - كائنات شائعة في سياقاتها. 80 فئة، ومربعات محيطة وأقنعة تقسيم

![COCO](../../../../../translated_images/ar/coco-examples.71bc60380fa6cceb.webp)

## مقاييس اكتشاف الكائنات

### التقاطع على الاتحاد

من السهل قياس أداء الخوارزمية في تصنيف الصور، لكننا نحتاج في اكتشاف الكائنات إلى قياس صحة الفئة ودقة موقع المربع المحيط المستنتج. ولقياس الأمر الأخير، نستخدم ما يُسمى **التقاطع على الاتحاد** (IoU)، الذي يقيس مدى تداخل مربعين (أو منطقتين اعتباطيتين) .

![IoU](../../../../../translated_images/ar/iou_equation.9a4751d40fff4e11.webp)

> *الشكل 2 من [هذه المقالة الممتازة عن IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

الفكرة بسيطة: نقسم مساحة التقاطع بين شكلين على مساحة اتحادهما. بالنسبة إلى منطقتين متطابقتين، تكون IoU مساوية لـ 1، أما إذا لم تتقاطعا إطلاقًا فتكون 0. وفي غير ذلك، تتراوح بين 0 و1. وعادةً ما نأخذ في الاعتبار المربعات المحيطة التي تتجاوز فيها IoU قيمةً معينة فحسب.

### متوسط الدقة

لنفترض أننا نريد قياس مدى جودة التعرف على فئة معينة من الكائنات $C$ . لقياس ذلك، نستخدم مقاييس **متوسط الدقة** ، ويُحسب على النحو التالي:

1. لنفترض أن منحنى الدقة والاستدعاء يبيّن الدقة وفقًا لقيمة عتبة الاكتشاف (من 0 إلى 1).
2. بحسب العتبة، سيُكتشف عدد أكبر أو أقل من الكائنات في الصورة، وستختلف قيم الدقة والاستدعاء.
3. سيبدو المنحنى كما يلي:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *صورة من [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

متوسط الدقة لفئة معينة $C$ هو المساحة تحت هذا المنحنى. وبشكل أدق، يُقسّم محور الاستدعاء عادةً إلى 10 أجزاء، ويُحسب متوسط الدقة على جميع تلك النقاط:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP وIoU

سنأخذ في الاعتبار عمليات الكشف التي تتجاوز فيها IoU قيمةً معينة فحسب. على سبيل المثال، تُفترض عادةً في مجموعة بيانات PASCAL VOC قيمة $\mbox{عتبة IoU} = 0.5$ ، بينما تُقاس AP في COCO عند قيم مختلفة من $\mbox{عتبة IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *صورة من [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### متوسط الدقة المتوسط - mAP

يُسمى المقياس الأساسي لاكتشاف الكائنات **متوسط الدقة المتوسط**, أو **mAP**. وهو متوسط قيمة متوسط الدقة عبر جميع فئات الكائنات، وأحيانًا أيضًا عبر قيم $\mbox{عتبة IoU}$. وترد تفاصيل أكثر عن عملية حساب **mAP** في
[هذه المقالة في المدونة](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)وكذلك [هنا مع أمثلة على الشيفرة](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## الكبت غير الأقصى

تتنبأ الكواشف عادةً بعدة مربعات متداخلة للكائن نفسه. وللاحتفاظ بمربع واحد فقط لكل كائن، تنهي جميع الكواشف تقريبًا عملها بخطوة **الكبت غير الأقصى** (NMS):

1. رتّب المربعات بحسب درجة الثقة واحتفظ بالأفضل.
2. تخلّص من جميع المربعات المتبقية التي تتداخل مع المربع المحتفَظ به بمقدار IoU يتجاوز عتبةً معينة (مثلًا 0.5) - إذ يُرجّح أنها تصف الكائن نفسه.
3. كرّر العملية على المربعات المتبقية.

وتزيل عتبة **الدرجة** منفصلة المربعات ذات الثقة المنخفضة. تتحكم هاتان المعلمتان معًا في الموازنة بين الكائنات التي لم تُكتشف والإنذارات الكاذبة. يمكنك تنفيذ IoU وNMS وAP بنفسك في [دفتر PyTorch](ObjectDetectionPyTorch.ipynb).

## مناهج مختلفة لاكتشاف الكائنات

تندرج خوارزميات اكتشاف الكائنات ضمن فئتين عامتين:

* **شبكات اقتراح المناطق** (R-CNN وFast R-CNN وFaster R-CNN). والفكرة الرئيسية هي إنشاء **مناطق الاهتمام** (ROI) وتشغيل CNN عليها بحثًا عن أعلى تنشيط. يشبه ذلك إلى حد ما النهج الساذج، باستثناء أن إنشاء مناطق الاهتمام يتم بطريقة أذكى. ومن أبرز عيوب هذه الأساليب بطؤها، لأننا نحتاج إلى تمريرات كثيرة لمصنّف CNN على الصورة.
* **المرور الواحد** (YOLO وSSD وRetinaNet) هي أساليب. نصمم الشبكة في هذه البنى للتنبؤ بالفئات ومناطق الاهتمام في مرور واحد.

### R-CNN: شبكة CNN قائمة على المناطق

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) تستخدم [البحث الانتقائي](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) لإنشاء بنية هرمية لمناطق الاهتمام، ثم تمريرها عبر مستخرجات ميزات CNN ومصنفات SVM لتحديد فئة الكائن، وعبر الانحدار الخطي لتحديد إحداثيات *المربع المحيط* . [الورقة الرسمية](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/ar/rcnn1.cae407020dfb1d1f.webp)

> *صورة من van de Sande وآخرين، ICCV’11*

![RCNN-1](../../../../../translated_images/ar/rcnn2.2d9530bb83516484.webp)

> *صور من [هذه المدونة](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

يشبه هذا النهج R-CNN، لكن تُحدد المناطق بعد تطبيق طبقات الالتفاف.

![FRCNN](../../../../../translated_images/ar/f-rcnn.3cda6d9bb4188875.webp)

> صورة من [الورقة الرسمية](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

الفكرة الرئيسية لهذا النهج هي استخدام شبكة عصبية للتنبؤ بمناطق الاهتمام، فيما يُسمى *شبكة اقتراح المناطق*. [الورقة البحثية](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/ar/faster-rcnn.8d46c099b87ef30a.webp)

> صورة من [الورقة الرسمية](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: شبكة التفافية بالكامل قائمة على المناطق

هذه الخوارزمية أسرع حتى من Faster R-CNN. والفكرة الرئيسية هي كالتالي:

1. نستخرج الميزات باستخدام ResNet-101
1. تُعالَج الميزات بواسطة **خريطة درجات حساسة للموقع**. يُقسّم كل كائن من فئات $C$ إلى $k\في k$ من المناطق، ونتدرب على التنبؤ بأجزاء الكائنات.
1. وبالنسبة إلى كل جزء من $k\في k$ من المناطق، تصوّت جميع الشبكات لفئات الكائنات، وتُختار فئة الكائن ذات أعلى عدد من الأصوات.

![صورة r-fcn](../../../../../translated_images/ar/r-fcn.13eb88158b99a3da.webp)

> صورة من [الورقة الرسمية](https://arxiv.org/abs/1605.06409)

### YOLO - لا تنظر إلا مرة واحدة

YOLO خوارزمية آنية تعمل بمرور واحد. والفكرة الرئيسية هي كالتالي:

 * تُقسّم الصورة إلى $S\في S$ من المناطق
 * وبالنسبة إلى كل منطقة، **تتنبأ CNN** بـ $n$ كائنات محتملة، وبـ *إحداثيات* المربع المحيط و *احتمال*=*الثقة* * IoU.

 ![YOLO](../../../../../translated_images/ar/yolo.a2648ec82ee8bb4e.webp)

> صورة من [الورقة الرسمية](https://arxiv.org/abs/1506.02640)

### خوارزميات أخرى

* RetinaNet: [الورقة الرسمية](https://arxiv.org/abs/1708.02002)
   - [تنفيذ PyTorch في Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [تنفيذ Keras](https://github.com/fizyr/keras-retinanet)
   - [اكتشاف الكائنات باستخدام RetinaNet](https://keras.io/examples/vision/retinanet/) في عينات Keras
* SSD (كاشف اللقطة الواحدة): [الورقة الرسمية](https://arxiv.org/abs/1512.02325)

### الكواشف الحديثة

مجال اكتشاف الكائنات سريع التطور، وتشكل البنى المذكورة أعلاه أساس التقنيات المستخدمة اليوم:

* واصلت عائلة **YOLO** تطورها إلى ما يتجاوز النسخة الأصلية بكثير (مثل YOLOv2 وv3 وغيرها، وكذلك نماذج [Ultralytics YOLO](https://docs.ultralytics.com/) المحافَظ عليها). تحظى هذه النماذج بشعبية في التطبيقات الآنية، ويسهل استخدامها ببضعة أسطر فقط من Python.
* **DETR** ([الورقة البحثية](https://arxiv.org/abs/2005.12872)) يستخدم محوّلًا للتنبؤ بمجموعة ثابتة الحجم من *المربعات* مباشرةً، ولذلك لا يحتاج إلى NMS أو اقتراحات مناطق مصممة يدويًا. تتوفر نماذج DETR مدرّبة مسبقًا في مكتبة [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* تتوفر نماذج Faster R-CNN وRetinaNet وSSD وغيرها من الكواشف المدرّبة مسبقًا على COCO جاهزة للاستخدام في [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). عمليًا، ستبدأ غالبًا باستخدام أحد هذه النماذج ثم تضبطه بدقة على بياناتك.

## ✍️ تمارين: اكتشاف الكائنات

تابع تعلمك في دفاتر الملاحظات التالية:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - النهج الساذج القائم على تقسيم الصورة إلى مربعات، ونموذج بسيط لانحدار المربعات المحيطة باستخدام Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - نفّذ IoU والكبت غير الأقصى ومتوسط الدقة من الصفر، وشغّل كاشف كائنات مدرّبًا مسبقًا `torchvision` على صورة حقيقية.

## الخلاصة

في هذا الدرس، ألقيت نظرة سريعة على مختلف الطرق الممكنة لتنفيذ اكتشاف الكائنات!

## 🚀 تحدٍّ

اقرأ هذه المقالات ودفاتر الملاحظات عن YOLO وجرّبها بنفسك

* [مقالة جيدة في المدونة](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) تشرح YOLO
 * [الموقع الرسمي](https://pjreddie.com/darknet/yolo/)
 * Yolo: [تنفيذ Keras](https://github.com/experiencor/keras-yolo2), [دفتر ملاحظات خطوة بخطوة](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [تنفيذ Keras](https://github.com/experiencor/keras-yolo2), [دفتر ملاحظات خطوة بخطوة](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [اختبار ما بعد المحاضرة](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## مراجعة ودراسة ذاتية

* [اكتشاف الكائنات](https://tjmachinelearning.com/lectures/1718/obj/) بقلم Nikhil Sardana
* [مقارنة جيدة لخوارزميات اكتشاف الكائنات](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [مراجعة لخوارزميات التعلم العميق لاكتشاف الكائنات](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [مقدمة خطوة بخطوة إلى خوارزميات اكتشاف الكائنات الأساسية](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [تنفيذ Faster R-CNN بلغة Python لاكتشاف الكائنات](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [الواجب: اكتشاف الكائنات](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->