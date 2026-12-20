# 深度學習訓練技巧

隨着神經網絡變得愈來愈深，其訓練過程亦變得愈來愈具挑戰性。其中一個主要問題稱為 [梯度消失](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) 或 [梯度爆炸](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [本文](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) 對這些問題作出了很好的介紹。

為了令深度網絡的訓練更有效率，可以使用幾種技巧。

## 將數值維持在合理範圍內

為了令數值運算更加穩定，我們要確保神經網絡中的所有數值都維持在合理的範圍內，通常是 [-1..1] 或 [0..1]。這並非非常嚴格的要求，但浮點運算的特性是，量級不同的數值不能準確地一同運算。例如，若我們將 10<sup>-10</sup> 與 10<sup>10</sup>相加，很可能會得到 10<sup>10</sup>，因為較小的數值會被「轉換」至與較大數值相同的量級，因此尾數便會遺失。

大部分啟動函數都在 [-1..1]附近具有非線性，因此將所有輸入資料縮放至 [-1..1] 或 [0..1] 範圍內是合理的。

## 初始權重設定

理想情況下，數值經過網絡各層後應維持在相同範圍。因此，重要的是以能保留數值分佈的方式初始化權重。

常態分佈 **N(0,1)** 並非好選擇，因為如果有 <em>個</em> 輸入，輸出的標準差會是 *&radic;n*, 而數值亦很可能跳出 [0..1] 範圍。

以下初始化方法經常會用到：

 * 均勻分佈 -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** 可確保輸入的平均值為 0、標準差為 1 時，相同的平均值/和標準差會維持不變
 * **N(0,&radic;2/(n_in+n_out))** -- 即所謂的 **Xavier 初始化** (`glorot`)，有助於在前向和反向傳播期間將訊號維持在合理範圍內

## 批次正規化

即使妥善初始化權重，訓練期間權重仍可能變得任意大或小，令訊號超出合理範圍。我們可以使用其中一種 <strong>正規化</strong> 技術將訊號恢復至合理範圍。雖然有好幾種 (權重正規化、層正規化)，最常用的是批次正規化。

其 <strong>批次正規化</strong> 的概念是考慮小批次中的所有數值，並根據這些數值進行正規化 (即減去平均值，再除以標準差) 。它以網絡層的形式實現，在套用權重後、啟動函數前進行正規化。因此，我們很可能取得較高的最終準確度，並加快訓練速度。

以下是 [原始論文](https://arxiv.org/pdf/1502.03167.pdf) ，以及有關批次正規化的 [維基百科解說](https://en.wikipedia.org/wiki/Batch_normalization)，還有 [一篇很好的入門網誌文章](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (以及其 [俄文版本](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** 是一種有趣的技巧，會在訓練期間隨機移除一定百分比的神經元。它亦以網絡層的形式實現，並設有一個參數 (即要移除的神經元百分比，通常為 10%-50%)；訓練期間，它會將輸入向量中的隨機元素設為零，然後再傳送至下一層。

雖然這聽起來可能有點奇怪，但你可以在 [`Dropout.ipynb`](Dropout.ipynb) 筆記本中看到 Dropout 對 MNIST 數字分類器訓練的影響。它能加快訓練速度，並讓我們以較少的訓練週期取得更高的準確度。

這種效果可以從幾個角度解釋：

 * 可以將它視為一種對模型的隨機衝擊因素，令最佳化過程跳出局部極小值
 <em> 亦可以將它視為 </em>隱式模型平均*, ，因為可以說，使用 Dropout 時，我們訓練的是稍有不同的模型

> *有人說，醉酒的人嘗試學習某些東西後，翌日早上會比清醒的人記得更牢，因為部分神經元功能失常的大腦會更努力適應，從而理解其意思。我們從未親自測試過這說法是否屬實*

## 防止過度擬合

深度學習一個非常重要的方面，是能夠防止 [過度擬合](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)。雖然使用功能強大的神經網絡模型可能很吸引，但我們應時刻平衡模型參數的數量與訓練樣本的數量。

> 請確保你明白我們之前介紹過的 [過度擬合](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) 這個概念！!

防止過度擬合有幾種方法：

 * 提早停止 -- 持續監察驗證集上的誤差，並在驗證誤差開始上升時停止訓練。
 * 顯式權重衰減 / 正則化 -- 對權重絕對值較大的情況，在損失函數中加入額外懲罰，以防模型得出非常不穩定的結果
 * 模型平均 -- 訓練多個模型，然後將結果取平均。這有助於將變異減至最低。
 * Dropout (隱式模型平均)

## 最佳化器 / 訓練演算法

訓練的另一個重要方面，是選擇合適的訓練演算法。雖然傳統的 <strong>梯度下降</strong> 是合理的選擇，但有時可能太慢，或會引起其他問題。

在深度學習中，我們會使用 <strong>隨機梯度下降</strong> (SGD)，這是將梯度下降應用於從訓練集隨機抽取的小批次資料。權重會使用以下公式調整：

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### 動量

在 **動量 SGD**, 中，我們會保留前幾步梯度的一部分。這類似於我們帶着慣性移動時，若受到來自另一方向的推力，軌跡不會立即改變，而會保留原有運動的一部分。此處我們引入另一個向量 v，以表示 <em>速度</em>:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

此處的參數 &gamma; 表示我們考慮慣性的程度： &gamma;=0 對應傳統 SGD； &gamma;=1 則是純粹的運動方程。

### Adam、Adagrad 等

由於每一層都會將訊號乘以某個矩陣 W<sub>i</sub>，視乎 ||W<sub>i</sub>||，梯度可能會逐漸減小並接近 0，亦可能無止境地增大。這正是梯度爆炸和/梯度消失問題的本質。

其中一個解決方法是在方程中只使用梯度的方向，而忽略其絕對值，即

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||)，其中 ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

這個演算法稱為 **Adagrad**. 採用相同概念的其他演算法還有： **RMSProp**, **Adam**

> **Adam** 被視為許多應用中非常有效率的演算法，因此如果你不確定該使用哪一種，就使用 Adam。

### 梯度裁剪

梯度裁剪是上述概念的延伸。當 ||&nabla;&lagran;|| &le; &theta;時，我們會在權重最佳化中使用原始梯度；而當 ||&nabla;&lagran;|| > &theta; 時，則會將梯度除以其範數。此處的 &theta; 是個參數，在大部分情況下可以取 &theta;=1 或 &theta;=10.

### 學習率衰減

訓練能否成功，往往取決於學習率參數 &eta;。合理推測，較大的 &eta; 會帶來較快的訓練速度，這通常是我們在訓練初期所希望的；而較小的 &eta; 則能讓我們微調網絡。因此，大部分情況下，我們都希望在訓練過程中逐漸降低 &eta; 。

方法是將 &eta; 乘以某個數值 (例如 0.98) ，在每個訓練週期後執行一次；或使用更複雜的 <strong>學習率排程</strong>.

## 不同的網絡架構

為問題選擇合適的網絡架構可能並不容易。一般來說，我們會採用已證實適用於特定任務 (或類似任務)的架構。以下是關於電腦視覺神經網絡架構的 [良好概覽](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) 。

> 選擇的架構必須足以應付我們的訓練樣本數量。選用功能過於強大的模型可能會導致 [過度擬合](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

另一個好方法是採用能自動調整至所需複雜度的架構。在某程度上， **ResNet** 架構和 **Inception** 都能自我調整。 [更多關於電腦視覺架構的內容](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->