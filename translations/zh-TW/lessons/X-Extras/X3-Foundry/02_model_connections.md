# 模型連線：原生部署，還是連線至其他模型？

> **已使用含有 GlobalStandard gpt-5.4-mini 部署的 Foundry 專案進行即時驗證，日期為 2026-12-11**, 僅適用於 B 部分：清單指令碼已實際執行一次。 **未經即時驗證:** A 部分 (講師指南和入口網站步驟)、實際的專案連線，以及唯一角色為 Foundry User。請參閱 [README.md](README.md) 以取得整份補充指南的內容，並查看本指南末尾，了解哪些項目仍未驗證。

歡迎! 此資料夾中的每個實驗都會將文字傳送至 <strong>模型</strong> 在雲端執行。你的程式碼不會寫「使用這個模型檔案」。它會指定 Foundry 專案中現有的項目，而專案會處理其餘事項。本指南說明你可以使用的兩種名稱，並協助你判斷哪一種適合課堂使用。

本指南分為兩個部分：

* **A 部分** 適用於 <em>講師</em>: 也就是準備 Foundry 專案，並決定課堂可以使用哪些模型的人。
* **B 部分** 適用於 <em>學員</em>: 這是一個簡短的 <strong>唯讀</strong> 練習。它會列出專案中的內容，讓你辨別這兩種名稱。它不會變更任何內容。

你可以不做 A 部分，直接閱讀 B 部分；而且不需要執行任何指令碼，也能從本頁了解相關內容。

## 模型進入程式碼的兩種方式

本指南會使用以下幾個詞：

| 詞語 | 本文中的意思 |
|---|---|
| <strong>部署</strong> | 在專案的 Foundry 資源中，已命名且可供使用的模型複本。你的程式碼會使用部署的 <em>名稱</em>, 這是他人選定的名稱，而非模型本身的名稱 |
| <strong>連線</strong> | 儲存在專案中、指向外部項目的連結，例如已部署在另一個 Foundry 資源、Azure OpenAI 資源或閘道後方的模型。專案會保存位址和登入資訊，因此你的程式碼不會 |
| <strong>範圍</strong> | 可使用連線的對象：僅限單一專案 (<em>專案範圍</em>)，或同一資源中的所有專案 (<em>資源範圍</em>) |
| <strong>後端</strong> | 實際在名稱背後執行模型的服務 |
| <strong>閘道</strong> | 位於一個或多個後端之前，並提供單一位址的服務。Azure API Management 就是一個例子 |
| <strong>別名</strong> | 閘道為其路由至的模型指定的名稱。對於別名，閘道會決定由哪個後端回應 |
| <strong>受控識別</strong> | Azure 提供給專案的識別，讓專案無須密碼或金鑰即可呼叫其他 Azure 服務 |
| <strong>唯讀</strong> | 讀取資訊，不做任何變更 |

本補充指南會並列說明兩種方式：

| | 原生部署 | 專案連線 |
|---|---|---|
| 內容 | 部署在專案 Foundry 資源中的模型 | 連至已部署在其他位置的模型的連結 |
| 你在以下項目中設定的內容 `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`。如果是閘道， `<model-name>` 則是為連線選取的別名 |
| `01_first_response.py` | 查詢部署 (唯讀)，列印其模型、版本和部署類型，接著提出一個問題 | 列印提示訊息、略過查詢，並仍然提出問題。如果服務拒絕請求，指令碼就會以該回應停止 |
| `03_prompt_agent.py` 和 `04_agent_framework.py` | 將名稱儲存在代理程式中，再讀取該名稱：「使用模型部署『...』」 | 將參照資料儲存在代理程式中，再讀取該資料：「使用專案連線『...』」 (模型『...』)" |
| 誰負責模型的整個生命週期 | Foundry 資源的擁有者 | 目標端的擁有者，可能是其他個人或團隊 |
| 哪些項目可能在你毫無操作的情況下變更 | 配額和模型的退役日期 | 除了這兩項之外，還包括輪替金鑰、撤銷權限、刪除部署，或別名改為指向其他模型 |

Learn 將第二種方式稱為 <em>連線模型</em> (過去稱為 <em>管理員連線模型</em>)。還有其他類型的連線，例如連至搜尋服務的連線，與本指南無關。

