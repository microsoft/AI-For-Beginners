# 模型預檢

兩項簡單檢查，協助貢獻者以有日期的證據表明
模型可在課堂中使用。合併或發布依賴模型的範例前，先執行其中一項
檢查，並將輸出連同提取要求一併保留。

| 工具 | 要回答的問題 | 檔案 |
|---|---|---|
| 生命週期預檢 | 在審核日期起計六個曆月後，這個雲端模型在此確切版本、區域和部署類型下是否仍提供服務？ | `lifecycle_preflight.py` |
| Foundry Local 預檢 | 在安裝了固定版本 SDK 的電腦上，是否可在課堂中使用這個 Foundry Local 別名？ | `foundry_local_preflight.py` |

兩項工具只使用 Python 標準程式庫。每項都是一組純函式，接收
參考日期和資料，並連同原因傳回判定，另配備精簡的命令列介面。生命週期預檢會讀取你提供的兩個 JSON 檔案，
不會進行網絡呼叫。Foundry Local 預檢會讀取已儲存的目錄檔案；只有可選的
探測程序
會使用已安裝的 SDK。 `--live` 會使用已安裝的 SDK。
兩項工具都不會下載模型或啟動 Foundry Local 服務。

| 結束代碼 | 判定 | 意思 |
|---|---|---|
| 0 | ACCEPTED | 每個項目都通過所有規則。 |
| 1 | REJECTED | 至少有一條規則拒絕了某個項目。 |
| 2 | NOT EXECUTED | 未能證明任何事項：沒有資料、工具或登入狀態。這不代表失敗，也不代表批准。無法解析的命令列也會以 2 結束。 |

每項工具都會在 stdout 輸出 JSON 結果，並在 stderr 輸出簡短摘要。在
PowerShell 中，從 `$LASTEXITCODE`. `--output PATH` 也會將
JSON 寫入 UTF-8 檔案。

接受結果是有日期的記錄，而非保證。供應商可能會更改時間表，
包括緊急停用。合併前和發布前都要重新執行預檢，其後每月執行，
並在收到生命週期通知後立即執行。刻意不提供「安全」模型清單：
證據就是判定。預檢不會檢查雲端部署的權限、配額、
連線或工具支援情況。
連線或工具支援情況。

## 執行測試

在儲存庫根目錄執行：

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

測試不需要網絡、Azure 訂用帳戶或 Foundry Local。測試會使用
中的檔案 `fixtures/` 和測試替身；若預檢開啟網絡連線，測試就會失敗。測試可在 Python 3.10、3.11、3.12、3.13、3.14 和 3.15.2 上通過
上通過
(只在 Windows 上執行，日期為 2026-12-12)。部分測試會在測試檔案旁建立短暫存在的 `scratch-*`
資料夾，並在完成後移除；若執行中斷後仍有資料夾，請刪除。
資料夾，並在完成後移除；若執行中斷後仍有資料夾，請刪除。

## 生命週期預檢

### 判定內容

對於每個已發布的範例，預檢會取得模型、確切版本、
位置、部署類型和升級政策的組合，並對照生命週期
記錄。隱藏相依項目 (評分器、工具模型、代理程式定義或
路由器) 都採用相同規則；任何相依項目不合格，範例便會遭拒。
部署名稱或環境變數並非模型識別資料：請記錄它解析出的內容。
部署名稱或環境變數並非模型識別資料：請記錄它解析出的內容。

截止日期為參考日期加六個曆月，並限制在該月最後一天：2026-12-11 得出 2027-06-11，而 2026-08-31 得出 2027-02-28。只有在棄用日期和停用日期
都嚴格晚於截止日期時，範例才會獲接受。剛好落在截止日期的里程碑會被拒絕。停用後，對模型的請求會傳回
都嚴格晚於截止日期時，範例才會獲接受。剛好落在截止日期的里程碑會被拒絕。停用後，對模型的請求會傳回
都嚴格晚於截止日期時，範例才會獲接受。剛好落在截止日期的里程碑會被拒絕。停用後，對模型的請求會傳回
都嚴格晚於截止日期時，範例才會獲接受。剛好落在截止日期的里程碑會被拒絕。停用後，對模型的請求會傳回 `410 Gone`.

