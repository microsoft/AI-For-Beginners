# 使用本機模型比較嵌入向量

歡迎! 這個選修補充內容搭配 [第 14 課：嵌入向量](../../5-NLP/14-Embeddings/README.md)。它讓你可以在自己的電腦上使用 Foundry Local 試用 <strong>嵌入模型</strong> (一種會將句子轉換成數字清單的模型) 必要步驟不需要帳戶、金鑰或付款，而且只有在你同意後才會下載模型。

你將比較兩種衡量句子相似程度的方法。第一種是單純的 <strong>詞袋</strong> 只計算共同出現的詞語。第二種是真正的嵌入模型。兩種方法都會使用相同的 20 個虛構課程支援問題進行評分，讓你親自看看各自在哪些地方會出錯。

其他課程都不依賴這一課，所以你可以先跳過，想學的時候再回來。

## 你將學到什麼

* 如何使用本機嵌入模型將文字轉換成向量，以及 1024 個數字組成的向量長什麼樣子
* 如何使用 <strong>餘弦相似度</strong>
* 如何用幾行 Python 建立詞袋基準方法，讓嵌入模型有比較對象
<em> 如何使用 <strong>最近鄰留一法</strong>, 為什麼分數需要有 </em>分母* (「20 題中答對 15 題」，而不是只有百分比)
* 如何手動閱讀一個錯誤答案，並判斷是方法、標籤還是資料出了問題

## 幾個詞彙

| 詞語 | 此處的意思 |
|---|---|
| 嵌入向量 | 由模型產生、代表文字意義的數字清單 |
| 向量 | 任何數字清單；此處的嵌入向量有 1024 個數字，詞袋則有 232 個詞頻計數 |
| 餘弦相似度 | 介於 -1 到 1 之間的數值，表示兩個向量的指向有多一致；數值越高，代表越相似 |
| 詞袋 | 計算每個詞語出現的頻率，並忽略順序 |
| 最近鄰 | 最相似的 <em>其他</em> 項目 |
| 留一法 | 每個問題都會與其他 19 個問題比較，不會與自己比較 |
| 標準標籤 | 任何方法查看問題之前，我們就決定為正確答案的標籤 |
| 分母 | 分數所依據的總數：「20 題中答對 15 題」的分母是 20 |
| 別名 | Foundry Local 目錄中模型的簡稱 |

## 開始之前

| 需求項目 | 詳細資訊 |
|---|---|
| Python | 3.11 至 3.14，這是固定版本的 SDK 所宣告支援的範圍 |
| 磁碟空間 | Python 套件約需 300 MB，另需 495 MB 下載模型 (我們執行時，它在磁碟上占用了 511 MB) |
| 記憶體 | 我們執行時，指令碼的尖峰用量約為 1.6 GB (1556 MB) |
| 時間 | 預留幾分鐘。在我們的測試中，使用 CPU 為 36 個句子產生嵌入向量花了 32 到 53 秒；模型已下載的情況下，整個指令碼花了 37 到 58 秒 |
| 帳戶、金鑰或付款 | 都不需要 |
| 測試環境 | 搭載 Windows 11 x64 的筆記型電腦，模型使用 CPU 執行 (請參閱平台差異) |

如果你還沒為課程設定 Python，請先從 [如何執行程式碼](../../0-course-setup/how-to-run.md).

## 安裝

在此資料夾中開啟終端機 (`lessons/X-Extras/X4-Embeddings`) 並建立 <strong>虛擬環境</strong>, 用來存放套件的私人資料夾。

