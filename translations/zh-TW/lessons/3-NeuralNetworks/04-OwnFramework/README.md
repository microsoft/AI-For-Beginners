# 神經網路導論：多層感知器

在上一節中，你學到了最簡單的神經網路模型——單層感知器，這是一種線性的二分類模型。

在本節中，我們將擴充這個模型，打造更具彈性的架構，讓我們能夠：

* 執行 <strong>多類別分類</strong> 除了二分類之外
* 解決 <strong>迴歸問題</strong> 除了分類之外
* 區分無法以線性方式分隔的類別

我們也會在 Python 中開發自己的模組化架構，讓我們能夠建構不同的神經網路架構。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## 機器學習的形式化定義

首先，讓我們將機器學習問題形式化。假設我們有一個訓練資料集 **X** 及其標籤 **Y**, 而且我們需要建立一個模型 *f* 來做出最準確的預測。預測品質是透過 <strong>損失函數</strong> &lagran;來衡量。常用的損失函數如下：

* 對於需要預測數值的迴歸問題，我們可以使用 <strong>絕對誤差</strong> &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|或 <strong>平方誤差</strong> &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* 對於分類問題，我們可以使用 **0-1 損失**, 來衡量預測錯誤的比例。對於一般的單標籤分類問題，它等於 1 減去準確率。若要使用梯度下降進行訓練，通常會改用可微分的損失函數，例如 <strong>邏輯損失</strong> 。

對於單層感知器，函數 *f* 被定義為線性函數 *f(x)=wx+b* (其中 *w* 是權重矩陣， *x* 是輸入特徵向量，而 *b* 是偏差向量)。對於不同的神經網路架構，這個函數可能會有更複雜的形式。

> 在分類問題中，通常希望網路輸出對應類別的機率。為了將任意數值轉換為機率 (（例如將輸出正規化）)，我們通常會使用 **softmax** 函數 &sigma;，而函數 *f* 會變成 *f(x)=&sigma;(wx+b)*

在上述 *f* 的定義中， *w* 和 *b* 稱為 <strong>參數</strong> &theta;=⟨*w,b*⟩. 給定資料集 ⟨**X**,**Y**⟩, 我們可以將整個資料集上的整體誤差表示為參數的函數 &theta;.

> ✅ **神經網路訓練的目標是藉由調整參數來最小化誤差 &theta;**

## 梯度下降最佳化

有一種知名的函數最佳化方法，稱為 <strong>梯度下降</strong>. 其概念是計算導數 (在多維情況下稱為 <strong>梯度</strong>) 也就是損失函數對參數的梯度，並以能降低誤差的方式調整參數。可將此過程形式化如下：

* 以一些隨機值初始化參數 w<sup>(0)</sup>, b<sup>(0)</sup>
* 多次重複以下步驟：
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

訓練期間，最佳化步驟應以整個資料集為考量來計算 (請記住，損失是將所有訓練樣本的損失加總計算而得)。然而，在實際情況中，我們會取資料集中的一小部分，稱為 <strong>小批次</strong>, 並根據資料子集計算梯度。由於每次都是隨機選取子集，因此這種方法稱為 <strong>隨機梯度下降</strong> (SGD).

## 多層感知器與反向傳播

如上所示，單層網路能夠分類線性可分的類別。若要建構更豐富的模型，我們可以將網路的多個層組合起來。從數學上來說，這表示函數 *f* 會有更複雜的形式，並分成數個步驟計算：
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

其中， &alpha; α 是一個 <strong>非線性活化函數</strong>, &sigma; σ 是 softmax 函數，而參數 &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

梯度下降演算法仍然相同，但計算梯度會更加困難。根據鏈鎖微分法則，我們可以如下計算導數：

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ 鏈鎖微分法則用於計算損失函數對參數的導數。

請注意，所有這些算式最左側的部分都相同，因此我們可以從損失函數開始，沿著計算圖「反向」計算導數。這種梯度計算方式稱為 <strong>反向傳播</strong>, 或「backprop」；接著，梯度下降等最佳化器會使用這些梯度更新參數。

<img alt="compute graph" src="../../../../../translated_images/zh-TW/ComputeGraphGrad.4626252c0de03507.webp"/>

> 圖片作者： [Dmitry Soshnikov](http://soshnikov.com)

> ✅ 我們會在筆記本範例中更詳細地介紹反向傳播。  

## 結論

在本課程中，我們建立了自己的神經網路程式庫，並將它用於簡單的二維分類任務。

## 🚀 挑戰

在隨附的筆記本中，你將實作自己的架構，用來建構和訓練多層感知器。你將能詳細了解現代神經網路的運作方式。

請前往 [OwnFramework](OwnFramework.ipynb) 筆記本並完成其中的內容。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## 複習與自學

反向傳播是 AI 和 ML 中常用的演算法，值得深入學習 [更多內容](https://wikipedia.org/wiki/Backpropagation)

## [作業](lab/README.md)

在這個實驗中，你需要使用本課程中建構的架構，解決 MNIST 手寫數字分類問題。

* [操作說明](lab/README.md)
* [筆記本](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->