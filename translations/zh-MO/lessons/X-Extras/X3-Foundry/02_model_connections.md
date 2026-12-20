# 模型連線：原生部署還是連線至另一個模型？

> **已於 2026-12-11 使用含有 GlobalStandard gpt-5.4-mini 部署項的 Foundry 專案進行即時驗證**, 僅限 B 部分：清單指令碼曾實際執行一次。 **未經即時驗證:** A 部分 (講師指南及入口網站步驟)、實際的專案連線，以及 Foundry User 作為唯一角色。請參閱 [README.md](README.md) 了解整個額外內容，以及本指南末尾列出的未經驗證項目。

歡迎! 此資料夾中的每個實驗都會將文字傳送至一個 <strong>模型</strong> ，而該模型在雲端執行。你的程式碼不會寫明「使用這個模型檔案」。它會指定 Foundry 專案中現有的項目，而專案會處理其餘部分。本指南會說明你可以使用的兩種名稱，並協助你判斷哪一種適合課堂使用。

本指南分為兩部分：

* **A 部分** 供 <em>講師</em>: 使用，即負責準備 Foundry 專案並決定課堂可使用哪些模型的人。
* **B 部分** 供 <em>學員</em>: 進行簡短的 <strong>唯讀</strong> 練習。這部分會列出專案包含的內容，讓你分辨兩種名稱。它不會作出任何變更。

你可以不做 A 部分，直接閱讀 B 部分；學習本頁內容亦無須執行任何指令碼。

## 模型連接至程式碼的兩種方式

本指南會用到以下幾個詞：

| 詞語 | 此處的意思 |
|---|---|
| <strong>部署項</strong> | 在你專案的 Foundry 資源中，一個已命名、可供使用的模型副本。你的程式碼會使用部署項的 <em>名稱</em>, 這個名稱由某人選定，並非模型本身的名稱 |
| <strong>連線</strong> | 儲存在專案中的連結，指向外部項目，例如已部署於另一個 Foundry 資源、Azure OpenAI 資源或閘道後方的模型。專案會保留位址和登入資料，因此你的程式碼不會 |
| <strong>範圍</strong> | 誰可以使用連線：僅限一個 (<em>專案範圍</em>)，或同一資源中的所有專案 (<em>資源範圍</em>) |
| <strong>後端</strong> | 在名稱背後實際執行模型的服務 |
| <strong>閘道</strong> | 位於一個或多個後端之前，並為其提供單一位址的服務。Azure API Management 就是一個例子 |
| <strong>別名</strong> | 閘道為其路由至的模型指定的名稱。使用別名時，由閘道決定哪個後端作答 |
| <strong>受控識別</strong> | Azure 為你的專案提供的識別，讓它無須密碼或金鑰便可呼叫其他 Azure 服務 |
| <strong>唯讀</strong> | 只讀取資料，不會作出任何變更 |

本額外內容並列介紹兩種方式：

| | 原生部署 | 專案連線 |
|---|---|---|
| 內容 | 部署在你專案的 Foundry 資源中的模型 | 連結至已在其他位置部署的模型 |
| 你在 `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`中設定的項目。若使用閘道， `<model-name>` 就是為該連線選定的別名 |
| `01_first_response.py` | 會查詢部署項 (唯讀)、列印其模型、版本和部署類型，然後提出一個問題 | 會列印提示、略過查詢，並照樣提出問題。如果服務拒絕請求，指令碼便會顯示該答覆並停止 |
| `03_prompt_agent.py` 並 `04_agent_framework.py` | 將名稱儲存在代理程式中，再讀取該名稱：「使用模型部署項『...』」 | 將參照儲存在代理程式中，再讀取該參照：「使用專案連線『...』」 (模型『...』)" |
| 由誰負責模型的整個生命週期 | 你的 Foundry 資源的擁有者 | 目的地的擁有者，可能是另一個人或團隊 |
| 哪些項目會在你毫不知情下變更 | 配額及模型的退役日期 | 除了這兩項之外，還可能有輪換的金鑰、撤銷的權限、已刪除的部署項，或現在指向另一個模型的別名 |

