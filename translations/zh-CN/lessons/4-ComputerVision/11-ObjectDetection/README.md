# 目标检测

到目前为止，我们接触过的图像分类模型会接收一张图像并输出一个类别结果，例如在 MNIST 问题中输出类别“数字”。然而，在很多情况下，我们不只想知道图片中描绘了什么物体，还希望确定物体的精确位置。这正是 <strong>目标检测</strong>.

## [课前测验](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![目标检测](../../../../../translated_images/zh-CN/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> 图片来自 [YOLO v2 网站](https://pjreddie.com/darknet/yolov2/)

## 一种朴素的目标检测方法

假设我们想在图片中找到一只猫，一种非常朴素的目标检测方法如下：

1. 将图片划分为若干小块
2. 对每个小块运行图像分类。
3. 激活值足够高的小块可视为包含目标物体。

![朴素的目标检测](../../../../../translated_images/zh-CN/naive-detection.e7f1ba220ccd08c6.webp)

> *图片来自 [练习 Notebook](ObjectDetection.ipynb)*

然而，这种方法远非理想，因为它只能非常粗略地定位物体的边界框。要更精确地定位，我们需要运行某种 <strong>回归</strong> 来预测边界框的坐标，而这需要专门的数据集。

## 用于目标检测的回归

[这篇博客文章](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) 对形状检测进行了很好的入门介绍。

## 目标检测数据集

