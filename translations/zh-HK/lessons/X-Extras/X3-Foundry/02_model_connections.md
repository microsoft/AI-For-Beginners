# 模型連線：原生部署，還是連接至另一個模型？

> **已於 2026-12-11 使用含有 GlobalStandard gpt-5.4-mini 部署的 Foundry 專案進行即時驗證**, 僅限 B 部分：清單指令碼曾實際執行一次。 **未經即時驗證:** A 部分 (講師指南和入口網站步驟)、實際的專案連線，以及唯一角色 Foundry User。請參閱 [README.md](README.md) 了解整個額外部分，以及本指南末尾有關哪些項目仍未驗證的說明。

歡迎! 此資料夾中的每個實驗都會將文字傳送至雲端執行的 <strong>模型</strong> 。你的程式碼不會寫明「使用這個模型檔案」。它會指定 Foundry 專案中現有的項目，而專案會處理其餘事項。本指南會說明你可以使用的兩種名稱，並協助你決定哪一種適合課堂使用。

本指南分為兩個部分：

* **A 部分** 適用於 <em>講師</em>: 負責準備 Foundry 專案，並決定課堂可使用哪些模型的人。
* **B 部分** 適用於 <em>學員</em>: 這是一項簡短的 <strong>唯讀</strong> 練習。它會列出專案中的內容，讓你分辨兩種名稱。它不會作出任何變更。

你可以不做 A 部分，直接閱讀 B 部分；即使不執行任何指令碼，也能從本頁學習。

## 模型連接至程式碼的兩種方式

以下是本指南使用的一些詞語：

| 詞語 | 此處的意思 |
|---|---|
| <strong>部署</strong> | 在你專案的 Foundry 資源中，一個具名且可立即使用的模型副本。你的程式碼會使用部署的 <em>名稱</em>, 這個名稱由某人選定，而不是模型本身的名稱 |
| <strong>連線</strong> | 儲存在專案中、連接至外部項目的連結，例如已部署在另一個 Foundry 資源、Azure OpenAI 資源或閘道後方的模型。專案會保留位址和登入資料，因此你的程式碼不會 |
| <strong>範圍</strong> | 誰可以使用連線：只有一個專案 (<em>專案範圍</em>)，或同一資源中的所有專案 (<em>資源範圍</em>) |
| <strong>後端</strong> | 在名稱背後實際執行模型的服務 |
| <strong>閘道</strong> | 位於一個或多個後端前方，並為它們提供單一位址的服務。Azure API Management 就是一個例子 |
| <strong>別名</strong> | 閘道為其路由至的模型所指定的名稱。閘道會決定別名背後由哪個後端回應 |
| <strong>受控識別</strong> | Azure 為你的專案提供的識別，讓專案無須密碼或金鑰即可呼叫其他 Azure 服務 |
| <strong>唯讀</strong> | 只讀取資訊，不作任何變更 |

本額外內容並列介紹兩種方式：

| | 原生部署 | 專案連線 |
|---|---|---|
| 內容 | 在你專案的 Foundry 資源中部署的模型 | 連接至已在其他地方部署的模型的連結 |
| 你在 `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`中設定的內容。若使用閘道， `<model-name>` 就是為連線選取的別名 |
| `01_first_response.py` | 以唯讀方式查詢部署 (唯讀)，列印其模型、版本和部署類型，然後提出一個問題 | 列印一則提示、略過查詢，並仍然提出問題。如果服務拒絕要求，指令碼會顯示該回應並停止 |
| `03_prompt_agent.py` 以及 `04_agent_framework.py` | 在代理程式中儲存名稱並讀取該值：「使用模型部署 '...'」 | 儲存參照並讀取該值：「使用專案連線 '...'」 (模型 '...')" |
| 誰負責模型的整個生命週期 | 你的 Foundry 資源擁有人 | 目的地的擁有人；可能是另一個人或團隊 |
| 哪些內容可能在你毫不知情下改變 | 配額和模型的退役日期 | 除了這兩項之外，還包括已輪換的金鑰、已撤銷的權限、已刪除的部署，或現時指向另一個模型的別名 |

