# 知名 CNN 架構

### VGG-16

VGG-16 是一種在 2014 年 ImageNet 前 5 名分類中達到 92.7% 準確率的網路。其層結構如下：

![ImageNet 層](../../../../../translated_images/zh-TW/vgg-16-arch1.d901a5583b3a51ba.webp)

如你所見，VGG 採用傳統的金字塔架構，由一連串卷積與池化層組成。

![ImageNet 金字塔](../../../../../translated_images/zh-TW/vgg-16-arch.64ff2137f50dd49f.webp)

> 圖片來源： [ResearchGate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet 是 Microsoft Research 在 2015 年提出的一系列模型。ResNet 的主要概念是使用 <strong>殘差區塊</strong>:

<img src="../../../../../translated_images/zh-TW/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> 圖片來源： [這篇論文](https://arxiv.org/pdf/1512.03385.pdf)

使用恆等映射直通的原因，是讓我們的層預測 <strong>差異</strong> 前一層的結果與殘差區塊輸出之間的差異，因此得名 <em>殘差</em>. 這些區塊更容易訓練，而且可以堆疊許多這類區塊，建構非常深的網路 (最常見的變體是 ResNet-50、ResNet-101 和 ResNet-152，其中數字代表層數).

你也可以將這個網路想成能夠依據資料集調整複雜度。開始訓練網路時，權重值很小，大部分訊號會經過恆等映射直通層。隨著訓練進行，權重變大，網路參數的重要性也隨之增加，網路便會調整自身，以具備正確分類訓練影像所需的表達能力。

### Google Inception

Google Inception 架構將這個概念更進一步，每個網路層都是由多條不同路徑組合而成：

<img src="../../../../../translated_images/zh-TW/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> 圖片來源： [ResearchGate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

這裡要特別說明 1x1 卷積的作用，因為乍看之下它們似乎沒有道理。為什麼要用 1x1 濾鏡掃描影像？不過，請記得卷積濾鏡也會處理多個深度通道 (一開始是 RGB 色彩，後續層則是不同濾鏡的通道)，而 1x1 卷積用來透過不同的可訓練權重混合這些輸入通道。也可以將它視為沿著通道維度進行下採樣 (池化) 。

這裡有 [一篇不錯的部落格文章](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) 介紹這個主題，還有 [原始論文](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet 是一系列尺寸較小、適合行動裝置的模型。如果資源有限，而且能接受準確率稍微降低，可以使用這些模型。它們背後的主要概念稱為 <strong>深度可分離卷積</strong>, 這種方法能以空間卷積和沿深度通道進行的 1x1 卷積組合來表示卷積濾鏡。這能大幅減少參數數量，讓網路尺寸更小，也能在資料較少時更容易訓練。

這裡有 [一篇介紹 MobileNet 的不錯部落格文章](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## 結論

在本單元中，你學習了電腦視覺神經網路背後的主要概念：卷積網路。支援影像分類、物件偵測，甚至影像生成的實際架構，都是以 CNN 為基礎，只是層數更多，並加入了一些訓練技巧。

## 🚀 挑戰

隨附的筆記本底部有一些關於如何提高準確率的備註。試著做些實驗，看看能否達到更高的準確率。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## 複習與自學

CNN 最常用於電腦視覺任務，但通常也很適合擷取固定大小的模式。例如，若要處理聲音，我們也可以使用 CNN 在音訊訊號中尋找特定模式，此時濾鏡會是一維的 (這種 CNN 稱為 1D-CNN)。此外，有時也會使用 3D-CNN 擷取多維空間中的特徵，例如影片中發生的特定事件；CNN 可以捕捉特徵隨時間變化的特定模式。請複習並自學 CNN 還能應用於哪些其他任務。

## [作業](lab/README.md)

在這個實驗中，你要分類不同的貓狗品種。這些影像比 MNIST 資料集更複雜、維度更高，而且類別數超過 10 種。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->