Learn 將第二種方式稱為 <em>已連線模型</em> (以前稱為 <em>管理員連線模型</em>)。亦有其他類型的連線，例如連接至搜尋服務的連線，這些都與本指南無關。

## A 部分：講師指南

在告訴班級使用連線前，請先閱讀本部分。如果你只想使用原生方式，請跳至 B 部分。

### A1. 先使用原生部署

除非有特別原因，否則請使用原生部署。當你需要的模型 <em>已</em> 部署在其他位置，例如你的機構已運行的 Azure OpenAI 資源，或由你的機構控制的閘道後方，才值得額外花工夫使用連線。原生部署較簡單，而且你可以控制其整個生命週期。

### A2. 建立連線 (僅限講師)

<strong>學員指令碼絕不可建立或變更連線</strong>, 課堂筆記本亦絕不可設定共用基礎架構。連線應由負責管理專案及目的地的人員建立。請在 Foundry 入口網站中建立連線 (選單名稱可能會變更；如果你的選單名稱不同，請依照參考資料中的 Learn 頁面操作):

1. 登入 <https://ai.azure.com> 並確保已啟用 **New Foundry** 切換開關。
2. 開啟你的專案，然後選擇 <strong>連線</strong>. (**模型 > 連線** 會顯示模型連線。)
3. 選擇 <strong>新增連線</strong>, 然後選擇 <strong>模型</strong>.
4. 選擇來源。對於課堂， **Microsoft Foundry**, **Azure OpenAI** 及 **AI Gateway** 是本指南涵蓋的來源。 **OpenAI** 來源 (需要相容 OpenAI 的位址和金鑰) 以及 **Serverless Model (預覽版)** 來源不在此處列為預設選項。
5. 選擇 <strong>最低限度的範圍</strong>. 使用 <em>專案範圍</em>, 讓只有課堂所用的專案可以使用連線。 <em>資源範圍</em> 連線可供該資源中的所有專案使用，其中可能包括其他班級的專案。
6. 只選取 **課堂所需的模型或別名.** Learn 要求「至少一個支援代理程式通訊協定及工具的模型或別名」。對於本額外內容，這表示支援 Responses 通訊協定和工具 (函式) 呼叫。
7. 授予你專案的受控識別存取目的地的權限。請向目的地擁有者索取 <strong>只允許呼叫模型的最低權限角色</strong>, 切勿使用 Owner 或 Contributor。Learn 頁面沒有為此步驟指定角色，因此本指南也不會指定。

如有選擇，請優先使用 Microsoft Entra ID (即專案的受控識別) 而非金鑰。金鑰會繞過角色檢查，而且多了一項需要妥善保護的機密。如果連線中存有金鑰，請將它留在原處：不要複製到指令碼、筆記本、 `.env` 檔案或此存放庫。

### A3. 判斷是否接受連線

逐項檢查。如有任何一項不符合，便 <strong>拒絕該連線</strong>.

