# AI-For-Beginners 疑難排解指南

本指南協助你解決使用或貢獻以下專案時遇到的常見問題： [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) 每個問題均包括背景、症狀、說明及逐步解決方法。

---

## 目錄

- [一般問題](#general-issues)
- [安裝問題](#installation-issues)
- [設定問題](#configuration-issues)
- [執行筆記簿](#running-notebooks)
- [效能問題](#performance-problems)
- [教科書網站問題](#textbook-website-problems)
- [貢獻相關問題](#contributing-issues)
- [常見問題](#faq)
- [取得協助](#getting-help)

---

## 一般問題

### 1. 無法正常複製存放庫

**背景:** 複製存放庫可讓你將它複製到自己的電腦。

**症狀:**
- 錯誤： `fatal: repository not found`
- 錯誤： `Permission denied (publickey)`

**可能原因:**
- 存放庫網址不正確
- 權限不足
- 尚未設定 SSH 金鑰

**解決方法:**
1. **檢查存放庫網址.**  
   使用 HTTPS 網址：  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **如果 SSH 失敗，請改用 HTTPS.**  
   如果你看到 `Permission denied (publickey)`，請使用上方的 HTTPS 連結，而不要使用 SSH。
3. **設定 SSH 金鑰 (選用).**  
   如果你想使用 SSH，請參閱 [GitHub 的 SSH 指南](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## 安裝問題

### 2. Python 環境問題

**背景:** 此存放庫依賴 Python 和多個程式庫。

**症狀:**
- 錯誤： `ModuleNotFoundError: No module named '<package>'`
- 執行指令碼或筆記簿時出現匯入錯誤

**可能原因:**
- 尚未安裝依賴項
- Python 版本不正確

**解決方法:**
1. **設定虛擬環境.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **安裝依賴項.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **檢查 Python 版本.**  
   使用 Python 3.11 或 3.12。Keras 3.15 和 Transformers 5.27 需要 Python 3.11 或更新版本。即使較新的 TensorFlow 版本支援 Python 3.13 或更新版本，課程指定的 NumPy 1.26、SciPy 1.13 和 pandas 2.2.2 版本仍沒有適用於這些 Python 版本的預先建置套件。
   ```bash
   python --version
   ```

### 3. 未安裝 Jupyter

**背景:** 筆記簿是核心學習資源。

**症狀:**
- 錯誤： `jupyter: command not found`
- 無法啟動筆記簿

**可能原因:**
- 未安裝 Jupyter

**解決方法:**
1. **安裝 Jupyter Notebook.**  
   ```bash
   pip install notebook
   ```
   如果使用 Anaconda，則可：
   ```bash
   conda install notebook
   ```
2. **啟動 Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. 依賴項版本衝突

**背景:** 如果套件版本不相符，專案可能無法正常運作。

**症狀:**
- 出現版本不相容的錯誤或警告

**可能原因:**
- Python 套件過舊或互相衝突

**解決方法:**
1. **在乾淨的環境中安裝.**  
   刪除舊的 venv/conda 環境並建立新的環境。
2. **使用指定版本.**  
   請務必執行：
   ```bash
   pip install -r requirements.txt
   ```
   如果這樣做仍然失敗，請按照 README 中的說明手動安裝缺少的套件。
3. **`No module named 'importlib_resources'` 筆記簿呼叫 `tfds.load`.**
   `tensorflow-datasets` 時，會匯入此套件，但只會為 Python 3.9 以下版本指定此套件。更新後的課程和 NLP TensorFlow 需求都已列出此套件。請重新安裝這些需求，或執行：
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` 匯入 `tensorflow_datasets`.**
   舊版課程環境使用 TensorFlow 2.17，該版本要求 protobuf 低於 5，因此會與較新版 TensorFlow Datasets 的中繼資料衝突。請使用更新後的 `requirements.txt`建立全新的環境，而不要只升級 protobuf。TensorFlow 現在維持在 2.21，以配合 Binder 的 `tensorflow-text==2.21.1`；獨立的 NLP 需求也會維持 `tf-keras` 在 2.21。請勿單獨將其中一項更新至 2.22。
5. **`ValueError: NoneType copy mode not allowed` 儲存 Keras 模型時.**
   Keras 3.16 會將 `copy=None` 傳給 NumPy 以儲存權重，但課程使用的 NumPy 1.26 不支援該引數值。需求指定 Keras 3.15，可使用 NumPy 1.26 儲存和重新載入模型。請重新安裝更新後的需求，而不要在現有的課程環境中更改 NumPy。

---

## 設定問題

### 5. 尚未設定環境變數

**背景:** 某些模組可能需要金鑰、權杖或設定值。

**症狀:**
- 錯誤： `KeyError` 或出現缺少設定的警告

**可能原因:**
- 尚未設定必要的環境變數

**解決方法:**
1. **檢查是否有 `.env.example` 或類似的檔案.**
2. **建立 `.env` 檔案並填寫所需值.**
3. **設定環境變數後，重新載入終端機或 IDE.**

---

## 執行筆記簿

### 6. 無法開啟或執行筆記簿

**背景:** Jupyter 筆記簿需要適當的設定。

**症狀:**
- 無法啟動筆記簿
- 瀏覽器沒有自動開啟

**可能原因:**
- 未安裝 Jupyter
- 瀏覽器設定問題

**解決方法:**
1. **安裝 Jupyter (請參閱上方的「安裝問題」).**
2. **手動開啟筆記簿.**
   - 從終端機複製網址 (例如： `http://localhost:8888/?token=...`) 然後貼到瀏覽器中。

### 7. 核心發生錯誤或凍結

**背景:** 筆記簿核心可能會因資源限制或程式碼錯誤而發生錯誤。

**症狀:**
- 核心停止運作或不斷重新啟動
- 記憶體不足錯誤

**可能原因:**
- 大型資料集
- 程式碼或套件不相容

**解決方法:**
1. **重新啟動核心.**  
   在 Jupyter 中使用「重新啟動核心」按鈕。
2. **檢查記憶體用量.**  
   關閉未使用的應用程式。
3. **在雲端平台上執行筆記簿.**  
   使用 [Google Colab](https://colab.research.google.com/) 或 [Azure Machine Learning 中的筆記簿](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## 效能問題

### 8. 筆記簿執行緩慢

**背景:** 部分 AI 工作需要大量記憶體和 CPU 資源。

**症狀:**
- 執行緩慢
- 手提電腦風扇聲音很大

**可能原因:**
- 大型資料集或模型
- 系統資源有限

**解決方法:**
1. **使用雲端平台.**
   - 將筆記簿上載至 Colab，或在 Azure Machine Learning 筆記簿中執行。
2. **縮小資料集.**
   - 練習時使用範例資料。
3. **關閉不必要的程式.**
   - 釋放系統 RAM。

### 9. TensorFlow 筆記簿似乎卡在卷積運算

**背景:** TensorFlow 可以使用 Intel 的 oneDNN 程式庫，在 CPU 上加快部分運算。此功能預設為啟用，TensorFlow 啟動時會輸出一行以 `oneDNN custom operations are on` 開頭的文字。

**症狀:**
- 在 CPU 上執行卷積網絡的儲存格（例如遷移學習課程中 `AdversarialCat_TF` 筆記簿內首次對 VGG16 進行預測）會執行數分鐘，而且只有一或兩個 CPU 核心忙碌
- 同一個儲存格在另一部電腦上只需數秒便可完成

**可能原因:**
- 在我們測試過的唯一一部 Windows 電腦上，TensorFlow 2.22.0 使用預設設定進行首次 VGG16 預測需要 281 秒；關閉 oneDNN 後則只需 0.5 秒。我們不知道哪些處理器和 TensorFlow 版本會受影響，因此請把這視為一個可嘗試的方法，而不是通用規則。
- 首次匯入速度較慢，或模型仍在下載。這是另一個問題：請先等待下載完成。

**解決方法:**
1. **停止筆記簿並重新啟動核心.**
2. **在匯入 TensorFlow 前關閉 oneDNN.** 將以下幾行放在第一個儲存格中，並置於首次 `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   如果已在此核心中匯入 TensorFlow，請先重新啟動核心，因為此設定只會讀取一次。
3. **如果筆記簿的執行速度正常，就不用理會.** 這兩項設定會以不同次序執行運算，因此你看到的數值可能略有差異。

---

## 教科書網站問題

### 10. 無法載入章節

**背景:** 網上教科書會顯示課堂內容和章節。

**症狀:**
- 章節 (例如：Transformers/BERT) 遺失或無法開啟

**已知問題:**  
- [問題 #303](https://github.com/microsoft/AI-For-Beginners/issues/303)：「18 Transformers. BERT. can't be opened on the textbook website.」由檔案名稱錯誤引起 (`READMEtransformers.md` 而不是 `README.md`).

**解決方法:**
1. **檢查是否有檔案重新命名錯誤.**  
   如果你是貢獻者，請確保章節檔案的名稱為 `README.md`.
2. **回報遺失的檔案.**  
   在 GitHub 開啟問題，並提供章節名稱和錯誤詳情。

---

## 貢獻相關問題

### 11. PR 未獲接受或建置失敗

**背景:** 貢獻內容必須通過測試並遵守指引。

**症狀:**
- Pull request 被拒絕
- CI/CD 管道錯誤

**可能原因:**
- 測試失敗
- 未遵循程式碼標準

**解決方法:**
1. **閱讀貢獻指引.**
   - 遵循存放庫的 [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **推送前在本機執行測試.**
3. **檢查是否有程式碼檢查規則或格式要求.**

---

## 常見問題

### 我可以在哪裏找到特定模組的協助？
- 每個模組通常都有自己的 README。請先參閱該檔案，了解設定和使用提示。

### 如何回報錯誤或提出功能要求？
- [開啟 GitHub Issue](https://github.com/microsoft/AI-For-Beginners/issues/new) 並清楚描述問題及重現步驟。

### 如果我的問題沒有列出來，可以尋求協助嗎？
- 可以! 請先搜尋現有問題；如果找不到相關內容，請建立新的問題。

---

## 取得協助

- **查看 Issues:** [GitHub Issues](https://github.com/microsoft/AI-For-Beginners/issues)
- **提出問題:** 使用 GitHub Discussions 或開啟 issue。
- **社群:** 請參閱存放庫連結，了解聊天/論壇選項。

---

_最後更新：2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->