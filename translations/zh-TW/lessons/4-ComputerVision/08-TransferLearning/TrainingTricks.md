# 深度學習訓練技巧

隨著神經網路變得越來越深，訓練過程也變得愈來愈困難。其中一個主要問題稱為 [梯度消失](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) 或 [梯度爆炸](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [這篇文章](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) 對這些問題做了很好的介紹。

若要更有效率地訓練深度網路，可以使用幾種技巧。

## 將數值維持在合理範圍內

為了讓數值計算更穩定，我們希望確保神經網路中的所有數值都維持在合理的尺度內，通常是 [-1..1] 或 [0..1]。這不是非常嚴格的要求，但浮點數計算的特性是，不同量級的數值無法準確地一起運算。例如，若我們將 10<sup>-10</sup> 和 10<sup>10</sup>相加，很可能會得到 10<sup>10</sup>，因為較小的數值會被「轉換」成與較大數值相同的量級，因此尾數就會遺失。

大多數啟用函數在 [-1..1]附近都有非線性，因此將所有輸入資料縮放至 [-1..1] 或 [0..1] 的範圍是合理的。

## 初始權重設定

理想情況下，訊號通過網路層後仍應維持在相同範圍。因此，妥善初始化權重，讓數值分布得以維持，是很重要的。

常態分布 **N(0,1)** 不是個好主意，因為如果我們有 *n* 個輸入，輸出的標準差會是 *&radic;n*, ，而數值很可能會超出 [0..1] 的範圍。

以下是常用的初始化方法：

 * 均勻分布 -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** 可確保輸入的平均值為 0 且標準差為 1 時，平均值和/標準差會維持不變
 * **N(0,&radic;2/(n_in+n_out))** -- 也就是所謂的 **Xavier 初始化** (`glorot`)，有助於在前向與反向傳播期間讓訊號維持在合理範圍內

## 批次正規化

即使妥善初始化權重，訓練期間權重仍可能變得任意大或小，導致訊號超出合理範圍。我們可以使用其中一種 <strong>正規化</strong> 技術讓訊號回到合理範圍。這類技術有好幾種 (權重正規化、層正規化)，其中最常用的是批次正規化。

批次正規化的 <strong>概念</strong> 是將小批次中的所有數值納入考量，並進行正規化 (也就是減去平均值，再除以標準差) ，而這些數值是正規化的依據。它會以網路層的形式實作，在套用權重之後、啟用函數之前進行正規化。因此，我們通常能得到更高的最終準確率，並加快訓練速度。

以下是 [原始論文](https://arxiv.org/pdf/1502.03167.pdf) ，介紹批次正規化；還有 [維基百科上的說明](https://en.wikipedia.org/wiki/Batch_normalization)，以及 [一篇不錯的入門部落格文章](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (，以及 [俄文版](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** 是一種有趣的技巧，會在訓練期間隨機移除一定比例的神經元。它也會以網路層的形式實作，並有一個參數，表示 (要移除的神經元比例，通常為 10%-50%)，訓練期間會將輸入向量中的隨機元素設為零，再傳遞至下一層。

這聽起來或許有點奇怪，但你可以在這個 [`Dropout.ipynb`](Dropout.ipynb) 筆記本中查看 Dropout 對 MNIST 數字分類器訓練的影響。它能加快訓練速度，並讓我們在較少的訓練 epoch 中達到更高的準確率。

這種效果可以從幾個角度來解釋：

 * 可以將它視為對模型施加隨機的衝擊，使最佳化過程脫離局部最小值
 <em> 也可以將它視為 </em>隱式模型平均*, ，因為可以說，使用 Dropout 時，我們訓練的是略有不同的模型

> *有些人認為，醉酒的人嘗試學習某件事，隔天早上會比清醒的人記得更牢，因為部分神經元功能失常的大腦會更努力適應，以掌握其中的意義。我們自己從未測試過這是否屬實*

## 避免過度擬合

深度學習非常重要的一個面向，是能夠避免 [過度擬合](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)。雖然使用功能強大的神經網路模型可能很誘人，但我們應該始終讓模型參數數量與訓練樣本數量保持平衡。

> 請確認你了解我們先前介紹過的 [過度擬合](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) 這個概念!

避免過度擬合有幾種方法：

 * 提早停止 -- 持續監控驗證集上的誤差，並在驗證誤差開始增加時停止訓練。
 * 明確的權重衰減 / 正規化 -- 對權重絕對值較大的情況，在損失函數中加入額外懲罰，避免模型產生極不穩定的結果
 * 模型平均 -- 訓練多個模型，再將結果平均。這有助於降低變異數。
 * Dropout (隱式模型平均)

## 最佳化器 / 訓練演算法

訓練的另一個重要面向是選擇良好的訓練演算法。雖然傳統的 <strong>梯度下降</strong> 是合理的選擇，但有時速度可能太慢，或會導致其他問題。

在深度學習中，我們使用 <strong>隨機梯度下降</strong> (SGD)，也就是對從訓練集隨機選取的小批次資料套用梯度下降。權重會依照以下公式調整：

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### 動量

在 **動量 SGD**, 中，我們會保留前幾步梯度的一部分。這類似於我們帶著慣性往某個方向移動時，若受到來自不同方向的一擊，運動軌跡不會立刻改變，而會保留原本運動的一部分。在此我們引入另一個向量 v，代表 <em>速度</em>:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

此處的參數 &gamma; 表示我們納入慣性考量的程度： &gamma;=0 代表傳統 SGD； &gamma;=1 則是純粹的運動方程式。

### Adam、Adagrad 等

由於每一層都會將訊號乘上某個矩陣 W<sub>i</sub>，視 ||W<sub>i</sub>||而定，梯度可能會逐漸減小並接近 0，也可能無限增大。這正是梯度爆炸與/梯度消失問題的本質。

解決這個問題的方法之一，是在公式中只使用梯度的方向，忽略其絕對值，也就是

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||)，其中 ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

這個演算法稱為 **Adagrad**. 其他採用相同概念的演算法還有： **RMSProp**, **Adam**

> **Adam** 被認為是許多應用中效率非常高的演算法，因此如果不確定該用哪一種，就使用 Adam。

### 梯度裁剪

梯度裁剪是上述概念的延伸。當 ||&nabla;&lagran;|| &le; &theta;時，我們在權重最佳化中使用原始梯度；而當 ||&nabla;&lagran;|| > &theta; 時，則將梯度除以其範數。此處的 &theta; 是個參數，在大多數情況下可以設為 &theta;=1 或 &theta;=10.

### 學習率衰減

訓練成效往往取決於學習率參數 &eta;。我們可以合理推測，較大的 &eta; 會帶來較快的訓練速度，這通常是訓練初期所希望的；接著，較小的 &eta; 則能讓我們微調網路。因此，在大多數情況下，我們會希望在訓練過程中降低 &eta; 的值。

這可以透過將 &eta; 乘上某個數值來達成 (，例如 0.98) ，並在每個訓練 epoch 後執行；也可以使用更複雜的 <strong>學習率排程</strong>.

## 不同的網路架構

為問題選擇合適的網路架構可能不容易。通常，我們會採用已證實適用於特定任務 (或類似任務)的架構。以下是關於電腦視覺神經網路架構的 [不錯的概覽](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) 。

> 選擇的架構必須足以應付現有訓練樣本的數量。選擇過於強大的模型可能會導致 [過度擬合](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

另一個好方法是採用能自動調整至所需複雜度的架構。在某種程度上， **ResNet** 架構和 **Inception** 都能自行調整。 [更多關於電腦視覺架構的內容](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->