| 檢查項目 | 以下情況應拒絕 | 如何確認 |
|---|---|---|
| 範圍 | 範圍超出課堂所需 (例如資源範圍的連線可供該資源中的其他專案使用)，或連線位於與學員專案不同的專案中 | 入口網站會顯示範圍。請從學員所用的專案開啟連線 |
| 目標 | 專案無法連接至目的地，或目的地擁有者尚未授予受控識別存取權 | A4 的測試提示因登入、權限或找不到項目的回覆而失敗。切勿使用未獲提供的金鑰來「修正」問題 |
| 通訊協定 | 所選模型或別名不支援實驗所用的 **Responses** 通訊協定，或不支援工具呼叫 | Learn 的自行檢查方式：傳送基本提示，然後測試工具呼叫 (A4)。閘道的基本 URL 以 `/openai/v1`結尾，路徑中不包含部署項名稱或 `api-version` |
| 後端 | 你無法確認其背後實際模型、版本和區域，或其擁有者不願保證課堂結束後至少六個月仍可使用 | 請以書面方式向目的地擁有者查詢。別名或經輪換的金鑰，可能會在你的專案毫無變更的情況下改變作答內容 |
| 路由 | 閘道會替你選擇後端 (不透明路由) ，或在某個模型故障時改用另一個模型 | 請索取路由規則。如果有任何後端可能被使用，而你又無法確認，便應拒絕該連線 |
| 評分器 | 你加入評估練習中的 <strong>以模型為基礎的評分器</strong> (即為一個評估另一個模型答案的模型) 若評分器本身透過未能通過這些檢查的連線使用 | 本額外內容本身的評分採用純 Python (精確比對) ，不需要評分器。如要加入評分器，它必須與受評模型一樣，在相同的六個月期間內保持可用 |
| 功能 | 實驗步驟需要代理程式記憶、護欄、Foundry IQ、代理程式最佳化、合成資料產生、即時音訊或視覺決策模型 | Learn 列出這些功能不支援已連線模型。請勿在課堂中使用 |

> **連線成功並不代表模型已獲批准.** 連線只表示你的專案可以連接至某個項目。它不會告訴你實際作答的是哪個模型、該模型六個月後是否仍然存在、由誰支付費用，或適用哪個配額。本指南並未核實已連線模型的收費方式，請向目的地擁有者查詢。

### A4. 分別測試一個提示和一個工具

按照以下方式設定兩個環境變數： [README.md](README.md)第 3 步，但將連線參照用作模型：

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

請分開查看輸出的兩個部分：

1. **一個提示.** 該行 `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` 表示代理程式已儲存你的參照，而專案已將它讀取回來。接下來幾行會顯示帶有標籤的問題，例如 `The agent answered 'setup', which counts as: setup`。這就是透過連線回答的一個提示。
2. **工具合約.** 這幾行 `Tool call: lookup_lesson(...)` 及 `The answer contains the lesson path the tool returned: yes` 表示模型要求執行函式、你的程式碼檢查引數並執行該函式，而模型使用了結果。模型可能能回答一般提示，但仍無法處理工具呼叫，因此這是另一項獨立檢查。

如果任何一部分失敗，該連線便尚未準備好供課堂使用。指令碼會傳送約三個模型請求。Learn 亦建議在入口網站中使用 Agent Playground 執行同樣兩項檢查。

### A5. 發生故障時，立即停止

指令碼會列印一則簡短訊息，然後停止。訊息結尾為「沒有嘗試其他模型、連線或端點。」你亦應如此處理：修正連線，或選擇另一種已獲批准的方式，並通知學員。切勿：

* 將指令碼指向後端本身的位址，因為這會繞過閘道及其所有管控措施；
* 將目的地的金鑰複製到指令碼、筆記本或環境變數中；
* 將學員自己的登入權杖傳遞給已連線模型或閘道 (Learn 對代表使用者執行操作的工具提出此警告，而此處的指令碼均不會這樣做);
* 在模型故障時讓程式碼悄悄改用另一個模型。

尚未檢查實際服務對已刪除或無法連線的連線會如何回覆。指令碼會針對 400、401、403、404 和 429 回覆特定提示；對於任何其他 HTTP 狀態碼，則會回覆「服務以 HTTP ... 作出回應。」並加上相同的結尾句。

### A6. 閘道及自攜模型：僅供講師延伸使用

閘道或 <strong>自攜模型</strong> (即使用由他人託管的模型)並不屬於學員的操作流程。如要加入此功能：

* <strong>確認所有可能使用的後端</strong> 包括其模型、版本和區域，以及是否支援 Responses 通訊協定和工具呼叫。拒絕不透明路由、自動回退，以及任何無法對應至具名後端的別名。
* 使用閘道的完整執行階段位址，絕不可使用後端位址。對於 Responses，Learn 表示應使用以 `/openai/v1`結尾的基本 URL，路徑中不得包含部署項名稱，亦不得包含 `api-version`.
* 除非你的團隊已同意承擔相關風險，否則請勿讓課堂使用 **Serverless Model** 連線；此功能仍處於預覽階段。
* 請勿以已連線模型不支援的功能設計實驗步驟 (請參閱 A3 的最後一行).

