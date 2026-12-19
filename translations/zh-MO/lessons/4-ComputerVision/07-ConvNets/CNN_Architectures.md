# 知名 CNN 架構

### VGG-16

VGG-16 是一個網絡，於 2014 年在 ImageNet top-5 分類中達到 92.7% 的準確率。其層結構如下：

![ImageNet 層](../../../../../translated_images/zh-MO/vgg-16-arch1.d901a5583b3a51ba.webp)

如你所見，VGG 採用傳統的金字塔架構，由一系列卷積－池化層組成。

![ImageNet 金字塔](../../../../../translated_images/zh-MO/vgg-16-arch.64ff2137f50dd49f.webp)

> 圖片來源： [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

### ResNet

ResNet 是 Microsoft Research 於 2015 年提出的一系列模型。ResNet 的主要概念是使用 <strong>殘差區塊</strong>:

<img src="../../../../../translated_images/zh-MO/resnet-block.aba4ccbcc0944434.webp" width="300" alt="Residual block: the input x goes through two weight layers with a ReLU between them to give F(x), while an identity shortcut carries x around them; the two are added to give F(x) + x, followed by a ReLU."/>

> 圖片來源： [這篇論文](https://arxiv.org/pdf/1512.03385.pdf)

使用 identity pass-through 的原因，是讓我們的層預測 <strong>差異</strong> 前一層的結果與殘差區塊的輸出之間——因此得名 <em>殘差</em>. 這些區塊更容易訓練，而且可以透過堆疊許多這類區塊來構建非常深的網絡 (最常見的變體是 ResNet-50、ResNet-101 和 ResNet-152，數字代表層數).

你也可以把這個網絡看成能夠按資料集調整其複雜度。開始訓練網絡時，權重值很小，大部分訊號會經過 identity 直通層。隨着訓練進行，權重變大，網絡參數的重要性也隨之增加，網絡會作出調整，以具備正確分類訓練影像所需的表達能力。

### Google Inception

Google Inception 架構將這個概念再進一步，將每個網絡層構建成多條不同路徑的組合：

<img src="../../../../../translated_images/zh-MO/inception.a6605b85bcbc6f52.webp" width="400" alt="Inception module: the previous layer feeds four parallel paths (a 1x1 convolution; a 1x1 then a 3x3 convolution; a 1x1 then a 5x5 convolution; 3x3 max pooling then a 1x1 convolution) whose outputs are joined by filter concatenation."/>

> 圖片來源： [Researchgate](https://www.researchgate.net/figure/Inception-module-with-dimension-reductions-left-and-schema-for-Inception-ResNet-v1_fig2_355547454)

在這裡，我們需要強調 1x1 卷積的作用，因為乍看之下它們似乎沒有意義。為甚麼要用 1x1 濾波器掃描影像？不過，你需要記住，卷積濾波器也會處理多個深度通道 (最初是 RGB 顏色，其後續層則是不同濾波器的通道)，而 1x1 卷積用不同的可訓練權重將這些輸入通道混合在一起。它也可以視為沿通道維度進行 (池化) 降採樣。

這裡有 [一篇很好的網誌文章](https://medium.com/analytics-vidhya/talented-mr-1x1-comprehensive-look-at-1x1-convolution-in-deep-learning-f6b355825578) 探討這個主題，以及 [原始論文](https://arxiv.org/pdf/1312.4400.pdf).

### MobileNet

MobileNet 是一系列體積較小、適合流動裝置的模型。如果資源有限，而且可以犧牲少許準確率，便可使用這些模型。它們背後的主要概念稱為 <strong>深度可分離卷積</strong>, 這種卷積可將卷積濾波器表示為空間卷積與沿深度通道進行的 1x1 卷積的組合。這能大幅減少參數數量，令網絡體積更小，而且只需較少資料便更容易訓練。

這裡有 [一篇介紹 MobileNet 的優質網誌文章](https://medium.com/analytics-vidhya/image-classification-with-mobilenet-cc6fbb2cd470).

## 總結

在本單元中，你已學習電腦視覺神經網絡背後的主要概念——卷積網絡。用於影像分類、物件偵測，甚至影像生成的實際架構，全部都以 CNN 為基礎，只是增加了更多層，並採用一些額外的訓練技巧。

## 🚀 挑戰

隨附的筆記本底部有一些關於如何提升準確率的提示。試做一些實驗，看看能否達到更高的準確率。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/14)

## 複習與自學

雖然 CNN 最常用於電腦視覺任務，但它們通常也擅長提取固定大小的模式。例如，處理聲音時，我們也可能會使用 CNN 在音訊訊號中尋找特定模式——這種情況下，濾波器會是一維的 (而這種 CNN 稱為 1D-CNN)。此外，有時也會使用 3D-CNN 在多維空間中提取特徵，例如偵測影片中發生的特定事件——CNN 能捕捉特徵隨時間變化的特定模式。請複習並自學 CNN 可用於哪些其他任務。

## [作業](lab/README.md)

在這個實驗中，你需要分類不同品種的貓和狗。這些影像比 MNIST 資料集中的影像更複雜、維度更高，而且類別數量超過 10 種。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->