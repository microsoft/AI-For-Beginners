# 生成對抗網路

在上一節中，我們學習了 <strong>生成模型</strong>: 這類模型能產生與訓練資料集中的影像相似的新影像。VAE 是生成模型的一個很好的例子。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/19)

不過，如果我們嘗試使用 VAE 產生真正有意義的內容，例如解析度合理的畫作，就會發現訓練很難收斂。對於這種用途，我們應該認識另一種專為生成模型設計的架構—— <strong>生成對抗網路</strong>, 簡稱 GAN。

GAN 的主要概念是讓兩個神經網路彼此對抗地進行訓練：

<img src="../../../../../translated_images/zh-TW/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> 圖片來源： [Dmitry Soshnikov](http://soshnikov.com)

> ✅ 詞彙補充：
> * <strong>生成器</strong> 是一種接收隨機向量，並據此產生影像的網路
> * <strong>判別器</strong> 是一種接收影像，並判斷影像是否為真實影像的網路 (來自訓練資料集)，或是由生成器產生的影像。它本質上是一個影像分類器。

### 判別器

判別器的架構與一般的影像分類網路並無不同。在最簡單的情況下，它可以是全連接分類器，但更可能會是 [卷積網路](../07-ConvNets/README.md).

> ✅ 以卷積網路為基礎的 GAN 稱為 [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

CNN 判別器由以下幾層組成：數個卷積層與池化層 (空間尺寸逐漸縮小) 接著是一或多個全連接層，用來取得「特徵向量」，最後再接上二元分類器。

> ✅ 在此情境中，「池化」是一種縮小影像尺寸的技術。「池化層會將某一層中神經元群集的輸出合併為下一層中的單一神經元，以此縮減資料的維度。」—— [來源](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### 生成器

生成器稍微複雜一些。你可以把它視為反向的判別器。從潛在向量開始 (而不是特徵向量)，它會先透過全連接層將向量轉換為所需的尺寸/形狀，接著進行反卷積與升頻放大。這類似於 <em>解碼器</em> 的 [自動編碼器](../09-Autoencoders/README.md).

> ✅ 由於卷積層是以線性濾波器掃描影像的方式實作，反卷積本質上與卷積相似，也可以使用相同的層邏輯來實作。

<img src="../../../../../translated_images/zh-TW/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> 圖片來源： [Dmitry Soshnikov](http://soshnikov.com)

### 訓練 GAN

GAN 之所以稱為 <strong>對抗式</strong> 是因為生成器與判別器之間會持續競爭。在這個過程中，生成器和判別器都會不斷進步，因此網路能學會產生越來越好的圖片。

訓練分為兩個階段：

<em> <strong>訓練判別器</strong>. 這項任務相當直接：我們使用生成器產生一批影像，並將它們標記為 0（代表假影像）；再從輸入資料集中取出一批影像 (並標記為 1（代表真實影像）)。接著取得 </em>判別器損失*, 並進行反向傳播。
* <strong>訓練生成器</strong>. 這稍微複雜一些，因為我們無法直接得知生成器的預期輸出。我們取由生成器和判別器串接而成的整個 GAN 網路，輸入一些隨機向量，並預期輸出為 1 (代表真實影像)。接著凍結判別器的參數 (因為我們不希望它在此步驟中接受訓練)，然後進行反向傳播。

在這個過程中，生成器和判別器的損失都不會大幅下降。理想情況下，兩者應該會來回震盪，反映出兩個網路的效能都在提升。

## ✍️ 練習：GAN

* [TensorFlow/Keras GAN 筆記本](GANTF.ipynb)
* [PyTorch GAN 筆記本](GANPyTorch.ipynb)

### GAN 訓練的問題

眾所皆知，GAN 特別難以訓練。以下是幾個常見問題：

* <strong>模式崩潰</strong>. 生成器只產生種類有限、能騙過判別器的影像，而無法掌握訓練資料的多樣性。
* <strong>對超參數敏感</strong>. 你常會發現 GAN 完全無法收斂，但接著只要突然降低學習率，就能開始收斂。
* 維持生成器與判別器之間的 <strong>平衡</strong> 。許多情況下，判別器損失會相當快速地降至零，導致生成器無法繼續訓練。為了解決這個問題，我們可以嘗試為生成器和判別器設定不同的學習率，或是在判別器損失已經很低時跳過判別器訓練。
* 訓練 <strong>高解析度影像</strong>. 這個問題與自動編碼器面臨的問題相同：重建過多卷積網路層會造成影像偽影。通常會使用所謂的 <strong>漸進式成長</strong>, 方法來解決：先以低解析度影像訓練幾個層，然後再「解鎖」或新增其他層。另一種解法是在層之間加入額外連接，並同時訓練多種解析度，詳情請參閱這篇 [多尺度梯度 GAN 論文](https://arxiv.org/abs/1903.06048) 。

## 風格轉換

GAN 是產生藝術影像的絕佳方式。另一種有趣的技術稱為 <strong>風格轉換</strong>, 它會使用一張 <strong>內容影像</strong>, 並以不同風格重新繪製，套用來自 <strong>風格影像</strong>. 

其運作方式如下：
* 我們從一張隨機雜訊影像開始 (或是從內容影像開始；不過為了方便理解，從隨機雜訊開始會比較容易)
* 我們的目標是產生一張同時接近內容影像和風格影像的圖。這會由兩個損失函數決定：
   - <strong>內容損失</strong> 根據 CNN 在某些層中從目前影像和內容影像擷取的特徵計算而得
   - <strong>風格損失</strong> 則是以一種巧妙的方法，利用 Gram 矩陣計算目前影像與風格影像之間的差異 (更多詳情請參閱 [範例筆記本](StyleTransfer.ipynb))
* 為了讓影像更平滑並去除雜訊，我們也會加入 <strong>變化損失</strong>, 它會計算相鄰像素之間的平均距離
* 主要的最佳化迴圈會使用梯度下降調整目前影像 (或使用其他最佳化演算法) 以最小化總損失；總損失是三種損失的加權總和。 

## ✍️ 範例： [風格轉換](StyleTransfer.ipynb)

## 現代方法：託管影像模型

如今，許多影像產生器和編輯器採用的是擴散模型，而非 GAN。擴散模型會從隨機雜訊開始，並在文字提示的引導下逐步去除雜訊。如果你想試用這類託管模型，可以參閱選修的 [MAI 影像模型實驗室](../X1-MAIVision/README.md) ，了解如何產生及編輯影像。這需要 Azure 帳戶，每張影像都會產生費用，而且截至 2026-12-11，僅在一個模型上進行過即時測試。它並不能取代本課程：在這裡，你會學到生成器和判別器如何彼此對抗地進行訓練。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## 結論

在本課程中，你學到了 GAN 以及如何訓練 GAN。你也學到了這類神經網路可能面臨的特殊挑戰，以及克服這些挑戰的一些策略。

## 🚀 挑戰

請執行 [風格轉換筆記本](StyleTransfer.ipynb) 並使用你自己的影像。

## 複習與自學

如需參考，請閱讀以下資源，進一步了解 GAN：

* Marco Pasini， [我花一年訓練 GAN 所學到的 10 件事](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
<em> [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN)，一種 </em>事實上的* 值得參考的 GAN 架構
* [使用 Azure ML 以 GAN 創作生成藝術](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## 作業

重新使用與本課程相關的兩個筆記本之一，並以你自己的影像重新訓練 GAN。你能創作出什麼？

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->