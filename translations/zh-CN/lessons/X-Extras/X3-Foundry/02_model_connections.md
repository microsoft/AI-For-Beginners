# 模型连接：原生部署还是连接到其他模型？

> **已针对包含 GlobalStandard gpt-5.4-mini 部署的 Foundry 项目进行实时验证，日期为 2026-12-11**, 仅针对 B 部分：列表脚本实际运行了一次。 **未经实时验证:** A 部分 (讲师指南和门户步骤)、真实项目连接，以及 Foundry User 作为唯一角色。请参阅 [README.md](README.md) 了解整个扩展内容；本指南末尾说明了哪些内容仍未经验证。

欢迎! 此文件夹中的每个实验都会向云端运行的 <strong>模型</strong> 发送文本。你的代码不会说“使用这个模型文件”，而是指定 Foundry 项目中已有的某个对象，由项目处理其余事项。本指南会解释你可以使用的两种名称，并帮助你判断哪种适合课堂使用。

本指南分为两部分：

* **A 部分** 面向 <em>讲师</em>: 即准备 Foundry 项目并决定课堂可以使用哪些模型的人。
* **B 部分** 面向 <em>学习者</em>: 这是一个简短的、 <strong>只读</strong> 练习。它会列出项目中的内容，让你区分这两种名称。它不会更改任何内容。

你可以不做 A 部分而直接阅读 B 部分，也不需要运行任何脚本来学习本页内容。

## 模型进入代码的两种方式

本指南中使用的一些术语：

| 术语 | 此处的含义 |
|---|---|
| <strong>部署</strong> | 在项目的 Foundry 资源中已命名且可供使用的模型副本。你的代码使用部署的 <em>名称</em>, 这是由某人选定的名称，而不是模型自身的名称 |
| <strong>连接</strong> | 项目中保存的、指向外部对象的链接，例如已部署在另一个 Foundry 资源、Azure OpenAI 资源或网关后的模型。项目会保存地址和登录详细信息，因此你的代码不会 |
| <strong>范围</strong> | 谁可以使用某个连接：仅一个项目 (<em>项目范围</em>)，或同一资源中的每个项目 (<em>资源范围</em>) |
| <strong>后端</strong> | 实际通过某个名称运行模型的服务 |
| <strong>网关</strong> | 位于一个或多个后端之前并为其提供统一地址的服务。Azure API Management 就是一个例子 |
| <strong>别名</strong> | 网关为其路由到的模型指定的名称。对于别名，网关会决定由哪个后端作答 |
| <strong>托管标识</strong> | Azure 为你的项目提供的标识，使其无需密码或密钥即可调用其他 Azure 服务 |
| <strong>只读</strong> | 读取信息，不做任何更改 |

本扩展并列介绍两种路径：

| | 原生部署 | 项目连接 |
|---|---|---|
| 是什么 | 部署在项目 Foundry 资源中的模型 | 指向已在其他位置部署的模型的链接 |
| 你在其中设置的内容 `FOUNDRY_MODEL_DEPLOYMENT` | `<your-deployment-name>` | `<connection-name>/<model-name>`。对于网关， `<model-name>` 是为该连接选择的别名 |
| `01_first_response.py` | 以只读方式查找部署 (只读)，打印其模型、版本和部署类型，然后提出一个问题 | 打印一条说明，跳过查找，但仍会提出问题。如果服务拒绝请求，脚本会显示该答复并停止 |
| `03_prompt_agent.py` 并 `04_agent_framework.py` | 在代理中存储名称并读回：“使用模型部署‘...’” | 存储引用并读回：“使用项目连接‘...’” (模型“...”)" |
| 谁负责模型的整个生命周期 | 你的 Foundry 资源的所有者 | 目标的所有者，可能是另一个人或团队 |
| 哪些内容可能在你不做任何操作的情况下发生变化 | 配额和模型的退役日期 | 上述两项，以及轮换的密钥、撤销的权限、已删除的部署，或现在指向另一个模型的别名 |

