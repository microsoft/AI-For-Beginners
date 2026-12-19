# モデルの事前チェック

投稿者が日付入りの証拠を示し、
モデルをレッスンで使用できることを確認するための、2つの簡単なチェックです。モデルに依存するサンプルを
マージまたは公開する前にいずれかを実行し、その出力をプルリクエストに添付してください。

| ツール | 確認できること | ファイル |
|---|---|---|
| ライフサイクル事前チェック | このクラウドモデルは、正確なバージョン、リージョン、デプロイの種類において、レビュー日から暦上6か月後も提供されていますか？ | `lifecycle_preflight.py` |
| Foundry Local 事前チェック | ピン留めされた SDK を使うマシンで、Foundry Local のこのエイリアスをレッスンに使用できますか？ | `foundry_local_preflight.py` |

どちらのツールも Python 標準ライブラリのみを使用します。それぞれ、
基準日とデータを受け取り、理由を添えた判定を返す単純な
関数群と、薄いコマンドラインインターフェイスで構成されています。ライフサイクル事前チェックは、指定した2つの JSON ファイルを読み取り、
ネットワークには接続しません。Foundry Local 事前チェックは、
保存済みのカタログファイルを読み取ります。省略可能な `--live` プローブだけがインストール済み SDK を使用します。
どちらのツールも、モデルをダウンロードしたり Foundry Local サービスを起動したりしません。

| 終了コード | 判定 | 意味 |
|---|---|---|
| 0 | 承認 | すべての項目がすべてのルールに合格しました。 |
| 1 | 却下 | 少なくとも1つのルールで項目が却下されました。 |
| 2 | 未実行 | 何も立証されていません。データ、ツール、またはサインインがありませんでした。これは失敗でも承認でもありません。コマンドラインを解析できない場合も、終了コード 2 になります。 |

各ツールは JSON の結果を stdout に、短い要約を stderr に出力します。
PowerShell では終了コードを `$LASTEXITCODE`. `--output PATH` から読み取り、
JSON を UTF-8 ファイルにも書き込みます。

承認された結果は日付入りの記録であり、保証ではありません。プロバイダーは、
緊急の廃止を含め、スケジュールを変更することがあります。
マージ前と公開前に事前チェックを再実行し、その後は毎月、ライフサイクルに関する通知を受けたら直ちに再実行してください。
「安全な」モデルの一覧を設けていないのは意図的です。
証拠となるのは判定結果です。事前チェックでは、クラウドデプロイのアクセス許可、クォータ、
接続、またはツールのサポートは確認しません。

## テストの実行

リポジトリのルートから実行します。

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

テストにネットワーク、Azure サブスクリプション、Foundry Local は必要ありません。テストでは
内のファイルと `fixtures/` テストダブルを使用し、事前チェックがネットワーク接続を開くと失敗します。
Python 3.10、3.11、3.12、3.13、3.14、3.15.2 で合格します。
(2026-12-12 に Windows でのみ実行)されます。一部のテストは一時的な `scratch-*`
フォルダーをテストファイルの隣に作成して削除します。中断後に残っているものは、
削除してください。

## ライフサイクル事前チェック

### 判定内容

各公開済みサンプルについて、事前チェックではモデル、正確なバージョン、
場所、デプロイの種類、アップグレードポリシーの組み合わせを受け取り、ライフサイクル
レコードと照合します。隠れた依存関係、 (採点器、ツールモデル、エージェント定義、
またはルーターも) 同じルールの対象となり、依存関係のいずれかが不合格ならサンプルは却下されます。
デプロイ名や環境変数はモデルの識別情報ではありません。解決先を
明記してください。

基準日に暦上6か月を加え、月末に切り詰めた日付が締め切りです。
2026-12-11 の場合は 2027-06-11、2026-08-31 の場合は 2027-02-28 です。サンプルが承認されるのは、
非推奨化と廃止の両方が締め切りより後の場合に限られます。
締め切り当日のマイルストーンは却下されます。
廃止後は、モデルへのリクエストは `410 Gone`.

このツールは安全側に倒して判定します。却下には次の2種類があります。

