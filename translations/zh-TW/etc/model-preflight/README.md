# 模型預檢

兩項簡單檢查，可協助貢獻者以有日期的證據確認
模型可用於課程。在依賴模型的範例合併或發布前，先執行其中一項
並將其輸出附在提取要求中。

| 工具 | 解答的問題 | 檔案 |
|---|---|---|
| 生命週期預檢 | 在此確切版本、區域和部署類型的雲端模型，從審查日期起算六個日曆月後仍會提供服務嗎？ | `lifecycle_preflight.py` |
| Foundry Local 預檢 | 在安裝固定版本 SDK 的電腦上，這個 Foundry Local 別名可以用於課程嗎？ | `foundry_local_preflight.py` |

這兩項工具都只使用 Python 標準程式庫。每項工具都是一組純粹的
函式，會接收參考日期和資料，並傳回附有理由的判定，
另加一個精簡的命令列介面。生命週期預檢會讀取你提供的兩個 JSON 檔案，
且不會進行網路呼叫。Foundry Local 預檢會讀取
已儲存的目錄檔案；只有選用的 `--live` 探查會使用已安裝的 SDK。
這兩項工具都不會下載模型或啟動 Foundry Local 服務。

| 結束代碼 | 判定 | 意義 |
|---|---|---|
| 0 | 已接受 | 每個項目都通過了所有規則。 |
| 1 | 已拒絕 | 至少有一項規則拒絕了某個項目。 |
| 2 | 未執行 | 未能證明任何事項：沒有資料、工具或登入。這不代表失敗，也不代表核准。無法解析的命令列也會以 2 結束。 |

每項工具都會在 stdout 印出 JSON 結果，並在 stderr 印出簡短摘要。在
PowerShell 中，從 `$LASTEXITCODE`. `--output PATH` 讀取結束代碼也會寫入
UTF-8 檔案中的 JSON。

已接受的結果是有日期的紀錄，不是保證。提供者可能會變更
時程，包括緊急退役。請在合併和發布前重新執行預檢，
之後每月執行一次，並在收到生命週期通知後立即重新執行。這裡刻意不列出「安全」模型：
證據就是判定結果。預檢不會檢查雲端部署的權限、配額、
連線或工具支援情況。
執行測試

## 執行測試

在存放庫根目錄中執行：

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

測試不需要網路、Azure 訂用帳戶或 Foundry Local。測試會使用
中的檔案 `fixtures/` 和測試替身；如果預檢開啟了網路連線，測試就會失敗。
測試可在 Python 3.10、3.11、3.12、3.13、3.14 和 3.15.2 上通過
(僅在 Windows 上執行，日期為 2026-12-12)。部分測試會在測試檔案旁建立短暫存在的 `scratch-*`
資料夾並將其移除；若執行中斷後仍有資料夾殘留，請將其刪除。
執行中斷後仍有資料夾殘留，請將其刪除。

## 生命週期預檢

### 判定內容

對於每個已發布的範例，預檢會取得模型、確切版本、
位置、部署類型和升級原則的組合，並與生命週期
記錄比對。隱藏相依項目 (評分器、工具模型、代理程式定義或
路由器) 也適用相同規則；若相依項目未通過，範例就會被拒絕。
部署名稱或環境變數並不能代表模型身分：請記錄
它解析後所指向的內容。

截止日期是參考日期加上六個日曆月，並限制在該月最後一天：
2026-12-11 得到 2027-06-11，2026-08-31 得到 2027-02-28。範例只有在棄用日期和退役日期
都嚴格晚於截止日期時才會獲得接受。截止日期當天的里程碑會被拒絕。退役後，
對模型的要求會回傳
。 `410 Gone`.

此工具採取失敗時拒絕的做法。拒絕分為兩種類型：