Learn 将第二种路径称为 <em>连接的模型</em> (以前称为 <em>管理员连接的模型</em>)。还存在其他类型的连接，例如搜索服务连接，与本指南无关。

## A 部分：讲师指南

在告诉课堂使用连接之前，请先阅读本部分。如果你只想了解原生路径，请跳到 B 部分。

### A1. 从原生部署开始

除非有特殊原因，否则请使用原生部署。只有在你需要的模型 <em>已经</em> 部署在其他位置时，额外使用连接才值得，例如部署在组织已在运行的 Azure OpenAI 资源中，或部署在组织控制的网关后。原生部署更简单，而且你可以控制其整个生命周期。

### A2. 创建连接 (仅限讲师)

<strong>学习者脚本绝不能创建或更改连接</strong>, 课堂笔记本也绝不能配置共享基础设施。连接应由负责项目和目标的人员创建。请在 Foundry 门户中创建连接 (菜单名称可能会变动；如果与你看到的不同，请按照“参考资料”中的 Learn 页面操作):

1. 登录 <https://ai.azure.com> 并确保已启用 **New Foundry** 切换开关。
2. 打开项目并选择 <strong>连接</strong>. (**模型 > 连接** 会显示模型连接。)
3. 选择 <strong>添加连接</strong>, 然后选择 <strong>模型</strong>.
4. 选择来源。对于课堂， **Microsoft Foundry**, **Azure OpenAI** 和 **AI Gateway** 是本指南涵盖的来源。 **OpenAI** 来源 (是兼容 OpenAI 的地址加上一个密钥) 而 **Serverless Model (预览版)** 来源在此处不是默认选项。
5. 选择 <strong>最小范围</strong>. 使用 <em>项目范围</em>, 这样只有课堂所在的项目可以使用此连接。 <em>资源范围</em> 连接可供该资源中的每个项目使用，其中可能包括其他课堂。
6. 仅选择 **课堂所需的模型或别名.** Learn 要求“至少有一个支持代理协议和工具的模型或别名”。对于本扩展，这意味着支持 Responses 协议和工具 (函数) 调用。
7. 授予项目的托管标识访问目标的权限。请向目标所有者申请 <strong>仅允许调用模型的最小权限角色</strong>, 绝不要使用 Owner 或 Contributor。Learn 页面没有为此步骤指定角色，因此本指南也不指定。

如果可以选择，请优先使用 Microsoft Entra ID (即项目的托管标识) 而不是密钥。密钥会绕过角色检查，而且还会增加一项需要保护的机密。如果连接中保存了密钥，请让它留在原处：不要将其复制到脚本、笔记本、 `.env` 文件或此存储库中。

### A3. 判断是否接受连接

检查每一行。如果任何检查未通过， <strong>请拒绝此连接</strong>.

| 检查项 | 在以下情况下拒绝 | 如何确认 |
|---|---|---|
| 范围 | 范围超出课堂所需 (例如，资源范围的连接可供该资源中的其他项目使用)，或者连接位于与学习者项目不同的项目中 | 门户会显示范围。从学习者所在的项目中打开连接 |
| 目标 | 项目无法访问目标，或目标所有者尚未授予托管标识访问权限 | 如果 A4 中的测试提示出现登录、权限或未找到相关答复，则表示失败。不要用未获授权的密钥来“修复”它 |
| 协议 | 所选模型或别名不支持实验使用的 **Responses** 协议，或不支持工具调用 | Learn 自身的检查：发送一个基本提示，然后测试工具调用 (A4)。对于网关，基 URL 以 `/openai/v1`结尾，路径中不包含部署名称，也不包含 `api-version` |
| 后端 | 你无法说出其背后的实际模型、版本和区域，或其所有者不愿保证该模型在课堂结束后至少六个月内仍可用 | 请书面询问目标所有者。别名或轮换的密钥可能会改变实际作答的模型，而你的项目无需做任何更改 |
| 路由 | 网关为你选择后端 (不透明路由) 或在某个模型故障时回退到另一个模型 | 请索取路由规则。如果存在任何你无法确认不可能使用的后端，就拒绝该连接 |
| 评分器 | 你添加的 <strong>基于模型的评分器</strong> (即对另一个模型的回答进行评分的模型) 在评估练习中，是通过未通过这些检查的连接来访问的 | 此扩展自身的评分使用普通 Python (进行精确匹配) ，不需要评分器。如果你添加评分器，它必须与被评分的模型一样，在同样的六个月内保持可用 |
| 功能 | 实验步骤需要代理记忆、安全防护、Foundry IQ、代理优化、合成数据生成、实时音频或视觉决策模型 | Learn 将这些列为连接模型不支持的功能。不要在课堂中使用它们 |

