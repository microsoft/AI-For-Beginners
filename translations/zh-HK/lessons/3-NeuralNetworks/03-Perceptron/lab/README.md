# 使用感知器進行多類別分類

實驗作業取自 [人工智能初學者課程](https://github.com/microsoft/ai-for-beginners).

## 任務

使用本課程中為 MNIST 手寫數字進行二元分類而編寫的程式碼，建立一個多類別分類器，以識別任何數字。計算模型在訓練及測試資料集上的分類準確度，並列印混淆矩陣。

## 提示

1. 為每個數字建立一個資料集，用於訓練「此數字與所有其他數字」的二元分類器
1. 訓練 10 個不同的感知器進行二元分類 (每個數字各一個)
1. 定義一個可對輸入數字進行分類的函數

> <strong>提示</strong>: 如果我們將全部 10 個感知器的權重合併成一個矩陣，就可以透過一次矩陣乘法，將全部 10 個感知器套用至輸入數字。然後只需套用 `argmax` 運算至輸出結果上，即可找出最有可能的數字。

## 啟動筆記本

開啟以下筆記本以開始實驗： [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->