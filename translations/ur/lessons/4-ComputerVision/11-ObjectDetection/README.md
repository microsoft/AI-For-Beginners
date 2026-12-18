# آبجیکٹ ڈیٹیکشن

اب تک جن امیج کلاسیفیکیشن ماڈلز پر ہم نے کام کیا ہے، وہ ایک تصویر لیتے اور ایک زمرہ جاتی نتیجہ دیتے تھے، مثلاً MNIST مسئلے میں ’عدد‘ کی کلاس۔ تاہم، بہت سے معاملات میں ہم صرف یہ نہیں جاننا چاہتے کہ تصویر میں اشیا موجود ہیں—ہم ان کا درست مقام بھی معلوم کرنا چاہتے ہیں۔ یہی **آبجیکٹ ڈیٹیکشن**.

## [لیکچر سے پہلے کا کوئز](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![آبجیکٹ ڈیٹیکشن](../../../../../translated_images/ur/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> تصویر از [YOLO v2 کی ویب سائٹ](https://pjreddie.com/darknet/yolov2/)

## آبجیکٹ ڈیٹیکشن کا ایک سادہ طریقہ

فرض کریں کہ ہم کسی تصویر میں بلی تلاش کرنا چاہتے ہیں۔ آبجیکٹ ڈیٹیکشن کا ایک نہایت سادہ طریقہ یہ ہوگا:

1. تصویر کو متعدد ٹائلوں میں تقسیم کریں
2. ہر ٹائل پر امیج کلاسیفیکیشن چلائیں۔
3. جن ٹائلوں میں ایکٹیویشن کافی زیادہ ہو، انہیں متعلقہ آبجیکٹ پر مشتمل سمجھا جا سکتا ہے۔

![آبجیکٹ ڈیٹیکشن کا سادہ طریقہ](../../../../../translated_images/ur/naive-detection.e7f1ba220ccd08c6.webp)

> *تصویر از [مشق کی نوٹ بک](ObjectDetection.ipynb)*

تاہم، یہ طریقہ بالکل مثالی نہیں، کیونکہ اس سے الگورتھم آبجیکٹ کے باؤنڈنگ باکس کا مقام صرف بہت غیر درست انداز میں معلوم کر سکتا ہے۔ مقام زیادہ درست طور پر معلوم کرنے کے لیے ہمیں کسی قسم کی **ریگریشن** چلانی ہوگی تاکہ باؤنڈنگ باکسز کے نقاط کی پیش گوئی کی جا سکے—اور اس کے لیے ہمیں مخصوص ڈیٹاسیٹس درکار ہیں۔

## آبجیکٹ ڈیٹیکشن کے لیے ریگریشن

[یہ بلاگ پوسٹ](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) اشکال کی شناخت کا بہترین اور آسان تعارف پیش کرتی ہے۔

## آبجیکٹ ڈیٹیکشن کے ڈیٹاسیٹس