| 種類 | 該当する場合 | 投稿者ができること |
|---|---|---|
| 対象外 | 証拠からモデルが要件に適合しないと判断される場合。プレビュー、レガシー、非推奨化中、非推奨、廃止済みのステージ、対象期間内のマイルストーン、または別バージョンに移行する可能性のあるアップグレードポリシーやデプロイが該当します。 | 別のモデルを選んでください。 |
| 未検証 | 証拠がない、古い、矛盾している、別のリージョン・デプロイの種類・バージョンに関するものである、または日付が締め切りより後ではない下限値のみの場合。 | 証拠を修正するか、ローカルでの演習のみを提示してください。 |

### 下限値とステージ

レコードでは日付を下限値、つまり「これより前ではない」と示せます。下限値が締め切りより後なら合格します。
締め切り当日以前の場合は、実際の日付が締め切りより後かどうか不明なため未検証となります。
下限値が認められるのは、レコードで
が `cloud` であり、 `public` が `fine_tuned` であると示されている場合のみです。 `false`例外的なライフサイクルに従うかどうかは、ツールではなく
レビュー担当者が判断します。
。

ポリシーの計算だけから下限値を導き出してはいけません。公開されている
の廃止日 `gpt-5.2` バージョン `2025-12-11` は 2027-06-08 であり、
バージョンの日付に18か月を加えた日 (2027-06-11)より3日早いです。そのため、
ポリシーに基づいて計算した日付のほうが実際の日付より後になることがあります。下限値を記録するのは、
文書で保証されている場合に限り、証拠の中でその文書を明記してください。

次のステージのみが `GenerallyAvailable` (または `GA`) 合格します。Models API は
`Stable`も返す場合があり、事前チェックでは未検証として扱われます。
廃止スケジュールでステージを確認し、 `GenerallyAvailable` 証拠とともに記録してください。

### 入力

2つの JSON ファイルです。 `fixtures/lifecycle/` 内のフィクスチャですべてのフィールドを確認できます。

インベントリは `samples` リストを持つオブジェクトです。 (リストだけを直接指定する形式も使用できます。)各項目は
公開済みサンプルごとに1つです。

| フィールド | 意味 |
|---|---|
| `sample_path` | モデルを使用するノートブック、スクリプト、またはレッスンファイル。 |
| `publisher` | 省略可能。モデルの公開元。 |
| `model` | プロバイダーが公開しているモデル名。 |
| `version` | レビュー対象の正確なバージョン。 `latest`, `default`, `auto` および空の値は却下されます。 |
| `location` | デプロイ先の Azure リージョン。 |
| `deployment_type` | デプロイ SKU。たとえば `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` も受け付けます。)デプロイを別のバージョンに移行できるポリシーは却下されます。 |
| `resolved_version` | 省略可能。現在デプロイで提供されているバージョン。 `version` と異なる値は、エイリアスが移動したものとして却下されます。 |
| `dependencies` | 省略可能。隠れた依存関係。それぞれ `role` と同じタプルフィールドを持ちます。たとえば採点器モデルです。 |

ライフサイクルデータは `records` リストを持つオブジェクトです。 (リストだけを直接指定する形式も使用できます。)
または `authenticated`:

