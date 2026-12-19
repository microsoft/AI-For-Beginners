# 使用 Foundry Local 在自己的電腦上執行小型語言模型

歡迎! 這個選擇性延伸內容會示範如何執行 <strong>語言模型</strong> (一種讀取文字並產生文字的程式) 完全 <strong>在自己的電腦上</strong>. 必要課程路徑不需要帳戶、金鑰或付款，而且只有在你同意後才會下載模型。

你會讓模型完成兩項小任務。首先，它會將 20 個虛構的課程支援問題分類為五個標籤，而你會 <strong>評分</strong> 使用純 Python 規則評估它的回答。其次，它會透過呼叫一個小型唯讀查詢函式 (一個 <strong>工具</strong>) 來回答哪一課涵蓋某個主題。這樣的小模型會犯不少錯，而這正是本課的重點：你會衡量錯誤、手動閱讀其中一些，並判斷自己能在多大程度上信任模型。

其他課程都不依賴這一課，因此你現在可以略過，想回來時再繼續。

## 你將學到什麼

* Foundry Local 是什麼，以及如何使用它的 Python SDK 執行模型
<em> 如何查看模型的相關資訊 (大小、授權、裝置) </em>在* 同意下載之前
* 如何傳送一則聊天訊息並讀取回答、Token 數量和所需時間
<em> 如何為 20 個已標記問題的模型評分，以及為什麼分數需要有 </em>分母* (「20 題中答對 6 題」，而不只是百分比)
* 如何手動檢視一個錯誤回答，並判斷這是模型錯誤、標籤有爭議，還是評分器出了問題
* 模型如何安全地呼叫工具：檢查引數、執行唯讀函式，再將結果傳回

## Foundry Local 是什麼？

**Foundry Local** 是 Microsoft 提供的執行階段，可在自己的裝置上執行 AI 模型。它提供 Python **SDK** (軟體開發套件：讓程式碼能使用它的套件)、適用於一般電腦的模型目錄，以及對硬體的自動運用；若無法使用其他硬體，則會改用 CPU。每個模型可能有多種 <em>變體</em>. 變體是針對某種硬體所建置的模型版本：處理器 (CPU)顯示卡 (GPU) 或神經處理器 (NPU)。本課一律使用 CPU 版本，讓每位學習者執行的類型都相同。

使用 SDK 時，模型會執行 **在你自己的 Python 程式中**, 因此你不必另外啟動伺服器。Foundry Local 也提供命令列工具 (目前仍在預覽階段) 以及選用的本機網頁伺服器。本課兩者都不會使用。

它是否保有隱私？Microsoft 的文件指出，提示和回答會在裝置上處理，而 Foundry Local 仍可能透過網路下載模型與元件，並用於選用的診斷功能。它不需要 Azure 訂閱。在本機執行可讓文字留在你的電腦上，但不代表模型一定正確或無害，因此請先閱讀「負責任使用」一節，再將模型用於任何實際用途。

本課會用到幾個詞：

| 詞彙 | 此處的意思 |
|---|---|
| 模型 | 將你的文字轉換成回答的大型數字檔案 |
| 別名 | 目錄中模型的簡短名稱，例如 `qwen2.5-0.5b` (the `0.5b` 表示大約有五億個可調整的數字，與代管聊天服務背後的模型相比非常小) |
| Token | 一小段文字，大約是一個短字或字的一部分 |
| 標準標籤 | 我們判定為正確的答案 <em>在</em> 任何模型看到問題之前 |
| 分母 | 分數的總題數：「20 題中答對 6 題」的分母是 20 |
| 工具 | 模型可以要求你的程式 <em>呼叫</em> 執行的一般函式 |

## 開始之前

