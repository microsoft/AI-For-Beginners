# 自編碼器

訓練 CNN 時，其中一個問題是我們需要大量標記資料。以影像分類為例，我們需要將影像分成不同類別，這需要人工處理。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/17)

然而，我們可能會想使用原始 (未標記的) 資料來訓練 CNN 特徵擷取器，這稱為 <strong>自我監督式學習</strong>. 我們不使用標籤，而是將訓練影像同時作為網路的輸入和輸出。 <strong>自編碼器</strong> 的主要概念是使用一個 <strong>編碼器網路</strong> 將輸入影像轉換為某種 <strong>潛在空間</strong> (通常只是一個維度較小的向量)，接著由 <strong>解碼器網路</strong>, 嘗試重建原始影像。

> ✅ [自編碼器](https://wikipedia.org/wiki/Autoencoder) 是「一種用來學習未標記資料之有效編碼的人工神經網路。」

由於我們訓練自編碼器時，會盡可能擷取原始影像中的資訊，以精確重建影像，因此網路會嘗試找出最適合的 <strong>嵌入表示</strong> 來擷取輸入影像的語意。

![自編碼器示意圖](../../../../../translated_images/zh-TW/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> 圖片來源： [Keras 部落格](https://blog.keras.io/building-autoencoders-in-keras.html)

## 自編碼器的使用情境

雖然重建原始影像本身看起來沒有什麼用處，但自編碼器在以下幾種情境中特別有用：

* <strong>降低影像維度以利視覺化</strong> 或 <strong>訓練影像嵌入表示</strong>. 自編碼器通常比 PCA 的效果更好，因為它會考量影像的空間特性和階層式特徵。
* <strong>去雜訊</strong>, 也就是移除影像中的雜訊。由於雜訊包含許多無用資訊，自編碼器無法將這些資訊全部擬合到相對較小的潛在空間中，因此只會擷取影像的重要部分。訓練去雜訊模型時，我們會以原始影像為目標，並使用人工加入雜訊的影像作為自編碼器的輸入。
* <strong>超解析度</strong>, 提高影像解析度。我們以高解析度影像為目標，並使用低解析度影像作為自編碼器的輸入。
* <strong>生成模型</strong>. 訓練自編碼器後，可以使用解碼器部分，從隨機的潛在向量開始建立新物件。

## 變分自編碼器 (VAE)

傳統自編碼器會以某種方式降低輸入資料的維度，找出輸入影像的重要特徵。然而，潛在向量往往不太容易理解。換句話說，以 MNIST 資料集為例，要找出不同潛在向量分別對應哪些數字並不容易，因為彼此接近的潛在向量不一定會對應到相同的數字。

另一方面，若要訓練 <em>生成式</em> 模型，最好能對潛在空間有所了解。這個想法引出了 <strong>變分自編碼器</strong> (VAE).

VAE 是一種會學習預測潛在參數 <em>統計分布</em> 的自編碼器，這種分布稱為 <strong>潛在分布</strong>. 例如，我們可能希望潛在向量呈常態分布，其平均值為 z<sub>平均值</sub> ，標準差為 z<sub>標準差</sub> (平均值和標準差都是維度為 d 的向量)。VAE 中的編碼器會學習預測這些參數，接著解碼器會從這個分布中取出一個隨機向量，以重建物件。

總結如下：

 * 根據輸入向量，我們會預測 `z_mean` 以及 `z_log_sigma` (我們不直接預測標準差本身，而是預測其對數)
 * 我們從分布 `sample` N(z<sub>平均值</sub>，exp(z<sub>對數\_標準差</sub>))
 * 解碼器會嘗試使用 `sample` 作為輸入向量來解碼原始影像

 <img src="../../../../../translated_images/zh-TW/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> 圖片來源： [這篇部落格文章](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) 作者：Isaak Dykeman

變分自編碼器使用複雜的損失函數，由兩個部分組成：

* <strong>重建損失</strong> 是用來表示重建影像與目標影像有多接近的損失函數 (可以使用均方誤差（MSE）)。這與一般自編碼器使用的損失函數相同。
* **KL 損失**, 可確保潛在變數的分布維持接近常態分布。它以 [Kullback-Leibler 散度](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) 為基礎，這是一種用來估算兩個統計分布相似程度的度量。

VAE 的一項重要優勢是，由於我們知道應從哪個分布取樣潛在向量，因此能相對輕易地生成新影像。例如，若我們在 MNIST 上使用 2D 潛在向量訓練 VAE，之後就可以改變潛在向量的各個分量，產生不同的數字：

<img alt="vaemnist" src="../../../../../translated_images/zh-TW/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> 圖片作者： [Dmitry Soshnikov](http://soshnikov.com)

可以觀察到，當我們從潛在參數空間的不同區域取得潛在向量時，影像會逐漸融合。我們也可以將這個空間視覺化為 2D：

<img alt="vaemnist cluster" src="../../../../../translated_images/zh-TW/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> 圖片作者： [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ 練習：自編碼器

請透過以下相關筆記本深入了解自編碼器：

* [使用 TensorFlow 的自編碼器](AutoencodersTF.ipynb)
* [使用 PyTorch 的自編碼器](AutoEncodersPyTorch.ipynb)

TensorFlow 筆記本中的 VAE 部分使用了舊版圖形模式 API，與 Keras 3 不相容。若要使用目前的實作，請參閱 [Keras VAE 範例](https://keras.io/examples/generative/vae/).

## 自編碼器的特性

* <strong>依賴資料類型</strong> — 自編碼器只適用於訓練時使用的影像類型。例如，若我們使用花朵影像訓練超解析度網路，它就無法很好地處理人像。這是因為網路會利用從訓練資料集學到的特徵細節，產生更高解析度的影像。
<em> <strong>有損</strong> — 重建後的影像與原始影像並不相同。有損程度取決於訓練時使用的 </em>損失函數* 。
* 適用於 <strong>未標記資料</strong>

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## 結論

在本課程中，你學到了 AI 研究人員可使用的各種自編碼器類型，也學會了如何建構自編碼器，以及如何使用它們重建影像。你也學到了 VAE，以及如何用它來生成新影像。

## 🚀 挑戰

在本課程中，你學到了如何將自編碼器用於影像。但它們也可以用於音樂! 看看 Magenta 專案的 [MusicVAE](https://magenta.tensorflow.org/music-vae) 專案，它使用自編碼器學習重建音樂。不妨用這個程式庫進行一些 [實驗](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) ，看看你能創作出什麼。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## 複習與自學

如需參考，請透過以下資源進一步閱讀自編碼器相關內容：

* [使用 Keras 建構自編碼器](https://blog.keras.io/building-autoencoders-in-keras.html)
* [NeuroHive 部落格文章](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [變分自編碼器解析](https://kvfrans.com/variational-autoencoders-explained/)
* [條件式變分自編碼器](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## 作業

在 [這份使用 TensorFlow 的筆記本](AutoencodersTF.ipynb)結尾處，你會找到一項「任務」——請將它作為作業。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->