اس کام کے لیے آپ کو درج ذیل ڈیٹاسیٹس مل سکتے ہیں:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 کلاسز
* [COCO](http://cocodataset.org/#home) - سیاق و سباق میں عام اشیا۔ 80 کلاسز، باؤنڈنگ باکسز اور سیگمینٹیشن ماسکس

![COCO](../../../../../translated_images/ur/coco-examples.71bc60380fa6cceb.webp)

## آبجیکٹ ڈیٹیکشن کے پیمانے

### انٹرسیکشن اوور یونین

امیج کلاسیفیکیشن میں الگورتھم کی کارکردگی ناپنا آسان ہے، لیکن آبجیکٹ ڈیٹیکشن میں ہمیں کلاس کی درستی کے ساتھ ساتھ، اندازہ لگائے گئے باؤنڈنگ باکس کے مقام کی درستگی بھی ناپنی ہوتی ہے۔ مقام کی درستگی کے لیے ہم نام نہاد **انٹرسیکشن اوور یونین** (IoU)استعمال کرتے ہیں، جو یہ ناپتا ہے کہ دو باکسز (یا دو من مانے رقبے) ایک دوسرے پر کس حد تک منطبق ہوتے ہیں۔

![IoU](../../../../../translated_images/ur/iou_equation.9a4751d40fff4e11.webp)

> *شکل 2، ماخذ: [IoU پر اس بہترین بلاگ پوسٹ](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

خیال سادہ ہے—ہم دو اشکال کے مشترکہ رقبے کو ان کے مجموعی رقبے پر تقسیم کرتے ہیں۔ دو بالکل یکساں رقبوں کے لیے IoU کی قدر 1 ہوگی، جبکہ بالکل الگ الگ رقبوں کے لیے یہ 0 ہوگی۔ دیگر صورتوں میں اس کی قدر 0 اور 1 کے درمیان ہوگی۔ عموماً ہم صرف ان باؤنڈنگ باکسز کو مدنظر رکھتے ہیں جن کا IoU ایک مخصوص قدر سے زیادہ ہو۔

### اوسط پریسیژن

فرض کریں کہ ہم یہ ناپنا چاہتے ہیں کہ کسی مخصوص کلاس کی اشیا کو کتنی اچھی طرح $C$ پہچانا جاتا ہے۔ اسے ناپنے کے لیے ہم **اوسط پریسیژن** کے پیمانے استعمال کرتے ہیں، جن کا حساب یوں لگایا جاتا ہے:

1. غور کریں کہ پریسیژن-ریکال منحنی، ڈیٹیکشن کی حد کے لحاظ سے درستگی دکھاتا ہے (0 سے 1 تک).
2. حد کے لحاظ سے تصویر میں کم یا زیادہ اشیا ڈیٹیکٹ ہوں گی، اور پریسیژن اور ریکال کی قدریں مختلف ہوں گی۔
3. منحنی کچھ یوں ہوگا:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *تصویر از [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

کسی دی گئی کلاس $C$ کے لیے اوسط پریسیژن اس منحنی کے نیچے کا رقبہ ہے۔ مزید درست طور پر، ریکال کے محور کو عموماً 10 حصوں میں تقسیم کیا جاتا ہے اور ان تمام نقاط پر پریسیژن کا اوسط لیا جاتا ہے:

$$
AP = {1\اوور 11}\مجموعہ_{i=0}^{10}\mbox{پریسیژن}(\mbox{ریکال}={i\اوور 10})
$$

### AP اور IoU

ہم صرف ان ڈیٹیکشنز کو مدنظر رکھیں گے جن کا IoU ایک مخصوص قدر سے زیادہ ہو۔ مثال کے طور پر، PASCAL VOC ڈیٹاسیٹ میں عموماً $\mbox{IoU کی حد} = 0.5$ فرض کی جاتی ہے، جبکہ COCO میں AP کو $\mbox{IoU کی حد}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *تصویر از [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### اوسط اوسط پریسیژن - mAP

آبجیکٹ ڈیٹیکشن کا بنیادی پیمانہ کہلاتا ہے **اوسط اوسط پریسیژن**, یا **mAP**. یہ تمام آبجیکٹ کلاسز پر اوسط نکال کر حاصل کی گئی اوسط پریسیژن کی قدر ہے، اور بعض اوقات اس کا اوسط $\mbox{IoU کی حد}$پر بھی لیا جاتا ہے۔ تفصیل سے، **mAP** کے حساب کا طریقہ بیان کیا گیا ہے
[اس بلاگ پوسٹ میں](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)اور یہ بھی [یہاں، کوڈ کی مثالوں کے ساتھ](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## نان میکسیمم سپریشن

ڈیٹیکٹر عموماً ایک ہی آبجیکٹ کے لیے کئی ایک دوسرے پر منطبق باکسز کی پیش گوئی کرتے ہیں۔ فی آبجیکٹ صرف ایک باکس رکھنے کے لیے تقریباً ہر ڈیٹیکٹر کے آخر میں **نان میکسیمم سپریشن** (NMS):

1. باکسز کو اعتماد کے اسکور کے مطابق ترتیب دیں اور سب سے بہترین باکس رکھیں۔
2. باقی تمام باکسز کو خارج کر دیں جو رکھے گئے باکس کے ساتھ حد سے زیادہ IoU پر منطبق ہوتے ہوں (مثلاً 0.5) —غالباً وہ اسی آبجیکٹ کو بیان کرتے ہیں۔
3. باقی رہ جانے والے باکسز کے ساتھ یہ عمل دہرائیں۔

ایک الگ **اسکور کی حد** کم اعتماد والے باکسز کو ہٹا دیتی ہے۔ یہ دونوں پیرامیٹرز مل کر چھوٹ جانے والے آبجیکٹس اور غلط انتباہات کے درمیان توازن کو کنٹرول کرتے ہیں۔ آپ PyTorch نوٹ بک میں IoU، NMS اور AP خود نافذ کر سکتے ہیں۔ [PyTorch نوٹ بک](ObjectDetectionPyTorch.ipynb).

## آبجیکٹ ڈیٹیکشن کے مختلف طریقے

آبجیکٹ ڈیٹیکشن الگورتھمز کی دو بڑی اقسام ہیں:

* **ریجن پروپوزل نیٹ ورکس** (R-CNN، Fast R-CNN، Faster R-CNN)۔ بنیادی خیال یہ ہے کہ **دلچسپی کے خطے** (ROI) تیار کیے جائیں اور ان پر CNN چلایا جائے تاکہ زیادہ سے زیادہ ایکٹیویشن تلاش کی جا سکے۔ یہ سادہ طریقے سے کچھ ملتا جلتا ہے، سوائے اس کے کہ ROI زیادہ ہوشیار طریقے سے بنائے جاتے ہیں۔ ان طریقوں کا ایک بڑا نقصان یہ ہے کہ یہ سست ہیں، کیونکہ ہمیں تصویر پر CNN کلاسیفائر کے کئی مراحل چلانے پڑتے ہیں۔
* **ایک مرحلے والے** (YOLO، SSD، RetinaNet) طریقوں میں ہم نیٹ ورک کو اس طرح بناتے ہیں کہ وہ ایک ہی مرحلے میں کلاسز اور ROI دونوں کی پیش گوئی کرے۔

### R-CNN: ریجن پر مبنی CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) استعمال کرتا ہے [سلیکٹو سرچ](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) تاکہ ROI خطوں کا ایک درجہ وار ڈھانچا بنایا جا سکے۔ پھر انہیں CNN فیچر ایکسٹریکٹرز اور SVM کلاسیفائرز سے گزارا جاتا ہے تاکہ آبجیکٹ کی کلاس معلوم ہو، جبکہ *باؤنڈنگ باکس* کے نقاط معلوم کرنے کے لیے لینیئر ریگریشن استعمال ہوتی ہے۔ [سرکاری مقالہ](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/ur/rcnn1.cae407020dfb1d1f.webp)

> *تصویر از van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/ur/rcnn2.2d9530bb83516484.webp)

> *تصاویر از [یہ بلاگ](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

یہ طریقہ R-CNN سے ملتا جلتا ہے، لیکن کنولوشن لیئرز لگانے کے بعد خطوں کی نشاندہی کی جاتی ہے۔

![FRCNN](../../../../../translated_images/ur/f-rcnn.3cda6d9bb4188875.webp)

> تصویر از [سرکاری مقالہ](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

اس طریقے کا بنیادی خیال نیورل نیٹ ورک کو ROI کی پیش گوئی کے لیے استعمال کرنا ہے—جسے *ریجن پروپوزل نیٹ ورک*. [مقالہ](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/ur/faster-rcnn.8d46c099b87ef30a.webp)

> تصویر از [سرکاری مقالہ](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: ریجن پر مبنی مکمل کنولوشنل نیٹ ورک

یہ الگورتھم Faster R-CNN سے بھی تیز ہے۔ اس کا بنیادی خیال یہ ہے:

1. ہم ResNet-101 استعمال کرتے ہوئے فیچرز اخذ کرتے ہیں
1. فیچرز کو **پوزیشن حساس اسکور میپ**. کے ذریعے پراسیس کیا جاتا ہے۔ $C$ کلاسز میں ہر آبجیکٹ کو $k\گنا k$ خطوں میں تقسیم کیا جاتا ہے، اور ہم آبجیکٹس کے حصوں کی پیش گوئی کرنے کی تربیت دیتے ہیں۔
1. ہر حصے کے لیے $k\گنا k$ خطوں میں تمام نیٹ ورکس آبجیکٹ کلاسز کے حق میں ووٹ دیتے ہیں، اور سب سے زیادہ ووٹ حاصل کرنے والی کلاس منتخب کی جاتی ہے۔

![r-fcn کی تصویر](../../../../../translated_images/ur/r-fcn.13eb88158b99a3da.webp)

> تصویر از [سرکاری مقالہ](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO ایک حقیقی وقت میں کام کرنے والا، ایک مرحلے کا الگورتھم ہے۔ اس کا بنیادی خیال یہ ہے:

 * تصویر کو $S\گنا S$ خطوں میں تقسیم کیا جاتا ہے
 * ہر خطے کے لیے، **CNN** پیش گوئی کرتا ہے $n$ ممکنہ آبجیکٹس، *باؤنڈنگ باکس کے* نقاط اور *اعتماد کی*=*احتمال* * IoU کی۔

 ![YOLO](../../../../../translated_images/ur/yolo.a2648ec82ee8bb4e.webp)

> تصویر از [سرکاری مقالہ](https://arxiv.org/abs/1506.02640)

### دیگر الگورتھمز

* RetinaNet: [سرکاری مقالہ](https://arxiv.org/abs/1708.02002)
   - [Torchvision میں PyTorch کا نفاذ](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras کا نفاذ](https://github.com/fizyr/keras-retinanet) (تاریخی، مارچ 2023 سے اپ ڈیٹ نہیں ہوا)
   - [RetinaNet کے ساتھ آبجیکٹ ڈیٹیکشن](https://keras.io/examples/vision/retinanet/) Keras Samples میں
* SSD (سنگل شاٹ ڈیٹیکٹر): [سرکاری مقالہ](https://arxiv.org/abs/1512.02325)

### جدید ڈیٹیکٹرز

آبجیکٹ ڈیٹیکشن کا شعبہ تیزی سے آگے بڑھ رہا ہے، اور اوپر بیان کردہ آرکیٹیکچرز آج استعمال ہونے والی تکنیکوں کی بنیاد ہیں:

* ـ **YOLO** خاندان اصل ورژن سے کہیں آگے مسلسل ترقی کرتا رہا ہے (YOLOv2، v3، ... اور برقرار رکھے جانے والے [Ultralytics YOLO](https://docs.ultralytics.com/) ماڈلز)۔ یہ ماڈلز حقیقی وقت کی ایپلی کیشنز میں مقبول ہیں اور Python کی چند ہی سطروں سے آسانی سے استعمال کیے جا سکتے ہیں۔
* **DETR** ([مقالہ](https://arxiv.org/abs/2005.12872)) ایک ٹرانسفارمر استعمال کرتا ہے تاکہ مقررہ سائز کے *مجموعے* کے باکسز کی براہِ راست پیش گوئی کی جا سکے، اس لیے اسے NMS یا ہاتھ سے بنائے گئے ریجن پروپوزلز کی ضرورت نہیں ہوتی۔ پہلے سے تربیت یافتہ DETR ماڈلز دستیاب ہیں [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) لائبریری میں۔
* COCO پر تربیت یافتہ Faster R-CNN، RetinaNet، SSD اور دیگر ڈیٹیکٹرز پہلے سے دستیاب ہیں [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)میں۔ عموماً آپ ایسے ماڈل سے آغاز کریں گے اور اسے اپنے ڈیٹا پر فائن ٹیون کریں گے۔

## ✍️ مشقیں: آبجیکٹ ڈیٹیکشن

درج ذیل نوٹ بکس میں اپنی تعلیم جاری رکھیں:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - ٹائلوں پر مبنی سادہ طریقہ اور Keras میں باؤنڈنگ باکس ریگریشن کا ایک سادہ ماڈل۔
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - IoU، نان میکسیمم سپریشن اور اوسط پریسیژن کو ابتدا سے نافذ کریں، اور پہلے سے تربیت یافتہ آبجیکٹ ڈیٹیکٹر چلائیں `torchvision` ایک حقیقی تصویر پر۔

## نتیجہ

اس سبق میں آپ نے آبجیکٹ ڈیٹیکشن کے مختلف طریقوں کا ایک سرسری جائزہ لیا!

## 🚀 چیلنج

YOLO کے بارے میں یہ مضامین اور نوٹ بکس پڑھیں۔ یہ تاریخی مواد ہیں: ان میں اصل YOLO اور YOLOv2 کا احاطہ کیا گیا ہے اور Keras 2 اور TensorFlow 1 کے دور کا کوڈ استعمال ہوا ہے، جسے 2023 سے اپ ڈیٹ نہیں کیا گیا۔ اس لیے انہیں چلانے کے بجائے تصورات سمجھنے کے لیے پڑھیں۔ خود ڈیٹیکٹر آزمانے کے لیے torchvision کے پہلے سے تربیت یافتہ ماڈلز استعمال کریں [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) یا برقرار رکھے جانے والے [Ultralytics YOLO](https://docs.ultralytics.com/models/) ماڈلز۔

* [اچھی بلاگ پوسٹ](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) جس میں YOLO کی وضاحت ہے (2018)
 * [سرکاری ویب سائٹ](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras کا نفاذ](https://github.com/experiencor/keras-yolo2) (تاریخی، آخری بار مارچ 2023 میں اپ ڈیٹ ہوا), [مرحلہ وار نوٹ بک](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras کا نفاذ](https://github.com/experiencor/keras-yolo2) (تاریخی), [مرحلہ وار نوٹ بک](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [لیکچر کے بعد کا کوئز](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## جائزہ اور خود مطالعہ

* [آبجیکٹ ڈیٹیکشن](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardana کی جانب سے
* [آبجیکٹ ڈیٹیکشن الگورتھمز کا ایک اچھا تقابل](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [آبجیکٹ ڈیٹیکشن کے لیے ڈیپ لرننگ الگورتھمز کا جائزہ](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [بنیادی آبجیکٹ ڈیٹیکشن الگورتھمز کا مرحلہ وار تعارف](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [آبجیکٹ ڈیٹیکشن کے لیے Python میں Faster R-CNN کا نفاذ](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [اسائنمنٹ: آبجیکٹ ڈیٹیکشن](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ڈس کلیمر**:
یہ دستاویز AI ترجمہ سروس [Co-op Translator](https://github.com/Azure/co-op-translator) کے ذریعے ترجمہ کی گئی ہے۔ جبکہ ہم درستگی کے لیے کوشاں ہیں، براہ کرم اس بات سے آگاہ رہیں کہ خودکار ترجمے میں غلطیاں یا عدم درستیاں ہو سکتی ہیں۔ اصل دستاویز اپنے مادری زبان میں مستند ماخذ سمجھی جائے گی۔ حساس معلومات کے لیے پیشہ ور انسانی ترجمہ کی سفارش کی جاتی ہے۔ اس ترجمے کے استعمال سے پیدا ہونے والی کسی بھی غلط فہمی یا غلط تشریح کی ذمہ داری ہم قبول نہیں کرتے۔
<!-- CO-OP TRANSLATOR DISCLAIMER END -->