| 類型 | 情況 | 貢獻者可以採取的行動 |
|---|---|---|
| 排除 | 證據顯示模型不符合條件：處於預覽、舊版、棄用中、已棄用或已退役階段；里程碑落在期限內；或升級原則或部署可能會切換至其他版本。 | 選擇其他模型。 |
| 未驗證 | 證據缺漏、過時、互相矛盾，或涉及其他區域、部署類型或版本；或者日期僅為下限，且不晚於截止日期。 | 修正證據，或只提供本機練習。 |

### 下限與階段

記錄可以將日期標示為下限，意即「不早於」。下限日期若晚於截止日期，
就會通過；若在截止日期當天或之前，則會視為未驗證，因為
無法確定實際日期是否較晚。只有在記錄中明確指出
的值 `cloud` 為 `public` 且 `fine_tuned` 的值 `false`為
時，才允許使用下限。發布者是否遵循例外生命週期，
由審查者決定，而非由工具決定。

不要只根據原則計算推導出下限。已發布的
退役日期為 `gpt-5.2` 版本 `2025-12-11` 是 2027-06-08，比
版本日期加上 18 個月 (2027-06-11)早三天，因此根據
原則計算出的日期可能晚於實際日期。只有在文件有保證時才記錄下限，並在證據中
指出該文件。

只有 `GenerallyAvailable` (或 `GA`) 會通過。Models API 也可能回報
`Stable`，預檢會將其視為未驗證：請確認生命週期排程中的階段，並將
與證據一併記錄。 `GenerallyAvailable` 與證據一併記錄。

### 輸入

兩個 JSON 檔案。 `fixtures/lifecycle/` 中的測試資料展示了所有欄位。

庫存清單是一個物件，內含 `samples` 清單 (也可以直接使用清單)，其中每個項目
代表一個已發布範例：

| 欄位 | 意義 |
|---|---|
| `sample_path` | 使用該模型的筆記本、指令碼或課程檔案。 |
| `publisher` | 選填。模型發布者。 |
| `model` | 提供者發布的模型名稱。 |
| `version` | 經審查的確切版本。 `latest`, `default`, `auto` 以及空值都會被拒絕。 |
| `location` | 部署所在的 Azure 區域。 |
| `deployment_type` | 部署 SKU，例如 `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` 也會接受)。可能將部署移至其他版本的原則會遭到拒絕。 |
| `resolved_version` | 選填。部署目前提供服務的版本。若值與 `version` 不同，則會視為別名已移動而遭拒絕。 |
| `dependencies` | 選填。隱藏相依項目，每個項目都包含 `role` 以及相同的組合欄位，例如評分器模型。 |

生命週期資料是一個物件，內含 `records` 清單 (也可以直接使用清單)
以及 `authenticated`:

