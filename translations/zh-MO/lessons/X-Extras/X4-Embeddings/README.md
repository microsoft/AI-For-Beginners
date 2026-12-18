# 使用本機模型比較嵌入

歡迎! 這個可選的補充內容配合 [第 14 課：嵌入](../../5-NLP/14-Embeddings/README.md)。它讓你可以在自己的電腦上使用 Foundry Local 試用 <strong>嵌入模型</strong> (一種將句子轉換成一串數字的模型) 所需步驟不需要帳戶、金鑰或付款，而且只有在你同意後才會下載模型。

你會比較兩種衡量兩個句子相似程度的方法。第一種是簡單的 <strong>詞袋</strong> 只計算共同出現的詞語。第二種是真正的嵌入模型。兩者都會以相同的 20 條虛構課程支援問題進行評分，讓你親自看看各自在哪些地方會出錯。

其他課程都不依賴本課，所以你可以現在跳過，之後任何時候再回來。

## 你將學到甚麼

* 如何使用本機嵌入模型將文字轉換成向量，以及 1024 個數字組成的向量是甚麼樣子
* 如何使用 <strong>餘弦相似度</strong>
* 用幾行 Python 建立詞袋基準，讓嵌入模型有可比較的對象
<em> 如何使用 <strong>最近鄰留一法</strong>, 為何分數需要有 </em>分母* (「20 題中答對 15 題」，而不是單純的百分比)
* 如何親自檢視一個錯誤答案，判斷是方法、標籤還是資料出了錯

## 簡單詞彙

| 詞語 | 此處的意思 |
|---|---|
| 嵌入 | 由模型產生、代表文字含義的一串數字 |
| 向量 | 任何一串數字；此處嵌入是 1024 個數字，詞袋則是 232 個詞語計數 |
| 餘弦相似度 | 表示兩個向量方向有多相近的數值，範圍由 -1 至 1；數值越高，代表越相似 |
| 詞袋 | 計算每個詞語出現的次數，並忽略詞語順序 |
| 最近鄰 | 最相似的 <em>其他</em> 項目 |
| 留一法 | 每條問題都會與其他 19 條比較，絕不會與自己比較 |
| 標準標籤 | 在任何方法看到問題之前，我們已決定正確的答案 |
| 分母 | 分數的總題數：「20 題中答對 15 題」的分母是 20 |
| 別名 | Foundry Local 型錄中模型的簡稱 |

## 開始之前

| 所需項目 | 詳情 |
|---|---|
| Python | 3.11 至 3.14，這是固定版本的 SDK 所聲明支援的範圍 |
| 磁碟空間 | Python 套件約需 300 MB，另需 495 MB 下載模型 (我們測試時，模型在磁碟上佔用了 511 MB) |
| 記憶體 | 我們測試時，指令碼的記憶體用量峰值約為 1.6 GB (1556 MB) |
| 時間 | 預留幾分鐘。我們測試時，在 CPU 上為 36 個句子產生嵌入需時 32 至 53 秒；模型已下載的情況下，整個指令碼需時 37 至 58 秒 |
| 帳戶、金鑰或付款 | 均不需要 |
| 測試環境 | 配備 CPU 執行模型的 Windows 11 x64 手提電腦 (請參閱「平台差異」) |

如果你尚未為本課程設定 Python，請先從 [如何執行程式碼](../../0-course-setup/how-to-run.md).

## 安裝

在此資料夾中開啟終端機 (`lessons/X-Extras/X4-Embeddings`) 並建立一個 <strong>虛擬環境</strong>, 用來存放套件的私人資料夾。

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