工具採取預設拒絕策略。拒絕分為兩種：

| 類型 | 情況 | 貢獻者可採取的行動 |
|---|---|---|
| 排除 | 證據顯示模型不合適：處於預覽、舊版、即將棄用、已棄用或已停用階段；里程碑落在期限內；或升級政策或部署可能轉用其他版本。 | 選擇其他模型。 |
| 未核實 | 證據缺失、過時、互相矛盾，或涉及其他區域、部署類型或版本；又或者日期僅為下限，並非晚於截止日期。 | 修正證據，或只提供本機練習。 |

### 下限和階段

記錄可以將日期標示為下限，意思是「不早於」。較
截止日期晚的下限會通過；在截止日期當日或之前的下限則屬未核實，因為
無法確定實際日期較晚。只有當記錄註明
為 `cloud` 且 `public` 為 `fine_tuned` 時，才可使用下限。 `false`是否
發布者會遵守例外生命週期，由審核者決定，而非
工具決定。

不要單憑政策計算得出下限。已公布的
停用日期 `gpt-5.2` 版本 `2025-12-11` 是 2027-06-08，比
版本日期加 18 個月 (2027-06-11)早三日，因此根據政策
計算出的日期可能晚於實際日期。只有在文件作出保證時，才記錄下限，
並在證據中列明該文件。

只有 `GenerallyAvailable` (或 `GA`) 才會通過。Models API 亦可能回報
`Stable`，預檢會將其視為未核實：請在
停用時間表中確認階段，並連同證據記錄 `GenerallyAvailable` 。

### 輸入

兩個 JSON 檔案。中的測試資料 `fixtures/lifecycle/` 展示所有欄位。

清單是一個包含 `samples` 清單的物件 (亦可直接使用清單)，每個已發布範例各有一個
項目：

| 欄位 | 意思 |
|---|---|
| `sample_path` | 使用該模型的筆記本、指令碼或課程檔案。 |
| `publisher` | 可選。模型發布者。 |
| `model` | 供應商發布的模型名稱。 |
| `version` | 已審核的確切版本。 `latest`, `default`, `auto` 以及空值都會被拒絕。 |
| `location` | 部署所在的 Azure 區域。 |
| `deployment_type` | 部署 SKU，例如 `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` 亦會接受)。可能令部署轉用其他版本的政策會被拒絕。 |
| `resolved_version` | 可選。部署目前提供的版本。若其值與 `version` 不同，則會被拒絕，因為別名已轉移。 |
| `dependencies` | 可選。隱藏相依項目，每項均包含 `role` 和相同的組合欄位，例如評分器模型。 |

生命週期資料是一個包含 `records` 清單的物件 (亦可直接使用清單)
和 `authenticated`:

| 欄位 | 意思 |
|---|---|
| `model`, `version`, `location`, `deployment_type` | 記錄所描述的組合。關於其他區域或部署類型的記錄，不能作為此項的證據。 |
| `cloud`, `fine_tuned` | 要允許下限，兩者都必須符合： `public` 和 `false`. |
| `stage` | `GenerallyAvailable` 或 `GA` 才會通過。 `Preview` 和 `Legacy` 會被排除， `Deprecating`, `Deprecated` 和 `Retired`. |
| `deprecation_date`, `retirement_date` | 日期，例如 `2027-06-08` 或日期和時間。缺少或無效的值均視為未核實。 |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` 當日期僅為下限時。 |
| `deprecation_evidence`, `retirement_evidence` | 說明各日期來源的文字。必填。 |
| `sources` | 至少一個來源：文件連結或已執行的命令。 |
| `checked_utc` | 讀取資料時的 UTC 日期。若檢查日期比參考日期早超過一個曆月，資料便屬過時。 |
| `authenticated` | 自行聲明：預檢無法核實。 `false` 表示資料是在未登入的情況下匯出；這並非證據，執行結果為 NOT EXECUTED。 |

### 執行

傳入 `--reference-date` 以確保每天的輸出都相同；省略此參數
則使用今天的 UTC 日期。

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
版本 `2024-07-18` 以及一個只在時間表註腳中標示棄用日期的 Mistral 模型。三者在該日期都會被拒絕：
以及一個只在時間表註腳中標示棄用日期的 Mistral 模型。三者在該日期都會被拒絕：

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

在未登入的情況下匯出的資料並非證據。執行結果為 NOT
EXECUTED，而且不會進行網絡呼叫：

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

若要審核自己的範例，請使用相同命令並指定自己的檔案：

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

清單為空、檔案缺失或無法讀取，以及沒有記錄的生命週期檔案，也會得到 NOT EXECUTED，
因為沒有任何項目經過檢查。

### 閱讀結果

每個範例都會在 JSON `review_records` 清單中取得一筆審核記錄。請將
該記錄貼到提取要求中。

| 審核記錄欄位 | JSON 索引鍵 |
|---|---|
| 範例路徑 | `sample_path` |
| 模型和版本 | `model`, `version` 和 `resolved_version` |
| 位置 | `location` 和 `deployment_type` |
| 階段 | `stage` |
| 兩個里程碑的證據 | `deprecation.evidence` 和 `retirement.evidence`，各自包含其 `date` 和 `basis` (`exact` 或 `lower_bound`) |
| 來源 | `sources` |
| UTC 檢查日期 | `checked_utc` |
| 審核者 | `reviewer` |
| 截止日期 | `cutoff` |
| 判定 | `decision`, `rejection_kind` 和 `reasons` |
| 下次審核 | `next_review`：參考日期後一個月，或在里程碑即將進入期限範圍時更早。只有已接受的範例才會有下次審核日期。 |

頂層索引鍵 `network_calls` 一律是 `0`。它是常數，不是
量度值：防護測試會檢查兩項工具都沒有匯入網絡模組，並確保執行時不會開啟任何通訊端。
量度值：防護測試會檢查兩項工具都沒有匯入網絡模組，並確保執行時不會開啟任何通訊端。

### 以唯讀方式收集資料

使用唯讀來源，並在 `sources`:

- 列明來源。模型停用時間表及 Microsoft Learn 上的停用政策：
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  和
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- 區域模型清單 (Models - List，API 2024-10-01)，其會回報
  `lifecycleStatus` 和 `deprecation.inference`，即停用日期：
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI 查詢 `az cognitiveservices model list --location <region>`
  會讀取區域模型中繼資料。此工具尚未核實其輸出格式，
  因此請手動將值複製到 JSON，並將命令列為
  來源。

根據 Learn 權限參考資料，列出模型需要
`Microsoft.CognitiveServices/locations/models/read` ，而列出部署需要
。內置的 `Microsoft.CognitiveServices/accounts/deployments/read`Reader 角色在控制平面上具備
權限， `*/read` 因此同時涵蓋兩者。這些資料
來自文件，並非透過訂用帳戶實際執行所得。

切勿在這些檔案中放入金鑰、權杖、租用戶或訂用帳戶 ID，或端點。
測試會掃描此資料夾中的檔案，尋找 GUID、Azure 資源路徑和
端點主機名稱、承載者權杖、類似金鑰的字串和使用者設定檔路徑，
但無法掃描你自己的檔案。

### 驗證共用部署 (導師)

共用部署是指班級透過專案連線或閘道存取的部署。
以下步驟只會讀取中繼資料：

1. 讀取部署的模型名稱、版本及發佈者 (`properties.model`),
   其 SKU (`sku.name`) 及其升級選項 (`properties.versionUpgradeOption`).
   Deployments - List 參考文件 (API 2024-10-01) 有以下說明：
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   此處未有核實用於列出部署的 Azure CLI 命令。
2. 撰寫一項清單記錄。 `deployment_type` 是 SKU 名稱。將
   你審閱的版本填入 `version` 並將部署目前提供的版本
   填入 `resolved_version`；如不相符，便會遭拒。升級原則必須為
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` 而且
   `OnceCurrentVersionExpired` 可將部署升級至其他版本；
   沒有明確指定版本的部署則會取得可能變更的預設版本。