| 欄位 | 意義 |
|---|---|
| `model`, `version`, `location`, `deployment_type` | 記錄所描述的組合。涉及其他區域或部署類型的記錄，不構成此項目的證據。 |
| `cloud`, `fine_tuned` | 若要允許下限，兩者都必須具備： `public` 以及 `false`. |
| `stage` | `GenerallyAvailable` 或 `GA` 會通過。 `Preview` 以及 `Legacy` 會被排除， `Deprecating`, `Deprecated` 也一樣。 `Retired`. |
| `deprecation_date`, `retirement_date` | 日期，例如 `2027-06-08` ，或日期與時間。缺漏或無效的值會視為未驗證。 |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` 表示日期僅為下限。 |
| `deprecation_evidence`, `retirement_evidence` | 說明各日期的來源。必填。 |
| `sources` | 至少要有一項來源：文件連結或已執行的命令。 |
| `checked_utc` | 讀取資料時的 UTC 日期。若檢查日期比參考日期早超過一個日曆月，資料就會過時。 |
| `authenticated` | 由使用者自行聲明：預檢無法檢查此項。 `false` 表示資料是在未登入的情況下匯出；這不構成證據，且此次執行結果為「未執行」。 |

### 執行預檢

傳入 `--reference-date` ，讓輸出每天都相同；若要
使用今天的 UTC 日期，則省略此參數。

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

回歸測試庫存清單包含 `gpt-5.2` 版本 `2025-12-11`, `gpt-4o-mini`
版本 `2024-07-18` 以及一個棄用資訊僅出現在
排程註腳中的 Mistral 模型。這三者在該日期都會遭到拒絕：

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

未登入匯出的資料不構成證據。此次執行結果為「未
執行」，且不會進行網路呼叫：

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

若要審查自己的範例，請讓相同命令讀取自己的檔案：

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

空的庫存清單、缺漏或無法讀取的檔案，以及沒有
記錄的生命週期檔案，也會被標示為「未執行」，因為沒有任何項目經過檢查。

### 檢視結果

每個範例都會在 JSON `review_records` 清單中取得一筆審查紀錄。請將
該紀錄貼到提取要求中。

| 審查紀錄欄位 | JSON 索引鍵 |
|---|---|
| 範例路徑 | `sample_path` |
| 模型與版本 | `model`, `version` 以及 `resolved_version` |
| 位置 | `location` 以及 `deployment_type` |
| 階段 | `stage` |
| 兩個里程碑的證據 | `deprecation.evidence` 以及 `retirement.evidence`，各自包含其 `date` 以及 `basis` (`exact` 或 `lower_bound`) |
| 來源 | `sources` |
| UTC 檢查日期 | `checked_utc` |
| 審查者 | `reviewer` |
| 截止日期 | `cutoff` |
| 判定 | `decision`, `rejection_kind` 以及 `reasons` |
| 下次審查 | `next_review`：參考日期後一個月，或在里程碑即將進入期限前更早審查。只有獲接受的範例才會有下次審查日期。 |

最上層索引鍵 `network_calls` 永遠是 `0`。這是常數，不是
測量值：防護測試會確認兩項工具都不會匯入網路模組，
且執行時不會開啟任何通訊端。

### 以唯讀方式收集資料

使用唯讀來源，並在 `sources`:

- 中註明來源。模型退役排程和 Microsoft Learn 上的退役原則：
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  以及
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- 區域模型清單 (Models - List，API 2024-10-01)，會回報
  `lifecycleStatus` 以及 `deprecation.inference`退役日期：
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI 查詢 `az cognitiveservices model list --location <region>`
  會讀取區域模型中繼資料。此工具尚未驗證其輸出格式，
  因此請手動將值複製到 JSON，並將該命令列為
  來源。

根據 Learn 權限參考資料，列出模型需要
`Microsoft.CognitiveServices/locations/models/read` 權限，而列出部署需要
權限。 `Microsoft.CognitiveServices/accounts/deployments/read`內建的
Reader 角色在控制平面上具有 `*/read` 權限，因此涵蓋這兩項操作。這些資訊
來自文件，並未在任何訂用帳戶上實際執行驗證。

請勿將金鑰、權杖、租用戶或訂用帳戶 ID，或端點放入這些檔案。
測試會掃描此資料夾中的檔案，檢查 GUID、Azure 資源路徑、
端點主機名稱、持有人權杖、類似金鑰的字串和使用者設定檔路徑，
但無法掃描你自己的檔案。

### 驗證共用部署 (講師)

共用部署是指整個班級透過專案連線或閘道
連線存取的部署。以下步驟只會讀取中繼資料：

1. 讀取部署的模型名稱、版本和發行者 (`properties.model`),
   其 SKU (`sku.name`) 及其升級選項 (`properties.versionUpgradeOption`).
   Deployments - List 參考文件 (API 2024-10-01) 說明如下：
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   此處未驗證用於列出部署的 Azure CLI 命令。
2. 撰寫一筆清冊項目。 `deployment_type` 是 SKU 名稱。將
   您審查過的版本填入 `version` 部署目前提供的版本填入
   則填入 `resolved_version`；若不一致就會遭到拒絕。升級原則必須是
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` 而且
   `OnceCurrentVersionExpired` 可能會將部署移至其他版本；此外，
   未明確指定版本的部署會使用預設版本，而預設版本可能變更。
