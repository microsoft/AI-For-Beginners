# 訓練 Mountain Car 脫困

來自 [AI for Beginners 課程](https://github.com/microsoft/ai-for-beginners).

## 任務

你的目標是訓練一個強化學習代理來控制 [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) 中的環境。

<img alt="Mountain Car" src="../../../../../../translated_images/zh-HK/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## 環境

Mountain Car 包含一輛困在山谷中的車。目標是到達右邊山坡上的旗幟。可採取的動作包括向左加速、向右加速或不加速。觀察值是位置和速度。每一步的獎勵為 -1；到達目標或達到時間限制時，回合便會結束或被截斷。

## 開始使用筆記本

開啟以下檔案以開始實驗 [MountainCar.ipynb](MountainCar.ipynb)

## 要做甚麼

將課堂中的 CartPole 程式碼改編為適用於 Mountain Car。Gymnasium 為所有環境提供相同的介面，但你的演算法仍須配合各環境的觀察值、動作、獎勵及結束條件。Mountain Car 有兩項觀察值 (位置和速度) 以及三種動作，而其獎勵亦與 CartPole 的不同。

完成後，在多個獨立回合中測試你訓練好的策略，並與筆記本中的隨機基準作比較。記下隨機種子和設定，讓其他人可以重現你的執行結果。

## 重點

Gymnasium 為所有環境提供相同的介面，因此在新環境中嘗試強化學習演算法通常很直接。不過，你仍須確認該演算法是否適用於環境的觀察值、動作和獎勵。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->