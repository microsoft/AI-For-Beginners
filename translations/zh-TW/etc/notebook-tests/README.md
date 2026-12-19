# 可重現的筆記本執行

此執行工具可協助貢獻者指出實際執行了哪些筆記本儲存格，並說明所使用的
原始碼修訂版與 Python 環境。它會儲存已執行的筆記本副本
和 JSON 報告，而不會取代來源筆記本。

成功執行並不代表模型品質良好。除了執行
報告，也請檢視學習目標、評估方法和測量結果。
翻譯資料夾一律排除。

## 準備隔離的環境

請使用您要審查的課程支援的 Python 版本。虛擬
環境可讓套件與其他課程及系統的
Python 分開。請先安裝與課程相容的相依套件，再安裝此資料夾中的
測試工具。

例如，在 PowerShell 中從儲存庫根目錄執行：

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r etc\notebook-tests\requirements.txt
```

安裝套件時，請使用組織核准的套件來源或路由包裝程式。
請勿將內部套件來源網址或憑證放入需求檔。
執行工具不會替您安裝套件或下載 PR 程式碼。

測試工具不包含 PyTorch、TensorFlow、資料集或模型權重。
請為每個不相容的相依套件組合使用個別環境。請勿混用
TensorFlow 與 PyTorch 課程環境，只為了在一個
命令中執行所有測試套件。

## 執行完整筆記本

首先請檢視筆記本程式碼：執行程式碼可能會下載資料、在
課程目錄中建立檔案，並存取您的環境。此執行工具不是沙箱。
每個筆記本都會使用啟動執行工具的同一個 Python 執行檔，建立新的核心，
不受筆記本儲存的核心名稱影響。

來源根目錄可以是此工作複本，也可以是該 PR
修訂版的另一個工作複本。請選擇新的證據目錄 <strong>位於</strong> 該工作複本之外：

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root . `
  --notebook lessons\3-NeuralNetworks\03-Perceptron\Perceptron.ipynb `
  --output C:\temp\ai-evidence\perceptron-run-1
```

使用 `--notebook` 多次，以執行多個筆記本。或者，選擇
一個預先定義的測試套件：

