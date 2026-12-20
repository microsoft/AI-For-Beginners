# 可重現的 notebook 執行

這個執行工具可協助貢獻者指出哪些 notebook 儲存格實際執行過，並列明所用的
來源修訂版本和 Python 環境。它會儲存已執行的 notebook 副本
及 JSON 報告，而不會取代來源 notebook。

成功執行並不代表模型質素良好。除了執行
報告外，亦請檢視學習目標、評估方法和量度結果。
翻譯資料夾一律會排除。

## 準備隔離環境

請使用你正在檢視的課程所支援的 Python 版本。虛擬
環境可讓其套件與其他課程及系統上的
Python 分開。請先安裝與課程相容的依賴項，再安裝此資料夾中的
測試工具。

例如，在 PowerShell 中由 repository 根目錄執行：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

安裝套件時，請使用機構認可的套件來源或路由包裝程式。
不要在 requirements 檔案中加入內部套件來源網址或憑證。
此執行工具不會替你安裝套件或下載 PR 程式碼。

測試工具不包括 PyTorch、TensorFlow、資料集或模型權重。
每個不相容的依賴項堆疊都請使用獨立環境。不要為了在一個
指令中執行所有測試套件，而混用 TensorFlow 和 PyTorch 課程環境
。

## 執行完整 notebook

首先檢視 notebook 程式碼：執行程式碼可能會下載資料、在
課程目錄建立檔案，以及存取你的環境。此執行工具並非沙盒。
每個 notebook 都會使用啟動執行工具的同一個 Python 執行檔，建立全新的核心，
不論 notebook 已儲存的核心名稱為何。

來源根目錄可以是此工作目錄，也可以是 PR 的確切修訂版本所在的獨立
工作目錄。請選擇新的證據目錄 **，並放在** 該工作目錄之外：

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

使用 `--notebook` 多次以執行多個 notebook。或者，選擇
一個預先定義的測試套件：

| 測試套件 | 來源涵蓋範圍 | 相關 PR |
|---|---|---|
| `nlp` | 七個 NLP PyTorch notebook，包括 GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Lightning 入門 | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim 嵌入向量 | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

這些測試套件列出的是路徑，並非已核准或已合併的實作。若 notebook
不在所選工作目錄中，便會明確報錯，而非略過。
測試新增內容時，請指向 `--root` 經檢視的相應 PR 工作目錄。
將測試工具指令碼保留在此分支，並對該獨立來源執行：

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` 是以秒為單位的上限 **，套用於每個儲存格**, ，包括訓練/和下載
儲存格。發生錯誤或逾時會令指令以非零狀態結束，並保留
部分執行的 notebook。現有證據目錄絕不會被覆寫。
Notebook 標籤，例如 `skip-execution` 或 `raises-exception` ，不會隱藏失敗。

## 如實看待冒煙測試結果

冒煙測試只會執行最前面的少數非空程式碼儲存格。它可以迅速找出
匯入或設定錯誤，但不能證明訓練、
評估或後續練習能正常運作。

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

報告會寫明 `smoke_passed`，而非 `passed`，即使 notebook 比冒煙測試上限
短。完整執行絕不接受 `--max-cells`。兩種模式都不會
暗中改寫模型、減少 epoch 數目，或替換無法取得的資產。

## 解讀證據

請閱讀 `report.json` ，並一併檢視 `notebooks/`.
下的已執行 notebook。報告會包括 Git 修訂版本和未提交變更標記、來源 SHA-256 雜湊、Python
執行檔/版本、已安裝套件版本、指定的隨機種子、/裝置、儲存格
數目、經過時間、依賴項一致性及執行錯誤。

執行前，執行工具會清除已儲存的輸出，並要求 `pip check` 通過；
預設使用可見 CPU 的 CUDA 設定，並在每個 notebook 執行前為 Python 及任何已安裝的
NumPy/和 PyTorch 套件設定隨機種子。使用 `--device auto` 以保留你的
環境中 GPU 的可見性，並使用 `--seed` 以更改初始隨機種子。Notebook
程式碼可以覆寫這些設定；請記錄其行為。單靠隨機種子並
不能保證在不同硬件、套件版本或資料集之間得出相同結果。

為確保可重現性，請使用乾淨的工作目錄，並保留相容的環境
規格以及版本清單。未提交變更標記表示
單靠該提交版本無法重現來源：亦請保留經檢視的修補程式。
套件清單只包含名稱和/版本，不會包含私有登記處網址。
已執行的輸出和錯誤訊息仍可能包含敏感資料；
分享前請檢視相關產物。

請對經檢視的貢獻額外進行以下檢查：

| 範疇 | 除成功執行外，還要檢視的證據 |
|---|---|
| NLP 依賴項 | 支援的 Python 版本、乾淨的依賴項解析、實際使用的模型，以及任何未下載的預訓練向量。經修改或部分執行不等同於未經修改的完整執行。 |
| DQN | 訓練/和評估獎勵、回合數、隨機種子及量度所得的 CPU 執行時間。沒有例外並不代表已收斂。 |
| NER | 實體解碼器和評估之間，對無效/或孤立 BIO 標籤的一致處理；以及一個明確的小型例子和保留集實體層級分數。 |
| Lightning | 實際的訓練、驗證和測試迴圈呼叫；記錄器/繪圖輸出。 `trainer.fit(...)` 不會測試測試迴圈。 |
| Gensim | 只含未知詞的文章、空批次處理，以及每項比較各自獨立的初始嵌入向量。 |

執行工具會記錄實際發生的事；它不會自動認證這些
科學檢查，也不會宣告不支援的套件組合安全。

## 測試測試工具

執行工具的測試會在臨時 Git 儲存庫中執行由程式生成的小型 notebook。
其他課程邏輯測試會載入 PyTorch
入門和遺傳演算法 notebook 中的實際定義，並在有需要時使用輕量級張量替身。
這些測試需要測試工具的依賴項，但不需要 ML 套件、
資料集或模型下載。

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

測試涵蓋來源保留、直譯器/工作目錄選擇、
全新核心、可見的儲存格失敗和逾時、缺少 notebook、明確的
冒煙測試報告、依賴項衝突及排除路徑。
課程檢查涵蓋參數/梯度更新、N 皇后回溯，以及
PyTorch 分割模型的輸出。對於最後一項，測試會讀取
notebook 來源，並檢查模型是否傳回原始分數，因為損失函數和
遮罩閾值都預期如此。這些測試不能證明 PyTorch 實際執行正常，亦不能證明
訓練已收斂。

NLP 輔助函數和 NER 回歸測試亦需要課程
依賴項中的 NumPy，但不需要 PyTorch、TensorFlow、資料集或模型下載：

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

這些測試會載入實際的輔助函數和 notebook 準備/及評估
儲存格。輕量級框架替身會檢查按樣本加權的損失、未知
詞元、保留集句子分割和填充遮罩；完整框架執行
仍是獨立的驗證步驟。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->