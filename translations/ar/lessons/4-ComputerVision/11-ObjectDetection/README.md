# اكتشاف الكائنات

كانت نماذج تصنيف الصور التي تناولناها حتى الآن تأخذ صورة وتنتج نتيجة تصنيفية، مثل الفئة «رقم» في مسألة MNIST. لكننا في كثير من الحالات لا نريد معرفة أن الصورة تُظهر كائنات فحسب، بل نريد تحديد مواقعها بدقة. وهذا بالضبط ما يهدف إليه **اكتشاف الكائنات**.

## [اختبار ما قبل الدرس](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![اكتشاف الكائنات](../../../../../translated_images/ar/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> الصورة من [موقع YOLO v2](https://pjreddie.com/darknet/yolov2/)

## نهج ساذج لاكتشاف الكائنات

لنفترض أننا نريد العثور على قطة في صورة. سيكون أحد الأساليب الساذجة جدًا لاكتشاف الكائنات كما يلي:

1. قسّم الصورة إلى عدد من المربعات
2. شغّل تصنيف الصور على كل مربع.
3. يمكن اعتبار المربعات التي تنتج تنشيطًا مرتفعًا بما يكفي محتويةً على الكائن المطلوب.

![اكتشاف الكائنات بالطريقة الساذجة](../../../../../translated_images/ar/naive-detection.e7f1ba220ccd08c6.webp)

> *الصورة من [دفتر التمارين](ObjectDetection.ipynb)*

لكن هذا النهج بعيد عن المثالية، لأنه لا يسمح للخوارزمية بتحديد الصندوق المحيط بالكائن إلا بشكل غير دقيق. ولتحديد الموقع بدقة أكبر، نحتاج إلى تشغيل نوع من **الانحدار** للتنبؤ بإحداثيات الصناديق المحيطة، ولهذا نحتاج إلى مجموعات بيانات مخصصة.

## الانحدار لاكتشاف الكائنات

[هذه المقالة في المدونة](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) تقدّم مقدمة تمهيدية ممتازة عن اكتشاف الأشكال.

## مجموعات بيانات اكتشاف الكائنات

