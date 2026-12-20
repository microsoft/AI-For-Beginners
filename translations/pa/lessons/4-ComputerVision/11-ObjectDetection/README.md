# ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ

ਹੁਣ ਤੱਕ ਜਿਨ੍ਹਾਂ ਚਿੱਤਰ ਵਰਗੀਕਰਨ ਮਾਡਲਾਂ ਬਾਰੇ ਅਸੀਂ ਸਿੱਖਿਆ ਹੈ, ਉਹ ਇੱਕ ਚਿੱਤਰ ਲੈਂਦੇ ਸਨ ਅਤੇ ਸ਼੍ਰੇਣੀਬੱਧ ਨਤੀਜਾ ਦਿੰਦੇ ਸਨ, ਜਿਵੇਂ MNIST ਸਮੱਸਿਆ ਵਿੱਚ 'ਨੰਬਰ' ਸ਼੍ਰੇਣੀ। ਪਰ ਕਈ ਮਾਮਲਿਆਂ ਵਿੱਚ ਅਸੀਂ ਸਿਰਫ਼ ਇਹ ਨਹੀਂ ਜਾਣਨਾ ਚਾਹੁੰਦੇ ਕਿ ਤਸਵੀਰ ਵਿੱਚ ਵਸਤੂਆਂ ਹਨ—ਅਸੀਂ ਉਨ੍ਹਾਂ ਦੀ ਸਹੀ ਥਾਂ ਪਤਾ ਕਰਨ ਦੇ ਯੋਗ ਹੋਣਾ ਚਾਹੁੰਦੇ ਹਾਂ। ਇਹੀ ਹੈ **ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ**.

## [ਲੈਕਚਰ ਤੋਂ ਪਹਿਲਾਂ ਦੀ ਕਵਿਜ਼](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ](../../../../../translated_images/pa/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> ਤਸਵੀਰ ਦਾ ਸਰੋਤ [YOLO v2 ਦੀ ਵੈੱਬਸਾਈਟ](https://pjreddie.com/darknet/yolov2/)

## ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਲਈ ਇੱਕ ਸਧਾਰਨ ਤਰੀਕਾ

ਮੰਨ ਲਓ ਕਿ ਅਸੀਂ ਕਿਸੇ ਤਸਵੀਰ ਵਿੱਚ ਬਿੱਲੀ ਲੱਭਣਾ ਚਾਹੁੰਦੇ ਹਾਂ। ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਲਈ ਇੱਕ ਬਹੁਤ ਹੀ ਸਧਾਰਨ ਤਰੀਕਾ ਇਹ ਹੋਵੇਗਾ:

1. ਤਸਵੀਰ ਨੂੰ ਕਈ ਟਾਇਲਾਂ ਵਿੱਚ ਵੰਡੋ
2. ਹਰ ਟਾਇਲ ਉੱਤੇ ਚਿੱਤਰ ਵਰਗੀਕਰਨ ਚਲਾਓ।
3. ਜਿਨ੍ਹਾਂ ਟਾਇਲਾਂ ਵਿੱਚ ਐਕਟੀਵੇਸ਼ਨ ਕਾਫ਼ੀ ਉੱਚੀ ਹੋਵੇ, ਉਨ੍ਹਾਂ ਨੂੰ ਸੰਬੰਧਿਤ ਵਸਤੂ ਵਾਲੀਆਂ ਮੰਨਿਆ ਜਾ ਸਕਦਾ ਹੈ।

![ਸਧਾਰਨ ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ](../../../../../translated_images/pa/naive-detection.e7f1ba220ccd08c6.webp)

> *ਤਸਵੀਰ ਦਾ ਸਰੋਤ [ਅਭਿਆਸ ਨੋਟਬੁੱਕ](ObjectDetection.ipynb)*

ਹਾਲਾਂਕਿ, ਇਹ ਤਰੀਕਾ ਆਦਰਸ਼ ਤੋਂ ਕਾਫ਼ੀ ਦੂਰ ਹੈ, ਕਿਉਂਕਿ ਇਸ ਨਾਲ ਐਲਗੋਰਿਦਮ ਵਸਤੂ ਦੇ ਬਾਊਂਡਿੰਗ ਬਾਕਸ ਦੀ ਥਾਂ ਸਿਰਫ਼ ਬਹੁਤ ਅਸਪਸ਼ਟ ਤਰੀਕੇ ਨਾਲ ਦੱਸ ਸਕਦਾ ਹੈ। ਵਧੇਰੇ ਸਟੀਕ ਥਾਂ ਲਈ, ਸਾਨੂੰ ਕਿਸੇ ਕਿਸਮ ਦੀ **ਰੀਗ੍ਰੈਸ਼ਨ** ਚਲਾਉਣੀ ਪਵੇਗੀ, ਤਾਂ ਜੋ ਬਾਊਂਡਿੰਗ ਬਾਕਸਾਂ ਦੇ ਕੋਆਰਡੀਨੇਟਾਂ ਦਾ ਅੰਦਾਜ਼ਾ ਲਗਾਇਆ ਜਾ ਸਕੇ—ਅਤੇ ਇਸ ਲਈ ਸਾਨੂੰ ਖ਼ਾਸ ਡੇਟਾਸੈੱਟਾਂ ਦੀ ਲੋੜ ਹੈ।

## ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਲਈ ਰੀਗ੍ਰੈਸ਼ਨ

[ਇਹ ਬਲੌਗ ਪੋਸਟ](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) ਆਕਾਰਾਂ ਦੀ ਪਛਾਣ ਕਰਨ ਬਾਰੇ ਬਹੁਤ ਵਧੀਆ ਅਤੇ ਆਸਾਨ ਜਾਣ-ਪਛਾਣ ਦਿੰਦੀ ਹੈ।

## ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਲਈ ਡੇਟਾਸੈੱਟ

ਇਸ ਕੰਮ ਲਈ ਤੁਹਾਨੂੰ ਇਹ ਡੇਟਾਸੈੱਟ ਮਿਲ ਸਕਦੇ ਹਨ:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 ਸ਼੍ਰੇਣੀਆਂ
* [COCO](http://cocodataset.org/#home) - ਸੰਦਰਭ ਵਿੱਚ ਆਮ ਵਸਤੂਆਂ। 80 ਸ਼੍ਰੇਣੀਆਂ, ਬਾਊਂਡਿੰਗ ਬਾਕਸ ਅਤੇ ਸੈਗਮੈਂਟੇਸ਼ਨ ਮਾਸਕ

![COCO](../../../../../translated_images/pa/coco-examples.71bc60380fa6cceb.webp)

## ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਦੇ ਮਾਪਦੰਡ

### ਯੂਨੀਅਨ ਉੱਤੇ ਇੰਟਰਸੈਕਸ਼ਨ

ਚਿੱਤਰ ਵਰਗੀਕਰਨ ਵਿੱਚ ਐਲਗੋਰਿਦਮ ਦੀ ਕਾਰਗੁਜ਼ਾਰੀ ਮਾਪਣਾ ਸੌਖਾ ਹੁੰਦਾ ਹੈ, ਪਰ ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਲਈ ਸਾਨੂੰ ਸ਼੍ਰੇਣੀ ਦੀ ਸਹੀ ਪਛਾਣ ਅਤੇ ਅੰਦਾਜ਼ੇ ਨਾਲ ਲਗਾਈ ਗਈ ਬਾਊਂਡਿੰਗ ਬਾਕਸ ਦੀ ਥਾਂ—ਦੋਵਾਂ ਦੀ ਸ਼ੁੱਧਤਾ ਮਾਪਣੀ ਪੈਂਦੀ ਹੈ। ਦੂਜੀ ਚੀਜ਼ ਲਈ ਅਸੀਂ ਅਖੌਤੀ **ਯੂਨੀਅਨ ਉੱਤੇ ਇੰਟਰਸੈਕਸ਼ਨ** (IoU)ਦੀ ਵਰਤੋਂ ਕਰਦੇ ਹਾਂ, ਜੋ ਮਾਪਦਾ ਹੈ ਕਿ ਦੋ ਬਾਕਸ ਕਿੰਨੇ ਕੁ (ਜਾਂ ਕੋਈ ਵੀ ਦੋ ਖੇਤਰ) ਇੱਕ-ਦੂਜੇ ਉੱਤੇ ਚੜ੍ਹਦੇ ਹਨ।

![IoU](../../../../../translated_images/pa/iou_equation.9a4751d40fff4e11.webp)

> *ਚਿੱਤਰ 2 ਦਾ ਸਰੋਤ [IoU ਬਾਰੇ ਇਸ ਸ਼ਾਨਦਾਰ ਬਲੌਗ ਪੋਸਟ ਤੋਂ](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

ਵਿਚਾਰ ਸੌਖਾ ਹੈ—ਅਸੀਂ ਦੋ ਆਕਾਰਾਂ ਦੇ ਸਾਂਝੇ ਖੇਤਰਫਲ ਨੂੰ ਉਨ੍ਹਾਂ ਦੇ ਕੁੱਲ ਮਿਲੇ-ਜੁਲੇ ਖੇਤਰਫਲ ਨਾਲ ਭਾਗ ਦਿੰਦੇ ਹਾਂ। ਦੋ ਇੱਕੋ ਜਿਹੇ ਖੇਤਰਾਂ ਲਈ IoU 1 ਹੋਵੇਗਾ, ਜਦਕਿ ਬਿਲਕੁਲ ਵੱਖਰੇ ਖੇਤਰਾਂ ਲਈ ਇਹ 0 ਹੋਵੇਗਾ। ਹੋਰ ਮਾਮਲਿਆਂ ਵਿੱਚ ਇਹ 0 ਤੋਂ 1 ਤੱਕ ਹੋਵੇਗਾ। ਆਮ ਤੌਰ ਉੱਤੇ ਅਸੀਂ ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਬਾਊਂਡਿੰਗ ਬਾਕਸਾਂ ਨੂੰ ਗਿਣਦੇ ਹਾਂ ਜਿਨ੍ਹਾਂ ਦਾ IoU ਇੱਕ ਨਿਰਧਾਰਤ ਮੁੱਲ ਤੋਂ ਵੱਧ ਹੋਵੇ।

### ਔਸਤ ਸ਼ੁੱਧਤਾ

ਮੰਨ ਲਓ ਕਿ ਅਸੀਂ ਇਹ ਮਾਪਣਾ ਚਾਹੁੰਦੇ ਹਾਂ ਕਿ ਵਸਤੂਆਂ ਦੀ ਦਿੱਤੀ ਹੋਈ ਸ਼੍ਰੇਣੀ $C$ ਨੂੰ ਕਿੰਨੀ ਚੰਗੀ ਤਰ੍ਹਾਂ ਪਛਾਣਿਆ ਜਾਂਦਾ ਹੈ। ਇਸਨੂੰ ਮਾਪਣ ਲਈ ਅਸੀਂ **ਔਸਤ ਸ਼ੁੱਧਤਾ** ਦੇ ਮਾਪਦੰਡ ਵਰਤਦੇ ਹਾਂ, ਜਿਸਦੀ ਗਣਨਾ ਇਸ ਤਰ੍ਹਾਂ ਹੁੰਦੀ ਹੈ:

1. ਧਿਆਨ ਦਿਓ ਕਿ ਪ੍ਰਿਸੀਜ਼ਨ-ਰੀਕਾਲ ਕਰਵ ਡਿਟੈਕਸ਼ਨ ਥ੍ਰੈਸ਼ਹੋਲਡ ਮੁੱਲ ਦੇ ਆਧਾਰ 'ਤੇ ਸ਼ੁੱਧਤਾ ਦਿਖਾਉਂਦਾ ਹੈ (0 ਤੋਂ 1 ਤੱਕ).
2. ਥ੍ਰੈਸ਼ਹੋਲਡ ਦੇ ਆਧਾਰ 'ਤੇ, ਚਿੱਤਰ ਵਿੱਚ ਘੱਟ ਜਾਂ ਵੱਧ ਵਸਤੂਆਂ ਦੀ ਪਛਾਣ ਹੋਵੇਗੀ ਅਤੇ ਪ੍ਰਿਸੀਜ਼ਨ ਤੇ ਰੀਕਾਲ ਦੇ ਮੁੱਲ ਵੀ ਵੱਖਰੇ ਹੋਣਗੇ।
3. ਕਰਵ ਇਸ ਤਰ੍ਹਾਂ ਦਿਖੇਗਾ:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *ਤਸਵੀਰ ਦਾ ਸਰੋਤ [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

ਕਿਸੇ ਦਿੱਤੀ ਸ਼੍ਰੇਣੀ ਲਈ ਔਸਤ ਪ੍ਰਿਸੀਜ਼ਨ $C$ ਇਸ ਕਰਵ ਦੇ ਹੇਠਾਂ ਵਾਲਾ ਖੇਤਰਫਲ ਹੁੰਦਾ ਹੈ। ਹੋਰ ਸਪੱਸ਼ਟ ਤੌਰ 'ਤੇ, ਰੀਕਾਲ ਧੁਰੇ ਨੂੰ ਆਮ ਤੌਰ 'ਤੇ 10 ਹਿੱਸਿਆਂ ਵਿੱਚ ਵੰਡਿਆ ਜਾਂਦਾ ਹੈ ਅਤੇ ਉਨ੍ਹਾਂ ਸਾਰੇ ਬਿੰਦੂਆਂ ਉੱਤੇ ਪ੍ਰਿਸੀਜ਼ਨ ਦਾ ਔਸਤ ਕੱਢਿਆ ਜਾਂਦਾ ਹੈ:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP ਅਤੇ IoU

ਅਸੀਂ ਸਿਰਫ਼ ਉਨ੍ਹਾਂ ਡਿਟੈਕਸ਼ਨਾਂ ਨੂੰ ਗਿਣਾਂਗੇ ਜਿਨ੍ਹਾਂ ਦਾ IoU ਇੱਕ ਨਿਰਧਾਰਤ ਮੁੱਲ ਤੋਂ ਵੱਧ ਹੋਵੇ। ਉਦਾਹਰਨ ਲਈ, PASCAL VOC ਡੇਟਾਸੈੱਟ ਵਿੱਚ ਆਮ ਤੌਰ 'ਤੇ $\mbox{IoU Threshold} = 0.5$ ਮੰਨਿਆ ਜਾਂਦਾ ਹੈ, ਜਦਕਿ COCO ਵਿੱਚ AP ਵੱਖ-ਵੱਖ $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *ਤਸਵੀਰ ਦਾ ਸਰੋਤ [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### ਮੱਧਮਾਨ ਔਸਤ ਸ਼ੁੱਧਤਾ - mAP

ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਲਈ ਮੁੱਖ ਮਾਪਦੰਡ ਨੂੰ ਕਿਹਾ ਜਾਂਦਾ ਹੈ **ਮੱਧਮਾਨ ਔਸਤ ਸ਼ੁੱਧਤਾ**, ਜਾਂ **mAP**. ਇਹ ਸਾਰੀਆਂ ਵਸਤੂ ਸ਼੍ਰੇਣੀਆਂ ਉੱਤੇ ਔਸਤ ਕੱਢੀ ਔਸਤ ਸ਼ੁੱਧਤਾ ਦਾ ਮੁੱਲ ਹੈ, ਅਤੇ ਕਈ ਵਾਰ $\mbox{IoU Threshold}$ਉੱਤੇ ਵੀ ਔਸਤ ਕੱਢੀ ਜਾਂਦੀ ਹੈ। ਹੋਰ ਵਿਸਥਾਰ ਨਾਲ, **mAP** ਦੀ ਗਣਨਾ ਦੀ ਪ੍ਰਕਿਰਿਆ ਦਾ ਵੇਰਵਾ
[ਇਸ ਬਲੌਗ ਪੋਸਟ ਵਿੱਚ](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)ਅਤੇ [ਇੱਥੇ ਕੋਡ ਦੀਆਂ ਉਦਾਹਰਨਾਂ ਸਮੇਤ](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## ਨਾਨ-ਮੈਕਸਿਮਮ ਸਪ੍ਰੈਸ਼ਨ

ਡਿਟੈਕਟਰ ਆਮ ਤੌਰ 'ਤੇ ਇੱਕੋ ਵਸਤੂ ਲਈ ਕਈ ਇੱਕ-ਦੂਜੇ ਉੱਤੇ ਚੜ੍ਹਦੇ ਬਾਕਸਾਂ ਦੀ ਭਵਿੱਖਬਾਣੀ ਕਰਦੇ ਹਨ। ਹਰ ਵਸਤੂ ਲਈ ਸਿਰਫ਼ ਇੱਕ ਬਾਕਸ ਰੱਖਣ ਵਾਸਤੇ, ਲਗਭਗ ਹਰ ਡਿਟੈਕਟਰ ਦੇ ਅੰਤ ਵਿੱਚ **ਨਾਨ-ਮੈਕਸਿਮਮ ਸਪ੍ਰੈਸ਼ਨ** (NMS):

1. ਬਾਕਸਾਂ ਨੂੰ ਭਰੋਸੇ ਦੇ ਸਕੋਰ ਅਨੁਸਾਰ ਕ੍ਰਮਬੱਧ ਕਰੋ ਅਤੇ ਸਭ ਤੋਂ ਵਧੀਆ ਬਾਕਸ ਰੱਖੋ।
2. ਬਾਕੀ ਸਾਰੇ ਬਾਕਸ ਹਟਾ ਦਿਓ ਜੋ ਰੱਖੇ ਗਏ ਬਾਕਸ ਨਾਲ ਥ੍ਰੈਸ਼ਹੋਲਡ ਤੋਂ ਵੱਧ IoU ਰੱਖਦੇ ਹੋਣ (ਜਿਵੇਂ ਕਿ 0.5) - ਸੰਭਵ ਹੈ ਕਿ ਉਹ ਇੱਕੋ ਵਸਤੂ ਦਾ ਵਰਣਨ ਕਰਦੇ ਹੋਣ।
3. ਬਚੇ ਹੋਏ ਬਾਕਸਾਂ ਨਾਲ ਇਹ ਪ੍ਰਕਿਰਿਆ ਦੁਹਰਾਓ।

ਇੱਕ ਵੱਖਰਾ **ਸਕੋਰ ਥ੍ਰੈਸ਼ਹੋਲਡ** ਘੱਟ ਭਰੋਸੇ ਵਾਲੇ ਬਾਕਸ ਹਟਾ ਦਿੰਦਾ ਹੈ। ਇਕੱਠੇ ਹੋ ਕੇ, ਇਹ ਦੋ ਪੈਰਾਮੀਟਰ ਛੁੱਟ ਗਈਆਂ ਵਸਤੂਆਂ ਅਤੇ ਗਲਤ ਅਲਾਰਮਾਂ ਵਿਚਕਾਰ ਸੰਤੁਲਨ ਨਿਰਧਾਰਤ ਕਰਦੇ ਹਨ। ਤੁਸੀਂ IoU, NMS ਅਤੇ AP ਨੂੰ ਆਪਣੇ ਆਪ [PyTorch ਨੋਟਬੁੱਕ](ObjectDetectionPyTorch.ipynb).

## ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਦੇ ਵੱਖ-ਵੱਖ ਤਰੀਕੇ

ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਐਲਗੋਰਿਦਮਾਂ ਦੀਆਂ ਦੋ ਵੱਡੀਆਂ ਕਿਸਮਾਂ ਹਨ:

* **ਰੀਜਨ ਪ੍ਰਪੋਜ਼ਲ ਨੈੱਟਵਰਕ** (R-CNN, Fast R-CNN, Faster R-CNN)। ਮੁੱਖ ਵਿਚਾਰ **ਦਿਲਚਸਪੀ ਵਾਲੇ ਖੇਤਰ** (ROI) ਤਿਆਰ ਕਰਨਾ ਅਤੇ ਉਨ੍ਹਾਂ ਵਿੱਚ ਵੱਧ ਤੋਂ ਵੱਧ ਐਕਟੀਵੇਸ਼ਨ ਲੱਭਣ ਲਈ CNN ਚਲਾਉਣਾ ਹੈ। ਇਹ ਕੁਝ ਹੱਦ ਤੱਕ ਸਧਾਰਨ ਤਰੀਕੇ ਵਰਗਾ ਹੈ, ਫ਼ਰਕ ਸਿਰਫ਼ ਇਹ ਹੈ ਕਿ ROI ਹੋਰ ਸਮਝਦਾਰੀ ਨਾਲ ਬਣਾਏ ਜਾਂਦੇ ਹਨ। ਇਨ੍ਹਾਂ ਤਰੀਕਿਆਂ ਦੀ ਇੱਕ ਵੱਡੀ ਕਮੀ ਇਹ ਹੈ ਕਿ ਇਹ ਹੌਲੇ ਹਨ, ਕਿਉਂਕਿ ਸਾਨੂੰ ਚਿੱਤਰ ਉੱਤੇ CNN ਵਰਗੀਕਰਨ ਦੇ ਕਈ ਪਾਸ ਚਲਾਉਣੇ ਪੈਂਦੇ ਹਨ।
* **ਇੱਕ-ਪਾਸ** (YOLO, SSD, RetinaNet) ਤਰੀਕਿਆਂ ਵਿੱਚ ਅਸੀਂ ਨੈੱਟਵਰਕ ਨੂੰ ਇਸ ਤਰ੍ਹਾਂ ਬਣਾਉਂਦੇ ਹਾਂ ਕਿ ਉਹ ਇੱਕੋ ਪਾਸ ਵਿੱਚ ਸ਼੍ਰੇਣੀਆਂ ਅਤੇ ROI ਦੋਵਾਂ ਦੀ ਭਵਿੱਖਬਾਣੀ ਕਰੇ।

### R-CNN: ਰੀਜਨ-ਅਧਾਰਿਤ CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) ਵਰਤਦਾ ਹੈ [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) ROI ਖੇਤਰਾਂ ਦਾ ਲੜੀਵਾਰ ਢਾਂਚਾ ਬਣਾਉਣ ਲਈ। ਫਿਰ ਇਨ੍ਹਾਂ ਨੂੰ CNN ਫੀਚਰ ਐਕਸਟ੍ਰੈਕਟਰਾਂ ਅਤੇ SVM-ਕਲਾਸੀਫਾਇਰਾਂ ਵਿੱਚੋਂ ਲੰਘਾ ਕੇ ਵਸਤੂ ਦੀ ਸ਼੍ਰੇਣੀ ਪਤਾ ਕੀਤੀ ਜਾਂਦੀ ਹੈ, ਅਤੇ *ਬਾਊਂਡਿੰਗ ਬਾਕਸ* ਦੇ ਕੋਆਰਡੀਨੇਟ ਪਤਾ ਕਰਨ ਲਈ ਲੀਨੀਅਰ ਰੀਗ੍ਰੈਸ਼ਨ ਵਰਤੀ ਜਾਂਦੀ ਹੈ। [ਅਧਿਕਾਰਤ ਪੇਪਰ](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/pa/rcnn1.cae407020dfb1d1f.webp)

> *ਚਿੱਤਰ van de Sande et al. ICCV’11 ਤੋਂ*

![RCNN-1](../../../../../translated_images/pa/rcnn2.2d9530bb83516484.webp)

> *ਚਿੱਤਰਾਂ ਦਾ ਸਰੋਤ [ਇਸ ਬਲੌਗ ਤੋਂ](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

ਇਹ ਤਰੀਕਾ R-CNN ਵਰਗਾ ਹੈ, ਪਰ ਕਨਵੋਲਿਊਸ਼ਨ ਲੇਅਰਾਂ ਲਾਗੂ ਕਰਨ ਤੋਂ ਬਾਅਦ ਖੇਤਰ ਨਿਰਧਾਰਤ ਕੀਤੇ ਜਾਂਦੇ ਹਨ।

![FRCNN](../../../../../translated_images/pa/f-rcnn.3cda6d9bb4188875.webp)

> ਤਸਵੀਰ ਦਾ ਸਰੋਤ [ਅਧਿਕਾਰਤ ਪੇਪਰ](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

ਇਸ ਤਰੀਕੇ ਦਾ ਮੁੱਖ ਵਿਚਾਰ ROI ਦੀ ਭਵਿੱਖਬਾਣੀ ਕਰਨ ਲਈ ਨਿਊਰਲ ਨੈੱਟਵਰਕ ਵਰਤਣਾ ਹੈ—ਜਿਸਨੂੰ ਕਿਹਾ ਜਾਂਦਾ ਹੈ *ਰੀਜਨ ਪ੍ਰਪੋਜ਼ਲ ਨੈੱਟਵਰਕ*. [ਪੇਪਰ](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/pa/faster-rcnn.8d46c099b87ef30a.webp)

> ਤਸਵੀਰ ਦਾ ਸਰੋਤ [ਅਧਿਕਾਰਤ ਪੇਪਰ](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: ਰੀਜਨ-ਅਧਾਰਿਤ ਪੂਰੀ ਤਰ੍ਹਾਂ ਕਨਵੋਲਿਊਸ਼ਨਲ ਨੈੱਟਵਰਕ

ਇਹ ਐਲਗੋਰਿਦਮ Faster R-CNN ਨਾਲੋਂ ਵੀ ਤੇਜ਼ ਹੈ। ਮੁੱਖ ਵਿਚਾਰ ਇਹ ਹੈ:

1. ਅਸੀਂ ResNet-101 ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਫੀਚਰ ਕੱਢਦੇ ਹਾਂ
1. ਫੀਚਰਾਂ ਨੂੰ **ਪੋਜ਼ੀਸ਼ਨ-ਸੈਂਸਿਟਿਵ ਸਕੋਰ ਮੈਪ**. ਦੀ ਹਰ ਵਸਤੂ ਨੂੰ $C$ ਸ਼੍ਰੇਣੀਆਂ ਵਾਲੇ ਹਿੱਸਿਆਂ ਵਿੱਚ ਵੰਡਿਆ ਜਾਂਦਾ ਹੈ $k\ਗੁਣਾ k$ ਖੇਤਰਾਂ ਵਿੱਚ, ਅਤੇ ਅਸੀਂ ਵਸਤੂਆਂ ਦੇ ਹਿੱਸਿਆਂ ਦੀ ਭਵਿੱਖਬਾਣੀ ਕਰਨ ਲਈ ਟ੍ਰੇਨਿੰਗ ਕਰਦੇ ਹਾਂ।
1. ਹਰ ਹਿੱਸੇ ਲਈ $k\ਗੁਣਾ k$ ਖੇਤਰਾਂ ਵਿੱਚ ਸਾਰੇ ਨੈੱਟਵਰਕ ਵਸਤੂ ਦੀਆਂ ਸ਼੍ਰੇਣੀਆਂ ਲਈ ਵੋਟ ਪਾਉਂਦੇ ਹਨ, ਅਤੇ ਸਭ ਤੋਂ ਵੱਧ ਵੋਟਾਂ ਵਾਲੀ ਵਸਤੂ ਸ਼੍ਰੇਣੀ ਚੁਣੀ ਜਾਂਦੀ ਹੈ।

![r-fcn ਚਿੱਤਰ](../../../../../translated_images/pa/r-fcn.13eb88158b99a3da.webp)

> ਤਸਵੀਰ ਦਾ ਸਰੋਤ [ਅਧਿਕਾਰਤ ਪੇਪਰ](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO ਇੱਕ ਰੀਅਲ-ਟਾਈਮ, ਇੱਕ-ਪਾਸ ਐਲਗੋਰਿਦਮ ਹੈ। ਮੁੱਖ ਵਿਚਾਰ ਇਹ ਹੈ:

 * ਚਿੱਤਰ ਨੂੰ ਵੰਡਿਆ ਜਾਂਦਾ ਹੈ $S\ਗੁਣਾ S$ ਖੇਤਰਾਂ ਵਿੱਚ
 * ਹਰ ਖੇਤਰ ਲਈ, **CNN** ਭਵਿੱਖਬਾਣੀ ਕਰਦਾ ਹੈ $n$ ਸੰਭਵ ਵਸਤੂਆਂ, *ਬਾਊਂਡਿੰਗ ਬਾਕਸ* ਦੇ ਕੋਆਰਡੀਨੇਟ ਅਤੇ *ਭਰੋਸੇ ਦੀ*=*ਸੰਭਾਵਨਾ* * IoU।

 ![YOLO](../../../../../translated_images/pa/yolo.a2648ec82ee8bb4e.webp)

> ਤਸਵੀਰ ਦਾ ਸਰੋਤ [ਅਧਿਕਾਰਤ ਪੇਪਰ](https://arxiv.org/abs/1506.02640)

### ਹੋਰ ਐਲਗੋਰਿਦਮ

* RetinaNet: [ਅਧਿਕਾਰਤ ਪੇਪਰ](https://arxiv.org/abs/1708.02002)
   - [Torchvision ਵਿੱਚ PyTorch ਲਾਗੂਕਰਨ](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras ਲਾਗੂਕਰਨ](https://github.com/fizyr/keras-retinanet) (ਪੁਰਾਣਾ; ਮਾਰਚ 2023 ਤੋਂ ਬਾਅਦ ਅੱਪਡੇਟ ਨਹੀਂ ਕੀਤਾ ਗਿਆ)
   - [RetinaNet ਨਾਲ ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ](https://keras.io/examples/vision/retinanet/) Keras Samples ਵਿੱਚ
* SSD (ਸਿੰਗਲ ਸ਼ਾਟ ਡਿਟੈਕਟਰ): [ਅਧਿਕਾਰਤ ਪੇਪਰ](https://arxiv.org/abs/1512.02325)

### ਆਧੁਨਿਕ ਡਿਟੈਕਟਰ

ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਤੇਜ਼ੀ ਨਾਲ ਬਦਲਦਾ ਖੇਤਰ ਹੈ, ਅਤੇ ਉੱਪਰ ਦਿੱਤੇ ਆਰਕੀਟੈਕਚਰ ਅੱਜ ਵਰਤੀਆਂ ਜਾਂਦੀਆਂ ਵਿਧੀਆਂ ਦੀ ਬੁਨਿਆਦ ਹਨ:

* ਦਾ **YOLO** ਪਰਿਵਾਰ ਮੂਲ ਸੰਸਕਰਣ ਤੋਂ ਕਾਫ਼ੀ ਅੱਗੇ ਤੱਕ ਲਗਾਤਾਰ ਵਿਕਸਿਤ ਹੋਇਆ ਹੈ (YOLOv2, v3, ... ਅਤੇ ਸੰਭਾਲੇ ਜਾ ਰਹੇ [Ultralytics YOLO](https://docs.ultralytics.com/) ਮਾਡਲ)। ਇਹ ਮਾਡਲ ਰੀਅਲ-ਟਾਈਮ ਐਪਲੀਕੇਸ਼ਨਾਂ ਲਈ ਪ੍ਰਸਿੱਧ ਹਨ ਅਤੇ Python ਦੀਆਂ ਕੁਝ ਹੀ ਲਾਈਨਾਂ ਨਾਲ ਵਰਤਣੇ ਆਸਾਨ ਹਨ।
* **DETR** ([ਪੇਪਰ](https://arxiv.org/abs/2005.12872)) ਇੱਕ ਟ੍ਰਾਂਸਫਾਰਮਰ ਵਰਤ ਕੇ ਨਿਸ਼ਚਿਤ ਆਕਾਰ ਦੇ *ਸੈੱਟ* ਵਾਲੇ ਬਾਕਸਾਂ ਦੀ ਸਿੱਧੀ ਭਵਿੱਖਬਾਣੀ ਕਰਦਾ ਹੈ, ਇਸ ਲਈ ਇਸਨੂੰ NMS ਜਾਂ ਹੱਥੀਂ ਬਣਾਏ ਰੀਜਨ ਪ੍ਰਪੋਜ਼ਲਾਂ ਦੀ ਲੋੜ ਨਹੀਂ ਹੁੰਦੀ। ਪਹਿਲਾਂ ਤੋਂ ਟ੍ਰੇਨ ਕੀਤੇ DETR ਮਾਡਲ [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) ਲਾਇਬ੍ਰੇਰੀ ਵਿੱਚ ਉਪਲਬਧ ਹਨ।
* COCO ਉੱਤੇ ਟ੍ਰੇਨ ਕੀਤੇ ਪਹਿਲਾਂ ਤੋਂ ਟ੍ਰੇਨ ਕੀਤੇ Faster R-CNN, RetinaNet, SSD ਅਤੇ ਹੋਰ ਡਿਟੈਕਟਰ ਸਿੱਧੇ [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)ਵਿੱਚ ਉਪਲਬਧ ਹਨ। ਅਮਲ ਵਿੱਚ, ਤੁਸੀਂ ਅਕਸਰ ਅਜਿਹੇ ਮਾਡਲ ਨਾਲ ਸ਼ੁਰੂਆਤ ਕਰਕੇ ਇਸਨੂੰ ਆਪਣੇ ਡੇਟਾ ਉੱਤੇ ਫਾਈਨ-ਟਿਊਨ ਕਰੋਗੇ।

## ✍️ ਅਭਿਆਸ: ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ

ਹੇਠ ਲਿਖੀਆਂ ਨੋਟਬੁੱਕਾਂ ਵਿੱਚ ਆਪਣੀ ਸਿੱਖਿਆ ਜਾਰੀ ਰੱਖੋ:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - ਸਧਾਰਨ ਟਾਇਲ-ਅਧਾਰਿਤ ਤਰੀਕਾ ਅਤੇ Keras ਵਿੱਚ ਇੱਕ ਸਧਾਰਨ ਬਾਊਂਡਿੰਗ ਬਾਕਸ ਰੀਗ੍ਰੈਸ਼ਨ ਮਾਡਲ।
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - IoU, ਨਾਨ-ਮੈਕਸਿਮਮ ਸਪ੍ਰੈਸ਼ਨ ਅਤੇ ਔਸਤ ਸ਼ੁੱਧਤਾ ਨੂੰ ਸ਼ੁਰੂ ਤੋਂ ਲਾਗੂ ਕਰੋ, ਅਤੇ ਪਹਿਲਾਂ ਤੋਂ ਟ੍ਰੇਨ ਕੀਤਾ ਆਬਜੈਕਟ ਡਿਟੈਕਟਰ ਚਲਾਓ `torchvision` ਇੱਕ ਅਸਲੀ ਚਿੱਤਰ ਉੱਤੇ।

## ਸਿੱਟਾ

ਇਸ ਪਾਠ ਵਿੱਚ ਤੁਸੀਂ ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਕਰਨ ਦੇ ਵੱਖ-ਵੱਖ ਤਰੀਕਿਆਂ ਦਾ ਸੰਖੇਪ ਦੌਰਾ ਕੀਤਾ!

## 🚀 ਚੁਣੌਤੀ

YOLO ਬਾਰੇ ਇਹ ਲੇਖ ਅਤੇ ਨੋਟਬੁੱਕਾਂ ਪੜ੍ਹੋ। ਇਹ ਪੁਰਾਣੀਆਂ ਹਨ: ਇਨ੍ਹਾਂ ਵਿੱਚ ਮੂਲ YOLO ਅਤੇ YOLOv2 ਬਾਰੇ ਦੱਸਿਆ ਗਿਆ ਹੈ ਅਤੇ Keras 2 ਤੇ TensorFlow 1 ਦੇ ਸਮੇਂ ਦਾ ਕੋਡ ਵਰਤਿਆ ਗਿਆ ਹੈ, ਜਿਸਨੂੰ 2023 ਤੋਂ ਬਾਅਦ ਅੱਪਡੇਟ ਨਹੀਂ ਕੀਤਾ ਗਿਆ। ਇਸ ਲਈ ਇਨ੍ਹਾਂ ਨੂੰ ਚਲਾਉਣ ਦੀ ਬਜਾਏ ਵਿਚਾਰ ਸਮਝਣ ਲਈ ਪੜ੍ਹੋ। ਖੁਦ ਡਿਟੈਕਟਰ ਅਜ਼ਮਾਉਣ ਲਈ, ਪਹਿਲਾਂ ਤੋਂ ਟ੍ਰੇਨ ਕੀਤੇ torchvision ਮਾਡਲ ਵਰਤੋ [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) ਜਾਂ ਸੰਭਾਲੇ ਜਾ ਰਹੇ [Ultralytics YOLO](https://docs.ultralytics.com/models/) ਮਾਡਲ।

* [ਵਧੀਆ ਬਲੌਗ ਪੋਸਟ](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) ਜੋ YOLO ਦਾ ਵੇਰਵਾ ਦਿੰਦੀ ਹੈ (2018)
 * [ਅਧਿਕਾਰਤ ਸਾਈਟ](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras ਲਾਗੂਕਰਨ](https://github.com/experiencor/keras-yolo2) (ਪੁਰਾਣਾ; ਆਖਰੀ ਵਾਰ ਮਾਰਚ 2023 ਵਿੱਚ ਅੱਪਡੇਟ ਕੀਤਾ ਗਿਆ), [ਕਦਮ-ਦਰ-ਕਦਮ ਨੋਟਬੁੱਕ](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras ਲਾਗੂਕਰਨ](https://github.com/experiencor/keras-yolo2) (ਪੁਰਾਣਾ), [ਕਦਮ-ਦਰ-ਕਦਮ ਨੋਟਬੁੱਕ](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [ਲੈਕਚਰ ਤੋਂ ਬਾਅਦ ਦੀ ਕਵਿਜ਼](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## ਦੁਹਰਾਈ ਅਤੇ ਸਵੈ-ਅਧਿਐਨ

* [ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ](https://tjmachinelearning.com/lectures/1718/obj/) Nikhil Sardana ਦੁਆਰਾ
* [ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਐਲਗੋਰਿਦਮਾਂ ਦੀ ਇੱਕ ਵਧੀਆ ਤੁਲਨਾ](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਲਈ ਡੀਪ ਲਰਨਿੰਗ ਐਲਗੋਰਿਦਮਾਂ ਦੀ ਸਮੀਖਿਆ](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [ਬੁਨਿਆਦੀ ਆਬਜੈਕਟ ਡਿਟੈਕਸ਼ਨ ਐਲਗੋਰਿਦਮਾਂ ਦੀ ਕਦਮ-ਦਰ-ਕਦਮ ਜਾਣ-ਪਛਾਣ](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [ਵਸਤੂ ਖੋਜ ਲਈ Python ਵਿੱਚ Faster R-CNN ਦਾ ਲਾਗੂਕਰਨ](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [ਅਸਾਈਨਮੈਂਟ: ਵਸਤੂ ਖੋਜ](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**ਅਸਵੀਕਾਰੋਪਣ**:
ਇਸ ਦਸਤਾਵੇਜ਼ ਦਾ ਅਨੁਵਾਦ ਏਆਈ ਅਨੁਵਾਦ ਸੇਵਾ [Co-op Translator](https://github.com/Azure/co-op-translator) ਦੀ ਵਰਤੋਂ ਕਰਕੇ ਕੀਤਾ ਗਿਆ ਹੈ। ਜਦੋਂ ਕਿ ਅਸੀਂ ਸਹੀਤਾਵਾਂ ਲਈ ਯਤਨਸ਼ੀਲ ਹਾਂ, ਕਿਰਪਾ ਕਰਕੇ ਧਿਆਨ ਰੱਖੋ ਕਿ ਸਵੈਚਾਲਿਤ ਅਨੁਵਾਦਾਂ ਵਿੱਚ ਗਲਤੀਆਂ ਜਾਂ ਅਸਮੱਤਿਆਵਾਂ ਹੋ ਸਕਦੀਆਂ ਹਨ। ਮੂਲ ਦਸਤਾਵੇਜ਼ ਆਪਣੀ ਮੂਲ ਭਾਸ਼ਾ ਵਿੱਚ ਅਧਿਕਾਰਕ ਸਰੋਤ ਮੰਨਿਆ ਜਾਣਾ ਚਾਹੀਦਾ ਹੈ। ਜਰੂਰੀ ਜਾਣਕਾਰੀ ਲਈ, ਪੇਸ਼ੇਵਰ ਮਨੁੱਖੀ ਅਨੁਵਾਦ ਦੀ ਸਿਫ਼ਾਰਸ਼ ਕੀਤੀ ਜਾਂਦੀ ਹੈ। ਅਸੀਂ ਇਸ ਅਨੁਵਾਦ ਦੇ ਉਪਯੋਗ ਤੋਂ ਪੈਦਾ ਹੋਣ ਵਾਲੀਆਂ ਕਿਸੇ ਵੀ ਗਲਤਫਹਿਮੀਆਂ ਜਾਂ ਗਲਤ ਵਿਆਖਿਆਵਾਂ ਲਈ ਜਵਾਬਦੇਹ ਨਹੀਂ ਹਾਂ।
<!-- CO-OP TRANSLATOR DISCLAIMER END -->