Learn 將第二種方式稱為 <em>連線模型</em> (以前稱為 <em>管理員連線模型</em>)。還有其他類型的連線，例如連接至搜尋服務的連線，與本指南無關。

## A 部分：講師指南

在告訴班級使用連線之前，請先閱讀本部分。如果你只想使用原生方式，請跳至 B 部分。

### A1. 先使用原生部署

除非有特別原因，否則請使用原生部署。當你需要的模型 <em>已經</em> 部署在其他地方時，例如部署在組織已運行的 Azure OpenAI 資源中，或部署在組織所控制的閘道後方，連線才值得額外花工夫。原生部署較簡單，而且你可以掌控其整個生命週期。

### A2. 建立連線 (僅限講師)

<strong>學員指令碼絕不可建立或變更連線</strong>, 課堂筆記本亦絕不可設定共用基礎結構。連線應由負責管理專案和目的地的人員建立。請在 Foundry 入口網站中建立連線 (選單名稱可能會變更；如果你的選單名稱不同，請依照參考資料中的 Learn 頁面操作):

1. 登入 <https://ai.azure.com> 並確定已開啟 **New Foundry** 切換掣。
2. 開啟專案並選擇 <strong>連線</strong>. (**模型 > 連線** 會顯示模型連線。)
3. 選擇 <strong>新增連線</strong>, 然後選擇 <strong>模型</strong>.
4. 選擇來源。課堂使用時， **Microsoft Foundry**, **Azure OpenAI** 和 **AI Gateway** 是本指南涵蓋的來源。 **OpenAI** 來源 (相容 OpenAI 的位址及金鑰) 以及 **Serverless Model (預覽)** 來源並非此處的預設選項。
5. 選擇 <strong>最小範圍</strong>. 使用 <em>專案範圍</em>, 讓只有課堂使用的專案可以使用此連線。 <em>資源範圍</em> 連線則可供該資源中的每個專案使用，其中可能包括其他班級。
6. 選取 **課堂所需的模型或別名，僅限這些項目.** Learn 要求「至少一個支援代理程式通訊協定和工具的模型或別名」。就本額外內容而言，即表示支援 Responses 通訊協定和工具 (函式) 呼叫。
7. 授予專案的受控識別存取目的地的權限。請向目的地擁有人索取 <strong>只允許呼叫模型的最低權限角色</strong>, 絕不可使用 Owner 或 Contributor。Learn 頁面沒有為此步驟指定角色，因此本指南也不會指定。

如有選擇，請優先使用 Microsoft Entra ID (專案的受控識別) 而非金鑰。金鑰會繞過角色檢查，亦是另一項需要保護的機密。如果連線中存有金鑰，請將它留在原處：切勿複製到指令碼、筆記本、 `.env` 檔案或此存放庫中。

### A3. 決定是否接受連線

逐項檢查。任何一項檢查未通過，請 <strong>拒絕該連線</strong>.

| 檢查項目 | 在以下情況下拒絕 | 如何確認 |
|---|---|---|
| 範圍 | 範圍超出課堂所需 (其他資源中的專案亦可使用資源範圍連線)，或連線位於與學員專案不同的專案中 | 入口網站會顯示範圍。請從學員的專案開啟連線 |
| 目標 | 專案無法連接至目的地，或目的地擁有人尚未授予受控識別存取權 | A4 中的測試提示因登入、權限或找不到項目的回應而失敗。切勿使用未獲授權的金鑰來「修正」問題 |
| 通訊協定 | 所選模型或別名不支援實驗室使用的 **Responses** 通訊協定，或不支援工具呼叫 | Learn 本身的檢查：傳送基本提示，然後測試工具呼叫 (A4)。若使用閘道，基底 URL 會以 `/openai/v1`結尾，路徑中不會有部署名稱，亦不會有 `api-version` |
| 後端 | 你無法說出其背後實際使用的模型、版本和區域，或其擁有人不願保證課堂結束後至少六個月仍可使用 | 請以書面方式向目的地擁有人查詢。別名或遭輪換的金鑰，可能會在你的專案毫無變更的情況下改變回應內容 |
| 路由 | 閘道會替你選擇後端 (路由方式不透明) 或在其中一個模型失效時改用另一個模型 | 請索取路由規則。如果無法排除任何後端，就應拒絕該連線 |
| 評分器 | 你加入評估練習的 <strong>以模型為基礎的評分器</strong> (會為另一個模型的回應評分的模型) 本身透過未能通過這些檢查的連線存取 | 本額外內容本身的評分使用一般 Python (完全相符) 而且不需要評分器。如果你加入評分器，它必須與其評分的模型一樣，在同一六個月期間內保持可用 |
| 功能 | 實驗室步驟需要代理程式記憶體、防護機制、Foundry IQ、代理程式最佳化、合成資料產生、即時音訊或視覺決策模型 | Learn 列出這些功能為連線模型不支援的項目。請勿在課堂中使用這些功能 |

