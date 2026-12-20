# 遺傳演算法

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/41)

<strong>遺傳演算法</strong> (GA) 是以一種 <strong>演化方法</strong> 為基礎的人工智慧方法，其中候選解的族群會演化，以尋找良好的解。遺傳演算法不保證能得到最佳結果。此方法於 1975 年由 [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

遺傳演算法建立在以下概念之上：

* 問題的有效解可以表示為 <strong>基因</strong>
* <strong>交配</strong> 讓我們能結合兩個解，以取得一個新的有效解
* <strong>選擇</strong> 用來透過某種 <strong>適應度函數</strong>
* <strong>突變</strong> 會被引入，以打破最佳化過程的穩定狀態，並使我們脫離局部最小值

若要實作遺傳演算法，你需要以下項目：

 * 找出一種使用 <strong>基因</strong> g&in;&Gamma;
 * 在基因集合 &Gamma; 中，我們需要定義 <strong>適應度函數</strong> fit： &Gamma;&rightarrow;**R**. 函數值越小，代表解越好。
 * 定義 <strong>交配</strong> 機制，以結合兩個基因，取得一個新的有效解。交配： &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * 定義 <strong>突變</strong> 機制。突變： &Gamma;&rightarrow;&Gamma;.

在許多情況下，交配和突變都是相當簡單的演算法，用來將基因操作為數值序列或位元向量。

遺傳演算法的具體實作會因情況而異，但整體架構如下：

1. 選取初始族群 G&subset;&Gamma;
2. 隨機選取此步驟要執行的其中一種操作：交配或突變
3. <strong>交配</strong>:
  * 隨機選取兩個基因 g<sub>1</sub>, g<sub>2</sub> &in; G
  * 計算交配結果 g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * 若 fit(g)<fit(g<sub>1</sub>) 或 fit(g)<fit(g<sub>2</sub>) - 將族群中對應的基因替換為 g。
4. <strong>突變</strong> - 選取隨機基因 g&in;G，並以 mutate(g)
5. 從步驟 2 開始重複，直到 fit 的值夠小，或達到步驟數上限為止。

## 典型任務

遺傳演算法通常用來解決以下任務：

1. 排程最佳化
1. 最佳裝箱
1. 最佳裁切
1. 加速窮舉搜尋

## ✍️ 練習：遺傳演算法

請在以下筆記本中繼續學習：

前往 [這本筆記本](Genetic.ipynb) 查看遺傳演算法的兩個應用範例：

1. 公平分配寶藏
1. 八皇后問題

## 結論

遺傳演算法可用來解決許多問題，包括物流與搜尋問題。這個領域受到心理學與電腦科學研究交會的啟發。 

## 🚀 挑戰

「遺傳演算法很容易實作，但其行為卻難以理解。」 [來源](https://wikipedia.org/wiki/Genetic_algorithm) 請做一些研究，找出遺傳演算法的實作範例，例如解數獨，並以草圖或流程圖說明其運作方式。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## 複習與自學

觀看 [這部很棒的影片](https://www.youtube.com/watch?v=qv6UVOQ0F44) 影片介紹電腦如何使用經遺傳演算法訓練的神經網路學會玩《超級瑪利歐》。在 [下一個單元](../22-DeepRL/README.md).

## [作業：丟番圖方程式](Diophantine.ipynb)

你的目標是解出所謂的 <strong>丟番圖方程式</strong> ——具有整數根的方程式。例如，考慮方程式 a+2b+3c+4d=30。你需要找出滿足此方程式的整數根。

*這份作業的靈感來自 [這篇文章](https://habr.com/post/128704/).*

提示：

1. 你可以將根的範圍設為 [0;30]
1. 基因可以使用根值清單

使用 [Diophantine.ipynb](Diophantine.ipynb) 作為起點。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->