| フィールド | 意味 |
|---|---|
| `model`, `version`, `location`, `deployment_type` | レコードが示すタプル。別のリージョンやデプロイの種類のレコードは、このケースの証拠になりません。 |
| `cloud`, `fine_tuned` | 下限値を許可するには、両方が必要です。 `public` および `false`. |
| `stage` | `GenerallyAvailable` または `GA` は合格します。 `Preview` および `Legacy` は対象外となり、 `Deprecating`, `Deprecated` および `Retired`. |
| `deprecation_date`, `retirement_date` | などの日付 `2027-06-08` 、または日付と時刻。値がないか無効な場合は未検証です。 |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` 日付が下限値のみの場合。 |
| `deprecation_evidence`, `retirement_evidence` | 各日付の出典を示すテキスト。必須です。 |
| `sources` | 出典を少なくとも1つ指定します。ドキュメントへのリンク、または実行したコマンドです。 |
| `checked_utc` | データを読み取った UTC の日付。基準日から暦上1か月を超えて古いチェックは、期限切れです。 |
| `authenticated` | 自己申告です。事前チェックでは確認できません。 `false` は、データがサインインせずにエクスポートされたことを示します。これは証拠ではなく、実行結果は未実行です。 |

### 実行方法

出力を毎日同じに保つには `--reference-date` を指定します。
省略すると、今日の UTC 日付が使われます。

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

回帰テスト用インベントリには、 `gpt-5.2` バージョン `2025-12-11`, `gpt-4o-mini`
バージョン `2024-07-18` と、非推奨化が脚注の
スケジュールにしか記載されていない Mistral モデルが含まれています。この日付では3つとも却下されます。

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

サインインせずにエクスポートされたデータは証拠になりません。実行結果は未
実行となり、ネットワークには接続しません。

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

独自のサンプルをレビューするには、同じコマンドに独自のファイルを指定します。

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

インベントリが空の場合、ファイルがない・読み取れない場合、ライフサイクルファイルに
レコードがない場合も、何もチェックされていないため未実行となります。

### 結果を確認する

JSON の `review_records` リスト内に、サンプルごとのレビュー記録が1つ作成されます。
その記録をプルリクエストに貼り付けてください。

| レビュー記録のフィールド | JSON キー |
|---|---|
| サンプルのパス | `sample_path` |
| モデルとバージョン | `model`, `version` および `resolved_version` |
| 場所 | `location` および `deployment_type` |
| ステージ | `stage` |
| 両方のマイルストーンの証拠 | `deprecation.evidence` および `retirement.evidence`。それぞれに `date` と `basis` (`exact` または `lower_bound`) |
| 出典 | `sources` |
| UTC の確認日 | `checked_utc` |
| レビュー担当者 | `reviewer` |
| 締め切り | `cutoff` |
| 判定 | `decision`, `rejection_kind` および `reasons` |
| 次回レビュー | `next_review`：基準日の1か月後、またはマイルストーンが対象期間に入る前の、より早い日付です。承認されたサンプルにのみ設定されます。 |

最上位のキー `network_calls` は常に `0`です。これは測定値ではなく定数です。
ガードテストでは、どちらのツールもネットワークモジュールをインポートせず、
実行時にソケットを開かないことを確認します。

### 読み取り専用でデータを収集する

読み取り専用の情報源を使い、 `sources`:

- に明記してください。モデルの廃止スケジュールと Microsoft Learn の廃止ポリシー：
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  および
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- リージョン別モデル一覧 (Models - List、API 2024-10-01)。この一覧では
  `lifecycleStatus` および `deprecation.inference`廃止日が報告されます。
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  Azure CLI のクエリ `az cognitiveservices model list --location <region>`
  はリージョン別のモデルメタデータを読み取ります。このツールでの出力形式は検証されていないため、
  値を JSON に手動でコピーし、実行したコマンドを
  出典として明記してください。

Learn のアクセス許可リファレンスによると、モデル一覧の取得には
`Microsoft.CognitiveServices/locations/models/read` が、デプロイ一覧の取得には
が必要です。組み込みの `Microsoft.CognitiveServices/accounts/deployments/read`Reader ロールには、コントロールプレーン上で
があるため、両方の操作に対応します。これはドキュメントに基づく情報であり、 `*/read` サブスクリプションに対して実行して確認したものではありません。
。

これらのファイルにキー、トークン、テナント ID、サブスクリプション ID、エンドポイントを含めないでください。
テストでは、このフォルダー内のファイルをスキャンして GUID、Azure リソースパス、
エンドポイントのホスト名、ベアラートークン、キーらしき文字列、ユーザープロファイルのパスを検出しますが、
独自のファイルはスキャンできません。

### 共有デプロイを検証する (講師向け)

共有デプロイとは、クラスがプロジェクト接続またはゲートウェイを経由して利用するデプロイです。
以下の手順ではメタデータを読み取るだけです。

1. デプロイのモデル名、バージョン、発行元を読み取ります (`properties.model`),
   その SKU (`sku.name`) およびアップグレード オプション (`properties.versionUpgradeOption`).
   Deployments - List リファレンス (API 2024-10-01) に記載されています。
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   デプロイを一覧表示する Azure CLI コマンドは、ここでは検証していません。
2. インベントリ エントリを1つ記述します。 `deployment_type` は SKU 名です。確認した
   バージョンを `version` に、デプロイが現在提供しているバージョンを
   に記入します `resolved_version`。不一致は拒否されます。アップグレード ポリシーは
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` である必要があり、
   `OnceCurrentVersionExpired` 別のバージョンにデプロイを移行させる可能性があります。また、
   明示的なバージョンを指定しないデプロイには、変更される可能性のある既定値が適用されます。
3. 非表示の依存関係を一覧にします (評価器、ツールモデル、エージェント定義、
   ルーター) も対象にします。 `dependencies`.