3. 列出隱藏相依項目 (評分器、工具模型、代理程式定義、
   路由器) 等 `dependencies`.
4. 如果模型前方有專案連線或閘道，請檢查
   兩端以及實際的後端版本。連線正常不代表模型已
   核准。
5. 任何版本、區域或 SKU 變更後、收到
   提供者通知後，以及每月都要再次執行預檢。

## Foundry Local 預檢

### 檢查項目

檢查會依下列順序執行。Python 和 SDK 來自執行環境，目錄檢查來自
兩個已儲存的目錄檔案，而探測則來自即時執行：

1. Python 版本為 3.11 至 3.14，這是固定版本 SDK 支援的範圍。
2. 已安裝的 `foundry-local-sdk` 必須與固定版本完全一致。
3. 別名必須在目錄中。不得以其他模型替代。
4. 別名及其 CPU 變體必須來自 `Public` 來源，且具有
   `apache-2.0` 或 `MIT` 授權；CPU 變體也必須列出下載大小。
   顯示大小，讓學員在下載前就能查看。
5. 代理程式課程要求目錄中的工具呼叫旗標為 true。旗標為 false
   或目錄未提供旗標，都不符合資格。
6. 探測必須通過。模型是否獲准取決於實際表現，而非旗標：模型
   可能回報旗標為 true，卻仍無法通過工具往返測試。聊天課程
   需要簡短回覆；代理程式課程則需要工具往返測試。

若沒有 `--live` 就無法進行探測，因此最好的結果是 NOT EXECUTED
(`probe_not_run`；若 `sdk_not_installed` SDK 遺失，則)。只有探測
通過時才會標記為 ACCEPTED。拒絕結果一律優先於 NOT EXECUTED 原因，且兩者
都會列出。

此處若找不到別名，結果就是拒絕。在課程中，請於程式碼執行時解析別名，並以清楚訊息略過；絕不可改用其他模型。
絕不可改用其他模型。

### 儲存目錄

此工具會從 Foundry Local CLI 儲存的兩個檔案讀取目錄：

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

該 CLI 第一次執行時會啟動 Foundry Local 服務，並可能下載
執行提供者。預檢絕不會執行 CLI。Windows PowerShell 5.1
在使用重新導向輸出時會以 UTF-16 寫入 `>`；此工具只讀取 UTF-8，並回報
`catalog_unreadable` 而不會自行猜測。

### 執行方式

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

檢查日期是今天的 UTC 日期。這台電腦沒有 Foundry Local，因此
拒絕結果會與 NOT EXECUTED 原因一併列出。若某個別名通過
所有目錄檢查，但電腦上沒有 Foundry Local，結果會是 NOT EXECUTED；這
絕不是失敗，也絕不會觸發下載：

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
| 3.11 至 3.14 | 其他任何版本 | REJECTED， `sdk_outside_pin`. |
| 3.11 至 3.14 | 無 | NOT EXECUTED， `sdk_not_installed`. |
| 3.15 或更新版本，或低於 3.11 | 任何版本 | REJECTED， `python_version_unsupported`. |

在課程的 requirements 中固定 SDK 版本，例如：

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 和 2.5.0 的 wheel 宣告 `Requires-Python: <3.15,>=3.11`。若沒有
標記，Python 3.15 上的 pip 會靜默解析至舊版 1.2.x 系列 (實際上會看到
1.2.4) 而不是直接報錯。有了該標記，pip 就會明確報錯。絕不要執行
`pip install foundry-local`：該名稱是無關的第三方佔位套件。
請從組織核准的套件來源安裝。此預檢比 pip 的
版本規則更嚴格：預先發布版、後續發布版或本機版本（例如 `==`）
`2.4.1+cpu` 都會 `sdk_outside_pin`.

