# 訓練 Mountain Car 脫困

實驗室作業，選自 [AI 初學者課程](https://github.com/microsoft/ai-for-beginners).

## 任務

你的目標是訓練一個 RL 智能體，以控制 [Mountain Car](https://gymnasium.farama.org/environments/classic_control/mountain_car/) 環境。

<img alt="Mountain Car" src="../../../../../../translated_images/zh-MO/mountaincar.f7b7a7f6d4f9933b.webp" width="300"/>

## 環境

Mountain Car 由一輛困在山谷中的汽車組成。目標是到達右邊山坡上的旗幟。可選動作包括向左加速、向右加速或不加速。觀察值為位置和速度。每一步的獎勵均為 -1；到達目標時回合結束，或在達到時間限制時被截斷。

## 初始筆記本

開啟 [MountainCar.ipynb](MountainCar.ipynb)

## 要做甚麼

將課堂中的 CartPole 程式碼改編為適用於 Mountain Car。Gymnasium 為每個環境提供相同的介面，但你的演算法仍必須配合各環境的觀察值、動作、獎勵和結束條件。Mountain Car 有兩個觀察值 (位置和速度) 以及三種動作，而其獎勵與 CartPole 的不同。

完成後，請在多個獨立回合中測試你訓練好的策略，並將結果與筆記本中的隨機基準比較。記下你的隨機種子和設定，讓其他人可以重現你的實驗。

## 重點

Gymnasium 為每個環境提供相同的介面，因此在新環境中嘗試 RL 演算法通常很直接。你仍須檢查演算法是否配合該環境的觀察值、動作和獎勵。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->