# 模型預先檢查

兩項簡單檢查，協助貢獻者以有日期的證據，確認某個
模型可在課堂中使用。任何依賴模型的範例合併或發布前，請先執行其中一項
檢查，並將輸出連同拉取請求一併保存。

| 工具 | 要回答的問題 | 檔案 |
|---|---|---|
| 生命週期預先檢查 | 在審查日期後的六個曆月內，這個雲端模型在此確切版本、區域和部署類型下，是否仍會提供服務？ | `lifecycle_preflight.py` |
| Foundry Local 預先檢查 | 在已固定 SDK 版本的機器上，是否可以在課堂中使用此 Foundry Local 別名？ | `foundry_local_preflight.py` |

兩個工具均只使用 Python 標準程式庫。每個工具都是一組純
函式，接收參考日期和資料，並傳回附有原因的判定，
以及一個精簡的命令列介面。生命週期預先檢查會讀取你提供的兩個 JSON 檔案，
而且不會發出網絡呼叫。Foundry Local 預先檢查會讀取
已儲存的目錄檔案；只有可選的 `--live` 探測才會使用已安裝的 SDK。
兩個工具都不會下載模型，也不會啟動 Foundry Local 服務。

| 結束代碼 | 判定 | 含義 |
|---|---|---|
| 0 | 已接受 | 每個項目均通過所有規則。 |
| 1 | 已拒絕 | 至少有一條規則拒絕了某個項目。 |
| 2 | 未執行 | 未能證明任何事項：沒有資料、沒有工具，或未登入。這不代表失敗，也不代表批准。無法剖析的命令列同樣會以 2 結束。 |

每個工具都會將 JSON 結果輸出到 stdout，並將簡短摘要輸出到 stderr。在
PowerShell 中，請從 `$LASTEXITCODE`. `--output PATH` 讀取結束代碼，亦會將
JSON 寫入 UTF-8 檔案。

已接受的結果是有日期的記錄，並非保證。供應商可能會更改時間表，
包括緊急退役的安排。請在合併前及發布前再次執行預先檢查，
其後每月執行一次，並在收到生命週期通知後立即再執行。這裡刻意不列出「安全」模型：
證據就是判定結果。預先檢查不會檢查雲端部署的權限、配額、
連線或工具支援情況。
。

## 執行測試

在存放庫根目錄執行：

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

測試無需網絡、Azure 訂用帳戶或 Foundry Local。測試會使用
中的檔案 `fixtures/` 和測試替身；如果預先檢查建立了
網絡連線，測試便會失敗。測試可在 Python 3.10、3.11、3.12、3.13、3.14 和 3.15.2 上通過。
(只在 Windows 上執行，日期為 2026-12-12)。部分測試會在測試檔案旁建立短暫 `scratch-*`
資料夾，並在測試後刪除；若測試中斷後仍有資料夾殘留，請將其刪除。
。

## 生命週期預先檢查

### 判定內容

對每個已發布的範例，預先檢查會取得模型、確切版本、
位置、部署類型和升級政策的元組，並與生命週期
記錄比對。隱藏依賴項，例如 (評分器、工具模型、代理程式定義或
路由器) 也會套用相同規則；任何依賴項不符合要求，都會令範例遭到拒絕。
部署名稱或環境變數並非模型身分：請記下它實際對應的內容。
。

截止日期為參考日期加六個曆月，並調整至該月最後一天：2026-12-11 得出 2027-06-11，而 2026-08-31 得出 2027-02-28。
只有在棄用日期和退役日期都嚴格晚於截止日期時，範例才會獲接受。
里程碑日期若落在截止日期當日，則會遭到拒絕。退役後，對模型的
請求會傳回
。 `410 Gone`.

此工具採取封閉失效原則。拒絕有兩種類型：

| 類型 | 情況 | 貢獻者可以採取的行動 |
|---|---|---|
| 已排除 | 證據顯示模型不符合要求：處於預覽、舊版、正在棄用、已棄用或已退役階段；里程碑落在期限範圍內；或升級政策或部署可能轉至另一版本。 | 選用其他模型。 |
| 未能核實 | 證據缺失、過時、互相矛盾，或涉及其他區域、部署類型或版本；又或日期只提供下限，且不晚於截止日期。 | 修正證據，或只提供本機練習。 |

