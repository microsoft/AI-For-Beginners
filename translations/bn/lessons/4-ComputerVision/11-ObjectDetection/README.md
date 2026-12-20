# অবজেক্ট ডিটেকশন

এ পর্যন্ত আমরা যেসব ছবি শ্রেণিবিন্যাসের মডেল দেখেছি, সেগুলো একটি ছবি ইনপুট নিয়ে শ্রেণিভিত্তিক ফলাফল দিত—যেমন MNIST সমস্যায় ‘সংখ্যা’ শ্রেণি। তবে অনেক ক্ষেত্রেই আমরা শুধু জানতে চাই না যে ছবিতে কোনো বস্তু আছে; আমরা তার সুনির্দিষ্ট অবস্থানও নির্ধারণ করতে চাই। ঠিক এটাই **অবজেক্ট ডিটেকশন**.

## [পাঠের আগের কুইজ](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![অবজেক্ট ডিটেকশন](../../../../../translated_images/bn/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> ছবি: [YOLO v2 ওয়েবসাইট](https://pjreddie.com/darknet/yolov2/)

## অবজেক্ট ডিটেকশনের একটি সরল পদ্ধতি

ধরা যাক, আমরা ছবিতে একটি বিড়াল খুঁজতে চাই। অবজেক্ট ডিটেকশনের একটি খুব সরল পদ্ধতি হতে পারে এমন:

1. ছবিটিকে কয়েকটি টাইল বা খণ্ডে ভাগ করুন
2. প্রতিটি খণ্ডে ছবি শ্রেণিবিন্যাস চালান।
3. যেসব খণ্ডে যথেষ্ট উচ্চ অ্যাক্টিভেশন পাওয়া যায়, সেগুলোতে কাঙ্ক্ষিত বস্তুটি আছে বলে বিবেচনা করা যেতে পারে।

![অবজেক্ট ডিটেকশনের সরল পদ্ধতি](../../../../../translated_images/bn/naive-detection.e7f1ba220ccd08c6.webp)

> *ছবি: [অনুশীলন নোটবুক](ObjectDetection.ipynb)*

তবে এই পদ্ধতি আদর্শ নয়, কারণ এতে অ্যালগরিদমটি বস্তুর বাউন্ডিং বক্সের অবস্থান কেবল খুব অস্পষ্টভাবে নির্ণয় করতে পারে। আরও নির্ভুল অবস্থান পেতে, আমাদের কোনো ধরনের **রিগ্রেশন** চালিয়ে বাউন্ডিং বক্সের স্থানাঙ্ক অনুমান করতে হবে—আর তার জন্য আমাদের নির্দিষ্ট ডেটাসেট দরকার।

## অবজেক্ট ডিটেকশনের জন্য রিগ্রেশন

[এই ব্লগ পোস্টে](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) আকৃতি শনাক্তকরণের একটি সহজবোধ্য পরিচিতি রয়েছে।

## অবজেক্ট ডিটেকশনের ডেটাসেট

