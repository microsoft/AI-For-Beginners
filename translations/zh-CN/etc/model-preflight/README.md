# 模型预检

两项小检查，可帮助贡献者通过带日期的证据证明
模型可用于课程。在依赖模型的示例合并或发布之前运行其中一项检查，
并将其输出与拉取请求一同保留。

| 工具 | 要回答的问题 | 文件 |
|---|---|---|
| 生命周期预检 | 从审查日期起整整六个日历月后，这个云模型在此确切版本、区域和部署类型下是否仍可提供服务？ | `lifecycle_preflight.py` |
| Foundry Local 预检 | 在固定 SDK 的计算机上，是否可以在课程中使用此 Foundry Local 别名？ | `foundry_local_preflight.py` |

这两种工具都只使用 Python 标准库。每种工具都是一组普通
函数，接收参考日期和数据，并返回包含原因的判定，
此外还有一个精简的命令行界面。生命周期预检读取你提供的两个 JSON 文件，
不会发起网络调用。Foundry Local 预检读取
已保存的目录文件；只有可选的 `--live` 探测会使用已安装的 SDK。
这两种工具都不会下载模型，也不会启动 Foundry Local 服务。

| 退出代码 | 判定 | 含义 |
|---|---|---|
| 0 | ACCEPTED | 每个项目都通过了所有规则。 |
| 1 | REJECTED | 至少有一条规则拒绝了某个项目。 |
| 2 | NOT EXECUTED | 没有任何内容得到验证：没有数据、没有工具或没有登录。这不是失败，也不代表通过。无法解析的命令行也会以 2 退出。 |

每种工具都会在 stdout 上打印其 JSON 结果，并在 stderr 上打印简短摘要。在
PowerShell 中，从 `$LASTEXITCODE`. `--output PATH` 读取退出代码；同时还会将
JSON 写入 UTF-8 文件。

通过的结果是一条带日期的记录，而非保证。提供商可能会更改
计划，包括紧急停用。合并前和发布前都要重新运行预检，之后每月运行一次，
收到生命周期通知后立即再次运行。我们有意不提供“安全”模型列表：
证据就是判定结果。预检不会检查云部署的权限、配额、
连接或工具支持情况。
。

## 运行测试

在代码仓库根目录中运行：

```powershell
python -m unittest discover -s etc/model-preflight/tests -v
```

这些测试不需要网络、Azure 订阅或 Foundry Local。它们使用
中的文件 `fixtures/` 和测试替身；如果预检打开
网络连接，测试就会失败。测试可在 Python 3.10、3.11、3.12、3.13、3.14 和 3.15.2 上通过。
(于 2026-12-12 仅在 Windows 上运行)。有些测试会在测试文件旁边创建短暂存在的 `scratch-*`
文件夹并将其删除；如果运行中断后有文件夹残留，请将其删除。
。

## 生命周期预检

### 判定内容

对于每个已发布的示例，预检会获取模型、确切版本、
位置、部署类型和升级策略组成的元组，并将其与生命周期
记录进行核对。隐藏依赖项， (例如评分器、工具模型、代理定义或
路由器，) 也适用相同规则；任何依赖项未通过检查，都会导致示例被拒绝。
部署名称或环境变量并不代表模型身份：请记录其实际解析结果。
。

截止日期为参考日期加六个日历月，并限制为当月最后一天：2026-12-11 对应 2027-06-11，2026-08-31 对应 2027-02-28。只有在弃用日期和
停用日期都严格晚于截止日期时，示例才会通过。处于截止日期当天的里程碑会被拒绝。在
停用之后，向该模型发送的请求将返回
。
。 `410 Gone`.

该工具采用默认拒绝策略。拒绝分为两种：

| 类型 | 情形 | 贡献者可以采取的措施 |
|---|---|---|
| 排除 | 证据表明该模型不符合要求：处于预览版、旧版、弃用中、已弃用或已停用阶段；里程碑落在时间窗口内；或者升级策略或部署可能切换到其他版本。 | 选择其他模型。 |
| 未验证 | 证据缺失、过时、相互矛盾，或涉及其他区域、部署类型或版本；或者日期只是下限，且不晚于截止日期。 | 修正证据，或只提供本地练习。 |

