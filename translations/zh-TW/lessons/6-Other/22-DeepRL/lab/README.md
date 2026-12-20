# 訓練 Mountain Car 脫困

實驗作業，取自 [AI 初學者課程](https://github.com/microsoft/ai-for-beginners).

## 任務

你的目標是訓練一個強化學習代理來控制 [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) Gymnasium 中的環境。

<img alt="Mountain Car" src="../../../../../../translated_images/zh-TW/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## 環境

Mountain Car 中有一輛受困在山谷裡的車。目標是抵達右側山丘上的旗幟。可採取的動作包括向左加速、向右加速，或不加速。觀測值是位置和速度。每一步的獎勵為 -1；抵達目標時回合會終止，或在達到時間限制時截斷。

## 起始筆記本

開啟 [MountainCar.ipynb](MountainCar.ipynb)

## 要做什麼

將課程中的 CartPole 程式碼改寫成適用於 Mountain Car。Gymnasium 為每個環境提供相同的介面，但你的演算法仍必須符合各環境的觀測值、動作、獎勵和結束條件。Mountain Car 有兩種觀測值 (位置和速度) ，以及三種動作，其獎勵也與 CartPole 不同。

完成後，請在許多個獨立回合中測試訓練好的策略，並與筆記本中的隨機基準比較。請記下種子值和設定，讓其他人也能重現你的執行結果。

## 重點整理

Gymnasium 為每個環境提供相同的介面，因此在新環境中嘗試強化學習演算法通常很直接。不過，你仍須確認演算法符合該環境的觀測值、動作和獎勵。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->