3. 列出隱藏相依項 (評分器、工具模型、代理程式定義、
   路由器) 亦須遵循相同規則 `dependencies`.
4. 當專案連線或閘道位於模型前端時，請檢查
   兩端及實際後端版本。連線可正常運作並不代表模型已獲
   批准。
5. 任何版本、區域或 SKU 變更後，收到提供者通知後，以及每月，
   都要再次執行預檢。

## Foundry Local 預檢

### 檢查項目

檢查會按以下次序執行。Python 和 SDK 取自環境，
型錄檢查使用兩個已儲存的型錄檔案，而探測則透過即時執行進行：

1. Python 版本為 3.11 至 3.14，亦即固定 SDK 的適用範圍。
2. 已安裝的 `foundry-local-sdk` 必須與固定版本完全一致。
3. 別名必須在型錄中。不得以其他模型代替。
4. 別名及其 CPU 變體必須來自 `Public` 來源，並具備
   `apache-2.0` 或 `MIT` 授權；CPU 變體亦須列出下載大小。
   系統會報告大小，讓學員在下載前查看。
5. 代理程式課程要求型錄的工具呼叫旗標為 true。若旗標為 false，
   或型錄沒有報告旗標，兩種情況都不符合資格。
6. 探測必須通過。是否接納模型取決於其實際表現，而非旗標：模型
   即使報告旗標為 true，仍可能無法完成工具往返。聊天課程
   需要簡短回覆，而代理程式課程則需要工具往返。

若沒有 `--live` 便不會進行探測，因此最佳結果為 NOT EXECUTED
(`probe_not_run`；如果 `sdk_not_installed` SDK 不存在，則會得到此結果)。只有通過的
探測才會標記為 ACCEPTED。遭拒的結果一律優先於 NOT EXECUTED 原因，兩者
都會列出。

別名不存在時會在此遭拒。課程中應在程式碼內於執行時解析別名，並以清晰訊息略過；切勿以其他模型代替。
別名不存在時會在此遭拒。課程中應在程式碼內於執行時解析別名，並以清晰訊息略過；切勿以其他模型代替。

### 儲存型錄

此工具會從兩個由 Foundry Local CLI 儲存的檔案讀取型錄：

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

首次執行該 CLI 時會啟動 Foundry Local 服務，亦可能下載
執行提供者。預檢絕不會執行 CLI。Windows PowerShell 5.1
重新導向輸出時會以 UTF-16 寫入 `>`；此工具只讀取 UTF-8，並會報告
`catalog_unreadable` 而不會自行猜測。

### 執行方式

使用型錄旗標為 false 的別名執行代理程式課程：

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
所有型錄檢查，但電腦沒有 Foundry Local，結果會是 NOT EXECUTED；這
絕不代表失敗，也不會觸發下載：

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
| 3.11 至 3.14 | `foundry-local-sdk` 2.4.1 | 繼續進行型錄檢查。 |
| 3.11 至 3.14 | 任何其他版本 | REJECTED， `sdk_outside_pin`. |
| 3.11 至 3.14 | 無 | NOT EXECUTED， `sdk_not_installed`. |
| 3.15 或以上，或低於 3.11 | 任何版本 | REJECTED， `python_version_unsupported`. |

