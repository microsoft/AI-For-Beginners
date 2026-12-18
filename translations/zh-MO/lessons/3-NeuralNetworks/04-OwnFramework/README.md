# 神經網絡簡介：多層感知器

上一節中，你學習了最簡單的神經網絡模型——單層感知器，一種線性的二分類模型。

本節中，我們會將此模型擴展為更靈活的框架，讓我們可以：

* 進行 <strong>多類別分類</strong> 除了二分類之外
* 解決 <strong>回歸問題</strong> 除了分類之外
* 分開無法線性分離的類別

我們亦會在 Python 中開發自己的模組化框架，讓我們可以建構不同的神經網絡架構。

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/7)

## 機器學習的形式化

讓我們先將機器學習問題形式化。假設我們有一個訓練資料集 **X** 及其標籤 **Y**, 而我們需要建立一個模型 *f* 以作出最準確的預測。預測的質素以 <strong>損失函數</strong> &lagran;衡量。以下是常用的損失函數：

* 對於回歸問題，當我們需要預測一個數值時，可以使用 <strong>絕對誤差</strong> &sum;<sub>i</sub>|f(x<sup>(i)</sup>)-y<sup>(i)</sup>|，或 <strong>平方誤差</strong> &sum;<sub>i</sub>(f(x<sup>(i)</sup>)-y<sup>(i)</sup>)<sup>2</sup>
* 對於分類問題，我們可以計算 **0-1 損失**, 錯誤預測所佔的比例。對於一般的單標籤分類，它等於 1 減去準確率。使用梯度下降訓練時，通常會改用可微分的損失，例如 <strong>邏輯損失</strong> 。

對於單層感知器，函數 *f* 定義為線性函數 *f(x)=wx+b* (其中 *w* 是權重矩陣， *x* 是輸入特徵向量，而 *b* 是偏置向量)。對於不同的神經網絡架構，此函數可以採用更複雜的形式。

> 在分類情況下，通常希望網絡輸出對應類別的機率。為了將任意數值轉換為機率 (例如，將輸出正規化)，我們通常會使用 **softmax** 函數 &sigma;，而函數 *f* 會變成 *f(x)=&sigma;(wx+b)*

在上述 *f* 的定義中， *w* 和 *b* 稱為 <strong>參數</strong> &theta;=⟨*w,b*⟩. 給定資料集 ⟨**X**,**Y**⟩, 我們可以計算整個資料集上的整體誤差，並將其表示為參數的函數 &theta;.

> ✅ **神經網絡訓練的目標是透過改變參數來將誤差降至最低 &theta;**

## 梯度下降最佳化

有一種廣為人知的函數最佳化方法，稱為 <strong>梯度下降</strong>. 其概念是我們可以計算導數 (在多維情況下稱為 <strong>梯度</strong>) 即損失函數相對於參數的導數，並以令誤差下降的方式改變參數。這可以形式化如下：

* 將參數初始化為一些隨機值 w<sup>(0)</sup>, b<sup>(0)</sup>
* 多次重複以下步驟：
    - w<sup>(i+1)</sup> = w<sup>(i)</sup>-&eta;&part;&lagran;/&part;w
    - b<sup>(i+1)</sup> = b<sup>(i)</sup>-&eta;&part;&lagran;/&part;b

訓練期間，最佳化步驟應根據整個資料集計算 (請記住，損失是對所有訓練樣本求和計算的)。然而，實際上我們會取資料集中的小部分，稱為 <strong>小批次</strong>, 並根據資料子集計算梯度。由於每次都會隨機抽取子集，因此這種方法稱為 <strong>隨機梯度下降</strong> (SGD).

## 多層感知器與反向傳播

如上所見，單層網絡能夠分類線性可分的類別。為了建構更豐富的模型，我們可以組合網絡的數個層。從數學上說，這表示函數 *f* 會具有更複雜的形式，並分多個步驟計算：
* z<sub>1</sub>=w<sub>1</sub>x+b<sub>1</sub>
* z<sub>2</sub>=w<sub>2</sub>&alpha;(z<sub>1</sub>)+b<sub>2</sub>
* f = &sigma;(z<sub>2</sub>)

這裡， &alpha; 是一個 <strong>非線性激活函數</strong>, &sigma; 是 softmax 函數，而參數 &theta;=<*w<sub>1</sub>,b<sub>1</sub>,w<sub>2</sub>,b<sub>2</sub>*>.

梯度下降演算法保持不變，但計算梯度會更困難。根據鏈式微分法則，我們可以計算導數如下：

* &part;&lagran;/&part;w<sub>2</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;w<sub>2</sub>)
* &part;&lagran;/&part;w<sub>1</sub> = (&part;&lagran;/&part;&sigma;)(&part;&sigma;/&part;z<sub>2</sub>)(&part;z<sub>2</sub>/&part;&alpha;)(&part;&alpha;/&part;z<sub>1</sub>)(&part;z<sub>1</sub>/&part;w<sub>1</sub>)

> ✅ 鏈式微分法則用於計算損失函數相對於參數的導數。

請注意，所有這些表達式最左邊的部分都相同，因此我們可以有效地從損失函數開始，沿着計算圖「反向」計算導數。這種梯度計算稱為 <strong>反向傳播</strong>, 或「反傳播」；然後，梯度下降等最佳化器會利用梯度更新參數。

<img alt="compute graph" src="../../../../../translated_images/zh-MO/ComputeGraphGrad.4626252c0de03507.webp"/>

> 圖片來源： [Dmitry Soshnikov](http://soshnikov.com)

> ✅ 我們會在筆記本範例中更詳細地介紹反向傳播。  

## 結論

本課中，我們建立了自己的神經網絡程式庫，並將其用於簡單的二維分類任務。

## 🚀 挑戰

在配套的筆記本中，你將實作自己的框架，用於建構及訓練多層感知器。你將可以詳細了解現代神經網絡的運作方式。

前往 [OwnFramework](OwnFramework.ipynb) 筆記本並完成其中內容。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/8)

## 複習與自學

反向傳播是 AI 和 ML 中常用的演算法，值得深入研習 [詳細內容](https://wikipedia.org/wiki/Backpropagation)

## [作業](lab/README.md)

在本實驗中，你需要使用本課中建構的框架，解決 MNIST 手寫數字分類問題。

* [指引](lab/README.md)
* [筆記本](lab/MyFW_MNIST.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->