選定固定版本時記錄的冒煙測試顯示，官方天氣工具流程在 SDK 2.2.1、
2.3.0、2.3.1、2.4.0 `qwen2.5-0.5b` 和 2.4.1 上都能正確回答；SDK 2.5.0 則會拒絕該流程。變更固定版本前，請先
執行即時探測。
執行即時探測。

### 即時探測

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

使用 `--live` 且沒有目錄檔案時，別名與變體清單會來自
已安裝的 SDK。若有兩個目錄檔案，目錄資料會以檔案為準，而 SDK
只用於探測。 `--cache-dir` 會將 SDK 指向模型快取。

- 變體必須已在本機快取中。未快取的變體會
  略過 (並標記為 NOT EXECUTED， `probe_skipped`) 絕不會下載。
- 聊天課程若回覆為 1 至 40 個字，即視為通過。
- 代理程式課程則須使用唯讀工具完成往返測試，
  `lookup_course_topic`：模型必須呼叫工具、使用正確的名稱和
  有效引數，查詢必須找到主題，且最終答案必須
  使用查詢結果。
- 探測錯誤文字會截短至 500 個字元。內容可能包含本機路徑，因此
  分享前請先檢查。
- 預檢絕不會呼叫 SDK 中用於下載模型或
  執行提供者、註冊模型或啟動網頁服務的函式。如果程式碼中出現這些名稱，測試就會失敗。
  測試會檢查程式碼中是否出現這些名稱。
- 尚未在實際 SDK 上執行即時流程。請參閱本檔案末尾。

### 本機模型生命週期

找不到 Foundry Local 的生命週期或退役原則。請在提取要求中記錄「未找到
通知」，並註明日期及查核來源；發布前和每月都要再次查核。
預檢無法替您完成這項工作。它
只能注意到某個別名已從目錄中移除 (`alias_missing`).

較新的 `phi-3` 別名會顯示警告 `older_family`：新範例應優先採用較新的模型系列。
這是更新程度上的偏好，而不是退役通知；警告
絕不會改變判定結果。

## 規則與測試

每項規則、NOT EXECUTED 原因和警告都有一項名為 `test_` 的測試，以及其
程式碼。在 `tests/test_guards.py` 中的防護測試會在這些表格與
程式碼不一致時失敗。

### 生命週期規則