> **连接成功并不代表模型已获批准.** 连接只说明项目可以访问某个对象。它不会告诉你实际作答的是哪个模型、该模型六个月后是否仍然存在、由谁付费或适用哪种配额。本指南未验证连接模型的计费方式，因此请询问目标所有者。

### A4. 先测试一个提示，再单独测试工具

按照以下说明设置两个环境变量 [README.md](README.md)第 3 步，但将连接引用用作模型：

```powershell
$env:FOUNDRY_MODEL_DEPLOYMENT = "<connection-name>/<model-name>"
python 03_prompt_agent.py
```

分别查看输出中的两个部分：

1. **一个提示.** 这一行 `The stored definition uses the project connection '<connection-name>' (model '<model-name>').` 表明代理存储了你的引用，且项目已将其返回。接下来的几行会显示带标签的问题，例如 `The agent answered 'setup', which counts as: setup`。这就是通过连接回答的一个提示。
2. **工具契约.** 这些行 `Tool call: lookup_lesson(...)` 和 `The answer contains the lesson path the tool returned: yes` 表明模型请求调用函数、你的代码检查了参数并运行函数，然后模型使用了结果。模型可能能够回答普通提示，却仍无法调用工具，因此需要单独检查这一项。

如果任一部分失败，该连接就尚未准备好供课堂使用。脚本会发送大约三次模型请求。Learn 还建议在门户的 Agent Playground 中进行同样的两项检查。

### A5. 出现故障时，立即停止

脚本会打印一条简短消息并停止。该消息以“未尝试其他模型、连接或终结点。”结尾。你也应该这样做：修复连接，或选择另一条获批路径，并告知学习者。绝不要：

* 将脚本指向后端自身的地址，因为这会绕过网关及其实施的所有控制；
* 将目标中的密钥复制到脚本、笔记本或环境变量中；
* 将学习者自己的登录令牌转交给连接模型或网关 (Learn 对代表用户执行操作的工具发出过此类警告，而此处的脚本都不会这样做);
* 让代码在某个模型失败时悄悄尝试其他模型。

尚未检查真实服务对已删除或无法访问的连接会返回什么内容。对于 400、401、403、404 和 429，脚本会给出特定提示；对于其他 HTTP 状态，则会显示“服务返回了 HTTP ...”以及相同的结束语。

### A6. 网关和自带模型：仅限讲师扩展

网关或 <strong>自带模型</strong> (即使用由其他人托管的模型)不属于学习者使用的路径。如果你要添加此类内容：

* <strong>确认每个后端</strong> 网关可能使用的后端：包括其模型、版本和区域、是否支持 Responses 协议以及是否支持工具调用。拒绝不透明路由、自动回退，以及任何无法映射到具名后端的别名。
* 发送网关的完整运行时地址，绝不要发送后端地址。对于 Responses，Learn 指出应使用以 `/openai/v1`结尾的基 URL，路径中不带部署名称，也不带 `api-version`.
* 不要让课堂使用 **Serverless Model** 连接；此功能仍处于预览阶段，除非你的团队已接受相关风险。
* 不要围绕连接模型不支持的功能设计实验步骤 (参阅 A3 的最后一行).

### A7. 记录需要的信息

