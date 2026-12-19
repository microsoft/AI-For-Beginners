# Object Detection

The image classification models we don handle so far dey take image and produce category result, like class 'number' for MNIST problem. But for plenty cases, we no just wan know say picture show objects — we wan fit find their exact location. Na exactly wetin **object detection**.

## [Quiz before lecture](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![Object Detection](../../../../../translated_images/pcm/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> Image from [YOLO v2 web site](https://pjreddie.com/darknet/yolov2/)

## One Simple Way to Do Object Detection

Make we say we wan find cat for picture. One very simple way to do object detection na this:

1. Break the picture into plenty small tiles
2. Run image classification for each tile.
3. Any tile wey get activation high enough fit count as tile wey contain the object we dey find.

![Simple Object Detection](../../../../../translated_images/pcm/naive-detection.e7f1ba220ccd08c6.webp)

> *Image from [Exercise Notebook](ObjectDetection.ipynb)*

But this method no good well-well, because e only allow the algorithm find the object's bounding box roughly. To find am more exactly, we need run some kind of **regression** to predict the coordinates of bounding boxes — and for that, we need special datasets.

## Regression for Object Detection

[This blog post](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) get very clear introduction to how to detect shapes.

## Datasets for Object Detection

You fit come across these datasets for this task:

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 classes
* [COCO](http://cocodataset.org/#home) - Common Objects in Context. 80 classes, bounding boxes and segmentation masks

![COCO](../../../../../translated_images/pcm/coco-examples.71bc60380fa6cceb.webp)

## Object Detection Metrics

### Intersection over Union

For image classification, e easy to measure how well the algorithm dey work. But for object detection, we need measure both whether the class correct and how precise the predicted bounding box location be. For the second one, we dey use wetin dem call **Intersection over Union** (IoU), wey dey measure how much two boxes (or two any kind areas) overlap.

![IoU](../../../../../translated_images/pcm/iou_equation.9a4751d40fff4e11.webp)

> *Figure 2 from [this excellent blog post about IoU](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

The idea simple — we divide the area where the two shapes overlap by the area of their union. For two identical areas, IoU go be 1, but for areas wey no overlap at all, e go be 0. Otherwise, e go dey between 0 and 1. Usually, we only count bounding boxes wey IoU pass one particular value.

### Average Precision

Make we say we wan measure how well the system recognize objects for one class $C$ . To measure am, we dey use **Average Precision** metrics, and na so dem dey calculate am:

1. Look at the Precision-Recall curve wey show accuracy based on detection threshold value (from 0 to 1).
2. Based on the threshold, the image go get more or fewer detected objects, and different precision and recall values.
3. The curve go look like this:

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *Image from [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

The average Precision for one class $C$ na the area under this curve. To explain am better, dem usually divide the Recall axis into 10 parts, then find the average Precision for all the points:

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP and IoU

We go only count detections wey IoU pass one particular value. For example, for PASCAL VOC dataset, dem usually assume say $\mbox{IoU Threshold} = 0.5$ but for COCO dem measure AP for different values of $\mbox{IoU Threshold}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *Image from [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### Mean Average Precision - mAP

The main metric for Object Detection dem dey call **Mean Average Precision**, or **mAP**. Na the Average Precision value averaged across all object classes, and sometimes across $\mbox{IoU Threshold}$too. To explain how dem dey calculate **mAP** well-well, dem describe am
[for this blog post](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3), and also [here with code examples](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## Non-Maximum Suppression

Detectors usually predict plenty boxes wey overlap for the same object. To keep just one box for each object, almost every detector dey finish with **Non-Maximum Suppression** (NMS):

1. Arrange the boxes by confidence score and keep the best one.
2. Remove all the other boxes wey overlap the box we keep, with IoU above one threshold (for example, 0.5) — dem most likely dey describe the same object.
3. Repeat the same thing with the boxes wey remain.

One separate **score threshold** dey remove boxes wey no get much confidence. Together, these two parameters control the balance between objects wey the system miss and false alarms. You fit write IoU, NMS and AP by yourself inside the [PyTorch notebook](ObjectDetectionPyTorch.ipynb).

## Different Object Detection Methods

Object detection algorithms get two broad groups:

* **Region Proposal Networks** (R-CNN, Fast R-CNN, Faster R-CNN). The main idea na to generate **Regions of Interests** (ROI) then run CNN on top of them to find the highest activation. E resemble the simple method small, except say e dey generate ROIs in a smarter way. One big problem with these methods na say dem slow, because we need run plenty CNN classifier passes on the image.
* **One-pass** (YOLO, SSD, RetinaNet) methods. For these architectures, we design the network to predict both classes and ROIs in one pass.

### R-CNN: Region-Based CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) dey use [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) to generate hierarchical arrangement of ROI regions. Dem then pass the regions through CNN feature extractors and SVM-classifiers to find the object class, and use linear regression to find the *bounding box* coordinates. [Official Paper](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/pcm/rcnn1.cae407020dfb1d1f.webp)

> *Image from van de Sande et al. ICCV’11*

![RCNN-1](../../../../../translated_images/pcm/rcnn2.2d9530bb83516484.webp)

> *Images from [this blog](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

This method resemble R-CNN, but dem define the regions after applying convolution layers.

![FRCNN](../../../../../translated_images/pcm/f-rcnn.3cda6d9bb4188875.webp)

> Image from [the Official Paper](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

The main idea for this method na to use neural network to predict ROIs — wetin dem call *Region Proposal Network*. [Paper](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/pcm/faster-rcnn.8d46c099b87ef30a.webp)

> Image from [the official paper](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN: Region-Based Fully Convolutional Network

This algorithm even faster pass Faster R-CNN. The main idea be this:

1. We dey extract features with ResNet-101
1. Dem dey process the features with **Position-Sensitive Score Map**. Dem divide each object from $C$ classes into $k\times k$ regions, and we train the system to predict parts of objects.
1. For each part from $k\times k$ regions, all the networks vote for object classes, and dem select the class wey get the most votes.

![r-fcn image](../../../../../translated_images/pcm/r-fcn.13eb88158b99a3da.webp)

> Image from [official paper](https://arxiv.org/abs/1605.06409)

### YOLO - You Only Look Once

YOLO na real-time algorithm wey dey work in one pass. The main idea be this:

 * Dem divide the image into $S\times S$ regions
 * For each region, **CNN** dey predict $n$ possible objects, *bounding box* coordinates and *confidence*=*probability* * IoU.

 ![YOLO](../../../../../translated_images/pcm/yolo.a2648ec82ee8bb4e.webp)

> Image from [official paper](https://arxiv.org/abs/1506.02640)

### Other Algorithms

* RetinaNet: [official paper](https://arxiv.org/abs/1708.02002)
   - [PyTorch implementation for Torchvision](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras implementation](https://github.com/fizyr/keras-retinanet) (old; dem never update am since March 2023)
   - [Object Detection with RetinaNet](https://keras.io/examples/vision/retinanet/) for Keras Samples
* SSD (Single Shot Detector): [official paper](https://arxiv.org/abs/1512.02325)

### Modern Detectors

Object detection dey change fast, and the architectures above na the foundation for the ones people dey use today:

* The **YOLO** family don continue to develop far beyond the first version (YOLOv2, v3, ... and the versions people still maintain, like [Ultralytics YOLO](https://docs.ultralytics.com/) models). People like these models for real-time applications, and dem easy to use with just a few lines of Python.
* **DETR** ([paper](https://arxiv.org/abs/2005.12872)) dey use transformer to predict fixed-size *set* of boxes directly, so e no need NMS or region proposals wey people design by hand. You fit get pretrained DETR models inside the [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) library.
* You fit get pretrained Faster R-CNN, RetinaNet, SSD and other detectors trained on COCO ready to use inside [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection). For real work, you go often start with this kind model and fine-tune am with your own data.

## ✍️ Exercises: Object Detection

Continue your learning with these notebooks:

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - the simple tile-based method and one basic bounding box regression model for Keras.
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - write IoU, non-maximum suppression and Average Precision from scratch, then run pretrained object detector from `torchvision` on real image.

## Conclusion

For this lesson, you don quickly go through all the different ways to do object detection!

## 🚀 Challenge

Read these articles and notebooks about YOLO. Dem old: dem cover the original YOLO and YOLOv2, and use code from the Keras 2 and TensorFlow 1 time wey nobody don update since 2023. So read them to understand the ideas, no be to run them. If you wan try detector by yourself, use the pretrained torchvision models inside [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) or the version dem still dey maintain, [Ultralytics YOLO](https://docs.ultralytics.com/models/) models.

* [Good blog post](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) wey explain YOLO (2018)
 * [Official site](https://pjreddie.com/darknet/yolo/)
 * Yolo: [Keras implementation](https://github.com/experiencor/keras-yolo2) (old, last update na March 2023), [step-by-step notebook](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2: [Keras implementation](https://github.com/experiencor/keras-yolo2) (old), [step-by-step notebook](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [Quiz after lecture](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## Review & Self Study

* [Object Detection](https://tjmachinelearning.com/lectures/1718/obj/) by Nikhil Sardana
* [Good comparison of object detection algorithms](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [Review of Deep Learning Algorithms for Object Detection](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [Step-by-Step Introduction to the Basic Object Detection Algorithms](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [How dem take implement Faster R-CNN for detecting objects with Python](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [Assignment: Detecting Objects](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->