4. プロジェクト接続またはゲートウェイがモデルの前段にある場合は、
   両端と実際のバックエンド バージョンを確認します。接続が機能していても、モデルの
   承認を意味するわけではありません。
5. バージョン、リージョン、SKU を変更した後、プロバイダーから通知があった後、および毎月、
   事前確認を再実行してください。

## Foundry Local の事前確認

### 確認内容

チェックは次の順で実行されます。Python と SDK は環境から取得し、
カタログのチェックには保存済みの2つのカタログ ファイルを使い、プローブには実行時のライブ結果を使います。

1. Python のバージョンは、ピン留めされた SDK の範囲である 3.11～3.14 です。
2. インストール済みの `foundry-local-sdk` は、ピン留めされたリリースと完全に一致します。
3. エイリアスがカタログに存在します。他のモデルへの置き換えは行いません。
4. エイリアスとその CPU バリアントは、 `Public` ソースから取得され、
   `apache-2.0` または `MIT` ライセンスがあり、CPU バリアントにはダウンロード サイズが記載されています。
   サイズは、ダウンロード前に学習者が確認できるように表示されます。
5. エージェントのレッスンでは、カタログのツール呼び出しフラグが true である必要があります。フラグが false の場合も、
   カタログにフラグの情報がない場合も、どちらも利用対象外です。
6. プローブが成功します。モデルを採用するかどうかはフラグではなく、実際の動作で判断します。モデルは
   フラグが true と報告していても、ツールとの往復処理に失敗することがあります。チャットのレッスンでは
   短い応答が必要で、エージェントのレッスンではツールとの往復処理が必要です。

がない場合、 `--live` プローブを実行できないため、最良の結果は NOT EXECUTED です
(`probe_not_run`。または `sdk_not_installed` SDK が見つからない場合も同様です)。合格した
プローブのみが ACCEPTED となります。拒否理由は常に NOT EXECUTED の理由より優先され、両方とも
一覧に表示されます。

ここではエイリアスが見つからない場合は拒否となります。レッスンでは実行時にコード内でエイリアスを解決し、明確なメッセージを表示してスキップしてください。
別のモデルに置き換えることは絶対にしないでください。

### カタログを保存する

このツールは、Foundry Local CLI から保存した次の2つのファイルを使ってカタログを読み取ります。

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

この CLI を初めて実行すると、Foundry Local サービスが起動し、
実行プロバイダーがダウンロードされることがあります。事前確認では CLI を実行しません。Windows PowerShell 5.1 では、
リダイレクト時に `>`UTF-16 で書き込まれます。このツールは UTF-8 のみを読み取り、
`catalog_unreadable` 推測するのではなくエラーを報告します。

### 実行方法

カタログ フラグが false のエイリアスを使うエージェントのレッスンの場合:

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

確認日は今日の日付（UTC）です。このマシンには Foundry Local がないため、
拒否結果は NOT EXECUTED の理由と並べて表示されます。すべてのカタログ チェックに合格したエイリアスでも、
Foundry Local のないマシンでは NOT EXECUTED になります。これは
決して失敗ではなく、ダウンロードも行われません。

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --catalog-aliases etc/model-preflight/fixtures/foundry_local/aliases.json --catalog-variants etc/model-preflight/fixtures/foundry_local/variants.json
```

```text
Foundry Local preflight: alias qwen2.5-0.5b, agent lesson, checked 2026-12-11 (UTC)
  CPU variant qwen2.5-0.5b-instruct-generic-cpu:4, download 822 MB, licence apache-2.0, tool flag True
  - NOT EXECUTED, sdk_not_installed: foundry-local-sdk is not installed, so there is no Foundry Local here.
