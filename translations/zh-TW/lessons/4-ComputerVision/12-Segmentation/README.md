# 分割

我們先前已學過物件偵測，透過預測物件的 <em>邊界框</em>. 來定位影像中的物件。不過，有些任務不只需要邊界框，還需要更精確的物件定位。這項任務稱為  <strong>分割</strong>.

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/23)

分割可視為 <strong>像素分類</strong>, 而對於 <strong>每個</strong> 影像像素，我們都必須預測其類別 (<em>背景</em> 也是其中一個類別)。主要有兩種分割演算法：

* <strong>語意分割</strong> 只會指出像素類別，不會區分同一類別中的不同物件
* <strong>實例分割</strong> 則會將類別區分為不同的個體。

例如，在實例分割中，這些羊是不同的物件；但在語意分割中，所有羊都會以同一個類別表示。

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/zh-TW/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> 圖片來源： [這篇部落格文章](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

分割有各種不同的神經網路架構，但它們都有相同的結構。某種程度上，它類似於你先前學過的自動編碼器；不過，我們的目標不是解構原始影像，而是解構 <strong>遮罩</strong>. 因此，分割網路包含以下部分：

* <strong>編碼器</strong> 從輸入影像擷取特徵
* <strong>解碼器</strong> 將這些特徵轉換成 <strong>遮罩影像</strong>, 其大小相同，通道數則對應類別數量。

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/zh-TW/segm.92442f2cb42ff4fa.webp" width="80%">

> 圖片來源： [這篇論文](https://arxiv.org/pdf/2001.05566.pdf)

我們特別要提到分割所使用的損失函數。使用傳統自動編碼器時，我們需要衡量兩張影像之間的相似度，可以使用均方誤差 (MSE) 來做到這一點。在分割中，目標遮罩影像中的每個像素都代表一個類別編號 (並沿著第三個維度進行獨熱編碼)，因此我們需要使用專門用於分類的損失函數，也就是對所有像素取平均的交叉熵損失。如果遮罩是二元的，則使用 <strong>二元交叉熵損失</strong> (BCE) 。

> ✅ 獨熱編碼是一種將類別標籤編碼為向量的方法，向量長度等於類別數量。請參閱 [這篇文章](https://datagy.io/sklearn-one-hot-encode/) 瞭解這項技術。

## 醫學影像分割

在本課程中，我們將透過訓練網路辨識醫學影像中的人體痣，來看看分割的實際應用 (也稱為痣) 。影像來源為 PH² 皮膚鏡影像資料庫，並於 [Mendonça 等人 2013 年的論文](https://doi.org/10.1109/EMBC.2013.6610779)中介紹。先前的資料庫連結已無法使用，目前尚未確認經授權的下載方式及相關條款。繼續之前，請參閱任一筆記本中的資料集設定說明。此資料集包含 200 張影像，分為三個類別：典型痣、非典型痣和黑色素瘤。所有影像也都有相應的 <strong>遮罩</strong> 用來勾勒痣的輪廓。

> ✅ 這項技術特別適用於這類醫學影像，但你能想到哪些其他的實際應用？

<img alt="navi" src="../../../../../translated_images/zh-TW/navi.2f20b727910110ea.webp"/>

> 圖片來源：PH<sup>2</sup> 資料庫

我們將訓練模型，從背景中分割出任何痣。

## ✍️ 練習：語意分割

開啟下方的筆記本，進一步瞭解不同的語意分割架構、練習使用這些架構，並查看實際應用。

* [PyTorch 語意分割](SemanticSegmentationPytorch.ipynb)
* [TensorFlow 語意分割](SemanticSegmentationTF.ipynb)

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## 結論

分割是一種非常強大的影像分類技術，將分類從邊界框延伸至像素層級。除了其他應用之外，它也用於醫學影像。

## 🚀 挑戰

人體分割只是我們能對人物影像執行的常見任務之一。其他重要任務還包括 <strong>骨架偵測</strong> 和 <strong>姿勢偵測</strong>. 試用 [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) 函式庫，看看如何運用姿勢偵測。

## 複習與自主學習

這篇 [維基百科文章](https://wikipedia.org/wiki/Image_segmentation) 對這項技術的各種應用提供了很好的概述。請自行進一步瞭解此領域中的實例分割與全景分割子領域。

## [作業](lab/README.md)

在這個實驗中，請嘗試使用 <strong>人體分割</strong> 資料集 [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) （來自 Kaggle）。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->