> **成功連線並不代表模型已獲批准.** 連線只表示你的專案可以連接到某個項目。它不會告訴你實際回應的是哪個模型、該模型六個月後是否仍會存在、由誰付費，或適用哪個配額。本指南未有驗證連線模型的計費方式，因此請向目的地擁有人查詢。

### A4. 分開測試一個提示和工具

按照 [README.md](README.md)的步驟 3 設定兩個環境變數，但將連線參照用作模型：

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

分別查看以下兩部分輸出：

1. **一個提示.** 這一行 `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` 表示代理程式已儲存你的參照，而專案已將它讀取回來。接下來幾行會顯示標示好的問題，例如 `The agent answered 'setup', which counts as: setup`。這表示透過連線回答了一個提示。
2. **工具合約.** 這幾行 `Tool call: lookup_lesson(...)` 和 `The answer contains the lesson path the tool returned: yes` 表示模型要求呼叫函式、你的程式碼檢查了引數並執行函式，而模型使用了結果。模型可能能回答一般提示，卻仍無法呼叫工具，因此這是另一項獨立檢查。

如果其中任何部分失敗，該連線便未準備好供課堂使用。指令碼會傳送約三個模型要求。Learn 亦建議在入口網站的 Agent Playground 中進行同樣兩項檢查。

### A5. 遇到問題時，立即停止

指令碼會列印一則簡短訊息並停止。訊息以「沒有嘗試其他模型、連線或端點。」結尾。你亦應照做：修正連線，或選擇另一個已批准的方式，並告知學員。絕不可：

* 將指令碼指向後端本身的位址，因為這會繞過閘道及其執行的所有規則；
* 將目的地的金鑰複製到指令碼、筆記本或環境變數中；
* 將學員本人的登入權杖轉交給連線模型或閘道 (Learn 對代表使用者執行操作的工具發出此警告，而此處的指令碼均不會這樣做);
* 讓程式碼在模型失效時，悄悄改用另一個模型。

尚未檢查實際服務對已刪除或無法連接的連線會作何回應。指令碼會針對 400、401、403、404 和 429 提供特定提示；對其他 HTTP 狀態則會顯示「服務以 HTTP ... 回應。」並附上相同的結尾句。

### A6. 閘道和自帶模型：僅供講師延伸使用

閘道或 <strong>自帶模型</strong> (使用由其他人託管的模型)並非學員使用的方式。如果你要加入這些內容：

* <strong>證明每個後端</strong> 閘道可能使用哪些項目：其模型、版本和區域、是否支援 Responses 通訊協定，以及是否支援工具呼叫。拒絕路由方式不透明、自動備援，以及任何無法對應至具名後端的別名。
* 傳送閘道的完整執行階段位址，絕不可傳送後端的位址。就 Responses 而言，Learn 表示應使用以 `/openai/v1`結尾的基底 URL，路徑中不包含部署名稱，亦不包含 `api-version`.
* 除非團隊已同意承擔相關風險，否則勿在課堂中使用 **Serverless Model** 連線；此功能仍處於預覽階段。
* 不要根據連線模型不支援的功能設計實驗室步驟 (請參閱 A3 的最後一列).