### A7. 應記錄的資料

請保留簡短紀錄 <strong>並存放在存放庫以外</strong>: 日期、專案名稱 (不是端點)連線名稱、來源和範圍、目的地擁有者、後端模型、版本和區域 <em>按擁有者所提供的資料記錄</em>, 退役日期、已測試的通訊協定、 `03_prompt_agent.py`的輸出，以及未檢查的項目。切勿記錄金鑰、權杖、端點、租用戶或訂用帳戶 ID，或學員的真實訊息。

## B 部分：學員練習 (唯讀)

在本練習中，你會列出專案包含的內容，並判斷哪些模型是 <em>原生</em> ，哪些是透過 <em>連線</em>. 你需要完成以下設定： [README.md](README.md)第 1 至 3 步 (套件、登入及環境變數)。此指令碼只會讀取資料 `FOUNDRY_PROJECT_ENDPOINT`，因此即使你尚未選擇部署項，也能執行。

### B1. 儲存指令碼

將此儲存為 `list_models.py` 並將它放在此資料夾中，與 `foundry_common.py`:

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

簡單來說，這個指令碼會使用 `DefaultAzureCredential` (你的 `az login` 工作階段)，開啟你的專案，並執行兩個 <strong>讀取</strong> 請求，每個清單各自位於獨立的 `try`中，因此即使其中一個清單不允許存取，你仍可看到另一個。它會列印連線的名稱和類型，以及 <em>不會列印有關它們的其他資料</em>: 連線的位址、認證資料及中繼資料可能包含機密，而這個指令碼從不向服務要求認證資料。

我們曾對一個真實專案執行這個指令碼一次。它傳送了兩個 `GET` 請求並列印兩個清單。離線測試亦會對模擬服務執行指令碼，並確認它只傳送 `GET` 個請求，且從不列印機密。

### 執行

```powershell
python list_models.py
```

以下輸出來自 `tests/`。測試名稱是虛構的，並非來自真實專案。在我們的即時執行中，真實清單有相同欄位：一個原生部署及其模型、版本和 `GlobalStandard` 類型，以及一個空的連線清單。

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### 解讀輸出

* <strong>名稱</strong> 是你的程式碼填入 `FOUNDRY_MODEL_DEPLOYMENT` 原生部署的
* <strong>模型</strong> 和 <strong>版本</strong> 是專案指出該名稱背後所用的內容。 `not reported` 表示專案沒有提供資料，這與「沒有任何內容」並不相同。
* <strong>部署類型</strong> 表示部署的託管方式及計費方式。 `Standard` 和 `GlobalStandard` 都是例子。
* <strong>連線</strong> 是 `none (native)` 原生部署會填入的內容。出現名稱表示部署是透過該連線提供。
* <strong>連線</strong> 只會顯示名稱和類型。清單不會顯示連線提供哪些模型。請詢問你的導師，或在入口網站開啟 **模型 > 連線** 。

以下兩種結果均屬正常，並非錯誤：

* `could not list: Sign-in or permission problem ...` 表示你的角色可能無權讀取該清單。請在下表填寫「不允許」，然後繼續。 (兩個清單在我們的即時執行中均可正常顯示，但該帳戶的角色權限比 Foundry User 更廣，因此哪些角色可以列出部署或連線，尚未經驗證。)
* 連線清單為空，表示你的專案沒有任何連線。

這些指令碼會說明的每個服務錯誤，最後都會附上句子 `No other model, connection or endpoint was tried.` 其中一些訊息會提及 `FOUNDRY_MODEL_DEPLOYMENT`，但這個指令碼並未使用該項功能。此處可忽略該部分。

### 填寫表格並回答問題

複製此表格，並為你看到的每個部署填寫一列：

