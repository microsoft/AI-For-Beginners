# 生成對抗網絡

在上一節中，我們學習了 <strong>生成模型</strong>: 這類模型可以生成與訓練資料集中的圖像相似的新圖像。VAE 是生成模型的一個好例子。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/19)

不過，如果我們嘗試使用 VAE 生成真正有意義的內容，例如合理解像度的畫作，就會發現訓練無法順利收斂。對於這種用途，我們應該了解另一種專為生成模型而設的架構—— <strong>生成對抗網絡</strong>, 或稱 GAN。

GAN 的主要概念是讓兩個神經網絡互相競爭訓練：

<img src="../../../../../translated_images/zh-HK/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> 圖片來源： [Dmitry Soshnikov](http://soshnikov.com)

> ✅ 一些術語：
> * <strong>生成器</strong> 是一個接收隨機向量，並以此生成圖像的網絡
> * <strong>判別器</strong> 是一個接收圖像，並判斷該圖像是否為真實圖像的網絡 (來自訓練資料集)，還是由生成器生成。它本質上是一個圖像分類器。

### 判別器

判別器的架構與一般圖像分類網絡並無不同。在最簡單的情況下，它可以是全連接分類器，但更常見的會是 [卷積網絡](../07-ConvNets/README.md).

> ✅ 以卷積網絡為基礎的 GAN 稱為 [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

CNN 判別器由以下幾層組成：多個卷積層及池化層 (空間尺寸逐漸縮小) 以及一個或多個全連接層，用來取得「特徵向量」，最後再接上二元分類器。

> ✅ 在這個情境中，「池化」是一種縮小圖像尺寸的技術。「池化層會將某一層中神經元群組的輸出合併成下一層中的單一神經元，從而減少資料的維度。」—— [來源](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### 生成器

生成器稍為複雜一點。你可以把它看成反向的判別器。它從一個潛在向量開始 (而不是特徵向量)，並透過全連接層將其轉換成所需尺寸的/形狀，接着進行反卷積及升頻。這與 <em>解碼器</em> 部分相似，屬於 [自編碼器](../09-Autoencoders/README.md).

> ✅ 由於卷積層是以線性濾波器掃過圖像的方式實作，反卷積本質上與卷積相似，因此可以使用相同的層邏輯實作。

<img src="../../../../../translated_images/zh-HK/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> 圖片來源： [Dmitry Soshnikov](http://soshnikov.com)

### 訓練 GAN

GAN 稱為 <strong>對抗式</strong> 網絡，因為生成器與判別器之間會持續競爭。在這個過程中，生成器和判別器都會有所改進，因此網絡會學懂生成愈來愈好的圖像。

訓練分為兩個階段：

<em> <strong>訓練判別器</strong>. 這項工作相當直接：我們用生成器生成一批圖像，並將它們標記為 0，代表假圖像；再從輸入資料集取出一批圖像 (並標記為 1，代表真實圖像)。我們會取得一些 </em>判別器損失*, 並進行反向傳播。
* <strong>訓練生成器</strong>. 這稍為複雜一點，因為我們不知道生成器的預期輸出。我們取出由生成器及其後的判別器組成的整個 GAN 網絡，輸入一些隨機向量，並預期結果為 1 (即代表真實圖像)。然後我們會凍結判別器的參數 (因為我們不想在這個階段訓練判別器)，再進行反向傳播。

在這個過程中，生成器和判別器的損失都不會大幅下降。在理想情況下，兩者應該會振盪，反映兩個網絡的效能都在提升。

## ✍️ 練習：GAN

* [TensorFlow/Keras GAN 筆記本](GANTF.ipynb)
* [PyTorch GAN 筆記本](GANPyTorch.ipynb)

### GAN 訓練的問題

GAN 一向以難以訓練見稱。以下是一些常見問題：

* <strong>模式崩潰</strong>. 生成器只會生成種類有限、能騙過判別器的圖像，而無法呈現訓練資料的多樣性。
* <strong>對超參數敏感</strong>. 你往往會發現 GAN 完全無法收斂，之後學習率突然下降，才開始收斂。
* 維持生成器與判別器之間的 <strong>平衡</strong> 。在許多情況下，判別器損失會很快降至零，令生成器無法繼續訓練。要解決這個問題，我們可以為生成器和判別器設定不同的學習率，或者在損失已經很低時跳過判別器訓練。
* 訓練 <strong>高解像度圖像</strong>. 這與自編碼器遇到的問題相同，重建太多卷積網絡層會產生瑕疵，因而引發這個問題。一般會使用所謂的 <strong>漸進式增長</strong>, 方法來解決：先以低解像度圖像訓練少數幾層，再逐步「解鎖」或加入更多層。另一種方法是在各層之間加入額外連接，並同時訓練多種解像度——詳情請參閱這篇 [Multi-Scale Gradient GANs 論文](https://arxiv.org/abs/1903.06048) 。

## 風格轉換

GAN 是生成藝術圖像的好方法。另一種有趣的技術稱為 <strong>風格轉換</strong>, ，它會取一張 <strong>內容圖像</strong>, 並以不同風格重新繪製，套用來自 <strong>風格圖像</strong>. 

的濾鏡。運作方式如下：
* 我們從一張隨機雜訊圖像開始 (或以內容圖像開始，不過為了方便理解，從隨機雜訊開始會較容易)
* 我們的目標是建立一張同時接近內容圖像和風格圖像的圖像。這會由兩個損失函數決定：
   - <strong>內容損失</strong> 根據 CNN 在某些層中從目前圖像和內容圖像擷取的特徵計算
   - <strong>風格損失</strong> 以巧妙的方式，使用 Gram 矩陣計算目前圖像與風格圖像之間的差異 (詳情請參閱 [範例筆記本](StyleTransfer.ipynb))
* 為了令圖像更平滑並去除雜訊，我們亦會加入 <strong>變化損失</strong>, 用來計算相鄰像素之間的平均距離
* 主要的最佳化迴圈會使用梯度下降調整目前圖像 (或使用其他最佳化演算法) 以盡量減少總損失；總損失是三種損失的加權總和。 

## ✍️ 範例： [風格轉換](StyleTransfer.ipynb)

## 新方向：託管圖像模型

現時，許多圖像生成器和編輯器都以擴散模型而非 GAN 為基礎。擴散模型從隨機雜訊開始，在文字提示的引導下逐步去除雜訊。如果你想試用這類託管模型，可選修的 [MAI 圖像模型實驗室](../X1-MAIVision/README.md) 會示範如何生成及編輯圖像。你需要 Azure 帳戶，每張圖像都要付費；我們曾於 2026-12-11 使用其中一個模型進行即時測試。這不能取代本課程：在這裏，你會學習生成器與判別器如何互相競爭訓練。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## 總結

在本課中，你學習了 GAN 及其訓練方法。你亦了解了這類神經網絡會面對的特殊挑戰，以及一些克服這些挑戰的策略。

## 🚀 挑戰

試用 [風格轉換筆記本](StyleTransfer.ipynb) 並使用你自己的圖像。

## 複習及自學

如需參考資料，請閱讀以下有關 GAN 的資源：

* Marco Pasini， [我花一年訓練 GAN 學到的 10 個教訓](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
<em> [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN)，一種 </em>事實上的標準* GAN 架構，值得了解
* [使用 GAN 在 Azure ML 上創作生成藝術](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## 作業

重訪本課相關的兩個筆記本其中之一，並使用你自己的圖像重新訓練 GAN。你能創作出甚麼？

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->