在課程的 requirements 中固定 SDK 版本，例如：

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 和 2.5.0 的 wheel 宣告 `Requires-Python: <3.15,>=3.11`。若沒有此
標記，Python 3.15 上的 pip 會靜默解析至舊版 1.2.x 系列 (曾
被載入) 而非報錯。加入此標記後，pip 會明確報錯。切勿執行
`pip install foundry-local`：該名稱是無關的第三方佔位套件。
請從組織核准的套件來源安裝。預檢的規則
比 pip 的規則更嚴格 `==`：預先發佈版、後續發佈版或本機版本（例如
`2.4.1+cpu` ）都會 `sdk_outside_pin`.

選定固定版本時記錄的冒煙測試顯示，官方天氣工具流程在
SDK 2.2.1、2.3.0、2.3.1、2.4.0 `qwen2.5-0.5b` 及 2.4.1 上均能正確作答，而 SDK 2.5.0 則拒絕該流程。更改固定版本前，
請先執行即時探測。
請先執行即時探測。

### 即時探測

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

使用 `--live` 且沒有型錄檔案時，別名和變體清單會來自
已安裝的 SDK。若有兩個型錄檔案，型錄便由檔案提供，而 SDK
只用於探測。 `--cache-dir` 會將 SDK 指向模型快取。

- 變體必須已在本機快取中。未快取的變體會
  略過 (並標記為 NOT EXECUTED， `probe_skipped`) 絕不會下載。
- 聊天課程若回覆包含 1 至 40 個字詞，即視為通過。
- 代理程式課程須透過唯讀工具完成往返：
  `lookup_course_topic`模型必須呼叫工具、使用正確名稱及
  有效引數；查詢必須找到主題，而最終答案必須
  使用查詢結果。
- 探測錯誤文字會截短至 500 個字元。當中可能包含本機路徑，
  分享前請先閱讀。
- 預檢絕不會呼叫 SDK 中用來下載模型或
  執行提供者、註冊模型或啟動網絡服務的函式。如果程式碼出現
  其中任何一個函式名稱，測試便會失敗。
- 即時執行流程尚未在真實 SDK 上執行。請參閱本檔案末尾。

### 本機模型生命週期

找不到 Foundry Local 生命週期或退役政策。在 pull request 中記錄「找不到
通知」，並附上日期及你檢查過的來源；發佈前及每月再次
檢查。預檢無法代你完成這件事，
只能留意別名是否已從型錄中移除 (`alias_missing`).

較新的 `phi-3` 別名會新增警告 `older_family`：新
範例應優先採用較新的系列。這是對新鮮度的偏好，不是退役通知；警告
絕不會改變判定。

## 規則及其測試

每條規則、NOT EXECUTED 原因及警告都有名為 `test_` 及其
程式碼的測試。在 `tests/test_guards.py` 中的防護測試會在這些表格與
程式碼不一致時失敗。

### 生命週期規則