### 下限和階段

記錄可以將日期標示為下限，意思是「不早於」。若下限晚於截止日期，便會通過；若下限在截止日期當日或之前，則無法核實，因為
無法確認實際日期是否較晚。只有在記錄指出
為
而且 `cloud` 為 `public` 時，才允許使用下限。 `fine_tuned` 發佈者是否遵循例外生命週期，應由審查者決定，而非 `false`工具。
。
。

不要只根據政策計算推導下限。已公布的
退役日期為 `gpt-5.2` 版本 `2025-12-11` 2027-06-08，比版本日期加 18 個月早三天
。因此，根據政策計算出的日期可能晚於實際日期。 (2027-06-11)只有在文件能保證該日期時，才記錄下限，並在證據中註明該文件。
。
。

只有 `GenerallyAvailable` (或 `GA`) 會通過。Models API 亦可能回報
`Stable`，預先檢查會將其視為未能核實：請在
退役時間表中確認階段，並將 `GenerallyAvailable` 連同證據一併記錄。

### 輸入

兩個 JSON 檔案。 `fixtures/lifecycle/` 中的範例展示了所有欄位。

清單是一個物件，內含 `samples` 列表 (也可直接使用列表)，每個已發布範例各有一個
項目：

| 欄位 | 含義 |
|---|---|
| `sample_path` | 使用該模型的筆記本、指令碼或課堂教材檔案。 |
| `publisher` | 可選。模型發佈者。 |
| `model` | 供應商所發布的模型名稱。 |
| `version` | 經審查的確切版本。 `latest`, `default`, `auto` 以及空值都會遭到拒絕。 |
| `location` | 部署所在的 Azure 區域。 |
| `deployment_type` | 部署 SKU，例如 `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` 亦可接受)。若政策可能令部署轉至其他版本，便會遭到拒絕。 |
| `resolved_version` | 可選。目前部署所提供服務的版本。若值與 `version` 不同，則會以別名已變更為由遭到拒絕。 |
| `dependencies` | 可選。隱藏依賴項，每項均包含一個 `role` 及相同的元組欄位，例如評分器模型。 |

生命週期資料是一個物件，內含 `records` 列表 (也可直接使用列表)
和 `authenticated`:

| 欄位 | 含義 |
|---|---|
| `model`, `version`, `location`, `deployment_type` | 記錄所描述的元組。涉及其他區域或部署類型的記錄，不能作為此項目的證據。 |
| `cloud`, `fine_tuned` | 若要允許下限，兩者都必須提供： `public` 和 `false`. |
| `stage` | `GenerallyAvailable` 或 `GA` 會通過。 `Preview` 和 `Legacy` 會被排除， `Deprecating`, `Deprecated` 和 `Retired`. |
| `deprecation_date`, `retirement_date` | 日期，例如 `2027-06-08` ，或日期及時間。缺少或無效的值均無法核實。 |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` 表示日期僅為下限。 |
| `deprecation_evidence`, `retirement_evidence` | 說明各日期的來源。必填。 |
| `sources` | 至少提供一個來源：文件連結或已執行的命令。 |
| `checked_utc` | 讀取資料的 UTC 日期。若檢查日期比參考日期早超過一個曆月，資料便會過時。 |
| `authenticated` | 自行聲明：預先檢查無法核實。 `false` 表示資料是在未登入的情況下匯出；這並非證據，執行結果為未執行。 |

### 執行方式

傳入 `--reference-date` ，確保輸出每天都相同；若要使用今天的 UTC 日期，
則省略此參數。

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  ACCEPTED  example-samples/eligible/chat-basic.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
  ACCEPTED  example-samples/eligible/chat-with-grader.ipynb  example-chat-model 2026-09-01
      next review on or before 2027-01-11
Decision: ACCEPTED (2 accepted, 0 rejected)
```

