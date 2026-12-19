# 廣為人知的 CNN 架構

### VGG-16

VGG-16 是一個網絡，在 2014 年 ImageNet 分類的 top-5 準確率達到 92.7%。其層結構如下：

![ImageNet 層](../../../../../translated_images/zh-HK/vgg-16-arch1.d901a5583b3a51ba.webp)

如你所見，VGG 採用傳統的金字塔架構，由一系列卷積層和池化層組成。

![ImageNet 金字塔](../../../../../translated_images/zh-HK/vgg-16-arch.64ff2137f50dd49f.webp)

> 圖片來自 [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet 是 Microsoft Research 於 2015 年提出的一系列模型。ResNet 的主要概念是使用 <strong>殘差區塊</strong>:

<img src="../../../../../translated_images/zh-HK/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> 圖片來自 [這篇論文](https://arxiv.org/pdf/1512.03385.pdf)

使用 identity pass-through 的原因，是要令我們的層預測 <strong>差異</strong> 前一層的結果與殘差區塊的輸出之間的差異，因此得名 <em>殘差</em>. 這些區塊更容易訓練，而且只要堆疊多個區塊，就能建構非常深的網絡 (最常見的變體是 ResNet-50、ResNet-101 和 ResNet-152，數字代表層數).

你亦可以把這個網絡視為能夠調整自身複雜度，以配合數據集。開始訓練網絡時，權重值較小，大部分訊號會經過 identity pass-through 層。隨着訓練進行，權重變大，網絡參數的重要性亦會增加，而網絡會作出調整，以具備正確分類訓練影像所需的表達能力。

### Google Inception

Google Inception 架構將這個概念更進一步，把網絡的每一層建構成多條不同路徑的組合：

<img src="../../../../../translated_images/zh-HK/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> 圖片來自 [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

這裏需要強調 1x1 卷積的作用，因為乍看之下它們似乎沒有道理。為甚麼要用 1x1 濾波器掃描影像？不過，你要記住卷積濾波器亦會處理多個深度通道 (最初是 RGB 色彩，後續層則是不同濾波器的通道)而 1x1 卷積會使用不同的可訓練權重混合這些輸入通道。它亦可視為下採樣 (池化) 沿通道維度進行。

以下是 [一篇不錯的網誌文章](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) ，內容講解這個主題；另外還有 [原始論文](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet 是一系列體積較小、適合流動裝置的模型。如果資源有限，而且可以犧牲少許準確率，便可使用這些模型。它們背後的主要概念稱為 <strong>深度可分離卷積</strong>, 這種卷積可透過空間卷積與沿深度通道進行的 1x1 卷積組合來表示。這大幅減少了參數數目，令網絡體積更小，而且只需較少數據便更容易訓練。

以下是 [一篇介紹 MobileNet 的不錯網誌文章](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## 總結

在本單元中，你已學習電腦視覺神經網絡的主要概念——卷積網絡。用於影像分類、物件偵測，甚至影像生成的實際架構，全都以 CNN 為基礎，只是加入了更多層和一些額外的訓練技巧。

## 🚀 挑戰

隨附的筆記本底部有一些有關如何提高準確率的提示。試做一些實驗，看看能否取得更高的準確率。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## 重溫及自學

CNN 最常用於電腦視覺任務，但一般而言，它們亦擅長抽取固定大小的模式。例如，如果我們處理的是聲音，亦可以使用 CNN 在音訊訊號中尋找特定模式——這種情況下，濾波器會是一維的 (而這種 CNN 稱為 1D-CNN)。此外，有時亦會使用 3D-CNN 在多維空間中抽取特徵，例如偵測影片中發生的特定事件——CNN 可以捕捉特徵隨時間變化的模式。請重溫及自學 CNN 還可用於哪些其他任務。

## [作業](lab/README.md)

在這個實驗中，你需要為不同品種的貓和狗分類。這些影像比 MNIST 數據集更複雜、維度更高，而且類別多於 10 種。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->