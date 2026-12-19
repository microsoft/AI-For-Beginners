# 自編碼器

訓練 CNN 時，其中一個問題是我們需要大量已標記資料。以影像分類為例，我們需要將影像分成不同類別，這需要人手處理。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/17)

不過，我們可能想使用原始 (未標記) 資料來訓練 CNN 特徵提取器，這稱為 <strong>自我監督式學習</strong>. 我們不使用標籤，而是將訓練影像同時用作網絡的輸入和輸出。 <strong>自編碼器</strong> 的主要概念是設置一個 <strong>編碼器網絡</strong> 將輸入影像轉換成某種 <strong>潛在空間</strong> (通常只是一個較小維度的向量)，然後由 <strong>解碼器網絡</strong>, 將原始影像重建出來。

> ✅ 自 [編碼器](https://wikipedia.org/wiki/Autoencoder) 是「一種用於學習未標記資料的有效編碼的人工神經網絡」。

由於我們訓練自編碼器，是要盡可能擷取原始影像中的資訊，以準確地重建影像，因此網絡會嘗試找出最佳的 <strong>嵌入表示</strong> 來擷取輸入影像的含義。

![自編碼器示意圖](../../../../../translated_images/zh-MO/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> 圖片來自 [Keras 網誌](https://blog.keras.io/building-autoencoders-in-keras.html)

## 使用自編碼器的情境

雖然重建原始影像本身看來沒有甚麼用處，但自編碼器在以下幾種情境中特別有用：

* <strong>降低影像維度以便視覺化</strong> 或 <strong>訓練影像嵌入表示</strong>. 自編碼器通常比 PCA 效果更好，因為它會考慮影像的空間特性和階層式特徵。
* <strong>去噪</strong>, 即移除影像中的雜訊。雜訊包含大量無用資訊，自編碼器無法將其全部擬合到相對較小的潛在空間中，因此只會擷取影像的重要部分。訓練去噪器時，我們以原始影像為基礎，並使用人為加入雜訊的影像作為自編碼器的輸入。
* <strong>超解析度</strong>, 提高影像解析度。我們以高解析度影像為基礎，並使用低解析度影像作為自編碼器的輸入。
* <strong>生成式模型</strong>. 訓練自編碼器後，可使用解碼器部分以隨機潛在向量為起點建立新物件。

## 變分自編碼器 (VAE)

傳統自編碼器會以某種方式降低輸入資料的維度，找出輸入影像的重要特徵。然而，潛在向量往往難以理解。換言之，以 MNIST 資料集為例，要判斷不同潛在向量對應哪些數字並不容易，因為彼此接近的潛在向量未必會對應相同的數字。

另一方面，要訓練 <em>生成式</em> 模型，最好能對潛在空間有所了解。這個想法引出了 <strong>變分自編碼器</strong> (VAE).

VAE 是一種自編碼器，會學習預測潛在參數的 <em>統計分佈</em> ，即所謂的 <strong>潛在分佈</strong>. 例如，我們可能希望潛在向量呈常態分佈，其均值為 z<sub>均值</sub> ，標準差為 z<sub>標準差</sub> (均值和標準差都是維度為 d 的向量)。VAE 中的編碼器會學習預測這些參數，然後解碼器從此分佈中取出一個隨機向量，以重建物件。

總結如下：

 * 由輸入向量預測 `z_mean` 以及 `z_log_sigma` (我們不直接預測標準差，而是預測其對數)
 * 從分佈中取樣一個向量 `sample` N(z<sub>均值</sub>，exp(z<sub>log\_標準差</sub>))
 * 解碼器會嘗試使用 `sample` 作為輸入向量來解碼原始影像

 <img src="../../../../../translated_images/zh-MO/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> 圖片來自 [這篇網誌文章](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) 作者：Isaak Dykeman

變分自編碼器使用複雜的損失函數，由兩部分組成：

* <strong>重建損失</strong> 是一種用來衡量重建影像與目標影像相似程度的損失函數 (可以是均方誤差（MSE）)。它與一般自編碼器使用的損失函數相同。
* **KL 損失**, 確保潛在變數的分佈接近常態分佈。它以 [Kullback-Leibler 散度](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) 為基礎，這是一種用來估算兩個統計分佈相似程度的度量。

VAE 的一個重要優點是能讓我們相對容易地生成新影像，因為我們知道應從哪個分佈中抽取潛在向量。例如，如果我們使用 MNIST 上的二維潛在向量訓練 VAE，便可以改變潛在向量的分量，以取得不同的數字：

<img alt="vaemnist" src="../../../../../translated_images/zh-MO/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> 圖片作者： [Dmitry Soshnikov](http://soshnikov.com)

可以看到，當我們開始從潛在參數空間的不同區域取得潛在向量時，影像會逐漸融合。我們也可以將這個空間以二維方式視覺化：

<img alt="vaemnist cluster" src="../../../../../translated_images/zh-MO/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> 圖片作者： [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ 練習：自編碼器

可透過以下相關筆記本深入了解自編碼器：

* [TensorFlow 中的自編碼器](AutoencodersTF.ipynb)
* [PyTorch 中的自編碼器](AutoEncodersPyTorch.ipynb)

TensorFlow 筆記本中的 VAE 部分使用舊版圖模式 API，與 Keras 3 不相容。如要使用目前的實作，請參閱 [Keras VAE 範例](https://keras.io/examples/generative/vae/).

## 自編碼器的特性

* <strong>依賴特定資料</strong> — 只適用於訓練時使用的同類影像。例如，如果我們使用花卉訓練超解析度網絡，它便無法很好地處理人像。這是因為網絡會利用從訓練資料集學到的特徵中的細節，來生成更高解析度的影像。
<em> <strong>有損</strong> — 重建影像與原始影像並不相同。損失的性質由訓練時使用的 </em>損失函數* 所決定
* 適用於 <strong>未標記資料</strong>

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## 總結

在本課中，你認識了 AI 研究人員可使用的不同類型自編碼器，並學習如何建立自編碼器，以及如何利用它們重建影像。你也認識了 VAE，以及如何使用它生成新影像。

## 🚀 挑戰

在本課中，你學習了如何將自編碼器用於影像，但自編碼器也可以用於音樂。! 了解一下 Magenta 專案的 [MusicVAE](https://magenta.tensorflow.org/music-vae) 專案，它使用自編碼器學習重建音樂。試着用這個程式庫進行一些 [實驗](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) ，看看你能創作出甚麼。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## 複習與自學

如需參考資料，可閱讀以下資源，進一步了解自編碼器：

* [使用 Keras 建立自編碼器](https://blog.keras.io/building-autoencoders-in-keras.html)
* [NeuroHive 網誌文章](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [深入淺出地解釋變分自編碼器](https://kvfrans.com/variational-autoencoders-explained/)
* [條件式變分自編碼器](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## 作業

在 [這份使用 TensorFlow 的筆記本](AutoencodersTF.ipynb)的最後，你會找到一項「任務」——請將它作為作業。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->