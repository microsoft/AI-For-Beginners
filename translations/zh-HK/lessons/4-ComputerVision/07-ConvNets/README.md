# 卷積神經網絡

我們之前看過，神經網絡相當擅長處理圖像，甚至單層感知器也能以合理的準確度辨識 MNIST 資料集中的手寫數字。不過，MNIST 資料集非常特殊，所有數字都位於圖像中央，因此任務較為簡單。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/13)

在現實生活中，我們希望無論物件在圖像中的確切位置如何，都能辨識出圖片中的物件。電腦視覺與一般分類不同，因為當我們嘗試在圖片中尋找某個物件時，會掃描圖像，尋找一些特定的 <strong>模式</strong> 及其組合。例如，尋找貓時，我們可能會先尋找水平線，因為它們可以構成鬍鬚；接着，某些鬍鬚的組合便能讓我們知道，那實際上是一張貓的圖片。模式的相對位置和是否出現十分重要，而它們在圖像中的確切位置則不重要。

為了提取模式，我們會使用 <strong>卷積濾波器</strong>. 如你所知，圖像會表示為一個二維矩陣，或具有色彩深度的三維張量。套用濾波器時，我們會取一個相對較小的 <strong>濾波器核心</strong> 矩陣，並為原始圖像中的每個像素，計算它與鄰近點的加權平均值。我們可以把這想像成一個小窗口在整幅圖像上滑動，並根據濾波器核心矩陣中的權重，計算所有像素的平均值。

![垂直邊緣濾波器](../../../../../translated_images/zh-HK/filter-vert.b7148390ca0bc356.webp) | ![水平邊緣濾波器](../../../../../translated_images/zh-HK/filter-horiz.59b80ed4feb946ef.webp)
----|----

> 圖片由 Dmitry Soshnikov 提供

例如，若對 MNIST 數字套用 3x3 的垂直邊緣和水平邊緣濾波器，便可以突出顯示 (例如高數值) 原始圖像中垂直和水平邊緣所在的位置。因此，這兩個濾波器可用來「尋找」邊緣。同樣地，我們可以設計不同的濾波器，尋找其他低階模式：

<img src="../../../../../translated_images/zh-HK/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> 圖片取自 [Leung-Malik 濾波器組](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

不過，雖然我們可以手動設計濾波器來提取某些模式，也可以設計網絡，讓它自動學習這些模式。這是 CNN 背後的主要理念之一。

## CNN 背後的主要理念

CNN 的運作方式建基於以下重要理念：

* 卷積濾波器可以提取模式
* 我們可以設計網絡，讓濾波器自動接受訓練
* 我們可以用相同的方法，在高階特徵中尋找模式，而不只是在原始圖像中尋找。因此，CNN 的特徵提取會以特徵階層的方式進行，從低階的像素組合開始，逐步到較高階的圖片部分組合。

![階層式特徵提取](../../../../../translated_images/zh-HK/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> 圖片取自 [Hislop-Lynch 撰寫的一篇論文](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d)，其內容根據 [他們的研究](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ 練習：卷積神經網絡

讓我們繼續探索卷積神經網絡的運作方式，以及如何建立可訓練的濾波器；請透過以下相關筆記本進行練習：

* [卷積神經網絡 - PyTorch](ConvNetsPyTorch.ipynb)
* [卷積神經網絡 - TensorFlow](ConvNetsTF.ipynb)

## 金字塔架構

大部分用於圖像處理的 CNN 都採用所謂的金字塔架構。套用於原始圖像的第一個卷積層，通常使用相對較少的濾波器 (8-16)，這些濾波器對應不同的像素組合，例如水平/和垂直筆劃線條。在下一層，我們會縮減網絡的空間維度，並增加濾波器數目，以對應更多可能的簡單特徵組合。每增加一層，當我們逐步接近最後的分類器時，圖像的空間維度會減少，而濾波器數目則會增加。

例如，讓我們看看 VGG-16 的架構。這個網絡在 2014 年的 ImageNet 前 5 名分類中，準確度達到 92.7%：

![ImageNet 層](../../../../../translated_images/zh-HK/vgg-16-arch1.d901a5583b3a51ba.webp)

![ImageNet 金字塔](../../../../../translated_images/zh-HK/vgg-16-arch.64ff2137f50dd49f.webp)

> 圖片取自 [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## 知名 CNN 架構

[繼續學習最知名的 CNN 架構](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->