| 名稱 | 原生還是連線式？ | 我會填入 `FOUNDRY_MODEL_DEPLOYMENT` | 模型由誰擁有？ |
|---|---|---|---|
| | | | |

然後用自己的話回答：

1. 哪些部署是原生部署？你如何判斷？
2. 有沒有部署列出連線名稱？這表示其模型在哪裏執行？
3. 對於兩種路徑，你會在 `FOUNDRY_MODEL_DEPLOYMENT`中設定哪個確切字串？各部分要從哪裏取得？
4. 連線背後的模型由誰擁有？請說出該擁有者可以做的兩件事，而你在自己這邊不會察覺。

### 預測，不要執行

你將 `FOUNDRY_MODEL_DEPLOYMENT` 設定為連線參照，然後執行 `01_first_response.py`。指令碼在傳送提示之前會列印甚麼？它不會傳送哪個請求？先寫下你的預測，然後對照答案索引。 <em>之前</em> 傳送提示？它 <strong>不會</strong> 傳送哪個請求？先寫下你的預測，然後對照答案索引。

### 導師用答案索引

| 問題 | 答案 |
|---|---|
| B4.1 | 連線欄顯示 `none (native)` |
| B4.2 | 列出連線名稱表示部署是透過該連線提供，因此模型是在目的地執行，而非在你的資源中執行。結果為空並不能證明任何事：我們尚未驗證服務會以這種方式列出連線式模型 |
| B4.3 | 原生： `<your-deployment-name>`連線： `<connection-name>/<model-name>`模型名稱或閘道的別名，須向導師詢問，或從 **模型 > 連線** 入口網站中取得，因為清單不會顯示該資料 |
| B4.4 | 目的地的擁有者。他們可以刪除部署、輪換金鑰、撤銷專案的存取權、將別名指向另一個模型，或停用該模型。遭拒的請求會顯示為錯誤，但別名在不知情的情況下指向另一個模型則不會，因此 A3 要求以書面確認後端 |
| B5 | 它會列印提示「`FOUNDRY_MODEL_DEPLOYMENT` 看起來像專案連線 ('<connection-name>/<model-name>')」，而非部署名稱，因此此指令碼不會查詢它……它會傳送 <strong>不會進行</strong> 部署查詢。接着，它會將提示連同該參照一併傳送作為模型。如果服務拒絕該參照，指令碼會列印已說明的錯誤並停止，並指出沒有嘗試其他模型、連線或端點。在我們的即時執行中，虛構的參照遭拒，回應 HTTP 400 (找不到連線)，這表示服務會將斜線前面的部分視為連線名稱。未有測試真實連線 |

## 本指南未驗證的內容

| 未經驗證 | 重要性 |
|---|---|
| 專案端點上的 Responses 路由是否接受真實的 `<connection-name>/<model-name>` 直接呼叫時 (`01_first_response.py`) | 我們的專案沒有連線。虛構參照被視為連線名稱並遭拒 (HTTP 400)，無論透過此直接路由，還是呼叫代理程式時，均是如此 (`03_prompt_agent.py`). `03_prompt_agent.py` 並 `04_agent_framework.py` 將參照儲存在代理程式中，這是文件所述的用法 |
| 透過連線提供的部署是否會在清單中回報其連線名稱 | SDK 有一個 `connection_name` 欄位，但我們看到的真實清單沒有連線式部署 |
| 已刪除或無法連線的連線實際會回傳的狀態碼 | 虛構的連線回傳 HTTP 400。對於已刪除或無法連線的真實連線，指令碼會安全地處理，但確切提示可能有所不同 |
| 哪些角色可以列出部署和連線 | B 部分可能會顯示 `could not list` |
| 連線式模型的用量如何計費，以及適用哪項配額 | 請詢問目的地的擁有者 |
| 目的地必須向專案的受管理身分授予哪個角色 | Learn 頁面沒有指出任何角色 |

## 參考資料

* [代理程式的連線式模型 (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Microsoft Foundry 的角色型存取控制 (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [模型停用時間表 (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [應使用哪個 SDK 和端點 (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [返回 extra 的 README](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->