| 測試套件 | 來源涵蓋範圍 | 相關 PR |
|---|---|---|
| `nlp` | 七個 NLP PyTorch 筆記本，包含 GPT | [#782](https://github.com/microsoft/AI-For-Beginners/pull/782) |
| `dqn` | CartPole DQN | [#766](https://github.com/microsoft/AI-For-Beginners/pull/766) |
| `ner` | PyTorch NER | [#764](https://github.com/microsoft/AI-For-Beginners/pull/764) |
| `lightning` | Lightning 入門 | [#763](https://github.com/microsoft/AI-For-Beginners/pull/763) |
| `gensim` | Gensim 嵌入 | [#762](https://github.com/microsoft/AI-For-Beginners/pull/762) |

這些測試套件列出的是路徑，並不代表實作已核准或合併。若筆記本
不存在於所選工作複本中，便會明確失敗，而不會略過。
請指向 `--root` 適當且經審查的 PR 工作複本，以測試新增內容。
請保留此分支上的測試工具指令碼，並以它對該獨立來源執行：

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn `
  --timeout 1800 `
  --output C:\temp\ai-evidence\pr766-run-1
```

`--timeout` 是以秒為單位的上限 <strong>每個儲存格</strong>, 包括訓練/和下載
儲存格。發生錯誤或逾時時，命令會以非零狀態結束，並保留
部分執行的筆記本。現有的證據目錄絕不會被覆寫。
筆記本標籤，例如 `skip-execution` 或 `raises-exception` 不會隱藏失敗。

## 如實看待冒煙測試結果

冒煙測試只會執行前幾個非空白程式碼儲存格。它可以快速找出
匯入或設定錯誤，但無法證明訓練、
評估或後續練習可正常運作。

```powershell
.\.venv\Scripts\python.exe etc\notebook-tests\run_notebooks.py `
  --root C:\work\AI-For-Beginners-pr766 `
  --suite dqn --mode smoke --max-cells 2 `
  --output C:\temp\ai-evidence\pr766-smoke-1
```

報告會標示 `smoke_passed`，絕不會標示 `passed`，即使筆記本比冒煙測試的限制還短
也一樣。完整執行絕不接受 `--max-cells`。兩種模式都不會
暗中改寫模型、減少訓練週期，或替換無法取得的資產。

## 解讀證據

請閱讀 `report.json` 以及位於下方的已執行筆記本 `notebooks/`.
報告包含 Git 修訂版與未提交變更旗標、來源 SHA-256 雜湊、Python
執行檔/版本、已安裝套件版本、指定的隨機種子/裝置、儲存格
數量、經過時間、相依套件一致性和執行錯誤。

執行工具會在執行前清除已儲存的輸出，並要求 `pip check` 通過，
預設採用可使用 CPU 的 CUDA 設定，並在每個筆記本執行前為 Python 和已安裝的
NumPy/與 PyTorch 套件設定隨機種子。使用 `--device auto` 以保留您
環境的 GPU 可見性，並使用 `--seed` 來變更初始隨機種子。筆記本
程式碼可能會覆寫這些設定；請記錄其行為。僅靠隨機種子並
不能保證在不同硬體、套件版本或資料集上得到相同結果。

為了可重現性，請使用乾淨的工作複本，並保留相容的環境
規格以及版本清單。未提交變更旗標表示
僅憑提交版本無法重現來源：也請保留經審查的修補內容。
套件清單包含名稱/和版本，而非私人登錄檔網址。
已執行的輸出和錯誤訊息仍可能包含敏感資訊；
分享前請先檢查產出檔案。

請對經審查的貢獻額外執行以下檢查：

| 領域 | 除成功執行外應檢查的證據 |
|---|---|
| NLP 相依套件 | 支援的 Python 版本、乾淨的相依套件解析、實際使用的模型，以及省略的預訓練向量下載項目。修改過或不完整的執行不等同於未修改的完整執行。 |
| DQN | 訓練/評估獎勵、回合數、隨機種子及實測 CPU 執行時間。不要因為沒有例外錯誤，就推斷模型已收斂。 |
| NER | 無效/或孤立 BIO 標籤在實體解碼器與評估中的處理是否一致；以及明確的小型範例和保留集實體層級分數。 |
| Lightning | 實際的訓練、驗證和測試迴圈呼叫；記錄器/繪圖輸出。 `trainer.fit(...)` 不會執行測試迴圈。 |
| Gensim | 僅含未知詞的文章、空批次處理，以及每組比較各自獨立的初始嵌入。 |

執行工具會記錄實際發生的情況；它不會自動認證這些
科學檢查，也不會宣告不支援的套件組合可安全使用。

## 測試測試工具

執行工具測試會在暫存的 Git 儲存庫中執行產生的小型筆記本。
額外的課程邏輯測試會載入 PyTorch
入門課程和基因演算法筆記本中的實際定義，並在必要時使用輕量級張量替身。
這些測試需要測試工具的相依套件，但不需要 ML 套件、
資料集或模型下載。

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s etc\notebook-tests -p "test_*.py" -v
```

測試涵蓋來源保留、直譯器/工作目錄選擇、
新核心、可見的儲存格失敗與逾時、缺少筆記本、明確的
冒煙測試報告、相依套件衝突和排除路徑。
課程檢查涵蓋參數/梯度更新、N 皇后回溯，以及
PyTorch 分割模型的輸出。針對最後一項，測試會讀取
筆記本原始碼，並檢查模型是否傳回原始分數，符合損失函數和
遮罩閾值的預期。這些測試無法證明 PyTorch 實際執行或
訓練已收斂。

NLP 輔助函式和 NER 回歸測試另外需要課程
相依套件中的 NumPy，但不需要 PyTorch、TensorFlow、資料集或模型下載：

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s lessons\5-NLP -p "test_nlp_regressions.py" -v
```

這些測試會載入實際的輔助函式和筆記本準備/與評估
儲存格。輕量級框架替身會檢查依樣本加權的損失、未知
詞元、保留句子的切分和填補遮罩；完整框架執行
仍是另一個獨立的驗證步驟。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->