在 <strong>存储库之外</strong>: 保留一份简短记录，包括日期、项目名称 (而不是其终结点)、连接的名称、来源和范围、目标所有者、后端模型、版本和区域 <em>这些信息以所有者提供的内容为准</em>, 、退役日期、测试的协议、 `03_prompt_agent.py`的输出，以及你未检查的内容。绝不要记录密钥、令牌、终结点、租户或订阅 ID，也不要记录学习者的真实消息。

## B 部分：学习者练习 (只读)

在此练习中，你将列出项目包含的内容，并判断哪些模型是 <em>原生的</em> 哪些是通过 <em>连接</em>. 你需要按照 [README.md](README.md)中的第 1 至第 3 步完成设置 (包括软件包、登录和环境变量)。此脚本只会读取 `FOUNDRY_PROJECT_ENDPOINT`，因此即使你尚未选择部署，也可以运行它。

### B1. 保存脚本

将其保存为 `list_models.py` 此文件夹中，与 `foundry_common.py`:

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

脚本的作用，简单来说：它使用 `DefaultAzureCredential` (你的 `az login` 会话)登录，打开你的项目，并发出两个 <strong>读取</strong> 请求，一个用于部署，一个用于连接。每个列表都位于各自的 `try`中，因此即使无权查看其中一个列表，你仍能看到另一个。它会打印连接的名称和类型，以及 <em>除此之外的任何信息</em>: 连接的地址、凭据和元数据可能包含机密信息，而脚本从不向服务请求凭据。

我们曾对一个真实项目运行过此脚本一次。它发送了两个 `GET` 请求并打印了两个列表。离线测试也会使用一个虚假服务运行此脚本，并检查它只发送 `GET` 请求且绝不打印机密信息。

### B2. 运行脚本

```powershell
python list_models.py
```

以下输出来自 `tests/`中的离线模拟服务。名称是为测试虚构的，并非来自真实项目。在我们的实际运行中，真实列表包含相同的列：一个原生部署及其模型、版本和 `GlobalStandard` 类型，连接列表则为空。

```text
Deployments (name | model | version | deployment type | connection)
  test-deployment | test-model | test-version | Standard | none (native)
  test-connected-deployment | test-model | test-version | Standard | test-connection
Connections (name | type)
  test-connection | ApiKey
```

### B3. 阅读输出

* <strong>名称</strong> 是你的代码填入 `FOUNDRY_MODEL_DEPLOYMENT` 的内容，适用于原生部署。
* <strong>模型</strong> 和 <strong>版本</strong> 是你的项目所声明的、该名称对应的内容。 `not reported` 表示项目未提供说明，这与“没有”并不相同。
* <strong>部署类型</strong> 说明部署的托管和计费方式。 `Standard` 和 `GlobalStandard` 都是示例。
* <strong>连接</strong> 对于原生部署而言， `none (native)` 是相应的值。名称表示该部署通过此连接提供。
* <strong>连接</strong> 只显示名称和类型。列表不会显示连接提供哪些模型。请询问你的讲师，或在门户中打开 **模型 > 连接** 。

以下两种结果都合理，并非错误：

* `could not list: Sign-in or permission problem ...` 表示你的角色可能无权读取该列表。请在下表中填写“无权访问”，然后继续。 (我们实际运行时两个列表都能正常显示，但该账户拥有比 Foundry User 更广泛的角色，因此哪些角色可以列出部署或连接尚未验证。)
* 连接列表为空，表示你的项目没有任何连接。

这些脚本说明的每条服务错误消息都以这句话结尾： `No other model, connection or endpoint was tried.` 其中一些消息会提到 `FOUNDRY_MODEL_DEPLOYMENT`，但此脚本不会使用它。这里请忽略这部分。

### B4. 填写表格并作答

复制此表，并为你看到的每个部署填写一行：

| 名称 | 原生还是连接式？ | 我会填入 `FOUNDRY_MODEL_DEPLOYMENT` | 模型由谁负责？ |
|---|---|---|---|
| | | | |