`requirements.txt` 內容只有一行： `foundry-local-sdk==2.4.1; python_version < "3.15"`。該 `==` 刻意固定使用一個版本：這是我們測試過的版本，而 [第 X2 課](../X2-FoundryLocal/README.md#why-this-exact-version-of-the-sdk) 會解釋為何較新的版本不一定更好。我們沒有在 SDK 2.5.0 上試跑本實驗。標記 `python_version < "3.15"` 會在 Python 版本不受 SDK 支援時阻止 pip 安裝，而指令碼隨後會顯示清晰訊息並停止。這個套件是 `foundry-local-sdk`；名為 `foundry-local` 的套件則是另一回事。

## 下載前先查看

模型是大型檔案，因此本實驗絕不會在你不知情的情況下下載。首先，看看你的型錄提供哪些模型 (這不會下載任何內容):

```powershell
python 01_compare_embeddings.py --list
```

*範例執行環境：2026-12-12、Windows 11 x64 手提電腦、Python 3.13.14、SDK 2.4.1:*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
2 embedding models have a CPU variant with licence apache-2.0 or mit (smallest first):
  qwen3-embedding-0.6b              495 MB  downloaded=yes
  qwen3-embedding-8b               5773 MB  downloaded=no
```

請使用較小的模型。8b 模型大十多倍，而且我們沒有執行它。我們刻意不設定預設別名：由你選擇模型。

然後使用別名執行指令碼。如果模型不存在，而你又未同意下載，指令碼會列出資料、說明沒有下載任何內容，然後以結束代碼 2 停止：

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

如要同意下載，請加入旗標。下載只會進行一次：

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b --consent-download
```

### 關於課程模型檢查的說明

課程設有 [模型預檢](../../../etc/model-preflight/README.md) 在課程使用模型之前先進行檢查。對於 `qwen3-embedding-0.6b` 它接受了型錄中的資料 (CPU 版本、495 MB， `apache-2.0`以及公開來源)，但其即時探測只懂得測試聊天模型或工具呼叫模型。它無法探測嵌入模型，而且絕不會下載模型。因此，本實驗的即時檢查就是實驗本身：如果模型的任務不是 `embeddings` ，或其授權不是 `apache-2.0` 或 `mit`，指令碼便會拒絕該模型；我們亦使用真正的模型執行了一次 (請參閱「我們測試了甚麼」).

## 步驟 1：先作預測

開啟 `support_questions.json`。裡面有 20 條虛構問題，每條都有一個標準標籤： `setup`, `notebook`, `concept`, `ethics` 例如， `other`「過度擬合與擬合不足有甚麼分別？」的標籤是 `concept`.

在執行任何操作之前，先寫下你的猜測：20 條問題中，詞袋和嵌入模型各有多少條會找到標籤 <em>相同</em> 的最近鄰？然後執行實驗並作比較。

## 步驟 2：執行

```powershell
python 01_compare_embeddings.py --alias qwen3-embedding-0.6b
```

指令碼會依次完成五件事：

1. 列印模型資料並進行檢查；
2. 在一次請求中為 20 條問題及來自 `pairs.json` 的 16 個句子產生嵌入，並列印形狀和所需時間；
3. 為相同文字建立詞袋向量 (詞彙表共有 232 個詞語);
4. 使用每種方法為每條問題找出最相似的 <em>其他</em> 問題，並核對標準標籤；
5. 列印每種方法的分數、配對表，以及需要檢視的問題。

實用選項： `--limit 10` 只使用首 10 條問題 (此時分數的總題數為 10)，而且 `--results-json out.json` 會儲存分數和計時資料，但不會儲存向量。

*執行範例 (節錄)，Windows 11 x64 手提電腦、CPU、Python 3.13.14、SDK 2.4.1， `qwen3-embedding-0.6b`:*

```text
  36 vectors of 1024 numbers each, 32.23 s in total
  bag of words: a vocabulary of 232 words, so vectors of 232 counts
...
Score, bag of words: 7 of 20
Score, embedding:    15 of 20
```

在同一部電腦上執行四次，兩種方法的分數都相同 (20 題中答對 7 題和 15 題)；只有所需時間有所不同。這只是 <strong>一個</strong> 小型實驗：請參閱「誠實的限制」。

## 步驟 3：含義相同，還是詞語相同？

`pairs.json` 有 8 對虛構句子。四對含義相同，但共同詞語不多 (`same_meaning`)；另外四對有共同詞語，但含義不同 (`shared_words`)。指令碼會列印兩種方法計算出的每對句子的餘弦相似度：

| 配對 | 類型 | 詞袋 | 嵌入 |
|---|---|---|---|
| p01 | same_meaning | 0.120 | 0.603 |
| p02 | same_meaning | 0.208 | 0.626 |
| p03 | same_meaning | 0.126 | 0.689 |
| p04 | same_meaning | 0.000 | 0.716 |
| p05 | shared_words | 0.609 | 0.381 |
| p06 | shared_words | 0.548 | 0.425 |
| p07 | shared_words | 0.920 | 0.964 |
| p08 | shared_words | 0.435 | 0.444 |

對於四對 `same_meaning` 句子，嵌入每次得出的數值都比詞袋高。對於 p05 和 p06，詞袋得出的數值較高，儘管兩者含義不同。請仔細查看 p07 和 p08：嵌入為 p07 評出 0.964，對於一對被我們標記為 <em>不</em> 含有相同含義的句子來說，這個數值很高。這個結果值得仔細檢視，而不是隱瞞：請開啟 `pairs.json` 並判斷問題出在句子配對、我們的標籤還是模型。另外請注意，不同模型的餘弦值尺度並不相同，因此一個模型的 0.6 並不等於另一個模型的 0.6。

## 步驟 4：親自檢視一個錯誤

我們的執行結果中，嵌入方法有 5 個錯誤：q03↔q04、q06、q08 和 q10。例如，q03 (「過度擬合與擬合不足有甚麼分別？」，標準標籤為 `concept`) 的最近鄰是 q04 (「訓練集低估某些群體的代表性，如何導致不公平的結果？」，標準標籤為 `ethics`) ，餘弦相似度為 0.581，而 q04 的最近鄰亦是 q03。兩條問題都是關於模型如何從資料中學習，因此讀者可能會對標籤有不同看法。

選一個你自己的錯誤，並思考三個問題：是 <em>模型</em> 出錯，還是 <em>標籤</em> 有爭議，抑或是 <em>資料</em> 太少，令方法無法找到更好的鄰居？每個問題各寫一句。只有第一種情況才算是模型錯誤。

## 如何閱讀輸出

* **分數是以總題數為分母的答對數.** 「20 題中答對 15 題」表示 20 條問題中有 15 條找到標籤相同的最近鄰。
* **每一 `ERR` 行** 都會顯示問題、最近鄰和餘弦值。請核對最近鄰的標準標籤。
* **指令碼會刻意以警告作結:** 這只是以少量資料執行一次的結果，並不能說明哪種方法較好。

## 練習

1. **修改詞彙表.** 在 `embedding_tools.py`中，找到 `tokenize` 並讓它移除這些詞語 `the`, `a`, `is`, `how` 以及 `i`。執行離線測試，然後再執行實驗。詞袋分數有改變嗎？請連同分母一併報告。
2. **新增一對句子.** 在 `pairs.json` 中加入第九對句子，並預測詞袋會判斷錯誤而嵌入會判斷正確。執行實驗。你的預測正確嗎？
3. **修改標籤.** 複製 `support_questions.json` 到新檔案，修改一個你認為有爭議的標準標籤，然後使用 `--questions your-file.json`執行。分數有甚麼變化？這說明了以 20 個項目計算的分數有甚麼特點？
4. **使用 `--limit`.** 使用 `--limit 10`執行。為甚麼以 10 題為分母的分數不能與以 20 題為分母的分數比較？
5. **試試另一個模型.** 如果你的磁碟有 5773 MB 可用空間，請執行 `--list` ，然後使用 `--consent-download`執行 8b 別名。比較錯誤的 <em>類型</em> 。切勿比較不同模型產生的向量。

## 誠實的限制

* **20 條問題遠不足以構成基準測試.** 多答對或少答對一題，分數就會變動 5 個百分點。問題和標籤均由同一批作者撰寫。
* **一次執行結果不能證明哪種方法較好.** 結果只適用於這個模型、這些資料和這部電腦。
* **此處的詞袋是最簡單的基準方法.** 更好的基準方法 (例如，為較少見的詞語加權的方法) 可能會有更好的表現，而我們沒有測試這類方法。
* <strong>不同模型產生的向量不能互相比較</strong> 因為這些數字代表的意思各不相同。
* **僅限虛構資料.** 除非你有權這樣做，否則不要將真實學習者的訊息或任何機密資料貼到模型中。提示內容會留在你的電腦上，因為此指令碼不會透過網絡呼叫來嵌入文字。下載模型時會使用網絡，而 SDK 仍可能為其自身元件連接網絡。我們沒有檢查網絡流量。
* **檢查授權條款.** 實驗只接受中繼資料標示為 `apache-2.0` 或 `mit`。中繼資料是發布者的聲明。

## 費用與安全

| 項目 | 預期情況 |
|---|---|
| 費用 | 無。無須帳戶、金鑰或託管服務 |
| 下載 | 一次，約 495 MB，適用於 `qwen3-embedding-0.6b` (我們執行時磁碟上約佔 511 MB) |
| 記憶體 | 我們執行時峰值約為 1.6 GB |
| CPU 執行時間 | 在我們的四次執行中，為 36 個句子建立嵌入需時 32 至 53 秒 |
| 模型儲存位置 | 位於以實驗名稱命名的快取資料夾： `.ai-for-beginners-x4` 如果你沒有傳入 `--cache-dir` |
| 如何刪除 | 關閉任何正在使用它的程式，然後刪除該資料夾。在 Windows 上 (PowerShell): `Remove-Item -Recurse -Force "$HOME\.ai-for-beginners-x4"`。在 macOS 或 Linux 上： `rm -rf ~/.ai-for-beginners-x4`。先檢查路徑，因為刪除後無法復原 |

## 疑難排解

| 你看到的情況 | 發生原因 | 處理方法 |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` 或者 pip 顯示 `Ignoring foundry-local-sdk: markers ...` | 你的 Python 版本比 SDK 支援的版本新 | 使用 Python 3.11 至 3.14 建立虛擬環境，然後重新安裝 |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | 執行指令碼的環境中缺少 SDK | 在該環境中安裝必要套件 |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | 別名拼寫錯誤，或你的目錄中沒有列出該別名 | 執行 `--list` 並從中複製一個別名。沒有下載任何內容 |
| `This model is not downloaded yet ... Nothing has been downloaded.` | 這是同意步驟，並非錯誤 | 同意 `--consent-download` |
| `cached: False` 即使你已經下載了模型 | SDK 在不同的資料夾中搜尋 | 新增 `--cache-dir <folder with your downloaded models>` |
| 執行需時一分鐘或以上 | 使用 CPU 建立嵌入速度較慢，而電腦繁忙時會更慢 | 請稍候，並關閉不需要的程式 |
| 你的分數與範例不同 | SDK 版本、模型檔案或硬件有所不同 | 比較數字 <em>以及其分母</em> 和錯誤類型 |

## 平台差異

根據 Microsoft 的文件，Foundry Local 支援 Windows、macOS (Apple 晶片) 及 Linux。 **我們在一部配備 CPU 的 Windows 11 x64 手提電腦上執行此實驗.** 我們沒有在 macOS 或 Linux 上執行，也沒有使用 GPU 或 NPU 版本。此實驗刻意指定 CPU 版本，讓每位學習者都能以相同方式執行。

Microsoft Learn 頁面「使用 Foundry Local 產生文字嵌入」展示了一種較新的讀取嵌入的方法 (一個 `embedding.dimensions` 屬性)。已固定版本的 SDK 2.4.1 不存在該屬性，因此此實驗會在 `01_compare_embeddings.py`中自行解碼原始數字。如果你改用較新的 SDK，請重新執行離線測試和實驗。

## 我們測試了甚麼，以及沒有測試甚麼

| 項目 | 方法 | 狀態 |
|---|---|---|
| 數學、詞袋、最近鄰、評分、格式化、使用假 SDK 的 SDK 配接器、同意流程、文件 | 離線測試，不使用 SDK 或模型： `python -W error -m unittest discover -s tests`，在 Windows 11 x64 上 | 已執行：在 Python 3.11.18、3.12.16、3.13.14 和 3.14.10 上通過 70 項測試 |
| 真實模型 | 指令碼、Windows 11 x64、CPU、Python 3.13.14、SDK 2.4.1， `qwen3-embedding-0.6b`：執行四次，第一次包括下載 | 已執行 |
| `--list`、未知別名及同意分支 (快取資料夾為空，沒有下載任何內容) | Python 3.13.14 | 已執行 |
| 8b 模型 | | <strong>未執行</strong> |
| macOS、Linux、GPU 和 NPU | | <strong>未執行</strong> |
| SDK 2.5.0 | | <strong>未執行</strong> |
| 此 README 中的 bash 指令 | | <strong>未執行</strong> |
| 課程針對此模型的預檢探測 | 目錄檢查已通過；即時探測不適用於嵌入模型 (請參閱上方的備註) | 部分執行 |

## 執行離線測試

```powershell
python -W error -m unittest discover -s tests
```

這些測試無須 SDK 或模型，且耗時不到一秒。

## 接下來可以做甚麼

如果你想改為試用託管模型，請參閱 [Microsoft Foundry 延伸內容](../X3-Foundry/README.md)。此方法需要 Azure 訂閱，並可能產生費用；此實驗不依賴它。如要在本機執行小型聊天模型，請參閱 [Foundry Local 延伸內容](../X2-FoundryLocal/README.md).

## 此資料夾中的檔案

| 檔案 | 內容 |
|---|---|
| `README.md` | 此實驗 |
| `01_compare_embeddings.py` | 命令列指令碼及 Foundry Local 配接器 |
| `embedding_tools.py` | 輔助程式碼：餘弦、詞袋、最近鄰、評分、格式化 |
| `support_questions.json` | 20 條虛構問題及其標準標籤 (與 X2 中相同的檔案) |
| `pairs.json` | 8 組虛構句子配對 |
| `requirements.txt` | 已固定版本的 SDK |
| `tests/test_tools.py` | 輔助程式碼和資料的離線測試 |
| `tests/test_lab.py` | 使用假 SDK 測試指令碼的離線測試 |
| `tests/test_docs.py` | 確保此 README 與程式碼內容一致的離線測試 |

## 參考資料

* [使用 Foundry Local 產生文字嵌入](https://learn.microsoft.com/azure/foundry-local/how-to/how-to-generate-embeddings)
* [甚麼是 Foundry Local？](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Local SDK 參考資料](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [第 14 課：嵌入](../../5-NLP/14-Embeddings/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->