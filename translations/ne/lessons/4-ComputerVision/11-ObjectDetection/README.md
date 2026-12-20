# वस्तु पहिचान

हामीले अहिलेसम्म हेरेका छवि वर्गीकरण मोडेलहरूले एउटा छवि लिन्छन् र वर्गगत नतिजा दिन्छन्, जस्तै MNIST समस्यामा ‘अङ्क’ वर्ग। तर धेरै अवस्थामा हामीलाई तस्बिरमा वस्तुहरू छन् भनेर मात्र जान्न मन हुँदैन—तिनको ठ्याक्कै स्थान पनि निर्धारण गर्न सक्नुपर्छ। यही नै **वस्तु पहिचान**.

## [पाठअघिको प्रश्नोत्तरी](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![वस्तु पहिचान](../../../../../translated_images/ne/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> तस्बिर स्रोत: [YOLO v2 वेबसाइट](https://pjreddie.com/darknet/yolov2/)

## वस्तु पहिचानको एउटा सरल दृष्टिकोण

यदि हामीले तस्बिरमा बिरालो खोज्न चाह्यौँ भने, वस्तु पहिचानको एउटा निकै सरल उपाय यस्तो हुनेछ:

1. तस्बिरलाई धेरै टाइलहरूमा विभाजन गर्ने
2. प्रत्येक टाइलमा छवि वर्गीकरण चलाउने।
3. पर्याप्त उच्च सक्रियता दिने टाइलहरूमा सम्बन्धित वस्तु छ भनेर मान्न सकिन्छ।

![सरल वस्तु पहिचान](../../../../../translated_images/ne/naive-detection.e7f1ba220ccd08c6.webp)

> *तस्बिर स्रोत: [अभ्यास नोटबुक](ObjectDetection.ipynb)*

तर यो दृष्टिकोण उपयुक्त छैन, किनभने यसले एल्गोरिदमलाई वस्तुको बाउन्डिङ बक्स निकै मोटामोटी रूपमा मात्र पत्ता लगाउन दिन्छ। अझ सटीक स्थान पत्ता लगाउन, हामीले कुनै प्रकारको **प्रतिगमन** बाउन्डिङ बक्सका निर्देशाङ्क अनुमान गर्न चलाउनुपर्छ—र त्यसका लागि हामीलाई विशेष डेटासेटहरू चाहिन्छ।

## वस्तु पहिचानका लागि प्रतिगमन

[यो ब्लग पोस्ट](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) आकृतिहरू पत्ता लगाउनेबारे राम्रो र सहज परिचय दिन्छ।

## वस्तु पहिचानका डेटासेटहरू

