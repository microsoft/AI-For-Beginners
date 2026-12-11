# 物件偵測

到目前為止，我們處理過的影像分類模型會接收一張影像，並產生一個類別結果，例如在 MNIST 問題中分類為「數字」。不過，在很多情況下，我們不只想知道圖片描繪了物件，還想確定物件的精確位置。這正是 <strong>物件偵測</strong>.

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![物件偵測](../../../../../translated_images/zh-HK/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> 圖片來源： [YOLO v2 網站](https://pjreddie.com/darknet/yolov2/)

## 物件偵測的天真做法

假設我們想在圖片中找出一隻貓，一個非常天真的物件偵測做法如下：

1. 將圖片分割成多個區塊
2. 對每個區塊執行影像分類。
3. 如果某些區塊產生足夠高的啟動值，就可以視為包含目標物件。

![天真的物件偵測](../../../../../translated_images/zh-HK/naive-detection.e7f1ba220ccd08c6.webp)

> *圖片來源： [練習 Notebook](ObjectDetection.ipynb)*

不過，這種做法遠非理想，因為它只能非常粗略地定位物件的邊界框。若要更精確地定位，我們需要執行某種 <strong>回歸</strong> 來預測邊界框的座標，而這需要特定的資料集。

## 物件偵測的回歸

[這篇網誌文章](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) 對偵測形狀作出了很好的淺白介紹。

## 物件偵測資料集

你可能會遇到以下用於此任務的資料集：

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) －20 個類別
* [COCO](http://cocodataset.org/#home) －情境中的常見物件。80 個類別、邊界框及分割遮罩

![COCO](../../../../../translated_images/zh-HK/coco-examples.71bc60380fa6cceb.webp)

## 物件偵測指標

### 交集比聯集

在影像分類中，我們很容易量度演算法的表現；但在物件偵測中，我們需要同時量度類別判斷是否正確，以及推斷出的邊界框位置有多精確。對於後者，我們使用所謂的 <strong>交集比聯集</strong> (IoU)，用來量度兩個框 (或兩個任意區域) 的重疊程度。

![IoU](../../../../../translated_images/zh-HK/iou_equation.9a4751d40fff4e11.webp)

> *圖 2，摘自 [這篇介紹 IoU 的精彩網誌文章](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

概念很簡單：將兩個圖形的交集面積除以它們的聯集面積。對於兩個相同的區域，IoU 會是 1；若兩個區域完全不相交，則會是 0。其他情況下，數值會介乎 0 至 1。我們通常只考慮 IoU 高於某個值的邊界框。

### 平均精確度

假設我們想量度某個物件類別 $C$ 的辨識效果。為了量度效果，我們會使用 <strong>平均精確度</strong> 指標，計算方式如下：

1. 考慮精確率－召回率曲線，它顯示準確率如何隨偵測閾值變化 (由 0 至 1).
2. 視乎閾值而定，我們會在影像中偵測到較多或較少物件，精確率和召回率的數值亦會有所不同。
3. 曲線會如下所示：

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *圖片來源： [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

某個類別的平均精確度 $C$ 就是這條曲線下的面積。更精確地說，召回率軸通常會分成 10 個部分，並對所有這些點的精確率取平均值：

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP 和 IoU

我們只會考慮 IoU 高於某個值的偵測結果。例如，在 PASCAL VOC 資料集中，通常假設 $\mbox{IoU 閾值} = 0.5$ 而在 COCO 中，AP 會以不同的 $\mbox{IoU 閾值}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *圖片來源： [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### 平均精確度均值－mAP

物件偵測的主要指標稱為 <strong>平均精確度均值</strong>, 或 **mAP**. 它是所有物件類別的平均精確度平均值，有時亦會對不同的 $\mbox{IoU 閾值}$取平均。計算 **mAP** 的詳細說明載於
[這篇網誌文章](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)，亦可參閱 [這裏的程式碼範例](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## 非極大值抑制

偵測器通常會為同一個物件預測多個重疊的框。為每個物件只保留一個框，幾乎所有偵測器最後都會執行 <strong>非極大值抑制</strong> (NMS):

1. 按信心分數排序各個框，並保留分數最高的一個。
2. 捨棄所有與保留框重疊，且 IoU 高於閾值的其餘框 (例如 0.5) －它們很可能描述的是同一個物件。
3. 對剩下的框重複上述步驟。

另外的 <strong>分數閾值</strong> 會移除信心度低的框。這兩個參數共同控制漏掉物件與誤報之間的取捨。你可以在 [PyTorch notebook](ObjectDetectionPyTorch.ipynb).

## 不同的物件偵測方法

物件偵測演算法大致分為兩類：

* <strong>區域提議網絡</strong> (R-CNN、Fast R-CNN、Faster R-CNN)。其主要概念是產生 <strong>感興趣區域</strong> (ROI) ，並在這些區域上執行 CNN，找出最高的啟動值。這與天真的做法有點相似，分別在於 ROI 的產生方式更巧妙。這類方法的一個主要缺點是速度慢，因為我們需要對影像多次執行 CNN 分類器。
* <strong>單次通過</strong> (YOLO、SSD、RetinaNet) 方法。在這些架構中，我們設計網絡，讓它在一次通過中同時預測類別和 ROI。

### R-CNN：基於區域的 CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) 使用 [選擇性搜尋](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) 產生 ROI 區域的階層結構，然後將它們傳送至 CNN 特徵提取器和 SVM 分類器，以判斷物件類別，並使用線性回歸來確定 <em>邊界框</em> 座標。 [官方論文](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/zh-HK/rcnn1.cae407020dfb1d1f.webp)

> *圖片來源：van de Sande 等人，ICCV’11*

![RCNN-1](../../../../../translated_images/zh-HK/rcnn2.2d9530bb83516484.webp)

> *圖片來源： [這篇網誌](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN－Fast R-CNN

這種方法與 R-CNN 相似，但會在套用卷積層後才定義區域。

![FRCNN](../../../../../translated_images/zh-HK/f-rcnn.3cda6d9bb4188875.webp)

> 圖片來源： [官方論文](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

這種方法的主要概念是使用神經網絡預測 ROI，也就是所謂的 <em>區域提議網絡</em>. [論文](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/zh-HK/faster-rcnn.8d46c099b87ef30a.webp)

> 圖片來源： [官方論文](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN：基於區域的全卷積網絡

這個演算法甚至比 Faster R-CNN 更快。其主要概念如下：

1. 使用 ResNet-101 提取特徵
1. 特徵會經過 <strong>位置敏感分數圖</strong>. 每個來自 $C$ 個類別的物件都會被劃分為 $k\乘 k$ 個區域，而我們會訓練模型預測物件的各個部分。
1. 對於來自 $k\乘 k$ 個區域的每個部分，所有網絡都會對物件類別投票，並選取得票最多的物件類別。

![r-fcn 圖片](../../../../../translated_images/zh-HK/r-fcn.13eb88158b99a3da.webp)

> 圖片來源： [官方論文](https://arxiv.org/abs/1605.06409)

### YOLO－You Only Look Once

YOLO 是一種即時單次通過演算法。其主要概念如下：

 * 影像會被劃分成 $S\乘 S$ 個區域
 * 對每個區域， **CNN** 會預測 $n$ 個可能的物件、 <em>邊界框</em> 座標及 <em>信心度</em>=<em>機率</em> * IoU。

 ![YOLO](../../../../../translated_images/zh-HK/yolo.a2648ec82ee8bb4e.webp)

> 圖片來源： [官方論文](https://arxiv.org/abs/1506.02640)

### 其他演算法

* RetinaNet： [官方論文](https://arxiv.org/abs/1708.02002)
   - [Torchvision 中的 PyTorch 實作](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras 實作](https://github.com/fizyr/keras-retinanet)
   - [使用 Keras 的 RetinaNet 物件偵測](https://keras.io/examples/vision/retinanet/) Keras 範例中的實作
* SSD (單次拍攝偵測器): [官方論文](https://arxiv.org/abs/1512.02325)

### 現代偵測器

物件偵測是個快速發展的領域，上述架構是現今所用方法的基礎：

* 「 **YOLO** 系列持續演進，遠超最初的版本 (YOLOv2、v3……以及持續維護的 [Ultralytics YOLO](https://docs.ultralytics.com/) 模型)。這些模型在即時應用中很受歡迎，而且只需幾行 Python 程式碼就能輕鬆使用。
* **DETR** ([論文](https://arxiv.org/abs/2005.12872)) 使用 Transformer 直接預測固定大小的 <em>集合</em> ，其中包含各個框，因此不需要 NMS 或人手設計的區域提議。Hugging Face Transformers [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) 程式庫提供預先訓練的 DETR 模型。
* 在 COCO 上訓練的預先訓練 Faster R-CNN、RetinaNet、SSD 及其他偵測器，都可以直接透過 [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)取得。實際上，你通常會先從這類模型着手，再用自己的資料微調模型。

## ✍️ 練習：物件偵測

繼續透過以下 notebook 學習：

* [ObjectDetection.ipynb](ObjectDetection.ipynb) －在 Keras 中實作天真的區塊式方法及簡單的邊界框回歸模型。
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) －從頭實作 IoU、非極大值抑制及平均精確度，並在 `torchvision` 真實影像上執行預先訓練的物件偵測器。

## 總結

在本課中，你快速瀏覽了各種實現物件偵測的方法!

## 🚀 挑戰

閱讀以下有關 YOLO 的文章和 notebook，並親自試用

* [優質網誌文章](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) 介紹 YOLO
 * [官方網站](https://pjreddie.com/darknet/yolo/)
 * Yolo： [Keras 實作](https://github.com/experiencor/keras-yolo2), [逐步教學 notebook](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2： [Keras 實作](https://github.com/experiencor/keras-yolo2), [逐步教學 notebook](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## 複習及自學

* [物件偵測](https://tjmachinelearning.com/lectures/1718/obj/) 作者：Nikhil Sardana
* [物件偵測演算法的優質比較](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [物件偵測深度學習演算法回顧](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [物件偵測基本演算法的逐步介紹](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [以 Python 實作 Faster R-CNN 進行物件偵測](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [作業：物件偵測](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->