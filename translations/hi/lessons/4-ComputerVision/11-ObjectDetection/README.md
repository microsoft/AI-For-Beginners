# वस्तु पहचान

अब तक जिन छवि वर्गीकरण मॉडलों पर हमने चर्चा की है, वे एक छवि लेते थे और वर्ग-संबंधी परिणाम देते थे, जैसे MNIST समस्या में ‘अंक’ वर्ग। हालाँकि, कई मामलों में हम केवल यह जानना नहीं चाहते कि किसी तस्वीर में वस्तुएँ हैं—हम उनका सटीक स्थान निर्धारित करना चाहते हैं। यही **वस्तु पहचान**.

## [व्याख्यान-पूर्व प्रश्नोत्तरी](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![वस्तु पहचान](../../../../../translated_images/hi/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> चित्र स्रोत: [YOLO v2 वेबसाइट](https://pjreddie.com/darknet/yolov2/)

## वस्तु पहचान का एक सरल तरीका

मान लीजिए कि हम किसी तस्वीर में बिल्ली ढूँढ़ना चाहते हैं। वस्तु पहचान का एक बहुत सरल तरीका यह होगा:

1. तस्वीर को कई टाइलों में बाँटें
2. हर टाइल पर छवि वर्गीकरण चलाएँ।
3. जिन टाइलों में सक्रियता पर्याप्त रूप से अधिक हो, उन्हें संबंधित वस्तु वाला माना जा सकता है।

![सरल वस्तु पहचान](../../../../../translated_images/hi/naive-detection.e7f1ba220ccd08c6.webp)

> *चित्र स्रोत: [अभ्यास नोटबुक](ObjectDetection.ipynb)*

हालाँकि, यह तरीका बिल्कुल आदर्श नहीं है, क्योंकि इससे एल्गोरिदम वस्तु के बाउंडिंग बॉक्स का स्थान केवल बहुत मोटे तौर पर बता पाता है। अधिक सटीक स्थान जानने के लिए, हमें किसी प्रकार का **प्रतिगमन** बाउंडिंग बॉक्स के निर्देशांक अनुमानित करने के लिए चलाना होगा—और इसके लिए हमें विशिष्ट डेटासेट चाहिए।

## वस्तु पहचान के लिए प्रतिगमन

[यह ब्लॉग पोस्ट](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) आकृतियों की पहचान का एक बेहतरीन, सरल परिचय देती है।

## वस्तु पहचान के डेटासेट