回歸測試清單包含 `gpt-5.2` 版本 `2025-12-11`, `gpt-4o-mini`
版本 `2024-07-18` ，以及一個棄用日期只出現在時間表註腳中的 Mistral 模型。三者在該日期均會遭到拒絕：
。

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_regression.json --lifecycle etc/model-preflight/fixtures/lifecycle/records.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-5.2-retires-inside-window.ipynb  gpt-5.2 2025-12-11
      - deprecation_not_after_cutoff (unverified): the deprecation lower bound 2026-12-11 is on or before the cutoff 2027-06-11, so the real date is not shown to be later
      - retirement_not_after_cutoff (excluded): the retirement on 2027-06-08 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/gpt-4o-mini-already-deprecated.ipynb  gpt-4o-mini 2024-07-18
      - stage_not_ga (excluded): stage 'Deprecating' is no longer generally available
      - unknown_deprecation_date (unverified): the deprecation date is missing or is not a valid date
      - retirement_not_after_cutoff (excluded): the retirement on 2027-04-14 is on or before the cutoff 2027-06-11
  REJECTED  example-samples/regression/mistral-document-ai-2512-footnote.ipynb  mistral-document-ai-2512 1
      - deprecation_not_after_cutoff (excluded): the deprecation on 2026-12-15 is on or before the cutoff 2027-06-11
      - retirement_not_after_cutoff (excluded): the retirement on 2027-02-15 is on or before the cutoff 2027-06-11
Decision: REJECTED (0 accepted, 3 rejected)
```

未登入時匯出的資料並非證據。執行結果為未
執行，且不會發出網絡呼叫：

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

若要審查自己的範例，請使用相同命令，並指定自己的檔案：

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

清單為空、檔案遺失或無法讀取，以及沒有任何記錄的生命週期檔案，同樣會被視為未執行，
因為沒有任何項目經過檢查。

### 閱讀結果

每個範例都會在 JSON `review_records` 列表中取得一項審查記錄。請將
該記錄貼到拉取請求中。

| 審查記錄欄位 | JSON 鍵 |
|---|---|
| 範例路徑 | `sample_path` |
| 模型和版本 | `model`, `version` 及 `resolved_version` |
| 位置 | `location` 及 `deployment_type` |
| 階段 | `stage` |
| 兩個里程碑的證據 | `deprecation.evidence` 及 `retirement.evidence`，各自連同其 `date` 及 `basis` (`exact` 或 `lower_bound`) |
| 來源 | `sources` |
| UTC 檢查日期 | `checked_utc` |
| 審查者 | `reviewer` |
| 截止日期 | `cutoff` |
| 判定 | `decision`, `rejection_kind` 及 `reasons` |
| 下次審查 | `next_review`：參考日期後一個月；若里程碑即將進入期限範圍，則應更早審查。只有已接受的範例才會有下次審查日期。 |

頂層鍵 `network_calls` 必定為 `0`。它是常數，並非
量度值：防護測試會檢查兩個工具是否都沒有匯入網絡模組，
以及執行期間是否沒有開啟任何通訊端。

### 以唯讀方式收集資料

使用唯讀資料來源，並在 `sources`:

- 中註明來源。模型退役時間表，以及 Microsoft Learn 上的退役政策：
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  和
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- 區域模型清單 (Models - List，API 2024-10-01)，會回報
  `lifecycleStatus` 及 `deprecation.inference`退役日期：
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  。Azure CLI 查詢 `az cognitiveservices model list --location <region>`
  會讀取區域模型中繼資料。此工具尚未核實其輸出格式，因此請手動將值複製到 JSON，
  並將命令註明為來源。
  。

根據 Learn 權限參考資料，列出模型需要
`Microsoft.CognitiveServices/locations/models/read` ，而列出部署則
需要 `Microsoft.CognitiveServices/accounts/deployments/read`。內建的
Reader 角色在 `*/read` 控制平面上具有相關權限，因此涵蓋兩者。這項資訊
來自文件，並未在任何訂用帳戶上執行驗證。

切勿在這些檔案中放入金鑰、權杖、租用戶或訂用帳戶 ID，或端點。
測試會掃描此資料夾中的檔案，檢查 GUID、Azure 資源路徑和
端點主機名稱、持有人權杖、類似金鑰的字串及使用者設定檔路徑，
但無法掃描你自己的檔案。

### 驗證共用部署 (（適用於）導師)

共用部署是指班級透過專案連線或閘道存取的部署。
以下步驟只會讀取中繼資料：

1. 讀取部署的模型名稱、版本及發行者 (`properties.model`),
   其 SKU (`sku.name`) 及其升級選項 (`properties.versionUpgradeOption`).
   Deployments - List 參考文件 (API 2024-10-01) 有相關說明：
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   此處未核實用於列出部署的 Azure CLI 命令。
2. 寫入一項清單項目。 `deployment_type` 是 SKU 名稱。將
   你審閱的版本填入 `version` 以及部署目前提供的版本
   填入 `resolved_version`；如不一致，便會遭拒。升級政策必須為
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` 而且
   `OnceCurrentVersionExpired` 可以將部署移至其他版本；而
   未明確指定版本的部署會取得一個可能變更的預設版本。