### A7. 記錄哪些資料

保留簡短紀錄 <strong>但不要放在存放庫中</strong>: 日期、專案名稱 (而非其端點)連線名稱、來源和範圍、目的地擁有人、後端模型、版本和區域 <em>以上述擁有人提供的資料為準</em>, 退役日期、已測試的通訊協定、 `03_prompt_agent.py`的輸出，以及你未檢查的項目。絕不可記錄金鑰、權杖、端點、租用戶或訂用帳戶 ID，或學員的真實訊息。

## B 部分：學員練習 (唯讀)

在此練習中，你會列出專案中的內容，並找出哪些模型是 <em>原生</em> 哪些則透過 <em>連線</em>. 你需要按照 [README.md](README.md)的步驟 1 至 3 完成設定 (套件、登入和環境變數)。此指令碼只會讀取資訊 `FOUNDRY_PROJECT_ENDPOINT`，因此即使你尚未選擇部署，也可以使用。

### B1. 儲存指令碼

將此檔案儲存為 `list_models.py` 放在此資料夾內，與 `foundry_common.py`:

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

以下用文字說明此指令碼的作用：它會使用 `DefaultAzureCredential` (你的 `az login` 工作階段)登入、開啟你的專案，並發出兩個 <strong>讀取</strong> 要求，一個用於部署，另一個用於連線。每個清單都各自位於 `try`，因此即使其中一個清單不允許讀取，你仍會看到另一個清單。它會列印連線的名稱和類型，以及 <em>不會列印其他相關資料</em>: 連線的位址、憑證和中繼資料可能包含機密資料，而此指令碼絕不會向服務要求憑證。

我們曾對一個真實專案執行此指令碼一次。它發出了兩個 `GET` 要求，並列印了兩個清單。離線測試亦會對模擬服務執行此指令碼，並檢查它只會發出 `GET` 要求，而且絕不會列印機密資料。

### B2. 執行

```powershell
python list_models.py
```

以下輸出來自 `tests/`中的離線模擬服務。測試用的名稱是虛構的，並非來自真實專案。在我們的實際測試中，真實清單的欄位相同：一個原生部署，包含其模型、版本和 `GlobalStandard` 類型；連線清單則為空。

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. 閱讀輸出

* <strong>名稱</strong> 是你的程式在 `FOUNDRY_MODEL_DEPLOYMENT` 中為原生部署填入的值。
* <strong>模型</strong> 和 <strong>版本</strong> 是你的專案所列出、與該名稱對應的資料。 `not reported` 表示專案沒有提供相關資料，這與「沒有任何內容」並不相同。
* <strong>部署類型</strong> 用來說明部署如何託管及計費。 `Standard` 和 `GlobalStandard` 都是例子。
* <strong>連線</strong> 是 `none (native)` 原生部署的值。名稱表示該部署是透過該連線提供。
* <strong>連線</strong> 只會顯示名稱和類型。清單不會顯示連線提供哪些模型。請詢問你的導師，或在入口網站中開啟 **模型 > 連線** 。

以下兩種結果都有效，並非錯誤：

* `could not list: Sign-in or permission problem ...` 表示你的角色可能沒有權限讀取該清單。請在下表填上「不允許」，然後繼續。 (我們的實際測試中兩個清單都能正常讀取，但該帳戶的角色權限高於 Foundry User，因此哪些角色可以列出部署或連線仍未經驗證。)
* 連線清單為空，表示你的專案沒有任何連線。

這些指令碼會說明的所有服務錯誤，結尾都會顯示以下句子 `No other model, connection or endpoint was tried.` 其中一些訊息會提及 `FOUNDRY_MODEL_DEPLOYMENT`，但此指令碼不會使用這項資料。此處可忽略該部分。

### B4. 填寫表格並回答問題

複製此表格，並為你看到的每個部署填寫一列：

| 名稱 | 原生還是連線部署？ | 我會在 `FOUNDRY_MODEL_DEPLOYMENT` | 中填入甚麼 |
|---|---|---|---|
| | | | |