यस कार्यका लागि तपाईंले यी डेटासेटहरू भेट्न सक्नुहुन्छ:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - २० वर्गहरू
* [COCO](http://cocodataset.org/#home) - सन्दर्भमा रहेका साझा वस्तुहरू। ८० वर्ग, बाउन्डिङ बक्स र सेग्मेन्टेसन मास्कहरू

![COCO](../../../../../translated_images/ne/coco-examples.71bc60380fa6cceb.webp)

## वस्तु पहिचानका मेट्रिक्स

### प्रतिच्छेदन-अनुपात-सङ्घ

छवि वर्गीकरणमा एल्गोरिदमले कति राम्रो काम गर्छ भनेर मापन गर्न सजिलो हुन्छ, तर वस्तु पहिचानमा वर्ग सही छ कि छैन र अनुमान गरिएको बाउन्डिङ बक्सको स्थान कति सटीक छ—दुवै मापन गर्नुपर्छ। पछिल्लो कुरा मापन गर्न हामी तथाकथित **प्रतिच्छेदन-अनुपात-सङ्घ** (IoU)प्रयोग गर्छौँ, जसले दुईवटा बक्स (वा दुई मनपरी क्षेत्रहरू) कति ओभरल्याप हुन्छन् भन्ने मापन गर्छ।

![IoU](../../../../../translated_images/ne/iou_equation.9a4751d40fff4e11.webp)

> *चित्र २, यहाँबाट [IoU सम्बन्धी यो उत्कृष्ट ब्लग पोस्ट](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

विचार सरल छ—हामी दुई आकृतिको प्रतिच्छेदन क्षेत्रफललाई तिनको सङ्घको क्षेत्रफलले भाग गर्छौँ। दुई समान क्षेत्रका लागि IoU १ हुन्छ, जबकि एकअर्कासँग बिल्कुलै नजोडिएका क्षेत्रका लागि यो ० हुन्छ। अन्य अवस्थामा यसको मान ० देखि १ सम्म हुन्छ। सामान्यतया निश्चित मानभन्दा बढी IoU भएका बाउन्डिङ बक्सहरूलाई मात्र विचार गरिन्छ।

### औसत सटीकता

मानौँ हामी कुनै वस्तु वर्ग $C$ कति राम्रोसँग पहिचान हुन्छ भनेर मापन गर्न चाहन्छौँ। यसको मापन गर्न हामी **औसत सटीकता** मेट्रिक प्रयोग गर्छौँ, जसको गणना यसरी गरिन्छ:

1. सटीकता–रिकल वक्रले पत्ता लगाउने थ्रेसहोल्ड मानअनुसारको सटीकता देखाउँछ भन्ने विचार गर्नुहोस् (० देखि १ सम्म).
2. थ्रेसहोल्डअनुसार छविमा धेरै वा थोरै वस्तुहरू पत्ता लाग्नेछन्, र सटीकता तथा रिकलका मानहरू फरक हुनेछन्।
3. वक्र यस्तो देखिन्छ:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *तस्बिर स्रोत: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

कुनै वर्ग $C$ का लागि औसत सटीकता भनेको यस वक्रमुनिको क्षेत्रफल हो। अझ स्पष्ट रूपमा, रिकल अक्षलाई सामान्यतया १० भागमा विभाजन गरिन्छ र ती सबै बिन्दुमा सटीकताको औसत निकालिन्छ:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP र IoU

हामी निश्चित मानभन्दा बढी IoU भएका पहिचानहरूलाई मात्र विचार गर्नेछौँ। उदाहरणका लागि, PASCAL VOC डेटासेटमा सामान्यतया $\mbox{IoU थ्रेसहोल्ड} = 0.5$ मानिन्छ, जबकि COCO मा AP विभिन्न $\mbox{IoU थ्रेसहोल्ड}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *तस्बिर स्रोत: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### मीन एभरेज प्रेसिजन - mAP

वस्तु पहिचानको मुख्य मेट्रिकलाई **मीन एभरेज प्रेसिजन**, वा **mAP**. भनिन्छ। यो सबै वस्तु वर्गहरूमा औसत गरिएको औसत सटीकताको मान हो, र कहिलेकाहीँ $\mbox{IoU थ्रेसहोल्ड}$माथि पनि औसत गरिन्छ। अझ विस्तृत रूपमा, **mAP** गणना गर्ने प्रक्रिया वर्णन गरिएको छ
[यो ब्लग पोस्टमा](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)र [यहाँ कोडका उदाहरणसहित](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## नन-म्याक्सिमम सप्रेसन

डिटेक्टरहरूले सामान्यतया एउटै वस्तुका लागि एकअर्कासँग ओभरल्याप हुने धेरै बक्सहरू अनुमान गर्छन्। प्रत्येक वस्तुका लागि एउटा मात्र बक्स राख्न, लगभग सबै डिटेक्टरको अन्त्यमा **नन-म्याक्सिमम सप्रेसन** (NMS):

1. बक्सहरूलाई विश्वास स्कोरअनुसार क्रमबद्ध गरी सबैभन्दा राम्रो बक्स राख्नुहोस्।
2. राखिएको बक्ससँग थ्रेसहोल्डभन्दा बढी IoU ले ओभरल्याप हुने बाँकी सबै बक्स हटाउनुहोस् (उदाहरणका लागि ०.५) —तिनले सम्भवतः एउटै वस्तुलाई जनाउँछन्।
3. बाँकी रहेका बक्सहरूमा यही प्रक्रिया दोहोर्‍याउनुहोस्।

छुट्टै **स्कोर थ्रेसहोल्डले** कम विश्वास भएका बक्सहरू हटाउँछ। यी दुई प्यारामिटरले छुटेका वस्तु र गलत पहिचानबीचको सन्तुलन नियन्त्रण गर्छन्। तपाईं IoU, NMS र AP आफैँ कार्यान्वयन गर्न सक्नुहुन्छ [PyTorch नोटबुकमा](ObjectDetectionPyTorch.ipynb).

## वस्तु पहिचानका विभिन्न दृष्टिकोणहरू

वस्तु पहिचानका एल्गोरिदमहरूलाई दुई ठूला वर्गमा बाँड्न सकिन्छ:

* **क्षेत्र प्रस्ताव नेटवर्कहरू** (R-CNN, Fast R-CNN, Faster R-CNN)। यसको मुख्य विचार **चासोका क्षेत्रहरू** (ROI) उत्पन्न गरी तिनमा अधिकतम सक्रियता खोज्न CNN चलाउनु हो। यो सरल दृष्टिकोणसँग केही मिल्दोजुल्दो छ, तर ROI हरू अझ चलाख तरिकाले उत्पन्न गरिन्छन्। यस्ता विधिका प्रमुख कमजोरीमध्ये एउटा तिनको गति कम हुनु हो, किनभने छविमा CNN वर्गीकरणकर्ताका धेरै चरणहरू चलाउनुपर्छ।
* **एक-पास** (YOLO, SSD, RetinaNet) विधिहरू। यी संरचनाहरूमा नेटवर्कलाई एकै पासमा वर्ग र ROI दुवै अनुमान गर्ने गरी बनाइन्छ।

### R-CNN: क्षेत्र-आधारित CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) प्रयोग गर्छ [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) ROI क्षेत्रहरूको पदानुक्रमिक संरचना उत्पन्न गर्न, जसलाई त्यसपछि CNN फिचर एक्स्ट्र्याक्टर र SVM-वर्गीकरणकर्ताहरूबाट गुजारेर वस्तुको वर्ग निर्धारण गरिन्छ, र *बाउन्डिङ बक्सका* निर्देशाङ्क निर्धारण गर्न रेखीय प्रतिगमन प्रयोग गरिन्छ। [आधिकारिक शोधपत्र](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/ne/rcnn1.cae407020dfb1d1f.webp)

> *van de Sande et al. ICCV’11 बाट लिइएको तस्बिर*

![RCNN-1](../../../../../translated_images/ne/rcnn2.2d9530bb83516484.webp)

> *तस्बिरहरू स्रोत: [यो ब्लग](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

यो दृष्टिकोण R-CNN जस्तै छ, तर कन्भोल्युसन तहहरू लागू गरिसकेपछि क्षेत्रहरू परिभाषित गरिन्छन्।

![FRCNN](../../../../../translated_images/ne/f-rcnn.3cda6d9bb4188875.webp)

> तस्बिर स्रोत: [आधिकारिक शोधपत्र](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

यस दृष्टिकोणको मुख्य विचार ROI अनुमान गर्न न्युरल नेटवर्क प्रयोग गर्नु हो—यसलाई तथाकथित *क्षेत्र प्रस्ताव नेटवर्क*. [शोधपत्र](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/ne/faster-rcnn.8d46c099b87ef30a.webp)

> तस्बिर स्रोत: [आधिकारिक शोधपत्र](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: क्षेत्र-आधारित पूर्ण कन्भोल्युसनल नेटवर्क

यो एल्गोरिदम Faster R-CNN भन्दा पनि छिटो छ। यसको मुख्य विचार यस्तो छ:

1. हामी ResNet-101 प्रयोग गरेर फिचर निकाल्छौँ
1. फिचरहरूलाई **स्थान-संवेदनशील स्कोर नक्सा**. प्रत्येक वस्तुलाई $C$ वर्गहरूबाट $k\गुणा k$ क्षेत्रहरूमा विभाजन गरिन्छ, र हामी वस्तुका भागहरू अनुमान गर्न तालिम दिन्छौँ।
1. प्रत्येक भागका लागि $k\गुणा k$ क्षेत्रहरूमा सबै नेटवर्कले वस्तु वर्गका लागि मत दिन्छन्, र सबैभन्दा बढी मत पाएको वस्तु वर्ग चयन गरिन्छ।

![r-fcn तस्बिर](../../../../../translated_images/ne/r-fcn.13eb88158b99a3da.webp)

> तस्बिर स्रोत: [आधिकारिक शोधपत्र](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO वास्तविक समयमा चल्ने एक-पास एल्गोरिदम हो। यसको मुख्य विचार यस्तो छ:

 * छविलाई $S\गुणा S$ क्षेत्रहरूमा विभाजन गरिन्छ
 * प्रत्येक क्षेत्रका लागि, **CNN** ले अनुमान गर्छ $n$ सम्भावित वस्तुहरू, *बाउन्डिङ बक्सका* निर्देशाङ्क र *विश्वास*=*सम्भाव्यता* * IoU।

 ![YOLO](../../../../../translated_images/ne/yolo.a2648ec82ee8bb4e.webp)

> तस्बिर स्रोत: [आधिकारिक शोधपत्र](https://arxiv.org/abs/1506.02640)

### अन्य एल्गोरिदमहरू

* RetinaNet: [आधिकारिक शोधपत्र](https://arxiv.org/abs/1708.02002)
   - [Torchvision मा PyTorch कार्यान्वयन](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras कार्यान्वयन](https://github.com/fizyr/keras-retinanet) (ऐतिहासिक, मार्च २०२३ देखि अद्यावधिक नगरिएको)
   - [RetinaNet मार्फत वस्तु पहिचान](https://keras.io/examples/vision/retinanet/) Keras Samples मा
* SSD (Single Shot Detector): [आधिकारिक शोधपत्र](https://arxiv.org/abs/1512.02325)

### आधुनिक डिटेक्टरहरू

वस्तु पहिचान द्रुत गतिमा अघि बढिरहेको क्षेत्र हो, र माथिका संरचनाहरू आज प्रयोग हुने विधिहरूको आधार हुन्:

* यी **YOLO** परिवारले मूल संस्करणभन्दा धेरै परसम्म विकास गर्न जारी राखेको छ (YOLOv2, v3, ... र निरन्तर मर्मत गरिने [Ultralytics YOLO](https://docs.ultralytics.com/) मोडेलहरू)। यी मोडेलहरू वास्तविक समयका अनुप्रयोगहरूमा लोकप्रिय छन् र Python का केही पङ्क्ति मात्रै प्रयोग गरेर सजिलै चलाउन सकिन्छ।
* **DETR** ([शोधपत्रले](https://arxiv.org/abs/2005.12872)) ट्रान्सफर्मर प्रयोग गरी निश्चित आकारको *समुच्चय* बक्सहरू प्रत्यक्ष रूपमा अनुमान गर्छ, त्यसैले यसलाई NMS वा हातैले डिजाइन गरिएका क्षेत्र प्रस्तावहरू आवश्यक पर्दैन। पूर्वप्रशिक्षित DETR मोडेलहरू उपलब्ध छन् [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) लाइब्रेरीमा।
* COCO मा तालिम गरिएका पूर्वप्रशिक्षित Faster R-CNN, RetinaNet, SSD र अन्य डिटेक्टरहरू तयार रूपमा उपलब्ध छन् [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)मा। व्यवहारमा, तपाईंले प्रायः यस्तो मोडेलबाट सुरु गरेर आफ्नै डेटामा फाइन-ट्युन गर्नुहुनेछ।

## ✍️ अभ्यास: वस्तु पहिचान

यी नोटबुकहरूमा आफ्नो सिकाइ जारी राख्नुहोस्:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - टाइलमा आधारित सरल दृष्टिकोण र Keras मा एउटा सामान्य बाउन्डिङ बक्स प्रतिगमन मोडेल।
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - IoU, नन-म्याक्सिमम सप्रेसन र औसत सटीकता सुरुदेखि कार्यान्वयन गर्नुहोस्, र पूर्वप्रशिक्षित वस्तु डिटेक्टर चलाउनुहोस् `torchvision` वास्तविक छविमा।

## निष्कर्ष

यस पाठमा तपाईंले वस्तु पहिचान गर्ने विभिन्न तरिकाहरूको द्रुत परिचय पाउनुभयो!

## 🚀 चुनौती

YOLO सम्बन्धी यी लेखहरू र नोटबुकहरू पढ्नुहोस्। यी ऐतिहासिक सामग्री हुन्: तिनमा मूल YOLO र YOLOv2 समेटिएका छन् र २०२३ देखि अद्यावधिक नगरिएको Keras 2 तथा TensorFlow 1-कालीन कोड प्रयोग गरिएको छ। त्यसैले तिनलाई चलाउनुभन्दा विचारहरू बुझ्न पढ्नुहोस्। आफैँ डिटेक्टर चलाएर हेर्न, पूर्वप्रशिक्षित torchvision मोडेलहरू प्रयोग गर्नुहोस् [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) वा निरन्तर मर्मत गरिने [Ultralytics YOLO](https://docs.ultralytics.com/models/) मोडेलहरू।

* [राम्रो ब्लग पोस्ट](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) जसमा YOLO को वर्णन गरिएको छ (2018)
 * [आधिकारिक साइट](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras कार्यान्वयन](https://github.com/experiencor/keras-yolo2) (ऐतिहासिक, अन्तिम अद्यावधिक मार्च २०२३), [चरण-दर-चरण नोटबुक](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras कार्यान्वयन](https://github.com/experiencor/keras-yolo2) (ऐतिहासिक), [चरण-दर-चरण नोटबुक](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [पाठपछिको प्रश्नोत्तरी](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## पुनरावलोकन र स्व-अध्ययन

* [वस्तु पहिचान](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardana द्वारा
* [वस्तु पहिचानका एल्गोरिदमहरूको राम्रो तुलना](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [वस्तु पहिचानका लागि डीप लर्निङ एल्गोरिदमहरूको समीक्षा](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [आधारभूत वस्तु पहिचान एल्गोरिदमहरूको चरण-दर-चरण परिचय](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Python मा वस्तु पहिचानका लागि Faster R-CNN को कार्यान्वयन](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [असाइनमेन्ट: वस्तु पहिचान](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
यो दस्तावेज़ AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) प्रयोग गरेर अनुवाद गरिएको हो। हामी सही हुन प्रयास गर्छौं, तर कृपया जानकार हुनुस् कि स्वचालित अनुवादमा त्रुटिहरू वा अशुद्धताहरू हुन सक्छन्। मूल दस्तावेज़ यसको मूल भाषामा आधिकारिक स्रोत मानिनुपर्छ। महत्वपूर्ण जानकारीका लागि व्यावसायिक मानव अनुवाद सिफारिस गरिन्छ। यस अनुवादको प्रयोगबाट उत्पन्न कुनै पनि गलत बुझाइ वा त्रुटिको लागि हामी जिम्मेवार छैनौं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->