3. 列出隱藏依賴項 (評分器、工具模型、代理程式定義、
   路由器) 作為 `dependencies`.
4. 當專案連線或閘道位於模型前方時，請檢查
   兩端及實際的後端版本。連線正常並不代表模型已獲
   批准。
5. 任何版本、區域或 SKU 變更後、收到提供者通知後，以及每月，
   都要再次執行預先檢查。

## Foundry Local 預先檢查

### 檢查內容

檢查會依照以下次序執行。Python 和 SDK 來自環境，
目錄檢查使用兩個已儲存的目錄檔案，而探測則來自即時執行：

1. Python 版本為 3.11 至 3.14，這是已固定 SDK 的適用範圍。
2. 已安裝的 `foundry-local-sdk` 必須與已固定的版本完全一致。
3. 別名必須在目錄中。不得以其他模型替代。
4. 別名及其 CPU 變體必須來自 `Public` 來源，並具有
   `apache-2.0` 或 `MIT` 授權，而且 CPU 變體須列出下載大小。
   會報告大小，讓學員在下載前可以看到。
5. 代理程式課程要求目錄中的工具呼叫旗標為 true。若旗標為 false，
   或目錄沒有報告旗標，兩者均不符合資格。
6. 探測必須通過。模型是否獲接納取決於其實際表現，而非旗標：模型
   可能報告旗標為 true，但仍無法完成工具往返。聊天課程
   要求簡短回覆，而代理程式課程則要求完成工具往返。

如果沒有 `--live` 便無法進行探測，因此最佳結果為 NOT EXECUTED
(`probe_not_run`；若 `sdk_not_installed` 缺少 SDK，則會顯示)。只有通過的
探測才會標示為 ACCEPTED。遭拒的結果一定優先於 NOT EXECUTED 原因，兩者
都會列出。

此處會將缺少的別名視為拒絕。在課程中，請在程式碼執行時解析別名，
並以清晰訊息略過；絕不可改用其他模型。

### 儲存目錄

此工具會從兩個使用 Foundry Local CLI 儲存的目錄檔案讀取目錄：

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

首次執行該 CLI 時會啟動 Foundry Local 服務，並可能下載執行
提供者。預先檢查絕不會執行 CLI。Windows PowerShell 5.1
重新導向輸出時會以 UTF-16 寫入 `>`；此工具只讀取 UTF-8，並會報告
`catalog_unreadable` 而不會自行猜測。

### 執行