在 Windows 上 (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
python -m pip install -r requirements.txt
```

在 macOS 或 Linux 上 (我們只測試了 Windows 指令):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip install -r requirements.txt
```

`requirements.txt` 只有一行： `foundry-local-sdk==2.4.1; python_version < "3.15"`。 `==` 刻意固定使用一個版本：這是我們測試過的版本，而且 [第 X2 課](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) 會說明為什麼較新的版本不一定比較好。我們沒有在 SDK 2.5.0 上測試這個實驗。這個標記 `python_version < "3.15"` 會在 Python 版本不受 SDK 支援時停止 pip，接著指令碼會顯示清楚的訊息並停止。該套件是 `foundry-local-sdk`；名為 `foundry-local` 的套件則是另一回事。

## 下載前先了解

模型是大型檔案，因此這個實驗絕不會在你不知情的情況下下載模型。首先，看看你的目錄中有哪些選項 (這不會下載任何內容):

```powershell
python 01_compare_embeddings.py --list
```

*範例執行環境：2026-12-12、Windows 11 x64 筆記型電腦、Python 3.13.14、SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

請使用較小的模型。8b 模型大了十倍以上，而且我們沒有執行它。刻意不設定預設別名：由你選擇模型。

接著使用別名執行指令碼。如果找不到模型，而且你尚未同意下載，程式會列出相關資訊、說明沒有下載任何內容，然後以結束代碼 2 停止：

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

```text
This model is not downloaded yet.
  alias:    qwen3-embedding-0.6b
  variant:  qwen3-embedding-0.6b-generic-cpu:1
  device:   CPU
  download: 495 MB
  licence:  apache-2.0
  stored in: the cache folder you chose
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

若要同意下載，請加上旗標。下載只會進行一次：

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### 關於課程模型檢查的說明

課程有一項 [模型預檢](../../../etc/model-preflight/README.md) 會在課程使用模型之前先檢查模型。對於 `qwen3-embedding-0.6b` 它接受了目錄中的資訊 (CPU 版本、495 MB、 `apache-2.0`公開來源)，但即時探測功能只知道如何測試聊天模型或工具呼叫模型。它無法探測嵌入模型，而且絕不會下載模型。因此，這項實驗的即時檢查就是實驗本身：此指令碼會拒絕任務類型不是 `embeddings` 或授權不是 `apache-2.0` 或 `mit`的模型，而且我們已使用真正的模型執行過一次 (請參閱我們測試的內容).

## 步驟 1：先猜測

開啟 `support_questions.json`。其中有 20 個虛構問題，每個問題都有一個標準標籤： `setup`, `notebook`, `concept`, `ethics` 或 `other`。例如，「過度擬合和擬合不足有什麼差別？」的標籤是 `concept`.

執行任何操作之前，先寫下你的猜測：20 個問題中，有多少個問題的最近鄰與其 <em>相同</em> 標籤？分別猜猜詞袋和嵌入模型的結果。接著執行實驗並比較。

## 步驟 2：執行

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

指令碼會依序執行五件事：

1. 列印模型資訊並進行檢查；
2. 在單次請求中，為 20 個問題和來自 `pairs.json` 的 16 個句子產生嵌入向量，並列印向量形狀和所需時間；
3. 為相同文字建立詞袋向量 (詞彙表共有 232 個詞);
4. 使用每種方法，找出每個問題最相似的 <em>其他</em> 問題，並檢查標準標籤；
5. 列印各方法的分數、配對表格和待檢視的問題。

實用選項： `--limit 10` 只使用前 10 個問題 (此時分數的總題數是 10)，而且 `--results-json out.json` 會儲存分數和執行時間，不包含向量。

*範例執行 (節錄)，Windows 11 x64 筆記型電腦、CPU、Python 3.13.14、SDK 2.4.1， `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

在同一台電腦上執行四次，兩種方法的分數都相同 (20 題中答對 7 題和 15 題)；只有執行時間不同。這只是 <strong>一項</strong> 小型實驗：請參閱誠實看待限制。

## 步驟 3：意義相同還是用詞相同？

`pairs.json` 有 8 組虛構句子配對。其中四組意思相同，但共同詞語很少 (`same_meaning`)；另外四組則有共同詞語，但意思不同 (`shared_words`)。指令碼會列印兩種方法對每組配對計算出的餘弦相似度：

| 配對 | 類型 | 詞袋 | 嵌入向量 |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

對於四組 `same_meaning` 配對，嵌入模型每次的數值都比詞袋高。對於 p05 和 p06，即使兩者意思不同，詞袋的數值仍比較高。請仔細查看 p07 和 p08：嵌入模型給 p07 的分數是 0.964；對於一組被我們標記為 <em>沒有</em> 共同意義的配對來說，這是很高的分數。這種結果值得檢視，而不是隱瞞：請開啟 `pairs.json` 並判斷問題出在這組配對、我們的標籤，還是模型。另外請注意，不同模型的餘弦值尺度各異，因此某個模型的 0.6 不代表和另一個模型的 0.6 相同。

## 步驟 4：手動檢視一個錯誤

在我們的測試中，嵌入模型有 5 個錯誤：q03↔q04、q06、q08 和 q10。例如，q03 (「過度擬合和擬合不足有什麼差別？」，標準標籤 `concept`) 將 q04 (「訓練集未充分呈現某些群體，如何導致不公平的結果？」，標準標籤 `ethics`) 當作最近鄰，餘弦相似度為 0.581，而 q04 的最近鄰也反向指向 q03。兩者都是關於模型如何從資料中學習的問題，因此讀者可能會對標籤有不同看法。

挑選一個你自己的錯誤，並思考三個問題：是 <em>模型</em> 錯了、 <em>標籤</em> 有爭議，還是 <em>資料</em> 太少，導致方法找不到更好的鄰居？每個問題各寫一句。只有第一種情況才是模型錯誤。

## 如何解讀輸出

* **分數是以分母為基準的計數.** 「20 題中答對 15 題」表示 20 個問題中，有 15 個問題的最近鄰與其標籤相同。
* **每一 `ERR` 列** 都會顯示問題、最近鄰和餘弦相似度。請檢查最近鄰的標準標籤。
* **指令碼刻意在結尾顯示警告:** 這只是使用極少量資料的一次執行結果，無法說明哪種方法比較好。

## 練習

1. **變更詞彙表.** 在 `embedding_tools.py`中，找到 `tokenize` 並讓它刪除這些詞語： `the`, `a`, `is`, `how` 和 `i`。執行離線測試，再執行實驗。詞袋分數有變嗎？請連同分母一起報告。
2. **新增一組配對.** 在 `pairs.json` 中新增第九組配對，並預測詞袋會判斷錯誤、嵌入模型會判斷正確。執行實驗。你的預測正確嗎？
3. **修改標籤.** 複製 `support_questions.json` 到新檔案，修改一個你認為有爭議的標準標籤，然後使用 `--questions your-file.json`執行。分數有什麼變化？這讓你了解到以 20 個項目計算的分數有什麼限制？
4. **使用 `--limit`.** 以 `--limit 10`執行。為什麼 10 題的分數不能和 20 題的分數相比？
5. **試試另一個模型.** 如果你有 5773 MB 的磁碟空間，請執行 `--list` 接著使用 `--consent-download`執行 8b 別名。比較兩種方法的 <em>錯誤類型</em> 。絕不要比較來自不同模型的向量。

## 誠實看待限制

* **20 個問題對於基準測試來說少得多.** 多答對或少答對一題，分數就會變動 5 個百分點。問題和標籤都是由同一批作者撰寫的。
* **單次執行結果無法證明哪種方法比較好.** 結果只適用於這個模型、這份資料和這台電腦。
* **此處的詞袋是最簡單的基準方法.** 更好的基準方法 (例如，為罕見詞語加權的方法) 可能表現更好，但我們沒有測試。
* <strong>不同模型的向量不能互相比較</strong> 因為數字代表的意義不同。
* **僅使用虛構資料.** 除非你有權這麼做，否則請勿將真實學習者的訊息或任何機密內容貼到模型中。提示會留在你的電腦上，因為此指令碼不會透過網路呼叫來嵌入文字。下載模型時會使用網路，而 SDK 仍可能為了自身元件連線至網路。我們未檢查網路流量。
* **檢查授權條款.** 本實驗室只接受中繼資料標示為 `apache-2.0` 或 `mit`的模型。中繼資料是發布者的聲明。

## 成本與安全性

| 項目 | 預期情況 |
|---|---|
| 費用 | 免費。不需要帳戶、金鑰或託管服務 |
| 下載 | 一次，約 495 MB，適用於 `qwen3-embedding-0.6b` (我們執行時，磁碟上約佔 511 MB) |
| 記憶體 | 我們執行時，尖峰用量約為 1.6 GB |
| CPU 執行時間 | 我們執行四次，每次將 36 個句子嵌入需 32 到 53 秒 |
| 模型儲存位置 | 位於以實驗室名稱命名的快取資料夾： `.ai-for-beginners-x4` 未提供 `--cache-dir` |
| 時，位於你的使用者資料夾 | 關閉所有使用該模型的程式，然後刪除該資料夾。在 Windows 上 (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`。在 macOS 或 Linux 上： `rm -rf ~/.ai-for-beginners-x4`。請先確認路徑，因為刪除後無法復原 |

## 疑難排解

| 你看到的情況 | 發生原因 | 處理方式 |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` 或 pip 顯示 `Ignoring foundry-local-sdk: markers ...` | 你的 Python 版本比 SDK 支援的版本新 | 使用 Python 3.11 到 3.14 建立虛擬環境，然後重新安裝 |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | 執行指令碼的環境中沒有安裝 SDK | 將必要套件安裝到該環境中 |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | 別名拼錯了，或你的型錄中沒有列出該別名 | 執行 `--list` 並從中複製一個別名。尚未下載任何內容 |
| `This model is not downloaded yet ... Nothing has been downloaded.` | 這是同意步驟，不是錯誤 | 同意 `--consent-download` |
| `cached: False` ，即使你已經下載模型 | SDK 查找的是另一個資料夾 | 加入 `--cache-dir <folder with your downloaded models>` |
| 執行需要一分鐘或更久 | 在 CPU 上進行嵌入的速度較慢，而電腦忙碌時會更慢 | 請稍候，並關閉不需要的程式 |
| 你的分數與範例不同 | SDK 版本、模型檔案或硬體不同 | 比較數字 <em>及其分母</em> 以及錯誤類型 |

## 平台差異

根據 Microsoft 的文件，Foundry Local 支援 Windows、macOS (Apple silicon) 和 Linux。 **我們在一台搭載 Windows 11 x64 的筆記型電腦上執行本實驗室，並使用 CPU 執行模型.** 我們未在 macOS 或 Linux 上執行，也未使用 GPU 或 NPU 版本。本實驗室刻意指定 CPU 版本，讓每位學習者都能以相同方式執行。

Microsoft Learn 頁面〈使用 Foundry Local 產生文字嵌入〉展示了一種看起來較新的方式來讀取嵌入 (一個 `embedding.dimensions` 屬性)。固定使用的 SDK 2.4.1 中沒有該屬性，因此本實驗室會自行解碼原始數值，並在 `01_compare_embeddings.py`中進行。如果你改用較新的 SDK，請重新執行離線測試和本實驗室。

## 我們測試了什麼，以及沒有測試什麼

| 項目 | 方式 | 狀態 |
|---|---|---|
| 數學、詞袋、最近鄰、評分、格式化、使用假 SDK 的 SDK 介接器、同意流程、文件 | 離線測試，不需要 SDK 或模型： `python -W error -m unittest discover -s tests`，在 Windows 11 x64 上 | 已執行：在 Python 3.11.18、3.12.16、3.13.14 和 3.14.10 上，70 項測試全部通過 |
| 實際模型 | 指令碼、Windows 11 x64、CPU、Python 3.13.14、SDK 2.4.1、 `qwen3-embedding-0.6b`：執行四次，第一次包含下載 | 已執行 |
| `--list`、未知別名及同意分支 (快取資料夾為空，未下載任何內容) | Python 3.13.14 | 已執行 |
| 8b 模型 | | <strong>未執行</strong> |
| macOS、Linux、GPU 和 NPU | | <strong>未執行</strong> |
| SDK 2.5.0 | | <strong>未執行</strong> |
| 本 README 中的 bash 指令 | | <strong>未執行</strong> |
| 課程針對此模型的預檢探測 | 型錄檢查已通過；即時探測不適用於嵌入模型 (請參閱上方說明) | 部分執行 |

## 執行離線測試

```powershell
python -W error -m unittest discover -s tests
```

這些測試不需要 SDK 或模型，執行時間不到一秒。

## 接下來可以做什麼

如果你想改試託管模型，請參閱 [Microsoft Foundry 延伸內容](../X3-Foundry/README.md)。此方式需要 Azure 訂用帳戶，而且可能會產生費用；本實驗室不依賴此服務。若要在本機執行小型聊天模型，請參閱 [Foundry Local 延伸內容](../X2-FoundryLocal/README.md).

## 此資料夾中的檔案

| 檔案 | 用途 |
|---|---|
| `README.md` | 本實驗室 |
| `01_compare_embeddings.py` | 命令列指令碼和 Foundry Local 介接器 |
| `embedding_tools.py` | 輔助程式碼：餘弦、詞袋、最近鄰、評分、格式化 |
| `support_questions.json` | 20 個虛構問題及其標準標籤 (與 X2 中相同的檔案) |
| `pairs.json` | 8 組虛構句子配對 |
| `requirements.txt` | 固定版本的 SDK |
| `tests/test_tools.py` | 輔助程式碼與資料的離線測試 |
| `tests/test_lab.py` | 使用假 SDK 測試指令碼的離線測試 |
| `tests/test_docs.py` | 確保本 README 與程式碼內容一致的離線測試 |

## 參考資料

* [使用 Foundry Local 產生文字嵌入](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [什麼是 Foundry Local？](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local SDK 參考資料](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [第 14 課：嵌入](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->