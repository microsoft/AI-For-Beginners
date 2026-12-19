# 在自己的電腦上使用 Foundry Local 執行小型語言模型

歡迎! 這個選修單元會示範如何執行 <strong>語言模型</strong> (一個讀取文字並輸出文字的程式) 完全 <strong>在自己的電腦上</strong>. 必修部分不需要帳戶、金鑰或付費，而且只有在你同意後才會下載模型。

你會讓模型完成兩項小任務。首先，它會把 20 條虛構的課程支援問題分成五個標籤，而你會 <strong>評分</strong> 再用簡單的 Python 規則評估它的答案。其次，它會透過詢問一個小型唯讀查詢函式來回答問題 (一個 <strong>工具</strong>) 用來查出哪一課涵蓋某個主題。非常小型的模型會犯不少錯，而這正是本課的重點：你會量度錯誤、親自查看其中一些，並判斷自己可以在多大程度上信任模型。

其他課程都不依賴本課，所以你可以先跳過，想回來時再看。

## 你將學到甚麼

* 甚麼是 Foundry Local，以及如何使用它的 Python SDK 執行模型
<em> 如何查看模型的資料 (大小、授權、裝置) </em>之前* 同意下載之前
* 如何傳送一則聊天訊息，並讀取答案、token 數目和所需時間
<em> 如何為 20 條已標記的問題評分，以及為甚麼分數需要有其 </em>分母* (「20 題中答對 6 題」，而不只是百分比)
* 如何親自檢視一個錯誤答案，並判斷它是模型錯誤、值得商榷的標籤，還是評分器出了問題
* 模型如何安全地呼叫工具：檢查引數、執行唯讀函式，再把結果傳回

## 甚麼是 Foundry Local？

**Foundry Local** 是 Microsoft 提供的執行環境，可在自己的裝置上執行 AI 模型。它提供 Python **SDK** (軟件開發套件：讓你的程式碼使用它的套件)、一個收錄適用於一般電腦的模型目錄，以及自動使用你的硬件；如有需要，則改用 CPU。每個模型都可能有多個 <em>版本</em>. 模型版本是指為某種硬件建置的模型：處理器 (CPU)顯示卡 (GPU) 或神經網絡處理器 (NPU)。本課一律使用 CPU 版本，讓每位學員都以相同方式執行。

使用 SDK 時，模型會在 **你自己的 Python 程式內**, 執行，因此你無須另外啟動伺服器。Foundry Local 亦提供命令列工具 (仍在預覽階段) 以及可選的本機網絡伺服器。本課兩者都不會使用。

私隱方面如何？Microsoft 的文件指出，提示和答案會在裝置上處理；Foundry Local 仍可能使用網絡下載模型及元件，並用於可選的診斷功能。它不需要 Azure 訂閱。在本機執行可讓文字留在你的電腦上，但不代表模型一定正確或安全，所以在將模型用於任何真實用途之前，請先閱讀「負責任使用」一節。

本課會用到幾個詞語：

| 詞語 | 此處的意思 |
|---|---|
| 模型 | 將你的文字轉換成答案的大型數字檔案 |
| 別名 | 模型目錄中的簡稱，例如 `qwen2.5-0.5b` (這個 `0.5b` 表示約有五億個可調整的數字，與託管聊天服務背後的模型相比，規模非常小) |
| token | 一小段文字，大約是一個短詞或詞語的一部分 |
| 標準標籤 | 我們認定正確的答案 <em>在</em> 任何模型看到問題之前 |
| 分母 | 分數的總分基數：「20 題中答對 6 題」的分母是 20 |
| 工具 | 模型可以 <em>要求</em> 你的程式碼執行的一般函式 |

## 開始之前