### 下限和阶段

记录可以将日期标记为下限，即“不会早于”。晚于截止日期的
下限可以通过检查；等于或早于截止日期的下限则属于未验证，因为
实际日期并不确定晚于截止日期。只有当记录表明
为 `cloud` 时， `public` 且 `fine_tuned` 为 `false`时，才允许使用下限。是否
由发布方遵循例外生命周期，是审查者的决定，而不是
工具的决定。

不要仅凭策略计算推导下限。已发布的
版本 `gpt-5.2` 的停用日期 `2025-12-11` 为 2027-06-08，比
版本日期加 18 个月 (2027-06-11)早三天，因此根据
策略计算出的日期可能晚于实际日期。只有在某份文档作出保证时，才记录下限，
并在证据中注明该文档。

只有 `GenerallyAvailable` (或 `GA`) 会通过。Models API 还可能报告
`Stable`，预检会将其视为未验证：请在
停用计划中确认阶段，并将 `GenerallyAvailable` 与证据一同记录。

### 输入

两个 JSON 文件。 `fixtures/lifecycle/` 中的样例展示了所有字段。

清单是一个包含 `samples` 列表 (的对象；也可以直接使用列表)，每个
条目对应一个已发布的示例：

| 字段 | 含义 |
|---|---|
| `sample_path` | 使用该模型的笔记本、脚本或课程文件。 |
| `publisher` | 可选。模型发布方。 |
| `model` | 提供商发布的模型名称。 |
| `version` | 已审查的确切版本。 `latest`, `default`, `auto` 以及空值都会被拒绝。 |
| `location` | 部署所在的 Azure 区域。 |
| `deployment_type` | 部署 SKU，例如 `GlobalStandard`. |
| `upgrade_policy` | `NoAutoUpgrade` (`None` 也可以接受)。如果策略可能将部署切换到其他版本，则会被拒绝。 |
| `resolved_version` | 可选。部署当前提供的版本。如果该值与 `version` 不同，则会被拒绝，因为别名已发生变更。 |
| `dependencies` | 可选。隐藏依赖项，每项都包含一个 `role` 以及相同的元组字段，例如评分器模型。 |

生命周期数据是一个包含 `records` 列表 (的对象；也可以直接使用列表)
，以及 `authenticated`:

| 字段 | 含义 |
|---|---|
| `model`, `version`, `location`, `deployment_type` | 记录所描述的元组。涉及其他区域或部署类型的记录不能作为此处的证据。 |
| `cloud`, `fine_tuned` | 要允许使用下限，必须同时满足以下两项： `public` 以及 `false`. |
| `stage` | `GenerallyAvailable` 或 `GA` 才会通过。 `Preview` 以及 `Legacy` 会被排除， `Deprecating`, `Deprecated` 和 `Retired`. |
| `deprecation_date`, `retirement_date` | 。日期可以是 `2027-06-08` ，也可以是日期和时间。缺失或无效的值属于未验证。 |
| `deprecation_lower_bound`, `retirement_lower_bound` | `true` 表示该日期只是一个下限。 |
| `deprecation_evidence`, `retirement_evidence` | 说明每个日期的来源。必填。 |
| `sources` | 至少提供一个来源：文档链接或已运行的命令。 |
| `checked_utc` | 读取数据时的 UTC 日期。如果检查日期比参考日期早一个以上的日历月，则数据已过时。 |
| `authenticated` | 自行声明：预检无法对此进行检查。 `false` 表示数据是在未登录的情况下导出的；它不是证据，并且本次运行状态为 NOT EXECUTED。 |

### 运行预检

传入 `--reference-date` ，以便每天都得到相同的输出；不传入
则使用今天的 UTC 日期。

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

回归测试清单包含 `gpt-5.2` 版本 `2025-12-11`, `gpt-4o-mini`
版本， `2024-07-18` 以及一个弃用信息仅出现在计划脚注中的 Mistral 模型。这三个模型在该日期都会被拒绝：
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