এই কাজের জন্য আপনি নিচের ডেটাসেটগুলোর দেখা পেতে পারেন:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - ২০টি শ্রেণি
* [COCO](http://cocodataset.org/#home) - কনটেক্সটে সাধারণ বস্তু। ৮০টি শ্রেণি, বাউন্ডিং বক্স এবং সেগমেন্টেশন মাস্ক

![COCO](../../../../../translated_images/bn/coco-examples.71bc60380fa6cceb.webp)

## অবজেক্ট ডিটেকশনের মেট্রিক

### ইন্টারসেকশন ওভার ইউনিয়ন

ছবি শ্রেণিবিন্যাসের ক্ষেত্রে অ্যালগরিদমের কার্যকারিতা মাপা সহজ হলেও, অবজেক্ট ডিটেকশনে শ্রেণির সঠিকতা এবং অনুমান করা বাউন্ডিং বক্সের অবস্থানের নির্ভুলতা—দুটিই মাপতে হয়। দ্বিতীয়টির জন্য আমরা তথাকথিত **ইন্টারসেকশন ওভার ইউনিয়ন** (IoU)ব্যবহার করি, যা মাপে দুটি বক্স কতটা (অথবা যেকোনো দুটি এলাকা কতটা) একে অপরের ওপর পড়েছে।

![IoU](../../../../../translated_images/bn/iou_equation.9a4751d40fff4e11.webp)

> *চিত্র ২, নেওয়া হয়েছে [IoU নিয়ে এই চমৎকার ব্লগ পোস্ট থেকে](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

ধারণাটি সহজ—দুটি আকৃতির ছেদ এলাকার পরিমাণকে তাদের ইউনিয়ন এলাকার পরিমাণ দিয়ে ভাগ করি। দুটি এলাকা অভিন্ন হলে IoU হবে ১, আর সম্পূর্ণ বিচ্ছিন্ন হলে হবে ০। অন্যথায় এর মান ০ থেকে ১-এর মধ্যে থাকবে। সাধারণত আমরা শুধু সেই বাউন্ডিং বক্সগুলো বিবেচনা করি যেগুলোর IoU একটি নির্দিষ্ট মানের চেয়ে বেশি।

### গড় নির্ভুলতা

ধরা যাক, আমরা জানতে চাই কোনো নির্দিষ্ট শ্রেণির বস্তু কতটা ভালোভাবে $C$ শনাক্ত হচ্ছে। এটি মাপতে আমরা ব্যবহার করি **গড় নির্ভুলতা** মেট্রিক, যা হিসাব করা হয় এভাবে:

1. একটি নির্ণয়-সীমামানের ওপর নির্ভর করে নির্ভুলতা দেখানো Precision-Recall কার্ভটি বিবেচনা করুন (০ থেকে ১).
2. সীমামানের ওপর নির্ভর করে ছবিতে শনাক্ত হওয়া বস্তুর সংখ্যা কমবেশি হবে, এবং Precision ও Recall-এর মানও ভিন্ন হবে।
3. কার্ভটি দেখতে এমন হবে:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *ছবি: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

একটি নির্দিষ্ট শ্রেণির $C$ জন্য গড় Precision হলো এই কার্ভের নিচের ক্ষেত্রফল। আরও নির্দিষ্টভাবে, Recall অক্ষকে সাধারণত ১০টি ভাগে ভাগ করা হয় এবং ওই সব বিন্দুতে Precision-এর গড় নেওয়া হয়:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP এবং IoU

আমরা শুধু সেই শনাক্তকরণগুলো বিবেচনা করব, যেগুলোর IoU একটি নির্দিষ্ট মানের বেশি। উদাহরণস্বরূপ, PASCAL VOC ডেটাসেটে সাধারণত $\mbox{IoU Threshold} = 0.5$ ধরা হয়; অন্যদিকে COCO-তে AP মাপা হয় বিভিন্ন $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *ছবি: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### গড় গড় নির্ভুলতা - mAP

অবজেক্ট ডিটেকশনের প্রধান মেট্রিকটির নাম **গড় গড় নির্ভুলতা**, অথবা **mAP**. এটি হলো সব অবজেক্ট শ্রেণির গড় Average Precision-এর মান, এবং কখনও কখনও বিভিন্ন $\mbox{IoU Threshold}$জুড়েও গড় করা হয়। আরও বিস্তারিতভাবে, **mAP** হিসাবের প্রক্রিয়াটি বর্ণনা করা হয়েছে
[এই ব্লগ পোস্টে](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)এবং আরও [এখানে কোডের উদাহরণসহ](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## নন-ম্যাক্সিমাম সাপ্রেশন

ডিটেক্টরগুলো সাধারণত একই বস্তুর জন্য একাধিক পরস্পর-ওভারল্যাপ করা বক্স অনুমান করে। প্রতি বস্তুর জন্য একটি বক্স রাখতে প্রায় সব ডিটেক্টরের শেষে থাকে **নন-ম্যাক্সিমাম সাপ্রেশন** (NMS):

1. কনফিডেন্স স্কোর অনুসারে বক্সগুলো সাজান এবং সবচেয়ে ভালোটি রাখুন।
2. রাখা বক্সটির সঙ্গে নির্দিষ্ট সীমার চেয়ে বেশি IoU-তে ওভারল্যাপ করা বাকি সব বক্স বাদ দিন (যেমন ০.৫) —সম্ভবত সেগুলো একই বস্তুকে নির্দেশ করে।
3. অবশিষ্ট বক্সগুলো নিয়ে একই প্রক্রিয়া আবার করুন।

একটি আলাদা **স্কোর সীমামান** কম কনফিডেন্সের বক্সগুলো বাদ দেয়। এই দুটি প্যারামিটার একসঙ্গে বাদ পড়া বস্তু ও মিথ্যা শনাক্তকরণের মধ্যে ভারসাম্য নিয়ন্ত্রণ করে। আপনি নিজেই IoU, NMS ও AP প্রয়োগ করতে পারেন [PyTorch নোটবুকে](ObjectDetectionPyTorch.ipynb).

## অবজেক্ট ডিটেকশনের বিভিন্ন পদ্ধতি

অবজেক্ট ডিটেকশন অ্যালগরিদমের দুটি প্রধান শ্রেণি রয়েছে:

* **রিজিয়ন প্রপোজাল নেটওয়ার্ক** (R-CNN, Fast R-CNN, Faster R-CNN)। মূল ধারণাটি হলো তৈরি করা **আগ্রহের অঞ্চল** (ROI) এবং সর্বোচ্চ অ্যাক্টিভেশন খুঁজতে সেগুলোর ওপর CNN চালানো। এটি সরল পদ্ধতির মতোই, তবে এখানে ROI-গুলো আরও বুদ্ধিদীপ্তভাবে তৈরি হয়। এই ধরনের পদ্ধতির অন্যতম প্রধান দুর্বলতা হলো এগুলো ধীর, কারণ ছবির ওপর CNN শ্রেণিবিন্যাসককে অনেকবার চালাতে হয়।
* **এক-ধাপের** (YOLO, SSD, RetinaNet) পদ্ধতিতে নেটওয়ার্ক এমনভাবে তৈরি করা হয়, যাতে একবারেই শ্রেণি এবং ROI—দুটিই অনুমান করে।

### R-CNN: অঞ্চলভিত্তিক CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) ব্যবহার করে [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) ROI অঞ্চলগুলোর একটি স্তরবিন্যস্ত কাঠামো তৈরি করতে। এরপর বস্তুটির শ্রেণি নির্ধারণের জন্য সেগুলো CNN ফিচার এক্সট্র্যাক্টর ও SVM ক্লাসিফায়ারের মধ্য দিয়ে পাঠানো হয়, এবং নির্ধারণ করা হয় *বাউন্ডিং বক্সের* স্থানাঙ্ক। [অফিশিয়াল পেপার](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/bn/rcnn1.cae407020dfb1d1f.webp)

> *van de Sande et al.-এর ICCV’11 পেপার থেকে নেওয়া ছবি*

![RCNN-1](../../../../../translated_images/bn/rcnn2.2d9530bb83516484.webp)

> *ছবিগুলো নেওয়া হয়েছে [এই ব্লগ থেকে](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

এই পদ্ধতিটি R-CNN-এর মতো, তবে কনভলিউশন স্তরগুলো প্রয়োগ করার পর অঞ্চলগুলো নির্ধারণ করা হয়।

![FRCNN](../../../../../translated_images/bn/f-rcnn.3cda6d9bb4188875.webp)

> ছবি: [অফিশিয়াল পেপার](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

এই পদ্ধতির মূল ধারণা হলো ROI অনুমান করতে নিউরাল নেটওয়ার্ক ব্যবহার করা—যাকে বলা হয় *রিজিয়ন প্রপোজাল নেটওয়ার্ক*. [পেপার](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/bn/faster-rcnn.8d46c099b87ef30a.webp)

> ছবি: [অফিশিয়াল পেপার](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: অঞ্চলভিত্তিক সম্পূর্ণ কনভলিউশনাল নেটওয়ার্ক

এই অ্যালগরিদম Faster R-CNN-এর চেয়েও দ্রুত। এর মূল ধারণাটি হলো:

1. আমরা ResNet-101 ব্যবহার করে ফিচার বের করি
1. ফিচারগুলো প্রক্রিয়া করা হয় **অবস্থান-সংবেদনশীল স্কোর ম্যাপ দিয়ে**. প্রতিটি বস্তু $C$ টি শ্রেণিকে ভাগ করা হয় $k\গুণ k$ টি অঞ্চলে, এবং আমরা বস্তুর অংশগুলো অনুমান করার জন্য প্রশিক্ষণ দিই।
1. প্রতিটি অংশের জন্য $k\গুণ k$ টি অঞ্চলের সব নেটওয়ার্ক বস্তু-শ্রেণির পক্ষে ভোট দেয়, এবং সর্বাধিক ভোট পাওয়া শ্রেণিটি বেছে নেওয়া হয়।

![r-fcn ছবি](../../../../../translated_images/bn/r-fcn.13eb88158b99a3da.webp)

> ছবি: [অফিশিয়াল পেপার](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO একটি রিয়েল-টাইম, এক-ধাপের অ্যালগরিদম। এর মূল ধারণাটি হলো:

 * ছবিকে ভাগ করা হয় $S\গুণ S$ টি অঞ্চলে
 * প্রতিটি অঞ্চলের জন্য, **CNN** অনুমান করে $n$ টি সম্ভাব্য বস্তু, *বাউন্ডিং বক্সের* স্থানাঙ্ক এবং *কনফিডেন্স*=*সম্ভাব্যতা* * IoU।

 ![YOLO](../../../../../translated_images/bn/yolo.a2648ec82ee8bb4e.webp)

> ছবি: [অফিশিয়াল পেপার](https://arxiv.org/abs/1506.02640)

### অন্যান্য অ্যালগরিদম

* RetinaNet: [অফিশিয়াল পেপার](https://arxiv.org/abs/1708.02002)
   - [Torchvision-এ PyTorch বাস্তবায়ন](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras বাস্তবায়ন](https://github.com/fizyr/keras-retinanet) (ঐতিহাসিক, মার্চ ২০২৩-এর পর হালনাগাদ করা হয়নি)
   - [Keras Samples-এ RetinaNet দিয়ে অবজেক্ট ডিটেকশন](https://keras.io/examples/vision/retinanet/) Keras Samples-এ
* SSD (Single Shot Detector): [অফিশিয়াল পেপার](https://arxiv.org/abs/1512.02325)

### আধুনিক ডিটেক্টর

অবজেক্ট ডিটেকশন দ্রুত পরিবর্তনশীল একটি ক্ষেত্র, এবং ওপরের আর্কিটেকচারগুলোই বর্তমানে ব্যবহৃত পদ্ধতিগুলোর ভিত্তি:

* এর **YOLO** পরিবারটি মূল সংস্করণের পরও ক্রমাগত বিকশিত হয়েছে (YOLOv2, v3, ... এবং রক্ষণাবেক্ষণ করা [Ultralytics YOLO](https://docs.ultralytics.com/) মডেলগুলোসহ)। এই মডেলগুলো রিয়েল-টাইম অ্যাপ্লিকেশনে জনপ্রিয় এবং মাত্র কয়েক লাইন Python দিয়েই ব্যবহার করা যায়।
* **DETR** ([পেপারটি](https://arxiv.org/abs/2005.12872)) একটি ট্রান্সফরমার ব্যবহার করে নির্দিষ্ট আকারের *সেট* বক্স সরাসরি অনুমান করে, তাই এতে NMS বা হাতে তৈরি করা অঞ্চল প্রস্তাবের দরকার হয় না। আগে থেকে প্রশিক্ষিত DETR মডেল পাওয়া যায় [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) লাইব্রেরিতে।
* COCO-তে প্রশিক্ষিত আগে থেকে প্রশিক্ষিত Faster R-CNN, RetinaNet, SSD এবং অন্যান্য ডিটেক্টর সরাসরিই পাওয়া যায় [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)-এ। বাস্তবে আপনি প্রায়ই এমন একটি মডেল দিয়ে শুরু করে নিজের ডেটায় সেটিকে ফাইন-টিউন করবেন।

## ✍️ অনুশীলন: অবজেক্ট ডিটেকশন

নিচের নোটবুকগুলোতে কাজ করে শেখা চালিয়ে যান:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - Keras-এ টাইলভিত্তিক সরল পদ্ধতি এবং একটি সাধারণ বাউন্ডিং বক্স রিগ্রেশন মডেল।
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - IoU, নন-ম্যাক্সিমাম সাপ্রেশন এবং Average Precision শুরু থেকে প্রয়োগ করুন, এবং একটি আগে থেকে প্রশিক্ষিত অবজেক্ট ডিটেক্টর চালান `torchvision` বাস্তব ছবিতে।

## উপসংহার

এই পাঠে আপনি অবজেক্ট ডিটেকশন করার বিভিন্ন পদ্ধতি সম্পর্কে দ্রুত একটি ধারণা পেয়েছেন!

## 🚀 চ্যালেঞ্জ

YOLO নিয়ে এই নিবন্ধগুলো ও নোটবুকগুলো পড়ুন। এগুলো পুরোনো: এখানে মূল YOLO ও YOLOv2 নিয়ে আলোচনা করা হয়েছে এবং Keras 2 ও TensorFlow 1 যুগের এমন কোড ব্যবহার করা হয়েছে, যা ২০২৩ সালের পর হালনাগাদ হয়নি। তাই এগুলো চালানোর বদলে ধারণাগুলো বোঝার জন্য পড়ুন। নিজে কোনো ডিটেক্টর ব্যবহার করে দেখতে, আগে থেকে প্রশিক্ষিত torchvision মডেল ব্যবহার করুন [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) অথবা রক্ষণাবেক্ষণ করা [Ultralytics YOLO](https://docs.ultralytics.com/models/) মডেলগুলো।

* [ভালো ব্লগ পোস্ট](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) যেখানে YOLO বর্ণনা করা হয়েছে (2018)
 * [অফিশিয়াল সাইট](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras বাস্তবায়ন](https://github.com/experiencor/keras-yolo2) (ঐতিহাসিক, সর্বশেষ হালনাগাদ মার্চ ২০২৩), [ধাপে ধাপে নোটবুক](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras বাস্তবায়ন](https://github.com/experiencor/keras-yolo2) (ঐতিহাসিক), [ধাপে ধাপে নোটবুক](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [পাঠ-পরবর্তী কুইজ](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## পুনরালোচনা ও স্বশিক্ষা

* [অবজেক্ট ডিটেকশন](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardana-এর লেখা
* [অবজেক্ট ডিটেকশন অ্যালগরিদমের একটি ভালো তুলনা](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [অবজেক্ট ডিটেকশনের জন্য ডিপ লার্নিং অ্যালগরিদমের পর্যালোচনা](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [মৌলিক অবজেক্ট ডিটেকশন অ্যালগরিদমের ধাপে ধাপে পরিচিতি](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [অবজেক্ট শনাক্তকরণের জন্য Python-এ Faster R-CNN-এর বাস্তবায়ন](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [অ্যাসাইনমেন্ট: অবজেক্ট শনাক্তকরণ](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**অস্বীকৃতি**:
এই নথিটি AI অনুবাদ পরিষেবা [Co-op Translator](https://github.com/Azure/co-op-translator) ব্যবহার করে অনূদিত হয়েছে। যদিও আমরা শুদ্ধতার জন্য চেষ্টা করি, অনুগ্রহ করে মনে রাখবেন যে স্বয়ংক্রিয় অনুবাদে ত্রুটি বা অসঙ্গতি থাকতে পারে। মূল নথিটি তার স্বভাষায় কর্তৃত্বপূর্ণ উৎস হিসেবে বিবেচিত হওয়া উচিত। গুরুত্বপূর্ণ তথ্যের জন্য পেশাদার মানব অনুবাদ সুপারিশ করা হয়। এই অনুবাদের ব্যবহারে প্রয়োজনীয় ভুল বোঝাবুঝি বা ভুল ব্যাখ্যার জন্য আমরা দায়বদ্ধ নই।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->