| 所需項目 | 詳情 |
|---|---|
| Python | 3.11 至 3.14，這是固定版本的 SDK 所宣告支援的範圍。我們在 Python 3.13.14 上使用實際模型執行本課，並在此範圍內的每個版本上執行單元測試 (參閱 [我們測試了甚麼，以及沒有測試甚麼](#what-we-tested-and-what-we-did-not)) |
| 磁碟空間 | Python 套件約需 300 MB，此外，模型需 822 MB；只有在你同意下載後才會下載 |
| 記憶體 | 在我們的測試中，指令碼的記憶體用量峰值約為 1.6 GB |
| 所需時間 | 預留幾分鐘。在我們的測試中，SDK 啟動需時 20 至 36 秒，整個課程則需時 97 秒 (我們最快的指令碼執行) 至 213 秒 (Notebook 執行) 在繁忙的電腦上 |
| 帳戶、金鑰或付款 | 都不需要 |
| 測試環境 | Windows 11 x64 手提電腦，模型使用 CPU 執行 (參閱「平台差異」) |

如果你尚未為課程設定 Python，請先參閱 [如何執行程式碼](../../0-course-setup/how-to-run.md).

## 安裝

在此資料夾開啟終端機 (`lessons/X-Extras/X2-FoundryLocal`) 並建立 <strong>虛擬環境</strong>. 這是一個存放套件的獨立資料夾，不會影響你其他的 Python 環境。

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

`python --version` 必須顯示 3.11 至 3.14 之間的版本。如果你改用課程的 conda 環境，請先在該環境執行 `python --version` 因為此 SDK 不會安裝在較舊或較新的版本上。 `pip install -r requirements.txt` 接着會安裝 SDK 及其所需項目，這是唯一需要的安裝步驟。你無須安裝 Foundry Local 命令列工具。

指令碼不需要安裝其他項目。若要執行 **Notebook** 如要在新建的虛擬環境中執行，該環境還需要 Notebook 核心：請執行 `pip install ipykernel` 即可 (我們執行 Notebook 時使用了 `ipykernel` 7.4.0)，或者使用已包含該核心的課程 conda 環境。

### 為甚麼 SDK 要用這個特定版本？

`requirements.txt` 只包含一行： `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** 刻意固定使用一個版本。我們選用的是通過檢查的最新版本，而不是現有的最新版本：在 2026-12-11，我們所用的套件索引上最新版本是 2.5.0。在一項不屬於本資料夾內容的小型工具測試中 (先呼叫一個天氣工具，再發出第二個請求，把工具結果傳回)，2.4.1 在答案中使用了結果，但 2.5.0 發出相同的工具呼叫後，卻回答「抱歉，我不能協助處理這項請求。」我們在 2026-12-11 測試了 2.4.1 和 2.5.0。較早前對 2.2.1、2.3.0、2.3.1 和 2.4.0 的檢查亦得出正確答案，但我們沒有重測。一般聊天功能在 2.5.0 上正常。測試只用了非常小型的模型，因此我們無法判斷較大型的模型是否也受影響，而且我們沒有在 2.5.0 上執行本課的指令碼。我們固定使用 2.4.1。日後若想使用較新的 SDK，請先重新執行單元測試和工具步驟，再決定是否信任它。
* **`; python_version < "3.15"`** 是一個 <em>標記</em>. 它會指示 pip 只在 Python 低於 3.15 時使用這一行，因為 SDK 自己的中繼資料指出它支援 Python 3.11 至 3.14。在 Python 3.15 上，pip 會顯示 `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` 並且不會安裝任何東西；之後指令碼會停止並顯示清晰訊息 (參閱「疑難排解」).
* 套件名稱是 **`foundry-local-sdk`**. 名為 `foundry-local` (而沒有 `-sdk`) 的套件並不是這個 SDK，所以不要安裝它。

### 檢查安裝 (不會下載任何模型)

```powershell
python foundry_local_labeller.py --list
```

這會啟動 Foundry Local，列出本課可用的模型，而且不會下載模型。在我們的測試中，首次啟動需時 20 至 36 秒。清單刻意限制了範圍：模型的授權必須標示為 `apache-2.0` 或 `mit`，必須有 CPU 版本，而且必須是用於聊天或編碼的文字模型。

*執行範例：2026-12-11，Windows 11 x64 手提電腦、Python 3.13.14、SDK 2.4.1 (摘錄： `--list` 指令的實際輸出中的三行，省略其餘列):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

每一列都會顯示別名、下載大小、SDK 是否在它搜尋的資料夾中找到模型 (`downloaded`)，以及目錄是否表示模型支援工具呼叫。最後一項只是發佈者的說法，並非證明，因此本課會在「讓模型呼叫工具」一節中，以實際的完整往返測試。我們只測試了 `qwen2.5-0.5b`。保留其他列，讓你了解自己的模型目錄提供甚麼選項。

此處 `downloaded=no` 即使模型已在該電腦上，仍然會顯示，因為我們沒有告訴指令碼模型所在的位置。「下載前先查看」和「疑難排解」會解釋原因。

## 下載前先查看

模型是大型檔案，因此課程絕不應在你不知情的情況下下載模型。本課絕不會這樣做。模型尚未下載時，指令碼會先顯示資料，然後停止；只有在你加入 `--consent-download` (在 Notebook 中，如果你把 `I_CONSENT_TO_DOWNLOAD` 改為 `True`).

| 情況 | 會發生甚麼事 |
|---|---|
| 模型已在你的電腦上 | 無須下載，課程會繼續 |
| 模型尚未下載，而且你沒有同意 | 指令碼會顯示資料、說明沒有下載任何東西，然後以結束代碼 2 停止 |
| 模型尚未下載，而且你已加入 `--consent-download` | 指令碼會下載模型，每達 10% 就顯示一行訊息，然後繼續 |

資料包括別名、確切版本、裝置、下載大小、授權，以及檔案將會儲存的資料夾。以下是 SDK 預設模型資料夾為空時，我們在一部電腦上看到的內容：

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*執行範例：2026-12-11，Windows 11 x64 手提電腦、Python 3.13.14、SDK 2.4.1、別名 qwen2.5-0.5b (實際輸出，結束代碼 2，沒有下載任何東西):*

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

同意前請先閱讀這些資料。確認你有足夠的磁碟空間，並且接受使用相關網絡連線；同時閱讀模型的授權。清單所列的授權是發佈者的說法，因此在以模型建立任何內容之前，請先閱讀真正的授權。若要同意：

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

我們沒有實際執行下載，因為模型已在我們使用的電腦上，所以沒有實際下載輸出可供展示。單元測試會使用一個虛構模型來測試決策邏輯。

如果你已使用 Foundry Local 命令列工具下載模型，SDK 搜尋的資料夾可能與該工具使用的資料夾不同。我們的電腦就是如此：SDK 顯示 `cached: False` 直到我們加入 `--cache-dir <folder with your downloaded models>`為止。命令列工具的 `foundry cache location` 會顯示其資料夾。

## ✍️ 範例： [使用 Foundry Local 為問題標記並呼叫工具](X2-FoundryLocal.ipynb)

開啟 [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) Notebook，逐個儲存格執行。選擇核心 (Python 環境) 你執行 `pip install -r requirements.txt`時所用的環境。Notebook 會逐步解釋每個步驟，並附有一次實際執行的輸出，讓你比較結果。除非你更改 `I_CONSENT_TO_DOWNLOAD`.

想用終端機嗎？在此資料夾中以指令碼方式執行相同課程：

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| 選項 | 作用 |
|---|---|
| `--alias` | 要使用的模型別名。此項為必填，而且沒有預設值。 `qwen2.5-0.5b` 是我們 <em>測試過的</em>, 並非推薦項目 |
| `--list` | 列出本課可用的模型，然後停止 |
| `--cache-dir` | 存放已下載模型的資料夾。若省略此項，則使用 SDK 的預設資料夾 |
| `--consent-download` | 如果模型尚未下載，便同意下載 |
| `--system-prompt-file` | 使用文字檔中的自訂系統提示，而非內置提示 |
| `--limit N` | 只使用首 N 條問題。因此評分時會以 N 作為分母 |
| `--skip-tool` | 略過工具往返 |
| `--results-json` | 將原始答案、用時及分數寫入 JSON 檔案 |
| `--questions` | 使用另一個已標籤的問題檔案 |

指令碼完成時會以 0 結束，出錯時以 1 結束，略過時則以 2 結束 (例如目錄中沒有的別名，或尚未下載模型而又未給予同意).

`qwen2.5-0.5b` 是較舊系列中的一個非常小型模型。較新的小型模型或許表現更好，但我們沒有測試其他模型，而且每個新模型都需要另行決定是否下載，並進行自己的檢查。

以下輸出來自我們執行指令碼及筆記簿的結果。全部都是真實輸出，只有標示為「節錄」的區塊曾作編輯。

> **2026-12-11 執行範例，Windows 11 x64 手提電腦 (Intel Core Ultra 9 285H、63 GB 記憶體；模型在 CPU 上執行；當時與其他程式共用電腦，而且電腦正忙碌)，Python 3.13.14， `foundry-local-sdk` 2.4.1，別名 `qwen2.5-0.5b`.** 模型已在這部電腦上，我們把 `--cache-dir` 指向它。你的用時會有所不同。

## 一次 Chat Completion

一個 <strong>聊天完成</strong> 就是一條問題和一個答案。指令碼會將模型載入記憶體 (筆記簿執行用時 9.2 秒) 並要求它用一句話解釋感知器，同時將答案限制在 80 個 tokens，避免速度較慢的電腦要等候一篇長篇文章。

*2026-12-11 執行範例，SDK 2.4.1，別名 `qwen2.5-0.5b` (執行指令碼，節錄):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

留意以下幾點：

* 答案在句子中途停止。 `finish: length` 表示是我們的 80-token 限制令答案結束，而不是模型自行完成。 `finish: stop` 則表示模型自行完成了答案。
<em> 我們要求它寫 </em>一句* 句子，結果卻有幾句。小型模型經常不理會長度指示。
* 流暢不代表正確。「二元分類」指兩個類別，但答案卻說「兩個或以上的群組」。流暢的文字可以掩蓋錯誤，因此本課的其餘部分會為答案評分，而不是只相信答案讀起來如何。
<em> 溫度為 0，表示模型每次都會選取最有可能的下一個 token，因此同一條問題理應得出相同答案。這令結果 </em>可重複*. 但不代表結果正確。

## 為問題加上標籤並為答案評分

`support_questions.json` 包含 20 條 <strong>虛構的</strong> 學習者可能會向這個課程提出的問題，並不涉及任何真實學習者資料。每條問題都有一個標準標籤。共有五個標籤 (`setup`, `notebook`, `concept`, `ethics` 以及 `other`) 每個標籤各有四條問題。若程式每次都猜 <em>同一個</em> 標籤，20 條中會答對 4 條；隨機猜測的平均結果也是如此 (五分之一)。模型必須超越這個數字，才能顯示它確實有用。

這個 <strong>系統提示</strong> 是模型在每條問題之前讀取的指示。內置提示如下：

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

每條問題都會以 `Question: <the question>` 接著 `Label:`的形式傳給模型，而且每次都會開啟新的聊天工作階段，因此模型不會在某條問題中看到另一條問題。每個答案最多 16 個 tokens。

模型不一定會以一個簡潔的詞作答，因此評分器採用嚴格而簡單的規則。 `normalise_answer` 會移除答案兩端的空格、將答案轉為小寫，並保留它的 <strong>第一段連續字母</strong>. 因此 `Setup.` 和 `**Setup**` 會變成 `setup`，而 `I think this is about ethics` 會變成 `i`，但這不是標籤。空白答案或不屬於五個標籤之一的答案，都會計作 <strong>無效</strong>. 這類答案是錯的，而且仍會計入 20 條答案的總數。你或許不同意這條規則；這只是 <em>我們</em> 訂下的規則，採用不同規則就會得出不同分數。

`score_labels` 會將正規化後的答案與標準標籤比較，並回傳答對數、總數 (即分母)、無效答案數，以及一個 <strong>混淆表</strong>: 每個標準標籤佔一行，每個答案佔一欄，因此答對的答案會落在對角線上。它不會列印百分比，因為以 20 條問題計算出的百分比看起來會比實際更精確。

*2026-12-11 執行範例，SDK 2.4.1，別名 `qwen2.5-0.5b` (使用內置提示執行指令碼，節錄):*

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

解讀方法：

* 模型答對了 **20 條中的 6 條** 若每次都猜同一個標籤，則會答對 20 條中的 4 條。多答對兩條 <strong>並非</strong> 分類器表現良好的證據；而且只有 20 條問題，一兩個答案就足以改變結果。
* 模型 <strong>從未</strong> 回答 `concept` 或 `other`。它回答了 `notebook` 8 次，並回答 `ethics` 7 次，因此 20 個答案中有 15 個只用了這兩個詞。
* 20 個答案中有 3 個是 <strong>無效答案</strong>: `activation`, `convolutions` 而 `language` 則是從問題中照抄的詞語，不是標籤。
* 答案都很短 (20 個答案合共用了 37 個 completion tokens)，但每次呼叫都會重新傳送指示和問題。這就是 2636 個 prompt tokens 的來源。
* 用時是在一部繁忙且共用的電腦上量度。這 20 條問題在本次指令碼執行中用了 70.21 秒，在筆記簿執行中則用了 84.74 秒；兩次執行得出的 20 個原始答案亦相同。

### 如實記錄一次提示修改

第一次執行後，我們嘗試對提示作出 <strong>一項</strong> 修改：將最後一行 `Reply with the label only: one lowercase word and nothing else.`改為 `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` 以下是我們進行的所有執行：

| 執行方式 (指令碼或筆記簿) | 提示 | 答對 | 無效 | 20 次呼叫所用時間 |
|---|---|---|---|---|
| 指令碼 | 內置 | 20 條中的 6 條 | 20 條中的 3 條 | 70.21 秒 |
| 筆記簿 | 內置 | 20 條中的 6 條 | 20 條中的 3 條 | 84.74 秒 |
| 指令碼 | 修改最後一行 | 20 條中的 7 條 | 20 條中的 4 條 | 47.83 秒 |

* 修改後的一行令 **20 個答案中的 15 個** (正規化後只有 5 個答案維持不變)，但分數只升了一條問題 (由 20 條中的 6 條升至 7 條) 而無效答案數則由 3 條升至 4 條。20 條中只多答對一條的變化是雜訊，不是進步。
* 模型的盲點轉移了。使用內置提示時，它從未回答 `concept` 或 `other`。修改最後一行後，它從未回答 `setup` 或 `notebook`.
<em> 我們是在 </em>看過* 模型在同一批 20 條問題上的錯誤後才修改提示，因此 20 條中答對 7 條 <strong>並非公平的估算</strong> 無法反映修改後的提示在新問題上的表現。問題和提示的作者亦相同。請把所有這些數字視為課堂練習，而不是基準測試。

## 逐一檢視一個錯誤

分數掩蓋了答案錯誤的 <em>原因</em> ，因此指令碼會以一份清單結束標籤工作，列出所有未獲判為答對的問題 (以上的執行中有 20 條中的 14 條)，並附上原始答案。你要自行閱讀其中一些答案。以下是逐步檢視其中一條的例子。

*2026-12-11 執行範例，SDK 2.4.1，別名 `qwen2.5-0.5b` (執行指令碼的節錄：14 項中的 2 項):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**q17 詳細檢視**

1. **閱讀問題.** 問題提到一個特定課程筆記簿，以及其中一個儲存格。提示指出 `notebook` 代表「有關執行某個特定課程筆記簿的問題或疑問」，因此標準標籤符合提示的定義。
2. **閱讀提示中的其他定義.** `setup` 是「安裝或設定軟件、環境、核心、硬件或雲端工作區」。其中列出 <em>核心</em>, 而載入圖片時不斷重新啟動的核心可能是記憶體問題，這屬於硬件範疇。提示指向兩個方向。
3. **作出判斷.** 這是一個 <strong>有爭議的標準標籤</strong> ，而且標籤定義有所重疊。這並非明確的模型錯誤：另一位讀者也可能合理地選擇 `setup`.
4. **決定如何處理.** 保留原有標準標籤。看過模型答案後才更改標籤，會以錯誤的理由提高分數。如果你想修改標籤或定義，請在 <em>之前</em> 先作修改，然後重新為全部 20 條問題評分。

**並非所有錯誤都像這一條.** 閱讀 q03：「過度擬合和欠擬合有甚麼分別？」，它被標記為 `ethics`。無論怎樣解讀這條問題，都不可能令 `ethics` 成為正確答案，因此這是明確的模型錯誤。按類別整理錯誤，比單看分數能讓你了解更多。假如 q17 的標準標籤是 `setup`，第一次執行的分數便會是 20 條中的 7 條，而非 6 條：一個有爭議的標籤就能令分數相差整整一條問題，這顯示 20 條問題能提供的資訊有多有限。

## 讓模型呼叫工具

工具 **（** (亦稱為 <em>函式呼叫</em>) ）是普通的 Python 函式，模型可以要求你的程式執行它。模型不會自行執行任何操作：它會寫出工具名稱和一些參數，而 <strong>是否執行則由你的程式</strong> 決定。本課的工具是 `lookup_lesson(topic)`。它刻意設計得簡單而安全：只會讀取寫在 `foundry_local_labeller.py`內的表格，不會開啟檔案、不會使用網絡，並會回傳課程標題和路徑，或 `error`.

整個往返流程分為四個步驟：

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**絕不要信任來自模型的參數.** 這些參數以文字形式傳入，而文字可以是空白、過長、類型錯誤，甚至不是 JSON。 `run_tool_call` 會先檢查工具名稱和參數 <em>才</em> 執行查找：只能有一個鍵 `topic`，內容必須是長度介乎 1 至 60 個字元的字串。這些呼叫是由我們虛構的 (並非模型輸出):

*2026-12-11 執行範例，SDK 2.4.1 (執行筆記簿；此區塊不涉及模型):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

現在來看模型參與的實際往返流程。我們會 <em>強制</em> 第一步呼叫工具，使用 `ToolChoice.REQUIRED`，令示範每次都會顯示工具呼叫。

*2026-12-11 執行範例，SDK 2.4.1，別名 `qwen2.5-0.5b` (執行指令碼):*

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

留意以下幾點：

* **往返流程成功.** 模型寫出了 `{"topic":"perceptron"}`，我們的程式檢查後執行查找，並把結果傳回。由於我們強制執行第一步，這次結果無法告訴我們模型是否會自行選擇使用工具；我們沒有測試這一點。
* **將最後的文字與工具結果互相比較.** 第一句與標題相符 `Perceptron` 以及資料夾 `lessons/3-NeuralNetworks/03-Perceptron/` (模型省略了檔案名稱 `README.md`)。第二句 <strong>並非</strong> 來自工具，因為工具只回傳標題和路徑。這句是模型自行添加的，而且內容資訊不多。工具結果可以支持答案的部分內容，但不一定支持全部內容。
* **`True` 最後一行的檢查作用有限.** 它只表示答案提到了課程資料夾或路徑，並不表示答案中的每項說法都有根據支持。

## 練習

每項練習只會用到筆記簿、指令碼和這個資料夾，無須再下載任何內容。

1. **手動檢視一個錯誤.** 從錯誤清單中選一條問題，該問題 <em>不是</em> q17。記下問題、標準標籤、原始答案和你的判斷： <em>模型錯誤</em>, <em>有爭議的標準標籤</em>, <em>評分器過於嚴格</em> 或 <em>提示不清晰</em>. 如果你選擇「有爭議的標準標籤」，請說明你會採用哪個標籤，以及原因。範本：

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **超越基準?** 將模型分數與「每次都猜同一個標籤」的 20 條中答對 4 條相比。只有 20 條問題，這個差異是否足以說明問題？你還需要找出甚麼？
3. **更改提示詞，然後公平地檢查.** 將系統提示詞複製到自己的文字檔，修改措辭，然後執行指令碼並使用 `--system-prompt-file`。記下你嘗試過的每種措辭。如果你一邊查看這 20 條問題一邊調整措辭，新分數就不再是公平的估算。先寫 5 至 10 條 <strong>新</strong> 條有標準答案的問題 <em>再</em> 執行測試，並連同分母一併報告兩個分數。
4. **教工具認識新詞.** 工具目前未認識「neuron」這個詞，所以 `lookup_lesson("neuron")` 會傳回錯誤。在 `foundry_local_labeller.py`中，將 `"neuron"` 加入到 `LESSONS` 表格中 Perceptron 項目的關鍵字，呼叫 `lookup_lesson("neuron")` 並檢查它現在是否傳回 Perceptron 課堂。然後在此資料夾執行單元測試： `python -m unittest discover -s tests`。測試無需 SDK 或模型。最後，將你的關鍵字改成 `"Neuron"` 首字母大寫，然後再次執行測試。哪項測試會失敗？為甚麼查找也會失敗？ (提示：查找功能會先將主題轉成小寫，然後才進行比較。)

## 負責任地使用

* **擁有五億個參數的模型並不是好分類器.** 上面的分數正好說明了這一點。此外，這個分數是以 20 條虛構問題為基礎，而問題又由編寫提示詞的同一批作者撰寫，因此應把它視為課堂練習，而不是基準測試。切勿使用這類模型來判斷任何真實人物的事情，包括真實學員的訊息。
* **即使呼叫了工具，也要檢查模型的回答.** 「讓模型呼叫工具」中的最終文字包含一項工具從未傳回的說法。重述答案前，請先將答案與工具結果比較。
* **使用虛構或已獲同意使用的資料.** 除非你有權這樣做，而且清楚知道文字會傳送到哪裏，否則不要將真實學員的訊息、個人資料或任何機密內容貼到模型中。在本機執行可將 <em>模型</em> 留在你的電腦上。課堂會指示 SDK 不要傳送非必要的遙測資料，但我們沒有檢查網絡流量，因此無法保證沒有任何資料離開你的電腦。下載模型則會使用網絡。
* **為工具設置防護措施.** 驗證模型傳送的內容，只公開必要資訊；除非有人批准，否則只讓工具讀取資料，並記錄執行過的內容。 `lookup_lesson` 只會讀取固定表格，不會做其他事。
* **檢查授權條款.** 本課堂只接受中繼資料標示為 `apache-2.0` 或 `mit`的模型。中繼資料只是發佈者的聲稱，因此在以任何模型為基礎進行開發前，請先閱讀其授權條款。
* **說明你量度了甚麼.** 報告分數時，務必一併列明分母、模型、SDK 版本和提示詞，並說明你是否在看到錯誤後更改過提示詞。

## 疑難排解

以下情況在嘗試新事物時都屬正常，並不代表你做錯了甚麼。

| 你看到的情況 | 原因 | 處理方法 |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` 或 pip 顯示 `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | 你的 Python 版本比 SDK 支援的版本範圍新 | 使用 Python 3.11 建立新的虛擬環境，然後重新安裝 |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | 執行程式碼的環境中沒有安裝 SDK。在筆記本中，這指的是核心環境，而不是終端機的環境 | 在該環境中安裝所需套件，然後重新啟動核心 |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | 別名拼錯了，或你的型錄中沒有列出該別名 | 執行 `--list` 並從中複製一個別名。沒有下載任何模型 |
| `This model is not downloaded yet ... Nothing has been downloaded.` | 這是同意步驟，並非錯誤 | 同意 `--consent-download`，或閱讀下一列 |
| `cached: False` 或 `downloaded=no`，但你已經下載了模型 | SDK 搜尋的資料夾與模型所在的資料夾不同 | 加入 `--cache-dir <folder with your downloaded models>` (到筆記本中，設定 `CACHE_DIR`) |
| 你在筆記本中更改了 `CACHE_DIR` ，但沒有任何改變 | SDK 已在此核心中執行，並會沿用首次設定 | 重新啟動核心，然後從頭重新執行各個儲存格 |
| 首次啟動很慢，或整個執行過程需時數分鐘 | 我們的測試中，SDK 啟動需時 20 至 36 秒；電腦忙碌時會更慢 | 請稍等，並關閉不需要的程式。我們的測試中，指令碼最高使用約 1.6 GB 記憶體 |
| 答案在句子中途停止，並顯示 `finish: length` | 已達到 token 上限 | 提高 `max_output_tokens`，或接受這個答案；標註步驟本來就會這樣做 |
| 你的分數與這裏的示例不同 | 不同的 SDK 版本、模型檔案、硬件或提示詞會產生不同答案 | 比較數字 <em>及其分母</em>, 並比較錯誤類型，而非只看確切分數 |
| 自行升級 SDK 後，工具步驟回答「I'm sorry, but I can't assist with that request.」 | 我們在 SDK 2.5.0 的小型工具測試中看到這種情況 (請參閱「為甚麼使用這個特定 SDK 版本？」) | 退回固定版本，或重新執行工具步驟和單元測試，然後才信任新版本 |
| 工具步驟停止，並顯示提及 `multi-call assistant turn` (的錯誤，指令碼會輸出 `FAILED: FoundryLocalException: ...`) | 模型在同一個答案中要求呼叫兩個工具，但 `ask_with_tool` 只會傳回第一個呼叫的結果，而 SDK 要求每個呼叫都有結果。我們在本課堂的三次執行中都沒有遇到這種情況 (兩次指令碼執行和一次筆記本執行) | 略過此步驟並使用 `--skip-tool`，或更改 `ask_with_tool` 以回覆每個呼叫：每個呼叫 ID 都要有一個 `ToolResultItem` ，並在同一個後續要求中一併傳送 |

## 平台差異

Foundry Local 支援 Windows 和 macOS， (Apple silicon，) 以及 Linux；根據 Microsoft 的文件。 **我們在一部 Windows 11 x64 手提電腦上執行本課堂，模型使用 CPU 執行.** 該手提電腦亦配備圖像處理器 (（GPU）) 和神經處理器 (（NPU）)，但我們沒有使用它們。我們沒有在 macOS 或 Linux 上執行，因此無法確認固定版本的 SDK 能否在這些平台安裝，也無法確認你的型錄中是否有相同的別名和 CPU 變體。執行 `--list` 即可查看你的電腦提供哪些選項。如果找不到某個別名，指令碼會清楚顯示訊息並停止，不會下載任何內容。

本課堂刻意選用模型的 **CPU 變體** ，讓每位學員都能進行相同類型的執行。型錄亦可能提供 GPU 和 NPU 變體。我們沒有測試這些變體，它們可能速度較快或運作方式不同。在 Windows 與 macOS 或 Linux 上建立和啟用虛擬環境的指令也有所不同 (請參閱「安裝」)，而已下載模型的預設資料夾則視乎你的系統而定；如果指令碼找不到你已下載的模型，請加入 `--cache-dir` 。

## 我們測試了甚麼，以及沒有測試甚麼

| 項目 | 方式 | 狀態 |
|---|---|---|
| 評分器、查找工具、參數檢查、答案正規化、同意判斷 | 使用模擬模型進行 62 項單元測試，無需 SDK 或模型： `python -W error -m unittest discover -s tests`，Python 3.13.14 | 已執行 |
| 在範圍內其他版本上執行相同的 62 項單元測試 | 在 Windows 11 x64 上使用 Python 3.11.18、3.12.16、3.14.10 和 3.15.2 執行相同指令，環境中沒有 SDK (測試無需 SDK) | 已執行 |
| 在 Python 3.14 上安裝 SDK | 在 Python 3.14.10 的新虛擬環境中， `pip install -r requirements.txt` 已安裝 `foundry-local-sdk` 2.4.1 和 `onnxruntime` 1.31.0，而且兩者都能匯入。62 項測試在該環境中也全部通過。沒有載入模型 | 已執行 (基本) |
| 使用真實模型進行聊天完成、20 條問題標註和工具往返測試 | 指令碼、Windows 11 x64、CPU、Python 3.13.14、SDK 2.4.1、 `qwen2.5-0.5b` (執行兩次，其中一次更改了提示詞) | 已執行 |
| 筆記本 | 在全新的核心中從頭到尾執行一次，並確保模型已在電腦上 | 已執行 |
| 同意分支 | 在 SDK 預設資料夾中沒有模型的電腦上執行指令碼 | 已執行 |
| 略過訊息 | 不存在的別名 (Python 3.13.14) 和 Python 3.15.2 (執行 pip 試運行和指令碼，沒有 SDK) | 已執行 |
| 下載本身 | | <strong>未執行</strong> (模型已在電腦上) |
| 在 Python 3.11、3.12 和 3.14 上使用真實模型執行指令碼，並在 3.11 和 3.12 上安裝 SDK | | <strong>未執行</strong> |
| macOS、Linux、GPU 和 NPU 變體 | | <strong>未執行</strong> |
| 除 `qwen2.5-0.5b`以外的任何模型；讓模型自行選擇工具 | | <strong>未執行</strong> |
| 在 SDK 2.4.1 和 2.5.0 上進行的小型工具測試，不屬於此資料夾內容 | 一個天氣工具，然後再傳送結果的第二個要求：Windows 11 x64、CPU、Python 3.13.14、 `qwen2.5-0.5b` | 已執行 |
| 使用本課堂自己的指令碼測試 SDK 2.5.0 | | <strong>未執行</strong> (請參閱「為甚麼使用這個特定 SDK 版本？」) |

## 接下來可以做甚麼

如果你想試用託管模型，請參閱 [Microsoft Foundry 延伸內容](../X3-Foundry/README.md)。這種方式需要 Azure 訂閱，而且可能會產生費用；本課堂並不依賴它。如要了解本機模型如何將句子轉換成向量，請試試 [嵌入向量延伸內容](../X4-Embeddings/README.md).

## 此資料夾中的檔案

| 檔案 | 內容 |
|---|---|
| `README.md` | 本課堂 |
| `X2-FoundryLocal.ipynb` | 筆記本，內含一次真實執行的輸出 |
| `foundry_local_labeller.py` | 輔助程式碼和命令列指令碼：評分器、查找工具和 Foundry Local 配接器 |
| `support_questions.json` | 附有標準答案的 20 條虛構問題 |
| `requirements.txt` | 固定版本的 SDK |
| `tests/test_scorer.py` | 離線單元測試 |

## 參考資料

* [甚麼是 Foundry Local？](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [開始使用 Foundry Local](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Foundry Local SDK 參考](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Foundry Local CLI 參考](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (命令列工具目前處於預覽階段)
* [GitHub 上的 Foundry Local](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->