模型的擁有者是誰？

1. 然後用自己的文字回答：
2. 哪些部署是原生部署？你如何判斷？
3. 有沒有部署列出連線名稱？這代表其模型在哪裏執行？ `FOUNDRY_MODEL_DEPLOYMENT`對於兩種路徑，你會在
4. 中設定哪個確切字串？每個部分要從哪裏取得？

### 連線背後模型的擁有者是誰？請說出該擁有者可以做的兩件事，而你在自己這邊不會察覺。

B5. 預測，不要執行 `FOUNDRY_MODEL_DEPLOYMENT` 你將 `01_first_response.py`設為連線參照，然後執行 *。在傳送提示之前，指令碼會列印甚麼* ？它 <strong>不會</strong> 發出哪個要求？如果服務拒絕該參照，會發生甚麼事？先寫下你的預測，然後對照答案。

### 教師用答案

| 問題 | 答案 |
|---|---|
| B4.1 | 連線欄顯示 `none (native)` |
| 的列。 | 具名連線表示部署是透過該連線提供，因此模型是在目的地執行，而不是在你的資源中執行。結果為空不能證明任何事：我們尚未確認服務是否會以這種方式列出連線模型 |
| B4.2 | 原生： `<your-deployment-name>`。連線： `<connection-name>/<model-name>`。模型名稱或閘道別名要向導師索取，或從入口網站中的 **模型 > 連線** 取得，因為清單並未顯示這些資料 |
| B4.3 | 目的地的擁有者。他們可以刪除部署、輪替金鑰、撤回專案的存取權、將別名指向另一個模型，或停用模型。遭拒的要求會顯示為錯誤，但如果別名在沒有提示的情況下改為指向另一個模型，你便不會察覺；因此 A3 要求以書面確認後端模型 |
| B4.4 | 它會顯示提示「`FOUNDRY_MODEL_DEPLOYMENT` 看起來像專案連線 ('<connection-name>/<model-name>')，而不是部署名稱，因此此指令碼不會查找它……」。它會發出 <strong>不會</strong> 發出部署查詢。接着，它會使用該參照作為模型來傳送提示。如果服務拒絕該參照，指令碼會列印已說明的錯誤並停止，並指出它沒有嘗試其他模型、連線或端點。在我們的實際測試中，一個虛構的參照遭 HTTP 400 拒絕 (找不到連線)，這顯示服務會將斜線前的部分視為連線名稱。我們沒有測試真實連線 |

## 本指南未有驗證的事項

| 未經驗證 | 重要原因 |
|---|---|
| 專案端點上的 Responses 路徑是否接受真實的 `<connection-name>/<model-name>` 直接呼叫時 (`01_first_response.py`) | 我們的專案沒有連線。虛構的參照被視為連線名稱並遭拒絕 (HTTP 400)；無論是直接使用此路徑，還是呼叫代理程式，結果都一樣 (`03_prompt_agent.py`). `03_prompt_agent.py` 以及 `04_agent_framework.py` 將參照儲存在代理程式中；這才是文件記載的用法 |
| 透過連線提供的部署，是否會在清單中列出其連線名稱 | SDK 有一個 `connection_name` 欄位，但我們看到的真實清單中沒有任何連線部署 |
| 已刪除或無法連線的連線實際會回傳甚麼狀態碼 | 虛構連線回傳 HTTP 400。對於已刪除或無法連線的真實連線，指令碼會安全地處理，但確切的提示可能不同 |
| 哪些角色可以列出部署和連線 | B 部分可能會顯示 `could not list` |
| 連線模型的用量如何計費，以及適用哪個配額 | 請詢問目的地的擁有者 |
| 目的地必須向專案的受控識別授予哪個角色 | Learn 頁面沒有列明 |

## 參考資料

* [代理程式的連線模型 (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Microsoft Foundry 的角色型存取控制 (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [模型停用時間表 (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [應使用哪個 SDK 和端點 (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [返回附加資料的 README](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->