未登录导出的数据不构成证据。本次运行状态为 NOT
EXECUTED，且不会发起网络调用：

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory etc/model-preflight/fixtures/lifecycle/inventory_eligible.json --lifecycle etc/model-preflight/fixtures/lifecycle/records_unauthenticated.json --reviewer "Your Name" --reference-date 2026-12-11
```

```text
Lifecycle preflight: reference date 2026-12-11, cutoff 2027-06-11
Decision: NOT EXECUTED. Nothing was checked and no network call was made.
  - no_lifecycle_data: There are no lifecycle records, so nothing can be evidenced.
  - not_authenticated: The lifecycle data was exported without signing in; it is not evidence.
```

。

```powershell
python etc/model-preflight/lifecycle_preflight.py --inventory my-inventory.json --lifecycle my-lifecycle.json --reviewer "Your Name"
```

若要审查自己的示例，请使用相同命令并指定自己的文件：
空清单、缺失或无法读取的文件，以及不含记录的生命周期文件，也会导致状态为 NOT EXECUTED，因为没有任何内容经过检查。

### 查看结果

每个示例都会在 JSON `review_records` 列表中获得一条审查记录。将
该记录粘贴到拉取请求中。

| 审查记录字段 | JSON 键 |
|---|---|
| 示例路径 | `sample_path` |
| 模型和版本 | `model`, `version` 以及 `resolved_version` |
| 位置 | `location` 以及 `deployment_type` |
| 阶段 | `stage` |
| 两个里程碑的证据 | `deprecation.evidence` 以及 `retirement.evidence`，每项都包含其 `date` 以及 `basis` (`exact` 或 `lower_bound`) |
| 来源 | `sources` |
| UTC 检查日期 | `checked_utc` |
| 审查者 | `reviewer` |
| 截止日期 | `cutoff` |
| 判定 | `decision`, `rejection_kind` 以及 `reasons` |
| 下次审查 | `next_review`：参考日期之后一个月；如果某个里程碑即将进入时间窗口，则应提前审查。只有通过的示例才会有下次审查日期。 |

顶层键 `network_calls` 始终为 `0`。它是一个常量，而不是
测量结果：防护测试会检查这两种工具是否都未导入网络模块，
并检查运行时是否未打开套接字。

### 以只读方式收集数据

使用只读来源，并在 `sources`:

- 中注明。模型停用计划和 Microsoft Learn 上的停用策略：
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule>
  以及
  <https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirements>.
- 区域模型列表 (Models - List，API 2024-10-01)，其中会报告
  `lifecycleStatus` 以及 `deprecation.inference`，即停用日期：
  <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/models/list>.
  。Azure CLI 查询 `az cognitiveservices model list --location <region>`
  会读取区域模型元数据。此工具尚未验证其输出格式，
  因此请手动将值复制到 JSON 中，并将该命令注明为
  来源。

根据 Learn 权限参考，列出模型需要
`Microsoft.CognitiveServices/locations/models/read` ，列出部署
则需要 `Microsoft.CognitiveServices/accounts/deployments/read`。内置的
Reader 角色在控制平面上具有 `*/read` 权限，因此涵盖这两项操作。这些信息
来自文档；并未针对任何订阅实际运行。

切勿在这些文件中放入密钥、令牌、租户或订阅 ID，以及终结点。
测试会扫描此文件夹中的文件，查找 GUID、Azure 资源路径和
终结点主机名、承载令牌、类似密钥的字符串和用户配置文件路径，
但无法扫描你自己的文件。

### 验证共享部署 (授课教师)

共享部署是指整个班级通过项目连接或网关
访问的部署。这些步骤仅读取元数据：

1. 读取部署的模型名称、版本和发布者 (`properties.model`),
   及其 SKU (`sku.name`) 以及其升级选项 (`properties.versionUpgradeOption`).
   Deployments - List 参考文档 (API 2024-10-01) 对此进行了说明：
   <https://learn.microsoft.com/rest/api/aiservices/accountmanagement/deployments/list>.
   此处未验证用于列出部署的 Azure CLI 命令。
2. 编写一条清单条目。 `deployment_type` 是 SKU 名称。将
   你审查过的版本填入 `version` 并将部署当前提供的版本
   填入 `resolved_version`；不匹配会被拒绝。升级策略必须是
   `NoAutoUpgrade`: `OnceNewDefaultVersionAvailable` 并且
   `OnceCurrentVersionExpired` 可以将部署切换到其他版本，而
   未明确指定版本的部署会获得一个可能发生变化的默认版本。
3. 列出隐藏依赖项 (评估器、工具模型、代理定义、
   路由器) 作为 `dependencies`.
4. 当项目连接或网关位于模型前面时，请检查
   两端以及实际后端版本。连接正常并不代表模型已获
   批准。
5. 版本、区域或 SKU 有任何更改后，收到提供商通知后，以及每月，
   都要重新运行预检。

## Foundry Local 预检

### 检查内容

检查按以下顺序运行。Python 和 SDK 信息来自环境，
目录检查使用两个已保存的目录文件，探测则通过实时运行进行：

1. Python 版本为 3.11 到 3.14，与固定的 SDK 版本范围一致。
2. 已安装的 `foundry-local-sdk` 必须与固定版本完全一致。
3. 别名必须在目录中。不会替换为其他模型。
4. 别名及其 CPU 变体必须来自 `Public` 来源，且具有
   `apache-2.0` 或 `MIT` 许可证，CPU 变体还必须列出下载大小。
   大小会被报告，以便学习者在下载前查看。
5. 代理课程要求目录中的工具调用标志为 true。标志为 false
   以及目录未报告该标志的情况，均不符合资格。
6. 探测必须通过。是否准入取决于模型的实际表现，而不是某个标志：模型
   可能报告标志为 true，但仍无法完成工具往返。聊天课程
   要求收到简短回复，代理课程则要求完成工具往返。

如果没有 `--live` 就无法进行探测，因此最佳结果是 NOT EXECUTED
(`probe_not_run`，或者 `sdk_not_installed` （如果缺少 SDK）)。只有探测通过时，结果才是
ACCEPTED。拒绝结果始终优先于 NOT EXECUTED 原因，两者
都会列出。

此处，别名缺失会导致拒绝。在课程中，应在运行时通过代码解析别名，
并显示清晰消息后跳过；绝不要替换成其他模型。

### 保存目录

该工具从两个通过 Foundry Local CLI 保存的文件中读取目录：

```powershell
foundry model list -o json | Out-File -Encoding utf8 aliases.json
foundry model list --variants -o json | Out-File -Encoding utf8 variants.json
```

首次运行该 CLI 时会启动 Foundry Local 服务，并可能下载
执行提供程序。预检绝不会运行 CLI。Windows PowerShell 5.1
在使用重定向写入 `>`时会生成 UTF-16 文件；该工具只读取 UTF-8，并会报告
`catalog_unreadable` 而不是猜测。

### 运行预检

使用目录标志为 false 的别名进行代理课程：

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

检查日期是今天的 UTC 日期。此计算机未安装 Foundry Local，因此
拒绝结果会与 NOT EXECUTED 原因一同列出。如果某个别名通过了
所有目录检查，但计算机上没有 Foundry Local，则结果为 NOT EXECUTED，这
绝不表示失败，也绝不会触发下载：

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

| Python | 已安装的 SDK | 结果 |
|---|---|---|
| 3.11 到 3.14 | `foundry-local-sdk` 2.4.1 | 继续进行目录检查。 |
| 3.11 到 3.14 | 任何其他版本 | REJECTED， `sdk_outside_pin`. |
| 3.11 到 3.14 | 未安装 | NOT EXECUTED， `sdk_not_installed`. |
| 3.15 或更高版本，或低于 3.11 | 任何版本 | REJECTED， `python_version_unsupported`. |

在课程的 requirements 中固定 SDK 版本，例如：

```text
foundry-local-sdk==2.4.1; python_version < "3.15"
```

2.4.1 和 2.5.0 的 wheel 声明了 `Requires-Python: <3.15,>=3.11`。如果没有这个
标记，Python 3.15 上的 pip 会悄无声息地解析到旧的 1.2.x 系列 (发现了
1.2.4) 而不是报错。有了该标记，pip 就会明确报错。绝不要运行
`pip install foundry-local`：该名称是一个无关的第三方占位符。
请从组织批准的软件包源安装。预检比 pip 的
规则更严格 `==`：预发布版、后发布版或本地版本（例如
`2.4.1+cpu` ）都会被拒绝。 `sdk_outside_pin`.

固定版本时记录的冒烟测试显示，官方天气工具
流程在以下版本上能够正确响应： `qwen2.5-0.5b` SDK 2.2.1、2.3.0、2.3.1、2.4.0
和 2.4.1；而 SDK 2.5.0 无法使用该工具。更改固定版本前，请运行
实时探测。

### 实时探测

```powershell
python etc/model-preflight/foundry_local_preflight.py --alias qwen2.5-0.5b --lesson agent --live
```

在有 `--live` 且没有目录文件时，别名和变体列表来自
已安装的 SDK。如果两个目录文件都存在，则目录由这些文件提供，SDK
仅用于探测。 `--cache-dir` 会将 SDK 指向模型缓存。

- 变体必须已在本地缓存中。未缓存的变体会被
  跳过 (，状态为 NOT EXECUTED `probe_skipped`) ，且绝不会下载。
- 聊天课程在回复为 1 到 40 个词时通过。
- 代理课程必须使用只读工具完成往返：
  `lookup_course_topic`模型必须调用该工具，使用正确的名称和
  有效参数；查询必须找到主题，最终答案必须
  使用查询结果。
- 探测错误文本会截断至 500 个字符。文本可能包含本地路径，因此
  分享前请先检查。
- 预检绝不会调用用于下载模型或
  执行提供程序、注册模型或启动 Web 服务的 SDK 函数。如果代码中出现
  这些名称之一，测试就会失败。
- 尚未在真实 SDK 上运行实时路径。请参阅本文末尾。

### 本地模型生命周期

未找到 Foundry Local 生命周期或弃用策略。在拉取请求中记录“未找到
通知”，并注明日期和你检查过的来源；发布前及每月都要
再次检查。预检无法代你完成这些工作。它只能发现某个别名已从目录中移除
（对于该别名）。 (`alias_missing`).

一个 `phi-3` 别名会附带警告 `older_family`：在新的
示例中优先使用更新的系列。这是对内容时效性的偏好，不是弃用通知；警告
绝不会改变判定结果。

## 规则及其测试

每条规则、每个 NOT EXECUTED 原因和每项警告都有一个名为 `test_` 的测试，以及其
代码。在 `tests/test_guards.py` 中的防护测试会在这些表格与
代码不一致时失败。

### 生命周期规则

| 规则 | 类别 | 含义 | 测试 |
|---|---|---|---|
| `inventory_incomplete` | 未验证 | 缺少示例路径、模型、位置或部署类型信息。 | `LifecycleRuleTests.test_inventory_incomplete` |
| `version_not_exact` | 未验证 | 版本为空，或为 latest、default、auto，而非确切的已审查版本。 | `LifecycleRuleTests.test_version_not_exact` |
| `alias_moved_version` | 排除 | 部署解析出的版本与审查过的版本不同。 | `LifecycleRuleTests.test_alias_moved_version` |
| `upgrade_policy_not_pinned` | 排除 | 升级策略可能会将部署切换到其他版本。 | `LifecycleRuleTests.test_upgrade_policy_not_pinned` |
| `upgrade_policy_missing` | 未验证 | 未记录升级策略。 | `LifecycleRuleTests.test_upgrade_policy_missing` |
| `no_lifecycle_record` | 未验证 | 没有该模型和版本的生命周期记录。 | `LifecycleRuleTests.test_no_lifecycle_record` |
| `wrong_region` | 未验证 | 记录涉及其他位置，因此没有证据表明适用于此位置。 | `LifecycleRuleTests.test_wrong_region` |
| `wrong_deployment_type` | 未验证 | 记录涉及其他部署类型，因此没有证据表明适用于此部署类型。 | `LifecycleRuleTests.test_wrong_deployment_type` |
| `contradictory_records` | 未验证 | 同一元组的两条记录对阶段或日期意见不一致。 | `LifecycleRuleTests.test_contradictory_records` |
| `stage_preview` | 排除 | 阶段为预览版。 | `LifecycleRuleTests.test_stage_preview` |
| `stage_legacy` | 排除 | 阶段为旧版。 | `LifecycleRuleTests.test_stage_legacy` |
| `stage_not_ga` | 排除 | 阶段为即将弃用、已弃用或已退役。 | `LifecycleRuleTests.test_stage_not_ga` |
| `stage_unrecognised` | 未验证 | 阶段并非正式发布，且不属于预检已知的阶段 (例如 Stable). | `LifecycleRuleTests.test_stage_unrecognised` |
| `unknown_deprecation_date` | 未验证 | 缺少弃用日期，或该值不是日期。 | `LifecycleRuleTests.test_unknown_deprecation_date` |
| `unknown_retirement_date` | 未验证 | 缺少退役日期，或该值不是日期。 | `LifecycleRuleTests.test_unknown_retirement_date` |
| `deprecation_not_after_cutoff` | 排除 | 弃用日期在截止日期当天或之前 (如果日期是下限，则为未验证). | `LifecycleRuleTests.test_deprecation_not_after_cutoff` |
| `retirement_not_after_cutoff` | 排除 | 退役日期在截止日期当天或之前 (如果日期是下限，则为未验证). | `LifecycleRuleTests.test_retirement_not_after_cutoff` |
| `lower_bound_not_applicable` | 未验证 | 下限仅适用于公有云中未经微调的模型。 | `LifecycleRuleTests.test_lower_bound_not_applicable` |
| `milestone_evidence_missing` | 未验证 | 里程碑没有说明其日期来源的证据文本。 | `LifecycleRuleTests.test_milestone_evidence_missing` |
| `sources_missing` | 未验证 | 记录未列出任何来源。 | `LifecycleRuleTests.test_sources_missing` |
| `check_date_invalid` | 未验证 | 缺少 UTC 检查日期、该值不是日期，或晚于参考日期。 | `LifecycleRuleTests.test_check_date_invalid` |
| `check_date_stale` | 未验证 | 检查日期比参考日期早一个日历月以上。 | `LifecycleRuleTests.test_check_date_stale` |
| `ineligible_dependency` | 排除；如果依赖项为 | 隐藏依赖项 (评估器、工具模型、代理定义、路由器) 则未通过相同规则。 | `LifecycleRuleTests.test_ineligible_dependency` |

### 生命周期：NOT EXECUTED

| 原因 | 类别 | 含义 | 测试 |
|---|---|---|---|
| `no_inventory` | 未执行 | 清单未列出任何已发布的示例，因此未进行检查。 | `LifecycleNotExecutedTests.test_no_inventory` |
| `no_lifecycle_data` | 未执行 | 没有生命周期记录，因此无法提供证据。 | `LifecycleNotExecutedTests.test_no_lifecycle_data` |
| `not_authenticated` | 未执行 | 生命周期数据是在未登录的情况下导出的，因此不构成证据。 | `LifecycleNotExecutedTests.test_not_authenticated` |
| `data_unreadable` | 未执行 | 数据文件缺失、不是 UTF-8 JSON，或格式不正确。 | `LifecycleNotExecutedTests.test_data_unreadable` |

### Foundry Local 规则

| 规则 | 类别 | 含义 | 测试 |
|---|---|---|---|
| `python_version_unsupported` | 拒绝 | Python 版本不在 3.11 到 3.14 范围内，该范围与固定的 SDK 版本相对应。 | `FoundryLocalRuleTests.test_python_version_unsupported` |
| `sdk_outside_pin` | 拒绝 | 已安装的 foundry-local-sdk 与固定版本不完全一致。 | `FoundryLocalRuleTests.test_sdk_outside_pin` |
| `alias_missing` | 拒绝 | 别名不在目录中。不会替换为其他模型。 | `FoundryLocalRuleTests.test_alias_missing` |
| `source_not_public` | 拒绝 | 别名记录或其 CPU 变体并非来自 Public 来源。 | `FoundryLocalRuleTests.test_source_not_public` |
| `license_not_allowed` | 拒绝 | 缺少许可证，或许可证不是 apache-2.0 或 MIT。 | `FoundryLocalRuleTests.test_license_not_allowed` |
| `no_cpu_variant` | 拒绝 | 该别名没有 CPU 变体。 | `FoundryLocalRuleTests.test_no_cpu_variant` |
| `download_size_unknown` | 拒绝 | CPU 变体未列出下载大小。 | `FoundryLocalRuleTests.test_download_size_unknown` |
| `tool_flag_false` | 已拒绝 | 智能体课程需要工具调用，但目录标志为 false。 | `FoundryLocalRuleTests.test_tool_flag_false` |
| `tool_flag_not_reported` | 已拒绝 | 智能体课程需要工具调用，但目录中没有标志。 | `FoundryLocalRuleTests.test_tool_flag_not_reported` |
| `probe_failed` | 已拒绝 | 探测已运行，但模型未通过，无论标志是什么。 | `FoundryLocalRuleTests.test_probe_failed` |

### Foundry Local：未执行

| 原因 | 类型 | 含义 | 测试 |
|---|---|---|---|
| `sdk_not_installed` | 未执行 | 未安装 foundry-local-sdk，因此此处没有 Foundry Local。 | `FoundryLocalNotExecutedTests.test_sdk_not_installed` |
| `no_catalog_data` | 未执行 | 未提供目录数据。请传入两个目录文件，或使用 --live。 | `FoundryLocalNotExecutedTests.test_no_catalog_data` |
| `catalog_unreadable` | 未执行 | 目录文件缺失、不是 UTF-8 JSON，或格式不正确。 | `FoundryLocalNotExecutedTests.test_catalog_unreadable` |
| `probe_not_run` | 未执行 | 未请求实时探测。请在变体已缓存的情况下传入 --live。 | `FoundryLocalNotExecutedTests.test_probe_not_run` |
| `probe_skipped` | 未执行 | 变体不在本地模型缓存中；此预检不会下载模型。 | `FoundryLocalNotExecutedTests.test_probe_skipped` |
| `live_unavailable` | 未执行 | 无法打开实时运行时。 | `FoundryLocalNotExecutedTests.test_live_unavailable` |

### Foundry Local：警告

| 警告 | 类型 | 含义 | 测试 |
|---|---|---|---|
| `older_family` | 警告 | phi-3 系列较旧；新示例应优先选用更新的系列。 | `FoundryLocalWarningTests.test_older_family` |
| `live_cleanup_failed` | 警告 | 探测已完成，但关闭 SDK 时发生故障。 | `FoundryLocalWarningTests.test_live_cleanup_failed` |

## 其他情况及其测试

| 情况 | 测试 |
|---|---|
| 有证据支持且符合条件的元组，在两个里程碑日期均较晚时会被接受 | `LifecycleFixtureTests.test_the_eligible_inventory_is_accepted` |
| 里程碑日期恰好落在截止日期时会被拒绝 | `LifecycleBoundaryTests.test_a_milestone_must_be_strictly_after_the_cutoff` |
| 下界比截止日期晚一天时会被接受 | `LifecycleBoundaryTests.test_a_lower_bound_one_day_after_the_cutoff_is_accepted` |
| 任一里程碑落在时间窗口内都会导致样本被拒绝 | `LifecycleBoundaryTests.test_either_milestone_inside_the_window_rejects_the_sample` |
| 截止日期限制为该月的最后一天 | `LifecycleBoundaryTests.test_the_cutoff_clamps_to_the_month_end` |
| `gpt-5.2` 版本 2025-12-11，停用日期为 2027-06-08 | `LifecycleFixtureTests.test_gpt_5_2_version_2025_12_11_retiring_2027_06_08_is_rejected` |
| `gpt-4o-mini` 版本 2024-07-18 | `LifecycleFixtureTests.test_gpt_4o_mini_version_2024_07_18_is_rejected` |
| 仅脚注中提及的弃用信息 | `LifecycleFixtureTests.test_a_footnoted_deprecation_inside_the_window_is_rejected` |
| 每个拒绝用例都会触发各自的规则 | `LifecycleFixtureTests.test_each_rejection_fixture_trips_its_rule` |
| 已弃用的评分器会拒绝该样本 | `LifecycleFixtureTests.test_the_ineligible_grader_is_a_model_that_is_already_deprecated` |
| 未进行身份验证的导出：未执行 | `LifecycleNotExecutedTests.test_an_unauthenticated_export_has_no_records_and_is_not_executed` |
| 每种生命周期结果报告的网络调用次数均为零 | `LifecycleOutputTests.test_every_outcome_reports_zero_network_calls` |
| 聊天课程只有在探测通过后才会被接受 | `FoundryLocalDecisionTests.test_a_chat_lesson_is_accepted_only_after_a_passing_probe` |
| 智能体课程只有在工具往返调用通过后才会被接受 | `FoundryLocalDecisionTests.test_an_agent_lesson_is_accepted_only_after_a_passing_tool_round_trip` |
| 没有 Foundry Local 的机器上会显示“未执行”，且不会打开任何内容 | `FoundryLocalCommandLineTests.test_a_machine_without_foundry_local_is_not_executed_and_nothing_is_opened` |
| 实时运行不会触碰未缓存的变体 | `FoundryLocalCommandLineTests.test_a_live_run_leaves_an_uncached_variant_alone` |

## 测试样例

所有测试样例都是离线 JSON，且 `description`。其中不包含任何租户、
订阅、部署名称、密钥或终结点。

| 测试样例 | 内容 |
|---|---|
| `lifecycle/records.json` | 生命周期记录。 `gpt-5.2`, `gpt-4o-mini` 和 `mistral-document-ai-2512` 记录包含从区域模型列表和 2026-12-11 的停用时间表中读取的值 (该 `gpt-5.2` 弃用日期是一个下界)。每条 `example-*` 记录均为合成数据。 |
| `lifecycle/records_unauthenticated.json` | 未登录时尝试进行的导出。 |
| `lifecycle/inventory_eligible.json` | 在 2026-12-11 被接受的合成样本。 |
| `lifecycle/inventory_regression.json` | 三个回归样本，均在 2026-12-11 被拒绝。 |
| `lifecycle/inventory_rejections.json` | 每个都会触发一条规则的合成样本。 |
| `lifecycle/inventory_empty.json` | 无样本：未执行。 |
| `foundry_local/aliases.json` | 以下内容的格式 `foundry model list -o json`：从真实导出中复制的九条记录，以及三条合成 `example-*` 记录，分别用于来源、许可和大小规则。 |
| `foundry_local/variants.json` | 以下内容的格式 `foundry model list --variants -o json`，真实数据与合成数据的构成相同。 |
| `foundry_local/environments.json` | 命名的 Python 和 SDK 组合，包括 Python 3.15 以及 SDK 2.5.0 和 1.2.4。这些只是描述，并非真实的解释器。 |
| `foundry_local/probe_results.json` | 作为测试替身使用的探测结果。两种失败情况记录自 SDK 2.5.0；通过和未缓存的情况则为构造所得。 |

清单中的路径是占位符，并非此仓库中的文件。
真实记录中的日期读取于 2026-12-11，之后会过时：请从来源处
更新这些日期，再据此作出新的判断。

## 未验证的内容

- 尚未使用真实 SDK 运行 Foundry Local 实时探测。测试
  仅通过模拟 SDK 对其进行测试 (`tests/_fake_sdk.py`).
- 尚未验证 SDK 初始化或列出其目录是否会发起
  网络请求。请将 `--live` 视为可能会使用网络。
- 尚未验证 SDK 目录如何映射到 `Public` 来源。在一次
  记录的运行中，SDK 列出了 52 个别名，而 CLI 列出了 53 个，且没有
  `deepseek-r1-1.5b`。实时目录将该别名报告为 `alias_missing` ，而
  CLI 导出则报告为 `no_cpu_variant`。两者都会拒绝。
- 尚未验证 `az cognitiveservices model list` 的输出格式，以及用于
  列出部署的命令的输出格式。
- 记录的失败情况使用的是 SDK 2.5.0，而非固定版本 2.4.1。
  `lookup_course_topic` 尚未在 2.4.1 上运行探测。
- 假设每个别名对应一个 CPU 变体：列表中的第一个。
- 没有时区偏移的日期和时间按 UTC 读取。
- 防护测试是触发器，而非证明。它们会检查导入项和名称，
  但无法证明没有任何代码路径会访问网络。
- 测试仅在 Windows 上运行，使用 Python 3.10 至 3.15.2。Python 3.15
  情况下的 Foundry Local 预检是在描述的环境中检查的，
  而非在运行真实 3.15 解释器的 SDK 上检查，因为固定版本的 SDK 不
  支持 3.15。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->