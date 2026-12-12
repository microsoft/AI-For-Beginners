# Object Detection

Di image classification models we don talk about so far dey take image and produce one category result, like di class 'number' for one MNIST problem. But for plenty cases, we no just wan know say picture show objects—we wan fit find dia exact location. Na exactly wetin **object detection**.

## [Quiz before lesson](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Object Detection](../../../../../translated_images/pcm/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Image wey come from [YOLO v2 website](https://pjreddie.com/darknet/yolov2/)

## One Simple Way to Do Object Detection

If we wan find cat for one picture, one very simple way to do object detection na dis:

1. Break di picture into plenty small tiles
2. Run image classification on each tile.
3. We fit count tiles wey get activation high enough as tiles wey get di object we dey find.

![Simple Object Detection](../../../../../translated_images/pcm/naive-detection.e7f1ba220ccd08c6.webp)

> *Image wey come from [Exercise Notebook](ObjectDetection.ipynb)*

But dis way no too good, bikos e only let di algorithm find di object's bounding box roughly. To find di location more exactly, we need to run some kind of **regression** to predict di coordinates of bounding boxes—and for dat, we need special datasets.

## Regression for Object Detection

[Dis blog post](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) get one very clear introduction to how to detect shapes.

## Datasets for Object Detection

You fit come across dis datasets for dis task:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 classes
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 classes, bounding boxes and segmentation masks

![COCO](../../../../../translated_images/pcm/coco-examples.71bc60380fa6cceb.webp)

## Object Detection Metrics

### Intersection over Union

For image classification, e easy to measure how well di algorithm dey work. But for object detection, we need to measure both whether di class correct and how exact di predicted bounding box location be. To measure di second one, we use wetin dem call **Intersection over Union** (IoU), wey dey measure how much two boxes (or any two areas) overlap.

![IoU](../../../../../translated_images/pcm/iou_equation.9a4751d40fff4e11.webp)

