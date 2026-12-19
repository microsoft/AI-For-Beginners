# 卷積神經網路

我們之前已經看過，神經網路很擅長處理影像，甚至單層感知器也能以合理的準確度辨識 MNIST 資料集中的手寫數字。不過，MNIST 資料集非常特殊，所有數字都位於影像中央，因此辨識任務較為簡單。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/13)

在現實生活中，我們希望無論物件在影像中的確切位置為何，都能辨識圖片中的物件。電腦視覺與一般分類不同，因為當我們試圖在圖片中找出特定物件時，會掃描影像並尋找某些特定 <strong>模式</strong> 及其組合。例如，尋找貓時，我們可能會先找出能構成鬍鬚的水平線條，接著，鬍鬚的某種組合就能告訴我們，這其實是一張貓的圖片。特定模式是否存在以及彼此的相對位置很重要，而它們在影像中的確切位置則不重要。

為了擷取模式，我們會使用 <strong>卷積濾波器</strong>. 的概念。如你所知，影像可表示為 2D 矩陣，或具有色彩深度的 3D 張量。套用濾波器時，我們會取一個相對較小的 <strong>濾波器核心</strong> 矩陣，並針對原始影像中的每個像素，計算它與鄰近點的加權平均值。我們可以把這想成一個小視窗在整張影像上滑動，並依照濾波器核心矩陣中的權重，對所有像素取平均。

![垂直邊緣濾波器](../../../../../translated_images/zh-TW/filter-vert.b7148390ca0bc356.webp) | ![水平邊緣濾波器](../../../../../translated_images/zh-TW/filter-horiz.59b80ed4feb946ef.webp)
----|----

> 圖片由 Dmitry Soshnikov 提供

例如，對 MNIST 數字套用 3x3 垂直邊緣和水平邊緣濾波器後，可以得到突顯結果 (例如高值) 這些位置就是原始影像中的垂直和水平邊緣。因此，這兩種濾波器可用來「尋找」邊緣。同樣地，我們也可以設計不同的濾波器，來尋找其他低階模式：

<img src="../../../../../translated_images/zh-TW/lmfilters.ea9e4868a82cf74c.webp" width="500" align="center"/>


> 圖片來源： [Leung-Malik 濾波器組](https://www.robots.ox.ac.uk/~vgg/research/texclass/filters.html)

不過，雖然我們可以手動設計濾波器來擷取某些模式，也可以設計網路，讓它自動學習這些模式。這正是 CNN 背後的主要概念之一。

## CNN 背後的主要概念

CNN 的運作方式奠基於以下重要概念：

* 卷積濾波器可以擷取模式
* 我們可以設計網路，讓濾波器自動訓練
* 我們可以用相同的方法，在高階特徵中尋找模式，而不只是在原始影像中尋找。因此，CNN 的特徵擷取是以階層方式進行，從低階的像素組合開始，逐步形成更高階的圖片部分組合。

![階層式特徵擷取](../../../../../translated_images/zh-TW/FeatureExtractionCNN.d9b456cbdae7cb64.webp)

> 圖片取自 [Hislop-Lynch 的一篇論文](https://www.semanticscholar.org/paper/Computer-vision-based-pedestrian-trajectory-Hislop-Lynch/26e6f74853fc9bbb7487b06dc2cf095d36c9021d)，並根據 [他們的研究](https://dl.acm.org/doi/abs/10.1145/1553374.1553453)

## ✍️ 練習：卷積神經網路

讓我們繼續探索卷積神經網路的運作方式，以及如何實現可訓練的濾波器；請透過以下相關筆記本進行練習：

* [卷積神經網路 - PyTorch](ConvNetsPyTorch.ipynb)
* [卷積神經網路 - TensorFlow](ConvNetsTF.ipynb)

## 金字塔架構

大多數用於影像處理的 CNN 都採用所謂的金字塔架構。套用於原始影像的第一個卷積層通常只有相對少量的濾波器 (8-16)，這些濾波器對應不同的像素組合，例如水平/與垂直筆畫線條。在下一層中，我們會縮減網路的空間維度，並增加濾波器的數量，以對應更多簡單特徵的可能組合。隨著逐層接近最終分類器，影像的空間維度會縮小，而濾波器的數量則會增加。

舉例來說，讓我們看看 VGG-16 的架構。這個網路在 2014 年 ImageNet 的 top-5 分類中達到 92.7% 的準確度：

![ImageNet 層](../../../../../translated_images/zh-TW/vgg-16-arch1.d901a5583b3a51ba.webp)

![ImageNet 金字塔](../../../../../translated_images/zh-TW/vgg-16-arch.64ff2137f50dd49f.webp)

> 圖片取自 [Researchgate](https://www.researchgate.net/figure/Vgg16-model-structure-To-get-the-VGG-NIN-model-we-replace-the-2-nd-4-th-6-th-7-th_fig2_335194493)

## 知名的 CNN 架構

[繼續學習知名的 CNN 架構](CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->