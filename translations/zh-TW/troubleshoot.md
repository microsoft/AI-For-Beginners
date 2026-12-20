# AI-For-Beginners 疑難排解指南

本指南協助您解決使用或貢獻至 [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) 儲存庫時遇到的常見問題。每個問題都包含背景、症狀、說明及逐步解決方法。

---

## 目錄

- [一般問題](#general-issues)
- [安裝問題](#installation-issues)
- [設定問題](#configuration-issues)
- [執行筆記本](#running-notebooks)
- [效能問題](#performance-problems)
- [教科書網站問題](#textbook-website-problems)
- [貢獻相關問題](#contributing-issues)
- [常見問題](#faq)
- [取得協助](#getting-help)

---

## 一般問題

### 1. 儲存庫無法正常複製

**背景:** 複製可讓您將儲存庫下載到自己的電腦。

**症狀:**
- 錯誤： `fatal: repository not found`
- 錯誤： `Permission denied (publickey)`

**可能原因:**
- 儲存庫網址錯誤
- 權限不足
- 尚未設定 SSH 金鑰

**解決方法:**
1. **確認儲存庫網址.**  
   使用 HTTPS 網址：  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **如果 SSH 失敗，請改用 HTTPS.**  
   如果您看到 `Permission denied (publickey)`，請改用上方的 HTTPS 連結，而非 SSH。
3. **設定 SSH 金鑰 (選用).**  
   如果您想使用 SSH，請參閱 [GitHub 的 SSH 指南](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## 安裝問題

### 2. Python 環境問題

**背景:** 此儲存庫仰賴 Python 和各種程式庫。

**症狀:**
- 錯誤： `ModuleNotFoundError: No module named '<package>'`
- 執行指令碼或筆記本時發生匯入錯誤

**可能原因:**
- 尚未安裝相依套件
- Python 版本錯誤

**解決方法:**
1. **設定虛擬環境.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **安裝相依套件.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **確認 Python 版本.**  
   使用 Python 3.11 或 3.12。Keras 3.15 和 Transformers 5.27 需要 Python 3.11 或更新版本。即使較新版本的 TensorFlow 支援 Python 3.13 以上版本，課程指定的 NumPy 1.26、SciPy 1.13 和 pandas 2.2.2 版本仍未提供適用於 Python 3.13 以上版本的現成套件。
   ```bash
   python --version
   ```

### 3. 尚未安裝 Jupyter

**背景:** 筆記本是重要的學習資源。

**症狀:**
- 錯誤： `jupyter: command not found`
- 筆記本無法啟動

**可能原因:**
- 尚未安裝 Jupyter

**解決方法:**
1. **安裝 Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   或在使用 Anaconda 時：
   ```bash
   conda install notebook
   ```
2. **啟動 Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. 相依套件版本衝突

**背景:** 套件版本不一致可能導致專案無法運作。

**症狀:**
- 出現版本不相容的錯誤或警告

**可能原因:**
- Python 套件過舊或彼此衝突

**解決方法:**
1. **在乾淨的環境中安裝.**  
   刪除舊的 venv/conda env，並建立新的環境。
2. **使用指定版本.**  
   請務必執行：
   ```bash
   pip install -r requirements.txt
   ```
   如果這項操作失敗，請參閱 README，手動安裝缺少的套件。
3. **`No module named 'importlib_resources'` 當筆記本呼叫 `tfds.load`.**
   `tensorflow-datasets` 時會匯入此套件，但僅在 Python 低於 3.9 時才會宣告此套件。更新後的課程和 NLP TensorFlow 相依套件都已列出此套件。請重新安裝這些相依套件，或執行：
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` 當您匯入 `tensorflow_datasets`.**
   時。較舊的課程環境使用 TensorFlow 2.17，其 protobuf 版本低於 5，與較新 TensorFlow Datasets 的中繼資料衝突。請使用更新後的 `requirements.txt`建立全新的環境，而不要只單獨升級 protobuf。TensorFlow 目前維持在 2.21，以符合 Binder 的 `tensorflow-text==2.21.1`；獨立的 NLP 相依套件也維持在 `tf-keras` 2.21。請勿單獨將其中一項更新至 2.22。
5. **`ValueError: NoneType copy mode not allowed` 儲存 Keras 模型時.**
   Keras 3.16 會將 `copy=None` 傳遞給 NumPy 以儲存權重，但課程使用的 NumPy 1.26 不支援該引數值。相依套件指定 Keras 3.15，能以 NumPy 1.26 儲存及重新載入模型。請重新安裝更新後的相依套件，不要在現有的課程環境中變更 NumPy。

---

## 設定問題

### 5. 尚未設定環境變數

**背景:** 某些模組可能需要金鑰、權杖或設定值。

**症狀:**
- 錯誤： `KeyError` 或出現缺少設定的警告

**可能原因:**
- 尚未設定必要的環境變數

**解決方法:**
1. **確認是否有 `.env.example` 或類似檔案.**
2. **建立 `.env` 檔案並填入必要值.**
3. **設定環境變數後，重新載入終端機或 IDE.**

---

## 執行筆記本

### 6. 筆記本無法開啟或執行

**背景:** Jupyter 筆記本需要適當的設定。

**症狀:**
- 筆記本無法啟動
- 瀏覽器未自動開啟

**可能原因:**
- 尚未安裝 Jupyter
- 瀏覽器設定問題

**解決方法:**
1. **安裝 Jupyter (請參閱上方的「安裝問題」).**
2. **手動開啟筆記本.**
   - 複製終端機中的網址 (例如： `http://localhost:8888/?token=...`) 並貼到瀏覽器中。

### 7. 核心當機或凍結

**背景:** 筆記本核心可能因資源限制或程式碼錯誤而當機。

**症狀:**
- 核心停止運作或一再重新啟動
- 記憶體不足錯誤

**可能原因:**
- 大型資料集
- 程式碼或套件不相容

**解決方法:**
1. **重新啟動核心.**  
   在 Jupyter 中使用「Restart Kernel」按鈕。
2. **檢查記憶體使用量.**  
   關閉未使用的應用程式。
3. **在雲端平台執行筆記本.**  
   使用 [Google Colab](https://colab.research.google.com/) 或 [Azure Machine Learning 中的筆記本](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## 效能問題

### 8. 筆記本執行緩慢

**背景:** 某些 AI 工作需要大量記憶體和 CPU 資源。

**症狀:**
- 執行速度緩慢
- 筆記型電腦的風扇大聲運轉

**可能原因:**
- 大型資料集或模型
- 系統資源有限

**解決方法:**
1. **使用雲端平台.**
   - 將筆記本上傳至 Colab，或在 Azure Machine Learning 筆記本中執行。
2. **縮小資料集.**
   - 練習時使用範例資料。
3. **關閉不必要的程式.**
   - 釋放系統 RAM。

### 9. TensorFlow 筆記本似乎卡在卷積運算

**背景:** TensorFlow 可以使用 Intel 的 oneDNN 程式庫，加速在 CPU 上執行的部分運算。此功能預設為開啟，TensorFlow 啟動時會輸出一行以 `oneDNN custom operations are on` 開頭的訊息。

**症狀:**
- 在 CPU 上執行卷積網路的儲存格，例如遷移學習課程中 `AdversarialCat_TF` 筆記本裡 VGG16 的第一次預測，會執行好幾分鐘，且一兩個 CPU 核心持續忙碌
- 同一個儲存格在另一台電腦上只需幾秒就能完成

**可能原因:**
- 在我們測試的一台 Windows 電腦上，TensorFlow 2.22.0 使用預設設定時，第一次進行 VGG16 預測需要 281 秒；關閉 oneDNN 後則只需 0.5 秒。我們不確定哪些處理器和 TensorFlow 版本會受影響，因此這只是值得一試的方法，並非通則。
- 第一次匯入速度較慢，或模型仍在下載。這是另一個問題：請先等候下載完成。

**解決方法:**
1. **停止筆記本並重新啟動核心.**
2. **在匯入 TensorFlow 前關閉 oneDNN.** 將以下幾行放在第一個儲存格中，並置於第一次 `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   如果此核心已經匯入 TensorFlow，請先重新啟動核心，因為此設定只會讀取一次。
3. **如果筆記本執行速度正常，就維持原設定.** 這兩種設定會以不同順序執行計算，因此顯示的數值可能略有差異。

---

## 教科書網站問題

### 10. 章節無法載入

**背景:** 線上教科書會顯示課程和章節。

**症狀:**
- 某個章節 (例如 Transformers/BERT) 遺失或無法開啟

**已知問題:**  
- [問題 #303](https://github.com/microsoft/AI-For-Beginners/issues/303)：「教科書網站上的 18 Transformers. BERT. 無法開啟。」原因是檔名錯誤 (`READMEtransformers.md` 而不是 `README.md`).

**解決方法:**
1. **檢查檔案重新命名是否有誤.**  
   如果您是貢獻者，請確認章節檔案的命名方式為 `README.md`.
2. **回報遺失的檔案.**  
   在 GitHub 上建立問題，並附上章節名稱和錯誤詳細資訊。

---

## 貢獻相關問題

### 11. PR 未獲接受或建置失敗

**背景:** 貢獻內容必須通過測試並遵循指引。

**症狀:**
- Pull request 遭拒
- CI/CD 管線錯誤

**可能原因:**
- 測試失敗
- 未遵循程式碼標準

**解決方法:**
1. **閱讀貢獻指南.**
   - 遵循儲存庫的 [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **推送前先在本機執行測試.**
3. **確認是否有 lint 規則或格式要求.**

---

## 常見問題

### 哪裡可以找到特定模組的協助？
- 每個模組通常都有自己的 README。請先從那裡查看設定和使用提示。

### 如何回報錯誤或提出功能需求？
- [開啟 GitHub Issue](https://github.com/microsoft/AI-For-Beginners/issues/new) 並清楚描述問題及重現步驟。

### 如果我的問題沒有列出來，也可以尋求協助嗎？
- 可以! 請先搜尋現有的問題；如果找不到您的問題，請建立新的問題。

---

## 取得協助

- **查看問題:** [GitHub Issues](https://github.com/microsoft/AI-For-Beginners/issues)
- **提出問題:** 使用 GitHub Discussions 或開啟 issue。
- **社群:** 聊天方式請參閱儲存庫連結/論壇選項。

---

_最後更新：2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->