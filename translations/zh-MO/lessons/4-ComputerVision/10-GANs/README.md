# 生成對抗網絡

在上一節中，我們學習了 <strong>生成模型</strong>: 可以生成與訓練資料集中的圖像相似的新圖像的模型。VAE 是生成模型的一個很好的例子。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/19)

但是，如果我們嘗試使用 VAE 生成一些真正有意義的內容，例如一幅解像度合理的畫作，就會發現訓練難以收斂。對於這種用途，我們應該了解另一種專門針對生成模型的架構—— <strong>生成對抗網絡</strong>, 或稱 GAN。

GAN 的主要概念是讓兩個神經網絡互相對抗地進行訓練：

<img src="../../../../../translated_images/zh-MO/gan_architecture.8f3a5ab62b8d5d69.webp" width="70%" alt="GAN architecture: a generator turns a noise vector into a fake painting; the discriminator must tell fake paintings from real ones."/>

> 圖片由 [Dmitry Soshnikov](http://soshnikov.com)

> ✅ 詞彙小補充：
> * <strong>生成器</strong> 是一個接收隨機向量，並以圖像作為輸出的網絡
> * <strong>判別器</strong> 是一個接收圖像，並判斷它是否為真實圖像的網絡 (來自訓練資料集)，還是由生成器生成。它本質上是一個圖像分類器。

### 判別器

判別器的架構與一般圖像分類網絡並無不同。在最簡單的情況下，它可以是全連接分類器，但更常見的會是 [卷積網絡](../07-ConvNets/README.md).

> ✅ 以卷積網絡為基礎的 GAN 稱為 [DCGAN](https://arxiv.org/pdf/1511.06434.pdf)

CNN 判別器由以下幾層組成：數個卷積層及池化層 (空間尺寸逐漸縮小) 然後是一層或多層全連接層，以取得「特徵向量」，最後接上二元分類器。

> ✅ 此處的「池化」是一種縮小圖像尺寸的技術。「池化層會把某一層中神經元群組的輸出合併成下一層的一個神經元，從而縮減資料維度。」—— [來源](https://wikipedia.org/wiki/Convolutional_neural_network#Pooling_layers)

### 生成器

生成器稍為複雜一些。你可以把它視為判別器的反向版本。從一個潛在向量開始 (而不是特徵向量)，它會先透過全連接層將向量轉換成所需的大小/和形狀，接着進行反卷積及放大。這與 <em>解碼器</em> 部分相似，見於 [自編碼器](../09-Autoencoders/README.md).

> ✅ 由於卷積層是以線性濾波器掃過圖像的方式實作，反卷積本質上與卷積相似，並可使用相同的層邏輯實作。

<img src="../../../../../translated_images/zh-MO/gan_arch_detail.46b95fd366f8e543.webp" width="70%" alt="DCGAN in detail: the generator reshapes 100 random numbers and applies two deconvolution layers to make a flower painting; the discriminator passes an image through convolution layers to a feature vector and a classifier."/>

> 圖片由 [Dmitry Soshnikov](http://soshnikov.com)

### 訓練 GAN

GAN 稱為 <strong>對抗式</strong> ，因為生成器與判別器之間持續競爭。在這個過程中，生成器和判別器都會不斷改進，因此網絡會學習生成愈來愈好的圖像。

訓練分為兩個階段：

<em> <strong>訓練判別器</strong>. 這項任務相當直接：由生成器生成一批圖像，並標記為 0（代表假圖像）；再從輸入資料集中取一批圖像 (並標記為 1（真實圖像）)。這樣便會得到一些 </em>判別器損失*, 並進行反向傳播。
* <strong>訓練生成器</strong>. 這稍為複雜一些，因為我們無法直接得知生成器的預期輸出。我們取由生成器和判別器串接而成的整個 GAN 網絡，輸入一些隨機向量，並期望結果為 1 (，即對應真實圖像)。然後凍結判別器的參數 (（此步驟中我們不希望訓練判別器）)，再進行反向傳播。

在這個過程中，生成器和判別器的損失都不會大幅下降。在理想情況下，兩者的損失應該會起伏，反映兩個網絡的表現都在改善。

## ✍️ 練習：GAN

* [GAN 筆記本（TensorFlow/Keras）](GANTF.ipynb)
* [PyTorch 中的 GAN 筆記本](GANPyTorch.ipynb)

### GAN 訓練的問題

GAN 一向以難以訓練見稱。以下是幾個常見問題：

* <strong>模式崩潰</strong>. 生成器只產生種類有限、足以欺騙判別器的圖像，而未能呈現訓練資料的多樣性。
* <strong>對超參數敏感</strong>. 通常會看到 GAN 完全無法收斂，之後學習率突然下降，令其開始收斂。
* 維持生成器與判別器之間的 <strong>平衡</strong> 。在很多情況下，判別器損失會很快降至零，令生成器無法繼續訓練。要解決這個問題，可以嘗試為生成器和判別器設定不同的學習率，或在損失已經很低時跳過判別器訓練。
* 訓練 <strong>高解像度圖像</strong>. 這與自編碼器的問題相同：重建太多卷積網絡層會產生瑕疵。這個問題通常透過所謂的 <strong>漸進式增長</strong>, 解決：先以低解像度圖像訓練數個層，然後再「解鎖」或加入其他層。另一個方法是在層之間加入額外連接，並同時訓練多種解像度——詳情請參閱這篇 [Multi-Scale Gradient GANs 論文](https://arxiv.org/abs/1903.06048) 。

## 風格轉換

GAN 是生成藝術圖像的好方法。另一種有趣的技術稱為 <strong>風格轉換</strong>, ，它會取一張 <strong>內容圖像</strong>, ，並以不同風格重新繪製，套用 <strong>風格圖像中的濾鏡</strong>. 

。其運作方式如下：
* 我們從一張隨機雜訊圖像開始 (（或以內容圖像開始，但為了方便理解，從隨機雜訊開始會較容易）)
* 我們的目標是建立一張同時接近內容圖像和風格圖像的圖像。這會由兩個損失函數決定：
   - <strong>內容損失</strong> 根據 CNN 在某些層從目前圖像和內容圖像中提取的特徵計算
   - <strong>風格損失</strong> 以巧妙的方式，透過 Gram 矩陣計算目前圖像與風格圖像之間的差異 (（詳情請參閱 [範例筆記本](StyleTransfer.ipynb))
* 為了令圖像更平滑並去除雜訊，我們亦會加入 <strong>變分損失</strong>, 用以計算相鄰像素之間的平均距離
* 主要的最佳化迴圈會使用梯度下降調整目前圖像 (（或其他最佳化演算法）) 以最小化總損失，而總損失是三種損失的加權總和。 

## ✍️ 範例： [風格轉換](StyleTransfer.ipynb)

## 新趨勢：託管式圖像模型

現時，許多圖像生成器和編輯器都採用擴散模型，而非 GAN。擴散模型從隨機雜訊開始，在文字提示的引導下逐步去除雜訊。如果你想試用這類託管模型，可選擇 [MAI image models lab](../X1-MAIVision/README.md) ，了解如何生成和編輯圖像。此服務需要 Azure 帳戶，每張圖像均需付費，並於 2026-12-11 在一個模型上進行了即時測試。它並不會取代本課程：在此你會學習生成器和判別器如何互相對抗地訓練。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/20)

## 總結

在本課中，你學習了 GAN 及其訓練方法，也了解了這類神經網絡可能面對的特殊挑戰，以及一些克服挑戰的策略。

## 🚀 挑戰

使用你自己的圖像執行 [風格轉換筆記本](StyleTransfer.ipynb) 。

## 複習及自學

如需參考，請透過以下資源進一步了解 GAN：

* Marco Pasini， [我訓練 GAN 一年的十項心得](https://towardsdatascience.com/10-lessons-i-learned-training-generative-adversarial-networks-gans-for-a-year-c9071159628)
<em> [StyleGAN](https://en.wikipedia.org/wiki/StyleGAN)，一種 </em>業界事實標準* 值得考慮的 GAN 架構
* [在 Azure ML 上使用 GAN 創作生成藝術](https://soshnikov.com/scienceart/creating-generative-art-using-gan-on-azureml/)

## 作業

重溫與本課相關的兩個筆記本其中一個，並使用你自己的圖像重新訓練 GAN。你能創作出甚麼？

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->