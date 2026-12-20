# 使用 Foundry Local 在自己的電腦上執行小型語言模型

歡迎! 這個可選的額外單元會示範如何執行 <strong>語言模型</strong> (一個讀取文字並輸出文字的程式) 完全 <strong>在自己的電腦上</strong>. 必修部分不需要帳戶、金鑰或付款；只有在你同意後，才會下載模型。

你會讓模型完成兩項小任務。首先，它會把 20 條虛構的課程支援問題分類為五個標籤，而你會用簡單的 Python 規則為它的答案 <strong>評分</strong> 。其次，它會透過詢問一個小型、唯讀的查詢函式來回答問題 (一個 <strong>工具</strong>) ，以找出哪一課涵蓋某個主題。非常小型的模型會犯不少錯，而這正是本課的重點：你會衡量錯誤、親自閱讀其中一些答案，並判斷自己可以在多大程度上信任這個模型。

其他課程都不依賴本課，因此你可以先跳過，之後想學時再回來。

## 你會學到甚麼

* 甚麼是 Foundry Local，以及如何使用其 Python SDK 執行模型
<em> 如何查看模型的資料 (大小、授權、裝置) </em>在* 同意下載之前
* 如何傳送一則聊天訊息，並讀取答案、詞元數量和所需時間
<em> 如何為 20 條已標記的問題評分，以及為何分數需要有 </em>分母* (「20 題中答對 6 題」，而不只是百分比)
* 如何親自檢視一個錯誤答案，並判斷它是模型錯誤、標籤有爭議，還是評分器出了問題
* 模型如何安全地呼叫工具：檢查引數、執行唯讀函式，再把結果傳回

## 甚麼是 Foundry Local？

**Foundry Local** 是 Microsoft 的執行環境，可在你自己的裝置上執行 AI 模型。它提供 Python **SDK** (軟件開發套件：讓你的程式碼能使用它的套件)、一份為一般電腦準備的模型目錄，以及對硬件的自動使用；如有需要，則改用 CPU。每個模型都可能有多種 <em>版本</em>. 模型版本是為某種硬件而建置的模型：處理器 (CPU)、顯示卡 (GPU) 或神經處理器 (NPU)。本課一律要求使用 CPU 版本，讓每位學員都能以相同方式執行。

使用 SDK 時，模型會執行 **在你自己的 Python 程式內**, 因此你不必啟動獨立的伺服器。Foundry Local 亦提供命令列工具 (目前仍處於預覽階段) 以及可選的本機網頁伺服器。本課兩者都不會使用。

私隱方面如何？Microsoft 的文件指出，提示和答案會在裝置上處理；Foundry Local 仍可能使用網絡下載模型和元件，以及進行可選的診斷。它不需要 Azure 訂閱。在本機執行可讓文字留在你的電腦上，但不代表模型一定正確或無害，因此在把模型用於任何真實用途之前，請先閱讀「負責任使用」一節。

本課會用到幾個詞語：

| 詞語 | 此處的意思 |
|---|---|
| 模型 | 將你的文字轉換為答案的一個大型數字檔案 |
| 別名 | 模型目錄中模型的簡短名稱，例如 `qwen2.5-0.5b` (的 `0.5b` 表示大約有五億個可調整的數字；與託管聊天服務背後的模型相比，這個數量非常少) |
| 詞元 | 一小段文字，大約是一個短詞或詞語的一部分 |
| 標準標籤 | 我們認定正確的答案 <em>在</em> 任何模型看到問題之前 |
| 分母 | 評分所依據的總數：「20 題中答對 6 題」的分母是 20 |
| 工具 | 一個一般函式，模型可以 <em>要求</em> 你的程式碼執行 |

## 開始之前