| 需求 | 詳細資訊 |
|---|---|
| Python | 3.11 至 3.14，這是 SDK 固定版本宣告支援的範圍。我們在 Python 3.13.14 上使用實際模型完成本課，並在此範圍內的所有版本上執行單元測試 (請參閱 [我們測試了什麼，以及沒有測試什麼](#what-we-tested-and-what-we-did-not)) |
| 磁碟空間 | Python 套件約需 300 MB，此外，若同意下載，還需要為我們測試的模型預留 822 MB |
| 記憶體 | 我們執行時，指令碼的記憶體用量最高約為 1.6 GB |
| 所需時間 | 請預留幾分鐘。我們執行時，SDK 啟動耗時 20 到 36 秒，整個課程耗時 97 秒 (我們最快的指令碼執行時間) 至 213 秒 (筆記本執行時間) 在忙碌的電腦上 |
| 帳戶、金鑰或付款 | 都不需要 |
| 測試環境 | 搭載 CPU 的 Windows 11 x64 筆記型電腦，模型在 CPU 上執行 (請參閱「平台差異」) |

如果你尚未為本課程設定 Python，請從這裡開始 [如何執行程式碼](../../0-course-setup/how-to-run.md).

## 安裝

在此資料夾中開啟終端機 (`lessons/X-Extras/X2-FoundryLocal`) 並建立 <strong>虛擬環境</strong>. 這是一個獨立的套件資料夾，因此本課不會變更你的其他 Python 環境。

在 Windows 上 (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

在 macOS 或 Linux 上 (我們只測試了 Windows 指令):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` 必須輸出 3.11 至 3.14 之間的版本。如果你改用課程的 conda 環境，請在那裡執行 `python --version` 因為此 SDK 無法安裝在較舊或較新的版本上。 `pip install -r requirements.txt` 接著安裝 SDK 及其所需項目，這是唯一需要的安裝步驟。你不必安裝 Foundry Local 命令列工具。

指令碼不需要安裝其他項目。若要執行 <strong>筆記本</strong> 從新的虛擬環境執行時，該環境也需要筆記本核心：請在那裡執行 `pip install ipykernel` 接著 (我們執行筆記本時使用了 `ipykernel` 7.4.0)，你也可以使用已包含此項目的課程 conda 環境。

### 為什麼選用這個特定 SDK 版本？

`requirements.txt` 只有一行： `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** 刻意固定使用一個版本。我們選擇的是通過檢查的最新版本，而不是目前存在的最新版本：在 2026-12-11，我們使用的套件索引上最新版本是 2.5.0。在一項不屬於本資料夾的小型工具測試中 (先呼叫一個天氣工具，再發出第二個請求並傳回工具結果)，2.4.1 在回答中使用了結果，但 2.5.0 發出相同的工具呼叫後，卻回答「很抱歉，我無法協助處理該請求。」我們在 2026-12-11 使用 2.4.1 和 2.5.0 執行了這項測試。先前也檢查過 2.2.1、2.3.0、2.3.1 和 2.4.0，結果也都正確，但我們沒有重複測試。2.5.0 的一般聊天功能正常。測試只使用了一個非常小的模型，因此我們無法確定較大的模型是否也受影響，而且我們沒有使用 2.5.0 執行本課的指令碼。我們固定使用 2.4.1。如果之後想使用較新的 SDK，請先重新執行單元測試和工具步驟，再決定是否信任它。
* **`; python_version < "3.15"`** 是 <em>標記</em>. 它會告訴 pip 只有在 Python 低於 3.15 時才使用這一行，因為 SDK 自己的中繼資料指出支援 Python 3.11 至 3.14。在 Python 3.15 上，pip 會顯示 `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` 且不會安裝任何項目，接著指令碼會停止並顯示清楚的訊息 (請參閱「疑難排解」).
* 這個套件名為 **`foundry-local-sdk`**. 名為 `foundry-local` (的套件 `-sdk`) 並不是這個 SDK，因此請勿安裝。

### 檢查安裝 (不會下載任何模型)

```powershell
python foundry_local_labeller.py --list
```

這會啟動 Foundry Local，列出本課可使用的模型，而且不會下載任何模型。我們執行時，首次啟動耗時 20 到 36 秒。清單刻意只列出符合條件的模型：其授權必須標示為 `apache-2.0` 或 `mit`，必須有 CPU 版本，且必須是用於聊天或程式碼工作的文字模型。

*範例執行環境：2026-12-11、Windows 11 x64 筆記型電腦、Python 3.13.14、SDK 2.4.1 (摘錄：真實輸出中的三行，來自 `--list` 指令；省略其他列):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

每一列都顯示別名、下載大小、SDK 是否在它搜尋的資料夾中找到模型 (`downloaded`)，以及目錄是否標示該模型支援工具呼叫。最後一項只是發行者的說法，不是證明，因此本課會在「讓模型呼叫工具」一節中實際測試完整往返流程。我們只測試了 `qwen2.5-0.5b`。保留其他列，讓你看看自己的目錄提供哪些選項。

這裡 `downloaded=no` 顯示了該訊息，即使模型已經在那台電腦上，因為我們尚未告訴指令碼模型所在的位置。「下載前先查看」和「疑難排解」會說明原因。

## 下載前先查看

模型是大型檔案，因此課程絕不應在你不知情的情況下下載模型。本課絕不會這麼做。只要模型不存在，指令碼就會先列出相關資訊並停止，而且只有在你加入 `--consent-download` (才會下載；在筆記本中，如果你將 `I_CONSENT_TO_DOWNLOAD` 變更為 `True`).

| 情況 | 會發生什麼事 |
|---|---|
| 模型已經在你的電腦上 | 不需要下載任何內容，課程會繼續 |
| 模型不存在，而且你尚未同意 | 指令碼會列出相關資訊，說明沒有下載任何內容，然後以結束代碼 2 停止 |
| 模型不存在，而且你已加入 `--consent-download` | 指令碼會下載模型，每 10% 輸出一行進度，然後繼續 |

相關資訊包括別名、確切的版本、裝置、下載大小、授權，以及檔案預計存放的資料夾。以下是在 SDK 預設模型資料夾為空的電腦上看到的內容：

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*範例執行環境：2026-12-11、Windows 11 x64 筆記型電腦、Python 3.13.14、SDK 2.4.1、別名 qwen2.5-0.5b (實際輸出，結束代碼 2，未下載任何內容):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

同意前請先閱讀這些資訊。確認有足夠的磁碟空間，並且願意使用目前的網路連線，也請閱讀模型的授權。列出的授權是發行者的說法，因此在以該模型為基礎建置任何內容之前，請先閱讀實際授權。若要同意：

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

我們沒有實際執行下載，因為模型已經在使用的電腦上，因此沒有實際下載輸出可供展示。單元測試會使用假模型測試決策邏輯。

如果你已使用 Foundry Local 命令列工具下載模型，SDK 查找模型的資料夾可能與該工具使用的資料夾不同。我們的電腦上確實如此：SDK 顯示 `cached: False` 直到我們加入 `--cache-dir <folder with your downloaded models>`。命令列工具的 `foundry cache location` 會顯示它使用的資料夾。

## ✍️ 範例： [使用 Foundry Local 標記問題並呼叫工具](X2-FoundryLocal.ipynb)

開啟 [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) 筆記本，並逐個儲存格執行。選擇核心 (Python 環境) 也就是你執行 `pip install -r requirements.txt`的環境。筆記本會逐步說明每個步驟，並已儲存一次實際執行的輸出，讓你可以比較結果。除非你變更 `I_CONSENT_TO_DOWNLOAD`.

偏好使用終端機？在此資料夾中將相同課程作為指令碼執行：

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| 選項 | 功能 |
|---|---|
| `--alias` | 要使用的模型別名。這是必填項目，且沒有預設值。 `qwen2.5-0.5b` 是我們 <em>測試過的</em>, 不是推薦使用的模型 |
| `--list` | 列出本課可使用的模型，然後停止 |
| `--cache-dir` | 存放已下載模型的資料夾。若省略此項，則使用 SDK 的預設資料夾 |
| `--consent-download` | 同意在模型不存在時下載 |
| `--system-prompt-file` | 使用你自己的文字檔系統提示，而不是內建提示 |
| `--limit N` | 只使用前 N 個問題。接著會以 N 作為分母計算分數 |
| `--skip-tool` | 略過工具往返流程 |
| `--results-json` | 將原始答案、耗時和分數寫入 JSON 檔案 |
| `--questions` | 使用另一個有標籤的問題檔案 |

script 完成時以 0 結束，發生錯誤時以 1 結束，略過時以 2 結束 (例如，不在目錄中的別名，或尚未下載且未獲同意下載的模型).

`qwen2.5-0.5b` 是較舊系列中的極小型模型。較新的小型模型或許表現更好，但我們沒有測試其他模型，而且每個新模型都需要個別決定是否下載，並進行自己的檢查。

以下輸出來自我們執行 script 和 notebook 的結果。這些都是真實結果，除非區塊標示為「摘錄」，否則沒有經過編輯。

> **2026-12-11 的執行範例，Windows 11 x64 筆記型電腦 (Intel Core Ultra 9 285H、63 GB 記憶體；模型在 CPU 上執行；與其他程式共用，當時負載繁忙)，Python 3.13.14， `foundry-local-sdk` 2.4.1，別名 `qwen2.5-0.5b`.** 模型原本已在這台電腦上，而我們將 `--cache-dir` 指向它。你的耗時會有所不同。

## 一次 Chat Completion

一個 **chat completion** 就是一個問題和一個答案。script 將模型載入記憶體 (notebook 執行時為 9.2 秒) 並請它用一句話解釋感知器，同時將答案限制在 80 個 tokens，避免速度較慢的電腦得等它寫出一篇長篇文章。

*2026-12-11 的執行範例，SDK 2.4.1，別名 `qwen2.5-0.5b` (script 執行，摘錄):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

請注意：

* 答案在句子中途就停止了。 `finish: length` 表示是我們的 80-token 上限截斷了答案，而不是模型。 `finish: stop` 則表示模型自行完成了答案。
<em> 我們要求 </em>一句* 話，結果卻得到好幾句。小型模型常常不理會長度指示。
* 流暢不代表正確。「二元分類」是指分成兩個類別，但答案卻說「兩個或更多群組」。通順的文字可能掩蓋錯誤，因此本課程接下來會為答案評分，而不是只相信讀起來的感覺。
<em> 溫度為 0，表示模型每次都會選擇最可能的下一個 token，因此相同問題應該會得到相同答案。這讓結果具有 </em>可重現性*. 但不代表結果正確。

## 標記問題並為答案評分

`support_questions.json` 包含 20 個 <strong>虛構的</strong> 學習者可能會向本課程提出的問題，沒有使用任何真實學習者資料。每個問題都有一個標準標籤。共有五個標籤 (`setup`, `notebook`, `concept`, `ethics` ，而 `other`) 每個標籤各有四個問題。若程式永遠猜 <em>同一個</em> 標籤，答對數會是 20 題中的 4 題；平均而言，隨機猜測也一樣 (五分之一)。模型必須超越這個數字，才能證明它確實有實用效果。

這個 <strong>系統提示</strong> 是模型在每個問題之前讀取的指示。以下是內建提示：

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

每個問題都會以 `Question: <the question>` 接續 `Label:`的方式傳送給模型，並在全新的聊天工作階段中進行，因此一個問題不會看到另一個問題。每個答案最多 16 個 tokens。

模型不一定會用一個乾淨的單字作答，因此評分器採用嚴格而簡單的規則。 `normalise_answer` 會移除答案前後的空白、將答案轉成小寫，並保留其中的 <strong>第一段連續字母</strong>. 因此 `Setup.` 和 `**Setup**` 會變成 `setup`，而 `I think this is about ethics` 會變成 `i`，這不是標籤。答案為空，或不屬於五個標籤之一，都會算作 <strong>無效</strong>. 這代表答錯，而且仍會計入 20 題的總數。你可能不同意這條規則，但這就是我們 <em>所</em> 制定的規則；採用不同規則就會得到不同分數。

`score_labels` 會將正規化後的答案與標準標籤比對。它會回傳答對數、總題數 (也就是分母)、無效答案數，以及一個 <strong>混淆表</strong>: 每個標準標籤各占一列，每種答案各占一欄，因此答對的答案會落在對角線上。它不會列印百分比，因為 20 題算出的百分比看起來比實際情況更精確。

*2026-12-11 的執行範例，SDK 2.4.1，別名 `qwen2.5-0.5b` (使用內建提示的 script 執行，摘錄):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

解讀方式：

* 模型答對了 **20 題中的 6 題** ；若永遠猜同一個標籤，則會答對 20 題中的 4 題。多答對兩題 <strong>並非</strong> 分類器表現良好的證據，而且只有 20 題時，一兩個答案就可能改變結果。
* 模型 <strong>從未</strong> 回答過 `concept` 或 `other`。它有 `notebook` 8 次回答 `ethics` 、7 次回答，因此 20 個答案中有 15 個只用了這兩個詞。
* 20 個答案中有 3 個是 <strong>無效答案</strong>: `activation`, `convolutions` ，而 `language` 是從問題中直接搬來的詞，不是標籤。
* 答案都很短 (20 個答案總共用了 37 個生成 tokens)，但每次呼叫都會重新傳送指示和問題。2636 個提示 tokens 就是因此而來。
* 這些耗時是在一台負載繁忙、與他人共用的電腦上測得。同樣的 20 個問題，在這次 script 執行中耗時 70.21 秒，在 notebook 執行中耗時 84.74 秒；兩次也得到了相同的 20 個原始答案。

### 誠實記錄一次提示變更

第一次執行後，我們嘗試了對提示做 <strong>一項</strong> 修改：將最後一行 `Reply with the label only: one lowercase word and nothing else.`改成 `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` 以下是我們進行的所有執行結果：

| 執行方式 (script 或 notebook) | 提示 | 答對 | 無效 | 20 次呼叫耗時 |
|---|---|---|---|---|
| Script | 內建 | 20 題中答對 6 題 | 20 題中 3 題 | 70.21 秒 |
| Notebook | 內建 | 20 題中答對 6 題 | 20 題中 3 題 | 84.74 秒 |
| Script | 修改最後一行 | 20 題中答對 7 題 | 20 題中 4 題 | 47.83 秒 |

* 修改後的一行改變了 **20 個答案中的 15 個** (正規化後只有 5 個答案保持不變)，但分數只多答對一題 (從 20 題中的 6 題變成 7 題) 而無效答案數則從 3 題變成 4 題。20 題中只多答對一題的變動是雜訊，不是進步。
* 模型的盲點也改變了。使用內建提示時，它從未回答 `concept` 或 `other`。修改最後一行後，它從未回答 `setup` 或 `notebook`.
<em> 我們是在 </em>看過* 模型對這 20 題的錯誤答案後才修改提示，因此 20 題中答對 7 題 <strong>並非公平的估計</strong> 無法代表修改後的提示在新問題上的表現。問題和提示也出自同一批作者。請將所有這些數字視為課堂練習，而非基準測試。

## 手動檢視一個錯誤

分數無法說明答案錯在哪裡， <em>也無法說明</em> 錯誤原因，因此 script 在標記問題的最後會列出所有未被判定為答對的問題 (上面的執行結果中有 20 題中的 14 題)，並附上原始答案。請你自己讀一讀其中幾題。以下是逐步檢視的一個例子。

*2026-12-11 的執行範例，SDK 2.4.1，別名 `qwen2.5-0.5b` (script 執行，摘錄：14 個項目中的 2 個):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**q17 的檢視示範**

1. **閱讀問題.** 問題指出了特定的課程 notebook 和其中的一個儲存格。提示說， `notebook` 的意思是「關於執行特定課程 notebook 的問題或疑問」，因此標準標籤符合提示的定義。
2. **閱讀提示中的其他定義.** `setup` 是「安裝或設定軟體、環境、核心、硬體或雲端工作區」。其中列出了 <em>核心</em>, 而載入影像時不斷重新啟動的核心可能是記憶體問題，這屬於硬體範疇。提示同時指向兩種解讀。
3. **做出判斷.** 這是一個 <strong>有爭議的標準標籤</strong> ，而且標籤定義彼此重疊。這不算明確的模型錯誤：另一位讀者也可能合理地選擇 `setup`.
4. **決定如何處理.** 保留原本的標準標籤。看過模型答案後才更改標籤，會以不當方式拉高分數。若要更改標籤或定義，請在 <em>執行</em> 之前進行，然後重新為全部 20 題評分。

**並非每個錯誤都像這題一樣.** 請讀讀 q03：「過度擬合和擬合不足有什麼差別？」這題得到 `ethics`。不論如何解讀這個問題，都不可能讓 `ethics` 成為正確答案，因此這是明確的模型錯誤。依類型整理錯誤，比只看分數更有資訊。如果 q17 的標準標籤是 `setup`，第一次執行的分數就會是 20 題中答對 7 題，而不是 6 題：一個有爭議的標籤就能讓分數差一題，這正好說明 20 題能提供的資訊有多有限。

## 讓模型呼叫工具

一個 <strong>工具</strong> (也稱為 <em>函式呼叫</em>) 是一般的 Python 函式，模型可以要求你的程式執行它。模型本身不會執行任何東西：它會寫出工具名稱和一些引數，而 <strong>由你的程式決定</strong> 是否執行。這堂課使用的工具是 `lookup_lesson(topic)`。它刻意設計得簡單又安全：只讀取寫在 `foundry_local_labeller.py`內的表格，不會開啟任何檔案、不會使用網路，並回傳課程的標題和路徑，或回傳一個 `error`.

整個往返流程分成四個步驟：

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**絕不要信任來自模型的引數.** 它們以文字形式傳來，而文字可能是空的、過長、型別錯誤，甚至不是 JSON。 `run_tool_call` 會檢查工具名稱和引數 <em>再</em> 執行查詢：只能有一個鍵， `topic`，內容必須是 1 到 60 個字元的字串。這些呼叫是我們自行編造的， (並非模型輸出):

*2026-12-11 的執行範例，SDK 2.4.1 (notebook 執行；此區塊不涉及模型):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

接著是使用模型的實際往返流程。我們 <em>強制</em> 第一個步驟使用 `ToolChoice.REQUIRED`，因此示範一定會顯示工具呼叫。

*2026-12-11 的執行範例，SDK 2.4.1，別名 `qwen2.5-0.5b` (script 執行):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

請注意：

* **往返流程成功了.** 模型寫出 `{"topic":"perceptron"}`，我們的程式檢查後執行查詢，並將結果傳回。由於我們強制執行第一個步驟，這次結果無法告訴我們模型是否會自行選擇使用工具。我們沒有測試這點。
* **根據工具結果檢視最後的文字.** 第一句與標題相符 `Perceptron` 以及資料夾 `lessons/3-NeuralNetworks/03-Perceptron/` (模型省略了檔名 `README.md`)。第二句 <strong>並非</strong> 來自工具；工具只回傳標題和路徑。那句話是模型補上的，而且資訊量很少。工具結果可以支持答案中的部分內容，但不代表能支持全部內容。
* **`True` 最後一行的檢查方式很粗略.** 它只會檢查答案是否提到課程資料夾或路徑，並不會確認答案中的每項說法都有依據。

## 練習

每項練習只會用到 notebook、script 和這個資料夾，不需要再下載任何內容。

1. **手動檢視一個錯誤.** 從你的錯誤清單中挑選一個問題，但 <em>不要選</em> q17。記下問題、標準標籤、原始答案和你的判斷： <em>模型錯誤</em>, <em>有爭議的標準標籤</em>, <em>評分器過於嚴格</em> 或 <em>提示不清楚</em>. 如果你選擇「有爭議的標準標籤」，請說明你會給哪個標籤，以及原因。範本：

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **超越基準?** 將模型分數與「永遠猜同一個標籤」的基準分數（20 題中答對 4 題）比較。只有 20 題時，這個差距大到足以說明問題嗎？你還需要了解什麼？
3. **更改提示詞，然後公平地檢查.** 將系統提示詞複製到自己的文字檔中，修改措辭，並使用 `--system-prompt-file`。記下你嘗試過的每種措辭。如果你一邊查看這 20 個問題一邊調整措辭，新分數就不再是公平的估計。請先寫 5 到 10 個 <strong>新的</strong> 附有標準答案標籤的問題 <em>再</em> 執行它們，並附上分母報告兩個分數。
4. **教工具一個新詞.** 工具還不認識「neuron」這個詞，因此 `lookup_lesson("neuron")` 會傳回錯誤。在 `foundry_local_labeller.py`中，將 `"neuron"` 加入 `LESSONS` 表格中 Perceptron 項目的關鍵字，呼叫 `lookup_lesson("neuron")` 並確認它現在會傳回 Perceptron 課程。接著從這個資料夾執行單元測試： `python -m unittest discover -s tests`。它們不需要 SDK，也不需要模型。最後，將你的關鍵字改成 `"Neuron"` （首字母大寫），然後再次執行測試。哪個測試會失敗？查詢為什麼也會失敗？ (提示：查詢會先將主題轉成小寫再進行比對。)

## 負責任地使用

* **五億個參數的模型並不是好的分類器.** 上面的分數就是證據。這也是一份只有 20 個虛構問題的分數，而且問題是由與提示詞相同的作者撰寫，因此請將它視為課堂練習，而非基準測試。請勿使用這類模型來判斷任何真實人物的事情，包括真實學習者傳送的訊息。
* **即使呼叫了工具，也要檢查模型的回答.** 「讓模型呼叫工具」中的最終文字包含一項工具從未傳回的說法。重述答案之前，請先將答案與工具結果比對。
* **使用虛構資料或已取得同意的資料.** 除非你有權這麼做，且知道文字會傳送到哪裡，否則請勿將真實學習者的訊息、個人資料或任何機密內容貼到模型中。在本機執行可讓 <em>模型</em> 留在你的電腦上。課程會指示 SDK 不要傳送非必要的遙測資料，但我們沒有檢查網路流量，因此無法保證沒有任何資料離開你的電腦。下載模型確實會使用網路。
* **為工具設置防護措施.** 驗證模型傳送的內容，只公開必要項目；除非有人核准，否則讓工具保持唯讀，並記錄執行過的內容。 `lookup_lesson` 只會讀取固定表格，不會做其他事。
* **檢查授權條款.** 本課程只接受中繼資料標示為 `apache-2.0` 或 `mit`的模型。中繼資料只是發布者的聲明，因此在以任何模型為基礎進行開發之前，請先閱讀其授權條款。
* **說明你測量的內容.** 務必連同分母、模型、SDK 版本和提示詞一起報告分數，並說明是否在看到錯誤後修改過提示詞。

## 疑難排解

以下情況在嘗試新事物時都很常見，並不代表你做錯了什麼。

| 你看到的情況 | 發生原因 | 處理方式 |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` 或 pip 顯示 `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | 你的 Python 版本比 SDK 支援的版本範圍還新 | 使用 Python 3.11 到 3.14 建立新的虛擬環境，然後重新安裝 |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | 執行程式碼的環境中沒有安裝 SDK。在筆記本中，這是核心所使用的環境，而不是終端機的環境 | 將需求套件安裝到該環境，然後重新啟動核心 |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | 別名拼錯了，或你的目錄中沒有列出該別名 | 執行 `--list` 並從中複製一個別名。沒有下載任何模型 |
| `This model is not downloaded yet ... Nothing has been downloaded.` | 這是同意確認步驟，不是錯誤 | 同意 `--consent-download`，或閱讀下一列 |
| `cached: False` 或 `downloaded=no`，但你已經下載了模型 | SDK 查找的資料夾與模型所在的資料夾不同 | 加入 `--cache-dir <folder with your downloaded models>` (在筆記本中設定 `CACHE_DIR`) |
| 你在筆記本中變更了 `CACHE_DIR` 但沒有任何變化 | SDK 已在這個核心中執行，並沿用第一次設定 | 重新啟動核心，然後從最上方重新執行所有儲存格 |
| 第一次啟動很慢，或整個執行過程需要好幾分鐘 | 我們執行時，SDK 啟動花了 20 到 36 秒；電腦忙碌時會更慢 | 請稍候，並關閉不需要的程式。我們執行時，指令碼的記憶體用量峰值約為 1.6 GB |
| 回答在句子中途停止，並顯示 `finish: length` | 達到 token 數量上限 | 提高 `max_output_tokens`，或接受這個結果；標註步驟本來就會刻意如此處理 |
| 你的分數與這裡的範例不同 | 其他 SDK 版本、模型檔案、硬體或提示詞都可能產生不同的回答 | 比較數字 <em>及其分母</em>, 並比較錯誤類型，而不是只看分數是否完全相同 |
| 自行升級 SDK 後，工具步驟回答「I'm sorry, but I can't assist with that request.」 | 我們在 SDK 2.5.0 的小型工具測試中看到這種情況 (請參閱「為什麼使用這個特定版本的 SDK？」) | 改回固定版本，或重新執行工具步驟和單元測試，再決定是否信任新版 |
| 工具步驟停止，並出現提及 `multi-call assistant turn` (的錯誤；指令碼會印出 `FAILED: FoundryLocalException: ...`) | 模型在同一個回答中要求呼叫兩個工具，但 `ask_with_tool` 只會傳回第一個呼叫的結果，而 SDK 要求每個呼叫都要有結果。在本課程的三次執行中，我們沒有遇到這種情況 (兩次指令碼執行和一次筆記本執行) | 略過這個步驟，使用 `--skip-tool`，或修改 `ask_with_tool` 以回應每個呼叫：在同一個後續請求中，為每個 `ToolResultItem` 呼叫 ID 各提供一個 |

## 平台差異

根據 Microsoft 的文件，Foundry Local 支援 Windows、macOS (Apple silicon) 和 Linux。 **我們在一台 Windows 11 x64 筆記型電腦上執行本課程，模型使用 CPU 執行.** 這台筆記型電腦也有圖形處理器 (GPU) 和神經處理器 (NPU)，但我們沒有使用它們。我們沒有在 macOS 或 Linux 上執行，因此無法確認固定版本的 SDK 是否能在這些系統上安裝，也無法確認你的目錄中是否有相同的別名和 CPU 變體。執行 `--list` 即可查看電腦支援的項目。如果找不到某個別名，指令碼會顯示明確訊息並停止，不會下載任何內容。

本課程刻意使用模型的 **CPU 變體** ，讓每位學習者都能進行相同類型的執行。目錄中也可能提供 GPU 和 NPU 變體。我們沒有測試這些變體，它們可能速度更快，也可能有不同的行為。在 Windows 與 macOS 或 Linux 上，建立及啟用虛擬環境的命令各不相同 (請參閱「安裝」)，而下載模型的預設資料夾也取決於你的系統；如果指令碼找不到已下載的模型，請加入 `--cache-dir` 。

## 我們測試了什麼，以及沒有測試什麼

| 項目 | 方式 | 狀態 |
|---|---|---|
| 評分器、查詢工具、引數檢查、答案正規化、同意判斷 | 使用模擬模型執行 62 項單元測試，不需要 SDK 或模型： `python -W error -m unittest discover -s tests`，Python 3.13.14 | 已執行 |
| 在範圍內的其他版本上執行相同的 62 項單元測試 | 在 Windows 11 x64、Python 3.11.18、3.12.16、3.14.10 和 3.15.2 上執行相同命令，環境中未安裝 SDK (測試不需要 SDK) | 已執行 |
| 在 Python 3.14 上安裝 SDK | 在 Python 3.14.10 的新虛擬環境中， `pip install -r requirements.txt` 已安裝 `foundry-local-sdk` 2.4.1 和 `onnxruntime` 1.31.0，而且兩者都能匯入。在該環境中，62 項測試也都通過了。沒有載入模型 | 已執行 (基本) |
| 使用真實模型完成聊天、20 個問題的標註，以及工具往返流程 | 指令碼、Windows 11 x64、CPU、Python 3.13.14、SDK 2.4.1、 `qwen2.5-0.5b` (執行兩次，其中一次修改了提示詞) | 已執行 |
| 筆記本 | 在全新的核心中從頭到尾執行一次，且模型已事先下載到電腦 | 已執行 |
| 同意分支 | 在 SDK 預設資料夾沒有模型的電腦上執行指令碼 | 已執行 |
| 略過訊息 | 不存在的別名 (Python 3.13.14) 和 Python 3.15.2 (pip 試執行和指令碼，未安裝 SDK) | 已執行 |
| 下載本身 | | <strong>未執行</strong> (模型已經在電腦上) |
| 在 Python 3.11、3.12 和 3.14 上使用真實模型執行指令碼，並在 3.11 和 3.12 上安裝 SDK | | <strong>未執行</strong> |
| macOS、Linux、GPU 和 NPU 變體 | | <strong>未執行</strong> |
| 任何不是 `qwen2.5-0.5b`的模型；讓模型自行選擇工具 | | <strong>未執行</strong> |
| 在 SDK 2.4.1 和 2.5.0 上進行的小型工具測試，不屬於這個資料夾 | 先使用一個天氣工具，再透過第二個請求傳回結果：Windows 11 x64、CPU、Python 3.13.14、 `qwen2.5-0.5b` | 已執行 |
| 使用本課程自有指令碼的 SDK 2.5.0 | | <strong>未執行</strong> (請參閱「為什麼使用這個特定版本的 SDK？」) |

## 接下來可以做什麼

如果你想改用託管模型，請參閱 [Microsoft Foundry 延伸內容](../X3-Foundry/README.md)。這種方式需要 Azure 訂閱，而且可能產生費用；本課程並不依賴它。若想了解本機模型如何將句子轉換成向量，請試試 [embeddings 延伸內容](../X4-Embeddings/README.md).

## 這個資料夾中的檔案

| 檔案 | 內容 |
|---|---|
| `README.md` | 本課程 |
| `X2-FoundryLocal.ipynb` | 筆記本，內含一次真實執行的輸出 |
| `foundry_local_labeller.py` | 輔助程式碼和命令列指令碼：評分器、查詢工具和 Foundry Local 配接器 |
| `support_questions.json` | 附有標準答案標籤的 20 個虛構問題 |
| `requirements.txt` | 固定版本的 SDK |
| `tests/test_scorer.py` | 離線單元測試 |

## 參考資料

* [什麼是 Foundry Local？](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [開始使用 Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Foundry Local SDK 參考資料](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Foundry Local CLI 參考資料](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (命令列工具目前為預覽版)
* [GitHub 上的 Foundry Local](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->