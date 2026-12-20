# 分割

我們之前學過物件偵測，透過預測物件的 <em>邊界框</em>. 不過，對於某些任務，我們不只需要邊界框，還需要更精確地定位物件。這項任務稱為  <strong>分割</strong>.

## [課前小測](https://ff-quizzes.netlify.app/en/ai/quiz/23)

分割可視為 <strong>像素分類</strong>, 而對於 <strong>每個</strong> 影像像素，我們都必須預測其類別 (<em>背景</em> 亦是其中一個類別)。主要有兩種分割演算法：

* <strong>語義分割</strong> 只會指出像素類別，不會區分同一類別中的不同物件
* <strong>實例分割</strong> 則會將類別劃分為不同的個體。

例如，這些綿羊是不同的物件，但在語義分割中，所有綿羊都會以同一個類別表示。

<img alt="Four views of three sheep: one group box, individual detection boxes, one semantic sheep class, and separate instance masks for each sheep." src="../../../../../translated_images/zh-HK/instance_vs_semantic.eee9812bebf8cd45.webp" width="50%">

> 圖片來源： [這篇網誌文章](https://nirmalamurali.medium.com/image-classification-vs-semantic-segmentation-vs-instance-segmentation-625c33a08d50)

分割有不同的神經網絡架構，但它們都有相同的結構。某程度上，這與你之前學過的自動編碼器相似，但我們的目標不是解構原始影像，而是解構一個 <strong>遮罩</strong>. 因此，分割網絡包含以下部分：

* <strong>編碼器</strong> 從輸入影像中擷取特徵
* <strong>解碼器</strong> 將這些特徵轉換為 <strong>遮罩影像</strong>, 大小相同，通道數則對應類別數量。

<img alt="An encoder reduces an image to a small feature map using convolutions and pooling; a decoder uses unpooling and deconvolutions to produce a segmentation mask." src="../../../../../translated_images/zh-HK/segm.92442f2cb42ff4fa.webp" width="80%">

> 圖片來源： [這篇刊物](https://arxiv.org/pdf/2001.05566.pdf)

我們應特別提及分割所使用的損失函數。使用傳統自動編碼器時，我們需要量度兩張影像之間的相似度，可以使用均方誤差 (MSE) 來做到這一點。在分割中，目標遮罩影像中的每個像素都代表類別編號 (沿第三個維度進行 one-hot 編碼)，因此我們需要使用分類專用的損失函數——交叉熵損失，並對所有像素取平均。如果遮罩是二元的，則使用 <strong>二元交叉熵損失</strong> (BCE) 。

> ✅ One-hot 編碼是一種將類別標籤編碼為向量的方法，向量長度等於類別數量。請參閱 [這篇文章](https://datagy.io/sklearn-one-hot-encode/) 了解這項技術。

## 醫學影像分割

在本課中，我們會透過訓練網絡識別醫學影像中的人體痣 (亦稱為黑痣) ，看看分割的實際應用。影像來源為 PH² 皮膚鏡影像資料庫，詳見 [Mendonça 等人於 2013 年發表的論文](https://doi.org/10.1109/EMBC.2013.6610779)。先前的存檔連結已無法使用，而目前是否有獲授權的下載方式及其條款亦未經核實。繼續前請參閱任何一個筆記本中的資料集設定說明。此資料集包含 200 張影像，分為三個類別：典型痣、非典型痣和黑色素瘤。所有影像亦有相應的 <strong>遮罩</strong> 標示痣的輪廓。

> ✅ 這項技術特別適用於這類醫學影像，但你能想到其他哪些實際應用？

<img alt="navi" src="../../../../../translated_images/zh-HK/navi.2f20b727910110ea.webp"/>

> 圖片來自 PH<sup>2</sup> 資料庫

我們會訓練模型，將任何痣與背景分割開來。

## ✍️ 練習：語義分割

開啟以下筆記本，了解不同的語義分割架構、練習使用它們，並看看它們的實際效果。

* [PyTorch 語義分割](SemanticSegmentationPytorch.ipynb)
* [TensorFlow 語義分割](SemanticSegmentationTF.ipynb)

## [課後小測](https://ff-quizzes.netlify.app/en/ai/quiz/24)

## 總結

分割是一種非常強大的影像分類技術，超越邊界框，達到像素級分類。除其他應用外，這項技術亦用於醫學影像。

## 🚀 挑戰

人體分割只是處理人物影像時常見的任務之一。其他重要任務包括 <strong>骨架偵測</strong> 和 <strong>姿勢偵測</strong>. 試用 [OpenPose](https://github.com/CMU-Perceptual-Computing-Lab/openpose) 程式庫，看看如何使用姿勢偵測。

## 複習及自學

這篇 [維基百科文章](https://wikipedia.org/wiki/Image_segmentation) 概述了這項技術的各種應用。自行進一步了解此研究領域中的實例分割和全景分割子領域。

## [作業](lab/README.md)

在這個實驗中，試試 <strong>人體分割</strong> 使用 [Segmentation Full Body MADS Dataset](https://www.kaggle.com/datasets/tapakah68/segmentation-full-body-mads-dataset) Kaggle 上的資料集。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->