| 規則 | 類別 | 含義 | 測試 |
|---|---|---|---|
| `inventory_incomplete` | 未核實 | 缺少範例路徑、模型、位置或部署類型。 | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | 未核實 | 版本為空、latest、default 或 auto，而非已審閱的確切版本。 | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | 排除 | 部署解析出的版本與已審閱版本不同。 | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | 排除 | 升級原則可能會將部署升級至其他版本。 | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | 未核實 | 未記錄升級原則。 | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | 未核實 | 沒有該模型及版本的生命週期記錄。 | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | 未核實 | 記錄涵蓋其他位置，因此沒有證據適用於此位置。 | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | 未核實 | 記錄涵蓋其他部署類型，因此沒有證據適用於此部署類型。 | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | 未核實 | 同一組合的兩筆記錄在階段或日期上互相矛盾。 | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | 排除 | 階段為預覽版。 | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | 排除 | 階段為舊版。 | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | 排除 | 階段為即將棄用、已棄用或已退役。 | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | 未核實 | 階段並非正式發佈，亦非預檢已識別的階段 (例如 Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | 未核實 | 棄用日期缺失或並非有效日期。 | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | 未核實 | 退役日期缺失或並非有效日期。 | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | 排除 | 棄用日期在截止日期當日或之前 (若日期為下限，則為未核實). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | 排除 | 退役日期在截止日期當日或之前 (若日期為下限，則為未核實). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | 未核實 | 下限只適用於公用雲端及未經微調的模型。 | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | 未核實 | 里程碑沒有說明日期來源的證據文字。 | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | 未核實 | 記錄沒有列出來源。 | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | 未核實 | 缺少 UTC 檢查日期、日期無效，或晚於參考日期。 | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | 未核實 | 檢查日期比參考日期早超過一個曆月。 | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | 排除；若相依項為以下類型，則為未核實： | 隱藏相依項 (評分器、工具模型、代理程式定義、路由器) 未能通過相同規則。 | `LifecycleRuleTests.test_ineligible_dependency` |

### 生命週期：NOT EXECUTED

| 原因 | 類別 | 含義 | 測試 |
|---|---|---|---|
| `no_inventory` | 未執行 | 清單沒有列出任何已發佈範例，因此沒有進行檢查。 | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | 未執行 | 沒有生命週期記錄，因此沒有可作證明的資料。 | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | 未執行 | 生命週期資料是在未登入的情況下匯出，並非證據。 | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | 未執行 | 資料檔案缺失、不是 UTF-8 JSON，或格式不正確。 | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local 規則

| 規則 | 類別 | 含義 | 測試 |
|---|---|---|---|
| `python_version_unsupported` | 遭拒 | Python 版本不在 3.11 至 3.14 範圍內；此為固定 SDK 的適用範圍。 | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | 遭拒 | 已安裝的 foundry-local-sdk 並非固定的確切版本。 | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | 遭拒 | 別名不在型錄中。不得以其他模型代替。 | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | 遭拒 | 別名記錄或其 CPU 變體並非來自 Public 來源。 | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | 遭拒 | 缺少授權，或授權不是 apache-2.0 或 MIT。 | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | 遭拒 | 別名沒有 CPU 變體。 | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | 遭拒 | CPU 變體沒有列出下載大小。 | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | 已拒絕 | 代理程式課程需要呼叫工具，但目錄旗標為 false。 | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | 已拒絕 | 代理程式課程需要呼叫工具，但目錄沒有旗標。 | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | 已拒絕 | 探測已執行，但模型未能通過，不論旗標值為何。 | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local：未執行

| 原因 | 類型 | 含義 | 測試 |
|---|---|---|---|
| `sdk_not_installed` | 未執行 | 未有安裝 foundry-local-sdk，因此這裏沒有 Foundry Local。 | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | 未執行 | 未提供目錄資料。請傳入兩個目錄檔案，或使用 --live。 | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | 未執行 | 目錄檔案遺失、不是 UTF-8 JSON，或格式不正確。 | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | 未執行 | 未要求進行即時探測。請在變體已快取的情況下傳入 --live。 | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | 未執行 | 變體不在本機模型快取中；此預檢不會下載任何內容。 | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | 未執行 | 無法開啟即時執行階段。 | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local：警告

| 警告 | 類型 | 含義 | 測試 |
|---|---|---|---|
| `older_family` | 警告 | phi-3 系列較舊；新範例應優先使用較新的系列。 | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | 警告 | 探測已完成，但關閉 SDK 時發生錯誤。 | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## 其他案例及其測試

| 案例 | 測試 |
|---|---|
| 有證據支持且符合資格的元組，其兩個里程碑日期都較後，會獲接受 | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| 里程碑日期在截止日當天會被拒絕 | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| 下限日期在截止日後一天會獲接受 | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| 任一里程碑落在時間範圍內都會拒絕該範例 | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| 截止日會調整至月底 | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` 版本 2025-12-11，於 2027-06-08 停用 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` 版本 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| 只有註腳才顯示的棄用資訊 | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| 每個拒絕測試案例都會觸發各自的規則 | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| 已棄用的評分器會拒絕該範例 | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| 未經驗證的匯出：未執行 | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| 每種生命週期結果都回報零次網絡呼叫 | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| 聊天課程只會在探測通過後獲接受 | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| 代理程式課程只會在工具往返測試通過後獲接受 | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| 沒有 Foundry Local 的機器：未執行，且不會開啟任何內容 | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| 即時執行不會處理未快取的變體 | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## 測試資料

所有測試資料都是離線 JSON，並附有一個 `description`。當中沒有任何內容包含租戶、
訂閱、部署名稱、金鑰或端點。

| 測試資料 | 內容 |
|---|---|
| `lifecycle/records.json` | 生命週期記錄。 `gpt-5.2`, `gpt-4o-mini` 及 `mistral-document-ai-2512` 記錄包含從區域模型清單及 2026-12-11 的停用時間表讀取的值 (該 `gpt-5.2` 棄用日期是下限)。每筆 `example-*` 記錄都是合成資料。 |
| `lifecycle/records_unauthenticated.json` | 未登入便嘗試匯出的情況。 |
| `lifecycle/inventory_eligible.json` | 在 2026-12-11 獲接受的合成範例。 |
| `lifecycle/inventory_regression.json` | 三個回歸測試範例，全部在 2026-12-11 被拒絕。 |
| `lifecycle/inventory_rejections.json` | 每個都會觸發一項規則的合成範例。 |
| `lifecycle/inventory_empty.json` | 沒有範例：未執行。 |
| `foundry_local/aliases.json` | 以下項目的格式 `foundry model list -o json`：九筆從真實匯出複製的記錄，以及三筆合成 `example-*` 記錄，用於來源、授權及大小規則。 |
| `foundry_local/variants.json` | 以下項目的格式 `foundry model list --variants -o json`，真實資料與合成資料的比例相同。 |
| `foundry_local/environments.json` | 列出具名的 Python 和 SDK 組合，包括 Python 3.15，以及 SDK 2.5.0 和 1.2.4。這些只是描述，並非真實的直譯器。 |
| `foundry_local/probe_results.json` | 用作測試替身的探測結果。兩項失敗記錄取自 SDK 2.5.0；通過及未快取的格式則為構造而成。 |

清單中的路徑是佔位符，並非此存放庫內的檔案。
真實記錄中的日期於 2026-12-11 讀取，之後會過時：請從來源
更新日期，然後才依據它們作出新的決定。

## 未經驗證的項目

- 尚未使用真實 SDK 執行 Foundry Local 即時探測。測試
  只透過假 SDK 對其進行測試 (`tests/_fake_sdk.py`).
- 尚未確認初始化 SDK 或列出其目錄是否會發出
  網絡請求。請假設 `--live` 可能會使用網絡。
- 尚未確認 SDK 目錄如何對應至 `Public` 來源。在其中一次
  記錄的執行中，SDK 列出 52 個別名，而 CLI 列出 53 個，兩者沒有
  `deepseek-r1-1.5b`。即時目錄將該別名回報為 `alias_missing` ，而
  CLI 匯出則回報為 `no_cpu_variant`。兩者都會拒絕。
- 的輸出格式，以及 `az cognitiveservices model list` 列出部署項目的指令之輸出格式，均尚未確認。
  尚未確認。
- 記錄中的失敗使用 SDK 2.5.0，而非固定使用的 2.4.1。
  `lookup_course_topic` 探測尚未在 2.4.1 上執行。
- 假設每個別名只有一個 CPU 變體：清單中列出的第一個。
- 沒有時區偏移量的日期和時間會視為 UTC。
- 防護測試是警示機制，而非證明。它們會檢查匯入項目和名稱，
  但無法證明沒有任何程式碼路徑會連接網絡。
- 測試只在 Windows 上執行，使用 Python 3.10 至 3.15.2。Python 3.15
  的 Foundry Local 預檢案例會以描述的環境檢查，
  而非在真實的 3.15 直譯器上使用 SDK，因為固定版本的 SDK 不
  支援 3.15。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->