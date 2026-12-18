# تشخیص اشیا

مدل‌های طبقه‌بندی تصویر که تاکنون بررسی کرده‌ایم، تصویری را دریافت می‌کردند و نتیجه‌ای دسته‌ای، مانند کلاس «عدد» در مسئلهٔ MNIST، تولید می‌کردند. بااین‌حال، در بسیاری از موارد نمی‌خواهیم فقط بدانیم که تصویری اشیایی را نشان می‌دهد؛ می‌خواهیم بتوانیم مکان دقیق آن‌ها را هم تعیین کنیم. این دقیقاً همان چیزی است که **تشخیص اشیا**.

## [آزمون پیش از درس](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![تشخیص اشیا](../../../../../translated_images/fa/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> تصویر از [وب‌سایت YOLO v2](https://pjreddie.com/darknet/yolov2/)

## رویکردی ساده‌انگارانه برای تشخیص اشیا

فرض کنیم بخواهیم گربه‌ای را در یک تصویر پیدا کنیم؛ رویکردی بسیار ساده‌انگارانه برای تشخیص اشیا می‌تواند چنین باشد:

1. تصویر را به تعدادی کاشی تقسیم کنید
2. روی هر کاشی طبقه‌بندی تصویر انجام دهید.
3. کاشی‌هایی که فعال‌سازی به‌اندازهٔ کافی بالایی دارند، می‌توانند حاوی شیء موردنظر در نظر گرفته شوند.

![تشخیص ساده‌انگارانهٔ اشیا](../../../../../translated_images/fa/naive-detection.e7f1ba220ccd08c6.webp)

> *تصویر از [دفترچهٔ تمرین](ObjectDetection.ipynb)*

بااین‌حال، این رویکرد ایدئال نیست، زیرا الگوریتم فقط می‌تواند کادر مرزی شیء را با دقت بسیار کمی مکان‌یابی کند. برای تعیین مکان دقیق‌تر، باید نوعی **رگرسیون** اجرا کنیم تا مختصات کادرهای مرزی را پیش‌بینی کند؛ و برای این کار به مجموعه‌داده‌های خاصی نیاز داریم.

## رگرسیون برای تشخیص اشیا

[این پست وبلاگ](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) مقدمه‌ای روان و عالی برای تشخیص شکل‌ها دارد.

## مجموعه‌داده‌های تشخیص اشیا