| 規則 | 類型 | 含義 | 測試 |
|---|---|---|---|
| `inventory_incomplete` | 未驗證 | 缺少範例路徑、模型、位置或部署類型。 | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | 未驗證 | 版本為空、latest、default 或 auto，而不是確切的已審查版本。 | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | 已排除 | 部署解析出的版本與已審查版本不同。 | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | 已排除 | 升級原則可能會將部署移至其他版本。 | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | 未驗證 | 未記錄升級原則。 | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | 未驗證 | 沒有該模型與版本的生命週期記錄。 | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | 未驗證 | 記錄涵蓋其他位置，因此沒有證據適用於此位置。 | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | 未驗證 | 記錄涵蓋其他部署類型，因此沒有證據適用於此部署類型。 | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | 未驗證 | 同一組合的兩筆記錄在階段或日期上互相矛盾。 | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | 已排除 | 階段為預覽。 | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | 已排除 | 階段為舊版。 | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | 已排除 | 階段為即將淘汰、已淘汰或已退役。 | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | 未驗證 | 階段並非正式推出，也不是預檢已知的階段 (例如 Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | 未驗證 | 淘汰日期缺失或不是日期。 | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | 未驗證 | 退役日期缺失或不是日期。 | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | 已排除 | 淘汰日期在截止日期當天或之前 (若日期是下限，則為未驗證). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | 已排除 | 退役日期在截止日期當天或之前 (若日期是下限，則為未驗證). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | 未驗證 | 下限僅適用於公用雲端中未經微調的模型。 | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | 未驗證 | 里程碑沒有說明日期來源的佐證文字。 | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | 未驗證 | 記錄未列出來源。 | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | 未驗證 | 缺少 UTC 檢查日期、日期格式不正確，或晚於參考日期。 | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | 未驗證 | 檢查日期比參考日期早超過一個日曆月。 | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | 已排除；若相依項目 | 隱藏相依項目 (評分器、工具模型、代理程式定義、路由器) 未通過相同規則，則為未驗證。 | `LifecycleRuleTests.test_ineligible_dependency` |

### 生命週期：NOT EXECUTED

| 原因 | 類型 | 含義 | 測試 |
|---|---|---|---|
| `no_inventory` | 未執行 | 清冊未列出任何已發布的範例，因此未進行檢查。 | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | 未執行 | 沒有生命週期記錄，因此無法提供佐證。 | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | 未執行 | 生命週期資料是在未登入的情況下匯出，因此不構成佐證。 | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | 未執行 | 資料檔案遺失、不是 UTF-8 JSON，或格式不正確。 | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local 規則

| 規則 | 類型 | 含義 | 測試 |
|---|---|---|---|
| `python_version_unsupported` | 已拒絕 | Python 版本不在 3.11 至 3.14 的範圍內；這是固定版本 SDK 支援的範圍。 | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | 已拒絕 | 已安裝的 foundry-local-sdk 與固定版本不完全一致。 | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | 已拒絕 | 別名不在目錄中。不得以其他模型替代。 | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | 已拒絕 | 別名記錄或其 CPU 變體並非來自 Public 來源。 | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | 已拒絕 | 授權缺失，或不是 apache-2.0 或 MIT。 | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | 已拒絕 | 別名沒有 CPU 變體。 | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | 已拒絕 | CPU 變體未列出下載大小。 | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | 拒絕 | 代理程式課程需要工具呼叫，但 catalog 旗標為 false。 | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | 拒絕 | 代理程式課程需要工具呼叫，但 catalog 未提供旗標。 | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | 拒絕 | 探測已執行，但模型未通過測試，不論旗標的值為何。 | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local：未執行

| 原因 | 類型 | 意義 | 測試 |
|---|---|---|---|
| `sdk_not_installed` | 未執行 | 未安裝 foundry-local-sdk，因此此處沒有 Foundry Local。 | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | 未執行 | 未提供 catalog 資料。請傳入兩個 catalog 檔案，或使用 --live。 | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | 未執行 | 有 catalog 檔案遺失、不是 UTF-8 JSON，或格式錯誤。 | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | 未執行 | 未要求即時探測。請搭配已快取的變體傳入 --live。 | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | 未執行 | 本機模型快取中沒有此變體；這項預先檢查不會下載任何內容。 | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | 未執行 | 無法開啟即時執行階段。 | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local：警告

| 警告 | 類型 | 意義 | 測試 |
|---|---|---|---|
| `older_family` | 警告 | phi-3 系列較舊；新的範例應優先使用較新的系列。 | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | 警告 | 探測已完成，但關閉 SDK 時發生錯誤。 | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## 其他案例及其測試

| 案例 | 測試 |
|---|---|
| 有證據支持且符合資格的組合，只要兩個里程碑都較晚，就會獲得接受 | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| 里程碑日期落在截止日當天時會遭拒絕 | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| 下界晚於截止日一天時會獲得接受 | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| 任一里程碑落在時間範圍內，樣本就會遭拒絕 | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| 截止日會調整至月底 | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` 版本日期 2025-12-11，退役日期 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` 版本日期 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| 只有註腳提及的棄用情況 | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| 每個拒絕用測試資料都會觸發各自的規則 | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| 已棄用的評分器會拒絕樣本 | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| 未經驗證的匯出為未執行 | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| 每種生命週期結果都回報零次網路呼叫 | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| 聊天課程只有在探測通過後才會獲得接受 | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| 代理程式課程只有在工具往返測試通過後才會獲得接受 | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| 沒有 Foundry Local 的電腦會回報未執行，且不會開啟任何內容 | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| 即時執行不會動到未快取的變體 | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## 測試資料

所有測試資料都是離線 JSON，並附有一個 `description`。其中不含任何租用戶、
訂閱項目、部署名稱、金鑰或端點。

| 測試資料 | 內容 |
|---|---|
| `lifecycle/records.json` | 生命週期記錄。 `gpt-5.2`, `gpt-4o-mini` 與 `mistral-document-ai-2512` 記錄保存從區域模型清單及 2026-12-11 的退役排程讀取的值 (該 `gpt-5.2` 棄用日期是下界)。每筆 `example-*` 記錄都是合成資料。 |
| `lifecycle/records_unauthenticated.json` | 未登入時嘗試匯出的資料。 |
| `lifecycle/inventory_eligible.json` | 在 2026-12-11 符合接受條件的合成樣本。 |
| `lifecycle/inventory_regression.json` | 三個回歸測試樣本；在 2026-12-11 時全數遭拒絕。 |
| `lifecycle/inventory_rejections.json` | 每個都會觸發一項規則的合成樣本。 |
| `lifecycle/inventory_empty.json` | 沒有樣本：未執行。 |
| `foundry_local/aliases.json` | 其結構為 `foundry model list -o json`：九筆記錄複製自真實匯出資料，另有三筆合成 `example-*` 記錄，分別用於來源、授權及大小規則。 |
| `foundry_local/variants.json` | 其結構為 `foundry model list --variants -o json`，真實資料與合成資料的組成比例相同。 |
| `foundry_local/environments.json` | 具名的 Python 與 SDK 組合，包括 Python 3.15 以及 SDK 2.5.0 和 1.2.4。這些是描述，不是真正的直譯器。 |
| `foundry_local/probe_results.json` | 作為測試替身使用的探測結果。兩個失敗結果記錄自 SDK 2.5.0；通過與未快取的格式則是建構出來的。 |

清單中的路徑是佔位符，不是此儲存庫中的檔案。
真實記錄中的日期讀取於 2026-12-11，之後會過時：請從來源重新整理
這些日期，再依據它們做出新的決策。

## 未經驗證的項目

- 尚未使用真實 SDK 執行 Foundry Local 即時探測。測試
  僅透過假 SDK 測試此探測 (`tests/_fake_sdk.py`).
- 尚未確認初始化 SDK 或列出其 catalog 是否會
  發出網路請求。請將 `--live` 視為可能會使用網路。
- SDK catalog 如何對應至 `Public` 來源尚未經過驗證。在一次
  記錄的執行中，SDK 列出 52 個別名，而 CLI 列出 53 個，卻沒有
  `deepseek-r1-1.5b`。即時 catalog 將該別名回報為 `alias_missing` ，而
  CLI 匯出則回報為 `no_cpu_variant`。兩者都會拒絕。
- 以下項目的輸出格式尚未經過驗證： `az cognitiveservices model list` 以及用來
  列出部署項目的命令。
- 記錄的失敗結果使用 SDK 2.5.0，而非固定版本 2.4.1。此
  `lookup_course_topic` 探測尚未在 2.4.1 上執行。
- 假設每個別名只使用一個 CPU 變體：清單中的第一個。
- 沒有時區偏移量的日期與時間會視為 UTC。
- 防護測試是警示機制，不是證明。它們會檢查匯入項目與名稱，
  但無法證明沒有任何程式碼路徑會連上網路。
- 測試僅在 Windows 上執行，使用 Python 3.10 至 3.15.2。Python 3.15
  的 Foundry Local 預先檢查案例是透過描述的環境檢查，
  而不是在真實的 3.15 直譯器上搭配 SDK 測試，因為固定版本的 SDK 不
  支援 3.15。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->