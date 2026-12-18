# 遺傳演算法

## [課前測驗](https://ff-quizzes.netlify.app/en/ai/quiz/41)

<strong>遺傳演算法</strong> (GA) 建基於一種 <strong>演化方法</strong> 以人工智能搜尋良好解答的候選解族群會不斷演化。遺傳演算法不保證能得出最佳結果。這種方法於 1975 年由 [John Henry Holland](https://wikipedia.org/wiki/John_Henry_Holland).

遺傳演算法建基於以下理念：

* 問題的有效解可表示為 <strong>基因</strong>
* <strong>交叉</strong> 讓我們可以將兩個解組合起來，以取得一個新的有效解
* <strong>選擇</strong> 用於使用某種 <strong>適應度函數</strong>
* <strong>突變</strong> 用來打破最佳化過程的穩定狀態，並讓我們脫離局部極小值

要實作遺傳演算法，你需要以下各項：

 * 找出一種方法，使用以下方式為問題的解編碼： <strong>基因</strong> g&in;&Gamma;
 * 在基因集合上 &Gamma; 我們需要定義 <strong>適應度函數</strong> fit: &Gamma;&rightarrow;**R**. 函數值越小，解答越好。
 * 定義 <strong>交叉</strong> 將兩個基因組合起來，以取得一個新的有效解的機制 crossover: &Gamma;<sup>2</sup>&rightarrow;&Gamma;.
 * 定義 <strong>突變</strong> 機制 mutate: &Gamma;&rightarrow;&Gamma;.

在許多情況下，交叉和突變都是相當簡單的演算法，用來將基因當作數值序列或位元向量處理。

遺傳演算法的具體實作會因情況而異，但整體結構如下：

1. 選取初始族群 G&subset;&Gamma;
2. 隨機選取此步驟要執行的其中一項操作：交叉或突變
3. <strong>交叉</strong>:
  * 隨機選取兩個基因 g<sub>1</sub>, g<sub>2</sub> &in; G
  * 計算交叉 g=crossover(g<sub>1</sub>,g<sub>2</sub>)
  * 若 fit(g)<fit(g<sub>1</sub>) 或 fit(g)<fit(g<sub>2</sub>) - 以 g 取代族群中相應的基因。
4. <strong>突變</strong> - 選取隨機基因 g&in;G 並以 mutate(g)
5. 從步驟 2 開始重複，直至 fit 的值足夠小，或達到步數上限為止。

## 典型任務

遺傳演算法通常用於解決以下任務：

1. 排程最佳化
1. 最佳裝箱
1. 最佳切割
1. 加快窮舉搜尋

## ✍️ 練習：遺傳演算法

在以下筆記本中繼續學習：

前往 [此筆記本](Genetic.ipynb) 查看兩個使用遺傳演算法的例子：

1. 寶藏公平分配
1. 八皇后問題

## 結論

遺傳演算法用於解決許多問題，包括物流和搜尋問題。這個領域受到融合心理學與計算機科學的研究啟發。 

## 🚀 挑戰

「遺傳演算法容易實作，但其行為難以理解。」 [來源](https://wikipedia.org/wiki/Genetic_algorithm) 做些研究，找出遺傳演算法的一個實作例子，例如解數獨，並以草圖或流程圖解釋其運作方式。

## [課後測驗](https://ff-quizzes.netlify.app/en/ai/quiz/42)

## 複習與自學

觀看 [這段精彩影片](https://www.youtube.com/watch?v=qv6UVOQ0F44) 介紹電腦如何利用遺傳演算法訓練的神經網絡，學習玩超級瑪利歐。我們會在下一節進一步了解電腦如何學習玩這類遊戲 [在下一節](../22-DeepRL/README.md).

## [作業：丟番圖方程](Diophantine.ipynb)

你的目標是解決所謂的 <strong>丟番圖方程</strong> - 一個具有整數根的方程。例如，考慮方程 a+2b+3c+4d=30。你需要找出符合此方程的整數根。

*此作業的靈感來自 [這篇文章](https://habr.com/post/128704/).*

提示：

1. 你可以將根視為位於區間 [0;30]
1. 作為基因，可考慮使用根值列表

使用 [Diophantine.ipynb](Diophantine.ipynb) 作為起點。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->