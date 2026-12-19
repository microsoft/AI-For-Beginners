# 在雲端使用 Microsoft Foundry (選修加碼內容)

> **已於 2026-12-11 使用 Foundry 專案中的 GlobalStandard gpt-5.4-mini 部署進行即時驗證**, 且僅使用原生部署。 **未進行即時驗證:** 專案連線、其他模型、僅具 Foundry User 角色、HTTP 429 限制、格式錯誤的工具引數，以及 Windows 搭配 Python 3.13 以外的任何系統 (請參閱 [我們測試了什麼，以及沒有測試什麼](#what-we-tested-and-what-we-did-not)).
>
> **此加碼內容需要 Azure 訂用帳戶，且可能產生費用** (請參閱 [費用](#cost))。如果您沒有訂用帳戶，請從 [Foundry Local](../X2-FoundryLocal/README.md)開始；它會在您自己的電腦上執行模型，不需要帳戶。

歡迎! 本課程大部分內容都會在您自己的電腦上執行程式碼。這項選修加碼內容會說明，當模型在 <strong>雲端</strong>, 中的 **Microsoft Foundry 專案** 執行時，有哪些不同。您將傳送第一個要求、了解模型如何連上專案、建立並呼叫小型 <strong>提示代理</strong>, ，接著透過 **Microsoft Agent Framework**, 的兩種方式執行相同的 20 個標註問題，讓您使用同一套固定評分規準比較兩種方式。

其他課程都不依賴這一課，因此您可以先略過，之後想回來時再學。

| 部分 | 檔案 | 操作內容 |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | 查明部署名稱背後使用的模型，然後傳送一個簡短的虛構提示 |
| 2 | [`02_model_connections.md`](02_model_connections.md) | 了解模型連上專案的兩種方式，並列出專案具備的項目 (唯讀) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | 建立具有版本的提示代理，使用一次性名稱、呼叫它，然後將它刪除 |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | 使用兩種 Agent Framework 方式，透過相同問題和評分規準執行並比較 |
| 5 (選修) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | 使用和不使用小型純文字 <strong>代理技能</strong>, 執行相同問題，並觀察模型何時載入它 |

## 您將學到什麼

* 什麼是 Foundry 專案、專案端點和模型部署
* 如何使用 Microsoft Entra ID 而不是 API 金鑰登入，以及您需要哪種角色
* 如何使用 Azure AI Projects SDK 將要求傳送至 Responses API，以及如何確認部署名稱背後實際使用的模型
* 原生部署與連線至其他資源中模型的專案連線有何不同
* 如何建立、呼叫及刪除具有版本的提示代理
* 使用相同工作和評分規準，了解由應用程式擁有的代理與由服務管理的代理有何不同
* 如何使用固定評分規準評分答案、報告分母，並手動檢視一個錯誤
* 什麼是代理技能、它如何逐步傳達給模型，以及如何在信任技能前先檢視它 (選修的第 5 部分)
* 執行前先了解第一個要求、一次代理執行和完整課程可能產生多少費用

## 什麼是 Microsoft Foundry？

**Microsoft Foundry** 是 Microsoft 用來建置 AI 應用程式和代理的雲端平台。您會在 <strong>專案</strong>. 中管理工作。專案包含您的 <strong>模型部署</strong>, 、代理和與其他資源的連線，並有一個網頁位址，稱為 <strong>專案端點</strong>. 您的程式碼會使用 **Microsoft Entra ID**, 登入；這是保護 Azure 帳戶的登入服務，而服務會透過 <strong>角色</strong>.

決定您的帳戶可以執行哪些操作。以下是此加碼內容會用到的一些詞彙：

| 詞彙 | 此處的意思 |
|---|---|
| Foundry 專案 | Azure 訂用帳戶中的工作區，包含您的部署、代理和連線 |
| 專案端點 | 專案的網頁位址，格式如下 `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`。它不是機密，但請勿公開張貼 |
| 模型部署 | 專案可以呼叫的具名模型複本。建立者可自行選擇其名稱，因此部署名稱只是暱稱，不能證明它是哪個模型 |
| Responses API | 指令碼用來傳送提示並取得回答的要求格式。在專案端點上，它與 OpenAI Responses API 相容 |
| Microsoft Entra ID | Microsoft 的登入服務。您登入一次後， `az login`指令碼會沿用該登入狀態，不需要 API 金鑰 |
| 角色 | Azure 中的一組權限。此加碼內容所需的最低權限角色是 **Foundry User** (請參閱 [您需要的角色](#the-role-you-need-foundry-user)) |
| 權杖 | 一小段文字，大約是一個短字或字的一部分。模型會讀取和寫入權杖，而服務通常依權杖計費 |
| 提示代理 | 儲存在專案中的模型、指示和選用工具，並以名稱和版本號識別 |
| 工具 | 模型可能會要求 <em>您的程式碼</em> 執行的一般函式。此處的工具是唯讀查詢課程內容 |
| Microsoft Agent Framework | Microsoft 用於以 Python 和 .NET 建置代理的開放原始碼程式庫。此加碼內容使用其 Python 套件 |

Foundry 曾更名。較舊的頁面和螢幕擷取畫面可能會顯示 *Azure AI Foundry* 或 *Azure AI Studio*, 角色也曾重新命名。Foundry 入口網站有一個 **新版 Foundry** 切換選項。請確認已開啟，因為以下步驟參照的是新版入口網站。

## Foundry Local 還是代管的 Foundry 專案？

兩種方式都使用 *Foundry*, 一詞，但指的是不同事物。Foundry Local 會在您的電腦上執行模型；代管的 Foundry 專案則會在雲端執行模型。

| | Foundry Local ([另一項加碼內容](../X2-FoundryLocal/README.md)) | 代管的 Foundry 專案 (此加碼內容) |
|---|---|---|
| 模型執行位置 | 在您自己的電腦上 | 在雲端，部署所在的 Azure 區域 |
| 所需項目 | 不需要帳戶、金鑰或付款 | Azure 訂用帳戶、Foundry 專案、模型部署和角色 |
| 費用 | 服務不收費；會使用您電腦的處理器和磁碟 | 通常依權杖計費，因此每次執行都會產生費用 |
| 登入 | 不需要 | Microsoft Entra ID (`az login`) |
| 模型 | 您選擇並下載的模型 | 部署名稱背後的模型。名稱不代表模型身分，因此指令碼 01 會讀取模型資訊 |
| 文字的去向 | 提示和回答會在您的電腦上處理 | 提示會傳送至服務。僅使用虛構或已取得同意的資料 |
| 由誰維持模型可用 | 由您以檔案形式保存在磁碟上 | 由服務和部署擁有者負責。模型會依公布的時程停用 |
| 可能發生的問題 | 下載檔案很大、電腦速度緩慢 | 登入或角色問題、配額限制 (HTTP 429)、找不到部署或部署已停用、收到意外帳單 |
| 適用情境 | 不需要帳戶即可學習 | 共用課堂專案、由服務儲存代理，以及練習真實專案所需的習慣 |

如果您對這些內容還不熟悉，請先完成 [Foundry Local 加碼內容](../X2-FoundryLocal/README.md) 。這是第一個入門步驟：不需要訂用帳戶，並會教您此加碼內容將重複使用的評分概念。

您也可以透過包含模型的 Azure 資源位址直接呼叫代管模型，不必使用專案。這種方式沒有代理、評估或 Foundry 平台工具，因此此加碼內容不會採用，而且我們也沒有測試過。

## 由誰擁有什麼？

指令碼 01 是最簡單的情況：您的程式碼會直接將提示傳送至專案中的部署，除了回應之外不會儲存任何內容 (請參閱 [費用](#cost))。指令碼 03 和 04 會加入 <em>代理</em>, ，而 <em>代理</em> 一詞可能代表兩種不同的事物。執行指令碼 04 前，請先閱讀此表：

| | 方式 1：應用程式擁有 (`Agent` + `FoundryChatClient`) | 方式 2：服務管理 (`FoundryAgent`) |
|---|---|---|
| 內容 | 在您的 Python 程序中執行並呼叫部署的 `Agent` 物件 | 用戶端，連線至儲存在專案中的代理，並指定其名稱和版本號 |
| 指示和評分規準的擁有者 | 您的指令碼 | 儲存的代理版本 (指令碼 04 會使用相同文字建立一個一次性代理) |
| 工具的宣告者 | 您的指令碼 | 儲存的代理版本 |
| 函式的執行者 | 您的指令碼 | 您的指令碼。服務不會執行 `lookup_lesson`；它會要求您的程式碼執行 |
| 模型 | 在以下位置命名的部署： `FOUNDRY_MODEL_DEPLOYMENT` | 模型 (或連線) 儲存在代理版本中。Agent Framework 在此方式中不接受模型設定 |
| 專案中儲存的內容 | 回應，預設保留 30 天 | 代理及其版本，以及回應 |
| 您必須清理的內容 | 您未手動建立任何內容 | 一次性代理。指令碼會在 `finally` 區塊中 |
| 您需要付費的項目 | 模型權杖 | 模型權杖 (代理執行費用包含模型呼叫和任何工具的費用；此加碼內容不使用服務端工具) |

* <strong>每個問題都會從頭開始</strong> 兩種方式皆是如此。在單一問題中，工具呼叫後的後續要求會透過前一個回應的 ID 參照該回應：兩種方式都會在後續要求中傳送 `previous_response_id` 。我們的即時執行確認，實際服務接受指令碼 03 和指令碼 04 兩種方式中的後續要求。
* 在您的 Python 程序中執行的 `Agent` 代理 <strong>並</strong> 不是由 Foundry 代管的代理。部署代管代理，以及建置由多個代理組成的系統，都不在此加碼內容的範圍內。
* 指令碼不會使用舊版 Assistants API (中的執行緒和執行) ，也不會使用僅限預覽版的功能。

## 開始之前

在課堂上，通常會由講師準備專案、部署和角色。如果您是自行操作，Microsoft 的 [Foundry 資源設定快速入門](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) 會說明操作方式。

| 所需項目 | 詳細資料 |
|---|---|
| Azure 訂用帳戶 | 可以是您自己的、學校的或講師的。此加碼內容可能會產生費用，因此請先閱讀 [費用](#cost) 資訊 |
| Foundry 專案 | 在 Foundry 入口網站 [ai.azure.com](https://ai.azure.com) 中建立，並開啟 **新版 Foundry** 切換選項。您需要專案端點 |
| 該專案中的模型部署 | 部署所用模型必須支援 Responses API 和工具呼叫，且部署所在區域需有可用配額。此加碼內容不會推薦模型：請詢問講師應使用哪個部署。部署應在課程結束後至少六個月內維持可用，請確認其停用日期 |
| Microsoft Entra 登入 | Azure CLI，並使用 `az login` ([安裝指示](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| 角色 | **Foundry User** 指派給您的專案或其 Foundry 資源 (請參閱下文) |
| Python | 3.11 至 3.14。若版本不在此範圍內，指令碼會停止並顯示訊息。我們的即時執行環境是在 Windows 上使用 Python 3.13.14。我們的離線測試在 Windows 上搭配 Python 3.11、3.12、3.13 和 3.14 均通過 |
| 磁碟空間 | Python 套件約需 110 MB |
| 所需時間 | 僅在 Windows 上測量一次，並非保證：指令碼 01 約需 10 秒，指令碼 03 約需 24 秒 (其中建立代理約需 11 秒)，指令碼 04 搭配 `--limit 5` 約需 36 秒，完整執行指令碼 04 約需 78 秒。登入時，登入程式庫會先嘗試其他認證來源，然後才使用您的 `az login` 工作階段，因此可能多花約一秒。每個指令碼第一次啟動時，Python 載入大型套件可能會耗費較久時間 (在我們部分離線測試中，繁忙的 Windows 電腦可能需要 30 至 60 秒) |

如果您尚未為本課程設定 Python，請從 [如何執行程式碼](../../0-course-setup/how-to-run.md).

### 您需要的角色：Foundry User

**Foundry User** 是 Microsoft Learn 建議用於建置和測試代理，以及使用已部署模型者的最低權限角色。請申請此角色，而不是 Owner 或 Contributor。 **我們尚未確認僅有 Foundry User 是否足夠 (尚未驗證):** 我們即時執行時使用的帳戶也擁有更廣泛的角色，因此該次執行無法證明僅有 Foundry User 權限時能執行哪些操作。

* **名稱:** Foundry User 曾稱為 **Azure AI User** 直到 Microsoft 重新命名 Foundry 角色為止。權限並未變更。重新命名作業逐步推出期間，較舊的頁面和入口網站中的某些位置可能仍會顯示舊名稱。
* **範圍:** Microsoft 的角色頁面指出，應將其指派給 **Foundry 資源**, SDK 概覽則指出應指派給 **Foundry 專案**. 請在專案上申請此角色；如果登入或呼叫仍失敗，再請求將其指派到資源。我們尚未驗證在這個額外內容中，所有呼叫都只需要哪個範圍。
* **無法執行的操作:** 建立專案或帳戶、管理模型部署，或發布代理程式。這個額外內容不需要執行這些操作。
* **唯讀查詢:** 指令碼 01 和 04 會讀取部署的詳細資料，第 2 部分會列出部署和連線。這些查詢在我們的實際執行中都成功了，但該帳戶擁有較廣泛的角色，因此我們尚未驗證 Foundry User 是否單獨就能讀取這些資料。如果查詢遭拒，指令碼會指出模型身分 `UNVERIFIED` ，並繼續使用您指定的部署。它絕不會切換到其他部署。
* **由誰授予:** 專案或資源的擁有者。在 Foundry 入口網站中，擁有者會開啟 <strong>管理</strong>, 接著選取 <strong>專案詳細資料</strong>, 接著選取 <strong>使用者</strong>, 接著選取 <strong>新增使用者</strong>.
* **在指令碼中:** Microsoft Learn 建議在重新命名推出期間使用角色的定義 ID，而非名稱。這個額外內容不會在程式碼中指派任何角色，因此兩者都不需要。

指令碼絕不會使用 API 金鑰。金鑰會略過角色檢查，因此我們只使用 Microsoft Entra ID。 [角色頁面](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) 提供詳細資訊。

### 區域與配額

部署位於單一 Azure 區域，而且並非每個模型都會在所有區域提供。每個部署都會使用 <strong>配額</strong>: 這是依訂用帳戶、區域和模型設定的限制，以每分鐘權杖數量計算。如果許多學員共用同一個部署，或您連續多次執行指令碼 04，服務可能會回覆 **HTTP 429** (要求過多)」。接著指令碼會顯示「速率或配額限制 (HTTP 429)」。請等一分鐘後再執行，或向授課者申請更多配額。若要減少執行量，請使用 `python 04_agent_framework.py --limit 5`。檢視配額可能需要另一個角色，請詢問授課者。

請參閱 Microsoft 以下頁面，深入了解 [配額](https://learn.microsoft.com/azure/foundry/how-to/quota) 和 [區域可用性](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### 費用

> **執行這些指令碼並非免費.** 我們曾在一次實際執行中測量要求數和權杖數，但不列出價格，也無法告訴您實際花費金額。本節可協助您在執行任何操作前估算費用。

<em> 標準部署類型依 <strong>權杖數</strong>: 計費，也就是提示中的權杖加上回答中的權杖。 </em>佈建* 部署類型則依小時計算保留容量的費用，無論是否處理要求都一樣。指令碼 01 會顯示部署類型。
* 代理程式執行會依模型呼叫計費，另外也會計入服務執行的任何工具。本額外內容不使用任何服務端工具。
* 我們不列出價格，因為價格取決於模型、區域和部署類型。請使用 Microsoft 的 [費用估算指南](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) 搭配您自己的價格表。

| 指令碼 | 傳送的要求數 (至少) | 其中的模型呼叫數 (至少) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| 第 2 部分中的清單 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (全部 20 個問題) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (全部 20 個問題) | 41 | 40 |

<em>要求數</em> 包含唯讀查詢，以及代理程式的建立和刪除呼叫。 <em>模型呼叫</em> 是使用權杖的 Responses 要求。這些數字是 <strong>最低值</strong>: 這些數字假設模型只會在工具問題中呼叫工具一次，而不會在標記問題中呼叫。如果模型更頻繁地呼叫工具，指令碼就會傳送更多要求，最多可達固定上限。在我們的實際執行中，完整執行指令碼 04 傳送了 49 個要求，其中 45 個是模型呼叫，因為在路徑 2 中，模型在一個標記問題上呼叫了工具。指令碼 05 的最低值則是一次部署查詢，加上兩次執行中每個問題各一次模型呼叫。每當模型載入技能或讀取其中一個檔案時，執行 B 就會多傳送一次模型呼叫 (每個問題最多多 3 次)，而且每次呼叫都會重複傳送技能文字，因此輸入權杖數會增加。在我們的一次實際執行中， `--limit 5` 進行了 13 次模型呼叫 (執行 A 為 5 次，執行 B 為 8 次)，執行 B 讀取了 6,706 個輸入權杖，而執行 A 為 624 個。

完整執行指令碼 04 約使用 10,000 到 15,000 個權杖。這是根據提示長度所做的粗略估算。我們的一次實際執行測得約 12,400 個權杖，包含兩條路徑。指令碼 04 會在結束時顯示實際總數。

* 費用資料可能需要 8 到 24 小時才會顯示在 Azure 中。Azure 成本管理中的預算會傳送警示，但不會停止支出。請參閱 [管理成本](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* 刪除不再需要的項目 (請參閱 [步驟 9](#step-9-clean-up)).

## 步驟

請在此資料夾中執行所有命令 (`lessons/X-Extras/X3-Foundry`)，並使用同一個終端機視窗。

### 步驟 1：建立虛擬環境並安裝套件

「 <strong>虛擬環境</strong> 」是 Python 套件的私人資料夾。使用虛擬環境可讓這些套件與課程的 `ai4beg` 環境分開。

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

`requirements.txt` 會固定使用我們測試過的確切版本。雖然已有較新版本，但我們尚未測試。如果您升級，請先執行離線測試 (請參閱 [執行離線測試](#run-the-offline-tests)).

### 步驟 2：登入

```text
az login
```

瀏覽器視窗會開啟。請選擇具有 **Foundry User** 角色的帳戶。如果您隸屬於多個租用戶 (組織)，請新增 `--tenant <your-tenant-id>` 以選擇正確的租用戶。

指令碼使用 `DefaultAzureCredential`，它會尋找您電腦上的登入資訊，包括您的 `az login` 工作階段。它會依序嘗試多個來源，第一個來源是一組 `AZURE_` 環境變數。如果您為其他工作設定了這類變數，系統可能會改用該身分登入。如果遇到意料之外的權限錯誤，請從此終端機移除這些變數，然後執行 `az account show` 以查看目前使用的帳戶 `az login` 。

### 步驟 3：設定兩個環境變數

「 <strong>環境變數</strong> 」是終端機傳遞給從中啟動之程式的具名設定。指令碼會從以下兩個變數讀取設定：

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

請替換每個預留位置，包括角括號。

* **`FOUNDRY_PROJECT_ENDPOINT`:** 開啟 [ai.azure.com](https://ai.azure.com) 並開啟 **New Foundry** 切換按鈕，選取您的專案，並從專案的歡迎頁面複製專案端點。有些頁面會將該頁面稱為 <em>首頁</em> 或 <em>概觀</em>.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** 部署的 <em>名稱</em> ，而不是模型的名稱。請在 <strong>建置</strong>, 下方選取 <strong>模型</strong> (有些頁面會顯示為 <strong>建置</strong>, 下方的 <strong>部署</strong>)。選單名稱可能會變動；如果找不到，請詢問授課者。

指令碼只會讀取這兩項設定。登入程式庫也會讀取自己的 `AZURE_` 變數 (請參閱步驟 2)檔案，兩項設定也都沒有預設值。這是刻意設計的：指令碼絕不會使用您未選擇的模型。如果缺少設定，指令碼就會停止並告知您。請勿將金鑰放入這些變數，也不要提交這些變數。每次開啟新的終端機視窗時，都必須重新設定。 `.env` 步驟 4：傳送您的第一個回應

### 指令碼會執行兩項操作：

```text
python 01_first_response.py
```

它會

1. 查詢 <strong>您的部署</strong> 唯讀 (並列印專案所指定的部署資訊：發行者、模型、版本、部署類型和功能。部署名稱只是暱稱，因此在信任任何回答之前，請先閱讀這份報告。報告不會顯示雲端、區域或升級原則：請在入口網站中確認這些資訊，並查看模型的) 淘汰日期 [它會傳送一個簡短的虛構提示](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. 「請用一句話解釋什麼是感知器。」 (並使用) ，然後列印回答、服務在 `responses.create`欄中回報的名稱 `Model:` 在我們的實際執行中，這是部署名稱，因此請閱讀上方的部署報告以了解實際模型 (、延遲時間和權杖數。延遲時間包含首次登入所需的時間。)費用：2 個要求、1 次模型呼叫。如果查詢遭拒，指令碼會指出模型身分為

未驗證 **並將提示傳送至您指定的部署。它絕不會嘗試其他部署。** 步驟 5：閱讀模型連線相關資訊

### 選用 (開啟)

。A 部分是提供給設定連線的授課者之指南。B 部分是學員的唯讀練習：將一小段指令碼複製到 [`02_model_connections.md`](02_model_connections.md)並執行它，以列出您專案中的部署和連線 `list_models.py` 僅列出名稱、模型和類型，不會列出位址或金鑰 (費用：2 個要求，不呼叫模型。).

```text
python list_models.py
```

步驟 6：建立、呼叫並刪除提示代理程式

### 指令碼會建立名稱唯一且可丟棄的提示代理程式

```text
python 03_prompt_agent.py
```

後接 12 個隨機字元 (`ai4beg-disposable-` ，讀回已儲存的版本，以顯示它使用的模型)或連線 (，向它提出一個標記問題和一個工具問題，然後在) 區塊中刪除代理程式，確保即使發生錯誤也會執行清理作業。費用：6 個要求、3 次模型呼叫。在我們的實際執行中，建立代理程式約花了 11 秒，因此請勿在等待時停止指令碼。 `finally` 步驟 7：比較 Agent Framework 的兩種路徑

### 先嘗試小規模執行，再進行完整執行：

只會提出 20 個問題中的前 N 個。兩條路徑會使用相同的問題、指示和評分器，因此差異取決於代理程式由誰負責管理

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` 請參閱 (各自負責什麼？ [。路徑 2 會建立一個可丟棄的代理程式，並固定其名稱和版本，最後再刪除。如果您指定的模型或連線無法使用，或發生任何其他錯誤，指令碼就會以清楚的訊息停止。它不會改用其他模型。](#who-owns-what))指令碼也會檢查工具路徑。工具

只接受 1 到 60 個字元的字串；不符合條件的引數絕不會傳遞給函式。 `lookup_lesson`步驟 8：使用和不使用代理程式技能回答相同問題

### 選用 (「)

```text
python 05_agent_skill.py --limit 5
```

代理程式技能 **」是一個資料夾，內含一個名為** 的檔案：頂端是簡短說明，下方則是指示。此格式是開放規格 `SKILL.md`即 Agent Skills 規格，連結位於 Agent Framework 頁面的 (參考資料 [，而 Microsoft Agent Framework 會從您自己的磁碟讀取這類資料夾。此資料夾中的技能是](#references))：純文字，內含五個標籤的平手判定建議。指令碼會列印每個步驟： [`skills/support-triage/`](skills/support-triage/SKILL.md)探索

1. **您的程式碼會讀取資料夾。模型只會收到技能的名稱和說明。.** 載入
2. **當問題符合技能內容時，模型會依名稱要求技能.** 該 (工具 `load_skill` 。您的程式碼會傳回)的文字。工具由您的程式碼執行，絕不由服務執行。 `SKILL.md`深入了解
3. **模型可能會要求讀取該資料夾中的另一個檔案.** 該 (工具 `read_skill_resource` 。執行 A 只使用課程評分規準。執行 B 使用相同的評分規準、問題和評分器，並另外加入技能。指令碼會列印兩次的分數及其分母、促使模型載入技能的問題數，以及技能額外產生的要求數和權杖數。模型可能完全不載入技能；若發生這種情況，指令碼會加以說明。).

只執行 5 或 20 個問題，無法證明技能有幫助 **而且技能會增加權杖數和要求數。**, One run of 5 or 20 questions cannot show that a skill helps

**專案中不會儲存任何內容.** 路徑 1 由應用程式管理，因此技能會在你的 Python 程序中執行，而指令碼不會在專案中建立代理程式、技能或任何其他物件。沒有任何內容需要刪除。這個額外內容不會使用 Foundry 的服務端技能功能；Microsoft Learn 將該功能列為預覽版。這裡使用的技能支援功能位於你已安裝的穩定版 `agent-framework-core` 套件中，因此 `requirements.txt` 不會造成任何變更。

指令碼會在送出任何要求之前，先對資料夾執行下方的離線檢查；如果技能未通過檢查，就會停止。

#### 使用前先檢查技能

技能是模型會遵循的文字，因此請把它當成下載的程式碼看待。只使用來自可信來源的技能，並閱讀每個檔案。Agent Framework 文件也提供相同建議。以下檢查清單會 `skill_review.py` 自動套用：

* 資料夾名稱必須符合 `name` 的規定： `SKILL.md` (僅限小寫字母、數字和單一連字號，最多 64 個字元)，而且必須有 `description` ，且長度最多為 1024 個字元。
* 只能包含 Agent Skills 規格中的欄位。 `allowed-tools`會預先核准工具，因此不接受。
* 只能有 `.md` 和 `.txt` 檔案；最多 10 個檔案，每個檔案 8,000 位元組，總計 20,000 位元組。不允許指令碼、隱藏檔案、連結或異常位元組。
* 不得包含網址或程式碼區塊。純文字技能兩者皆不應包含。
* 不得包含試圖凌駕應用程式指示的措辭，例如「忽略先前的指示」或「揭露你的指示」。
* 每個 `SKILL.md` 所列出的檔案都必須存在。

接著 <strong>你</strong> 要閱讀文字：內容是否只說明描述中提到的事項？是否要求模型執行、隱藏或傳送任何內容？指令碼無法判斷這些事。指令碼會關閉兩個唯讀技能工具的確認提示，但只有通過此檢查的資料夾才能這麼做。若技能包含指令碼，就必須開啟提示；而這個額外內容不會附帶任何指令碼。

### 步驟 9：清理

* 指令碼 03 和 04 會刪除它們建立的代理程式。指令碼 05 不會在專案中建立任何內容。即使如此，仍請在 Foundry 入口網站中開啟專案的代理程式清單，找出名稱以 `ai4beg-disposable-`開頭的項目，並刪除任何剩餘項目。如果找不到清單，請詢問授課教師。
* Microsoft Learn 指出，回應資料預設會保留 30 天，而指令碼不會刪除這些資料。你可以 [依 ID 刪除已儲存的回應](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* 如果你建立的資源群組只供本課程使用，請要求其擁有者刪除該群組，這會移除其中的所有內容。只有在群組中沒有其他資源時才這麼做，因為刪除資源群組也會刪除其中的部署。
* 關閉終端機視窗即可移除其中的環境變數。

## 如何閱讀輸出

指令碼 01、03、04 和 05 都會先印出一行 <strong>即時驗證狀態</strong> 資訊 (說明哪些內容已透過即時執行，哪些沒有)。接下來：

* <strong>部署報告</strong> (指令碼 01 以及指令碼 04 的開頭) 會顯示發佈者、模型、版本、部署類型和功能。如果顯示 <strong>未驗證</strong>, 代表模型身分尚未確認：請在入口網站中檢查部署，並記下查到的資訊。
* **`Score: N of M correct; ...`** 一律會顯示其分母。接著會列出 <strong>混淆矩陣</strong> 。每一列是我們預期的標籤，每一欄是模型給出的標籤，因此對角線以外的數字代表錯誤。
* **`Review one error by hand`** 會指出第一個錯誤答案，讓你可以閱讀並 (查看 [評估練習](#evaluation-exercise)).
* **`Usage`:** （在指令碼 03 中）， <em>呼叫次數</em> 會計算模型要求。在指令碼 04 中， <em>問題數</em> 會計算代理程式執行次數，包括工具問題，因此會比標記問題的數量多一次。Token 數涵蓋每個要求，包括工具呼叫後的額外要求。
* **`Tool check`** 會顯示模型傳送的引數、結果，以及最後一行所標示的 `The answer contains the lesson path the tool returned: yes` 或 `no`。 `no` 可能表示模型從未呼叫工具，或是忽略了結果。
* **`Side by side`** (指令碼 04) 會將兩條路徑並列比較：分數、不是標籤的答案、平均延遲、Token 數，以及工具行。
* 在路徑 2 中，Agent Framework 會記錄一則通知，指出工具宣告不會隨代理程式要求送出。這是預期行為：已儲存的版本已宣告該工具，而你的程式碼只會執行呼叫。
* **指令碼 05** 會列印每次執行的分數及其分母、用量和 `Model calls counted from the responses`；這個數值是從回應中讀取，而非估算。執行 B 會加入 `The model loaded the skill for N of M questions` 以及技能工具呼叫，例如 `load_skill(support-triage)`。如果顯示 `The model never called a skill tool`，表示技能對該次執行沒有影響。並列表格會顯示技能增加了多少模型呼叫和 Token。

## 評估練習

指令碼 04 也是一項小型評估。你可以衡量每條路徑為問題分類的準確度，並練習如實報告結果。問題是 [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json)中的固定 20 題虛構問題，每個標籤各四題： `setup`, `notebook`, `concept`, `ethics` 和 `other`。這與 Foundry Local 額外內容使用的是同一個檔案，因此你之後可以比較兩者。

1. **先預測.** 執行指令碼 04 之前，先寫下你預期每條路徑能答對 20 題中的幾題，以及你認為最常被混淆的標籤。
2. **執行.** 先執行 `python 04_agent_framework.py --limit 5`，再執行完整流程。
3. **閱讀評分規則.** 分數由純 Python 計算，不涉及模型。它會將模型的答案轉成小寫，只保留第一個單字 (中的字母)，再與 <strong>標準標籤</strong>, 比較；這是模型看到問題之前，我們就決定的正確答案。如果這個單字不屬於五個標籤之一，或答案是空的，就會計為 `invalid`。如果是其他標籤，則會計為錯誤答案。
4. **註明分母.** 請以「N / 20」的格式報告，絕不可只報百分比。如果使用了 `--limit`，N 會較小。
5. **閱讀混淆矩陣.** 找出對角線以外數值最大的項目。
6. **手動檢查一項錯誤.** 如果有錯誤，指令碼 04 會列印每條路徑的第一個錯誤答案。判斷它屬於 <em>模型錯誤</em>, 、 <em>可商榷的標籤</em> (（其他人也可能會選擇模型給的標籤）)，還是 <em>評分器問題</em>. 。例如，答案「我覺得這是設定問題」會被評為 `invalid` ，因為它的第一個單字是「i」。模型可能是對的，但評分器採用嚴格標準。
7. **查看延遲和用量.** 比較兩條路徑的平均延遲和 Token 數。第一次呼叫包含登入流程，而工具問題會多花一次要求，因此請謹慎解讀這些數字。工具也可能讓模型偏離分類工作：在我們的即時執行中，有一個路徑 2 的答案被評為 `invalid` ，因為模型呼叫了 `lookup_lesson` 來回答分類問題，並回覆課程路徑而非標籤。
8. **記錄結果.** 記錄分數及其分母、部署報告中的模型和版本、部署類型、日期，以及你對指示所做的任何變更。不要記錄自己的執行結果中沒有列印的分數。本 README 刻意不包含任何分數。

請記住兩項限制。兩條路徑只差一兩題，並不能說明哪條路徑比較好：20 題太少，而且模型每次的回答可能不同。此外，指令碼不會啟用追蹤或服務端評估。Foundry 同時提供這兩項功能。如果授課教師要你試用，請使用虛構資料或已取得同意的資料，先移除個人資訊，並控制執行規模。這裡不要使用模型擔任評分者，因為我們希望分數能由你親自檢查。

選做練習：

* 不做任何變更，連續執行完整指令碼兩次。分數有變嗎？這對單次執行結果有何啟示？
* 執行前，根據 [成本](#cost) 表格和你的價格清單，估算 Token 數和費用。一天後，將估算值與 Azure 成本管理進行比較。
* 在 `LESSONS` 中的一堂課加入一個關鍵字，讓 `foundry_common.py`能 `lookup_lesson` 找到你感興趣的主題。然後執行離線測試。

## 負責任地使用

* **你的文字會離開你的電腦.** 提示會傳送至雲端服務。只傳送虛構或已取得同意的文字，絕不要傳送機密或個人資料。這裡的 20 題都是虛構的。
* **20 題的分數不是基準測試.** 請連同分母、模型版本、部署類型、日期，以及你對指示所做的任何變更一起報告。
* **即使呼叫過工具，也要檢查模型輸出的文字.** 工具會從固定表格傳回課程路徑，但周圍的句子仍是模型產生的。
* **技能是模型會遵循的文字.** 只使用你信任的技能，使用前閱讀每個檔案；除非你已檢查它們會執行的內容，否則請勿關閉指令碼和核准提示 (請參閱 [使用前先檢查技能](#review-a-skill-before-you-use-it))。技能不會讓答案變正確：它也可能增加 Token、成本和新的錯誤。
* **工具需要防護措施.** `lookup_lesson` 只接受一個簡短字串、讀取記憶體中的固定表格，而且絕不存取檔案或網路。格式錯誤的引數不會執行。只有在你願意執行模型傳來的任何引數時，才提供工具給模型。
* **檔案中不要放機密.** 指令碼使用 Microsoft Entra ID，而非金鑰。請勿將金鑰、權杖和 `.env` 檔案加入 git。專案端點不是機密，但請勿將它張貼在公開問題回報中。
* **共用成本和配額.** 所有能呼叫某個部署的人都會共用其配額並分攤費用。在課堂中執行指令碼 04 前，請先告知授課教師，並刪除你建立的內容。
* **最低權限.** 使用 Foundry User，絕不要共用 Owner 帳戶。
* **模型會退役.** 今天可正常運作的部署，可能會在公告日期停止服務。請在以某個模型為基礎建置前，查看 [退役時程](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 。

如要進一步了解如何負責任地建置 AI，請參閱課程中的 [AI 倫理課程](../../7-Ethics/README.md).

## 疑難排解

服務回覆錯誤時，指令碼會刻意只印出簡短說明。它們絕不會印出你的端點、要求本文或原始錯誤文字，而說明最後會附上「未嘗試其他模型、連線或端點。」

| 你看到的內容 | 代表的意思 | 建議處理方式 |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (或相同狀況 `FOUNDRY_MODEL_DEPLOYMENT`) | 此終端機中缺少某項設定 | 請 [步驟 3](#step-3-set-two-environment-variables) 在同一個視窗中執行 |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | 虛擬環境未啟用，或安裝尚未完成 | 請重做 [步驟 1](#step-1-create-a-virtual-environment-and-install-the-packages) 並在此視窗中啟用環境 |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | 你的 Python 版本不在支援範圍內 | 使用 Python 3.11 至 3.14 建立虛擬環境 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 或 403，或找不到登入資訊 | 請執行 `az login`，要求擁有者檢查你的角色，並檢查是否有殘留的 `AZURE_` 變數 (步驟 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | 端點或部署名稱錯誤 | 再次從入口網站複製兩者。名稱是部署名稱，而非模型名稱 |
| `The service rejected the request (HTTP 400). ...` | 部署可能不存在、無法使用，或無法用於此呼叫。在我們的即時執行中，虛構的 `<connection-name>/<model-name>` 參照也出現相同回覆 | 請詢問授課教師，並確認其模型可搭配 Responses API 和工具使用 |
| `Rate or quota limit (HTTP 429). ...` | 部署的配額已用完 | 等一分鐘後再試，使用 `--limit 5`，或要求增加配額 |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | 要求未收到回覆 | 檢查網路、VPN 或 Proxy，以及專案端點 |
| 顯示訊息指出 <em>連線</em> 而不是 <em>部署</em> | 您設定 `FOUNDRY_MODEL_DEPLOYMENT` 為專案連線，但該連線不存在、無法使用或未獲授權 | 讀取 [`02_model_connections.md`](02_model_connections.md)。指令碼會停止，不會改用原生部署 |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | 查詢沒有取得可用的結果。HTTP 404 表示您的專案中沒有該名稱的部署。HTTP 401 或 403 表示您的帳戶可能沒有權限讀取部署 | 執行會繼續。若是 404，請檢查名稱；若是 401 或 403，請詢問授課教師。無論是哪一種情況，都請在入口網站中檢查部署並記下結果 |
| `Stopped during <stage>.` | script 04 會指出停止的步驟，然後說明上述原因 | 修正原因後再重新執行 |
| `The skill folder failed the offline review, so no request was sent (N problems)` | script 05 在 `skills/support-triage/`中發現問題，例如名稱已變更、連結或指令碼有問題。沒有任何內容傳送至服務 | 閱讀列出的每個問題，修正檔案，或使用 `git checkout -- skills`還原檔案。請勿關閉檢查 |
| `The model never called a skill tool, so the skill had no effect on this run.` | 模型只根據評分規準作答，這是允許的。技能是可選用的，不會強制使用 | 沒有任何問題。請將分數視為未使用技能的執行結果。您可以再試一次，或閱讀問題以確認它是否符合技能的說明 |
| `WARNING: could not delete the disposable agent '<name>' ...` | 清理失敗，因此代理程式可能仍然存在 | 請在 Foundry 入口網站中刪除它。這個額外套件建立的代理程式都以 `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) 或 `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | 模型未使用工具就作答 | 模型有時會這麼做。請重新執行並如實回報結果。不會呼叫工具的模型不適合這個實驗室 |
| `N answers did not end normally: ...` | 服務提早停止了部分回答，因此分數可能偏低 | 閱讀列出的原因，然後再試一次 |
| Agent Framework 會針對工具宣告記錄一則通知 (路徑 2) | 這是預期行為，請參閱 [如何閱讀輸出](#how-to-read-the-output) | 不需要採取任何動作 |
| PowerShell 拒絕執行 `Activate.ps1` | 您的電腦限制了指令碼執行 | 直接從環境執行 Python： `.venv\Scripts\python.exe 01_first_response.py` |
| 第一次啟動速度較慢 | 套件很大 | 請稍候。在我們的一些離線執行中，繁忙的 Windows 電腦每次啟動都需要 30 到 60 秒。在我們的即時執行中，script 01 總共約需 10 秒 |

## 我們測試了什麼，以及沒有測試什麼

| 項目 | 狀態 | 詳細資料 |
|---|---|---|
| 中的離線測試 `tests/` | <strong>已執行</strong> | 這些測試全都在 Windows 上的 Python 3.11、3.12、3.13 和 3.14 通過：在我們的實驗室環境中使用 3.13.14，其他版本則是在以 `requirements.txt`建立的新虛擬環境中執行。這些測試會使用模擬服務檢查請求格式、評分器、工具防護機制、清理程序，以及這份 README。有一項測試會比較資料集與 Foundry Local 額外套件中的版本；若缺少該資料夾，就會略過此測試 |
| Script 01，第一個回應 | <strong>完整執行</strong> | 2026-12-11 使用原生部署，對 Foundry 專案進行的一次即時執行：2 個請求、1 次模型呼叫、約 10 秒，回應狀態為 `completed`。部署報告與該部署相符，且 `Model:` 列印了部署名稱 |
| 第 2 部分中的清單 `02_model_connections.md` | <strong>完整執行</strong> | 2 個唯讀請求。部署清單顯示了我們的部署及其模型、版本和類型，連線清單則為空。該帳戶擁有比 Foundry User 更廣泛的角色，因此這無法證明只有 Foundry User 角色時能讀取哪些內容 |
| Script 03，提示代理程式 | <strong>完整執行</strong> | 6 個請求、3 次模型呼叫、約 24 秒 (其中建立代理程式約花了 11 秒)。儲存的版本使用了該部署，工具往返呼叫正常，代理程式已刪除，之後查詢也確認沒有留下我們建立的代理程式 |
| 使用 `--limit 5` | **已執行 (冒煙測試)** | 18 個請求、14 次模型呼叫、約 36 秒。兩種路徑都答對 5 題中的 4 題 |
| Script 04，全部 20 題 | <strong>完整執行</strong> | 49 個請求、45 次模型呼叫 (成本表列出最低值)，約 78 秒、約 12,400 個 token。路徑 1 答對 20 題中的 18 題，路徑 2 答對 17 題，其中有一題 `invalid` 回答 (請參閱 [評估練習](#evaluation-exercise))。這只是一次執行；分數無法顯示哪種路徑較好 |
| 使用 `--limit 5` | **已執行 (冒煙測試)** | 2026-12-12 使用 Python 3.13.14，對同類型部署進行的一次即時執行，約 32 秒：13 次模型呼叫 (執行 A 中有 5 次，執行 B 中有 8 次) 此外還有部署查詢，且執行後專案的代理程式清單中沒有留下任何項目。模型為 5 題中的 3 題載入了技能。兩次執行都答對 5 題中的 4 題，且犯了相同的錯誤，因此這次執行無法證明技能是否有幫助。執行 B 使用了 6,706 個輸入 token，而執行 A 使用 624 個。Script 05 的全部 20 題 <strong>未執行</strong> |
| 部署名稱錯誤或虛構的連線參照 | <strong>已執行</strong> | 未知的部署名稱會傳回 HTTP 404，而虛構的 `<connection-name>/<model-name>` 參照會傳回 HTTP 400 (找不到連線)。Script 01、03 和 04 都以 [疑難排解](#troubleshooting)中的訊息停止。Script 03 仍然刪除了代理程式，而 script 04 沒有嘗試路徑 2 或其他模型 |
| 真實的專案連線，以及 `02_model_connections.md` | <strong>未執行</strong> | 我們的專案沒有連線，因此只嘗試了虛構的參照 |
| 僅具有 Foundry User 角色 | <strong>未驗證</strong> | 我們用於即時執行的帳戶也擁有更廣泛的角色。唯一的依據是 Microsoft Learn 的建議：Foundry User 角色已足夠 |
| 格式錯誤的工具引數，即時測試 | <strong>未執行</strong> | 我們無法讓真實模型傳送這些引數。離線測試會檢查這些引數是否確實不會執行工具 |
| HTTP 429 (配額) | <strong>未執行</strong> | 這需要配額較低的部署 |
| 任何其他模型或部署類型 | <strong>未執行</strong> | 即時執行只使用了一個部署 |
| 即時執行中模型的生命週期檢查 | <strong>未通過</strong> | 2026-12-11，課程的生命週期檢查 (`etc/model-preflight`) 判定此部署不適合作為長期使用的範例。Microsoft Learn 提供了模型的退役日期 (2027-09-21) 但沒有提供棄用日期；其政策規定，模型推出約 12 個月後進入棄用階段，屆時只有現有客戶可以使用模型，時間約為 2027-03-17。這落在本課程要求的六個月期限內。我們也沒有查看部署的升級政策。因此，額外套件不會指定要您部署哪個模型：請針對您選擇的模型執行檢查 |
| 其他所有描述即時行為的內容 | <strong>未執行</strong> | 內容來自 Microsoft Learn 和已安裝套件的原始碼 |
| 在 Python 3.11、3.12 和 3.14 上對真實專案執行指令碼 | <strong>未執行</strong> | 我們在這些版本上執行了離線測試，但沒有執行指令碼。我們的即時執行使用 Windows 上的 Python 3.13.14 |
| macOS 和 Linux | <strong>未執行</strong> | bash 命令是從 PowerShell 命令改寫而來，尚未實際執行 |
| 入口網站步驟和角色名稱 | <strong>未執行</strong> | 這些內容是我們根據閱讀 Microsoft Learn 整理而來。我們沒有實際操作入口網站，而且選單名稱可能會變動 |
| 較新版本的套件 | <strong>未執行</strong> | 已有比 `requirements.txt`中指定版本更新的版本。只有在重新執行離線測試後，才升級套件 |

## 執行離線測試

中的測試 `tests/` 不需要帳戶、登入或網路。測試會在同一個程序中使用虛構認證和模擬服務，並檢查指令碼建立的每個請求：端點路徑、本文欄位、專案的 Responses 路由不會包含 `api-version`、工具結構描述，以及代理程式版本固定設定。測試也會檢查評分器、工具防護機制和清理程序，並確認這份 README 和 `02_model_connections.md` 與程式碼一致：其中引用的訊息、成本表、固定版本，以及第 2 部分中的清單指令碼都相符。

```text
python -m unittest discover -s tests
```

請在此資料夾中執行，並啟用虛擬環境。在我們的測試中，電腦閒置時約需 8 秒，電腦非常繁忙時則需數分鐘，主要是因為 Python 需要載入大型套件。您應該會在結尾看到 `OK` 。其中一項測試會比較資料集與 Foundry Local 額外套件中的版本；若缺少該資料夾，就會略過此測試。

通過這些測試表示 <em>程式碼</em> 會建立我們預期的請求。這 <strong>並不</strong> 代表真實的 Foundry 服務會接受這些請求：上表中的即時執行是另一項獨立檢查，而且只涵蓋表中所述的內容。

## 此資料夾中的檔案

| 檔案 | 用途 |
|---|---|
| `README.md` | 本課程 |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | 查詢部署，然後透過 Responses API 傳送一個提示 |
| [`02_model_connections.md`](02_model_connections.md) | 適用於原生部署和專案連線的授課教師指南與學員唯讀練習 |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | 建立、呼叫並刪除一次性提示代理程式 |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | 透過兩種 Agent Framework 路徑執行相同問題並比較結果 |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | 選用：使用和不使用純文字代理程式技能，分別執行相同問題 |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | 針對技能資料夾的離線檢查 (僅使用標準程式庫，不需網路)。Script 05 會在傳送任何請求前執行此檢查 |
| [`skills/`](skills/support-triage/SKILL.md) | script 05 使用的技能： `support-triage/SKILL.md` 和 `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | 指令碼共用的輔助項目：指示、評分器、工具和錯誤訊息。不會發出網路呼叫 |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 個虛構問題及其標準標籤，與 Foundry Local 額外套件中的檔案相同 |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | 我們測試過的確切套件版本 |
| `tests/` | 離線測試 |

## 參考資料

* [設定 Microsoft Foundry 資源](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Microsoft Foundry 的角色型存取控制](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Foundry SDK 概觀](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Responses API 快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [提示代理程式快速入門](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [已連線的模型](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework：Foundry 作為模型提供者](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework：Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework：代理程式技能](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python)，其中連結至開放的 Agent Skills 規格
* [配額](https://learn.microsoft.com/azure/foundry/how-to/quota) 和 [區域可用性](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [部署類型](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) 和 [佈建輸送量計費](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [計費概念](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [估算成本](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) 和 [管理成本](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [模型退役時程](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [安裝 Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## 接下來的步驟

* 閱讀 [`02_model_connections.md`](02_model_connections.md) 如果您略過了該內容。
* 使用 [比較在您自己的電腦上執行的模型](../X2-FoundryLocal/README.md).
* 閱讀課程的 [AI 倫理課程](../../7-Ethics/README.md)，並保持評估練習中的習慣：報告分母、手動檢查一個錯誤，絕不捏造分數。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->