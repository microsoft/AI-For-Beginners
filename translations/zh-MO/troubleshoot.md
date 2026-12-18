# AI-For-Beginners 疑難排解指南

本指南協助你解決使用或貢獻以下 [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) 儲存庫時遇到的常見問題。每個問題均包括背景、症狀、說明及逐步解決方法。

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

**背景:** 複製可讓你將儲存庫下載到自己的電腦。

**症狀:**
- 錯誤： `fatal: repository not found`
- 錯誤： `Permission denied (publickey)`

**可能原因:**
- 儲存庫網址不正確
- 權限不足
- 尚未設定 SSH 金鑰

**解決方法:**
1. **檢查儲存庫網址.**  
   使用 HTTPS 網址：  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **如果 SSH 失敗，請改用 HTTPS.**  
   如果看到 `Permission denied (publickey)`，請改用上方的 HTTPS 連結，而不要使用 SSH。
3. **設定 SSH 金鑰 (選擇性).**  
   如果你想使用 SSH，請參閱 [GitHub 的 SSH 指南](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## 安裝問題

### 2. Python 環境問題

**背景:** 此儲存庫依賴 Python 及多個程式庫。

**症狀:**
- 錯誤： `ModuleNotFoundError: No module named '<package>'`
- 執行指令碼或筆記本時出現匯入錯誤

**可能原因:**
- 尚未安裝相依套件
- Python 版本不正確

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
3. **檢查 Python 版本.**  
   使用 Python 3.11 或 3.12。Keras 3.15 和 Transformers 5.27 需要 Python 3.11 或更新版本。課程指定的 NumPy 1.26、SciPy 1.13 和 pandas 2.2.2 版本，沒有為 Python 3.13 或更新版本提供可直接安裝的套件，即使較新的 TensorFlow 版本支援這些版本。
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
   如果使用 Anaconda，則執行：
   ```bash
   conda install notebook
   ```
2. **啟動 Jupyter Notebook.**  
   ```bash
   jupyter notebook
   ```

### 4. 相依套件版本衝突

**背景:** 套件版本不一致可能導致專案無法正常運作。

**症狀:**
- 出現版本不相容的錯誤或警告

**可能原因:**
- Python 套件版本過舊或互相衝突

**解決方法:**
1. **在乾淨的環境中安裝.**  
   刪除舊的 venv/／conda 環境，然後建立新的環境。
2. **使用指定版本.**  
   請務必執行：
   ```bash
   pip install -r requirements.txt
   ```
   如果此方法失敗，請按照 README 所述手動安裝缺少的套件。
3. **`No module named 'importlib_resources'` 當筆記本呼叫 `tfds.load`.**
   `tensorflow-datasets` 時，表示此套件只為 Python 3.9 以下版本宣告。更新後的課程和 NLP TensorFlow 相依套件都已列出此套件。請重新安裝這些相依套件，或執行：
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` 當你匯入 `tensorflow_datasets`.**
   時，舊版課程環境使用 TensorFlow 2.17，該版本要求 protobuf 低於 5，與較新的 TensorFlow Datasets 中繼資料互相衝突。請使用更新後的 `requirements.txt`建立全新的環境，而不要只升級 protobuf。TensorFlow 目前維持在 2.21，以配合 Binder 的 `tensorflow-text==2.21.1`；獨立的 NLP 相依套件亦維持在 `tf-keras` 2.21。請勿單獨將其中一項更新至 2.22。
5. **`ValueError: NoneType copy mode not allowed` 儲存 Keras 模型時.**
   Keras 3.16 會將 `copy=None` 傳遞給 NumPy 以儲存權重，但課程指定的 NumPy 1.26 不支援該引數值。相依套件指定使用 Keras 3.15，能以 NumPy 1.26 儲存及重新載入模型。請重新安裝更新後的相依套件，不要在現有的課程環境中更改 NumPy。

---

## 設定問題

### 5. 尚未設定環境變數

**背景:** 部分模組可能需要金鑰、權杖或設定值。

**症狀:**
- 錯誤： `KeyError` 或出現缺少設定的警告

**可能原因:**
- 尚未設定所需的環境變數

**解決方法:**
1. **檢查是否有 `.env.example` 或類似檔案.**
2. **建立 `.env` 檔案，並填入所需值.**
3. **設定環境變數後，重新載入終端機或 IDE.**

---

## 執行筆記本

### 6. 筆記本無法開啟或執行

**背景:** Jupyter 筆記本需要適當的設定。

**症狀:**
- 筆記本無法啟動
- 瀏覽器沒有自動開啟

**可能原因:**
- 尚未安裝 Jupyter
- 瀏覽器設定問題

**解決方法:**
1. **安裝 Jupyter (請參閱上方的「安裝問題」).**
2. **手動開啟筆記本.**
   - 複製終端機中的網址 (例如， `http://localhost:8888/?token=...`) 然後貼到瀏覽器中。

### 7. 核心當機或停止回應

**背景:** 筆記本核心可能因資源限制或程式碼錯誤而當機。

**症狀:**
- 核心停止運作或反覆重新啟動
- 記憶體不足錯誤

**可能原因:**
- 大型資料集
- 程式碼或套件不相容

**解決方法:**
1. **重新啟動核心.**  
   在 Jupyter 中使用「重新啟動核心」按鈕。
2. **檢查記憶體使用量.**  
   關閉未使用的應用程式。
3. **在雲端平台執行筆記本.**  
   使用 [Google Colab](https://colab.research.google.com/) 或 [Azure Machine Learning 中的筆記本](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## 效能問題

### 8. 筆記本執行緩慢

**背景:** 部分 AI 工作需要大量記憶體和 CPU 資源。

**症狀:**
- 執行緩慢
- 手提電腦風扇聲音很大

**可能原因:**
- 大型資料集或模型
- 系統資源有限

**解決方法:**
1. **使用雲端平台.**
   - 將筆記本上載至 Colab，或在 Azure Machine Learning 筆記本中執行。
2. **減少資料集大小.**
   - 練習時使用示例資料。
3. **關閉不必要的程式.**
   - 釋放系統記憶體。

### 9. TensorFlow 筆記本似乎卡在卷積運算

**背景:** TensorFlow 可使用 Intel 的 oneDNN 程式庫，加快部分 CPU 運算。此功能預設為啟用，TensorFlow 啟動時會輸出一行以 `oneDNN custom operations are on` 開頭的訊息。

**症狀:**
- 在 CPU 上執行卷積網絡的儲存格，例如遷移學習課堂中 `AdversarialCat_TF` 筆記本對 VGG16 進行的首次預測，會執行數分鐘，期間有一至兩個 CPU 核心持續繁忙
- 同一儲存格在另一部電腦上只需數秒便能完成

**可能原因:**
- 在我們進行測試的一部 Windows 電腦上，使用預設設定時，TensorFlow 2.22.0 首次對 VGG16 進行預測需時 281 秒；關閉 oneDNN 後則只需 0.5 秒。我們不知道哪些處理器和 TensorFlow 版本會受影響，因此這只是可嘗試的方法，並非通用規則。
- 首次匯入速度緩慢，或模型仍在下載。這是另一個問題：請先等候下載完成。

**解決方法:**
1. **停止筆記本並重新啟動核心.**
2. **在匯入 TensorFlow 前關閉 oneDNN.** 將以下程式碼放在第一個儲存格中，並置於首次 `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   如果已在此核心中匯入 TensorFlow，請先重新啟動核心，因為此設定只會讀取一次。
3. **如果筆記本執行速度正常，便無需更改.** 這兩項設定會以不同順序執行運算，因此顯示的數值可能略有不同。

---

## 教科書網站問題

### 10. 章節無法載入

**背景:** 網上教科書會顯示課堂和章節。

**症狀:**
- 某個章節 (例如 Transformers/BERT) 不見了或無法開啟

**已知問題:**  
- [問題 #303](https://github.com/microsoft/AI-For-Beginners/issues/303)：「教科書網站無法開啟 18 Transformers. BERT。」原因是檔名錯誤 (`READMEtransformers.md` 而非 `README.md`).

**解決方法:**
1. **檢查檔案重新命名錯誤.**  
   如果你是貢獻者，請確保章節檔案的名稱為 `README.md`.
2. **回報缺少的檔案.**  
   在 GitHub 開啟 issue，並提供章節名稱及錯誤詳情。

---

## 貢獻相關問題

### 11. PR 未獲接納或建置失敗

**背景:** 貢獻必須通過測試並遵循指引。

**症狀:**
- Pull request 被拒絕
- CI/CD 管道錯誤

**可能原因:**
- 測試失敗
- 未遵循程式碼標準

**解決方法:**
1. **閱讀貢獻指引.**
   - 遵循儲存庫的 [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **推送前在本機執行測試.**
3. **檢查 lint 規則或格式要求.**

---

## 常見問題

### 在哪裏可以找到特定模組的協助？
- 每個模組通常都有自己的 README。請先查看該檔案，了解設定和使用提示。

### 如何回報錯誤或提出功能要求？
- [開啟 GitHub Issue](https://github.com/microsoft/AI-For-Beginners/issues/new) 並清楚描述問題及重現步驟。

### 如果我的問題沒有列出來，可以尋求協助嗎？
- 可以! 請先搜尋現有的 issue；如果找不到相關問題，便建立新的 issue。

---

## 取得協助

- **查看 Issues:** [GitHub Issues](https://github.com/microsoft/AI-For-Beginners/issues)
- **提出問題:** 使用 GitHub Discussions 或開啟 issue。
- **社群:** 請查看儲存庫連結，了解聊天/論壇選項。

---

_最後更新：2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->