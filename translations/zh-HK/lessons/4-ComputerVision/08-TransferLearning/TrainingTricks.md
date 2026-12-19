# 深度學習訓練技巧

隨着神經網絡變得愈來愈深，訓練過程亦變得愈來愈具挑戰性。其中一個主要問題稱為 [梯度消失](https://en.wikipedia.org/wiki/Vanishing_gradient_problem) 或 [梯度爆炸](https://deepai.org/machine-learning-glossary-and-terms/exploding-gradient-problem#:~:text=Exploding%20gradients%20are%20a%20problem,updates%20are%20small%20and%20controlled.). [這篇文章](https://towardsdatascience.com/the-vanishing-exploding-gradient-problem-in-deep-neural-networks-191358470c11) 對這些問題作了很好的介紹。

要令深層網絡的訓練更有效率，可以使用幾種技巧。

## 將數值維持在合理範圍內

為了令數值計算更穩定，我們要確保神經網絡中的所有數值都維持在合理的尺度內，通常是 [-1..1] 或 [0..1]。這並非非常嚴格的要求，但浮點運算的特性是，不同量級的數值無法準確地一起運算。例如，若我們將 10<sup>-10</sup> 和 10<sup>10</sup>相加，結果很可能是 10<sup>10</sup>，因為較小的數值會被「轉換」成與較大數值相同的量級，因而失去尾數。

大部分激活函數在 [-1..1]附近都有非線性，因此將所有輸入數據縮放至 [-1..1] 或 [0..1] 範圍內是合理的。

## 初始權重設定

理想情況下，數值經過網絡各層後應維持在相同範圍。因此，重要的是以能保留數值分佈的方式初始化權重。

常態分佈 **N(0,1)** 並非好方法，因為如果有 *n* 個輸入，輸出的標準差會是 *&radic;n*, 而數值很可能會超出 [0..1] 範圍。

以下是常用的初始設定方法：

 * 均勻分佈 -- `uniform`
 * **N(0,1/n)** -- `gaussian`
 * **N(0,1/&radic;n_in)** 可確保對於平均值為 0、標準差為 1 的輸入，平均值相同，/標準差亦會維持不變
 * **N(0,&radic;2/(n_in+n_out))** -- 即所謂的 **Xavier 初始化** (`glorot`)，有助於在前向和反向傳播期間將訊號維持在範圍內

## 批次正規化

即使權重初始化得當，訓練期間權重仍可能變得任意大或小，令訊號超出適當範圍。我們可以使用其中一種 <strong>正規化</strong> 技術來將訊號拉回適當範圍。這類技術有好幾種 (權重正規化、層正規化)，而最常用的是批次正規化。

批次正規化的 <strong>批次正規化</strong> 概念是考慮小批次中的所有數值，並進行正規化， (即減去平均值，再除以標準差) ，計算依據是這些數值。它的實作方式是一個網絡層，在套用權重後、激活函數前進行正規化。結果是我們很可能取得更高的最終準確度，並加快訓練速度。

以下是 [原始論文](https://arxiv.org/pdf/1502.03167.pdf) ，介紹批次正規化；還有 [維基百科上的說明](https://en.wikipedia.org/wiki/Batch_normalization)，以及 [一篇很好的入門網誌文章](https://towardsdatascience.com/batch-normalization-in-3-levels-of-understanding-14c2da90a338) (和一篇 [俄文文章](https://habrahabr.ru/post/309302/)).

## Dropout

**Dropout** 是一種有趣的技巧，會在訓練期間隨機移除一定比例的神經元。它亦以一個網絡層實作，並有一個參數 (要移除的神經元比例，通常為 10%-50%)；訓練期間，該層會將輸入向量中的隨機元素設為零，再傳送至下一層。

這可能聽起來有點奇怪，但你可以在這個筆記本中看到 Dropout 對訓練 MNIST 數字分類器的影響， [`Dropout.ipynb`](Dropout.ipynb) 它能加快訓練速度，並讓我們以較少的訓練週期達到更高的準確度。

這種效果可以從幾個角度解釋：

 * 可以將它視為對模型的一種隨機衝擊，令最佳化過程脫離局部最小值
 <em> 亦可以將它視為 </em>隱式模型平均*, ，因為可以說，在 Dropout 期間，我們訓練的是略有不同的模型

> *有人認為，醉酒的人嘗試學習某些東西後，第二天早上會比清醒的人記得更牢，因為有些神經元失常的大腦會更努力適應，以掌握其中的意思。我們從未親身測試過這說法是否屬實*

## 防止過度擬合

深度學習其中一個非常重要的方面，是能夠防止 [過度擬合](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)。雖然使用非常強大的神經網絡模型可能很吸引，但我們應時刻平衡模型參數數量與訓練樣本數量。

> 請確保你明白我們之前介紹過的 [過度擬合](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting) 概念!

防止過度擬合有幾種方法：

 * 提早停止 -- 持續監察驗證集上的誤差，並在驗證誤差開始上升時停止訓練。
 * 明確權重衰減 / 正則化 -- 對權重絕對值較大的情況，在損失函數中加入額外懲罰，以免模型產生非常不穩定的結果
 * 模型平均 -- 訓練多個模型，然後將結果取平均。這有助減少方差。
 * Dropout (隱式模型平均)

## 最佳化器 / 訓練算法

訓練的另一個重要方面，是選擇合適的訓練算法。雖然傳統的 <strong>梯度下降</strong> 是合理的選擇，但有時可能太慢，或會導致其他問題。

在深度學習中，我們會使用 <strong>隨機梯度下降法</strong> (SGD)，即對從訓練集隨機選取的小批次套用梯度下降。權重會按以下公式調整：

w<sup>t+1</sup> = w<sup>t</sup> - &eta;&nabla;&lagran;

### 動量

在 **動量 SGD**, 中，我們會保留一部分來自前幾步的梯度。這就像我們帶着慣性向某個方向移動時，受到來自另一個方向的推力，軌跡不會立即改變，而會保留部分原有的移動方向。這裏我們引入另一個向量 v 來表示 <em>速度</em>:

* v<sup>t+1</sup> = &gamma; v<sup>t</sup> - &eta;&nabla;&lagran;
* w<sup>t+1</sup> = w<sup>t</sup>+v<sup>t+1</sup>

這裏的參數 &gamma; 表示我們考慮慣性的程度： &gamma;=0 對應傳統 SGD； &gamma;=1 則是純粹的運動方程。

### Adam、Adagrad 等

由於每一層都會將訊號乘以某個矩陣 W<sub>i</sub>，視乎 ||W<sub>i</sub>||，梯度可能會減弱並接近 0，亦可能無止境地增大。這正是梯度爆炸和/梯度消失問題的本質。

解決這個問題的方法之一，是在公式中只使用梯度的方向，而忽略其絕對值，即

w<sup>t+1</sup> = w<sup>t</sup> - &eta;(&nabla;&lagran;/||&nabla;&lagran;||)，其中 ||&nabla;&lagran;|| = &radic;&sum;(&nabla;&lagran;)<sup>2</sup>

這個算法稱為 **Adagrad**. 其他使用相同概念的算法包括： **RMSProp**, **Adam**

> **Adam** 被認為是許多應用中非常有效率的算法，所以如果你不確定該用哪一個，就用 Adam。

### 梯度裁剪

梯度裁剪是上述概念的延伸。當 ||&nabla;&lagran;|| &le; &theta;時，我們會在權重最佳化中使用原始梯度；當 ||&nabla;&lagran;|| > &theta; 時，則將梯度除以其範數。這裏的 &theta; 是參數，在大部分情況下可以設為 &theta;=1 或 &theta;=10.

### 學習率衰減

訓練成效往往取決於學習率參數 &eta;。合理地推斷，較大的 &eta; 會令訓練更快，這通常是我們在訓練初期所希望的；之後較小的 &eta; 則讓我們可以微調網絡。因此，在大部分情況下，我們希望在訓練過程中逐步降低 &eta; 。

可以透過將 &eta; 乘以某個數值來做到 (，例如 0.98) ，每個訓練週期後調整一次；亦可以使用較複雜的 <strong>學習率排程</strong>.

## 不同的網絡架構

為問題選擇合適的網絡架構可能有點棘手。一般而言，我們會選擇已證實適用於特定任務的架構， (或類似的任務)。以下是 [一份很好的概覽](https://www.topbots.com/a-brief-history-of-neural-network-architectures/) ，介紹用於電腦視覺的神經網絡架構。

> 選擇的架構必須有足夠能力應付現有的訓練樣本數量。選擇過於強大的模型可能會導致 [過度擬合](../../3-NeuralNetworks/05-Frameworks/README.md#overfitting)

另一個好方法，是使用能自動調整至所需複雜程度的架構。在某程度上， **ResNet** 架構和 **Inception** 都能自我調整。 [更多電腦視覺架構的資料](../07-ConvNets/CNN_Architectures.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->