# 在雲端使用 Microsoft Foundry (選讀補充內容)

> **已於 2026-12-11 使用 Foundry 專案中的 GlobalStandard gpt-5.4-mini 部署進行即時驗證**, 且僅使用原生部署。 **未經即時驗證:** 專案連線、其他模型、僅具 Foundry User 角色的帳戶、HTTP 429 限制、格式錯誤的工具引數，以及 Windows 配合 Python 3.13 以外的任何系統 (請參閱 [我們測試了甚麼，沒有測試甚麼](#what-we-tested-and-what-we-did-not)).
>
> **此補充內容需要 Azure 訂閱，而且可能產生費用** (請參閱 [費用](#cost))。如果你沒有訂閱，可以先從 [Foundry Local](../X2-FoundryLocal/README.md)開始，它會在你自己的電腦上執行模型，無需帳戶。

歡迎! 本課程大部分內容都會在你自己的電腦上執行程式碼。這個選讀補充內容會展示當模型在你或導師擁有的 <strong>雲端</strong>, 內的 **Microsoft Foundry 專案** 中執行時，有甚麼不同。你會發出第一個請求，了解模型如何連接至專案、建立並呼叫小型 <strong>提示代理</strong>, 然後透過 **Microsoft Agent Framework**, 的兩種途徑，執行相同的 20 條標註問題，讓你使用一套固定評分準則比較兩種途徑。

其他課程都不依賴本課，因此你可以現在略過，日後再回來學習。

| 部分 | 檔案 | 要做的事 |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | 查明你的部署名稱背後使用哪個模型，然後傳送一個簡短的虛構提示 |
| 2 | [`02_model_connections.md`](02_model_connections.md) | 了解模型連接至專案的兩種方式，並列出專案擁有的項目 (唯讀) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | 建立一個有版本的提示代理，使用一次性的名稱、呼叫它，然後刪除它 |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | 透過兩種 Agent Framework 途徑，使用相同問題和評分準則執行並比較結果 |
| 5 (選讀) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | 使用及不使用小型純文字 <strong>代理技能</strong>, 執行相同問題，看看模型何時載入技能 |

## 你將學到甚麼

* 甚麼是 Foundry 專案、專案端點和模型部署
* 如何使用 Microsoft Entra ID 而非 API 金鑰登入，以及你需要哪個角色
* 如何使用 Azure AI Projects SDK 向 Responses API 傳送請求，以及如何確認部署名稱背後實際使用哪個模型
* 原生部署與連接至其他資源中模型的專案連線有何分別
* 如何建立、呼叫和刪除有版本的提示代理
* 使用相同任務和評分準則，了解應用程式擁有的代理與服務管理的代理有何不同
* 如何使用固定評分準則評分答案、列出分母，並手動檢視一個錯誤
* 甚麼是代理技能、技能如何逐步傳送至模型，以及如何在信任技能之前先行檢視 (選讀部分 5)
* 執行前了解第一個請求、代理執行和完整課程可能產生的費用

## 甚麼是 Microsoft Foundry？

**Microsoft Foundry** 是 Microsoft 用於建置 AI 應用程式和代理的雲端平台。你會在 <strong>專案</strong>. 中整理工作。專案會存放你的 <strong>模型部署</strong>, 、代理和連接至其他資源的連線，並有一個網頁地址，稱為 <strong>專案端點</strong>. 你的程式碼會使用 **Microsoft Entra ID**, 登入。這是保護 Azure 帳戶的登入服務，而服務會透過 <strong>角色</strong>.

決定你的帳戶可執行哪些操作。本補充內容會用到以下幾個詞：

| 詞語 | 此處的意思 |
|---|---|
| Foundry 專案 | Azure 訂閱中的工作區，用來存放部署、代理和連線 |
| 專案端點 | 專案的網頁地址，格式為 `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`。它並非秘密，但不要公開張貼 |
| 模型部署 | 專案可以呼叫的具名模型副本。建立者會選擇其名稱，因此部署名稱只是暱稱，不能證明它使用哪個模型 |
| Responses API | 指令碼用來傳送提示並取得答案的請求格式。在專案端點上，它與 OpenAI Responses API 相容 |
| Microsoft Entra ID | Microsoft 的登入服務。你只需登入一次， `az login`指令碼便會重用該登入狀態。整個過程不會用到 API 金鑰 |
| 角色 | Azure 中的一組權限。此補充內容所需的最低權限角色是 **Foundry User** (請參閱 [你需要的角色](#the-role-you-need-foundry-user)) |
| 權杖 | 一小段文字，大約相當於一個短詞或詞語的一部分。模型會讀取和產生權杖，而服務通常按權杖計費 |
| 提示代理 | 儲存在專案中並具有名稱和版本號碼的模型、指示和選用工具 |
| 工具 | 模型可能會要求 <em>你的程式碼</em> 執行的一般函式。此處的工具是唯讀查閱一個課程單元 |
| Microsoft Agent Framework | Microsoft 用來以 Python 和 .NET 建置代理的開放原始碼程式庫。本補充內容會使用其 Python 套件 |

Foundry 曾經更名。舊網頁和螢幕截圖可能會顯示 *Azure AI Foundry* 或 *Azure AI Studio*, 角色也曾更名。Foundry 入口網站有一個 **New Foundry** 切換開關。請確認已開啟，因為以下步驟會參照新的入口網站。

## Foundry Local 還是託管 Foundry 專案？

兩種途徑都會用到 *Foundry*, 一詞，但它們是兩回事。Foundry Local 會在你的電腦上執行模型；託管 Foundry 專案則會在雲端執行模型。

| | Foundry Local ([另一個補充內容](../X2-FoundryLocal/README.md)) | 託管 Foundry 專案 (本補充內容) |
|---|---|---|
| 模型執行位置 | 在你自己的電腦上 | 在雲端，即部署所在的 Azure 區域 |
| 所需項目 | 無需帳戶、金鑰或付款 | Azure 訂閱、Foundry 專案、模型部署和角色 |
| 費用 | 服務本身不收費，但會使用電腦的處理器和磁碟空間 | 通常按權杖計費，因此每次執行都會產生費用 |
| 登入 | 無需登入 | Microsoft Entra ID (`az login`) |
| 模型 | 你選擇並下載的模型 | 部署名稱背後的模型。名稱不能代表模型身分，因此指令碼 01 會讀取其實際資訊 |
| 文字會傳送到哪裏 | 提示和答案都在你的電腦上處理 | 提示會傳送至服務。只可使用虛構或已取得同意的資料 |
| 由誰確保模型可用 | 你，模型以檔案形式存放在磁碟上 | 服務和部署擁有者。模型會按已公布的時間表停用 |
| 可能遇到的問題 | 下載檔案很大、電腦速度緩慢 | 登入或角色問題、配額限制 (HTTP 429)、部署不存在或已停用、收到意料之外的帳單 |
| 適用情況 | 無需帳戶即可學習 | 共用的課堂專案、由服務代為儲存的代理，以及練習真實專案所需的習慣 |

如果你剛接觸以上內容，請先完成 [Foundry Local 補充內容](../X2-FoundryLocal/README.md) 。這是第一步：無需訂閱，而且會教你本補充內容沿用的評分概念。

你亦可以透過包含模型的 Azure 資源地址直接呼叫託管模型，而無需使用專案。這種途徑沒有代理、評估或 Foundry 平台工具，因此本補充內容不會採用，我們亦沒有測試過。

## 各自負責甚麼？

指令碼 01 是最簡單的情況：你的程式碼會直接向專案中的部署傳送提示，除了回應之外，不會儲存任何內容 (請參閱 [費用](#cost))。指令碼 03 和 04 會加入 <em>代理</em>, 一詞，而 <em>代理</em> 可以有兩種不同意思。執行指令碼 04 之前，請先閱讀此表：

| | 途徑 1：應用程式擁有 (`Agent` + `FoundryChatClient`) | 途徑 2：服務管理 (`FoundryAgent`) |
|---|---|---|
| 內容 | 一個 `Agent` 在你的 Python 程序中執行並呼叫部署的物件 | 一個用戶端，用來操作儲存在專案中並指定名稱和版本號碼的代理 |
| 由誰擁有指示和評分準則 | 你的指令碼 | 已儲存的代理版本 (指令碼 04 會使用相同文字建立一次性版本) |
| 由誰宣告工具 | 你的指令碼 | 已儲存的代理版本 |
| 由誰執行函式 | 你的指令碼 | 你的指令碼。服務不會執行 `lookup_lesson`；它會要求你的程式碼執行 |
| 模型 | 在 `FOUNDRY_MODEL_DEPLOYMENT` | 模型 (或連線) 中指定，並儲存在代理版本內。Agent Framework 不會為此途徑設定模型 |
| 專案中會儲存甚麼 | 回應，預設保留 30 日 | 代理及其版本，以及回應 |
| 你必須清理甚麼 | 你手動建立的項目均無需清理 | 一次性代理。指令碼會在 `finally` 區塊中將其刪除 |
| 你需要支付甚麼費用 | 模型權杖 | 模型權杖 (代理執行會按模型呼叫和任何工具收費；本補充內容不使用服務端工具) |

* <strong>每條問題都會重新開始</strong> 兩種途徑皆如此。在同一條問題中，工具呼叫後的後續請求會透過前一個回應的 ID 參照該回應：兩種途徑都會為該後續請求傳送 `previous_response_id` 。我們的即時執行已確認，真實服務會接受指令碼 03 和指令碼 04 兩種途徑中的這類後續請求。
* 在你的 Python 程序中的 `Agent` 並不等同於 **由 Foundry 託管的代理。部署託管代理，以及建置由多個代理組成的系統，均不在本補充內容的範圍內。** 代理
* 這些指令碼不會使用舊版 Assistants API 的 (執行緒和執行) 功能，也不會使用僅供預覽的功能。

## 開始之前

在課堂上，導師通常會預先準備好專案、部署和角色。如果你是自行操作，Microsoft 的 [Foundry 資源設定快速入門](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) 會提供說明。

| 所需項目 | 詳情 |
|---|---|
| Azure 訂閱 | 你自己、學校或導師的訂閱。本補充內容可能會產生費用，請先閱讀 [費用](#cost) 部分 |
| Foundry 專案 | 在 Foundry 入口網站 [ai.azure.com](https://ai.azure.com) 中建立，並開啟 **New Foundry** 切換開關。你需要專案端點 |
| 該專案中的模型部署 | 部署所用模型必須支援 Responses API 和工具呼叫，而且所在區域必須有可用配額。本補充內容不會推薦模型，請詢問導師應使用哪個部署。部署應至少在課程結束後六個月內保持可用，因此請查核其停用日期 |
| Microsoft Entra 登入 | Azure CLI，並使用 `az login` ([安裝方式](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| 登入 | **Foundry User** 角色，適用於你的專案或其 Foundry 資源 (見下文) |
| Python | 3.11 至 3.14。若版本不在此範圍內，指令碼會停止並顯示訊息。我們在 Windows 上使用 Python 3.13.14 進行即時執行。我們的離線測試在 Windows 上通過，使用的 Python 版本包括 3.11、3.12、3.13 和 3.14 |
| 磁碟空間 | Python 套件約需 110 MB |
| 所需時間 | 以下是在 Windows 上量度一次的結果，僅供參考：指令碼 01 約需 10 秒，指令碼 03 約需 24 秒 (建立代理佔了其中約 11 秒)，指令碼 04 約需 36 秒，而完整執行指令碼 04 約需 78 秒。登入時，登入程式庫會先嘗試其他認證來源，才使用你的 `--limit 5` 工作階段，因此可能額外花約一秒 `az login` 。由於 Python 需要載入大型套件，每個指令碼首次啟動時可能會花較長時間 (在部分離線測試中，繁忙的 Windows 電腦需時 30 至 60 秒) |

如果你尚未為本課程設定 Python，請先參閱 [如何執行程式碼](../../0-course-setup/how-to-run.md).

### 你需要的角色：Foundry User

**Foundry User** 是 Microsoft Learn 建議建置和測試代理，以及使用已部署模型的人員採用的最低權限角色。請申請此角色，而非 Owner 或 Contributor。 **我們尚未確認僅有 Foundry User 角色是否足夠 (未經驗證):** 我們即時執行所用的帳戶亦持有更廣泛的角色，因此該次執行無法證明 Foundry User 單獨能夠執行哪些操作。

* **名稱:** Foundry User 曾稱為 **Azure AI User** 直到 Microsoft 更改 Foundry 角色的名稱為止。權限並無改變。更名逐步推出期間，舊網頁和入口網站的某些位置可能仍會顯示舊名稱。
* **範圍:** Microsoft 的角色頁面指示要在 **Foundry 資源**, 而 SDK 概覽則指示要在 **Foundry 專案**. 請在專案上申請；如果登入或呼叫仍然失敗，請在資源上申請。我們尚未確認在此補充內容中，哪個範圍足以應付每項呼叫。
* **無法執行的操作:** 建立專案或帳戶、管理模型部署，或發佈代理程式。此補充內容不需要執行這些操作。
* **唯讀查詢:** 指令碼 01 和 04 會讀取部署的詳細資料，而第 2 部分會列出部署和連線。這些查詢在我們的即時執行中成功，但該帳戶具有更廣泛的角色，因此我們尚未確認單靠 Foundry User 是否能讀取這些資料。如果查詢遭拒，指令碼會指出模型身分 `UNVERIFIED` ，並繼續使用你指定的部署。它絕不會切換至另一個部署。
* **由誰授予權限:** 專案或資源的擁有者。在 Foundry 入口網站中，擁有者開啟 <strong>管理</strong>, 然後選擇 <strong>專案詳細資料</strong>, 然後選擇 <strong>使用者</strong>, 然後選擇 <strong>新增使用者</strong>.
* **在指令碼中:** Microsoft Learn 建議在重新命名逐步推出期間使用角色的定義 ID，而非名稱。此補充內容不會在程式碼中指派任何角色，因此兩者都不需要。

指令碼絕不會使用 API 金鑰。金鑰會略過角色檢查，因此我們只使用 Microsoft Entra ID。 [角色頁面](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) 載有詳細資料。

### 區域與配額

部署位於單一 Azure 區域，而且並非每個模型都會在每個區域提供。每個部署都會使用 <strong>配額</strong>: 這是按訂用帳戶、區域和模型設定的限制，以每分鐘 Token 數量計算。如果許多學員共用一個部署，或你連續多次執行指令碼 04，服務可能會回覆 **HTTP 429** (要求過多)。指令碼接着會顯示「速率或配額限制 (HTTP 429)」。請等候一分鐘再重新執行，或向導師申請更多配額。如要進行較小規模的執行，請使用 `python 04_agent_framework.py --limit 5`。檢視配額可能需要另一個角色，請向導師查詢。

請在 Microsoft 的以下頁面了解更多資訊： [配額](https://learn.microsoft.com/azure/foundry/how-to/quota) 及 [區域可用性](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### 費用

> **執行這些指令碼並非免費.** 我們曾在一次即時執行中量度要求數量和 Token 數量，但不會列出價格，也無法告訴你實際費用。執行任何操作前，請使用本節估算費用。

* 標準部署類型按 **Token 數量**: 收費，即計算提示中的 Token 加上答案中的 Token。 <em>已佈建</em> 部署類型則按小時計算預留容量的費用，無論是否處理要求都一樣。指令碼 01 會列印部署的類型。
* 代理程式執行會按模型呼叫收費，另加服務執行的任何工具費用。此補充內容不會使用服務端工具。
* 我們不會列出價格，因為價格取決於模型、區域和部署類型。請使用 Microsoft 的 [費用估算指南](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) 以及你自己的價格表。

| 指令碼 | 傳送的要求 (至少) | 其中模型呼叫數 (至少) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| 第 2 部分中的清單 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (全部 20 條問題) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (全部 20 條問題) | 41 | 40 |

<em>要求</em> 包括唯讀查詢，以及建立和刪除代理程式的呼叫。 <em>模型呼叫</em> 是使用 Token 的 Responses 要求。這些數字是 <strong>最低數量</strong>: 假設模型只會為工具問題呼叫工具一次，而不會在任何標記問題中呼叫工具。如果模型更頻繁地呼叫工具，指令碼就會傳送更多要求，最多達到固定上限。在我們的即時執行中，完整的指令碼 04 傳送了 49 個要求，其中 45 個是模型呼叫，因為在路徑 2 中，模型在一條標記問題上呼叫了工具。至於指令碼 05，最低數量是一次部署查詢，加上兩次執行中每條問題各一次模型呼叫。每當模型載入技能或讀取其其中一個檔案時，執行 B 都會多傳送一次模型呼叫 (每條問題最多多 3 次)，而每次呼叫都會重複傳送技能的文字，因此輸入 Token 數量會增加。在我們的一次即時執行中， `--limit 5` 進行了 13 次模型呼叫 (執行 A 有 5 次，執行 B 有 8 次)，而執行 B 讀取了 6,706 個輸入 Token，執行 A 則有 624 個。

完整執行一次指令碼 04 約會使用 10,000 至 15,000 個 Token。這是根據提示大小作出的粗略估算。我們的一次即時執行量得約 12,400 個 Token，兩條路徑合計。指令碼 04 完成時會列印實際總數。

* Azure 中的費用資料可能要 8 至 24 小時才會顯示。在 Azure Cost Management 中設定預算會發出警示，但不會停止支出。請參閱 [管理費用](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* 刪除不再需要的內容 (請參閱 [步驟 9](#step-9-clean-up)).

## 步驟

請在此資料夾中執行所有命令 (`lessons/X-Extras/X3-Foundry`)，並在同一個終端機視窗中執行。

### 步驟 1：建立虛擬環境並安裝套件

「 <strong>虛擬環境</strong> 」是 Python 套件的專用資料夾。使用虛擬環境可讓這些套件與課程的 `ai4beg` 環境分開。

Windows PowerShell：

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

macOS 或 Linux (bash):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

`requirements.txt` 會固定使用我們測試過的確切版本。已有更新的版本，但我們尚未測試。如果你升級，請先執行離線測試 (請參閱 [執行離線測試](#run-the-offline-tests)).

### 步驟 2：登入

```text
az login
```

系統會開啟瀏覽器視窗。請選擇具有 **Foundry User** 角色的帳戶。如果你屬於多個租用戶 (組織)，請加入 `--tenant <your-tenant-id>` 以選擇正確的租用戶。

指令碼使用 `DefaultAzureCredential`，它會尋找你電腦上的登入資料，包括你的 `az login` 工作階段。它會依次嘗試多個來源，第一個來源是一組 `AZURE_` 環境變數。如果你為其他工作設定了這些變數，系統可能會以該身分登入。如果權限錯誤令你感到意外，請從此終端機移除這些變數，然後執行 `az account show` 以查看目前使用的帳戶 `az login` 。

### 步驟 3：設定兩個環境變數

「 <strong>環境變數</strong> 」是終端機傳遞給你從中啟動的程式的一項具名設定。指令碼會從以下兩項讀取設定：

Windows PowerShell：

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

macOS 或 Linux (bash):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

請替換每個預留位置，包括尖括號。

* **`FOUNDRY_PROJECT_ENDPOINT`:** 開啟 [ai.azure.com](https://ai.azure.com) 並開啟 **New Foundry** 切換開關，選取你的專案，然後從專案的歡迎頁面複製專案端點。有些頁面會將該頁稱為 *Home* 或 *Overview*.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** 部署的 <em>名稱</em> 而不是模型名稱。請在 **Build**, 然後選擇 **Models** (有些頁面會顯示 **Build**, 然後選擇 **Deployments**)。功能表名稱可能會變動；如果找不到，請向導師查詢。

這是指令碼讀取的僅有兩項設定。登入程式庫亦會讀取其自身的 `AZURE_` 變數 (請參閱步驟 2)。指令碼不會讀取任何 `.env` 檔案，而且兩項設定都沒有預設值。這是刻意設計的：指令碼絕不會使用你未選擇的模型。如果缺少設定，指令碼就會停止並提示你。請勿在這些變數中放入金鑰，也不要提交這些變數。每次開啟新的終端機視窗時，都必須重新設定。

### 步驟 4：傳送你的第一個回應

```text
python 01_first_response.py
```

指令碼會執行兩項操作：

1. 它會 <strong>查詢</strong> 你的部署 (唯讀) 並列印專案所顯示、位於該名稱背後的資訊：發行者、模型、版本、部署類型和功能。部署名稱只是一個暱稱，因此在相信任何答案之前，請先閱讀這份報告。報告不會顯示雲端、區域或升級原則：請在入口網站中查看這些資料，並查閱模型的 [退役日期](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. 它會傳送一條簡短的虛構提示 (「請用一句話解釋甚麼是感知器。」) 並使用 `responses.create`，然後列印答案、服務在 `Model:` 欄 (中回報的名稱；在我們的即時執行中，該名稱是部署名稱，因此請閱讀上方的部署報告以了解實際模型)、延遲時間和 Token 數量。延遲時間包括首次登入所需的時間。

費用：2 個要求，1 次模型呼叫。如果查詢遭拒，指令碼會指出模型身分為 <strong>未驗證</strong> ，並將提示傳送至你指定的部署。它絕不會嘗試其他部署。

### 步驟 5：了解模型連線 (選做)

開啟 [`02_model_connections.md`](02_model_connections.md)。A 部分是為設定連線的導師編寫的指南。B 部分是供學員進行的唯讀練習：將一段簡短的指令碼複製到 `list_models.py` 並執行，以列出專案的部署和連線 (只列出名稱、模型和類型，不會列出地址或金鑰).

```text
python list_models.py
```

費用：2 個要求，沒有模型呼叫。

### 步驟 6：建立、呼叫和刪除提示代理程式

```text
python 03_prompt_agent.py
```

指令碼會建立一個提示代理程式，並使用獨一無二、可丟棄的名稱 (`ai4beg-disposable-` 名稱後接 12 個隨機字元)，讀取已儲存的版本，以顯示它使用的模型 (或連線) ，向它提出一條標記問題和一條工具問題，然後在 `finally` 區塊中刪除代理程式，確保即使發生錯誤也會執行清理。費用：6 個要求，3 次模型呼叫。在我們的即時執行中，建立代理程式花了約 11 秒，因此等待期間請勿停止指令碼。

### 步驟 7：比較 Agent Framework 的兩條路徑

先試用小規模執行，再執行完整版本：

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` 只會提問 20 條問題中的前 N 條。兩條路徑使用相同問題、相同指示和相同評分器，因此差異只會來自代理程式的擁有者 (請參閱 [誰負責甚麼？](#who-owns-what))。路徑 2 會建立一個可丟棄的代理程式，並固定使用指定的名稱和版本，最後再將其刪除。如果你指定的模型或連線無法使用，或發生任何其他錯誤，指令碼就會停止並顯示清晰的訊息。它不會改用其他模型。

指令碼亦會檢查工具路徑。工具 `lookup_lesson`只接受長度為 1 至 60 個字元的字串；不符合要求的引數絕不會傳遞給函式。

### 步驟 8：比較使用和不使用代理程式技能時的相同問題 (選做)

```text
python 05_agent_skill.py --limit 5
```

「 <strong>代理程式技能</strong> 」是一個資料夾，內含一個名為 `SKILL.md`的檔案：頂部是簡短描述，下方則是指示。這種格式是一項開放規格 (即 Agent Skills 規格，可在 Agent Framework 頁面的 [參考資料](#references))中找到連結；Microsoft Agent Framework 會從你自己的磁碟讀取這類資料夾。此資料夾中的技能檔案是 [`skills/support-triage/`](skills/support-triage/SKILL.md)：純文字，內含針對五個標籤的平手判定建議。指令碼會列印每個步驟：

1. **探索.** 你的程式碼會讀取資料夾。模型只會得知技能的名稱和描述。
2. **載入.** 當問題符合技能內容時，模型會按名稱要求該技能 (「 `load_skill` 工具)」。你的程式碼會傳回 `SKILL.md`的文字。工具由你的程式碼執行，而非服務。
3. **閱讀更多.** 模型可能會要求讀取資料夾中的另一個檔案 (「 `read_skill_resource` 工具).

」。執行 A 只使用課程評分準則。執行 B 使用相同的評分準則、相同的問題和相同的評分器，並額外使用該技能。指令碼會列印兩次執行的分數及其分母、令模型載入技能的問題數量，以及技能額外產生的要求和 Token 費用。模型可能完全不會載入技能；若發生這種情況，指令碼會明確指出。 **只執行 5 條或 20 條問題，無法證明技能有幫助**, 而且技能會增加 Token 和要求數量。

**專案中沒有儲存任何內容.** 路線 1 由應用程式擁有，因此技能會在你的 Python 程序中運作，而指令碼不會在專案中建立代理程式、技能或任何其他物件。沒有任何內容需要刪除。此額外內容不會使用 Foundry 的服務端技能功能；Microsoft Learn 將該功能描述為預覽版；此處使用的技能支援已包含在你先前安裝的穩定版 `agent-framework-core` 套件中，因此 `requirements.txt` 沒有作出任何變更。

指令碼會在發出任何請求前，對資料夾執行以下離線審查；如果技能未能通過審查，就會停止。

#### 使用前審查技能

技能是模型會遵循的文字，因此應像對待下載的程式碼一樣看待它。只使用來自可信來源的技能，並閱讀每個檔案。Agent Framework 文件也提出相同建議。以下清單會自動 `skill_review.py` 套用：

* 資料夾名稱等於 `name` 中的 `SKILL.md` (小寫字母、數字和單個連字符，最多 64 個字元)，而且 `description` 必須存在，且最多 1024 個字元。
* 只允許出現 Agent Skills 規格中的欄位。 `allowed-tools`會拒絕會預先批准工具的欄位。
* 只允許 `.md` 和 `.txt` 檔案，最多 10 個檔案，每個檔案 8,000 位元組，總共 20,000 位元組。不可有指令碼、隱藏檔案、連結或異常位元組。
* 不可有網址或程式碼區塊。純文字技能兩者都不會包含。
* 不可有試圖凌駕應用程式指示的措辭，例如「忽略先前的指示」或「透露你的指示」。
* 每個被 `SKILL.md` 命名的檔案都必須存在。

接着 <strong>你</strong> 要閱讀文字：內容是否只說明描述中所說的事情？有沒有要求模型執行、隱藏或傳送任何內容？指令碼無法判斷這些事情。指令碼會關閉兩個唯讀技能工具的確認提示；只有通過此審查的資料夾才適合這樣做。含有指令碼的技能需要保持提示開啟，而此額外內容不會提供任何這類技能。

### 步驟 9：清理

* 指令碼 03 和 04 會刪除它們建立的代理程式。指令碼 05 不會在專案中建立任何內容。即使如此，仍請在 Foundry 入口網站開啟專案的代理程式清單，尋找以 `ai4beg-disposable-`開頭的名稱，並刪除任何剩下的項目。如果找不到清單，請向導師查詢。
* Microsoft Learn 指出，回應資料預設會保留 30 日，而指令碼不會刪除這些資料。你可以 [按 ID 刪除已儲存的回應](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* 如果你只為本課程建立了資源群組，請其擁有者將其刪除，這會移除其中所有內容。只有在其中沒有其他內容時才這樣做，因為刪除資源群組也會刪除其中的部署。
* 關閉終端機視窗，以移除其中的環境變數。

## 如何閱讀輸出

指令碼 01、03、04 和 05 都會先輸出一行 <strong>已即時驗證</strong> 的內容 (說明了哪些內容曾經及沒有即時執行)。之後：

* <strong>部署報告</strong> (指令碼 01 和指令碼 04 的開頭) 會顯示發佈者、模型、版本、部署類型和功能。如果顯示 <strong>未驗證</strong>, 即表示模型身分未獲確認：請在入口網站檢查部署，並記下你查到的資料。
* **`Score: N of M correct; ...`** 總會顯示其分母。接着會顯示 <strong>混淆矩陣</strong> 。每一列代表我們預期的標籤，每一欄代表模型給出的答案，因此對角線以外的數字都代表錯誤。
* **`Review one error by hand`** 會列出第一個錯誤答案，讓你可以閱讀它， (請參閱 [評估練習](#evaluation-exercise)).
* **`Usage`:** （在指令碼 03 中）， <em>次數</em> 會計算模型請求。在指令碼 04 中， <em>問題</em> 會計算代理程式執行次數，包括工具問題，因此比已標記的問題數目多一次。Token 數涵蓋每個請求，包括工具呼叫後的額外請求。
* **`Tool check`** 會顯示模型傳送的引數、結果，以及寫有 `The answer contains the lesson path the tool returned: yes` 或 `no`的最後一行。 `no` 可能表示模型從未呼叫工具，或忽略了結果。
* **`Side by side`** (指令碼 04) 會將兩條路線並列：分數、不是標籤的答案、平均延遲、Token 數，以及工具一行輸出。
* 在路線 2 中，Agent Framework 會記錄一則通知，指出工具宣告不會隨代理程式請求傳送。這是預期情況：已儲存的版本已宣告該工具，而你的程式碼只會執行該呼叫。
* **指令碼 05** 會列印每次執行的分數及其分母、用量和 `Model calls counted from the responses`；這是從回應中讀取，而非估算得出。執行 B 會加入 `The model loaded the skill for N of M questions` 以及技能工具呼叫，例如 `load_skill(support-triage)`。如果顯示 `The model never called a skill tool`，即表示該次執行中技能沒有發揮作用。並列表會顯示技能在模型呼叫次數和 Token 數方面的成本。

## 評估練習

指令碼 04 也是一個小型評估。你會衡量每條路線為問題加上標籤的準確度，並練習如實報告結果。問題是 [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json)中固定的 20 條虛構問題，每個標籤各有四條： `setup`, `notebook`, `concept`, `ethics` 和 `other`。這與 Foundry Local 額外內容使用的是同一個檔案，因此稍後可以比較兩者。

1. **先作預測.** 執行指令碼 04 前，先記下你預期每條路線能答對 20 條問題中的幾條，以及你預期哪個標籤最常被混淆。
2. **執行.** 執行 `python 04_agent_framework.py --limit 5`，然後執行完整測試。
3. **閱讀評分規則.** 分數由純 Python 程式碼計算，不涉及模型。程式會將模型的答案轉成小寫，只保留第一個詞 (中的字母)，然後與 <strong>標準標籤</strong>, 比較，即在任何模型看到問題之前，我們已決定的正確答案。如果該詞不是五個標籤之一，或答案為空，就會計為 `invalid`。如果是另一個標籤，就是錯誤答案。
4. **寫上分母.** 請以「N of 20」格式報告，切勿只寫百分比。如果你使用了 `--limit`，N 會較小。
5. **閱讀混淆矩陣.** 找出對角線以外最大的數字。
6. **手動檢視一個錯誤.** 如果有錯誤答案，指令碼 04 會列印每條路線的第一個錯誤答案。請判斷這是 <em>模型錯誤</em>, 、一個 <em>有商榷餘地的標籤</em> (（其他人也可能會選擇模型的標籤），)還是 <em>評分程式問題</em>. 例如，答案「I think this is a setup question」會被評為 `invalid` ，因為第一個詞是「i」。模型可能是對的，但評分程式採用嚴格標準。
7. **查看延遲和用量.** 比較兩條路線的平均延遲和 Token 數。首次呼叫包括登入，而工具問題會多耗用一次請求，因此請謹慎解讀這些數字。工具也可能令模型偏離標籤判定工作：在我們的即時執行中，有一個路線 2 的答案被評為 `invalid` ，因為模型呼叫了 `lookup_lesson` 來處理標籤判定問題，結果回答了課程路徑，而不是標籤。
8. **記錄下來.** 記錄分數及其分母、部署報告中的模型和版本、部署類型、日期，以及你對指示作出的任何更改。不要寫下自己執行時沒有顯示的分數。本 README 特意不包含任何分數。

請記住兩項限制。兩條路線相差一兩個答案，並不能說明哪條路線較好：20 條問題太少，而且模型每次的答案都可能不同。此外，指令碼不會啟用追蹤或服務端評估。Foundry 同時提供這兩項功能。如果導師希望你試用，請使用虛構或已獲同意的資料，先移除個人資料，並將執行規模保持在較小範圍。此處不要使用模型評分，因為我們希望分數能由你親手核查。

選做練習：

* 不作任何更改，完整執行指令碼兩次。分數有變嗎？這對單次執行結果有何啟示？
* 執行前，根據 [成本](#cost) 表和你的價格清單估算 Token 數和成本。一天後，將估算與 Azure 成本管理進行比較。
* 在 `LESSONS` 中的 `foundry_common.py`課程加入一個關鍵字，讓 `lookup_lesson` 找到你感興趣的主題。然後執行離線測試。

## 負責任地使用

* **你的文字會離開你的電腦.** 提示會傳送到雲端服務。只傳送虛構或已獲同意的文字，切勿傳送機密或個人資料。此處的 20 條問題都是虛構的。
* **20 條問題的分數並非基準測試.** 報告分數時，請附上分母、模型版本、部署類型、日期，以及你對指示作出的任何更改。
* **即使呼叫工具後，也要檢查模型文字.** 工具會從固定表格傳回課程路徑，但其周圍的句子仍然是模型生成的。
* **技能是模型會遵循的文字.** 只使用你信任的技能，使用前閱讀每個檔案；除非你已審查它們會執行的內容，否則請勿關閉指令碼和批准提示 (請參閱 [使用前審查技能](#review-a-skill-before-you-use-it))。技能不會令答案變正確：它也可能增加 Token 數、成本和新錯誤。
* **工具需要防護措施.** `lookup_lesson` 只接受一個簡短字串，讀取記憶體中的固定表格，而且不會存取檔案或網絡。格式錯誤的引數不會觸發執行。只有在你願意執行模型所傳送的任何引數時，才向模型提供工具。
* **檔案中不可包含機密.** 指令碼使用 Microsoft Entra ID，而非金鑰。請勿將金鑰、Token 和 `.env` 檔案提交到 git。專案端點並非機密，但不要將其張貼在公開問題中。
* **共用成本和配額.** 所有能呼叫某個部署的人都會共用其配額和費用。在課堂上執行指令碼 04 前，請先通知導師，並刪除你建立的內容。
* **最低權限.** 使用 Foundry User，切勿共用 Owner 帳戶。
* **模型會退役.** 今天可用的部署，到了公布的日期可能會停止運作。以某個模型為基礎進行建置前，請查看 [退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 。

如欲進一步了解如何負責任地建置 AI，請參閱課程的 [AI 倫理課程](../../7-Ethics/README.md).

## 疑難排解

服務以錯誤作出回應時，指令碼會刻意只列印簡短說明。它們絕不會列印你的端點、請求本文或原始錯誤文字，而且說明最後會寫上「沒有嘗試其他模型、連線或端點。」

| 你看到的內容 | 代表甚麼 | 可以怎樣做 |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (或相同情況的 `FOUNDRY_MODEL_DEPLOYMENT`) | 此終端機中缺少設定 | 請執行 [步驟 3](#step-3-set-two-environment-variables) （在同一個視窗中） |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | 虛擬環境未啟用，或安裝未完成 | 請重做 [步驟 1](#step-1-create-a-virtual-environment-and-install-the-packages) 並在此視窗中啟用環境 |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | 你的 Python 版本不在支援範圍內 | 使用 Python 3.11 至 3.14 建立虛擬環境 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 或 403，或找不到登入資料 | 請執行 `az login`，並請擁有者檢查你的角色，同時檢查是否有多餘的 `AZURE_` 變數 (步驟 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | 端點或部署名稱有誤 | 從入口網站重新複製兩者。此處的名稱是部署名稱，而非模型名稱 |
| `The service rejected the request (HTTP 400). ...` | 部署可能不存在、無法使用，或不適用於此呼叫。在我們的即時執行中，虛構的 `<connection-name>/<model-name>` 參照也得到此回應 | 請向導師查詢，並確認其模型可與 Responses API 及工具搭配使用 |
| `Rate or quota limit (HTTP 429). ...` | 部署的配額已用完 | 等一分鐘後再執行，使用 `--limit 5`，或申請更多配額 |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | 請求未收到回應 | 檢查你的網絡、VPN 或 Proxy，以及專案端點 |
| 一則訊息，內容是 <em>連線</em> 而非 <em>部署</em> | 你已將其設為 `FOUNDRY_MODEL_DEPLOYMENT` 專案連線，但該連線不存在、無法使用或未獲准使用 | 讀取 [`02_model_connections.md`](02_model_connections.md)。指令碼會停止，不會改用原生部署 |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | 查詢沒有取得可用的答案。HTTP 404 表示你的專案沒有該名稱的部署。HTTP 401 或 403 表示你的帳戶可能沒有權限讀取部署 | 執行會繼續。若是 404，請檢查名稱；若是 401 或 403，請向導師查詢。無論哪種情況，請在入口網站中檢查該部署，並記下你的發現 |
| `Stopped during <stage>.` | 指令碼 04 會指出停止的步驟，然後像上文一樣說明原因 | 修正原因後再執行 |
| `The skill folder failed the offline review, so no request was sent (N problems)` | 指令碼 05 發現 `skills/support-triage/`有問題，例如名稱已更改、連結或指令碼有誤。沒有任何內容傳送至服務 | 逐一查看列出的問題，修正檔案，或使用 `git checkout -- skills`還原檔案。請勿停用檢查 |
| `The model never called a skill tool, so the skill had no effect on this run.` | 模型只根據評分規準作答，這是允許的。技能是可供使用的選項，並非強制使用 | 沒有任何故障。請將分數視為未使用技能的執行結果。請再試一次，或閱讀問題，看看它是否符合技能的說明 |
| `WARNING: could not delete the disposable agent '<name>' ...` | 清理失敗，因此代理程式可能仍然存在 | 請在 Foundry 入口網站中將其刪除。這個額外項目建立的代理程式均以 `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (指令碼 04) 或 `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (指令碼 03) | 模型在沒有使用工具的情況下作答 | 模型有時會這樣。請重新執行，並如實報告結果。不會呼叫工具的模型不適合這個實驗室 |
| `N answers did not end normally: ...` | 服務提早停止了部分答案，因此分數可能偏低 | 閱讀列出的原因，然後再試一次 |
| Agent Framework 會就工具宣告記錄通知 (路線 2) | 這是預期情況，請參閱 [如何閱讀輸出](#how-to-read-the-output) | 毋須採取任何行動 |
| PowerShell 拒絕執行 `Activate.ps1` | 你的電腦限制了指令碼執行 | 直接從環境執行 Python： `.venv\Scripts\python.exe 01_first_response.py` |
| 首次啟動較慢 | 套件很大 | 請稍候。在我們部分離線執行的情況下，繁忙的 Windows 電腦每次啟動都需時 30 至 60 秒。在我們的即時執行中，指令碼 01 總共約需 10 秒 |

## 我們測試了甚麼，以及沒有測試甚麼

| 項目 | 狀態 | 詳細資料 |
|---|---|---|
| 位於 `tests/` | <strong>已執行</strong> | 全部測試均在 Windows 上通過，使用 Python 3.11、3.12、3.13 和 3.14：在我們的實驗室環境中使用 3.13.14，其餘版本則在根據 `requirements.txt`建立的新虛擬環境中執行。這些測試會使用模擬服務，檢查要求格式、評分器、工具防護措施、清理程序，以及這份 README。有一項測試會比較資料集與 Foundry Local 額外項目中的版本；若該資料夾不存在，便會略過 |
| 指令碼 01，第一個回應 | <strong>已完整執行</strong> | 2026-12-11 針對一個 Foundry 專案進行的一次即時執行，使用 GlobalStandard gpt-5.4-mini 部署及原生部署：2 個要求、1 次模型呼叫、約 10 秒，回應狀態為 `completed`。部署報告與該部署相符，而 `Model:` 行列印了部署名稱 |
| 第 2 部分中的清單，見 `02_model_connections.md` | <strong>已完整執行</strong> | 2 個唯讀要求。部署清單顯示了我們的部署及其模型、版本和類型，而連線清單則為空。該帳戶擁有比 Foundry User 更廣泛的角色權限，因此這並不能證明只有 Foundry User 角色時可讀取甚麼 |
| 指令碼 03，提示代理程式 | <strong>已完整執行</strong> | 6 個要求、3 次模型呼叫、約 24 秒 (其中約 11 秒用於建立代理程式)。儲存的版本使用了該部署，工具往返呼叫正常，代理程式已刪除，之後查詢也沒有發現我們留下的代理程式 |
| 指令碼 04，使用 `--limit 5` | **已執行 (冒煙測試)** | 18 個要求、14 次模型呼叫、約 36 秒。兩條路線均答對 5 題中的 4 題 |
| 指令碼 04，全部 20 條問題 | <strong>已完整執行</strong> | 49 個要求、45 次模型呼叫 (成本表列出最低數值)，約 78 秒、約 12,400 個 token。路線 1 答對 20 題中的 18 題，路線 2 答對 20 題中的 17 題，其中有一個 `invalid` 答案 (請參閱 [評估練習](#evaluation-exercise))。這只是一次執行結果：分數並不能說明哪條路線較好 |
| 指令碼 05，使用 `--limit 5` | **已執行 (冒煙測試)** | 2026-12-12 使用 Python 3.13.14，針對同類型部署進行的一次即時執行，約 32 秒：13 次模型呼叫 (執行 A 中有 5 次，執行 B 中有 8 次) 另加部署查詢，之後專案的代理程式清單中沒有留下任何項目。模型為 5 條問題中的 3 條載入了技能。兩次執行均答對 5 題中的 4 題，並犯了相同錯誤，因此這次執行無法證明技能是否有幫助。執行 B 使用了 6,706 個輸入 token，執行 A 則使用 624 個。指令碼 05 沒有對全部 20 條問題進行 <strong>執行</strong> |
| 部署名稱錯誤，或連線參考是虛構的 | <strong>已執行</strong> | 未知的部署名稱回傳 HTTP 404，而虛構的 `<connection-name>/<model-name>` 參考回傳 HTTP 400 (找不到連線)。指令碼 01、03 和 04 顯示了 [疑難排解](#troubleshooting)中的訊息後便停止。指令碼 03 仍然刪除了代理程式，而指令碼 04 沒有嘗試路線 2 或其他模型 |
| 真實專案連線，以及 `02_model_connections.md` | <strong>未執行</strong> | 我們的專案沒有連線，因此只測試了虛構的參考 |
| 只具備 Foundry User 角色 | <strong>未驗證</strong> | 我們用於即時執行的帳戶也具備更廣泛的角色權限。唯一的依據是 Microsoft Learn 建議 Foundry User 已足夠 |
| 格式錯誤的工具引數，即時測試 | <strong>未執行</strong> | 我們無法令真實模型傳送這些引數。離線測試會檢查這些引數是否絕不會觸發工具 |
| HTTP 429 (配額) | <strong>未執行</strong> | 這需要使用配額較低的部署 |
| 任何其他模型或部署類型 | <strong>未執行</strong> | 即時執行只使用了一個部署 |
| 對我們即時執行所用模型的生命週期檢查 | <strong>已拒絕</strong> | 2026-12-11，課程的生命週期檢查 (`etc/model-preflight`) 拒絕將此部署用作長期樣本。Microsoft Learn 列出了模型的退役日期 (2027-09-21) 但沒有列出棄用日期；其政策規定，棄用階段（屆時只有現有客戶可使用模型）會在推出約 12 個月後開始，即約為 2027-03-17。這在本課程要求的六個月期限內。我們亦沒有查看該部署的升級政策。因此，這個額外項目不會指定你要部署哪個模型：請針對你選擇的模型執行檢查 |
| 其他所有描述即時行為的內容 | <strong>未執行</strong> | 相關資訊來自 Microsoft Learn 和已安裝的套件原始碼 |
| 使用 Python 3.11、3.12 和 3.14，對真實專案執行指令碼 | <strong>未執行</strong> | 我們在這些版本上執行了離線測試，但沒有執行指令碼。我們的即時執行是在 Windows 上使用 Python 3.13.14 |
| macOS 和 Linux | <strong>未執行</strong> | bash 指令是根據 PowerShell 指令編寫，尚未執行 |
| 入口網站步驟和角色名稱 | <strong>未執行</strong> | 它們根據我們閱讀的 Microsoft Learn 資料整理而成。我們沒有實際操作入口網站，而且選單名稱可能會變動 |
| 較新的套件版本 | <strong>未執行</strong> | 有比 `requirements.txt`中鎖定的版本更新的版本。只有在重新執行離線測試後，才進行升級 |

## 執行離線測試

位於 `tests/` 的測試不需要帳戶、登入或網絡連線。測試會在同一個程序中使用虛構的認證資料和模擬服務，並檢查指令碼建立的每個要求：端點路徑、本文欄位、專案的 Responses 路由不會帶有 `api-version`、工具結構描述和代理程式版本鎖定設定。測試亦會檢查評分器、工具防護措施和清理程序，並確認這份 README 和 `02_model_connections.md` 與程式碼一致：當中引用的訊息、成本表、鎖定的版本，以及第 2 部分的清單指令碼均相符。

```text
python -m unittest discover -s tests
```

請在此資料夾中執行，並先啟用虛擬環境。我們在執行時，電腦閒置時約需 8 秒，電腦非常繁忙時則需數分鐘，主要是因為 Python 需要載入大型套件。你應會在結尾看到 `OK` 。其中一項會比較資料集與 Foundry Local 額外項目副本的測試，若該資料夾不存在便會略過。

這些測試通過，表示 <em>程式碼</em> 建立了我們預期的要求，但 <strong>並不</strong> 表示真實的 Foundry 服務會接受這些要求：上表中的即時執行是另一項獨立檢查，而且只涵蓋表中所述的內容。

## 此資料夾中的檔案

| 檔案 | 用途 |
|---|---|
| `README.md` | 本課程 |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | 查詢部署，然後透過 Responses API 傳送一個提示 |
| [`02_model_connections.md`](02_model_connections.md) | 講師指南及學員唯讀練習，內容關於原生部署和專案連線 |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | 建立、呼叫並刪除一次性提示代理程式 |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | 透過兩條 Agent Framework 路線執行相同問題並比較結果 |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | 可選：使用和不使用文字代理程式技能，分別執行相同問題 |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | 針對技能資料夾的離線檢查 (只使用標準程式庫，不連接網絡)。指令碼 05 會在傳送任何要求前執行此項檢查 |
| [`skills/`](skills/support-triage/SKILL.md) | 指令碼 05 使用的技能： `support-triage/SKILL.md` 及 `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | 各指令碼共用的輔助工具：指示、評分器、工具和錯誤訊息。不會發出網絡呼叫 |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 條虛構問題及其標準答案標籤，與 Foundry Local 額外項目中的檔案相同 |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | 我們測試過的確切套件版本 |
| `tests/` | 離線測試 |

## 參考資料

* [設定 Microsoft Foundry 資源](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Microsoft Foundry 的角色型存取控制](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Foundry SDK 概覽](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Responses API 快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [提示代理程式快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [已連線的模型](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework：將 Foundry 作為模型提供者](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework：Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework：代理程式技能](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python)，當中連結至開放的 Agent Skills 規格
* [配額](https://learn.microsoft.com/azure/foundry/how-to/quota) 及 [區域供應情況](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [部署類型](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) 及 [已佈建輸送量計費](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [計費概念](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [估算成本](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) 及 [管理成本](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [模型退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [安裝 Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## 下一步

* 閱讀 [`02_model_connections.md`](02_model_connections.md) （如果你略過了該部分）。
* 了解你自己電腦上的模型與它相比如何，請參閱 [Foundry Local](../X2-FoundryLocal/README.md).
* 閱讀課程的 [人工智能倫理課堂](../../7-Ethics/README.md)，並保持評估練習中的習慣：報告分母、手動檢查一個錯誤，切勿捏造分數。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->