> *Figure 2 from [dis excellent blog post about IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

Di idea simple: we divide di area wey two shapes share by di area of both shapes together. For two areas wey match exactly, IoU go be 1, but for areas wey no overlap at all, e go be 0. For other cases, e go dey between 0 and 1. Most times, we only consider bounding boxes wey IoU pass one particular value.

### Average Precision

Suppose we wan measure how well di model recognize one class of objects $C$ . To measure am, we use **Average Precision** metrics, wey dem calculate like dis:

1. Look at di Precision-Recall curve wey show accuracy as detection threshold dey change (from 0 go reach 1).
2. As threshold change, di number of objects wey we detect for di image go change, and Precision and Recall go get different values.
3. Di curve go look like dis:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *Image wey come from [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

Di average Precision for one class $C$ na di area wey dey under dis curve. To explain am well, dem usually divide di Recall axis into 10 parts, then average Precision across all dose points:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP and IoU

We go only count detections wey IoU pass one particular value. For example, for PASCAL VOC dataset dem usually use $\mbox{IoU Threshold} = 0.5$ , but for COCO dem measure AP for different values of $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *Image wey come from [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Mean Average Precision - mAP

Di main metric for Object Detection na **Mean Average Precision**, or **mAP**. Na Average Precision wey dem average across all object classes, and sometimes across $\mbox{IoU Threshold}$too. To explain am small, di way to calculate **mAP** dey explained
[for dis blog post](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), and e dey [here too, with code examples](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Non-Maximum Suppression

Detectors usually predict plenty boxes wey overlap for di same object. To keep only one box for each object, almost every detector end with **Non-Maximum Suppression** (NMS):

1. Arrange di boxes by confidence score, then keep di one wey score pass.
2. Remove all di other boxes wey overlap di box wey you keep, with IoU wey pass one threshold (for example, 0.5) —dem most likely dey describe di same object.
3. Do am again with di boxes wey remain.

One separate **score threshold** dey remove boxes wey no get enough confidence. Together, dis two parameters control di balance between objects wey we miss and false alarms. You fit implement IoU, NMS and AP by yourself inside di [PyTorch notebook](ObjectDetectionPyTorch.ipynb).

## Different Ways to Do Object Detection

Object detection algorithms get two broad groups:

* **Region Proposal Networks** (R-CNN, Fast R-CNN, Faster R-CNN). Di main idea na to generate **Regions of Interests** (ROI) then run CNN on dem, to find di highest activation. E resemble di simple method small, but ROIs dey generate in a smarter way. One big problem with dis methods na say dem slow, bikos we need to run di CNN classifier plenty times on di image.
* **One-pass** (YOLO, SSD, RetinaNet) methods. For dis kind architecture, we design di network to predict both classes and ROIs in one pass.

### R-CNN: Region-Based CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) dey use [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) to generate one hierarchical structure of ROI regions. Dem then pass am through CNN feature extractors and SVM classifiers to identify di object class, and linear regression to find di *bounding box* coordinates. [Official Paper](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/pcm/rcnn1.cae407020dfb1d1f.webp)

> *Image wey come from van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/pcm/rcnn2.2d9530bb83516484.webp)

> *Images wey come from [dis blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

Dis method resemble R-CNN, but dem define regions after dem don apply convolution layers.

![FRCNN](../../../../../translated_images/pcm/f-rcnn.3cda6d9bb4188875.webp)

> Image wey come from [di Official Paper](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

Di main idea of dis method na to use neural network to predict ROIs—wetin dem call *Region Proposal Network*. [Paper](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/pcm/faster-rcnn.8d46c099b87ef30a.webp)

> Image wey come from [di official paper](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Region-Based Fully Convolutional Network

Dis algorithm even pass Faster R-CNN for speed. Di main idea na dis:

1. We dey extract features with ResNet-101
1. Dem process di features with **Position-Sensitive Score Map**. Dem divide each object from di $C$ classes into $k\times k$ regions, and we dey train di model to predict parts of objects.
1. For each part from di $k\times k$ regions, all networks vote for object classes, and dem choose di class wey get di highest vote.

![r-fcn image](../../../../../translated_images/pcm/r-fcn.13eb88158b99a3da.webp)

> Image wey come from [official paper](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO na one real-time, one-pass algorithm. Di main idea na dis:

 * Dem divide image into $S\times S$ regions
 * For each region, **CNN** dey predict $n$ possible objects, *bounding box* coordinates and *confidence*=*probability* * IoU.

 ![YOLO](../../../../../translated_images/pcm/yolo.a2648ec82ee8bb4e.webp)

> Image wey come from [official paper](https://arxiv.org/abs/1506.02640)

### Other Algorithms

* RetinaNet: [official paper](https://arxiv.org/abs/1708.02002)
   - [PyTorch Implementation for Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras Implementation](https://github.com/fizyr/keras-retinanet)
   - [Object Detection with RetinaNet](https://keras.io/examples/vision/retinanet/) inside Keras Samples
* SSD (Single Shot Detector): [official paper](https://arxiv.org/abs/1512.02325)

### Modern Detectors

Object detection na one field wey dey change fast, and di architectures we don see above na di foundation for wetin people dey use today:

* Di **YOLO** family don continue to improve plenty pass di first version (YOLOv2, v3, ... and di versions wey dem still dey maintain, like [Ultralytics YOLO](https://docs.ultralytics.com/) models). People dey use dis models plenty for real-time applications, and dem easy to use with just small Python code.
* **DETR** ([paper](https://arxiv.org/abs/2005.12872)) dey use transformer to predict one fixed-size *set* of boxes directly, so e no need NMS or region proposals wey people design by hand. You fit get pretrained DETR models from di [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) library.
* Pretrained Faster R-CNN, RetinaNet, SSD and other detectors wey dem train on COCO dey ready to use from [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). For real work, plenty times you go start with one of dis models, then fine-tune am with your own data.

## ✍️ Exercises: Object Detection

Continue your learning with dis notebooks:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - di simple tile-based method and one basic bounding box regression model for Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - build IoU, non-maximum suppression and Average Precision from scratch, then run one pretrained object detector from `torchvision` on one real image.

## Conclusion

For dis lesson, you don see quick overview of all di different ways we fit do object detection!

## 🚀 Challenge

Read dis articles and notebooks about YOLO, then try dem yourself

* [Good blog post](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) wey explain YOLO
 * [Official site](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras implementation](https://github.com/experiencor/keras-yolo2), [notebook wey show each step](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras implementation](https://github.com/experiencor/keras-yolo2), [notebook wey show each step](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz after lesson](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Review & Self Study

* [Object Detection](https://tjmachinelearning.com/lectures/1718/obj/) by Nikhil Sardana
* [One good comparison of object detection algorithms](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Review of Deep Learning Algorithms for Object Detection](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Step-by-Step Introduction to di Basic Object Detection Algorithms](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [Implementation of Faster R-CNN in Python for Object Detection](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Assignment: Object Detection](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->