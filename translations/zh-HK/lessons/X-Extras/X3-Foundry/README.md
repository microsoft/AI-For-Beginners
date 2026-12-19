# 在雲端使用 Microsoft Foundry (可選加課)

> **已於 2026-12-11 使用設有 GlobalStandard gpt-5.4-mini 部署的 Foundry 專案進行即時驗證**, 僅限使用原生部署。 **未經即時驗證:** 專案連線、其他模型、僅具 Foundry User 角色、HTTP 429 限制、格式錯誤的工具引數，以及任何不是使用 Windows 配合 Python 3.13 的系統 (請參閱 [我們測試了甚麼，以及沒有測試甚麼](#what-we-tested-and-what-we-did-not)).
>
> **此加課需要 Azure 訂閱，而且可能會產生費用** (請參閱 [費用](#cost))。如果你沒有訂閱，請先從 [Foundry Local](../X2-FoundryLocal/README.md)開始，它會在你自己的電腦上執行模型，無需帳戶。

歡迎! 本課程大部分內容中，你的程式會在自己的電腦上執行。這個可選加課會示範，當模型在 <strong>雲端</strong>, 的一個 **Microsoft Foundry 專案** 內執行時，會有哪些改變；該專案由你或導師擁有。你會發出第一個要求，了解模型如何連接至專案，建立並呼叫一個小型 <strong>提示代理程式</strong>, 然後透過 **Microsoft Agent Framework**, 的兩種途徑，執行相同的 20 條標註問題，讓你可以用一套固定評分準則比較兩種途徑。

其他課堂都不依賴這一課，所以你可以現在略過，之後任何時候再回來。

| 部分 | 檔案 | 你會做甚麼 |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | 查明部署名稱背後使用的是哪個模型，然後發送一個簡短的虛構提示 |
| 2 | [`02_model_connections.md`](02_model_connections.md) | 了解模型連接至專案的兩種方式，並列出你的專案具備甚麼 (唯讀) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | 建立一個有版本的提示代理程式，使用一次性名稱、呼叫它，然後刪除它 |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | 透過兩種 Agent Framework 途徑，使用相同問題和評分準則執行測試，並比較結果 |
| 5 (可選) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | 使用和不使用小型純文字 <strong>代理程式技能</strong>, 執行相同問題，並觀察模型何時載入技能 |

## 你會學到甚麼

* 甚麼是 Foundry 專案、專案端點和模型部署
* 如何使用 Microsoft Entra ID 而非 API 金鑰登入，以及你需要甚麼角色
* 如何使用 Azure AI Projects SDK 向 Responses API 發送要求，以及如何核實部署名稱背後實際使用的是哪個模型
* 原生部署與連接至另一個資源中模型的專案連線有甚麼分別
* 如何建立、呼叫和刪除有版本的提示代理程式
* 應用程式擁有的代理程式與服務管理的代理程式有何不同，並使用相同任務和評分準則
* 如何使用固定評分準則評分答案、報告分母，並手動檢查一個錯誤
* 甚麼是代理程式技能、它如何逐步連接至模型，以及如何在信任技能前先檢查它 (可選部分 5)
* 在執行前，了解第一個要求、代理程式執行和完整課程可能產生的費用

## 甚麼是 Microsoft Foundry？

**Microsoft Foundry** 是 Microsoft 用來建構 AI 應用程式和代理程式的雲端平台。你會在一個 <strong>專案</strong>. 中整理工作。專案會容納你的 <strong>模型部署</strong>, 代理程式，以及與其他資源的連線；它亦有一個網址，稱為 <strong>專案端點</strong>. 你的程式會使用 **Microsoft Entra ID**, 登入。這是保護 Azure 帳戶的登入服務，而服務會透過 <strong>角色</strong>.

決定你的帳戶可以執行哪些操作。此加課會用到以下幾個詞語：

| 詞語 | 此處的意思 |
|---|---|
| Foundry 專案 | Azure 訂閱中的工作區，容納你的部署、代理程式和連線 |
| 專案端點 | 專案的網址，格式為 `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`。它不是密碼，但不要公開發布 |
| 模型部署 | 專案可以呼叫的具名模型副本。建立部署的人會選擇其名稱，因此部署名稱只是別名，並不能證明它實際使用的是哪個模型 |
| Responses API | 指令碼用來傳送提示並取得答案的要求格式。在專案端點上，它與 OpenAI Responses API 相容 |
| Microsoft Entra ID | Microsoft 的登入服務。你只需登入一次，使用 `az login`，指令碼便會重用該登入狀態。過程不會用到 API 金鑰 |
| 角色 | Azure 中的一組權限。此加課所需、遵循最低權限原則的角色是 **Foundry User** (請參閱 [你需要的角色](#the-role-you-need-foundry-user)) |
| 權杖 | 一小段文字，大約是一個短詞或詞語的一部分。模型會讀取和寫入權杖，而服務通常按權杖收費 |
| 提示代理程式 | 儲存在專案中的模型、指示和可選工具，並附有名稱和版本號碼 |
| 工具 | 模型可能會 <em>要求</em> 你的程式執行的一般函式。此處的工具是唯讀查詢課程內容 |
| Microsoft Agent Framework | Microsoft 用來以 Python 和 .NET 建構代理程式的開源程式庫。此加課會使用其 Python 套件 |

Foundry 曾多次改名。較舊的頁面和螢幕截圖可能會顯示 *Azure AI Foundry* 或 *Azure AI Studio*, 角色也改過名稱。Foundry 入口網站有一個 **New Foundry** 切換開關。請確保已開啟，因為以下步驟會參照新的入口網站。

## Foundry Local 還是託管的 Foundry 專案？

兩種途徑都會用到 *Foundry*, 一詞，但它們是不同的東西。Foundry Local 會在你的電腦上執行模型。託管的 Foundry 專案則會在雲端執行模型。

| | Foundry Local ([另一個加課](../X2-FoundryLocal/README.md)) | 託管的 Foundry 專案 (此加課) |
|---|---|---|
| 模型執行位置 | 在你自己的電腦上 | 在雲端，部署所在的 Azure 區域內 |
| 所需項目 | 無需帳戶、金鑰或付款 | Azure 訂閱、Foundry 專案、模型部署和角色 |
| 費用 | 服務本身不收費。它會使用你電腦的處理器和磁碟 | 通常按權杖收費，因此每次執行都會產生費用 |
| 登入 | 不需要 | Microsoft Entra ID (`az login`) |
| 使用哪個模型 | 你選擇並下載的模型 | 部署名稱背後的模型。名稱並非身分識別，因此指令碼 01 會讀取模型資料以核實 |
| 文字會傳送到哪裏 | 提示和答案會在你的電腦上處理 | 提示會傳送至服務。只可使用虛構資料或已取得同意的資料 |
| 由誰負責維持模型可用 | 由你負責，以檔案形式儲存在你的磁碟上 | 由服務和部署擁有人負責。模型會按照已公布的時間表停用 |
| 可能出現的問題 | 下載檔案很大、電腦速度緩慢 | 登入或角色問題、配額限制 (HTTP 429)、找不到或已停用的部署，以及意料之外的帳單 |
| 適用情況 | 無需帳戶即可學習 | 共用課堂專案、由服務代為儲存的代理程式，以及練習實際專案所需的習慣 |

如果你剛接觸這些內容，請先完成 [Foundry Local 加課](../X2-FoundryLocal/README.md) 。這是第一步：無需訂閱，而且會教你此加課會重用的評分概念。

你也可以直接透過包含模型的 Azure 資源網址呼叫託管模型，而不經過專案。這種途徑不提供代理程式、評估或 Foundry 平台工具，因此此加課不會使用它，而且我們亦未有測試。

## 各部分由誰負責？

指令碼 01 是最簡單的情況：你的程式會直接向專案中的部署發送提示，除了回應外不會儲存任何內容 (請參閱 [費用](#cost))。指令碼 03 和 04 加入了 <em>代理程式</em>, 而「 <em>代理程式</em> 」一詞可以有兩種不同意思。執行指令碼 04 前，請先閱讀此表：

| | 途徑 1：應用程式擁有 (`Agent` + `FoundryChatClient`) | 途徑 2：服務管理 (`FoundryAgent`) |
|---|---|---|
| 內容 | 一個 `Agent` 在你的 Python 程序中執行並呼叫部署的物件 | 用來操作儲存在專案中的代理程式的用戶端；該代理程式綁定至名稱和版本號碼 |
| 由誰擁有指示和評分準則 | 你的指令碼 | 已儲存的代理程式版本 (指令碼 04 會使用相同文字建立一個一次性代理程式) |
| 由誰宣告工具 | 你的指令碼 | 已儲存的代理程式版本 |
| 由誰執行函式 | 你的指令碼 | 你的指令碼。服務不會執行 `lookup_lesson`；它會要求你的程式執行 |
| 使用哪個模型 | 在 `FOUNDRY_MODEL_DEPLOYMENT` | 模型 (或連線) 中指定的部署，並儲存在代理程式版本中。Agent Framework 在此途徑不會設定模型 |
| 專案中會儲存甚麼 | 回應；預設會保留 30 日 | 代理程式及其版本，還有回應 |
| 你必須清理甚麼 | 無須手動建立任何項目 | 一次性代理程式。指令碼會在 `finally` 區塊中將其刪除 |
| 你需要支付甚麼費用 | 模型權杖 | 模型權杖 (代理程式執行會按模型呼叫和任何工具收費；此加課不會使用服務端工具) |

* <strong>每條問題都會從頭開始</strong> 兩種途徑皆然。在每條問題中，工具呼叫後的後續要求會透過其 ID 參照之前的回應：兩種途徑都會為該後續要求傳送 `previous_response_id` 。我們的即時測試確認，真實服務在指令碼 03 和指令碼 04 的兩種途徑中，都會接受這種後續要求。
* 在你的 Python 程序中的 `Agent` 並不是 **由 Foundry 託管的代理程式。部署託管代理程式，以及建構由多個代理程式組成的系統，均不在此加課範圍內。** 此加課不涵蓋部署託管代理程式或建構多代理程式系統。
* 指令碼不會使用較舊的 Assistants API (threads and runs) ，亦不會使用只供預覽的功能。

## 開始之前

在課堂中，導師通常會準備好專案、部署和角色。如果你自行操作，Microsoft 的 [Foundry 資源設定快速入門](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) 會說明如何設定。

| 所需項目 | 詳情 |
|---|---|
| Azure 訂閱 | 你自己的、學校的或導師的訂閱。此加課可能會產生費用，請先閱讀 [費用](#cost) 一節 |
| Foundry 專案 | 在 Foundry 入口網站 [ai.azure.com](https://ai.azure.com) 建立，並開啟 **New Foundry** 切換開關。你需要專案端點 |
| 該專案中的模型部署 | 部署所使用的模型必須支援 Responses API 和工具呼叫，而且部署所在區域必須有可用配額。此加課不會推薦模型；請向導師查詢應使用哪個部署。該部署應在課程結束後至少維持可用六個月，因此請查看其停用日期 |
| Microsoft Entra 登入 | Azure CLI，並使用 `az login` ([安裝指引](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| 角色 | **Foundry User** 在你的專案或其 Foundry 資源上 (請參閱下文) |
| Python | 3.11 至 3.14。超出此範圍時，指令碼會顯示訊息並停止。我們的即時測試使用 Windows 上的 Python 3.13.14。我們的離線測試已在 Windows 上使用 Python 3.11、3.12、3.13 和 3.14 通過 |
| 磁碟空間 | Python 套件約需 110 MB |
| 所需時間 | 只在 Windows 上量度過一次，並非保證：指令碼 01 約需 10 秒，指令碼 03 約需 24 秒 (其中建立代理程式約需 11 秒)，指令碼 04 配合 `--limit 5` 約需 36 秒，而完整執行指令碼 04 約需 78 秒。登入可能額外需要約一秒，因為登入程式庫會先嘗試其他憑證來源，然後才使用你的 `az login` 工作階段。每個指令碼首次啟動時可能會較慢，因為 Python 需要載入大型套件 (在我們部分離線測試中，使用繁忙的 Windows 電腦時需時 30 至 60 秒) |

如果你尚未為課程設定 Python，請先從 [如何執行程式碼](../../0-course-setup/how-to-run.md).

### 你需要的角色：Foundry User

**Foundry User** 是 Microsoft Learn 建議用於建構和測試代理程式，以及使用已部署模型人士的最低權限角色。請申請此角色，而非 Owner 或 Contributor。 **我們尚未核實 Foundry User 是否足夠 (未經核實):** 我們即時測試所用的帳戶亦具備權限更廣的角色，因此測試結果不能證明單獨使用 Foundry User 可以執行哪些操作。

* **名稱:** Foundry User 曾稱為 **Azure AI User** 直至 Microsoft 更改 Foundry 角色的名稱為止。權限並無改變。更名仍在推行中，較舊的頁面和入口網站部分位置可能仍會顯示舊名稱。
* **範圍:** Microsoft 的角色頁面指示要在 **Foundry 資源**, 而 SDK 概覽則指示要在 **Foundry 專案**. 請在專案上要求此角色；如果登入或呼叫仍然失敗，請在資源上要求此角色。我們尚未確認對於這個補充教材中的每個呼叫，哪個範圍才足夠。
* **它不能做甚麼:** 建立專案或帳戶、管理模型部署，或發佈代理程式。這個補充教材不需要做這些事。
* **唯讀查詢:** 指令碼 01 和 04 會讀取部署的詳細資料，而第 2 部分會列出部署和連線。這些查詢在我們的實際執行中都成功，但該帳戶持有更廣泛的角色，因此我們未能確認單靠 Foundry User 是否足以讀取這些資料。如果查詢遭拒，指令碼會指出模型身分為 `UNVERIFIED` ，並繼續使用你指定的部署。它絕不會切換到其他部署。
* **由誰授予:** 專案或資源的擁有者。在 Foundry 入口網站中，擁有者會開啟 <strong>管理</strong>, 然後選取 <strong>專案詳細資料</strong>, 再選取 <strong>使用者</strong>, 然後選取 <strong>新增使用者</strong>.
* **在指令碼中:** Microsoft Learn 建議在重新命名逐步推出期間，使用角色的定義 ID，而非其名稱。這個補充教材不會在程式碼中指派任何角色，因此兩者都不需要。

指令碼從不使用 API 金鑰。金鑰會略過角色檢查，因此我們只使用 Microsoft Entra ID。 [角色頁面](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) 載有詳細資料。

### 區域和配額

部署位於一個 Azure 區域，而並非每個模型都會在每個區域提供。每個部署都會使用 <strong>配額</strong>: 這是按訂用帳戶、區域和模型設定的上限，以每分鐘 Token 數計算。如果許多學員共用一個部署，或你連續多次執行指令碼 04，服務可能會回覆 **HTTP 429** (要求過多)。接着指令碼會顯示「速率或配額限制 (HTTP 429)」。請等一分鐘再重試，或向導師要求更多配額。如要進行較小規模的執行，請使用 `python 04_agent_framework.py --limit 5`。查看配額可能需要另一個角色，因此請向導師查詢。

如欲了解更多，請參閱 Microsoft 有關 [配額](https://learn.microsoft.com/azure/foundry/how-to/quota) 和 [區域可用性](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### 成本

> **執行這些指令碼並非免費.** 我們在一次實際執行中量度了請求數和 Token 數，但不會列出價格，也無法告訴你實際花費了多少錢。執行任何操作前，請使用本節估算成本。

* 標準部署類型按 **Token**: 收費，即提示中的 Token 加上答案中的 Token。 <em>佈建式</em> 部署類型則按小時收取預留容量費用，無論有沒有處理請求都一樣。指令碼 01 會列印部署類型。
* 代理程式執行會按模型呼叫收費，另加服務執行的任何工具費用。這個補充教材不會使用任何服務端工具。
* 我們不會列出價格，因為價格取決於模型、區域和部署類型。請使用 Microsoft 的 [成本估算指南](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) 並配合你自己的價格清單。

| 指令碼 | 送出的請求數 (至少) | 其中模型呼叫數 (至少) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| 第 2 部分中的清單 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (全部 20 條問題) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (全部 20 條問題) | 41 | 40 |

<em>請求</em> 包括唯讀查詢，以及代理程式的建立和刪除呼叫。 <em>模型呼叫</em> 是使用 Token 的 Responses 請求。數字是 <strong>最低數量</strong>: 假設模型只會在工具問題中呼叫工具一次，而不會在任何標籤問題中呼叫。如果模型更頻繁地呼叫工具，指令碼就會送出更多請求，但不會超過固定上限。在我們的實際執行中，完整執行指令碼 04 送出了 49 個請求，其中 45 個是模型呼叫，因為在路徑 2 中，模型在一條標籤問題上呼叫了工具。指令碼 05 的最低數量，則是一次部署查詢，加上兩次執行中每條問題各一次模型呼叫。每當模型載入技能或讀取其中一個檔案，執行 B 就會多送出一次模型呼叫 (每條問題最多再多 3 次)，而每次呼叫都會重複傳送技能文字，因此輸入 Token 數會增加。在我們的一次實際執行中， `--limit 5` 進行了 13 次模型呼叫 (執行 A 有 5 次，執行 B 有 8 次)，而執行 B 讀取了 6,706 個輸入 Token，執行 A 則有 624 個。

完整執行一次指令碼 04 約會使用 10,000 至 15,000 個 Token。這是根據提示大小得出的粗略估算。我們的一次實際執行量度到約 12,400 個 Token，涵蓋兩條路徑。指令碼 04 完成時會列印實際總數。

* Azure 中的成本資料可能要 8 至 24 小時才會顯示。Azure Cost Management 中的預算會發出警示，但不會停止支出。請參閱 [管理成本](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* 刪除不再需要的項目 (請參閱 [步驟 9](#step-9-clean-up)).

## 步驟

請在這個資料夾中執行所有命令 (`lessons/X-Extras/X3-Foundry`)，並使用同一個終端機視窗。

### 步驟 1：建立虛擬環境並安裝套件

虛擬環境 **是存放 Python 套件的私人資料夾。使用虛擬環境可避免這些套件影響課程的** 環境 `ai4beg` 。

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

`requirements.txt` 會固定使用我們測試過的準確版本。雖然有更新版本，但我們尚未測試。如果你要升級，請先執行離線測試 (請參閱 [執行離線測試](#run-the-offline-tests)).

### 步驟 2：登入

```text
az login
```

瀏覽器視窗會開啟。請選擇具有 **Foundry User** 角色的帳戶。如果你屬於多個租用戶 (組織)，請加入 `--tenant <your-tenant-id>` 以選擇正確的租用戶。

指令碼會使用 `DefaultAzureCredential`，它會在你的電腦上尋找登入狀態，包括你的 `az login` 工作階段。它會依次嘗試多個來源，第一個來源是一組 `AZURE_` 環境變數。如果你為其他工作設定了這些變數，它可能會以該身分代替你登入。如果權限錯誤令你意外，請從這個終端機移除那些變數，然後執行 `az account show` 以查看正在使用的帳戶 `az login` 。

### 步驟 3：設定兩個環境變數

環境變數 **是終端機傳遞給你從中啟動的程式的一項命名設定。指令碼會從以下兩項讀取設定：** Windows PowerShell：

macOS 或 Linux

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "<your-project-endpoint>"
$env:FOUNDRY_MODEL_DEPLOYMENT = "<your-deployment-name>"
```

bash (請替換每個佔位文字，包括尖括號。):

```bash
export FOUNDRY_PROJECT_ENDPOINT="<your-project-endpoint>"
export FOUNDRY_MODEL_DEPLOYMENT="<your-deployment-name>"
```

開啟

* **`FOUNDRY_PROJECT_ENDPOINT`:** ai.azure.com [並開啟](https://ai.azure.com) New Foundry **切換按鈕，選擇你的專案，並從專案的歡迎頁面複製專案端點。有些頁面會將該頁稱為** 首頁 <em>或</em> 概覽 <em>部署的</em>.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** 名稱 *，而不是模型的名稱。請查看* 建置 <strong>然後選取</strong>, 模型 <strong>有些頁面會顯示</strong> (建置 <strong>然後選取</strong>, 部署 **。選單名稱可能會有所變動；如果你找不到，請向導師查詢。**)這是指令碼會讀取的僅有兩項設定。登入程式庫也會讀取自己的

變數 `AZURE_` 請參閱步驟 2 (。指令碼不會讀取任何)檔案，而且這兩項設定都沒有預設值。這是刻意安排的：指令碼絕不會使用你未選擇的模型。如果缺少設定，指令碼就會停止並告訴你。請勿在這些變數中放入金鑰，也不要提交它們。每次開啟新的終端機視窗時，你都必須重新設定。 `.env` 步驟 4：傳送你的第一個回應

### 指令碼會做兩件事：

```text
python 01_first_response.py
```

它會

1. 查詢 <strong>你的部署</strong> （唯讀） (並列印專案顯示的部署資訊：發行者、模型、版本、部署類型和功能。部署名稱只是一個暱稱，因此在信任任何答案前，請先閱讀這份報告。報告無法顯示雲端、區域或升級政策：請在入口網站中查看這些資料，並查看模型的) 淘汰日期 [它會傳送一條簡短的虛構提示](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. 「用一句話解釋甚麼是感知器。」 (並使用) ，然後列印答案、服務在 `responses.create`一行 `Model:` 中回報的名稱（在我們的實際執行中是部署名稱；請閱讀上方的部署報告以了解實際模型） (、延遲時間和 Token 數。延遲時間包括首次登入所需的時間。)成本：2 個請求、1 次模型呼叫。如果查詢遭拒，指令碼會指出模型身分為

未經驗證 **，並將提示傳送至你指定的部署。它絕不會嘗試其他部署。** 步驟 5：了解模型連線

### 選做 (請開啟)

。A 部分是為設定連線的導師編寫的指南。B 部分是供學員進行的唯讀練習：你要將一段簡短指令碼複製到 [`02_model_connections.md`](02_model_connections.md)並執行，以列出專案的部署和連線 `list_models.py` 只顯示名稱、模型和類型，不會顯示地址或金鑰 (。).

```text
python list_models.py
```

成本：2 個請求，沒有模型呼叫。

### 步驟 6：建立、呼叫並刪除提示代理程式

```text
python 03_prompt_agent.py
```

指令碼會建立一個名稱獨特、可隨時刪除的提示代理程式 (`ai4beg-disposable-` 名稱後接 12 個隨機字元)，讀回已儲存的版本，以顯示它使用的模型 (或連線) ，向它提出一條標籤問題和一條工具問題，然後在 `finally` 區塊中刪除代理程式，確保即使發生錯誤也會執行清理。成本：6 個請求、3 次模型呼叫。在我們的實際執行中，建立代理程式約需 11 秒，因此請勿在等待期間停止指令碼。

### 步驟 7：比較 Agent Framework 的兩條路徑

先試少量問題，再執行完整版本：

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` 只會提出 20 條問題中的首 N 條。兩條路徑會使用相同問題、相同指示和相同評分器，因此任何差異都取決於代理程式由誰擁有 (請參閱 [由誰擁有甚麼？](#who-owns-what))。路徑 2 會建立一個按名稱和版本固定的臨時代理程式，並在結束時將其刪除。如果你指定的模型或連線無法使用，或發生其他任何錯誤，指令碼就會以清晰訊息停止。它不會改用其他模型。

指令碼也會檢查工具路徑。工具 `lookup_lesson`只接受長度介乎 1 至 60 個字元的字串；不符合要求的引數絕不會傳遞至函式。

### 步驟 8：比較使用與不使用代理程式技能時的相同問題 (選做)

```text
python 05_agent_skill.py --limit 5
```

代理程式技能 **是一個資料夾，內有一個名為** 的檔案：檔案頂部是簡短描述，下面則是指示。這種格式是開放規格 `SKILL.md`Agent Skills 規格，可從 Agent Framework 頁面的 (參考資料 [連結前往，而 Microsoft Agent Framework 會從你自己的磁碟讀取這類資料夾。這個資料夾中的技能是](#references))：純文字，內含五個標籤的平手判定建議。指令碼會列印每個步驟： [`skills/support-triage/`](skills/support-triage/SKILL.md)探索

1. **你的程式碼會讀取資料夾。模型只會得知技能的名稱和描述。.** 載入
2. **當問題符合條件時，模型會按名稱要求技能.** 工具 (。你的程式碼會傳回 `load_skill` 的文字。工具由你的程式碼執行，而非服務。)了解更多 `SKILL.md`模型可能會要求資料夾中的一個額外檔案
3. **工具.** 。 (執行 A 只使用課程評分準則。執行 B 使用相同評分準則、相同問題和相同評分器，並額外加入技能。指令碼會列印兩次執行的分數及其分母、令模型載入技能的問題數目，以及技能帶來的額外請求和 Token 成本。模型可能完全不會載入技能；如果發生這種情況，指令碼會明確指出。 `read_skill_resource` 只執行 5 或 20 條問題一次，無法證明技能有幫助).

而技能會增加 Token 數和請求數。 **一次執行 5 或 20 條問題，無法證明技能有幫助**, 而技能會增加 Token 數和請求數。

**你的專案中不會儲存任何內容.** 路線 1 由應用程式擁有，因此技能會在你的 Python 程序中執行，而指令碼不會在專案中建立任何代理程式、技能或其他物件。沒有任何內容需要刪除。這個額外內容不會使用 Foundry 的服務端技能功能；Microsoft Learn 說明該功能仍屬預覽版；此處使用的技能支援位於你已安裝的穩定版 `agent-framework-core` 套件中，因此 `requirements.txt` 並無改動。

指令碼會先在資料夾上執行以下離線檢查，然後才發出任何要求；如果技能未能通過檢查，便會停止。

#### 使用前先檢查技能

技能是模型會遵從的文字，因此應把它當作下載的程式碼看待。只使用來自可信來源的技能，並閱讀每個檔案。Agent Framework 文件也提出相同建議。以下檢查清單會自動 `skill_review.py` 套用：

* 資料夾名稱與 `name` 中的 `SKILL.md` (相同，只可包含小寫字母、數字和單一連字號，最多 64 個字元)，而且 `description` 必須存在，長度最多為 1024 個字元。
* 只允許出現 Agent Skills 規格中的欄位。 `allowed-tools`會拒絕可預先批准工具的
* 只允許有 `.md` 和 `.txt` 檔案，最多 10 個檔案，每個最多 8,000 位元組，總計最多 20,000 位元組。不允許指令碼、隱藏檔案、連結或異常位元組。
* 不得包含網址或程式碼區塊。純文字技能兩者皆不會有。
* 不得包含試圖凌駕應用程式的措辭，例如「忽略之前的指示」或「透露你的指示」。
* 每個檔案都必須 `SKILL.md` 存在。

然後 <strong>你</strong> 要閱讀文字：它是否只描述其說明所述的內容？它有沒有要求模型執行、隱藏或傳送任何內容？指令碼無法判斷這些事。指令碼會關閉兩個唯讀技能工具的確認提示，但只有通過此檢查的資料夾才適合這樣做。含有指令碼的技能需要開啟提示，而此額外內容沒有附帶任何指令碼。

### 步驟 9：清理

* 指令碼 03 和 04 會刪除它們建立的代理程式。指令碼 05 不會在你的專案中建立任何內容。儘管如此，仍請在 Foundry 入口網站中開啟專案的代理程式清單，尋找以 `ai4beg-disposable-`開頭的名稱，並刪除任何遺留項目。如果找不到清單，請向導師查詢。
* Microsoft Learn 表示，回應資料預設會保留 30 天，而指令碼不會刪除這些資料。你可以 [按 ID 刪除已儲存的回應](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* 如果你只為這堂課建立了資源群組，請要求其擁有者刪除它，這會移除其中的所有內容。只有在裡面沒有其他內容時才這樣做，因為刪除資源群組也會刪除其中的部署。
* 關閉終端機視窗，即可移除其中的環境變數。

## 如何閱讀輸出

指令碼 01、03、04 和 05 都會先輸出一行 <strong>即時驗證</strong> 。這行 (會說明哪些項目有及沒有經過即時執行)。之後：

* <strong>部署報告</strong> (指令碼 01 和指令碼 04 的開頭) 會顯示發行者、模型、版本、部署類型和功能。如果顯示 <strong>未驗證</strong>, 即代表模型身分未經確認：請在入口網站中檢查部署，並記下查到的資料。
* **`Score: N of M correct; ...`** 一定會顯示分母。接着會顯示 <strong>混淆矩陣</strong> 。每一行是我們預期的標籤，每一欄則是模型的回答，因此任何不在對角線上的數字都代表錯誤。
* **`Review one error by hand`** 會指出第一個錯誤答案，讓你可以閱讀 (查看 [評估練習](#evaluation-exercise)).
* **`Usage`:** 在指令碼 03 中， <em>呼叫</em> 會統計模型要求次數。在指令碼 04 中， <em>問題</em> 會統計代理程式執行次數，包括工具問題，因此會比標有標籤的問題數多一次。Token 數涵蓋每次要求，包括工具呼叫後的額外要求。
* **`Tool check`** 會顯示模型傳送的引數、結果，以及最後一行所述的 `The answer contains the lesson path the tool returned: yes` 或 `no`。 `no` 可能代表模型從未呼叫工具，亦可能代表它忽略了結果。
* **`Side by side`** (指令碼 04) 會並列顯示兩條路線：分數、未能歸入標籤的答案、平均延遲、Token 數和工具那一行。
* 在路線 2 中，Agent Framework 會記錄一則通知，指出工具宣告不會隨代理程式要求一同傳送。這是預期行為：已儲存的版本已經宣告該工具，而你的程式碼只會執行呼叫。
* **指令碼 05** 會列印每次執行的分數及其分母、用量和 `Model calls counted from the responses`；這是從回應中讀取的數值，而非估算值。執行 B 會額外加入 `The model loaded the skill for N of M questions` 和技能工具呼叫，例如 `load_skill(support-triage)`。如果顯示 `The model never called a skill tool`，代表技能對該次執行沒有影響。並列表格會顯示技能所需的模型呼叫次數和 Token 數。

## 評估練習

指令碼 04 也是一個小型評估。你會衡量每條路線為問題標籤的準確度，並練習如實報告結果。問題來自 [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json)中的固定 20 條虛構題目，每個標籤各有四條： `setup`, `notebook`, `concept`, `ethics` 和 `other`。這與 Foundry Local 額外內容使用的是同一個檔案，因此稍後可以比較兩者。

1. **先作預測.** 執行指令碼 04 前，先記下你預期每條路線能答對 20 條問題中的多少條，以及你認為最常被混淆的標籤。
2. **執行.** 執行 `python 04_agent_framework.py --limit 5`，然後執行完整測試。
3. **閱讀評分準則.** 評分使用純 Python，不涉及模型。它會將模型的答案轉成小寫，只保留第一個詞 (中的字母)，然後與 <strong>標準標籤</strong>, 比較；這是模型看到問題之前，我們決定的正確答案。如果該詞不是五個標籤之一，或答案為空，就會計作 `invalid`。如果是另一個標籤，就會計作錯誤答案。
4. **寫明分母.** 請報告「20 題中答對 N 題」，絕不要只報百分比。如果你使用了 `--limit`，N 會較小。
5. **閱讀混淆矩陣.** 找出對角線以外最大的數字。
6. **手動檢查一個錯誤.** 如果有錯誤答案，指令碼 04 會列印每條路線的第一個錯誤答案。判斷它是 <em>模型錯誤</em>, 、一個 <em>可商榷的標籤</em> (（人也可能選擇模型所用的標籤）)，還是 <em>評分器問題</em>. 例如，答案「我認為這是一條設定問題」會被評為 `invalid` ，因為第一個詞是「我」。模型可能是對的，但評分器的判定很嚴格。
7. **查看延遲和用量.** 比較兩條路線的平均延遲和 Token 數。第一次呼叫包括登入，而工具問題會多用一次要求，因此要小心解讀這些數字。工具亦可能令模型偏離標籤判定工作：在我們的即時測試中，路線 2 有一個答案被評為 `invalid` ，因為模型在標籤判定問題中呼叫了 `lookup_lesson` ，並回答課程路徑，而非標籤。
8. **記錄結果.** 記錄分數及其分母、部署報告中的模型和版本、部署類型、日期，以及你對指示作出的任何改動。不要記錄你自己的執行結果中沒有列印的分數。本 README 刻意不包含任何分數。

請記住兩項限制。兩條路線相差一兩個答案，並不能說明哪條路線較好：20 條問題太少，而且模型每次的答案可能不同。此外，指令碼不會啟用追蹤或服務端評估。Foundry 提供這兩項功能。如果導師希望你嘗試，請使用虛構或已取得同意的資料，先移除個人資料，並保持測試規模小。此處不要使用模型作評分器，因為我們希望分數可以由你親自核對。

選做練習：

* 在不作任何改動的情況下，完整執行指令碼兩次。分數有變嗎？這對單次執行結果有甚麼啟示？
* 執行前，根據 [費用](#cost) 表格和你的價目表估算 Token 數和費用。一天後，將估算值與 Azure Cost Management 比較。
* 在 `LESSONS` 中的課堂加入一個關鍵字，讓 `foundry_common.py`能 `lookup_lesson` 找到你感興趣的主題。然後執行離線測試。

## 負責任地使用

* **你的文字會離開你的電腦.** 提示會傳送到雲端服務。只傳送虛構或已取得同意的文字，絕不要傳送機密或個人資料。此處的 20 條問題均為虛構內容。
* **20 條問題的分數並非基準測試.** 報告分數時，請附上分母、模型版本、部署類型、日期，以及你對指示作出的任何改動。
* **即使呼叫工具後，也要檢查模型的文字.** 工具會從固定表格傳回課堂路徑，但周圍的句子仍然是模型產生的。
* **技能是模型會遵從的文字.** 只使用你信任的技能，使用前閱讀每個檔案；除非你已檢查它們會執行甚麼，否則請關閉指令碼和批准提示 (請參閱 [使用前先檢查技能](#review-a-skill-before-you-use-it))。技能不會令答案正確：它亦可能增加 Token 數、費用和新的錯誤。
* **工具需要防護措施.** `lookup_lesson` 只接受一個簡短字串、讀取記憶體中的固定表格，而且絕不接觸檔案或網絡。格式錯誤的引數不會執行。只有在你願意執行模型傳送的任何引數時，才向模型提供工具。
* **檔案中不要放機密.** 指令碼使用 Microsoft Entra ID，而非金鑰。請勿將金鑰、Token 和 `.env` 檔案提交到 git。專案端點並非機密，但不要在公開問題中張貼。
* **共用費用和配額.** 所有能呼叫某個部署的人都會共用其配額和帳單。在課堂上執行指令碼 04 前，請先告知導師，並刪除你建立的內容。
* **最低權限原則.** 使用 Foundry User，絕不要共用 Owner 帳戶。
* **模型會退役.** 今天可用的部署，可能會在已公布的日期停止運作。在以某個模型為基礎進行開發前，請查看 [退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 。

如要進一步了解如何負責任地建構 AI，請參閱課程的 [AI 倫理課程](../../7-Ethics/README.md).

## 疑難排解

服務傳回錯誤時，指令碼會刻意只列印簡短說明。它們絕不會列印你的端點、要求內文或原始錯誤文字，而且說明最後會寫上「沒有嘗試其他模型、連線或端點。」

| 你看到的內容 | 代表甚麼 | 可以怎樣做 |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (或相同的 `FOUNDRY_MODEL_DEPLOYMENT`) | 此終端機缺少某項設定 | 請 [步驟 3](#step-3-set-two-environment-variables) 在同一個視窗中執行 |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | 虛擬環境未啟用，或安裝尚未完成 | 請重複 [步驟 1](#step-1-create-a-virtual-environment-and-install-the-packages) 並在此視窗中啟用環境 |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | 你的 Python 版本不在支援範圍內 | 使用 Python 3.11 至 3.14 建立虛擬環境 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 或 403，或找不到登入資料 | 請執行 `az login`，並請擁有者檢查你的角色，以及檢查是否有多餘的 `AZURE_` 變數 (步驟 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | 端點或部署名稱有誤 | 從入口網站重新複製兩者。名稱是部署的名稱，而非模型名稱 |
| `The service rejected the request (HTTP 400). ...` | 部署可能不存在、無法使用，或不適用於此呼叫。在我們的即時測試中，虛構的 `<connection-name>/<model-name>` 參照也得到相同回應 | 請向導師查詢，並確認其模型可與 Responses API 及工具搭配使用 |
| `Rate or quota limit (HTTP 429). ...` | 部署的配額已用盡 | 等一分鐘後再試，使用 `--limit 5`，或申請更多配額 |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | 要求未能取得回應 | 檢查網絡、任何 VPN 或 Proxy，以及專案端點 |
| 一則寫着 <em>連線</em> 而非 <em>部署</em> | 你將 `FOUNDRY_MODEL_DEPLOYMENT` 加到專案連線，但該連線不存在、無法使用或未獲允許 | 讀取 [`02_model_connections.md`](02_model_connections.md)。指令碼會停止，不會改用原生部署 |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | 查詢沒有取得可用答案。HTTP 404 表示你的專案沒有該名稱的部署。HTTP 401 或 403 表示你的帳戶可能沒有權限讀取部署 | 執行會繼續。若為 404，請檢查名稱。若為 401 或 403，請詢問導師。無論哪種情況，都請在入口網站檢查部署並記下結果 |
| `Stopped during <stage>.` | 指令碼 04 會指出停止的步驟，然後如上所述解釋原因 | 修正原因，然後重新執行 |
| `The skill folder failed the offline review, so no request was sent (N problems)` | 指令碼 05 在以下項目中發現問題 `skills/support-triage/`，例如名稱、連結或指令碼有所變更。沒有任何內容傳送至服務 | 閱讀列出的每項問題，修正檔案，或使用 `git checkout -- skills`還原。不要停用檢查 |
| `The model never called a skill tool, so the skill had no effect on this run.` | 模型只根據評分準則作答，這是允許的。技能只是可選用，並非強制 | 沒有任何問題。請將分數視為未使用技能的執行結果。再試一次，或閱讀問題，看看它是否符合技能說明 |
| `WARNING: could not delete the disposable agent '<name>' ...` | 清理失敗，因此代理程式可能仍然存在 | 請在 Foundry 入口網站刪除它。這個額外項目的代理程式名稱以 `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) 或 `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | 模型沒有使用工具作答 | 模型有時會這樣。重新執行並如實報告結果。從不呼叫工具的模型不適合這個實驗 |
| `N answers did not end normally: ...` | 服務提早停止部分答案，因此分數可能偏低 | 閱讀列出的原因，然後再試一次 |
| Agent Framework 會就工具宣告記錄通知 (路線 2) | 預期如此，請參閱 [如何閱讀輸出](#how-to-read-the-output) | 無需處理 |
| PowerShell 拒絕執行 `Activate.ps1` | 你的電腦限制了指令碼執行 | 直接從環境執行 Python： `.venv\Scripts\python.exe 01_first_response.py` |
| 首次啟動較慢 | 套件體積龐大 | 請稍候。在部分離線執行中，繁忙的 Windows 電腦每次啟動需時 30 至 60 秒。在我們的即時執行中，指令碼 01 總共約需 10 秒 |

## 我們測試了甚麼，以及沒有測試甚麼

| 項目 | 狀態 | 詳情 |
|---|---|---|
| 離線測試位於 `tests/` | <strong>已執行</strong> | 全部測試均在 Windows 上使用 Python 3.11、3.12、3.13 和 3.14 通過：在我們的實驗室環境中使用 3.13.14，其他版本則在由 `requirements.txt`建立的新虛擬環境中執行。測試會以模擬服務檢查要求格式、評分器、工具防護措施、清理程序，以及這份 README。有一項測試（與 Foundry Local 額外項目比較資料集）在該資料夾不存在時會略過 |
| 指令碼 01，第一個回應 | <strong>已完整執行</strong> | 於 2026-12-11 使用原生部署，對一個含 GlobalStandard gpt-5.4-mini 部署的 Foundry 專案進行一次即時執行：2 個要求、1 次模型呼叫，約 10 秒，回應狀態 `completed`。部署報告與該部署相符，而 `Model:` 行列印了部署名稱 |
| 第 2 部分中的清單 `02_model_connections.md` | <strong>已完整執行</strong> | 2 個唯讀要求。部署清單顯示我們的部署及其模型、版本和類型，而連線清單則為空。該帳戶擁有比 Foundry User 更廣泛的角色，因此這不能證明單憑 Foundry User 可讀取甚麼 |
| 指令碼 03，提示代理程式 | <strong>已完整執行</strong> | 6 個要求、3 次模型呼叫，約 24 秒 (建立代理程式約佔其中 11 秒)。已儲存的版本使用該部署，工具往返正常，代理程式已刪除，其後查詢亦確認沒有遺留我們的代理程式 |
| 指令碼 04，使用 `--limit 5` | **已執行 (冒煙測試)** | 18 個要求、14 次模型呼叫，約 36 秒。兩條路線都答對 5 題中的 4 題 |
| 指令碼 04，全部 20 條問題 | <strong>已完整執行</strong> | 49 個要求、45 次模型呼叫 (成本表列出最低值)，約 78 秒、約 12,400 個 tokens。路線 1 答對 20 題中的 18 題，路線 2 答對 20 題中的 17 題，另有一個 `invalid` 答案 (請參閱 [評估練習](#evaluation-exercise))。這只是一次執行：分數並不能顯示哪條路線較佳 |
| 指令碼 05，使用 `--limit 5` | **已執行 (冒煙測試)** | 於 2026-12-12 在 Python 3.13.14 上，對同類型部署進行一次即時執行，約 32 秒：13 次模型呼叫 (執行 A 中 5 次，執行 B 中 8 次) 加上部署查詢，其後專案的代理程式清單中沒有遺留任何項目。模型為 5 條問題中的 3 條載入技能。兩次執行都答對 5 題中的 4 題，並犯下相同錯誤，因此這次執行無法顯示技能是否有幫助。執行 B 使用 6,706 個輸入 tokens，執行 A 則為 624 個。指令碼 05 未有對全部 20 條問題 <strong>執行</strong> |
| 錯誤的部署名稱或虛構的連線參照 | <strong>已執行</strong> | 未知部署名稱會傳回 HTTP 404，而虛構的 `<connection-name>/<model-name>` 參照會傳回 HTTP 400 (找不到連線)。指令碼 01、03 和 04 均顯示以下訊息後停止： [疑難排解](#troubleshooting)。指令碼 03 仍然刪除了其代理程式，而指令碼 04 沒有嘗試路線 2 或其他模型 |
| 真實專案連線，以及 `02_model_connections.md` | <strong>未執行</strong> | 我們的專案沒有連線，因此只測試了虛構參照 |
| 僅具有 Foundry User 角色 | <strong>未核實</strong> | 我們用於即時執行的帳戶亦擁有更廣泛的角色。Microsoft Learn 的建議是 Foundry User 已足夠的唯一證據 |
| 格式錯誤的工具引數，即時 | <strong>未執行</strong> | 我們無法令真實模型傳送這些引數。離線測試會檢查它們絕不會執行工具 |
| HTTP 429 (配額) | <strong>未執行</strong> | 需要使用配額較低的部署 |
| 任何其他模型或部署類型 | <strong>未執行</strong> | 即時執行只使用一個部署 |
| 即時執行中模型的生命週期檢查 | <strong>已拒絕</strong> | 於 2026-12-11，課程的生命週期檢查 (`etc/model-preflight`) 拒絕將此部署用作長期樣本。Microsoft Learn 提供模型的退役日期 (2027-09-21) 但沒有棄用日期，而其政策將棄用階段（此後只有現有客戶可以使用模型）定於推出後 12 個月，即約 2027-03-17。這早於本課程要求的六個月期限。我們亦沒有查看部署的升級政策。因此這個額外項目不會指定供你部署的模型：請對你選擇的模型執行檢查 |
| 其他所有描述即時行為的內容 | <strong>未執行</strong> | 內容來自 Microsoft Learn 及已安裝套件的原始碼 |
| 在 Python 3.11、3.12 和 3.14 上對真實專案執行指令碼 | <strong>未執行</strong> | 我們在這些版本上執行了離線測試，但沒有執行指令碼。即時執行使用 Windows 上的 Python 3.13.14 |
| macOS 和 Linux | <strong>未執行</strong> | bash 命令由 PowerShell 命令改寫而成，尚未執行 |
| 入口網站步驟和角色名稱 | <strong>未執行</strong> | 內容根據我們閱讀 Microsoft Learn 的理解整理。我們沒有逐步操作入口網站，而且選單名稱會變動 |
| 較新的套件版本 | <strong>未執行</strong> | 有比 `requirements.txt`中指定版本更新的版本。只有在重新執行離線測試後才升級 |

## 執行離線測試

位於 `tests/` 不需要帳戶、登入或網絡。測試會在同一個程序中使用虛構認證和模擬服務，並檢查指令碼建立的每個要求：端點路徑、本文欄位、專案的 Responses 路由不會包含 `api-version`、工具結構描述及代理程式版本固定設定。測試亦會檢查評分器、工具防護措施和清理程序，以及這份 README 和 `02_model_connections.md` 與程式碼一致：其中引用的訊息、成本表、固定版本，以及第 2 部分的清單指令碼。

```text
python -m unittest discover -s tests
```

請在此資料夾中，並於虛擬環境啟用時執行。在我們的測試中，安靜的電腦約需 8 秒，極繁忙的電腦則需數分鐘，主要是因為 Python 載入大型套件。你應會在結尾看到 `OK` 。與 Foundry Local 額外項目的副本比較資料集的其中一項測試，會在該資料夾不存在時略過。

通過這些測試表示 <em>程式碼</em> 會建立我們預期的要求。這 <strong>並不</strong> 表示真實的 Foundry 服務會接受這些要求：上表的即時執行是獨立檢查，而且只涵蓋表中所述的內容。

## 此資料夾中的檔案

| 檔案 | 說明 |
|---|---|
| `README.md` | 本課 |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | 查詢部署，然後透過 Responses API 傳送一個提示 |
| [`02_model_connections.md`](02_model_connections.md) | 有關原生部署和專案連線的導師指南及唯讀學員練習 |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | 建立、呼叫並刪除一次性提示代理程式 |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | 透過兩條 Agent Framework 路線執行相同問題並比較結果 |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | 可選：使用及不使用純文字代理程式技能執行相同問題 |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | 技能資料夾的離線檢查 (只使用標準程式庫，不連接網絡)。指令碼 05 會在任何要求之前執行它 |
| [`skills/`](skills/support-triage/SKILL.md) | 指令碼 05 使用的技能： `support-triage/SKILL.md` 及 `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | 指令碼共用的輔助元件：指示、評分器、工具、錯誤訊息。它不會進行網絡呼叫 |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 條虛構問題及其標準標籤，與 Foundry Local 額外項目中的檔案相同 |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | 我們測試過的確切套件版本 |
| `tests/` | 離線測試 |

## 參考資料

* [設定 Microsoft Foundry 資源](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Microsoft Foundry 的角色型存取控制](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Foundry SDK 概覽](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Responses API 快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [提示代理程式快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [已連線模型](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework：Foundry 作為模型提供者](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework：Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework：代理程式技能](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python)，連結至公開的 Agent Skills 規格
* [配額](https://learn.microsoft.com/azure/foundry/how-to/quota) 及 [區域可用性](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [部署類型](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) 及 [佈建輸送量計費](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [計費概念](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [估算成本](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) 及 [管理成本](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [模型退役時間表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [安裝 Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## 下一步

* 閱讀 [`02_model_connections.md`](02_model_connections.md) 如果你略過了它。
* 了解自家電腦上的模型與之相比如何，請參閱 [Foundry Local](../X2-FoundryLocal/README.md).
* 閱讀課程的 [AI 倫理課堂](../../7-Ethics/README.md)，並保持評估練習中的習慣：報告分母、人手檢查一個錯誤，絕不要捏造分數。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->