然后用自己的话回答：

1. 哪些部署是原生部署？你如何判断？
2. 是否有部署名称指明了某个连接？这说明其模型在哪里运行？
3. 对于这两种路径，你会在 `FOUNDRY_MODEL_DEPLOYMENT`中设置哪个确切字符串？每个部分应从哪里获取？
4. 连接背后的模型由谁负责？说出该负责人可以做的两件事，而你从自己这边不会察觉。

### B5. 先预测，不要运行

你将 `FOUNDRY_MODEL_DEPLOYMENT` 设置为一个连接引用，然后运行 `01_first_response.py`。脚本会在发送提示之前打印什么？它不会发送哪个请求？如果服务拒绝该引用，会发生什么？先写下你的预测，然后对照答案核对。 <em>之前</em> 它发送提示之前会打印什么？它 <strong>不会</strong> 发送哪个请求？如果服务拒绝该引用，会发生什么？先写下你的预测，然后对照答案核对。

### 讲师参考答案

| 问题 | 答案 |
|---|---|
| B4.1 | 连接列中写着 `none (native)` |
| B4.2 | 连接名称表示部署通过该连接提供，因此模型运行在目标位置，而不是你的资源中。结果为空并不能证明任何事情：我们尚未验证服务是否会以这种方式列出连接式模型 |
| B4.3 | 原生： `<your-deployment-name>`。连接： `<connection-name>/<model-name>`。模型名称或网关的别名由讲师提供，或从门户中的 **模型 > 连接** 获取，因为列表不会显示它 |
| B4.4 | 目标位置的所有者。他们可以删除部署、轮换密钥、撤销项目的访问权限、将别名指向另一个模型，或停用该模型。被拒绝的请求会显示为错误，但别名悄然指向另一个模型则不会显示，因此 A3 要求以书面形式确认后端 |
| B5 | 它会打印提示“`FOUNDRY_MODEL_DEPLOYMENT` 看起来像项目连接 ('<connection-name>/<model-name>')，而不是部署名称，因此此脚本不会查询它……”。它会发送 <strong>不会发送任何</strong> 部署查询。随后，它会将该引用作为模型发送提示。如果服务拒绝该引用，脚本会打印说明错误并停止，同时说明没有尝试其他模型、连接或终结点。我们实际运行时，一个虚构的引用因 HTTP 400 而被拒绝，错误为 (未找到连接)，这表明服务会将斜杠前的部分读取为连接名称。我们没有测试真实连接 |

## 本指南未验证的内容

| 未验证事项 | 重要性 |
|---|---|
| 项目终结点上的 Responses 路由是否接受真实的 `<connection-name>/<model-name>` 连接引用（直接调用时） (`01_first_response.py`) | 我们的项目没有连接。一个虚构的引用被读取为连接名称并遭到拒绝 (HTTP 400)；在此直接路由和调用代理时均如此 (`03_prompt_agent.py`). `03_prompt_agent.py` 并且 `04_agent_framework.py` 将该引用存储在代理中，这是文档所述的用法 |
| 通过连接提供的部署是否会在列表中报告其连接名称 | SDK 有一个 `connection_name` 字段，但我们看到的真实列表中没有连接式部署 |
| 已删除或无法访问的连接实际会返回什么状态代码 | 虚构连接返回了 HTTP 400。对于已删除或无法访问的真实连接，脚本会安全地处理，但具体提示可能有所不同 |
| 哪些角色可以列出部署和连接 | B 部分可能会显示 `could not list` |
| 连接式模型的用量如何计费，以及适用哪种配额 | 请询问目标位置的所有者 |
| 目标位置必须向项目的托管标识授予什么角色 | Learn 页面未说明 |

## 参考资料

* [代理的连接式模型 (Learn)](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Microsoft Foundry 的基于角色的访问控制 (Learn)](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [模型停用时间表 (Learn)](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [应使用哪个 SDK 和终结点 (Learn)](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [返回 extra 的 README](README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->