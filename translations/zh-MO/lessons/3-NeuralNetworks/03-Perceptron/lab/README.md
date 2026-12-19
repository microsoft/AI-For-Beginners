# 使用感知器進行多類別分類

實驗作業，摘自 [初學者人工智能課程](https://github.com/microsoft/ai-for-beginners).

## 任務

使用本課中為 MNIST 手寫數字進行二元分類而開發的程式碼，建立一個能識別任何數字的多類別分類器。計算其在訓練資料集和測試資料集上的分類準確率，並列印混淆矩陣。

## 提示

1. 為每個數字建立一個資料集，用於訓練「此數字與所有其他數字」的二元分類器
1. 訓練 10 個不同的感知器以進行二元分類 (每個數字各一個)
1. 定義一個用來分類輸入數字的函數

> <strong>提示</strong>: 如果我們將全部 10 個感知器的權重合併成一個矩陣，便可以透過一次矩陣乘法，將全部 10 個感知器應用於輸入數字。然後，只需在輸出上套用 `argmax` 運算，即可找出最有可能的數字。

## 開始使用筆記本

開啟以下檔案以開始實驗室作業： [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->