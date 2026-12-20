# 循環神經網絡

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/31)

在之前的章節中，我們一直使用文字的豐富語義表示，並在嵌入向量之上使用簡單的線性分類器。這種架構能夠捕捉句子中詞語的整體含義，但沒有考慮詞語的 <strong>次序</strong> ，因為嵌入向量之上的聚合操作移除了原文中的這項資訊。由於這些模型無法建模詞語次序，因此無法解決文字生成或問答等較複雜或含糊的任務。

要捕捉文字序列的含義，我們需要使用另一種神經網絡架構，稱為 <strong>循環神經網絡</strong>, 或 RNN。在 RNN 中，我們逐個符號將句子輸入網絡，而網絡會產生某種 <strong>狀態</strong>, 然後在輸入下一個符號時，再將這個狀態傳回網絡。

![RNN](../../../../../translated_images/zh-HK/rnn.27f5c29c53d727b5.webp)

> 圖片由作者提供

給定輸入詞元序列 X<sub>0</sub>,...,X<sub>n</sub>，RNN 會建立一連串神經網絡區塊，並使用反向傳播端到端訓練這個序列。每個網絡區塊都會接收一對 (X<sub>i</sub>,S<sub>i</sub>) 作為輸入，並產生 S<sub>i+1</sub> 作為結果。最終狀態 S<sub>n</sub> 或 (輸出 Y<sub>n</sub>) 會送入線性分類器以產生結果。所有網絡區塊共用相同的權重，並透過一次反向傳播端到端訓練。

由於狀態向量 S<sub>0</sub>,...,S<sub>n</sub> 會在網絡中傳遞，因此網絡能夠學習詞語之間的序列依存關係。例如，當序列某處出現詞語 *not* 時，網絡可以學習將狀態向量中的某些元素取反，從而表達否定。

> ✅ 由於上圖中所有 RNN 區塊的權重均共用，因此也可以用一個區塊來表示同一個圖 (在右邊) ，並以循環回饋迴路將網絡的輸出狀態傳回輸入端。

## RNN 單元剖析

讓我們看看簡單的 RNN 單元如何組成。它接收前一個狀態 S<sub>i-1</sub> 和目前的符號 X<sub>i</sub> 作為輸入，並需要產生輸出狀態 S<sub>i</sub> (有時我們亦會關注其他輸出 Y<sub>i</sub>，例如生成式網絡).

簡單的 RNN 單元內有兩個權重矩陣：一個轉換輸入符號 (我們稱它為 W)，另一個則轉換輸入狀態 (H)。在這種情況下，網絡的輸出計算方式如下 &sigma;(W&times;X<sub>i</sub>+H&times;S<sub>i-1</sub>+b)，其中 &sigma; 是啟用函數，而 b 是額外的偏置。

<img alt="RNN Cell Anatomy" src="../../../../../translated_images/zh-HK/rnn-anatomy.79ee3f3920b3294b.webp" width="50%"/>

> 圖片由作者提供

在很多情況下，輸入詞元會先經過嵌入層，再送入 RNN，以降低維度。如果輸入向量的維度是 *emb_size*, 而狀態向量的維度是 *hid_size* ，則 W 的大小為 *emb_size*&times;*hid_size*, 而 H 的大小為 *hid_size*&times;*hid_size*.

## 長短期記憶 (LSTM)

傳統 RNN 的主要問題之一是所謂的 <strong>梯度消失</strong> 問題。由於 RNN 透過一次反向傳播端到端訓練，因此難以將誤差傳遞至網絡的最初幾層，網絡也就無法學習相距較遠的詞元之間的關係。避免這個問題的方法之一，是引入 <strong>明確的狀態管理</strong> ，方法是使用所謂的 <strong>閘門</strong>. 這類架構中有兩種廣為人知的設計： <strong>長短期記憶</strong> (LSTM) 和 <strong>閘控循環單元</strong> (GRU).