इस कार्य के लिए आपको ये डेटासेट मिल सकते हैं:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 वर्ग
* [COCO](http://cocodataset.org/#home) - संदर्भ में सामान्य वस्तुएँ। 80 वर्ग, बाउंडिंग बॉक्स और सेगमेंटेशन मास्क

![COCO](../../../../../translated_images/hi/coco-examples.71bc60380fa6cceb.webp)

## वस्तु पहचान के मेट्रिक्स

### प्रतिच्छेदन और संघ का अनुपात

छवि वर्गीकरण में एल्गोरिदम का प्रदर्शन मापना आसान होता है, लेकिन वस्तु पहचान में हमें वर्ग की शुद्धता और अनुमानित बाउंडिंग बॉक्स के स्थान की सटीकता—दोनों मापनी होती हैं। बाद वाले के लिए हम तथाकथित **प्रतिच्छेदन और संघ का अनुपात** (IoU)का उपयोग करते हैं, जो मापता है कि दो बॉक्स (या दो मनमाने क्षेत्र) कितने एक-दूसरे पर चढ़ते हैं।

![IoU](../../../../../translated_images/hi/iou_equation.9a4751d40fff4e11.webp)

> *IoU पर इस बेहतरीन ब्लॉग पोस्ट का चित्र 2 [IoU पर इस बेहतरीन ब्लॉग पोस्ट](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

विचार सरल है—हम दो आकृतियों के प्रतिच्छेदन का क्षेत्रफल उनके संघ के क्षेत्रफल से विभाजित करते हैं। दो समान क्षेत्रों के लिए IoU 1 होगा, जबकि पूरी तरह अलग-अलग क्षेत्रों के लिए यह 0 होगा। अन्यथा इसका मान 0 से 1 के बीच होगा। आम तौर पर हम केवल उन बाउंडिंग बॉक्स पर विचार करते हैं जिनका IoU एक निश्चित मान से अधिक हो।

### औसत सटीकता

मान लीजिए कि हम यह मापना चाहते हैं कि वस्तुओं का कोई दिया गया वर्ग $C$ कितनी अच्छी तरह पहचाना जाता है। इसे मापने के लिए हम **औसत सटीकता** मेट्रिक्स का उपयोग करते हैं, जिसकी गणना इस प्रकार की जाती है:

1. मान लीजिए कि सटीकता-पुनर्प्राप्ति वक्र पहचान की सीमा के मान के आधार पर सटीकता दिखाता है (0 से 1 तक).
2. सीमा के अनुसार, छवि में कम या अधिक वस्तुओं की पहचान होगी और सटीकता तथा पुनर्प्राप्ति के मान अलग-अलग होंगे।
3. वक्र इस तरह दिखेगा:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *चित्र स्रोत: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

किसी दिए गए वर्ग $C$ की औसत सटीकता इस वक्र के नीचे का क्षेत्रफल है। अधिक सटीक रूप से, पुनर्प्राप्ति अक्ष को आम तौर पर 10 भागों में बाँटा जाता है और इन सभी बिंदुओं पर सटीकता का औसत निकाला जाता है:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP और IoU

हम केवल उन्हीं पहचान परिणामों पर विचार करेंगे जिनका IoU एक निश्चित मान से अधिक हो। उदाहरण के लिए, PASCAL VOC डेटासेट में आम तौर पर $\mbox{IoU Threshold} = 0.5$ माना जाता है, जबकि COCO में AP को अलग-अलग $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *चित्र स्रोत: [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### मीन एवरेज प्रिसिजन - mAP

वस्तु पहचान के मुख्य मेट्रिक को कहा जाता है **मीन एवरेज प्रिसिजन**, या **mAP**. यह सभी वस्तु वर्गों में औसत निकाली गई औसत सटीकता का मान है और कभी-कभी इसका औसत $\mbox{IoU Threshold}$पर भी निकाला जाता है। गणना की प्रक्रिया के बारे में अधिक जानकारी **mAP** यहाँ दी गई है
[इस ब्लॉग पोस्ट में](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)और [यहाँ कोड उदाहरणों के साथ](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## नॉन-मैक्सिमम सप्रेशन

डिटेक्टर आम तौर पर एक ही वस्तु के लिए कई एक-दूसरे पर चढ़ते हुए बॉक्स का अनुमान लगाते हैं। हर वस्तु के लिए केवल एक बॉक्स रखने हेतु, लगभग हर डिटेक्टर अंत में **नॉन-मैक्सिमम सप्रेशन** (NMS):

1. बॉक्सों को विश्वास स्कोर के अनुसार क्रमबद्ध करें और सबसे अच्छे बॉक्स को रखें।
2. बाकी सभी बॉक्स हटा दें जो रखे गए बॉक्स के साथ सीमा से अधिक IoU रखते हों (उदाहरण के लिए, 0.5) —संभवतः वे उसी वस्तु का वर्णन करते हैं।
3. बचे हुए बॉक्सों के साथ यह प्रक्रिया दोहराएँ।

एक अलग **स्कोर सीमा** कम विश्वास वाले बॉक्स हटा देती है। साथ मिलकर, ये दोनों पैरामीटर छूटी हुई वस्तुओं और गलत अलार्म के बीच संतुलन नियंत्रित करते हैं। आप IoU, NMS और AP को स्वयं [PyTorch नोटबुक](ObjectDetectionPyTorch.ipynb).

## वस्तु पहचान के अलग-अलग तरीके

वस्तु पहचान के एल्गोरिदम की दो व्यापक श्रेणियाँ हैं:

* **क्षेत्र प्रस्ताव नेटवर्क** (R-CNN, Fast R-CNN, Faster R-CNN)। मुख्य विचार यह है कि **रुचि के क्षेत्र** (ROI) बनाए जाएँ और अधिकतम सक्रियता खोजने के लिए उन पर CNN चलाया जाए। यह सरल तरीके से कुछ मिलता-जुलता है, सिवाय इसके कि ROI अधिक चतुराई से बनाए जाते हैं। ऐसे तरीकों की एक बड़ी कमी यह है कि वे धीमे हैं, क्योंकि हमें पूरी छवि पर CNN वर्गीकारक के कई चरण चलाने पड़ते हैं।
* **एकल-पास** (YOLO, SSD, RetinaNet) विधियों में हम नेटवर्क को इस तरह बनाते हैं कि वह एक ही पास में वर्गों और ROI—दोनों का अनुमान लगाए।

### R-CNN: क्षेत्र-आधारित CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) का उपयोग करता है [सेलेक्टिव सर्च](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) ROI क्षेत्रों की पदानुक्रमित संरचना बनाने के लिए। फिर इन क्षेत्रों को CNN फीचर एक्सट्रैक्टर और SVM वर्गीकारकों से गुज़ारा जाता है ताकि वस्तु वर्ग निर्धारित किया जा सके, और *बाउंडिंग बॉक्स* के निर्देशांक निर्धारित करने के लिए रैखिक प्रतिगमन का उपयोग होता है। [आधिकारिक शोधपत्र](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/hi/rcnn1.cae407020dfb1d1f.webp)

> *van de Sande et al. ICCV’11 से चित्र*

![RCNN-1](../../../../../translated_images/hi/rcnn2.2d9530bb83516484.webp)

> *चित्र स्रोत: [यह ब्लॉग](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

यह तरीका R-CNN जैसा है, लेकिन क्षेत्रों को कन्वोल्यूशन परतें लागू होने के बाद परिभाषित किया जाता है।

![FRCNN](../../../../../translated_images/hi/f-rcnn.3cda6d9bb4188875.webp)

> चित्र स्रोत: [आधिकारिक शोधपत्र](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

इस तरीके का मुख्य विचार ROI का अनुमान लगाने के लिए न्यूरल नेटवर्क का उपयोग करना है—इसे कहते हैं *क्षेत्र प्रस्ताव नेटवर्क*. [शोधपत्र](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/hi/faster-rcnn.8d46c099b87ef30a.webp)

> चित्र स्रोत: [आधिकारिक शोधपत्र](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: क्षेत्र-आधारित पूर्णतः कन्वोल्यूशनल नेटवर्क

यह एल्गोरिदम Faster R-CNN से भी तेज़ है। मुख्य विचार इस प्रकार है:

1. हम ResNet-101 का उपयोग करके फीचर निकालते हैं
1. फीचर को संसाधित किया जाता है **स्थिति-संवेदी स्कोर मैप**. वर्गों की प्रत्येक वस्तु $C$ को बाँटा जाता है $k\गुना k$ क्षेत्रों में, और हम वस्तुओं के हिस्सों का अनुमान लगाने के लिए प्रशिक्षण देते हैं।
1. प्रत्येक हिस्से के लिए $k\गुना k$ क्षेत्रों में, सभी नेटवर्क वस्तु वर्गों के लिए वोट करते हैं और सबसे अधिक वोट पाने वाला वस्तु वर्ग चुना जाता है।

![r-fcn छवि](../../../../../translated_images/hi/r-fcn.13eb88158b99a3da.webp)

> चित्र स्रोत: [आधिकारिक शोधपत्र](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO एक रियल-टाइम, एकल-पास एल्गोरिदम है। इसका मुख्य विचार इस प्रकार है:

 * छवि को बाँटा जाता है $S\गुना S$ क्षेत्रों में
 * हर क्षेत्र के लिए, **CNN** अनुमान लगाता है $n$ संभावित वस्तुओं, *बाउंडिंग बॉक्स के* निर्देशांकों और *विश्वास*=*प्रायिकता का* * IoU का।

 ![YOLO](../../../../../translated_images/hi/yolo.a2648ec82ee8bb4e.webp)

> चित्र स्रोत: [आधिकारिक शोधपत्र](https://arxiv.org/abs/1506.02640)

### अन्य एल्गोरिदम

* RetinaNet: [आधिकारिक शोधपत्र](https://arxiv.org/abs/1708.02002)
   - [Torchvision में PyTorch कार्यान्वयन](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras कार्यान्वयन](https://github.com/fizyr/keras-retinanet) (पुराना; मार्च 2023 से अपडेट नहीं किया गया)
   - [Keras Samples में RetinaNet के साथ वस्तु पहचान](https://keras.io/examples/vision/retinanet/) Keras Samples में
* SSD (सिंगल शॉट डिटेक्टर): [आधिकारिक शोधपत्र](https://arxiv.org/abs/1512.02325)

### आधुनिक डिटेक्टर

वस्तु पहचान का क्षेत्र तेज़ी से आगे बढ़ रहा है, और ऊपर दिए गए आर्किटेक्चर आज उपयोग में आने वाली तकनीकों की नींव हैं:

* यह **YOLO** परिवार मूल संस्करण से बहुत आगे विकसित होता रहा है (YOLOv2, v3, ... और सक्रिय रूप से अनुरक्षित [Ultralytics YOLO](https://docs.ultralytics.com/) मॉडल)। ये मॉडल रियल-टाइम अनुप्रयोगों के लिए लोकप्रिय हैं और Python की कुछ ही पंक्तियों से आसानी से उपयोग किए जा सकते हैं।
* **DETR** ([शोधपत्र](https://arxiv.org/abs/2005.12872)) सीधे निश्चित आकार के *समुच्चय* बॉक्सों का अनुमान लगाने के लिए ट्रांसफॉर्मर का उपयोग करता है, इसलिए इसे NMS या हाथ से बनाए गए क्षेत्र प्रस्तावों की आवश्यकता नहीं होती। पूर्व-प्रशिक्षित DETR मॉडल उपलब्ध हैं [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) लाइब्रेरी में।
* COCO पर प्रशिक्षित पूर्व-प्रशिक्षित Faster R-CNN, RetinaNet, SSD और अन्य डिटेक्टर सीधे उपलब्ध हैं [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)में। व्यवहार में, आप अक्सर ऐसे मॉडल से शुरुआत करेंगे और उसे अपने डेटा पर फ़ाइन-ट्यून करेंगे।

## ✍️ अभ्यास: वस्तु पहचान

इन नोटबुक में आगे सीखें:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - सरल टाइल-आधारित तरीका और Keras में एक साधारण बाउंडिंग बॉक्स प्रतिगमन मॉडल।
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - IoU, नॉन-मैक्सिमम सप्रेशन और औसत सटीकता को शुरू से लागू करें, और एक पूर्व-प्रशिक्षित वस्तु डिटेक्टर चलाएँ `torchvision` किसी वास्तविक छवि पर।

## निष्कर्ष

इस पाठ में आपने वस्तु पहचान करने के विभिन्न तरीकों का एक त्वरित परिचय लिया!

## 🚀 चुनौती

YOLO के बारे में ये लेख और नोटबुक पढ़ें। ये पुराने हैं: इनमें मूल YOLO और YOLOv2 शामिल हैं और Keras 2 तथा TensorFlow 1 दौर का ऐसा कोड इस्तेमाल किया गया है जिसे 2023 के बाद अपडेट नहीं किया गया। इसलिए इन्हें चलाने के बजाय विचारों को समझने के लिए पढ़ें। स्वयं डिटेक्टर आज़माने के लिए, इसमें दिए गए पूर्व-प्रशिक्षित torchvision मॉडल इस्तेमाल करें [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) या सक्रिय रूप से अनुरक्षित [Ultralytics YOLO](https://docs.ultralytics.com/models/) मॉडल।

* [अच्छी ब्लॉग पोस्ट](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) जिसमें YOLO का वर्णन है (2018)
 * [आधिकारिक साइट](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras कार्यान्वयन](https://github.com/experiencor/keras-yolo2) (पुराना; अंतिम अपडेट मार्च 2023 में हुआ), [चरण-दर-चरण नोटबुक](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras कार्यान्वयन](https://github.com/experiencor/keras-yolo2) (पुराना), [चरण-दर-चरण नोटबुक](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [व्याख्यान-पश्चात प्रश्नोत्तरी](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## समीक्षा और स्व-अध्ययन

* [वस्तु पहचान](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardana द्वारा
* [वस्तु पहचान एल्गोरिदम की एक अच्छी तुलना](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [वस्तु पहचान के लिए डीप लर्निंग एल्गोरिदम की समीक्षा](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [मूल वस्तु पहचान एल्गोरिदम का चरण-दर-चरण परिचय](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [वस्तु पहचान के लिए Python में Faster R-CNN का कार्यान्वयन](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [असाइनमेंट: वस्तु पहचान](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**अस्वीकरण**:
इस दस्तावेज़ का अनुवाद AI अनुवाद सेवा [Co-op Translator](https://github.com/Azure/co-op-translator) का उपयोग करके किया गया है। जबकि हम सटीकता के लिए प्रयास करते हैं, कृपया ध्यान दें कि स्वचालित अनुवादों में त्रुटियाँ या अशुद्धियाँ हो सकती हैं। मूल दस्तावेज़ अपनी मूल भाषा में ही प्रामाणिक स्रोत माना जाना चाहिए। महत्वपूर्ण जानकारी के लिए, पेशेवर मानव अनुवाद की सिफारिश की जाती है। इस अनुवाद के उपयोग से उत्पन्न किसी भी गलतफहमी या गलत व्याख्या के लिए हम उत्तरदायी नहीं हैं।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->