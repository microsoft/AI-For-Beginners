# 使用感知器進行多類別分類

實驗作業出自 [AI 初學者課程](https://github.com/microsoft/ai-for-beginners).

## 任務

使用本課程中為 MNIST 手寫數字進行二元分類所開發的程式碼，建立一個能辨識任何數字的多類別分類器。計算訓練資料集和測試資料集的分類準確率，並印出混淆矩陣。

## 提示

1. 針對每個數字，建立一個二元分類器的資料集，分類「這個數字」與「所有其他數字」
1. 訓練 10 個不同的二元分類感知器 (每個數字各一個)
1. 定義一個函式，用來分類輸入的數字

> <strong>提示</strong>: 如果將 10 個感知器的權重合併成一個矩陣，就能透過一次矩陣乘法，將所有 10 個感知器套用到輸入數字上。接著，只要對輸出套用 `argmax` 運算，即可找出最可能的數字。

## 啟動筆記本

開啟 [PerceptronMultiClass.ipynb](PerceptronMultiClass.ipynb)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->