你可能会在这项任务中遇到以下数据集：

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) - 20 个类别
* [COCO](http://cocodataset.org/#home) - Common Objects in Context。80 个类别、边界框和分割掩码

![COCO](../../../../../translated_images/zh-CN/coco-examples.71bc60380fa6cceb.webp)

## 目标检测指标

### 交并比

对于图像分类，衡量算法表现如何很简单；但对于目标检测，我们既要衡量类别是否正确，也要衡量预测的边界框位置是否精确。对于后者，我们使用所谓的 <strong>交并比</strong> (IoU)，用于衡量两个框 (或任意两个区域) 的重叠程度。

![IoU](../../../../../translated_images/zh-CN/iou_equation.9a4751d40fff4e11.webp)

> *图 2，摘自 [这篇关于 IoU 的精彩博客文章](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

思路很简单——用两个图形的交集面积除以它们的并集面积。对于两个完全相同的区域，IoU 为 1；对于完全不相交的区域，IoU 为 0。其他情况下，IoU 的值介于 0 和 1 之间。我们通常只考虑 IoU 高于某个阈值的边界框。

### 平均精度

假设我们想衡量某一类别的物体 $C$ 的识别效果。为此，我们使用 <strong>平均精度</strong> 指标，计算方式如下：

1. 考虑精确率-召回率曲线，它显示了精确率随检测阈值变化的情况 (从 0 到 1).
2. 根据阈值的不同，我们会检测到图像中或多或少的物体，并得到不同的精确率和召回率。
3. 曲线如下所示：

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *图片来自 [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

给定类别的平均精度 $C$ 就是该曲线下的面积。更准确地说，召回率坐标轴通常被划分为 10 个部分，并对所有这些点上的精确率取平均值：

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{精确率}(\mbox{召回率}={i\over10})
$$

### AP 和 IoU

我们只考虑 IoU 高于某个阈值的检测结果。例如，在 PASCAL VOC 数据集中，通常假定 $\mbox{IoU 阈值} = 0.5$ 而在 COCO 中，则会针对不同的 $\mbox{IoU 阈值}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *图片来自 [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### 平均精度均值 - mAP

目标检测的主要指标称为 <strong>平均精度均值</strong>, 或 **mAP**. 它是所有目标类别的平均精度的平均值，有时还会对不同的 $\mbox{IoU 阈值}$取平均。更详细地说，计算 **mAP** 的过程见
[这篇博客文章](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)以及 [这里的代码示例](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## 非极大值抑制

检测器通常会为同一个物体预测多个重叠框。为了给每个物体只保留一个框，几乎所有检测器都会以 <strong>非极大值抑制</strong> (NMS):

1. 按置信度分数对边界框排序，并保留分数最高的框。
2. 丢弃所有与保留框重叠且 IoU 高于阈值的其他框 (例如 0.5) ——它们很可能描述的是同一个物体。
3. 对剩余的框重复此过程。

单独的 <strong>分数阈值</strong> 会移除置信度较低的框。这两个参数共同控制漏检和误报之间的权衡。你可以在 [PyTorch notebook](ObjectDetectionPyTorch.ipynb).

## 不同的目标检测方法

目标检测算法大致分为两类：

* <strong>区域提议网络</strong> (R-CNN、Fast R-CNN、Faster R-CNN)。其主要思路是生成 <strong>感兴趣区域</strong> (ROI) 并在这些区域上运行 CNN，以寻找最大激活值。这与朴素方法有些相似，不同之处在于 ROI 的生成方式更巧妙。这类方法的一个主要缺点是速度慢，因为我们需要在图像上多次运行 CNN 分类器。
* <strong>单阶段</strong> (YOLO、SSD、RetinaNet) 方法。在这些架构中，我们设计网络，让它在一次推理中同时预测类别和 ROI。

### R-CNN：基于区域的 CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) 使用 [选择性搜索](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) 生成 ROI 区域的层次结构，然后将这些区域送入 CNN 特征提取器和 SVM 分类器以确定物体类别，并使用线性回归确定 <em>边界框</em> 坐标。 [官方论文](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/zh-CN/rcnn1.cae407020dfb1d1f.webp)

> *图片来自 van de Sande 等人，ICCV’11*

![RCNN-1](../../../../../translated_images/zh-CN/rcnn2.2d9530bb83516484.webp)

> *图片来自 [这篇博客](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN - Fast R-CNN

这种方法与 R-CNN 类似，但在应用卷积层后才定义区域。

![FRCNN](../../../../../translated_images/zh-CN/f-rcnn.3cda6d9bb4188875.webp)

> 图片来自 [官方论文](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

这种方法的主要思路是使用神经网络预测 ROI，即所谓的 <em>区域提议网络</em>. [论文](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/zh-CN/faster-rcnn.8d46c099b87ef30a.webp)

> 图片来自 [官方论文](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN：基于区域的全卷积网络

这种算法甚至比 Faster R-CNN 更快。其主要思路如下：

1. 使用 ResNet-101 提取特征
1. 特征由 <strong>位置敏感分数图</strong>. 每个属于 $C$ 个类别的物体被划分为 $k\乘以 k$ 个区域，并训练模型预测物体的各个部分。
1. 对于来自 $k\乘以 k$ 个区域的每个部分，所有网络都会对物体类别进行投票，并选择得票最多的物体类别。

![r-fcn 图像](../../../../../translated_images/zh-CN/r-fcn.13eb88158b99a3da.webp)

> 图片来自 [官方论文](https://arxiv.org/abs/1605.06409)

### YOLO - 你只需看一次

YOLO 是一种实时单阶段算法。其主要思路如下：

 * 图像被划分为 $S\乘以 S$ 个区域
 * 对于每个区域， **CNN** 会预测 $n$ 个可能的物体、 <em>边界框</em> 坐标和 <em>置信度</em>=<em>概率</em> * IoU。

 ![YOLO](../../../../../translated_images/zh-CN/yolo.a2648ec82ee8bb4e.webp)

> 图片来自 [官方论文](https://arxiv.org/abs/1506.02640)

### 其他算法

* RetinaNet： [官方论文](https://arxiv.org/abs/1708.02002)
   - [Torchvision 中的 PyTorch 实现](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras 实现](https://github.com/fizyr/keras-retinanet)
   - [使用 RetinaNet 进行目标检测](https://keras.io/examples/vision/retinanet/) 见 Keras 示例
* SSD (单次检测器): [官方论文](https://arxiv.org/abs/1512.02325)

### 现代检测器

目标检测是一个快速发展的领域，上述架构是当今所用方法的基础：

* “ **YOLO** 系列在原始版本之后不断发展 (YOLOv2、v3 等，以及持续维护的 [Ultralytics YOLO](https://docs.ultralytics.com/) 模型)”。这些模型在实时应用中很受欢迎，而且只需几行 Python 代码就能轻松使用。
* **DETR** ([论文](https://arxiv.org/abs/2005.12872)) 使用 Transformer 直接预测固定大小的 <em>集合</em> 中的边界框，因此不需要 NMS 或人工设计的区域提议。Hugging Face Transformers [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) 库中提供了预训练的 DETR 模型。
* 在 COCO 上训练的预训练 Faster R-CNN、RetinaNet、SSD 及其他检测器，均可直接通过 [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)使用。实际应用中，你通常会从这类模型开始，再用自己的数据对其进行微调。

## ✍️ 练习：目标检测

在以下 notebooks 中继续学习：

* [ObjectDetection.ipynb](ObjectDetection.ipynb) - 使用 Keras 实现基于图块的朴素方法和简单的边界框回归模型。
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) - 从头实现 IoU、非极大值抑制和平均精度，并在 `torchvision` 一张真实图像上运行预训练目标检测器。

## 总结

本课快速浏览了实现目标检测的各种方法!

## 🚀 挑战

阅读这些关于 YOLO 的文章和 notebooks，并亲自尝试

* [一篇很好的博客文章](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) 介绍 YOLO
 * [官方网站](https://pjreddie.com/darknet/yolo/)
 * Yolo： [Keras 实现](https://github.com/experiencor/keras-yolo2), [循序渐进的 notebook](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2： [Keras 实现](https://github.com/experiencor/keras-yolo2), [循序渐进的 notebook](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [课后测验](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## 复习与自学

* [目标检测](https://tjmachinelearning.com/lectures/1718/obj/) 作者：Nikhil Sardana
* [目标检测算法的优秀对比](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [目标检测深度学习算法综述](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [基础目标检测算法循序渐进介绍](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [使用 Python 实现 Faster R-CNN 进行目标检测](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [作业：目标检测](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->