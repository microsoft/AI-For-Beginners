# 循環神經網路

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/31)

在前面的章節中，我們使用了文字豐富的語意表示法，並在嵌入向量上方使用簡單的線性分類器。這種架構能擷取句子中各個詞彙的整體意義，但沒有考慮詞彙的 <strong>順序</strong> ，因為嵌入向量上方的聚合運算移除了原始文字中的這項資訊。由於這些模型無法建模詞彙順序，因此無法處理文字生成或問答等較複雜或模稜兩可的任務。

若要擷取文字序列的意義，我們需要使用另一種神經網路架構，稱為 <strong>循環神經網路</strong>, ，或稱 RNN。在 RNN 中，我們一次將句子中的一個符號傳入網路，而網路會產生某種 <strong>狀態</strong>, 接著我們會將這個狀態與下一個符號一起再次傳入網路。

![RNN](../../../../../translated_images/zh-TW/rnn.27f5c29c53d727b5.webp)

> 圖片由作者提供

給定輸入 token 序列 X<sub>0</sub>、…、X<sub>n</sub>，RNN 會建立一連串的神經網路區塊，並使用反向傳播端對端地訓練這個序列。每個網路區塊會將一組配對 (X<sub>i</sub>、S<sub>i</sub>) 作為輸入，並產生 S<sub>i+1</sub> 作為結果。最後的狀態 S<sub>n</sub> 或 (輸出 Y<sub>n</sub>) 會傳入線性分類器以產生結果。所有網路區塊共用相同的權重，並透過一次反向傳播端對端地訓練。

由於狀態向量 S<sub>0</sub>、…、S<sub>n</sub> 會在網路中傳遞，因此網路能學習詞彙之間的序列依賴關係。例如，當序列中的某處出現單字 *not* 時，網路可以學會否定狀態向量中的某些元素，進而表達否定。

> ✅ 由於上圖中所有 RNN 區塊的權重皆共用，因此也可以用一個區塊來表示同一張圖 (在右側) 並加上循環回饋迴路，將網路的輸出狀態傳回輸入端。

## RNN 細胞的結構

來看看簡單的 RNN 細胞如何組成。它會接收前一個狀態 S<sub>i-1</sub> 以及目前的符號 X<sub>i</sub> 作為輸入，並產生輸出狀態 S<sub>i</sub> (有時我們也會關心其他輸出 Y<sub>i</sub>，例如生成式網路的情況).

簡單的 RNN 細胞內部有兩個權重矩陣：一個會轉換輸入符號 (我們稱之為 W)，另一個則會轉換輸入狀態 (H)。在這種情況下，網路的輸出計算方式如下 &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b)，其中 &sigma; 是啟動函數，而 b 是額外的偏差項。

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/zh-TW/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> 圖片由作者提供

在許多情況下，輸入 token 會先經過嵌入層再進入 RNN，以降低維度。在這種情況下，若輸入向量的維度為 *emb_size*, 而狀態向量的維度為 *hid_size* ，則 W 的大小為 *emb_size*&times;*hid_size*, 而 H 的大小為 *hid_size*&times;*hid_size*.

## 長短期記憶 (LSTM)

傳統 RNN 的主要問題之一是所謂的 <strong>梯度消失</strong> 問題。由於 RNN 是透過一次反向傳播端對端地訓練，因此很難將誤差傳回網路的前幾層，導致網路無法學習相距較遠的 token 之間的關係。避免這個問題的方法之一，是引入 <strong>明確的狀態管理</strong> ，使用所謂的 <strong>閘門</strong>. 有兩種廣為人知的此類架構： <strong>長短期記憶</strong> (LSTM) 以及 <strong>閘控循環單元</strong> (GRU).

![長短期記憶細胞範例圖](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> 圖片來源待補

LSTM 網路的組織方式與 RNN 類似，但會在各層之間傳遞兩種狀態：實際狀態 C 和隱藏向量 H。在每個單元中，隱藏向量 H<sub>i</sub> 會與輸入 X<sub>i</sub>串接，並透過 <strong>閘門</strong>. 控制狀態 C 的變化。每個閘門都是使用 sigmoid 啟動函數的神經網路 (其輸出範圍為 [0,1])，與狀態向量相乘時，可將其視為位元遮罩。圖中包含以下閘門 (由左至右):

* 「 <strong>遺忘閘門</strong> 會接收一個隱藏向量，並決定向量 C 中哪些部分需要遺忘，哪些部分需要保留。
* 「 <strong>輸入閘門</strong> 會從輸入向量和隱藏向量中取得部分資訊，並將其寫入狀態。
* 「 <strong>輸出閘門</strong> 會透過線性層轉換狀態，並使用 *tanh* 啟動函數，接著使用隱藏向量 H 選取其中部分元素<sub>i</sub> 以產生新的狀態 C<sub>i+1</sub>.

狀態 C 的各個元素可以視為能開啟或關閉的旗標。例如，當序列中遇到名字 *Alice* 時，我們可能會假設這指的是女性角色，並在狀態中設置旗標，表示句子中有女性名詞。之後遇到「 *和 Tom*, 」等詞組時，我們會設置旗標，表示句子中有複數名詞。因此，透過操作狀態，我們理論上可以追蹤句子各部分的文法特性。

> ✅ 這篇精彩的文章是了解 LSTM 內部運作的絕佳資源： [了解 LSTM 網路](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) ，作者為 Christopher Olah。

## 雙向與多層 RNN

我們已討論過單向運作的循環網路，也就是從序列開頭一路處理到結尾。這看起來很自然，因為它類似我們閱讀文字和聆聽語音的方式。然而，在許多實際情況中，我們可以隨機存取輸入序列，因此同時朝兩個方向進行循環計算或許更合理。這類網路稱為 <strong>雙向</strong> RNN。使用雙向網路時，我們需要兩個隱藏狀態向量，各自對應一個方向。

無論是單向或雙向，循環網路都能擷取序列中的特定模式，並將其儲存在狀態向量中，或傳遞至輸出端。與卷積網路相同，我們可以在第一個循環層上方再建構一個循環層，以擷取更高階的模式，並以第一層擷取的低階模式為基礎進行建構。這引出了 **多層 RNN** 的概念，也就是由兩個或更多循環網路組成，前一層的輸出會作為輸入傳遞至下一層。

![多層長短期記憶 RNN 示意圖](../../../../../translated_images/zh-TW/multi-layer-lstm.dd975e29bb2a59fe.webp)

*圖片取自 [這篇精彩的文章](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) ，作者為 Fernando López*

## ✍️ 練習：嵌入

請在以下筆記本中繼續學習：

* [使用 PyTorch 的 RNN](RNNPyTorch.ipynb)
* [使用 TensorFlow 的 RNN](RNNTF.ipynb)

## 結論

在本單元中，我們看到 RNN 可用於序列分類；事實上，它們還能處理許多其他任務，例如文字生成、機器翻譯等。我們將在下一個單元探討這些任務。

## 🚀 挑戰

閱讀一些有關 LSTM 的文獻，並思考其應用：

- [網格長短期記憶](https://arxiv.org/pdf/1507.01526v1.pdf)
- [展示、注意與描述：神經影像描述生成
與視覺注意力](https://arxiv.org/pdf/1502.03044v2.pdf)

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## 複習與自學

- [了解 LSTM 網路](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) ，作者為 Christopher Olah。

## [作業：筆記本](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->