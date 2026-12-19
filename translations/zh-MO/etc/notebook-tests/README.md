# 可重現的筆記本執行

此執行器協助貢獻者展示哪些筆記本儲存格實際已執行，以及所用的
原始碼修訂版本及 Python 環境。它會儲存已執行的筆記本副本
及 JSON 報告，而不會取代原始筆記本。

成功執行並不代表模型品質良好。除了執行
報告外，亦請檢視學習
目標、評估方法及測量結果。翻譯資料夾一律會排除。

## 準備獨立環境

請使用你正在審閱的課程所支援的 Python 版本。虛擬
環境可將其套件與其他課程及系統的
Python 分開。請先安裝與課程相容的相依項目，再安裝此資料夾中的
測試工具。

例如，在 PowerShell 中從程式碼庫根目錄執行：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

安裝時請使用機構批准的套件來源或路由包裝程式。
請勿將內部套件來源 URL 或憑證放入 requirements 檔案。
執行器不會代你安裝套件或下載 PR 程式碼。

測試工具不包含 PyTorch、TensorFlow、資料集或模型權重。
每種不相容的相依項目組合都請使用獨立環境。請勿為了在一個
指令中執行所有測試套件，而混用 TensorFlow 與 PyTorch 課程環境。
。

## 執行完整筆記本

首先檢視筆記本程式碼：執行程式碼可能會下載資料、在
課程目錄中建立檔案，並存取你的環境。此執行器並非沙盒。
每個筆記本都會使用啟動執行器時相同的 Python 執行檔建立全新核心，
無論筆記本儲存的核心名稱為何。

來源根目錄可以是此工作目錄，亦可以是包含確切 PR 修訂版本的
另一個工作目錄。請選擇一個新的證據目錄 <strong>位於</strong> 該工作目錄之外：

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

使用 `--notebook` 可多次執行多個筆記本。或者，選擇
一個預先定義的測試套件：

| 測試套件 | 來源涵蓋範圍 | 相關 PR |
|---|---|---|
| `nlp` | 七個 NLP PyTorch 筆記本，包括 GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Lightning 入門 | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim 嵌入 | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

這些測試套件只指定路徑，並不代表實作已獲批准或已合併。若
所選工作目錄中沒有某個筆記本，執行會明確失敗，而不會略過。
請將 `--root` 指向適當且已審閱的 PR 工作目錄，以測試新增內容。
請保留此分支上的測試工具指令碼，並對該獨立來源執行：

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` 是以秒為單位的限制 <strong>適用於每個儲存格</strong>, 包括訓練及/下載
儲存格。發生錯誤或逾時會令指令以非零狀態結束，並保留
部分執行的筆記本。現有證據目錄絕不會被覆寫。
筆記本標籤，例如 `skip-execution` 或 `raises-exception` 不會隱藏失敗。

## 如實解讀冒煙測試結果

冒煙測試只會執行最先幾個非空的程式碼儲存格。它可以迅速找出
匯入或設定錯誤，但不能證明訓練、
評估或後續練習能正常運作。

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

報告會標示 `smoke_passed`，絕不會標示 `passed`，即使筆記本比冒煙測試上限
還短。完整執行絕不接受 `--max-cells`。兩種模式都不會
暗中改寫模型、減少訓練週期或替換無法取得的資源。

## 解讀證據

請閱讀 `report.json` 以及位於其下的已執行筆記本 `notebooks/`.
報告包含 Git 修訂版本及未提交變更標記、來源 SHA-256 雜湊、Python
執行檔/版本、已安裝套件版本、指定的種子及/裝置、儲存格
數目、經過時間、相依項目一致性及執行錯誤。

執行器會在執行前清除已儲存的輸出，並要求 `pip check` 成功，
預設使用 CPU 可見的 CUDA 設定，並在每個筆記本執行前為 Python 及任何已安裝的
NumPy/和 PyTorch 套件設定種子。使用 `--device auto` 以保留你的
環境中的 GPU 可見性，並使用 `--seed` 變更初始種子。筆記本
程式碼可能會覆寫這些設定；請記錄其行為。僅有隨機種子並不
能保證不同硬件、套件版本或資料集之間的結果完全相同。

為確保可重現性，請使用乾淨的工作目錄，並保留相容的環境
規格及版本清單。未提交變更標記表示僅憑
提交版本無法重現來源：請同時保留已審閱的修補程式。
套件清單包含名稱及/版本，而不含私人套件庫 URL。
已執行的輸出及錯誤訊息仍可能包含敏感資料；
分享前請先檢查相關產物。

請對已審閱的貢獻進行以下額外檢查：

| 範疇 | 成功執行以外需要檢查的證據 |
|---|---|
| NLP 相依項目 | 支援的 Python 版本、乾淨的相依項目解析、實際使用的模型，以及任何省略的預訓練向量下載。經修改或部分執行不等同於未經修改的完整執行。 |
| DQN | 訓練/評估獎勵、回合數、種子及實測 CPU 執行時間。不要因為沒有例外而推斷模型已收斂。 |
| NER | 無效/或孤立 BIO 標籤在實體解碼器與評估中的處理是否一致；並提供小型明確範例，以及保留集上的實體層級分數。 |
| Lightning | 實際的訓練、驗證及測試迴圈呼叫；記錄器/繪圖輸出。 `trainer.fit(...)` 不會執行測試迴圈。 |
| Gensim | 只有未知詞的文章、空批次處理，以及每項比較各自獨立的初始嵌入。 |

執行器會記錄實際發生的情況；它不會自動認證這些
科學檢查，也不會宣稱不受支援的套件組合安全。

## 測試測試工具

執行器測試會在臨時 Git 儲存庫中執行小型產生的筆記本。
額外的課程邏輯測試會載入 PyTorch
入門及遺傳算法筆記本中的實際定義，並在必要時使用輕量級張量替身。
這些測試需要測試工具的相依項目，但不需要 ML 套件、
資料集或模型下載。

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

測試涵蓋來源保留、直譯器/工作目錄選擇、
全新核心、可見的儲存格失敗及逾時、缺少的筆記本、明確的
冒煙測試報告、相依項目衝突及排除路徑。
課程檢查涵蓋參數/梯度更新、N 皇后回溯，以及
PyTorch 分割模型的輸出。對於最後一項，測試會讀取
筆記本來源，並檢查模型是否傳回原始分數，正如損失函數及
遮罩閾值所要求。這些測試不能證明 PyTorch 實際執行正常，也不能證明
訓練已收斂。

NLP 輔助函式及 NER 回歸測試另外需要課程
相依項目中的 NumPy，但不需要 PyTorch、TensorFlow、資料集或模型下載：

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

這些測試會載入實際的輔助函式及筆記本準備/和評估
儲存格。輕量級框架替身會檢查按樣本加權的損失、未知
詞元、保留集句子切分及填充遮罩；完整框架執行
仍須另行驗證。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->