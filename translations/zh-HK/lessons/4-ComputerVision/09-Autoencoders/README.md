# 自編碼器

訓練 CNN 時，其中一個問題是我們需要大量已標記的資料。以圖像分類為例，我們需要將圖像分成不同類別，這需要人手處理。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/17)

不過，我們或許想使用原始 (未標記) 資料來訓練 CNN 特徵提取器，這稱為 <strong>自我監督式學習</strong>. 我們不使用標籤，而是將訓練圖像同時用作網絡的輸入和輸出。 <strong>自編碼器</strong> 的主要概念是設置一個 <strong>編碼器網絡</strong> 將輸入圖像轉換成某種 <strong>潛在空間</strong> (通常只是一個較小維度的向量)，然後由 <strong>解碼器網絡</strong>, 嘗試重建原始圖像。

> ✅ [自編碼器](https://wikipedia.org/wiki/Autoencoder) 是「一種用來學習未標記資料的有效編碼方式的人工神經網絡。」

由於我們訓練自編碼器的目標，是盡可能捕捉原始圖像中的資訊以準確重建圖像，因此網絡會嘗試找出輸入圖像的最佳 <strong>嵌入表示</strong> 以捕捉圖像的意義。

![自編碼器示意圖](../../../../../translated_images/zh-HK/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> 圖片來源： [Keras 部落格](https://blog.keras.io/building-autoencoders-in-keras.html)

## 自編碼器的應用情境

雖然重建原始圖像本身看來沒有甚麼用處，但自編碼器在以下幾種情境中特別有用：

* <strong>降低圖像維度以便視覺化</strong> 或 <strong>訓練圖像嵌入表示</strong>. 自編碼器通常比 PCA 得到更好的結果，因為它會考慮圖像的空間特性和階層式特徵。
* <strong>去噪</strong>, 即移除圖像中的雜訊。由於雜訊包含大量無用資訊，自編碼器無法將所有雜訊都納入相對較小的潛在空間，因此只會捕捉圖像的重要部分。訓練去噪模型時，我們以原始圖像為目標，並使用人為加入雜訊的圖像作為自編碼器的輸入。
* <strong>超解像</strong>, 提高圖像解像度。我們以高解像度圖像為目標，並使用較低解像度的圖像作為自編碼器的輸入。
* <strong>生成模型</strong>. 訓練好自編碼器後，可以使用解碼器部分從隨機潛在向量開始建立新物件。

## 變分自編碼器 (VAE)

傳統自編碼器會以某種方式降低輸入資料的維度，找出輸入圖像的重要特徵。不過，潛在向量通常沒有甚麼明確意義。換言之，以 MNIST 資料集為例，要判斷不同潛在向量對應哪些數字並不容易，因為彼此接近的潛在向量不一定會對應相同的數字。

另一方面，要訓練 <em>生成式</em> 模型，最好先了解潛在空間。這個想法引導我們使用 <strong>變分自編碼器</strong> (VAE).

VAE 是一種自編碼器，會學習預測潛在參數的 <em>統計分佈</em> ，即所謂的 <strong>潛在分佈</strong>. 例如，我們可能希望潛在向量呈常態分佈，其平均值為 z<sub>平均值</sub> ，標準差為 z<sub>sigma</sub> (平均值和標準差都是維度為 d 的向量)。VAE 中的編碼器會學習預測這些參數，然後解碼器從這個分佈中抽取一個隨機向量，以重建物件。

總結如下：

 * 根據輸入向量，我們會預測 `z_mean` 和 `z_log_sigma` (我們不直接預測標準差，而是預測它的對數)
 * 我們會從分佈中抽取一個向量 `sample` N(z<sub>平均值</sub>，exp(z<sub>log\_sigma</sub>))
 * 解碼器會嘗試使用 `sample` 作為輸入向量來解碼原始圖像

 <img src="../../../../../translated_images/zh-HK/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> 圖片來源： [這篇網誌文章](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) 作者：Isaak Dykeman

變分自編碼器使用複雜的損失函數，由兩部分組成：

* <strong>重建損失</strong> 這個損失函數用來衡量重建圖像與目標圖像有多接近 (可以是均方誤差（MSE）)。這與一般自編碼器使用的損失函數相同。
* **KL 損失**, 確保潛在變數的分佈接近常態分佈。它建基於 [Kullback-Leibler 散度](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) ，這是一種用來估算兩個統計分佈相似程度的度量。

VAE 的一個重要優點是，因為我們知道要從哪個分佈抽取潛在向量，所以可以相對輕易地生成新圖像。例如，如果我們使用 MNIST 上的二維潛在向量訓練 VAE，就可以改變潛在向量的各個分量來得到不同數字：

<img alt="vaemnist" src="../../../../../translated_images/zh-HK/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> 圖片作者： [Dmitry Soshnikov](http://soshnikov.com)

可以看到，當我們從潛在參數空間的不同區域取得潛在向量時，圖像會逐漸融合。我們亦可以將這個空間視覺化為二維：

<img alt="vaemnist cluster" src="../../../../../translated_images/zh-HK/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> 圖片作者： [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ 練習：自編碼器

透過以下相關筆記本進一步了解自編碼器：

* [TensorFlow 中的自編碼器](AutoencodersTF.ipynb)
* [PyTorch 中的自編碼器](AutoEncodersPyTorch.ipynb)

TensorFlow 筆記本的 VAE 部分使用了舊版 graph-mode API，與 Keras 3 不相容。如要使用目前的實作，請參閱 [Keras VAE 範例](https://keras.io/examples/generative/vae/).

## 自編碼器的特性

* <strong>資料專用</strong> ——自編碼器只適用於訓練時使用的圖像類型。例如，如果我們使用花卉訓練超解像網絡，它在處理人像時就不會有理想效果。這是因為網絡會利用從訓練資料集學到的特徵細節來提高圖像解像度。
<em> <strong>有損</strong> ——重建圖像與原始圖像並不相同。損失的性質由訓練時使用的 </em>損失函數* 決定
* 適用於 <strong>未標記資料</strong>

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## 總結

在本課中，你認識了 AI 研究人員可使用的各種自編碼器，並學習如何建構自編碼器，以及如何使用它們重建圖像。你亦了解了 VAE，以及如何利用它生成新圖像。

## 🚀 挑戰

在本課中，你學習了如何將自編碼器應用於圖像。它們亦可以用於音樂! 看看 Magenta 專案的 [MusicVAE](https://magenta.tensorflow.org/music-vae) 專案如何使用自編碼器學習重建音樂。試着用這個程式庫進行一些 [實驗](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) 看看你可以創作甚麼。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## 複習及自學

如需參考資料，請閱讀以下資源以進一步了解自編碼器：

* [使用 Keras 建構自編碼器](https://blog.keras.io/building-autoencoders-in-keras.html)
* [NeuroHive 的網誌文章](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [變分自編碼器詳解](https://kvfrans.com/variational-autoencoders-explained/)
* [條件式變分自編碼器](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## 作業

在 [這個使用 TensorFlow 的筆記本](AutoencodersTF.ipynb)結尾處，你會找到一項「任務」——請以此作為作業。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->