Decision: NOT EXECUTED. Nothing was proven and nothing was downloaded.
```

### Python と SDK

| Python | インストール済み SDK | 結果 |
|---|---|---|
| 3.11～3.14 | `foundry-local-sdk` 2.4.1 | カタログのチェックを続けてください。 |
| 3.11～3.14 | その他のバージョン | REJECTED、 `sdk_outside_pin`. |
| 3.11～3.14 | なし | NOT EXECUTED、 `sdk_not_installed`. |
| 3.15 以降、または 3.11 未満 | 任意 | REJECTED、 `python_version_unsupported`. |

レッスンの requirements では、次のように SDK のバージョンをピン留めしてください。

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 および 2.5.0 の wheel では `Requires-Python: <3.15,>=3.11`が宣言されています。
マーカーがない場合、Python 3.15 の pip は、エラーにせず古い 1.2.x 系を解決します (1.2.4 が
検出されました) が、失敗する代わりにです。これがあれば pip は明確に失敗します。
`pip install foundry-local`は実行しないでください。この名前は、無関係なサードパーティのプレースホルダーです。
組織で承認されたパッケージ ソースからインストールしてください。事前確認は
pip よりも厳格で、 `==`プレリリース、ポストリリース、または次のようなローカル バージョンは
`2.4.1+cpu` 対象外です。 `sdk_outside_pin`.

バージョンをピン留めした際に記録されたスモークテストでは、公式の weather ツール
フローは、 `qwen2.5-0.5b` SDK 2.2.1、2.3.0、2.3.1、2.4.0
および 2.4.1 で正しく応答し、SDK 2.5.0 では拒否されました。ピン留めを変更する前に、
ライブ プローブを実行してください。

### ライブ プローブ

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

を指定し、 `--live` カタログ ファイルがない場合、エイリアスとバリアントの一覧は
インストール済み SDK から取得されます。両方のカタログ ファイルがある場合、カタログにはファイルが使われ、SDK は
プローブにのみ使われます。 `--cache-dir` SDK の接続先をモデル キャッシュに設定します。

- バリアントはすでにローカル キャッシュに存在している必要があります。キャッシュされていないバリアントは
  スキップされ (NOT EXECUTED となり、 `probe_skipped`) ダウンロードは行われません。
- チャットのレッスンは、1～40語の応答があれば合格です。
- エージェントのレッスンでは、読み取り専用ツールとの往復処理に合格する必要があります。
  `lookup_course_topic`モデルはツールを呼び出し、正しい名前と
  有効な引数を使う必要があります。また、検索でトピックが見つかり、最終回答で
  その結果を使用する必要があります。
- プローブのエラー テキストは500文字で切り詰められます。ローカル パスが含まれることがあるため、
  共有する前に内容を確認してください。
- 事前確認では、モデルや実行プロバイダーをダウンロードする SDK 関数、
  モデルの登録、Web サービスの起動は決して呼び出しません。これらの名前がコードに現れると、
  テストは失敗します。
- ライブ パスは実際の SDK ではまだ実行していません。このファイルの末尾を参照してください。

### ローカル モデルのライフサイクル

Foundry Local のライフサイクルまたは廃止ポリシーは見つかりませんでした。プルリクエストには、確認した日付と情報源を添えて「通知なし
を確認」と記録し、公開前および毎月、再確認してください。
これは事前確認では実施できません。
事前確認でできるのは、エイリアスがカタログから削除されたことを検知することだけです (`alias_missing`).

A `phi-3` エイリアスには次の警告が追加されます `older_family`。新しい
サンプルでは、より新しいファミリーを優先してください。これは鮮度に関する優先事項であり、廃止通知ではありません。また、警告によって判断が変わることは
ありません。

## ルールとそのテスト

各ルール、NOT EXECUTED の理由、警告には、次の名前のテストがあります: `test_` およびその
コードです。 `tests/test_guards.py` のガード テストは、これらのテーブルと
コードに不一致があると失敗します。

### ライフサイクル ルール

| ルール | 種類 | 意味 | テスト |
|---|---|---|---|
| `inventory_incomplete` | 未検証 | サンプルのパス、モデル、場所、またはデプロイの種類が指定されていません。 | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | 未検証 | バージョンが空、latest、default、auto のいずれかで、確認済みの正確なバージョンではありません。 | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | 除外 | デプロイによって解決されるバージョンが、確認済みのバージョンと異なります。 | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | 除外 | アップグレード ポリシーによって、デプロイが別のバージョンに移行する可能性があります。 | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | 未検証 | アップグレード ポリシーが記録されていません。 | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | 未検証 | このモデルとバージョンのライフサイクル記録がありません。 | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | 未検証 | 記録が別の場所を対象としているため、この場所についての根拠がありません。 | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | 未検証 | 記録が別のデプロイの種類を対象としているため、この種類についての根拠がありません。 | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | 未検証 | 同じタプルに関する2つの記録で、ステージまたは日付が一致しません。 | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | 除外 | ステージがプレビューです。 | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | 除外 | ステージがレガシーです。 | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | 除外 | ステージが非推奨化中、非推奨、または廃止済みです。 | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | 未検証 | ステージは一般提供ではなく、事前確認で認識されているものでもありません (例: Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | 未検証 | 非推奨化の日付がないか、日付として有効ではありません。 | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | 未検証 | 廃止の日付がないか、日付として有効ではありません。 | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | 除外 | 非推奨化の日付がカットオフ以前です (日付が下限値の場合は未検証). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | 除外 | 廃止日がカットオフ以前です (日付が下限値の場合は未検証). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | 未検証 | 下限値が有効なのは、パブリック クラウドかつファインチューニングされていないモデルに限られます。 | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | 未検証 | マイルストーンの日付の出典を示す根拠テキストがありません。 | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | 未検証 | レコードにソースが記載されていません。 | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | 未検証 | UTC の確認日がない、日付として無効、または基準日より後です。 | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | 未検証 | 確認日が基準日より1暦月を超えて古いです。 | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | 依存関係が | 非表示の依存関係 (評価器、ツールモデル、エージェント定義、ルーター) の場合は、同じルールで失敗したときに除外、または未検証となります。 | `LifecycleRuleTests.test_ineligible_dependency` |

### ライフサイクル: NOT EXECUTED

| 理由 | 種類 | 意味 | テスト |
|---|---|---|---|
| `no_inventory` | 未実行 | インベントリに提供済みのサンプルがないため、何も確認されていません。 | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | 未実行 | ライフサイクル記録がないため、根拠を示せません。 | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | 未実行 | サインインせずにライフサイクル データがエクスポートされているため、根拠として使えません。 | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | 未実行 | データ ファイルがない、UTF-8 の JSON ではない、または形式が正しくありません。 | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local のルール

| ルール | 種類 | 意味 | テスト |
|---|---|---|---|
| `python_version_unsupported` | 拒否 | Python のバージョンが、ピン留めされた SDK の範囲である 3.11～3.14 の外です。 | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | 拒否 | インストール済みの foundry-local-sdk が、ピン留めされたリリースと完全に一致しません。 | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | 拒否 | エイリアスがカタログにありません。他のモデルへの置き換えは行いません。 | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | 拒否 | エイリアスのレコードまたはその CPU バリアントが Public ソースから取得されていません。 | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | 拒否 | ライセンスがないか、apache-2.0 または MIT ではありません。 | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | 拒否 | エイリアスに CPU バリアントがありません。 | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | 拒否 | CPU バリアントにダウンロード サイズが記載されていません。 | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | 却下 | エージェントレッスンにはツール呼び出しが必要ですが、カタログのフラグが false です。 | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | 却下 | エージェントレッスンにはツール呼び出しが必要ですが、カタログにフラグがありません。 | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | 却下 | プローブは実行されましたが、フラグの値にかかわらず、モデルは合格しませんでした。 | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local：未実行

| 理由 | 種類 | 意味 | テスト |
|---|---|---|---|
| `sdk_not_installed` | 未実行 | foundry-local-sdk がインストールされていないため、Foundry Local はありません。 | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | 未実行 | カタログデータが指定されていません。両方のカタログファイルを渡すか、--live を使用してください。 | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | 未実行 | カタログファイルが見つからないか、UTF-8 JSON ではないか、形式が正しくありません。 | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | 未実行 | ライブプローブは要求されていません。キャッシュ済みのバリアントとともに --live を渡してください。 | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | 未実行 | このバリアントはローカルモデルキャッシュにありません。この事前チェックではダウンロードしません。 | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | 未実行 | ライブランタイムを開けませんでした。 | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local：警告

| 警告 | 種類 | 意味 | テスト |
|---|---|---|---|
| `older_family` | 警告 | phi-3 ファミリーは旧式です。新しいサンプルでは、より新しいファミリーを優先してください。 | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | 警告 | プローブは完了しましたが、SDK の終了に失敗しました。 | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## その他のケースとテスト

| ケース | テスト |
|---|---|
| 後続する両方のマイルストーンを裏付ける証拠のある適格なタプルは受け入れられる | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| カットオフ日と同日のマイルストーンは却下される | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| カットオフ日の翌日を下限とするケースは受け入れられる | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| ウィンドウ内にどちらかのマイルストーンがあればサンプルは却下される | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| カットオフ日は月末までに制限される | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` バージョン 2025-12-11、廃止日 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` バージョン 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| 脚注にしか記載されていない非推奨化 | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| 各却下用フィクスチャがそれぞれ独自のルールに抵触する | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| すでに非推奨となっている採点器はサンプルを却下する | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| 認証されていないエクスポートは未実行 | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| すべてのライフサイクル結果でネットワーク呼び出しはゼロと報告される | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| チャットレッスンはプローブ合格後にのみ受け入れられる | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| エージェントレッスンはツールとの往復が成功した後にのみ受け入れられる | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| Foundry Local がないマシンでは未実行となり、何も開かれない | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| ライブ実行では、キャッシュされていないバリアントはそのままにされる | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## フィクスチャ

すべてのフィクスチャはオフラインの JSON で、 `description`を使用しています。どれにもテナント、
サブスクリプション、デプロイ名、キー、エンドポイントは含まれていません。

| フィクスチャ | 内容 |
|---|---|
| `lifecycle/records.json` | ライフサイクル記録。 `gpt-5.2`, `gpt-4o-mini` と `mistral-document-ai-2512` の記録には、2026-12-11 にリージョン別モデル一覧と廃止スケジュールから読み取った値が含まれています (その `gpt-5.2` 非推奨化は下限です)。すべての `example-*` 記録は合成データです。 |
| `lifecycle/records_unauthenticated.json` | サインインせずにエクスポートを試みたもの。 |
| `lifecycle/inventory_eligible.json` | 2026-12-11 に受け入れられた合成サンプル。 |
| `lifecycle/inventory_regression.json` | 3 件の回帰サンプル。すべて 2026-12-11 に却下。 |
| `lifecycle/inventory_rejections.json` | それぞれ 1 つのルールに抵触する合成サンプル。 |
| `lifecycle/inventory_empty.json` | サンプルなし：未実行。 |
| `foundry_local/aliases.json` | の形式 `foundry model list -o json`：実際のエクスポートからコピーした 9 件の記録と、合成データの `example-*` ソース、ライセンス、サイズのルール用記録 3 件。 |
| `foundry_local/variants.json` | の形式 `foundry model list --variants -o json`。実データと合成データの内訳は同じです。 |
| `foundry_local/environments.json` | Python と SDK の組み合わせの名称。Python 3.15 と SDK 2.5.0、1.2.4 を含みます。これらは説明用であり、実際のインタープリターではありません。 |
| `foundry_local/probe_results.json` | テストダブルとして使用されるプローブ結果。2 件の失敗は SDK 2.5.0 から記録したもので、合格と未キャッシュの形式は構成したものです。 |

インベントリ内のパスはプレースホルダーであり、このリポジトリ内のファイルではありません。
実データの記録にある日付は 2026-12-11 に読み取ったもので、古くなります。新たな判断に使う前に、情報源から
更新してください。

## 検証されていない事項

- 実際の SDK に対する Foundry Local のライブプローブはまだ実行されていません。テストでは
  フェイク SDK を通してのみ動作を確認しています (`tests/_fake_sdk.py`).
- SDK の初期化やカタログの一覧表示が
  ネットワークリクエストを行うかどうかは検証されていません。 `--live` ネットワークを使用する可能性があるものとして扱ってください。
- SDK カタログが `Public` ソースにどう対応付けられるかは検証されていません。ある
  記録済みの実行では、CLI が 53 件を一覧表示した一方で、SDK は 52 件のエイリアスを一覧表示しました。説明はなく、
  `deepseek-r1-1.5b`ライブカタログではそのエイリアスが `alias_missing` として、
  CLI エクスポートでは `no_cpu_variant`として報告されます。どちらも却下されます。
- の出力形式 `az cognitiveservices model list` およびデプロイを
  一覧表示するコマンドの出力形式は検証されていません。
- 記録された失敗は、固定バージョンの 2.4.1 ではなく SDK 2.5.0 を使用しています。
  `lookup_course_topic` プローブは 2.4.1 では実行されていません。
- 各エイリアスにつき CPU バリアントは 1 つと仮定しています。最初に一覧表示されたものです。
- タイムゾーンオフセットのない日付と時刻は UTC として読み取られます。
- ガードテストは証明ではなく、異常検知用です。インポートと名前を調べますが、
  ネットワークに到達するコードパスがないことは示せません。
- テストは Windows のみで、Python 3.10 から 3.15.2 を使って実行されました。Python 3.15 における Foundry Local の事前チェックの
  ケースは、実際の 3.15 インタープリター上の SDK ではなく、説明された環境で確認されています。これは、固定バージョンの SDK が
  3.15 を
  サポートしていないためです。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->