## A 部分：講師指南

告訴課堂使用連線之前，請先閱讀本部分。如果你只想了解原生方式，請跳至 B 部分。

### A1. 從原生部署開始

除非有理由不這麼做，否則請使用原生部署。當你需要的模型 <em>已經</em> 部署在其他位置時，例如組織已在執行的 Azure OpenAI 資源中，或在組織控管的閘道後方，連線才值得額外投入心力。原生部署較簡單，而且你可以掌控其整個生命週期。

### A2. 建立連線 (僅限講師)

<strong>學員指令碼絕不可建立或變更連線</strong>, 課堂筆記本也絕不可設定共用基礎結構。連線應由負責專案和目標端的人員建立。請在 Foundry 入口網站中建立連線 (選單名稱可能會變動；若你的選單不同，請依照參考資料中的 Learn 頁面操作):

1. 登入 <https://ai.azure.com> 並確認 **New Foundry** 切換開關已開啟。
2. 開啟專案並選擇 <strong>連線</strong>. (**模型 > 連線** 會顯示模型連線。)
3. 選擇 <strong>新增連線</strong>, 接著選擇 <strong>模型</strong>.
4. 選擇來源。對課堂而言， **Microsoft Foundry**, **Azure OpenAI** 和 **AI Gateway** 是本指南涵蓋的來源。 **OpenAI** 來源 (是相容 OpenAI 的位址和金鑰) 以及 **Serverless Model (預覽版)** 來源在此並非預設選項。
5. 選擇 <strong>最小範圍</strong>. 使用 <em>專案範圍</em>, 讓只有課堂所用的專案可以使用連線。 <em>資源範圍</em> 連線則可供該資源中的每個專案使用，其中可能包括其他課堂。
6. 選取 **課堂所需的模型或別名.** Learn 要求「至少一個支援代理程式通訊協定和工具的模型或別名」。對本補充指南而言，這表示必須支援 Responses 通訊協定和工具 (函式) 呼叫。
7. 授予專案的受控識別存取目標端的權限。請向目標端擁有者索取 <strong>僅允許呼叫模型的最低權限角色</strong>, 絕不可使用 Owner 或 Contributor。Learn 頁面沒有指定此步驟要使用哪個角色，因此本指南也不會指定。

如果可以選擇，請優先使用 Microsoft Entra ID (也就是專案的受控識別) 而非金鑰。金鑰會略過角色檢查，並多出一項需要保護的祕密。如果連線中包含金鑰，請讓它留在原處：不要將它複製到指令碼、筆記本、 `.env` 檔案或此存放庫中。

### A3. 判斷是否接受連線

逐列檢查。若有任何一項檢查未通過， <strong>請拒絕此連線</strong>.

| 檢查項目 | 符合以下情況時拒絕 | 如何確認 |
|---|---|---|
| 範圍 | 範圍超出課堂所需 (其他專案也能使用的資源範圍連線)，或連線位於與學員專案不同的專案中 | 入口網站會顯示範圍。請從學員的專案開啟連線 |
| 目標端 | 專案無法連到目標端，或目標端擁有者尚未授予受控識別存取權 | A4 的測試提示若回覆登入、權限或找不到項目的訊息，就表示測試失敗。不要用未經授權的金鑰來「修正」問題 |
| 通訊協定 | 所選模型或別名不支援實驗所用的 **Responses** 通訊協定，或不支援工具呼叫 | Learn 的自行檢查方式：傳送基本提示，接著測試工具呼叫 (A4)。如果是閘道，基底 URL 結尾應為 `/openai/v1`，路徑中不得包含部署名稱，也不得包含 `api-version` |
| 後端 | 你無法確認其背後實際的模型、版本和區域，或其擁有者不願在課程結束後至少六個月內維持其可用性 | 請以書面向目標端擁有者確認。別名或遭到輪替的金鑰，可能會在專案毫無變更的情況下，改變回應內容 |
| 路由 | 閘道會替你選擇後端 (路由不透明) 或在某個模型失效時改用另一個模型 | 請索取路由規則。如果有任何無法確認但仍可能被選用的後端，請拒絕此連線 |
| 評分器 | 你新增至評估練習中的 <strong>模型評分器</strong> (也就是用一個模型為另一個模型的回答評分) 如果它透過未通過上述檢查的連線來使用 | 本補充指南本身的評分使用純 Python (完全比對) 因此不需要評分器。如果你新增評分器，它必須在與受評模型相同的六個月期間內保持可用 |
| 功能 | 實驗步驟需要代理程式記憶、護欄、Foundry IQ、代理程式最佳化、合成資料產生、即時音訊或視覺判斷模型 | Learn 列出這些功能不支援連線模型。請勿在課堂中使用 |

