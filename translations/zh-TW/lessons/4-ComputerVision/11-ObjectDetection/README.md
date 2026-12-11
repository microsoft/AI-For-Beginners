# 物件偵測

到目前為止，我們處理的影像分類模型會接收一張影像，並產生分類結果，例如在 MNIST 問題中判定類別為「數字」。然而，許多情況下，我們不只想知道圖片中描繪了物件，還希望能確定物件的精確位置。這正是 <strong>物件偵測</strong>.

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![物件偵測](../../../../../translated_images/zh-TW/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> 圖片來源： [YOLO v2 網站](https://pjreddie.com/darknet/yolov2/)

## 物件偵測的簡易方法

假設我們想在圖片中找出一隻貓，一種非常簡易的物件偵測方法如下：

1. 將圖片切分成多個區塊
2. 對每個區塊執行影像分類。
3. 若某些區塊產生的活化值夠高，就可以認為其中包含目標物件。

![簡易物件偵測](../../../../../translated_images/zh-TW/naive-detection.e7f1ba220ccd08c6.webp)

> *圖片來源： [練習筆記本](ObjectDetection.ipynb)*

然而，這種方法並不理想，因為它只能讓演算法非常粗略地定位物件的邊界框。若要更精確地定位，我們需要執行某種 <strong>迴歸</strong> 來預測邊界框的座標，而這需要特定的資料集。

## 物件偵測的迴歸

[這篇部落格文章](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) 以淺顯易懂的方式介紹形狀偵測。

## 物件偵測資料集

你可能會遇到以下用於此任務的資料集：

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) －20 個類別
* [COCO](http://cocodataset.org/#home) －Context 中的常見物件。80 個類別、邊界框與分割遮罩

![COCO](../../../../../translated_images/zh-TW/coco-examples.71bc60380fa6cceb.webp)

## 物件偵測指標

### 交並比

影像分類的演算法表現很容易衡量；但在物件偵測中，我們需要同時衡量類別判斷是否正確，以及推論出的邊界框位置是否精確。對於後者，我們使用所謂的 <strong>交並比</strong> (IoU)，用來衡量兩個框 (或兩個任意區域) 重疊的程度。

![IoU](../../../../../translated_images/zh-TW/iou_equation.9a4751d40fff4e11.webp)

> *圖 2，摘自 [這篇介紹 IoU 的優質部落格文章](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

概念很簡單：將兩個圖形的交集面積除以聯集面積。兩個區域完全相同時，IoU 為 1；兩個區域完全不相交時，IoU 則為 0。其他情況下，IoU 介於 0 到 1 之間。我們通常只考慮 IoU 高於特定值的邊界框。

### 平均精確率

假設我們想衡量某個物件類別 $C$ 的辨識效果。為了衡量此效果，我們使用 <strong>平均精確率</strong> 指標，其計算方式如下：

1. 考慮精確率－召回率曲線，它呈現準確度如何隨偵測閾值變化 (從 0 到 1).
2. 根據閾值的不同，影像中偵測到的物件數量會有所變化，精確率和召回率也會不同。
3. 曲線會如下所示：

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png"/>

> *圖片來源： [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

某個類別的平均精確率 $C$ 就是曲線下方的面積。更精確地說，召回率軸通常會分成 10 個部分，並計算所有這些點的精確率平均值：

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP 與 IoU

我們只會考慮 IoU 高於特定值的偵測結果。例如，在 PASCAL VOC 資料集中，通常假設 $\mbox{IoU 閾值} = 0.5$ 而在 COCO 中，AP 則會針對不同的 $\mbox{IoU 閾值}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png"/>

> *圖片來源： [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### 平均精確率均值－mAP

物件偵測的主要指標稱為 <strong>平均精確率均值</strong>, 或 **mAP**. 它是所有物件類別的平均精確率平均值，有時也會再對 $\mbox{IoU 閾值}$取平均。更詳細地說，計算 **mAP** 的流程說明見
[這篇部落格文章](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)，也可參閱 [這裡的程式碼範例](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## 非極大值抑制

偵測器通常會為同一個物件預測出多個重疊的框。為了讓每個物件只保留一個框，幾乎所有偵測器最後都會執行 <strong>非極大值抑制</strong> (NMS):

1. 依信心分數排序所有框，並保留分數最高的框。
2. 捨棄所有與保留框重疊程度高於閾值的其他框 (例如 0.5) －它們很可能描述的是同一個物件。
3. 對剩下的框重複上述步驟。

另外的 <strong>分數閾值</strong> 會移除信心度較低的框。這兩個參數共同控制漏檢物件與誤報之間的取捨。你可以在 [PyTorch 筆記本](ObjectDetectionPyTorch.ipynb).

## 不同的物件偵測方法

物件偵測演算法大致分為兩類：

* <strong>區域提議網路</strong> (R-CNN、Fast R-CNN、Faster R-CNN)。核心概念是產生 <strong>感興趣區域</strong> (ROI) ，並對這些區域執行 CNN，尋找最高活化值。這有點類似簡易方法，不同之處在於 ROI 的產生方式更聰明。這類方法的主要缺點之一是速度慢，因為我們需要對影像多次執行 CNN 分類器。
* <strong>單次偵測</strong> (YOLO、SSD、RetinaNet) 方法。這些架構會設計網路，讓它在單次運算中同時預測類別與 ROI。

### R-CNN：基於區域的 CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) 使用 [選擇性搜尋](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) 來產生 ROI 區域的階層結構，接著將這些區域輸入 CNN 特徵提取器與 SVM 分類器，以判定物件類別，並使用線性迴歸來判定 <em>邊界框</em> 座標。 [官方論文](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/zh-TW/rcnn1.cae407020dfb1d1f.webp)

> *圖片來源：van de Sande 等人，ICCV’11*

![RCNN-1](../../../../../translated_images/zh-TW/rcnn2.2d9530bb83516484.webp)

> *圖片來源： [這篇部落格文章](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN－Fast R-CNN

此方法與 R-CNN 類似，但會在套用卷積層之後定義區域。

![FRCNN](../../../../../translated_images/zh-TW/f-rcnn.3cda6d9bb4188875.webp)

> 圖片來源： [官方論文](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

此方法的核心概念是使用神經網路來預測 ROI，也就是所謂的 <em>區域提議網路</em>. [論文](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/zh-TW/faster-rcnn.8d46c099b87ef30a.webp)

> 圖片來源： [官方論文](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN：基於區域的全卷積網路

此演算法甚至比 Faster R-CNN 更快。核心概念如下：

1. 使用 ResNet-101 擷取特徵
1. 特徵會經過 <strong>位置敏感分數圖</strong>. 每個物件的 $C$ 個類別會分成 $k\乘以 k$ 個區域，並訓練模型預測物件的各個部分。
1. 對於每個部分，在 $k\乘以 k$ 個區域中，所有網路都會對物件類別投票，並選擇得票數最高的物件類別。

![r-fcn 圖片](../../../../../translated_images/zh-TW/r-fcn.13eb88158b99a3da.webp)

> 圖片來源： [官方論文](https://arxiv.org/abs/1605.06409)

### YOLO－You Only Look Once

YOLO 是一種即時單次偵測演算法。核心概念如下：

 * 將影像切分成 $S\乘以 S$ 個區域
 * 對每個區域， **CNN** 會預測 $n$ 個可能的物件、 <em>邊界框</em> 座標以及 <em>信心度</em>=<em>機率</em> * IoU。

 ![YOLO](../../../../../translated_images/zh-TW/yolo.a2648ec82ee8bb4e.webp)

> 圖片來源： [官方論文](https://arxiv.org/abs/1506.02640)

### 其他演算法

* RetinaNet： [官方論文](https://arxiv.org/abs/1708.02002)
   - [Torchvision 中的 PyTorch 實作](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras 實作](https://github.com/fizyr/keras-retinanet)
   - [使用 RetinaNet 進行物件偵測](https://keras.io/examples/vision/retinanet/) Keras 範例
* SSD (單次偵測器): [官方論文](https://arxiv.org/abs/1512.02325)

### 現代偵測器

物件偵測是快速發展的領域，上述架構是目前所用技術的基礎：

* 「 **YOLO** 系列持續演進，遠遠超越了最初的版本 (YOLOv2、v3……以及持續維護的 [Ultralytics YOLO](https://docs.ultralytics.com/) 模型)。這些模型廣受即時應用採用，只需幾行 Python 程式碼即可輕鬆使用。
* **DETR** ([論文](https://arxiv.org/abs/2005.12872)) 使用 Transformer 直接預測固定大小的 <em>集合</em> 邊界框，因此不需要 NMS 或人工設計的區域提議。可在 [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) 程式庫中直接使用預訓練的 DETR 模型。
* 在 COCO 上訓練的預訓練 Faster R-CNN、RetinaNet、SSD 及其他偵測器，都可以直接透過 [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)使用。實務上，你通常會先從這類模型開始，再以自己的資料進行微調。

## ✍️ 練習：物件偵測

請在以下筆記本中繼續學習：

* [ObjectDetection.ipynb](ObjectDetection.ipynb) －使用簡易的區塊切割方法，以及以 Keras 建立的簡單邊界框迴歸模型。
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) －從頭實作 IoU、非極大值抑制與平均精確率，並使用預訓練物件偵測器，從 `torchvision` 對真實影像進行偵測。

## 結論

在這堂課中，你快速瀏覽了物件偵測的各種實現方式!

## 🚀 挑戰

閱讀以下關於 YOLO 的文章與筆記本，並親自試試看

* [優質的部落格文章](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) 介紹 YOLO
 * [官方網站](https://pjreddie.com/darknet/yolo/)
 * Yolo： [Keras 實作](https://github.com/experiencor/keras-yolo2), [逐步操作的筆記本](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2： [Keras 實作](https://github.com/experiencor/keras-yolo2), [逐步操作的筆記本](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## 複習與自學

* [物件偵測](https://tjmachinelearning.com/lectures/1718/obj/) 作者：Nikhil Sardana
* [物件偵測演算法的優質比較](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [物件偵測深度學習演算法回顧](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [物件偵測基本演算法逐步介紹](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [以 Python 實作 Faster R-CNN 進行物件偵測](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [作業：物件偵測](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->