قد تصادف مجموعات البيانات التالية لهذه المهمة:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 فئة
* [COCO](http://cocodataset.org/#home) - الكائنات الشائعة في السياق. 80 فئة، وصناديق محيطة وأقنعة تقسيم

![COCO](../../../../../translated_images/ar/coco-examples.71bc60380fa6cceb.webp)

## مقاييس اكتشاف الكائنات

### التقاطع على الاتحاد

من السهل قياس أداء الخوارزمية في تصنيف الصور، لكننا في اكتشاف الكائنات نحتاج إلى قياس صحة الفئة ودقة موقع الصندوق المحيط المستنتج. ولقياس الأمر الأخير، نستخدم ما يُسمّى **التقاطع على الاتحاد** (IoU)، الذي يقيس مدى تداخل صندوقين (أو منطقتين اعتباطيتين) .

![IoU](../../../../../translated_images/ar/iou_equation.9a4751d40fff4e11.webp)

> *الشكل 2 من [هذه المقالة الممتازة في المدونة عن IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

الفكرة بسيطة: نقسم مساحة التقاطع بين شكلين على مساحة اتحادهما. بالنسبة إلى منطقتين متطابقتين، تكون قيمة IoU هي 1، بينما تكون 0 للمنطقتين المنفصلتين تمامًا. وفي الحالات الأخرى تتراوح بين 0 و1. ولا نأخذ عادةً في الحسبان إلا الصناديق المحيطة التي تتجاوز فيها IoU قيمةً معينة.

### متوسط الدقة

لنفترض أننا نريد قياس مدى جودة التعرّف على فئة معينة من الكائنات $C$ . ولقياس ذلك، نستخدم مقاييس **متوسط الدقة** التي تُحسب كما يلي:

1. انظر إلى منحنى الدقة والاستدعاء الذي يعرض الدقة بحسب قيمة عتبة الكشف (من 0 إلى 1).
2. بحسب العتبة، سيُكتشف عدد أكبر أو أقل من الكائنات في الصورة، وستختلف قيم الدقة والاستدعاء.
3. وسيبدو المنحنى كما يلي:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *الصورة من [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

متوسط الدقة لفئة معينة $C$ هو المساحة تحت هذا المنحنى. وبدقة أكبر، يُقسّم محور الاستدعاء عادةً إلى 10 أجزاء، ويُحسب متوسط الدقة عند كل تلك النقاط:

$$
AP = {1\على 11}\مجموع_{i=0}^{10}\mbox{الدقة}(\mbox{الاستدعاء}={i\على 10})
$$

### AP وIoU

سنأخذ في الحسبان عمليات الكشف التي تتجاوز فيها IoU قيمةً معينة فحسب. فعلى سبيل المثال، في مجموعة بيانات PASCAL VOC، يُفترض عادةً أن $\mbox{عتبة IoU} = 0.5$ ، بينما تُقاس AP في COCO عند قيم مختلفة من $\mbox{عتبة IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *الصورة من [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### متوسط متوسط الدقة - mAP

يُسمّى المقياس الأساسي لاكتشاف الكائنات **متوسط متوسط الدقة**, أو **mAP**. وهو متوسط قيمة متوسط الدقة عبر جميع فئات الكائنات، وأحيانًا عبر $\mbox{عتبة IoU}$أيضًا. وبمزيد من التفصيل، تُشرح عملية حساب **mAP** في
[هذه المقالة في المدونة](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)وكذلك [هنا مع أمثلة برمجية](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## قمع غير الحد الأقصى

عادةً ما تتنبأ الكواشف بعدة صناديق متداخلة للكائن نفسه. وللاحتفاظ بصندوق واحد فقط لكل كائن، تنهي كل الكواشف تقريبًا عملها بعملية **قمع غير الحد الأقصى** (NMS):

1. رتّب الصناديق حسب درجة الثقة واحتفظ بالأفضل.
2. استبعد جميع الصناديق المتبقية التي يتجاوز تداخلها مع الصندوق المحتفَظ به عتبة IoU (مثلًا 0.5) فمن المرجح أنها تصف الكائن نفسه.
3. كرّر العملية على الصناديق المتبقية.

وتزيل عتبة **الدرجة** الصناديق ذات الثقة المنخفضة. تتحكم هاتان المعلمتان معًا بالموازنة بين الكائنات التي لم تُكتشف والإنذارات الكاذبة. يمكنك تنفيذ IoU وNMS وAP بنفسك في [دفتر PyTorch](ObjectDetectionPyTorch.ipynb).

## مناهج مختلفة لاكتشاف الكائنات

هناك فئتان عامتان من خوارزميات اكتشاف الكائنات:

* **شبكات اقتراح المناطق** (R-CNN وFast R-CNN وFaster R-CNN). تتمثل الفكرة الأساسية في إنشاء **مناطق الاهتمام** (ROI) وتشغيل CNN عليها بحثًا عن أعلى تنشيط. يشبه هذا النهج الساذج إلى حد ما، باستثناء أن إنشاء مناطق الاهتمام يتم بطريقة أذكى. ومن أبرز عيوب هذه الأساليب بطؤها، إذ نحتاج إلى تمريرات كثيرة لمصنّف CNN على الصورة.
* **المرور الواحد** (YOLO وSSD وRetinaNet) أساليب. نصمم الشبكة في هذه البنى لتتنبأ بالفئات ومناطق الاهتمام في مرور واحد.

### R-CNN: شبكة CNN قائمة على المناطق

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) يستخدم [البحث الانتقائي](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) لإنشاء بنية هرمية لمناطق ROI، ثم تمريرها عبر مستخرجات ميزات CNN ومصنّفات SVM لتحديد فئة الكائن، وعبر الانحدار الخطي لتحديد *الصندوق المحيط* والإحداثيات. [الورقة الرسمية](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/ar/rcnn1.cae407020dfb1d1f.webp)

> *الصورة من van de Sande وآخرين، ICCV’11*

![RCNN-1](../../../../../translated_images/ar/rcnn2.2d9530bb83516484.webp)

> *الصور من [هذه المدونة](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

يشبه هذا النهج R-CNN، لكن تُحدّد المناطق بعد تطبيق طبقات الالتفاف.

![FRCNN](../../../../../translated_images/ar/f-rcnn.3cda6d9bb4188875.webp)

> الصورة من [الورقة الرسمية](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

تتمثل الفكرة الأساسية لهذا النهج في استخدام شبكة عصبية للتنبؤ بمناطق ROI، أي ما يُسمّى *شبكة اقتراح المناطق*. [الورقة](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/ar/faster-rcnn.8d46c099b87ef30a.webp)

> الصورة من [الورقة الرسمية](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: شبكة التفافية بالكامل قائمة على المناطق

هذه الخوارزمية أسرع حتى من Faster R-CNN. وفيما يلي فكرتها الأساسية:

1. نستخرج الميزات باستخدام ResNet-101
1. تُعالَج الميزات بواسطة **خريطة درجات حساسة للموضع**. يُقسّم كل كائن من فئات $C$ إلى $k\في k$ منطقة، وندرّب النموذج على التنبؤ بأجزاء الكائنات.
1. لكل جزء من $k\في k$ من المناطق، تصوّت جميع الشبكات لفئات الكائنات، ثم تُختار الفئة ذات أعلى عدد من الأصوات.

![صورة r-fcn](../../../../../translated_images/ar/r-fcn.13eb88158b99a3da.webp)

> الصورة من [الورقة الرسمية](https://arxiv.org/abs/1605.06409)

### YOLO - لن تنظر إلا مرة واحدة

YOLO خوارزمية آنية تعمل بمرور واحد. وفيما يلي فكرتها الأساسية:

 * تُقسّم الصورة إلى $S\في S$ منطقة
 * وتتنبأ **CNN** لكل منطقة بـ $n$ كائنات محتملة، *وإحداثيات الصندوق المحيط،* و *احتمال*=*الثقة* * IoU.

 ![YOLO](../../../../../translated_images/ar/yolo.a2648ec82ee8bb4e.webp)

> الصورة من [الورقة الرسمية](https://arxiv.org/abs/1506.02640)

### خوارزميات أخرى

* RetinaNet: [الورقة الرسمية](https://arxiv.org/abs/1708.02002)
   - [تنفيذ PyTorch في Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [تنفيذ Keras](https://github.com/fizyr/keras-retinanet) (تاريخي، ولم يُحدّث منذ مارس 2023)
   - [اكتشاف الكائنات باستخدام RetinaNet](https://keras.io/examples/vision/retinanet/) في عينات Keras
* SSD (كاشف اللقطة الواحدة): [الورقة الرسمية](https://arxiv.org/abs/1512.02325)

### الكواشف الحديثة

مجال اكتشاف الكائنات سريع التطور، والبنى المذكورة أعلاه هي أساس ما يُستخدم اليوم:

* واصلت **عائلة YOLO** تطورها متجاوزةً النسخة الأصلية بكثير (مثل YOLOv2 وv3 وغيرها، إلى جانب نماذج [Ultralytics YOLO](https://docs.ultralytics.com/) المحافَظ عليها). تحظى هذه النماذج بشعبية في التطبيقات الآنية، ويسهل استخدامها ببضعة أسطر من Python.
* **DETR** ([الورقة البحثية](https://arxiv.org/abs/2005.12872)) يستخدم محوّلًا للتنبؤ مباشرةً بمجموعة ثابتة الحجم من *المربعات* ، لذا لا يحتاج إلى NMS أو اقتراح مناطق مصممة يدويًا. تتوفر نماذج DETR مدرّبة مسبقًا في مكتبة [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) .
* تتوفر نماذج Faster R-CNN وRetinaNet وSSD وغيرها من الكواشف المدرّبة على COCO مسبقًا وجاهزة للاستخدام في [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). عمليًا، غالبًا ما تبدأ باستخدام نموذج كهذا ثم تضبطه بدقة على بياناتك.

## ✍️ تمارين: اكتشاف الكائنات

تابع التعلّم باستخدام دفاتر الملاحظات التالية:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - النهج الساذج المعتمد على تقسيم الصورة إلى مربعات، ونموذج بسيط لانحدار الصندوق المحيط في Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - نفّذ IoU وقمع غير الحد الأقصى ومتوسط الدقة من الصفر، وشغّل كاشف كائنات مدرّبًا مسبقًا `torchvision` على صورة حقيقية.

## الخاتمة

في هذا الدرس، ألقيت نظرة سريعة على مختلف الطرق التي يمكن بها إجراء اكتشاف الكائنات!

## 🚀 تحدٍّ

اقرأ هذه المقالات ودفاتر الملاحظات عن YOLO. وهي مواد تاريخية تغطي YOLO الأصلي وYOLOv2، وتستخدم شيفرات من حقبة Keras 2 وTensorFlow 1 لم تُحدّث منذ 2023؛ لذا اقرأها لفهم الأفكار لا لتشغيلها. ولتجربة كاشف بنفسك، استخدم نماذج torchvision المدرّبة مسبقًا في [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) أو نماذج [Ultralytics YOLO](https://docs.ultralytics.com/models/) المحافَظ عليها.

* [مقالة جيدة في المدونة](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) تصف YOLO (2018)
 * [الموقع الرسمي](https://pjreddie.com/darknet/yolo/)
 * YOLO: [تنفيذ Keras](https://github.com/experiencor/keras-yolo2) (تاريخي، آخر تحديث في مارس 2023), [دفتر ملاحظات خطوة بخطوة](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * YOLO v2: [تنفيذ Keras](https://github.com/experiencor/keras-yolo2) (تاريخي), [دفتر ملاحظات خطوة بخطوة](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [اختبار ما بعد الدرس](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## مراجعة ودراسة ذاتية

* [اكتشاف الكائنات](https://tjmachinelearning.com/lectures/1718/obj/) بقلم Nikhil Sardana
* [مقارنة جيدة بين خوارزميات اكتشاف الكائنات](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [مراجعة لخوارزميات التعلم العميق لاكتشاف الكائنات](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [مقدمة خطوة بخطوة إلى خوارزميات اكتشاف الكائنات الأساسية](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [تنفيذ Faster R-CNN بلغة Python لاكتشاف الكائنات](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [واجب: اكتشاف الكائنات](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**تنويه**:
تمت ترجمة هذا المستند باستخدام خدمة الترجمة بالذكاء الاصطناعي [Co-op Translator](https://github.com/Azure/co-op-translator). بينما نسعى للدقة، يرجى العلم أن الترجمات الآلية قد تحتوي على أخطاء أو عدم دقة. يجب اعتبار المستند الأصلي بلغته الأصلية المصدر الرسمي والمعتمد. للمعلومات الهامة، يُنصح بالاستعانة بترجمة بشرية محترفة. نحن غير مسؤولين عن أي سوء فهم أو تفسير ناتج عن استخدام هذه الترجمة.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->