> **連線成功不代表模型已獲核准.** 連線只能證明專案可以連到某個項目。它不會告訴你實際回應的是哪個模型、該模型六個月後是否仍存在、由誰付費，或適用哪個配額。本指南未驗證連線模型的計費方式，因此請向目標端擁有者確認。

### A4. 分別測試一個提示和一個工具

依照 [README.md](README.md)第 3 步的說明設定兩個環境變數，但將連線參照指定為模型：

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

分別查看輸出的兩個部分：

1. **一個提示.** 該行 `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` 表示代理程式已儲存你的參照資料，而專案也將它傳回。接下來幾行會顯示標示過的問題，例如 `The agent answered 'setup', which counts as: setup`。這表示透過連線回答了一個提示。
2. **工具合約.** 這幾行 `Tool call: lookup_lesson(...)` 和 `The answer contains the lesson path the tool returned: yes` 表示模型要求呼叫函式、程式碼檢查引數並執行函式，而模型使用了執行結果。模型可能能回答一般提示，卻無法呼叫工具，因此這是另一項獨立檢查。

如果任一部分失敗，就表示連線尚未準備好供課堂使用。指令碼會傳送約三次模型請求。Learn 也建議在入口網站中使用 Agent Playground 進行相同的兩項檢查。

### A5. 遇到問題時，立即停止

指令碼會列印一則簡短訊息，然後停止。訊息結尾是「未嘗試其他模型、連線或端點。」你也應該這麼做：修正連線，或改用其他核准的方式，並告知學員。絕不可：

* 將指令碼指向後端本身的位址，因為這會繞過閘道及其所有控管措施；
* 將目標端的金鑰複製到指令碼、筆記本或環境變數中；
* 將學員自己的登入權杖轉交給連線模型或閘道 (Learn 對代表使用者執行動作的工具提出此項警告，而本指南中的指令碼都不會這麼做);
* 在某個模型失敗時，讓程式碼悄悄改用其他模型。

尚未檢查實際服務在連線遭刪除或無法連線時會傳回什麼內容。指令碼會針對 400、401、403、404 和 429 回覆特定提示；其他 HTTP 狀態則會回覆「服務以 HTTP ... 回應。」以及相同的結尾句。

### A6. 閘道與自帶模型：僅供講師擴充

閘道或 <strong>自帶模型</strong> (也就是使用由他人代管的模型)不屬於學員的操作流程。如果你要新增這類內容：

* <strong>確認每個後端</strong> 閘道可能會使用哪些後端：其模型、版本和區域、是否支援 Responses 通訊協定，以及是否支援工具呼叫。拒絕路由不透明、自動備援，以及任何無法對應至具名後端的別名。
* 傳送完整的閘道執行階段位址，絕不可傳送後端位址。對於 Responses，Learn 指出應使用結尾為 `/openai/v1`的基底 URL，路徑中不含部署名稱，也不含 `api-version`.
* 除非你的團隊已同意承擔相關風險，否則不要在課堂中使用處於預覽階段的 **Serverless Model** 連線。
* 不要根據連線模型不支援的功能來設計實驗步驟 (請參閱 A3 的最後一列).

### A7. 記錄哪些資訊

請在 <strong>存放庫之外</strong>: 保留簡短紀錄：日期、專案名稱 (而非其端點)、連線名稱、來源和範圍、目標端擁有者、後端模型、版本和區域 <em>以上資訊依擁有者提供的內容記錄</em>, 、退役日期、測試過的通訊協定、 `03_prompt_agent.py`的輸出，以及未檢查的項目。絕不可記錄金鑰、權杖、端點、租用戶或訂用帳戶 ID，或學員的真實訊息。

## B 部分：學員練習 (唯讀)

