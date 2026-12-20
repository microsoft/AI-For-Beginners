# 物件偵測

到目前為止，我們討論過的圖像分類模型會接收一張圖像，並輸出一個分類結果，例如 MNIST 問題中的「數字」類別。然而，很多時候我們不只想知道圖片中有甚麼物件，還希望能確定它們的準確位置。這正是 <strong>物件偵測</strong>.

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/21)

![物件偵測](../../../../../translated_images/zh-MO/Screen_Shot_2016-11-17_at_11.14.54_AM.b4bb3769353287be.webp)

> 圖片來自 [YOLO v2 網站](https://pjreddie.com/darknet/yolov2/)

## 物件偵測的簡單做法

假設我們想在一張圖片中找出一隻貓，一個非常簡單的物件偵測做法如下：

1. 將圖片分割成多個小區塊
2. 對每個區塊執行圖像分類。
3. 若某些區塊的啟動值足夠高，便可視為包含目標物件。

![簡單的物件偵測](../../../../../translated_images/zh-MO/naive-detection.e7f1ba220ccd08c6.webp)

> *圖片來自 [練習筆記本](ObjectDetection.ipynb)*

然而，這種做法並不理想，因為它只能非常粗略地定位物件的邊界框。若要更準確地定位，我們需要進行某種 <strong>回歸</strong> 來預測邊界框的座標，而這需要使用專門的資料集。

## 物件偵測的回歸

[這篇網誌文章](https://towardsdatascience.com/object-detection-with-neural-networks-a4e2c46b4491) 以簡單易懂的方式介紹了形狀偵測。

## 物件偵測資料集

你可能會遇到以下用於這項任務的資料集：

* [PASCAL VOC](http://host.robots.ox.ac.uk/pascal/VOC/) －20 個類別
* [COCO](http://cocodataset.org/#home) －Common Objects in Context。80 個類別、邊界框及分割遮罩

![COCO](../../../../../translated_images/zh-MO/coco-examples.71bc60380fa6cceb.webp)

## 物件偵測指標

### 交集與聯集之比

圖像分類的演算法效能很容易衡量，但物件偵測則需要同時衡量類別判斷是否正確，以及推斷出的邊界框位置是否準確。對於後者，我們使用所謂的 <strong>交集與聯集之比</strong> (IoU)，用來衡量兩個框 (或兩個任意區域) 的重疊程度。

![IoU](../../../../../translated_images/zh-MO/iou_equation.9a4751d40fff4e11.webp)

> *圖 2 取自 [這篇優秀的 IoU 網誌文章](https://pyimagesearch.com/2016/11/07/intersection-over-union-iou-for-object-detection/)*

概念很簡單：以兩個圖形的交集面積除以聯集面積。兩個區域完全相同時，IoU 為 1；完全沒有重疊時，則為 0。其餘情況會介乎 0 至 1 之間。我們通常只考慮 IoU 高於某個指定值的邊界框。

### 平均準確率

假設我們想衡量某個物件類別 $C$ 的辨識效果。為此，我們使用 <strong>平均準確率</strong> 指標，計算方式如下：

1. 考慮精確率－召回率曲線，它顯示準確率如何隨偵測閾值變化 (從 0 至 1).
2. 視乎閾值而定，我們會在圖像中偵測到較多或較少物件，精確率和召回率也會有所不同。
3. 曲線會呈現如下：

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecall.png" alt="Precision-recall curve for the class Person: precision stays close to 1.0 as recall rises to about 0.8, then drops sharply toward 0.2."/>

> *圖片來自 [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

某個類別 $C$ 的平均準確率，就是這條曲線下方的面積。更準確地說，召回率軸通常會分成 10 個部分，並在所有這些點上取精確率的平均值：

$$
AP = {1\over11}\sum_{i=0}^{10}\mbox{Precision}(\mbox{Recall}={i\over10})
$$

### AP 與 IoU

我們只會考慮 IoU 高於某個指定值的偵測結果。例如，在 PASCAL VOC 資料集中，通常會假設 $\mbox{IoU 閾值} = 0.5$ ；而在 COCO 中，AP 會針對不同的 $\mbox{IoU 閾值}$.

<img src="https://github.com/shwars/NeuroWorkshop/raw/master/images/ObjDetectionPrecisionRecallIoU.png" alt="Precision-recall curves for the class Person at IoU thresholds from 0.50 to 0.95. The stricter the threshold, the lower the maximum recall: about 1.0 at 0.50, about 0.5 at 0.80 and almost 0 at 0.95."/>

> *圖片來自 [NeuroWorkshop](http://github.com/shwars/NeuroWorkshop)*

### 平均準確率均值－mAP

物件偵測的主要指標稱為 <strong>平均準確率均值</strong>, 或 **mAP**. 它是所有物件類別的平均準確率之平均值，有時也會再對 $\mbox{IoU 閾值}$取平均。更詳細而言，計算 **mAP** 的過程可參閱
[這篇網誌文章](https://medium.com/@timothycarlen/understanding-the-map-evaluation-metric-for-object-detection-a07fe6962cf3)，亦可參閱 [這裡的程式碼範例](https://gist.github.com/tarlen5/008809c3decf19313de216b9208f3734).

## 非極大值抑制

偵測器通常會為同一物件預測多個互相重疊的框。為每個物件只保留一個框，幾乎所有偵測器都會以 <strong>非極大值抑制</strong> (NMS):

1. 按信心分數排列各個框，並保留分數最高的一個。
2. 若其餘框與保留的框重疊程度高於某個 IoU 閾值，便將它們捨棄 (例如 0.5) －它們很可能描述的是同一個物件。
3. 對剩下的框重複以上步驟。

另外設定的 <strong>分數閾值</strong> 會移除信心度較低的框。這兩個參數共同控制漏檢物件與誤報之間的取捨。你可以在 [PyTorch 筆記本](ObjectDetectionPyTorch.ipynb).

## 不同的物件偵測方法

物件偵測演算法大致可分為兩大類：

* <strong>區域提議網絡</strong> (R-CNN、Fast R-CNN、Faster R-CNN)。其主要概念是產生 <strong>感興趣區域</strong> (ROI) ，然後對這些區域執行 CNN，以尋找最高啟動值。這與簡單做法有點相似，不同之處在於 ROI 的產生方式更巧妙。這類方法的一個主要缺點是速度慢，因為我們需要對圖像多次執行 CNN 分類器。
* <strong>單次執行</strong> (YOLO、SSD、RetinaNet) 方法。在這些架構中，我們設計網絡，讓它一次執行便能同時預測類別和 ROI。

### R-CNN：基於區域的 CNN

[R-CNN](http://islab.ulsan.ac.kr/files/announcement/513/rcnn_pami.pdf) 使用 [Selective Search](http://www.huppelen.nl/publications/selectiveSearchDraft.pdf) 產生 ROI 區域的階層結構，再將這些區域輸入 CNN 特徵提取器及 SVM 分類器，以判定物件類別，並透過線性回歸計算 <em>邊界框</em> 座標。 [官方論文](https://arxiv.org/abs/1311.2524)

![RCNN](../../../../../translated_images/zh-MO/rcnn1.cae407020dfb1d1f.webp)

> *圖片來自 van de Sande 等人，ICCV’11*

![RCNN-1](../../../../../translated_images/zh-MO/rcnn2.2d9530bb83516484.webp)

> *圖片來自 [這篇網誌](https://towardsdatascience.com/r-cnn-fast-r-cnn-faster-r-cnn-yolo-object-detection-algorithms-36d53571365e)*

### F-RCNN－Fast R-CNN

這種方法與 R-CNN 相似，但會在卷積層處理完畢後才定義區域。

![FRCNN](../../../../../translated_images/zh-MO/f-rcnn.3cda6d9bb4188875.webp)

> 圖片來自 [官方論文](https://www.cv-foundation.org/openaccess/content_iccv_2015/papers/Girshick_Fast_R-CNN_ICCV_2015_paper.pdf), [arXiv](https://arxiv.org/pdf/1504.08083.pdf), 2015

### Faster R-CNN

這種方法的主要概念是使用神經網絡預測 ROI，即所謂的 <em>區域提議網絡</em>. [論文](https://arxiv.org/pdf/1506.01497.pdf), 2016

![FasterRCNN](../../../../../translated_images/zh-MO/faster-rcnn.8d46c099b87ef30a.webp)

> 圖片來自 [官方論文](https://arxiv.org/pdf/1506.01497.pdf)

### R-FCN：基於區域的全卷積網絡

這個演算法甚至比 Faster R-CNN 更快。其主要概念如下：

1. 使用 ResNet-101 提取特徵
1. 特徵會經過 <strong>位置敏感分數圖</strong>. 每個物件都會從 $C$ 個類別中分成 $k\乘以 k$ 個區域，我們會訓練模型預測物件的各個部分。
1. 對於來自 $k\乘以 k$ 個區域的每個部分，所有網絡都會對物件類別投票，並選取得票最多的類別。

![r-fcn 圖像](../../../../../translated_images/zh-MO/r-fcn.13eb88158b99a3da.webp)

> 圖片來自 [官方論文](https://arxiv.org/abs/1605.06409)

### YOLO－You Only Look Once

YOLO 是一種即時單次執行演算法。其主要概念如下：

 * 將圖像分成 $S\乘以 S$ 個區域
 * 對於每個區域， **CNN** 會預測 $n$ 個可能的物件、 <em>邊界框</em> 座標及 <em>信心度</em>=<em>概率</em> * IoU。

 ![YOLO](../../../../../translated_images/zh-MO/yolo.a2648ec82ee8bb4e.webp)

> 圖片來自 [官方論文](https://arxiv.org/abs/1506.02640)

### 其他演算法

* RetinaNet： [官方論文](https://arxiv.org/abs/1708.02002)
   - [Torchvision 中的 PyTorch 實作](https://pytorch.org/vision/stable/_modules/torchvision/models/detection/retinanet.html)
   - [Keras 實作](https://github.com/fizyr/keras-retinanet) (歷史版本，自 2023 年 3 月起未有更新)
   - [使用 RetinaNet 進行物件偵測](https://keras.io/examples/vision/retinanet/) 載於 Keras 範例
* SSD (Single Shot Detector): [官方論文](https://arxiv.org/abs/1512.02325)

### 現代偵測器

物件偵測領域發展迅速，上述架構是現今所用方法的基礎：

* 「 **YOLO** 系列持續演進，遠遠超越了最初版本 (YOLOv2、v3 等，以及持續維護的 [Ultralytics YOLO](https://docs.ultralytics.com/) 模型)。這些模型廣泛用於即時應用，而且只需幾行 Python 程式碼便可輕鬆使用。
* **DETR** ([論文](https://arxiv.org/abs/2005.12872)) 使用 transformer 直接預測固定大小的 <em>集合</em> 個框，因此不需要 NMS 或人工設計的區域提議。預先訓練的 DETR 模型可在 [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/object_detection) 程式庫中取得。
* 在 COCO 上訓練的預先訓練 Faster R-CNN、RetinaNet、SSD 及其他偵測器，可直接在 [torchvision](https://pytorch.org/vision/stable/models.html#object-detection-instance-segmentation-and-person-keypoint-detection)中使用。實際上，你通常可以先從這類模型開始，再以自己的資料進行微調。

## ✍️ 練習：物件偵測

繼續透過以下筆記本學習：

* [ObjectDetection.ipynb](ObjectDetection.ipynb) －以 Keras 實作簡單的分塊方法，以及簡單的邊界框回歸模型。
* [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) －從頭實作 IoU、非極大值抑制及平均準確率，並使用預先訓練的物件偵測器在 `torchvision` 一張真實圖像上執行。

## 總結

在本課中，你快速瀏覽了物件偵測的各種實現方法!

## 🚀 挑戰

閱讀以下關於 YOLO 的文章和筆記本。這些內容已屬早期版本：它們介紹最初的 YOLO 和 YOLOv2，並使用自 2023 年起未有更新、屬於 Keras 2 和 TensorFlow 1 時期的程式碼。因此，閱讀時應著重理解概念，而非直接執行。若想親自嘗試偵測器，請使用 [ObjectDetectionPyTorch.ipynb](ObjectDetectionPyTorch.ipynb) 中的預先訓練 torchvision 模型，或使用持續維護的 [Ultralytics YOLO](https://docs.ultralytics.com/models/) 模型。

* [優秀的網誌文章](https://www.analyticsvidhya.com/blog/2018/12/practical-guide-object-detection-yolo-framewor-python/) 介紹 YOLO (2018)
 * [官方網站](https://pjreddie.com/darknet/yolo/)
 * Yolo： [Keras 實作](https://github.com/experiencor/keras-yolo2) (歷史版本，最後更新於 2023 年 3 月), [循序漸進的筆記本](https://github.com/experiencor/basic-yolo-keras/blob/master/Yolo%20Step-by-Step.ipynb)
 * Yolo v2： [Keras 實作](https://github.com/experiencor/keras-yolo2) (歷史版本), [循序漸進的筆記本](https://github.com/experiencor/keras-yolo2/blob/master/Yolo%20Step-by-Step.ipynb)

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/22)

## 複習與自學

* [物件偵測](https://tjmachinelearning.com/lectures/1718/obj/) 作者：Nikhil Sardana
* [物件偵測演算法的優質比較](https://lilianweng.github.io/lil-log/2018/12/27/object-detection-part-4.html)
* [物件偵測深度學習演算法回顧](https://medium.com/comet-app/review-of-deep-learning-algorithms-for-object-detection-c1f3d437b852)
* [物件偵測基本演算法循序漸進入門](https://www.analyticsvidhya.com/blog/2018/10/a-step-by-step-introduction-to-the-basic-object-detection-algorithms-part-1/)
* [以 Python 實作 Faster R-CNN 進行物件偵測](https://www.analyticsvidhya.com/blog/2018/11/implementation-faster-r-cnn-python-object-detection/)

## [作業：物件偵測](lab/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->