| 所需項目 | 詳情 |
|---|---|
| Python | 3.11 至 3.14，這是固定版本的 SDK 所宣告支援的範圍。我們在 Python 3.13.14 上使用真實模型執行本課，並在此範圍內的每個版本上執行單元測試 (請參閱 [我們測試了甚麼，以及沒有測試甚麼](#what-we-tested-and-what-we-did-not)) |
| 磁碟空間 | Python 套件約需 300 MB，另加我們測試的模型所需的 822 MB；只有在你同意下載後才會佔用 |
| 記憶體 | 我們執行時，程式的記憶體用量最高約為 1.6 GB |
| 時間 | 預留幾分鐘。我們的執行結果中，SDK 啟動需時 20 至 36 秒，而整個課程需時 97 秒 (我們最快的程式執行時間) 至 213 秒 (筆記簿執行時間) 在繁忙的電腦上 |
| 帳戶、金鑰或付款 | 都不需要 |
| 測試環境 | 一部搭載 CPU 執行模型的 Windows 11 x64 手提電腦 (請參閱平台差異) |

如果你尚未為課程設定 Python，請從 [如何執行程式碼](../../0-course-setup/how-to-run.md).

## 安裝

在此資料夾中開啟終端機 (`lessons/X-Extras/X2-FoundryLocal`) 並建立一個 <strong>虛擬環境</strong>. 這是一個獨立的套件資料夾，因此本課不會更改你的其他 Python 環境。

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

`python --version` 必須顯示 3.11 至 3.14 之間的版本。如果你改用課程的 conda 環境，請在該環境中執行 `python --version` ，因為此 SDK 無法安裝在較舊或較新的版本上。 `pip install -r requirements.txt` 接着會安裝 SDK 及其所需項目，這是唯一需要的安裝步驟。你不必安裝 Foundry Local 命令列工具。

程式不需要其他項目。如要執行 <strong>筆記簿</strong> ，在新建的虛擬環境中，該環境亦需要筆記簿核心：請執行 `pip install ipykernel` 。 (我們執行筆記簿時使用了 `ipykernel` 7.4.0)；你亦可以使用已包含該項目的課程 conda 環境。

### 為何 SDK 要使用這個特定版本？

`requirements.txt` 只包含一行： `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** 刻意固定使用一個版本。我們選擇的是通過檢查的最新版本，而非現有的最新版本：截至 2026-12-11，我們使用的套件索引上最新版本是 2.5.0。在一項不屬於此資料夾的小型工具測試中 (使用一個天氣工具，然後再次提出要求並傳回工具結果)，2.4.1 在答案中使用了結果，但 2.5.0 作出相同的工具呼叫後，卻回答「抱歉，我無法協助處理該要求。」我們在 2026-12-11 測試了 2.4.1 和 2.5.0。較早前測試的 2.2.1、2.3.0、2.3.1 和 2.4.0 也都給出了正確答案，但我們沒有再次測試。2.5.0 的一般聊天功能正常。測試只使用了一個非常小型的模型，因此我們無法判斷較大型的模型是否也受影響，而且我們沒有在 2.5.0 上執行本課的程式。我們固定使用 2.4.1。如果日後想使用較新的 SDK，請先重新執行單元測試和工具步驟，再決定是否信任它。
* **`; python_version < "3.15"`** 是一個 <em>標記</em>. 它會告訴 pip 只在 Python 低於 3.15 時使用這一行，因為 SDK 自身的中繼資料指出它支援 Python 3.11 至 3.14。在 Python 3.15 上，pip 會顯示 `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` 並且不會安裝任何項目，之後程式會以清晰的訊息停止 (請參閱疑難排解).
* 套件的名稱是 **`foundry-local-sdk`**. 名為 `foundry-local` (的套件 `-sdk`) 並不是此 SDK，所以不要安裝它。

### 檢查安裝 (不會下載模型)

```powershell
python foundry_local_labeller.py --list
```

這會啟動 Foundry Local，列出本課可使用的模型，而且不會下載任何模型。我們的執行結果中，首次啟動需時 20 至 36 秒。清單刻意只列出符合以下條件的模型：授權必須標示為 `apache-2.0` 或 `mit`，必須有 CPU 版本，而且必須是用於聊天或編碼的文字模型。

*執行範例：2026-12-11，Windows 11 x64 手提電腦、Python 3.13.14、SDK 2.4.1 (摘錄：真實輸出中的三行 `--list` 指令輸出，其餘項目省略):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

每一列都顯示別名、下載大小、SDK 是否在其查找的資料夾中找到模型 (`downloaded`)，以及目錄是否聲稱模型支援工具呼叫。最後一項只是發佈者的說法，並非證明，因此本課會在「讓模型呼叫工具」一節中以實際往返測試驗證。我們只測試了 `qwen2.5-0.5b`。保留其他列，是為了讓你看看自己的目錄提供甚麼。

此處 `downloaded=no` 顯示了這項訊息，儘管模型已經在該電腦上，因為我們沒有告訴程式模型所在的位置。「下載前先查看」和「疑難排解」會解釋原因。

## 下載前先查看

模型是大型檔案，因此課程絕不應在你不知情的情況下下載模型。本課絕不會這樣做。只要模型尚未下載，程式就會先顯示相關資料並停止；只有在你加入 `--consent-download` (時才會下載；若在筆記簿中，請將 `I_CONSENT_TO_DOWNLOAD` 改為 `True`).

| 情況 | 會發生甚麼事 |
|---|---|
| 模型已在你的電腦上 | 無須下載，課程會繼續 |
| 模型尚未下載，而你沒有同意 | 程式會顯示相關資料、說明沒有下載任何項目，並以結束代碼 2 停止 |
| 模型尚未下載，而你已加入 `--consent-download` | 程式會下載模型，每完成 10% 就顯示一行訊息，然後繼續 |

相關資料包括別名、確切版本、裝置、下載大小、授權，以及檔案將儲存的資料夾。以下是我們在 SDK 預設模型資料夾為空的電腦上看到的內容：

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*執行範例：2026-12-11，Windows 11 x64 手提電腦、Python 3.13.14、SDK 2.4.1、別名 qwen2.5-0.5b (真實輸出，結束代碼 2，沒有下載任何項目):*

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

同意之前請先閱讀這些資料。確認你有足夠的磁碟空間，並且願意使用相關網絡連線；亦請閱讀模型的授權。列出的授權是發佈者的說法，因此在以模型建立任何項目之前，請先閱讀正式授權。若要同意：

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

我們沒有實際執行下載，因為我們使用的電腦上已經有該模型，所以沒有可展示的真實下載輸出。決策邏輯由使用假模型的單元測試涵蓋。

如果你已經使用 Foundry Local 命令列工具下載模型，SDK 查找的資料夾可能與該工具使用的資料夾不同。我們的電腦上確實不同：SDK 顯示 `cached: False` ，直到我們加入 `--cache-dir <folder with your downloaded models>`為止。命令列工具的 `foundry cache location` 會顯示其資料夾。

## ✍️ 範例： [使用 Foundry Local 為問題分類並呼叫工具](X2-FoundryLocal.ipynb)

開啟 [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) 筆記簿，並逐格執行。選擇核心 (即 Python 環境) 你執行 `pip install -r requirements.txt`的環境。筆記簿會逐步解釋每個步驟，並已儲存一次真實執行的輸出，方便你比較結果。除非你更改 `I_CONSENT_TO_DOWNLOAD`.

偏好使用終端機？在此資料夾中以程式執行同一課程：

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| 選項 | 作用 |
|---|---|
| `--alias` | 要使用的模型別名。此選項為必填，且沒有預設值。 `qwen2.5-0.5b` 是我們 <em>測試過的</em>, 並非建議 |
| `--list` | 列出本課可使用的模型，然後停止 |
| `--cache-dir` | 存放已下載模型的資料夾。省略此選項則使用 SDK 的預設資料夾 |
| `--consent-download` | 若模型尚未下載，則同意下載 |
| `--system-prompt-file` | 使用你從文字檔提供的系統提示，而非內置提示 |
| `--limit N` | 只使用前 N 條問題。評分時會以 N 作為分母 |
| `--skip-tool` | 略過工具往返呼叫 |
| `--results-json` | 將原始答案、所用時間和分數寫入 JSON 檔案 |
| `--questions` | 使用另一個已標記問題的檔案 |

指令碼完成時會以 0 結束；發生錯誤時以 1 結束；略過時則以 2 結束 (例如，目錄中沒有的別名，或尚未下載模型且未獲同意).

`qwen2.5-0.5b` 是較舊系列中的一個非常小型模型。較新的小型模型可能表現更好，但我們沒有測試其他模型；每個新模型都需要另行決定是否下載，並進行各自的檢查。

以下輸出來自我們執行指令碼和 Notebook 的結果。全部都是真實輸出，只有標明「摘錄」的區塊經過編輯。

> **2026-12-11 範例執行：Windows 11 x64 手提電腦 (Intel Core Ultra 9 285H、63 GB 記憶體；模型在 CPU 上執行；當時與其他程式共用資源，而且系統繁忙)，Python 3.13.14， `foundry-local-sdk` 2.4.1，別名 `qwen2.5-0.5b`.** 模型原已存放在這部電腦上，而我們將 `--cache-dir` 指向它。你的用時會有所不同。

## 一次 Chat Completion

一個 **Chat Completion** 就是一個問題和一個答案。指令碼會將模型載入記憶體 (Notebook 執行用時 9.2 秒) 並要求它用一句話解釋感知器，答案上限為 80 個 tokens，讓速度較慢的電腦不用等候一篇長篇文章。

*2026-12-11 範例執行：SDK 2.4.1，別名 `qwen2.5-0.5b` (指令碼執行，摘錄):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

請注意：

* 答案在句子中途停止。 `finish: length` 表示是我們設定的 80-token 上限令答案結束，而不是模型自行結束。 `finish: stop` 則表示模型自行完成了答案。
<em> 我們要求它給出 </em>一句* 句子，結果得到好幾句。小型模型往往會忽略長度指示。
* 流暢不代表正確。「二元分類」指的是兩個類別，但答案卻說「兩個或以上的群組」。流暢的文字可能掩蓋錯誤，因此本課餘下部分會為答案評分，而不是只看答案讀起來是否順暢。
<em> temperature 為 0，表示模型每次都會選取最有可能的下一個 token，因此同一個問題應該會得到相同答案。這使結果 </em>可重複*. 但不代表結果正確。

## 為問題加上標籤並為答案評分

`support_questions.json` 包含 20 個 <strong>虛構的</strong> 學員可能會向本課提出的問題，沒有使用任何真實學員資料。每個問題都有一個標準標籤，共有五個標籤 (`setup`, `notebook`, `concept`, `ethics` ，而且 `other`) 每個標籤各有四個問題。若程式總是猜測同一個 <em>相同的</em> 標籤，20 題中會答對 4 題；平均而言，隨機猜測也會答對這麼多題 (五分之一)。模型必須超越這個數字，才能證明它確實有實用之處。

這個 <strong>系統提示</strong> 是模型在每個問題之前會讀到的指示。以下是內置提示：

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

每個問題都會以 `Question: <the question>` 後接 `Label:`的形式傳送給模型，每次都會開啟全新的聊天工作階段，因此每個問題都不會看到其他問題。每個答案的上限是 16 個 tokens。

模型不一定會只用一個乾淨的詞作答，因此評分器採用嚴格而簡單的規則。 `normalise_answer` 會移除答案首尾的空格、將答案轉為小寫，並保留其 <strong>首段連續字母</strong>. 因此 `Setup.` 和 `**Setup**` 會變成 `setup`，而 `I think this is about ethics` 會變成 `i`，這並不是標籤。空白答案或不屬於五個標籤之一的答案均會計作 <strong>無效</strong>. 這是錯誤答案，而且仍會計入 20 題總數。你可能不同意這條規則，但這就是我們 <em>所</em> 制定的規則；採用不同規則便會得到不同分數。

`score_labels` 會將正規化後的答案與標準標籤比較，並回傳答對數、總題數 (即分母)、無效答案數，以及一個 <strong>混淆表</strong>: 每個標準標籤佔一列，每個答案佔一欄，答對的答案會落在對角線上。它不會列印百分比，因為 20 題的百分比看起來比實際情況更精確。

*2026-12-11 範例執行：SDK 2.4.1，別名 `qwen2.5-0.5b` (使用內置提示執行指令碼，摘錄):*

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

閱讀方法：

* 模型答對了 **20 題中的 6 題** ；若總是猜同一個標籤，則會答對 20 題中的 4 題。多答對兩題 <strong>並非</strong> 分類器表現良好的證據；而且只有 20 題，一兩個答案就足以改變結果。
* 模型 <strong>從未</strong> 回答 `concept` 或 `other`。它回答了 `notebook` 8 次和 `ethics` 7 次，因此 20 個答案中有 15 個只用了這兩個詞。
* 20 個答案中有 3 個是 <strong>無效答案</strong>: `activation`, `convolutions` ，而且 `language` 都是從問題複製來的詞語，並非標籤。
* 答案很短 (20 個答案總共用了 37 個 completion tokens)，但每次呼叫都會重新傳送指示和問題。這就是 2636 個 prompt tokens 的來源。
* 這些用時是在繁忙、共用的電腦上量度的。同一組 20 個問題在這次指令碼執行中用了 70.21 秒，在 Notebook 執行中則用了 84.74 秒；兩次也得到相同的 20 個原始答案。

### 坦誠記錄一次提示修改

第一次執行後，我們試著對提示作出 <strong>一項</strong> 修改：將最後一行 `Reply with the label only: one lowercase word and nothing else.`改成 `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` 以下是我們進行的所有執行：

| 執行方式 (指令碼或 Notebook) | 提示 | 答對 | 無效 | 20 次呼叫所用時間 |
|---|---|---|---|---|
| 指令碼 | 內置 | 20 題中 6 題 | 20 題中 3 題 | 70.21 秒 |
| Notebook | 內置 | 20 題中 6 題 | 20 題中 3 題 | 84.74 秒 |
| 指令碼 | 修改最後一行 | 20 題中 7 題 | 20 題中 4 題 | 47.83 秒 |

* 修改後的一行改變了 **20 個答案中的 15 個** (正規化後只有 5 個答案保持不變)，但分數只增加了一題 (由 20 題中 6 題升至 7 題) 而無效答案數則由 3 題升至 4 題。20 題中只多答對一題，這是雜訊，不是進步。
* 模型的盲點也改變了。使用內置提示時，它從未回答 `concept` 或 `other`。修改最後一行後，它從未回答 `setup` 或 `notebook`.
<em> 我們先閱讀模型在這同一組 20 題中的錯誤， </em>再* 修改提示，因此 20 題中答對 7 題 <strong>並非公平的估算</strong> ，不能反映修改後的提示在新問題上的表現。問題和提示也出自同一批作者。請把所有這些數字都視為課堂練習，而非基準測試。

## 親手檢視一個錯誤

分數無法顯示 <em>為甚麼</em> 答案錯誤，因此指令碼在標記工作結束時，會列出每一個未獲判為正確的問題 (以上執行中 20 題有 14 題)，並附上原始答案。你要親自閱讀其中一些。以下是逐步檢視的一個例子。

*2026-12-11 範例執行：SDK 2.4.1，別名 `qwen2.5-0.5b` (指令碼執行，摘錄：14 項中的 2 項):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**q17 的詳細檢視**

1. **閱讀問題.** 問題提到特定課程的 Notebook 和其中一個儲存格。提示指出， `notebook` 表示「有關執行特定課程 Notebook 的問題或疑問」，所以標準標籤符合提示的定義。
2. **閱讀提示中的其他定義.** `setup` 是「安裝或設定軟件、環境、核心、硬件或雲端工作區」。其中列出 <em>核心</em>, 而核心在載入圖片時不斷重新啟動，可能是記憶體問題，這屬於硬件範疇。提示同時指向兩個方向。
3. **作出判斷.** 這是一個 <strong>有商榷餘地的標準標籤</strong> ，而且標籤定義有所重疊。這不算明確的模型錯誤：另一位讀者也可以合理地選擇 `setup`.
4. **決定如何處理.** 保留原有的標準標籤。看過模型答案後才更改標籤，會以不恰當的方式提高分數。如果你想更改標籤或定義，請在 <em>執行</em> 之前進行，然後重新為全部 20 題評分。

**並非每個錯誤都像這個例子.** 閱讀 q03：「過度擬合與欠擬合有甚麼分別？」，模型給出的答案是 `ethics`。無論怎樣解讀這個問題， `ethics` 都不可能是正確答案，因此這是明確的模型錯誤。按類型整理錯誤，比單看分數更有用。如果 q17 的標準標籤是 `setup`，第一次執行的分數就會是 20 題中 7 題，而非 6 題：一個有商榷餘地的標籤就能讓分數相差整整一題，足以顯示 20 題所能提供的資訊有多有限。

## 讓模型呼叫工具

一個 <strong>工具</strong> (亦稱為 <em>函數呼叫</em>) 是一個普通的 Python 函數，模型可以要求你的程式執行它。模型本身不會執行任何操作：它會寫出工具名稱和一些引數，而 <strong>由你的程式決定</strong> 是否執行。這課使用的工具是 `lookup_lesson(topic)`。它刻意設計得精簡而安全：只會讀取寫在 `foundry_local_labeller.py`內的資料表，不會開啟檔案或使用網絡，只會回傳課程標題和路徑，否則則回傳 `error`.

整個往返過程分為四個步驟：

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**切勿信任來自模型的引數.** 這些引數以文字形式傳來，而文字可能是空白、過長、類型錯誤，甚至不是 JSON。 `run_tool_call` 會檢查工具名稱和引數 <em>在</em> 執行查找之前：必須只有一個鍵 `topic`，其值必須是 1 至 60 個字元的字串。這些呼叫是我們自行編造的 (並非模型輸出):

*2026-12-11 範例執行：SDK 2.4.1 (Notebook 執行；此區塊不涉及模型):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

現在來看模型參與的實際往返過程。我們 <em>強制</em> 第一步使用 `ToolChoice.REQUIRED`，確保示範每次都會顯示工具呼叫。

*2026-12-11 範例執行：SDK 2.4.1，別名 `qwen2.5-0.5b` (指令碼執行):*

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

* **往返過程成功.** 模型寫出了 `{"topic":"perceptron"}`，我們的程式檢查了它、執行查找，然後將結果傳回。由於我們強制執行第一步，這次執行無法告訴我們模型是否本來就會自行選擇使用工具。我們沒有測試這一點。
* **將最終文字與工具結果對照.** 第一句與標題相符 `Perceptron` 以及資料夾 `lessons/3-NeuralNetworks/03-Perceptron/` (模型省略了檔案名稱 `README.md`)。第二句 <strong>並非</strong> 來自工具；工具只回傳標題和路徑。這句是模型自行補上的，而且內容資訊不多。工具結果可以支持答案的一部分，但不一定支持全部內容。
* **`True` 最後一行的內容只是較弱的檢查.** 它只表示答案有提到課程資料夾或路徑，並不表示答案中的每項說法都得到支持。

## 練習

每項練習只會用到 Notebook、指令碼和此資料夾，毋須另外下載任何內容。

1. **親手檢視一個錯誤.** 從錯誤清單中選一個並非 *q17* 的問題。記下問題、標準標籤、原始答案和你的判斷： <em>模型錯誤</em>, <em>標準標籤有商榷餘地</em>, <em>評分器過於嚴格</em> 或 <em>提示不清晰</em>. 如果你選擇「標準標籤有商榷餘地」，請說明你會採用哪個標籤，以及原因。範本：

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **超越基準?** 將模型分數與「總是猜同一個標籤」的 20 題中 4 題比較。只有 20 題，這個差距足以說明問題嗎？你還需要找出甚麼？
3. **更改提示詞，然後公平地檢查.** 將系統提示詞複製到自己的文字檔，修改措辭，然後使用 `--system-prompt-file`執行指令碼。記下每次嘗試的措辭。如果你一邊查看這 20 條問題一邊調整措辭，新分數就不再是公平的估算。先寫下 5 至 10 條 <strong>新</strong> 條附有標準答案標籤的問題 <em>再</em> 執行指令碼，並連同分母一併報告兩個分數。
4. **教工具一個新詞.** 工具目前還不認識「neuron」這個詞，因此 `lookup_lesson("neuron")` 會傳回錯誤。在 `foundry_local_labeller.py`中，將 `"neuron"` 加入 Perceptron 項目的關鍵字，該項目位於 `LESSONS` 表格中，呼叫 `lookup_lesson("neuron")` 並確認它現在會傳回 Perceptron 教學。然後在此資料夾執行單元測試： `python -m unittest discover -s tests`。測試不需要 SDK 或模型。最後，將你的關鍵字改成 `"Neuron"` 並將首字母大寫，然後再次執行測試。哪項測試會失敗？查找為甚麼也會失敗？ (提示：查找時會先將主題轉成小寫，再進行比較。)

## 負責任地使用

* **有五億個參數的模型並不是好的分類器.** 上面的分數正好證明了這一點。這個分數也只來自 20 條虛構問題，而問題由撰寫提示詞的同一批作者編寫，因此應將它視為課堂練習，而非基準測試。切勿使用這類模型來判斷任何有關真實人士的事情，包括真實學習者的訊息。
* **即使呼叫工具後，也要核實模型的說法.** 「讓模型呼叫工具」中的最終文字包含一項工具從未傳回的說法。重述答案前，先將答案與工具結果比較。
* **使用虛構或已徵得同意的資料.** 除非你有權這樣做，並且知道文字會傳送到哪裏，否則不要將真實學習者的訊息、個人資料或任何機密內容貼到模型中。在本機執行可讓 <em>模型</em> 留在你的電腦上。教學指示 SDK 不傳送非必要的遙測資料，但我們沒有檢查網絡流量，因此無法保證沒有任何資料離開你的電腦。下載模型則會使用網絡。
* **為工具設置安全護欄.** 驗證模型傳送的內容，只公開必要功能；除非有人批准，否則讓工具保持唯讀，並記錄執行過的操作。 `lookup_lesson` 只會讀取固定表格，不會做其他事。
* **檢查授權條款.** 教學只接受中繼資料標示為 `apache-2.0` 或 `mit`的模型。中繼資料只是發佈者的說法，因此在以任何模型為基礎進行開發前，請先閱讀其授權條款。
* **說明你測量了甚麼.** 報告分數時，務必同時列出分母、模型、SDK 版本和提示詞，並說明是否在看到錯誤後修改過提示詞。

## 疑難排解

以下情況在嘗試新事物時都很常見，並不代表你做錯了甚麼。

| 你看到的情況 | 原因 | 處理方法 |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` 或者 pip 顯示 `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | 你的 Python 版本比 SDK 支援的範圍更新 | 使用 Python 3.11 至 3.14 建立新的虛擬環境，然後重新安裝 |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | 執行程式碼的環境中缺少 SDK。在筆記本中，這是核心的環境，而不是終端機的環境 | 在該環境安裝所需套件，然後重新啟動核心 |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | 別名拼寫錯誤，或你的目錄中沒有列出該別名 | 執行 `--list` 並從中複製一個別名。沒有下載任何模型 |
| `This model is not downloaded yet ... Nothing has been downloaded.` | 這是同意步驟，不是錯誤 | 同意 `--consent-download`，或查看下一列 |
| `cached: False` 或 `downloaded=no`，但你已經下載了模型 | SDK 查找的資料夾與模型所在的資料夾不同 | 加入 `--cache-dir <folder with your downloaded models>` (在筆記本中設定 `CACHE_DIR`) |
| 你在筆記本中更改了 `CACHE_DIR` 但沒有任何變化 | SDK 已在此核心中執行，並會保留第一次設定 | 重新啟動核心，然後從頭再次執行各個儲存格 |
| 首次啟動很慢，或整個執行過程需要數分鐘 | 在我們的測試中，啟動 SDK 花了 20 至 36 秒；電腦忙碌時會更慢 | 請稍候，並關閉不需要的程式。在我們的測試中，指令碼的記憶體使用量峰值約為 1.6 GB |
| 答案在句子中途停止，並顯示 `finish: length` | 令牌上限令答案中止 | 提高 `max_output_tokens`，或接受這種情況；標註步驟本來就會刻意這樣處理 |
| 你的分數與此處的示例不同 | 其他 SDK 版本、模型檔案、硬件或提示詞都可能得出不同答案 | 比較數字 <em>及其分母</em>, 並比較錯誤類型，而不是只看確切分數 |
| 自行升級 SDK 後，工具步驟回答：「抱歉，我無法協助處理此請求。」 | 我們在 SDK 2.5.0 的一項小型工具測試中看到這種情況 (請參閱「為甚麼選用這個特定 SDK 版本？」) | 切換回固定版本，或重新執行工具步驟和單元測試，再決定是否信任新版本 |
| 工具步驟停止，並出現提及 `multi-call assistant turn` (指令碼會顯示 `FAILED: FoundryLocalException: ...`) | 模型在同一個答案中要求呼叫兩次工具，但 `ask_with_tool` 只會傳回第一次呼叫的結果，而 SDK 要求每次呼叫都要有結果。我們在本教學的三次執行中都沒有遇到這種情況 (兩次指令碼執行和一次筆記本執行) | 略過此步驟，使用 `--skip-tool`，或更改 `ask_with_tool` 以回覆每次呼叫：每個呼叫 ID 都要有一個 `ToolResultItem` ，並全部放在同一個後續請求中 |

## 平台差異

根據 Microsoft 的文件，Foundry Local 支援 Windows、macOS (Apple 晶片) 以及 Linux。 **我們在一部 Windows 11 x64 手提電腦上執行本教學，模型使用 CPU 運行.** 這部手提電腦也有圖像處理器 (GPU) 和神經處理器 (NPU)，但我們沒有使用它們。我們沒有在 macOS 或 Linux 上執行，因此無法確定固定版本的 SDK 是否能在這些系統上安裝，也無法確定你的目錄中是否有相同的別名和 CPU 版本。執行 `--list` 以查看你的電腦可用的項目。如果找不到某個別名，指令碼會顯示清晰的訊息並停止，而且不會下載任何內容。

本教學刻意要求使用模型的 **CPU 版本** ，讓每位學習者都能進行同類型的執行。目錄也可能提供 GPU 和 NPU 版本。我們沒有測試這些版本；它們可能更快，或有不同表現。Windows 與 macOS 或 Linux 上建立及啟用虛擬環境的指令各有不同 (請參閱「安裝」)；此外，下載模型的預設資料夾因系統而異，因此如果指令碼找不到已下載的模型，請加入 `--cache-dir` 。

## 我們測試了甚麼，以及沒有測試甚麼

| 項目 | 方式 | 狀態 |
|---|---|---|
| 評分器、查找工具、參數檢查、答案正規化、同意決策 | 使用模擬模型執行 62 項單元測試，不需要 SDK 或模型： `python -W error -m unittest discover -s tests`，Python 3.13.14 | 已執行 |
| 在範圍內的其他版本上執行相同的 62 項單元測試 | 在沒有 SDK 的環境中，於 Windows 11 x64 上使用 Python 3.11.18、3.12.16、3.14.10 和 3.15.2 執行相同指令 (測試不需要 SDK) | 已執行 |
| 在 Python 3.14 上安裝 SDK | 在 Python 3.14.10 的全新虛擬環境中， `pip install -r requirements.txt` 已安裝 `foundry-local-sdk` 2.4.1 和 `onnxruntime` 1.31.0，而且兩者都成功匯入。在該環境中，62 項測試也全部通過。沒有載入模型 | 已執行 (冒煙測試) |
| 使用真實模型完成聊天、20 條問題的標註，以及工具往返呼叫 | 指令碼、Windows 11 x64、CPU、Python 3.13.14、SDK 2.4.1， `qwen2.5-0.5b` (執行兩次，其中一次修改了提示詞) | 已執行 |
| 筆記本 | 在模型已存於電腦的情況下，於全新核心中由上至下執行一次 | 已執行 |
| 同意分支 | 在 SDK 預設資料夾沒有模型的電腦上執行指令碼 | 已執行 |
| 略過訊息 | 不存在的別名 (Python 3.13.14) 和 Python 3.15.2 (在沒有 SDK 的情況下，執行 pip 試運行及指令碼) | 已執行 |
| 下載本身 | | <strong>未執行</strong> (模型已存於電腦) |
| 在 Python 3.11、3.12 和 3.14 上使用真實模型執行指令碼，並在 3.11 和 3.12 上安裝 SDK | | <strong>未執行</strong> |
| macOS、Linux、GPU 和 NPU 版本 | | <strong>未執行</strong> |
| 任何不是 `qwen2.5-0.5b`的模型；讓模型自行選擇工具 | | <strong>未執行</strong> |
| 在 SDK 2.4.1 和 2.5.0 上進行的小型工具測試，不屬於此資料夾 | 先呼叫一個天氣工具，再發出第二個請求以傳回結果：Windows 11 x64、CPU、Python 3.13.14、 `qwen2.5-0.5b` | 已執行 |
| 使用本教學本身的指令碼及 SDK 2.5.0 | | <strong>未執行</strong> (請參閱「為甚麼選用這個特定 SDK 版本？」) |

## 接下來可以做甚麼

如果你想改用託管模型，請參閱 [Microsoft Foundry 延伸教學](../X3-Foundry/README.md)。此方案需要 Azure 訂閱，而且可能產生費用；本教學並不依賴此方案。若想了解本機模型如何將句子轉換成向量，請嘗試 [嵌入向量延伸教學](../X4-Embeddings/README.md).

## 此資料夾中的檔案

| 檔案 | 內容 |
|---|---|
| `README.md` | 本教學 |
| `X2-FoundryLocal.ipynb` | 已儲存一次真實執行結果的筆記本 |
| `foundry_local_labeller.py` | 輔助程式碼和命令列指令碼：評分器、查找工具和 Foundry Local 配接器 |
| `support_questions.json` | 附有標準答案標籤的 20 條虛構問題 |
| `requirements.txt` | 固定版本的 SDK |
| `tests/test_scorer.py` | 離線單元測試 |

## 參考資料

* [甚麼是 Foundry Local？](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [開始使用 Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Foundry Local SDK 參考資料](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Foundry Local CLI 參考資料](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (命令列工具仍處於預覽階段)
* [GitHub 上的 Foundry Local](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->