在此練習中，你會列出專案中的內容，並判斷哪些模型是 <em>原生部署</em> 哪些則是透過 <em>連線</em>. 你需要先完成 [README.md](README.md)第 1 至第 3 步 (套件、登入和環境變數設定)。此指令碼只會讀取資料 `FOUNDRY_PROJECT_ENDPOINT`因此即使你尚未選擇部署，也能執行。

### B1. 儲存指令碼

將此檔案儲存為 `list_models.py` 並放在此資料夾中，與 `foundry_common.py`:

```python
from itertools import islice

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

from foundry_common import ENDPOINT_VARIABLE, explain_failure, printable, require_env

MAX_ROWS = 25  # a project can hold many entries; this keeps the output short


def show(cells) -> str:
    return " | ".join(printable("not reported" if cell in (None, "") else cell, 60) for cell in cells)


def deployment_cells(item):
    return (
        item.name,
        getattr(item, "model_name", None),
        getattr(item, "model_version", None),
        getattr(getattr(item, "sku", None), "name", None),
        getattr(item, "connection_name", None) or "none (native)",
    )


def connection_cells(item):
    # Only the name and the type. Never print the address, the credentials or the metadata.
    return (item.name, getattr(item.type, "value", item.type))


with (
    DefaultAzureCredential() as credential,
    AIProjectClient(endpoint=require_env(ENDPOINT_VARIABLE), credential=credential) as project,
):
    for title, listing, cells in (
        ("Deployments (name | model | version | deployment type | connection)", project.deployments.list, deployment_cells),
        ("Connections (name | type)", project.connections.list, connection_cells),
    ):
        print(title)
        try:
            rows = list(islice(listing(), MAX_ROWS + 1))
            for item in rows[:MAX_ROWS]:
                print("  " + show(cells(item)))
            if len(rows) > MAX_ROWS:
                print(f"  ... only the first {MAX_ROWS} are shown")
        except Exception as error:
            print("  could not list: " + explain_failure(error))
```

這個指令碼的作用如下：它會使用 `DefaultAzureCredential` (你的 `az login` 工作階段)，開啟你的專案，並提出兩個 <strong>讀取</strong> 要求，一個查詢部署，另一個查詢連線。每份清單都位於各自的 `try`中，因此即使無權檢視其中一份清單，仍可看到另一份。它會列印連線的名稱和類型，以及 <em>不會列印其他相關資訊</em>: 連線的位址、認證和中繼資料可能包含機密，而這個指令碼絕不會向服務要求認證。

我們曾以實際專案執行此指令碼一次。它送出兩個 `GET` 要求並列印兩份清單。離線測試也會對模擬服務執行此指令碼，並確認它只送出 `GET` 要求，且絕不列印機密。

### B2. 執行指令碼

```powershell
python list_models.py
```

以下輸出來自 `tests/`。名稱是測試用的虛構名稱，並非來自實際專案。在我們的即時測試中，實際清單具有相同欄位：一個原生部署，包含其模型、版本和 `GlobalStandard` 類型，以及一份空的連線清單。

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. 解讀輸出

* <strong>名稱</strong> 是你的程式碼填入 `FOUNDRY_MODEL_DEPLOYMENT` 的內容（原生部署）。
* <strong>模型</strong> 與 <strong>版本</strong> 是專案所指出、該名稱背後所使用的項目。 `not reported` 表示專案未提供資訊，這不等於「沒有」。
* <strong>部署類型</strong> 說明部署的代管方式與計費方式。 `Standard` 與 `GlobalStandard` 是範例。
* <strong>連線</strong> 是 `none (native)` 原生部署的欄位。名稱表示部署是透過該連線提供。
* <strong>連線</strong> 只會顯示名稱和類型。清單不會顯示連線公開哪些模型。請詢問講師，或在入口網站中開啟 **模型 > 連線** 。

兩種結果都合理，並非錯誤：

* `could not list: Sign-in or permission problem ...` 表示你的角色可能無權讀取該清單。在下表填入「不允許」，然後繼續。 (即時測試中兩份清單都能正常取得，但該帳戶具有比 Foundry User 更廣泛的角色，因此哪些角色可以列出部署或連線尚未驗證。)
* 空的連線清單表示你的專案沒有任何連線。