代理程式課程使用目錄旗標為 false 的別名：

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen3-embedding-0.6b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen3-embedding-0.6b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen3-embedding-0.6b-generic-cpu:1, download 495 MB, licence apache-2.0, tool flag False
  - tool_flag_false: the catalog says this alias does not support tool calling
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: REJECTED
```

檢查日期是今天的 UTC 日期。此電腦沒有 Foundry Local，因此
拒絕結果會與 NOT EXECUTED 原因一併列出。若某別名通過
所有目錄檢查，但電腦沒有 Foundry Local，結果會是 NOT EXECUTED，這
絕不代表失敗，也絕不會觸發下載：

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python 和 SDK

| Python | 已安裝的 SDK | 結果 |
|---|---|---|
| 3.11 至 3.14 | `foundry-local-sdk` 2.4.1 | 繼續進行目錄檢查。 |
| 3.11 至 3.14 | 任何其他版本 | REJECTED， `sdk_outside_pin`. |
| 3.11 至 3.14 | 沒有 | NOT EXECUTED， `sdk_not_installed`. |
| 3.15 或以上，或低於 3.11 | 任何版本 | REJECTED， `python_version_unsupported`. |

在課程的 requirements 中固定 SDK 版本，例如：

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 和 2.5.0 的 wheel 宣告 `Requires-Python: <3.15,>=3.11`。若沒有這個
標記，Python 3.15 上的 pip 會靜默解析至舊版 1.2.x 系列 (已發現
1.2.4) ，而不是直接報錯。加上此標記後，pip 會明確報錯。絕不可執行
`pip install foundry-local`：該名稱是無關的第三方佔位項目。
請從機構批准的套件來源安裝。預先檢查的限制
比 pip 的 `==`更嚴格：預發行版、後發行版或本機版本，例如
`2.4.1+cpu` 都會 `sdk_outside_pin`.

選定固定版本時記錄的冒煙測試顯示，官方天氣工具流程在
SDK 2.2.1、2.3.0、2.3.1、2.4.0 `qwen2.5-0.5b` 及 2.4.1 上能正確作答，而 SDK 2.5.0 則拒絕該流程。更改固定版本前，
請先執行即時探測。
固定版本。

### 即時探測

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

使用 `--live` 且沒有目錄檔案時，別名和變體清單會來自
已安裝的 SDK。若有兩個目錄檔案，目錄資料會由檔案提供，而 SDK
只會用於探測。 `--cache-dir` 會指示 SDK 使用模型快取。

- 變體必須已在本機快取中。未快取的變體會
  略過 (並標示為 NOT EXECUTED， `probe_skipped`) 絕不會下載。
- 聊天課程在回覆為 1 至 40 個字時即算通過。
- 代理程式課程會使用唯讀工具完成往返，
  `lookup_course_topic`：模型必須呼叫工具、使用正確名稱及
  有效引數，查詢必須找到相關主題，而最終答案必須
  使用查詢結果。
- 探測錯誤文字會截短至 500 個字元。當中可能包含本機路徑，因此
  分享前請先閱讀。
- 預先檢查絕不會呼叫 SDK 中用來下載模型或
  執行提供者、註冊模型或啟動網絡服務的函式。如果程式碼出現其中
  任何一個名稱，測試便會失敗。
- 尚未在真實 SDK 上執行即時路徑。請參閱本檔案末尾。

### 本機模型生命週期

找不到 Foundry Local 生命週期或淘汰政策。請在提取要求中記錄「未找到
通知」，並註明日期及你查閱的來源，並在發布前及每月
再次檢查。預先檢查無法代你完成此事，
只能察覺別名已從目錄中移除 (`alias_missing`).

較新的 `phi-3` 別名會附加警告 `older_family`：新
範例應優先採用較新的系列。這是保持新穎的偏好，而非淘汰通知；警告
絕不會改變判定。

## 規則及其測試

每項規則、NOT EXECUTED 原因及警告都有一項名為 `test_` 並附有其
程式碼的測試。在 `tests/test_guards.py` 中的防護測試會在這些表格與
程式碼不一致時失敗。

### 生命週期規則

| 規則 | 類別 | 含義 | 測試 |
|---|---|---|---|
| `inventory_incomplete` | 未核實 | 缺少範例路徑、模型、位置或部署類型。 | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | 未核實 | 版本為空、latest、default 或 auto，而非經審閱的確切版本。 | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | 排除 | 部署解析出的版本與經審閱的版本不同。 | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | 排除 | 升級政策可能會將部署移至其他版本。 | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | 未核實 | 沒有記錄升級政策。 | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | 未核實 | 沒有此模型及版本的生命週期記錄。 | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | 未核實 | 記錄涵蓋其他位置，因此沒有證據適用於此位置。 | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | 未核實 | 記錄涵蓋其他部署類型，因此沒有證據適用於此部署類型。 | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | 未核實 | 同一組合的兩筆記錄在階段或日期上有出入。 | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | 排除 | 階段為預覽。 | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | 排除 | 階段為舊版。 | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | 排除 | 階段為即將棄用、已棄用或已淘汰。 | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | 未核實 | 階段並非正式發佈，且不是預先檢查已知的階段 (例如 Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | 未核實 | 棄用日期缺失或不是有效日期。 | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | 未核實 | 淘汰日期缺失或不是有效日期。 | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | 排除 | 棄用日期在截止日期當日或之前 (若日期只是下限，則為未核實). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | 排除 | 淘汰日期在截止日期當日或之前 (若日期只是下限，則為未核實). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | 未核實 | 下限僅適用於公有雲及未經微調的模型。 | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | 未核實 | 里程碑沒有證據文字說明日期的來源。 | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | 未核實 | 記錄沒有列出來源。 | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | 未核實 | 缺少 UTC 檢查日期、日期無效，或晚於參考日期。 | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | 未核實 | 檢查日期比參考日期早超過一個曆月。 | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | 若依賴項 | 遭拒或未核實 (隱藏依賴項（評分器、工具模型、代理程式定義、路由器）) 未能通過相同規則。 | `LifecycleRuleTests.test_ineligible_dependency` |

### 生命週期：NOT EXECUTED

| 原因 | 類別 | 含義 | 測試 |
|---|---|---|---|
| `no_inventory` | 未執行 | 清單沒有列出已提供的範例，因此沒有任何項目經過檢查。 | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | 未執行 | 沒有生命週期記錄，因此無法提供任何證據。 | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | 未執行 | 生命週期資料匯出時未有登入，因此不構成證據。 | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | 未執行 | 資料檔案缺失、不是 UTF-8 JSON，或格式不正確。 | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local 規則

| 規則 | 類別 | 含義 | 測試 |
|---|---|---|---|
| `python_version_unsupported` | 已拒絕 | Python 版本不在 3.11 至 3.14 之間，即超出已固定 SDK 的適用範圍。 | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | 已拒絕 | 已安裝的 foundry-local-sdk 與已固定版本不完全一致。 | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | 已拒絕 | 別名不在目錄中。不得以其他模型替代。 | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | 已拒絕 | 別名記錄或其 CPU 變體並非來自 Public 來源。 | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | 已拒絕 | 缺少授權，或授權並非 apache-2.0 或 MIT。 | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | 已拒絕 | 別名沒有 CPU 變體。 | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | 已拒絕 | CPU 變體沒有列出下載大小。 | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | 已拒絕 | 代理程式課程需要呼叫工具，但目錄旗標為 false。 | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | 已拒絕 | 代理程式課程需要呼叫工具，但目錄沒有旗標。 | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | 已拒絕 | 探測已執行，但模型未能通過，不論旗標設定為何。 | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local：未執行

| 原因 | 類型 | 含義 | 測試 |
|---|---|---|---|
| `sdk_not_installed` | 未執行 | 未有安裝 foundry-local-sdk，因此此處沒有 Foundry Local。 | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | 未執行 | 沒有提供目錄資料。請傳入兩個目錄檔案，或使用 --live。 | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | 未執行 | 目錄檔案遺失、不是 UTF-8 JSON，或格式不正確。 | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | 未執行 | 沒有要求執行即時探測。請在變體已快取的情況下傳入 --live。 | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | 未執行 | 本機模型快取中沒有此變體；此預檢不會下載任何內容。 | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | 未執行 | 無法開啟即時執行階段。 | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local：警告

| 警告 | 類型 | 含義 | 測試 |
|---|---|---|---|
| `older_family` | 警告 | phi-3 系列較舊；新範例應優先採用較新的系列。 | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | 警告 | 探測已完成，但關閉 SDK 時發生錯誤。 | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## 其他情況及其測試

| 情況 | 測試 |
|---|---|
| 有證據支持且符合資格的組合，在兩個里程碑日期均較晚時會獲接納 | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| 里程碑日期在截止日期當日會遭拒絕 | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| 下限在截止日期翌日會獲接納 | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| 任何一個里程碑日期落在時限內，樣本便會遭拒絕 | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| 截止日期會調整至月底 | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` 版本 2025-12-11，淘汰日期為 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` 版本 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| 只有註腳提及的棄用事項 | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| 每個拒絕測試樣本都會觸發各自的規則 | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| 已棄用的評分器會拒絕該樣本 | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| 未經驗證的匯出為未執行 | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| 每種生命週期結果均回報零次網絡呼叫 | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| 聊天課程只會在探測通過後獲接納 | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| 代理程式課程只會在工具往返測試通過後獲接納 | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| 沒有 Foundry Local 的機器會顯示未執行，且不會開啟任何內容 | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| 即時執行不會處理未快取的變體 | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## 測試資料

所有測試資料均為離線 JSON，並附有一個 `description`。當中沒有租戶、
訂閱、部署名稱、金鑰或端點。

| 測試資料 | 內容 |
|---|---|
| `lifecycle/records.json` | 生命週期記錄。 `gpt-5.2`, `gpt-4o-mini` 及 `mistral-document-ai-2512` 記錄中保存了從區域模型清單及 2026-12-11 的淘汰時間表讀取的值 (該 `gpt-5.2` 棄用日期是下限)。每筆 `example-*` 記錄均為合成資料。 |
| `lifecycle/records_unauthenticated.json` | 未登入便嘗試匯出。 |
| `lifecycle/inventory_eligible.json` | 在 2026-12-11 獲接納的合成樣本。 |
| `lifecycle/inventory_regression.json` | 三個回歸樣本，全部在 2026-12-11 遭拒絕。 |
| `lifecycle/inventory_rejections.json` | 每個都會觸發一項規則的合成樣本。 |
| `lifecycle/inventory_empty.json` | 沒有樣本：未執行。 |
| `foundry_local/aliases.json` | 以下格式 `foundry model list -o json`：九筆從真實匯出內容複製的記錄，以及三筆合成 `example-*` 來源、授權及大小規則的記錄。 |
| `foundry_local/variants.json` | 以下格式 `foundry model list --variants -o json`，真實資料與合成資料的比例相同。 |
| `foundry_local/environments.json` | 具名的 Python 和 SDK 組合，包括 Python 3.15，以及 SDK 2.5.0 和 1.2.4。這些是描述，並非真實的直譯器。 |
| `foundry_local/probe_results.json` | 用作測試替身的探測結果。兩項失敗記錄取自 SDK 2.5.0；通過及未快取的格式則是構造出來的。 |

清單中的路徑只是佔位符，並非此儲存庫中的檔案。
真實記錄中的日期於 2026-12-11 讀取，日後會過時：在依據這些日期作出新決定前，請從來源
重新取得日期。

## 未經驗證的事項

- 尚未使用真實 SDK 執行 Foundry Local 即時探測。測試
  只透過假 SDK 對其進行測試 (`tests/_fake_sdk.py`).
- 尚未驗證初始化 SDK 或列出其目錄是否會發出
  網絡請求。請假設 `--live` 可能會使用網絡。
- 尚未驗證 SDK 目錄如何對應至 `Public` 來源。在一次
  記錄的執行中，SDK 列出了 52 個別名，而 CLI 列出了 53 個，且沒有
  `deepseek-r1-1.5b`。即時目錄會將該別名回報為 `alias_missing` ，而
  CLI 匯出則回報為 `no_cpu_variant`。兩者均會遭拒絕。
- 的輸出格式 `az cognitiveservices model list` 以及列出部署項目的指令，其輸出格式
  均未經驗證。
- 記錄中的失敗使用 SDK 2.5.0，而非鎖定版本 2.4.1。
  `lookup_course_topic` 探測尚未在 2.4.1 上執行。
- 假設每個別名只有一個 CPU 變體：清單中列出的第一個。
- 沒有時區偏移量的日期和時間會視為 UTC。
- 防護測試是警報觸發器，並非證明。它們會檢查匯入項目和名稱，
  無法證明沒有任何程式碼路徑會連接網絡。
- 測試只在 Windows 上執行，使用 Python 3.10 至 3.15.2。Python 3.15 的
  Foundry Local 預檢情況是透過描述的環境檢查，
  而非在真實的 3.15 直譯器上使用 SDK 檢查，因為鎖定版本的 SDK
  不支援 3.15。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->