![展示長短期記憶單元範例的圖片](../../../../../lessons/5-NLP/16-RNN/images/long-short-term-memory-cell.svg)

> 圖片來源待定

LSTM 網絡的組織方式與 RNN 相似，但會在各層之間傳遞兩種狀態：實際狀態 C 和隱藏向量 H。在每個單元中，隱藏向量 H<sub>i</sub> 會與輸入 X<sub>i</sub>串接起來，並透過 <strong>閘門</strong>. 控制狀態 C 的變化。每個閘門都是使用 sigmoid 啟用函數的神經網絡 (輸出範圍為 [0,1])，與狀態向量相乘時，可視為位元遮罩。上圖由左至右的閘門如下 (由左至右):

* 「 <strong>遺忘閘門</strong> 會接收隱藏向量，判斷向量 C 中哪些元素需要遺忘，哪些元素需要保留。
* 「 <strong>輸入閘門</strong> 會從輸入向量和隱藏向量中提取一些資訊，並將其加入狀態。
* 「 <strong>輸出閘門</strong> 會透過線性層和 *tanh* 啟用函數轉換狀態，然後利用隱藏向量 H 選取其中一些元素<sub>i</sub> 以產生新的狀態 C<sub>i+1</sub>.

狀態 C 的元素可以看作一些可切換開關的旗標。例如，遇到名字 *Alice* 時，我們可能會假設它指的是女性角色，並在狀態中設定旗標，表示句子中有女性名詞。當我們接着遇到詞組 *和 Tom*, 時，就會設定旗標，表示句子中有複數名詞。因此，透過操作狀態，理論上我們可以追蹤句子各部分的語法屬性。

> ✅ 想深入了解 LSTM 的內部運作，這篇文章是很好的資源 [了解 LSTM 網絡](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) 作者是 Christopher Olah。

## 雙向及多層 RNN

我們討論過單向運作的循環網絡，即由序列開頭處理至結尾。這種方式很自然，因為它類似我們閱讀和聆聽語音的方式。不過，由於很多實際情況都能隨機存取輸入序列，雙向執行循環計算或許更合理。這類網絡稱為 <strong>雙向</strong> RNN。處理雙向網絡時，我們需要兩個隱藏狀態向量，每個方向各一個。

無論是單向還是雙向的循環網絡，都能捕捉序列中的某些模式，並將它們儲存在狀態向量中或傳遞至輸出端。與卷積網絡一樣，我們可以在第一個循環層之上再建立一個循環層，以捕捉更高層次的模式，並以第一層提取的低層次模式為基礎。由此便引出了 **多層 RNN** 的概念，它由兩個或以上的循環網絡組成，前一層的輸出會作為輸入傳遞至下一層。

![展示多層長短期記憶 RNN 的圖片](../../../../../translated_images/zh-HK/multi-layer-lstm.dd975e29bb2a59fe.webp)

*圖片取自 [這篇精彩的文章](https://towardsdatascience.com/from-a-lstm-cell-to-a-multilayer-lstm-network-with-pytorch-2899eb5696f3) 作者是 Fernando López*

## ✍️ 練習：嵌入

請在以下筆記本中繼續學習：

* [使用 PyTorch 的 RNN](RNNPyTorch.ipynb)
* [使用 TensorFlow 的 RNN](RNNTF.ipynb)

## 總結

在本單元中，我們看到 RNN 可用於序列分類，但事實上它們還能處理更多任務，例如文字生成、機器翻譯等。我們會在下一個單元探討這些任務。

## 🚀 挑戰

閱讀一些關於 LSTM 的文獻，並思考其應用：

- [網格長短期記憶](https://arxiv.org/pdf/1507.01526v1.pdf)
- [展示、聚焦與描述：神經影像描述
生成與視覺注意力](https://arxiv.org/pdf/1502.03044v2.pdf)

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/32)

## 複習及自學

- [了解 LSTM 網絡](https://colah.github.io/posts/2015-08-Understanding-LSTMs/) 作者是 Christopher Olah。

## [作業：筆記本](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->