ممکن است برای این کار با مجموعه‌داده‌های زیر روبه‌رو شوید:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - ۲۰ کلاس
* [COCO](http://cocodataset.org/#home) - اشیای رایج در بافت. ۸۰ کلاس، کادرهای مرزی و ماسک‌های بخش‌بندی

![COCO](../../../../../translated_images/fa/coco-examples.71bc60380fa6cceb.webp)

## معیارهای تشخیص اشیا

### اشتراک بر اجتماع

در طبقه‌بندی تصویر، اندازه‌گیری عملکرد الگوریتم آسان است؛ اما برای تشخیص اشیا باید هم درستی کلاس و هم دقت مکان کادر مرزیِ استنباط‌شده را بسنجیم. برای مورد دوم، از معیار موسوم به **اشتراک بر اجتماع** (IoU)استفاده می‌کنیم که میزان هم‌پوشانی دو کادر را (یا دو ناحیهٔ دلخواه را) می‌سنجد.

![IoU](../../../../../translated_images/fa/iou_equation.9a4751d40fff4e11.webp)

> *شکل ۲ از [این پست وبلاگ عالی دربارهٔ IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

ایده ساده است: مساحت اشتراک دو شکل را بر مساحت اجتماع آن‌ها تقسیم می‌کنیم. برای دو ناحیهٔ یکسان، IoU برابر ۱ است؛ درحالی‌که برای ناحیه‌هایی که هیچ اشتراکی ندارند، برابر ۰ خواهد بود. در غیر این صورت، مقدار آن بین ۰ و ۱ است. معمولاً فقط کادرهای مرزی‌ای را در نظر می‌گیریم که IoU آن‌ها از مقداری مشخص بیشتر باشد.

### میانگین دقت

فرض کنید می‌خواهیم بسنجیم که یک کلاس مشخص از اشیا $C$ چقدر خوب تشخیص داده می‌شود. برای اندازه‌گیری آن از معیارهای **میانگین دقت** استفاده می‌کنیم که به شکل زیر محاسبه می‌شود:

1. منحنی دقت-بازیابی را در نظر بگیرید که دقت را برحسب مقدار آستانهٔ تشخیص نشان می‌دهد (از ۰ تا ۱).
2. بسته به آستانه، تعداد بیشتری یا کمتری از اشیا در تصویر تشخیص داده می‌شود و مقادیر دقت و بازیابی نیز متفاوت خواهند بود.
3. این منحنی چنین شکلی خواهد داشت:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *تصویر از [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

میانگین دقت برای یک کلاس مشخص $C$ مساحت زیر این منحنی است. به‌طور دقیق‌تر، محور بازیابی معمولاً به ۱۰ بخش تقسیم می‌شود و دقت در همهٔ این نقاط میانگین‌گیری می‌شود:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP و IoU

فقط تشخیص‌هایی را در نظر می‌گیریم که IoU آن‌ها از مقداری مشخص بیشتر باشد. برای مثال، در مجموعه‌دادهٔ PASCAL VOC معمولاً $\mbox{آستانهٔ IoU} = 0.5$ فرض می‌شود؛ درحالی‌که در COCO، AP برای مقادیر مختلف $\mbox{آستانهٔ IoU}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *تصویر از [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### میانگین میانگین دقت - mAP

معیار اصلی تشخیص اشیا **میانگین میانگین دقت**, یا **mAP**. مقدار میانگین دقت است که میانگین آن در همهٔ کلاس‌های شیء محاسبه می‌شود و گاهی میانگین‌گیری روی $\mbox{آستانهٔ IoU}$نیز انجام می‌گیرد. جزئیات بیشتر دربارهٔ فرایند محاسبهٔ **mAP** در اینجا شرح داده شده است
[در این پست وبلاگ](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)و همچنین [اینجا همراه با نمونه‌کد](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## سرکوب غیرحداکثری

آشکارسازها معمولاً برای یک شیء، چندین کادر هم‌پوشان پیش‌بینی می‌کنند. برای نگه‌داشتن فقط یک کادر برای هر شیء، تقریباً همهٔ آشکارسازها کار خود را با **سرکوب غیرحداکثری** (NMS):

1. کادرها را بر اساس امتیاز اطمینان مرتب کنید و بهترین را نگه دارید.
2. همهٔ کادرهای باقی‌مانده‌ای را که IoU آن‌ها با کادر نگه‌داشته‌شده از یک آستانه بیشتر است، کنار بگذارید (برای مثال، ۰٫۵) ؛ این کادرها به‌احتمال زیاد همان شیء را توصیف می‌کنند.
3. این کار را با کادرهای باقی‌مانده تکرار کنید.

یک **آستانهٔ امتیاز** جداگانه، کادرهای کم‌اطمینان را حذف می‌کند. این دو پارامتر در کنار هم موازنهٔ میان اشیای ازدست‌رفته و هشدارهای کاذب را کنترل می‌کنند. می‌توانید خودتان IoU،‏ NMS و AP را در [دفترچهٔ PyTorch](ObjectDetectionPyTorch.ipynb).

## رویکردهای مختلف تشخیص اشیا

الگوریتم‌های تشخیص اشیا به دو دستهٔ کلی تقسیم می‌شوند:

* **شبکه‌های پیشنهاد ناحیه** (R-CNN، Fast R-CNN، Faster R-CNN)ایدهٔ اصلی، تولید **ناحیه‌های موردعلاقه** (ROI) و اجرای CNN روی آن‌ها برای یافتن بیشینهٔ فعال‌سازی است. این روش تا حدی به رویکرد ساده‌انگارانه شباهت دارد، با این تفاوت که ROIها هوشمندانه‌تر تولید می‌شوند. یکی از معایب اصلی چنین روش‌هایی کند بودن آن‌هاست، زیرا باید طبقه‌بند CNN را بارها روی تصویر اجرا کنیم.
* **تک‌گذر** (YOLO، SSD، RetinaNet) روش‌ها. در این معماری‌ها، شبکه را طوری طراحی می‌کنیم که در یک گذر هم کلاس‌ها و هم ROIها را پیش‌بینی کند.

### R-CNN: شبکهٔ عصبی کانولوشنی مبتنی بر ناحیه

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) از [جست‌وجوی انتخابی](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) برای تولید ساختاری سلسله‌مراتبی از ناحیه‌های ROI استفاده می‌کند؛ سپس این ناحیه‌ها از استخراج‌کننده‌های ویژگی CNN و طبقه‌بندهای SVM عبور می‌کنند تا کلاس شیء تعیین شود، و از رگرسیون خطی برای تعیین مختصات *کادر مرزی* استفاده می‌شود. [مقالهٔ رسمی](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/fa/rcnn1.cae407020dfb1d1f.webp)

> *تصویر از van de Sande و همکاران، ICCV’11*

![RCNN-1](../../../../../translated_images/fa/rcnn2.2d9530bb83516484.webp)

> *تصاویر از [این وبلاگ](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN -‏ Fast R-CNN

این رویکرد شبیه R-CNN است، اما ناحیه‌ها پس از اعمال لایه‌های کانولوشنی مشخص می‌شوند.

![FRCNN](../../../../../translated_images/fa/f-rcnn.3cda6d9bb4188875.webp)

> تصویر از [مقالهٔ رسمی](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

ایدهٔ اصلی این رویکرد استفاده از شبکهٔ عصبی برای پیش‌بینی ROIهاست؛ شبکه‌ای که به آن *شبکهٔ پیشنهاد ناحیه*. [گفته می‌شود. مقاله](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/fa/faster-rcnn.8d46c099b87ef30a.webp)

> تصویر از [مقالهٔ رسمی](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: شبکهٔ کاملاً کانولوشنی مبتنی بر ناحیه

این الگوریتم حتی از Faster R-CNN هم سریع‌تر است. ایدهٔ اصلی چنین است:

1. ویژگی‌ها را با استفاده از ResNet-101 استخراج می‌کنیم
1. ویژگی‌ها با استفاده از **نقشهٔ امتیاز حساس به موقعیت**. پردازش می‌شوند. هر شیء از $C$ کلاس به $k\در k$ ناحیه تقسیم می‌شود و شبکه را برای پیش‌بینی بخش‌های اشیا آموزش می‌دهیم.
1. برای هر بخش از $k\در k$ ناحیه، همهٔ شبکه‌ها به کلاس‌های شیء رأی می‌دهند و کلاسی انتخاب می‌شود که بیشترین رأی را دارد.

![تصویر r-fcn](../../../../../translated_images/fa/r-fcn.13eb88158b99a3da.webp)

> تصویر از [مقالهٔ رسمی](https://arxiv.org/abs/1605.06409)

### YOLO - فقط یک‌بار نگاه کن

YOLO الگوریتمی بلادرنگ و تک‌گذر است. ایدهٔ اصلی چنین است:

 * تصویر به $S\در S$ ناحیه تقسیم می‌شود
 * برای هر ناحیه، **CNN** پیش‌بینی می‌کند $n$ شیء ممکن، *مختصات کادر مرزی* و *احتمال اطمینان*=*را بر اساس* * IoU پیش‌بینی می‌کند.

 ![YOLO](../../../../../translated_images/fa/yolo.a2648ec82ee8bb4e.webp)

> تصویر از [مقالهٔ رسمی](https://arxiv.org/abs/1506.02640)

### الگوریتم‌های دیگر

* RetinaNet: [مقالهٔ رسمی](https://arxiv.org/abs/1708.02002)
   - [پیاده‌سازی PyTorch در Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [پیاده‌سازی Keras](https://github.com/fizyr/keras-retinanet) (قدیمی است و از مارس ۲۰۲۳ به‌روزرسانی نشده)
   - [تشخیص اشیا با RetinaNet](https://keras.io/examples/vision/retinanet/) در نمونه‌های Keras
* SSD (آشکارساز تک‌شات): [مقالهٔ رسمی](https://arxiv.org/abs/1512.02325)

### آشکارسازهای مدرن

تشخیص اشیا حوزه‌ای است که به‌سرعت پیشرفت می‌کند و معماری‌های بالا زیربنای روش‌هایی هستند که امروزه به کار می‌روند:

* خانوادهٔ **YOLO** بسیار فراتر از نسخهٔ اولیه به تکامل خود ادامه داده است (YOLOv2،‏ v3، ... و مدل‌های نگه‌داری‌شدهٔ [Ultralytics YOLO](https://docs.ultralytics.com/) را دربرمی‌گیرد). این مدل‌ها برای کاربردهای بلادرنگ محبوب‌اند و استفاده از آن‌ها تنها با چند خط کد پایتون آسان است.
* **DETR** ([مقاله](https://arxiv.org/abs/2005.12872)) از یک ترنسفورمر برای پیش‌بینی مستقیم یک *مجموعه* با اندازهٔ ثابت از کادرها استفاده می‌کند؛ بنابراین به NMS یا پیشنهاد ناحیه‌های طراحی‌شده به‌صورت دستی نیاز ندارد. مدل‌های ازپیش‌آموزش‌دیدهٔ DETR در [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) در دسترس هستند.
* مدل‌های ازپیش‌آموزش‌دیدهٔ Faster R-CNN،‏ RetinaNet،‏ SSD و آشکارسازهای دیگر که با COCO آموزش دیده‌اند، به‌صورت آماده در [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)در دسترس‌اند. در عمل، اغلب کار را با چنین مدلی آغاز می‌کنید و آن را با داده‌های خودتان ریزتنظیم می‌کنید.

## ✍️ تمرین‌ها: تشخیص اشیا

یادگیری را با دفترچه‌های زیر ادامه دهید:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - رویکرد ساده‌انگارانهٔ مبتنی بر کاشی و یک مدل سادهٔ رگرسیون کادر مرزی در Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - پیاده‌سازی IoU، سرکوب غیرحداکثری و میانگین دقت از پایه، و اجرای یک آشکارساز شیء ازپیش‌آموزش‌دیده `torchvision` روی یک تصویر واقعی.

## جمع‌بندی

در این درس، مروری فشرده بر روش‌های گوناگون تشخیص اشیا داشتید!

## 🚀 چالش

این مقاله‌ها و دفترچه‌ها دربارهٔ YOLO را بخوانید. آن‌ها قدیمی‌اند: نسخهٔ اولیهٔ YOLO و YOLOv2 را پوشش می‌دهند و از کدهای مربوط به دورهٔ Keras 2 و TensorFlow 1 استفاده می‌کنند که از سال ۲۰۲۳ به‌روزرسانی نشده‌اند؛ بنابراین آن‌ها را برای درک ایده‌ها بخوانید، نه برای اجرا. برای امتحان‌کردن یک آشکارساز، از مدل‌های ازپیش‌آموزش‌دیدهٔ torchvision در [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) یا مدل‌های نگه‌داری‌شدهٔ [Ultralytics YOLO](https://docs.ultralytics.com/models/) استفاده کنید.

* [پست وبلاگ خوبی](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) که YOLO را شرح می‌دهد (2018)
 * [وب‌سایت رسمی](https://pjreddie.com/darknet/yolo/)
 * Yolo: [پیاده‌سازی Keras](https://github.com/experiencor/keras-yolo2) (قدیمی؛ آخرین به‌روزرسانی در مارس ۲۰۲۳), [دفترچهٔ گام‌به‌گام](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [پیاده‌سازی Keras](https://github.com/experiencor/keras-yolo2) (قدیمی), [دفترچهٔ گام‌به‌گام](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [آزمون پس از درس](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## مرور و مطالعهٔ مستقل

* [تشخیص اشیا](https://tjmachinelearning.com/lectures/1718/obj/) نوشتهٔ نیکیل ساردانا
* [مقایسه‌ای خوب از الگوریتم‌های تشخیص اشیا](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [مروری بر الگوریتم‌های یادگیری عمیق برای تشخیص اشیا](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [مقدمه‌ای گام‌به‌گام بر الگوریتم‌های پایهٔ تشخیص اشیا](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [پیاده‌سازی Faster R-CNN در پایتون برای تشخیص اشیا](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [تکلیف: تشخیص اشیا](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**سلب مسئولیت**:
این سند با استفاده از سرویس ترجمه هوش مصنوعی [Co-op Translator](https://github.com/Azure/co-op-translator) ترجمه شده است. در حالی که ما در تلاش برای دقت هستیم، لطفاً توجه داشته باشید که ترجمه‌های خودکار ممکن است شامل خطاها یا نادرستی‌هایی باشند. سند اصلی به زبان مادری خود باید به عنوان منبع معتبر در نظر گرفته شود. برای اطلاعات حیاتی، ترجمه حرفه‌ای انسانی توصیه می‌شود. ما در قبال هرگونه سوء تفاهم یا برداشت نادرست ناشی از استفاده از این ترجمه مسئولیتی نداریم.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->