這些指令碼所說明的每個服務錯誤最後都會附上這句話： `No other model, connection or endpoint was tried.` 其中一些訊息會提到 `FOUNDRY_MODEL_DEPLOYMENT`，但這個指令碼不會使用它。此處請忽略該部分。

### B4. 填寫表格並作答

複製此表格，並為你看到的每個部署填寫一列：

| 名稱 | 原生或連線？ | 我會填入什麼 `FOUNDRY_MODEL_DEPLOYMENT` | 模型由誰擁有？ |
|---|---|---|---|
| | | | |

接著用自己的話回答：

1. 哪些部署是原生部署？你如何判斷？
2. 是否有部署名稱指出某個連線？這代表其模型在哪裡執行？
3. 對於這兩種路徑，你會在 `FOUNDRY_MODEL_DEPLOYMENT`中設定哪個確切字串，各部分又要從哪裡取得？
4. 連線背後的模型由誰擁有？請說出兩件該擁有者可以執行、而你從自己的端看不出來的事。

### B5. 預測，不要執行

你將 `FOUNDRY_MODEL_DEPLOYMENT` 設為連線參照，然後執行 `01_first_response.py`。指令碼會列印什麼 <em>在</em> 送出提示之前？它 <strong>不會</strong> 送出哪個要求？如果服務拒絕該參照，會發生什麼事？先寫下你的預測，再對照解答。

### 教師解答

| 問題 | 答案 |
|---|---|
| B4.1 | 連線欄中寫著 `none (native)` |
| B4.2 | 指定連線名稱表示部署是透過該連線提供，因此模型是在目的地執行，而非你的資源中。空的結果無法證明任何事：我們尚未確認服務是否會以這種方式列出連線模型 |
| B4.3 | 原生： `<your-deployment-name>`。連線： `<connection-name>/<model-name>`。模型名稱或閘道的別名由講師提供，或可從 **模型 > 連線** 中查詢，因為清單未顯示此資訊 |
| B4.4 | 目的地的擁有者。他們可以刪除部署、輪替金鑰、撤銷專案的存取權、將別名指向另一個模型，或淘汰模型。被拒絕的要求會顯示為錯誤，但別名若悄悄指向另一個模型則不會，因此 A3 要求以書面確認後端 |
| B5 | 它會列印提示「`FOUNDRY_MODEL_DEPLOYMENT` 看起來像專案連線 ('<connection-name>/<model-name>')」，而非部署名稱，因此此指令碼不會查詢它……接著會送出 <strong>不會送出任何</strong> 部署查詢。接著會以該參照作為模型送出提示。如果服務拒絕該參照，指令碼會列印說明錯誤並停止，並指出沒有嘗試其他模型、連線或端點。在我們的即時測試中，虛構的參照遭到拒絕，回應 HTTP 400 (找不到連線)」，這表示服務會將斜線前的部分視為連線名稱。未測試實際連線 |

## 本指南未驗證的事項

| 未驗證事項 | 重要性 |
|---|---|
| 專案端點上的 Responses 路由是否接受實際的 `<connection-name>/<model-name>` （直接呼叫時） (`01_first_response.py`) | 我們的專案沒有連線。虛構的參照被解讀為連線名稱並遭拒 (HTTP 400)，無論是在此直接路由，或呼叫代理程式時皆如此 (`03_prompt_agent.py`). `03_prompt_agent.py` 並 `04_agent_framework.py` 在代理程式中儲存參照，這是文件記載的使用方式 |
| 透過連線提供的部署是否會在清單中顯示連線名稱 | SDK 有一個 `connection_name` 欄位，但我們看到的實際清單沒有連線部署 |
| 已刪除或無法連線的連線實際會回傳的狀態碼 | 虛構連線回傳 HTTP 400。對於已刪除或無法連線的實際連線，指令碼會安全地處理，但確切的提示可能不同 |
| 哪些角色可以列出部署和連線 | B 部分可能會顯示 `could not list` |
| 連線模型的使用量如何計費，以及適用哪個配額 | 詢問目的地擁有者 |
| 目的地必須授予專案受控識別的角色 | Learn 頁面未指定任何角色 |

## 參考資料

* [代理程式的連線模型 (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Microsoft Foundry 的角色型存取控制 (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [模型淘汰時程 (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [應使用哪個 SDK 和端點 (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [返回補充資料的 README](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->