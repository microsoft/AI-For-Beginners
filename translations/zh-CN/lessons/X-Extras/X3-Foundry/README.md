# 在云中使用 Microsoft Foundry (可选扩展)

> **已于 2026-12-11 使用带有 GlobalStandard gpt-5.4-mini 部署的 Foundry 项目进行实时验证**, 仅限原生部署。 **未进行实时验证:** 项目连接、其他模型、仅具有 Foundry User 角色的情况、HTTP 429 限制、格式错误的工具参数，以及除 Windows 和 Python 3.13 以外的任何系统 (请参阅 [我们测试了什么，以及没有测试什么](#what-we-tested-and-what-we-did-not)).
>
> **此扩展需要 Azure 订阅，并且可能产生费用** (请参阅 [费用](#cost))。如果你没有订阅，请从 [Foundry Local](../X2-FoundryLocal/README.md)开始，它会在你自己的电脑上运行模型，无需帐户。

欢迎! 在课程的大部分内容中，代码都在你自己的电脑上运行。这个可选扩展会展示当模型在 <strong>云端</strong>, 的 **Microsoft Foundry 项目** 中运行时会有哪些变化；该项目由你或讲师拥有。你将发送第一个请求，了解模型如何连接到项目，创建并调用一个小型 <strong>提示代理</strong>, ，然后通过 **Microsoft Agent Framework**, 的两种路径运行相同的 20 个标注问题，以便使用同一套固定评分标准比较这两种路径。

其他课程都不依赖本课，因此你可以现在跳过，之后想学时再回来。

| 部分 | 文件 | 要做什么 |
|---|---|---|
| 1 | [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | 查明部署名称对应的模型，然后发送一条简短的虚构提示 |
| 2 | [`02_model_connections.md`](02_model_connections.md) | 了解模型连接到项目的两种方式，并列出项目拥有的内容 (只读) |
| 3 | [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | 创建一个使用临时名称的版本化提示代理，调用它，然后将其删除 |
| 4 | [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | 通过 Agent Framework 的两种路径，使用相同的问题和相同的评分标准运行并比较结果 |
| 5 (可选) | [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | 使用和不使用小型纯文本 <strong>代理技能</strong>, 运行相同的问题，并观察模型何时加载该技能 |

## 你将学到什么

* 什么是 Foundry 项目、项目终结点和模型部署
* 如何使用 Microsoft Entra ID 而不是 API 密钥登录，以及你需要什么角色
* 如何使用 Azure AI Projects SDK 向 Responses API 发送请求，以及如何检查部署名称实际对应哪个模型
* 原生部署与连接到另一资源中模型的项目连接之间有何区别
* 如何创建、调用和删除版本化提示代理
* 由应用程序拥有的代理与由服务管理的代理有何不同（使用相同的任务和评分标准）
* 如何使用固定评分标准为回答打分、报告分母，并手动检查一项错误
* 什么是代理技能、模型如何逐步使用它，以及如何在信任技能之前进行检查 (可选的第 5 部分)
* 首次请求、代理运行和完整课程可能产生的费用，以及运行之前如何了解这些费用

## 什么是 Microsoft Foundry？

**Microsoft Foundry** 是微软用于构建 AI 应用和代理的云平台。你可以在 <strong>项目</strong>. 中组织工作。项目包含你的 <strong>模型部署</strong>, 代理以及与其他资源的连接，并拥有一个 Web 地址，即 <strong>项目终结点</strong>. 。代码使用 **Microsoft Entra ID**, 登录，这是用于保护 Azure 帐户的登录服务；服务通过 <strong>角色</strong>.

决定你的帐户可以执行哪些操作。此扩展会用到以下几个术语：

| 术语 | 此处的含义 |
|---|---|
| Foundry 项目 | Azure 订阅中的工作区，用于存放部署、代理和连接 |
| 项目终结点 | 项目的 Web 地址，格式为 `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`。它不是机密，但不要公开发布 |
| 模型部署 | 项目可以调用的模型副本，并以名称标识。创建者可以自行选择名称，因此部署名称只是一个昵称，不能证明它对应哪个模型 |
| Responses API | 脚本用于发送提示并获取回答的请求格式。在项目终结点上，它与 OpenAI Responses API 兼容 |
| Microsoft Entra ID | 微软的登录服务。你只需登录一次，使用 `az login`，脚本便会重复使用该登录信息。整个过程不涉及 API 密钥 |
| 角色 | Azure 中的一组权限。此扩展所需的最小权限角色是 **Foundry User** (请参阅 [你需要的角色](#the-role-you-need-foundry-user)) |
| 令牌 | 一小段文本，大致相当于一个短词或一个词的一部分。模型读取和生成令牌，服务通常按令牌计费 |
| 提示代理 | 保存在项目中并带有名称和版本号的模型、指令及可选工具 |
| 工具 | 一种普通函数，模型可以 <em>要求</em> 你的代码运行。此处的工具是对课程内容的只读查询 |
| Microsoft Agent Framework | 微软用于在 Python 和 .NET 中构建代理的开源库。此扩展使用其 Python 包 |

Foundry 曾多次更名。旧版页面和屏幕截图可能会显示 *Azure AI Foundry* 或 *Azure AI Studio*, 角色也更名了。Foundry 门户中有一个 **新版 Foundry** 切换开关。请确保已开启，因为以下步骤针对的是新版门户。

## Foundry Local 还是托管的 Foundry 项目？

这两种方式都使用了 *Foundry*, 这个词，但它们是不同的东西。Foundry Local 在你的电脑上运行模型。托管的 Foundry 项目则在云端运行模型。

| | Foundry Local ([另一个扩展](../X2-FoundryLocal/README.md)) | 托管的 Foundry 项目 (此扩展) |
|---|---|---|
| 模型的运行位置 | 在你自己的电脑上 | 在云端，也就是部署所在的 Azure 区域 |
| 所需条件 | 无需帐户、密钥或付款 | Azure 订阅、Foundry 项目、模型部署和角色 |
| 费用 | 服务不收费。它使用你电脑的处理器和磁盘 | 通常按令牌计费，因此每次运行都会产生费用 |
| 登录 | 无需登录 | Microsoft Entra ID (`az login`) |
| 模型 | 你选择并下载的模型 | 部署名称背后的模型。名称不等于身份，因此脚本 01 会读取并确认实际模型 |
| 文本的去向 | 提示和回答都在你的电脑上处理 | 提示会发送到服务。只能使用虚构数据或已获同意的数据 |
| 由谁确保模型可用 | 由你负责，以文件形式保存在你的磁盘上 | 由服务和部署的所有者负责。模型会按公布的计划停用 |
| 可能出现的问题 | 下载文件过大、电脑运行缓慢 | 登录或角色问题、配额限制 (HTTP 429)、找不到部署或部署已停用、出现意外账单 |
| 适用于 | 无需帐户即可学习 | 共享课堂项目、由服务为你存储的代理，以及练习真实项目所需的习惯 |

如果你刚接触这些内容，请先学习 [Foundry Local 扩展](../X2-FoundryLocal/README.md) 。这是入门的第一步：它不需要订阅，并会讲解此扩展会重复使用的评分方法。

也可以不使用项目，直接通过托管模型所在 Azure 资源的地址调用该模型。这种方式不包含代理、评估或 Foundry 平台工具，因此此扩展不会使用它，而且我们也没有对此进行测试。

## 由谁拥有？

脚本 01 是最简单的情况：代码直接向项目中的部署发送提示，除响应外不会保存任何内容 (请参阅 [费用](#cost))。脚本 03 和 04 会加入 <em>代理</em>, ，而“ <em>代理</em> ”一词可能指两种不同的东西。运行脚本 04 之前，请阅读下表：

| | 路径 1：应用程序拥有 (`Agent` + `FoundryChatClient`) | 路径 2：服务管理 (`FoundryAgent`) |
|---|---|---|
| 是什么 | 一个 `Agent` 对象，存在于你的 Python 进程中并调用部署 | 一个客户端，用于访问保存在项目中的代理；该代理绑定到名称和版本号 |
| 由谁拥有指令和评分标准 | 你的脚本 | 已存储的代理版本 (脚本 04 会根据相同文本创建一个临时代理) |
| 由谁声明工具 | 你的脚本 | 已存储的代理版本 |
| 由谁运行函数 | 你的脚本 | 你的脚本。服务不会运行 `lookup_lesson`；它会要求你的代码运行该函数 |
| 使用哪个模型 | 在 `FOUNDRY_MODEL_DEPLOYMENT` | 模型 (或连接) 中指定，并存储在代理版本内。对于此路径，Agent Framework 不接受模型设置 |
| 项目中存储的内容 | 响应，默认保留 30 天 | 代理及其版本，以及响应 |
| 需要清理的内容 | 无需清理手动创建的内容 | 临时代理。脚本会在一个 `finally` 代码块 |
| 中将其删除 | 费用项目 | 模型令牌 (模型令牌；代理运行的费用包括模型调用以及任何工具的费用。此扩展不使用服务端工具) |

* <strong>每个问题都会从头开始</strong> 两种路径都是如此。在单个问题中，工具调用后的后续请求会通过前一个响应的 ID 引用它：两种路径都会为该后续请求发送 `previous_response_id` 。我们的实时运行已确认，真实服务接受脚本 03 中以及脚本 04 两种路径中的这种后续请求。
* 在你的 Python 进程中运行的 `Agent` 代理 <strong>并</strong> 不是由 Foundry 托管的代理。部署托管代理以及构建由多个代理组成的系统不在此扩展的范围内。
* 这些脚本不使用旧版 Assistants API (线程和运行) ，也不使用仅限预览版的功能。

## 开始之前

在课堂上，讲师通常会准备好项目、部署和角色。如果你要独自操作，微软的 [Foundry 资源设置快速入门指南](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources) 会介绍具体方法。

| 所需条件 | 详情 |
|---|---|
| Azure 订阅 | 可以是你自己的、学校的或讲师的。此扩展可能产生费用，因此请先阅读 [费用](#cost) 部分 |
| Foundry 项目 | 在 Foundry 门户 [ai.azure.com](https://ai.azure.com) 中创建，并确保 **新版 Foundry** 切换开关已开启。你需要项目终结点 |
| 该项目中的模型部署 | 部署模型必须支持 Responses API 和工具调用，并且所在区域有可用配额。此扩展不推荐特定模型：请询问讲师应该使用哪个部署。该部署应至少在课程结束后继续可用六个月，因此请检查其停用日期 |
| Microsoft Entra 登录 | Azure CLI，并使用 `az login` ([安装它](https://learn.microsoft.com/cli/azure/install-azure-cli)) |
| 一个角色 | **Foundry User** ，适用于你的项目或其 Foundry 资源 (见下文) |
| Python | 3.11 至 3.14。超出此范围时，脚本会显示提示并停止。我们的实时运行在 Windows 上使用了 Python 3.13.14。离线测试已在 Windows 上通过，测试版本包括 Python 3.11、3.12、3.13 和 3.14 |
| 磁盘空间 | Python 包约占 110 MB |
| 耗时 | 仅在 Windows 上测量过一次，因此不作保证：脚本 01 耗时约 10 秒，脚本 03 耗时约 24 秒 (其中创建代理约花了 11 秒)，脚本 04 搭配 `--limit 5` 约 36 秒，完整运行脚本 04 约 78 秒。登录可能会多花约一秒，因为登录库会在使用你的 `az login` 会话之前尝试其他凭据来源。每个脚本首次启动时，Python 加载大型包也可能耗时更久 (在我们部分离线测试中，繁忙的 Windows 电脑上耗时为 30 到 60 秒) |

如果你还没有为课程配置 Python，请从 [如何运行代码](../../0-course-setup/how-to-run.md).

### 你需要的角色：Foundry User

**Foundry User** 是 Microsoft Learn 为构建和测试代理以及使用已部署模型的人员推荐的最小权限角色。请申请此角色，而不要申请 Owner 或 Contributor。 **我们尚未验证 Foundry User 是否足够 (未经验证):** 我们用于实时运行的帐户还拥有更广泛的角色，因此此次运行无法说明 Foundry User 单独能执行哪些操作。

* **名称:** Foundry User 曾被称为 **Azure AI User** ，直到微软重命名 Foundry 角色。权限没有变化。在更名逐步推出期间，旧版页面以及门户中的某些位置仍可能显示旧名称。
* **范围:** Microsoft 的角色页面建议将其分配到 **Foundry 资源**, 而 SDK 概览建议分配到 **Foundry 项目**. 请在项目上申请该角色；如果登录或调用仍然失败，再在资源上申请。我们尚未验证在此补充材料中，哪种范围足以满足每个调用的要求。
* **它无法执行的操作:** 创建项目或帐户、管理模型部署或发布代理。本补充材料不需要这些操作。
* **只读查询:** 脚本 01 和 04 会读取你的部署详细信息，第 2 部分会列出部署和连接。这些查询在我们的实际运行中成功了，但该帐户拥有更广泛的角色，因此我们尚未验证 Foundry User 单独是否有权读取这些内容。如果查询遭到拒绝，脚本会说明模型身份 `UNVERIFIED` ，并继续使用你指定的部署。它绝不会切换到其他部署。
* **由谁授予:** 项目或资源的所有者。在 Foundry 门户中，所有者打开 <strong>管理</strong>, 然后打开 <strong>项目详细信息</strong>, 然后打开 <strong>用户</strong>, 然后选择 <strong>添加用户</strong>.
* **在脚本中:** Microsoft Learn 建议在重命名逐步推出期间使用角色的定义 ID，而不是角色名称。本补充材料不会在代码中分配任何角色，因此两者都不需要。

脚本从不使用 API 密钥。密钥会绕过角色检查，因此我们仅使用 Microsoft Entra ID。 [角色页面](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry) 包含详细信息。

### 区域和配额

部署位于一个 Azure 区域中，并非每种模型都在每个区域提供。每个部署都会占用 <strong>配额</strong>: 该限制按订阅、区域和模型分别设置，并以每分钟令牌数衡量。如果许多学员共用一个部署，或者你连续多次运行脚本 04，服务可能会返回 **HTTP 429** (请求过多)。此时脚本会显示“速率或配额限制 (HTTP 429)”。等待一分钟后重试，或向讲师申请更多配额。若要进行规模较小的运行，请使用 `python 04_agent_framework.py --limit 5`。查看配额可能需要其他角色，因此请咨询讲师。

请阅读 Microsoft 关于 [配额](https://learn.microsoft.com/azure/foundry/how-to/quota) 和 [区域可用性](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability).

### 费用

> **运行这些脚本并非免费.** 我们在一次实际运行中测量了请求数和令牌数，但没有列出价格，也无法告知你具体花费了多少钱。在运行任何内容之前，可使用本节估算费用。

<em> 标准部署类型按 <strong>令牌</strong>: 计费，包括提示中的令牌和回答中的令牌。 </em>预配* 部署类型按小时对预留容量计费，无论其是否处理请求。脚本 01 会显示你的部署类型。
* 代理运行会按其模型调用计费，此外还包括服务运行的任何工具。本补充材料不使用任何服务端工具。
* 我们不列出价格，因为价格取决于模型、区域和部署类型。请使用 Microsoft 的 [费用估算指南](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) 并结合你自己的价目表。

| 脚本 | 发送的请求数 (至少) | 其中模型调用数 (至少) |
|---|---|---|
| `01_first_response.py` | 2 | 1 |
| 第 2 部分中的列表 | 2 | 0 |
| `03_prompt_agent.py` | 6 | 3 |
| `04_agent_framework.py --limit 5` | 18 | 14 |
| `04_agent_framework.py` (全部 20 个问题) | 48 | 44 |
| `05_agent_skill.py --limit 5` | 11 | 10 |
| `05_agent_skill.py` (全部 20 个问题) | 41 | 40 |

<em>请求</em> 包括只读查询，以及代理的创建和删除调用。 <em>模型调用</em> 指使用令牌的 Responses 请求。数量是 <strong>最低值</strong>: 假设模型仅针对工具问题调用工具一次，而从不在分类问题中调用。如果它更频繁地调用工具，脚本就会发送更多请求，但不会超过固定上限。在我们的实际运行中，完整的脚本 04 发送了 49 个请求，其中 45 个是模型调用，因为在路线 2 中，模型在一个分类问题上调用了工具。对于脚本 05，最低数量为一次部署查询，加上两次运行中每个问题各一次模型调用。每当模型加载技能或读取其中一个文件时，运行 B 就会多发送一次模型调用 (每个问题最多多 3 次)，而且每次调用都会重复技能文本，因此输入令牌数会增加。在我们的一次实际运行中， `--limit 5` 进行了 13 次模型调用 (运行 A 中 5 次，运行 B 中 8 次)，运行 B 读取了 6,706 个输入令牌，而运行 A 为 624 个。

完整运行一次脚本 04 大约会使用 10,000 到 15,000 个令牌。这是根据提示大小得出的粗略估算。我们的一次实际运行测得约 12,400 个令牌，包含两条路线。脚本 04 会在结束时显示实际总数。

* 费用数据可能需要 8 到 24 小时才会显示在 Azure 中。Azure 成本管理中的预算会发送警报，但不会停止支出。请参阅 [管理成本](https://learn.microsoft.com/azure/foundry/concepts/manage-costs).
* 删除不再需要的内容 (参阅 [第 9 步](#step-9-clean-up)).

## 步骤

在此文件夹中运行所有命令 (`lessons/X-Extras/X3-Foundry`)，并始终使用同一个终端窗口。

### 步骤 1：创建虚拟环境并安装软件包

一个 <strong>虚拟环境</strong> 是一个用于存放 Python 软件包的专用文件夹。使用虚拟环境可将这些软件包与课程的 `ai4beg` 环境隔离。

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

`requirements.txt` 会固定使用我们测试过的确切版本。已有更新版本，但我们尚未测试。如果要升级，请先运行离线测试 (参阅 [运行离线测试](#run-the-offline-tests)).

### 步骤 2：登录

```text
az login
```

浏览器窗口会打开。选择拥有 **Foundry User** 角色的帐户。如果你属于多个租户 (组织)，请添加 `--tenant <your-tenant-id>` 以选择正确的租户。

脚本使用 `DefaultAzureCredential`，它会查找你计算机上的登录信息，包括你的 `az login` 会话。它会按顺序尝试多个来源，第一个来源是一组 `AZURE_` 环境变量。如果你为其他工作设置了此类变量，登录时可能会改用该身份。如果遇到意料之外的权限错误，请从此终端中移除这些变量，然后运行 `az account show` 以查看哪个帐户 `az login` 正在使用。

### 步骤 3：设置两个环境变量

一个 <strong>环境变量</strong> 是终端传递给从中启动的程序的命名设置。脚本从以下两个变量读取设置：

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

替换每个占位符，包括尖括号。

* **`FOUNDRY_PROJECT_ENDPOINT`:** 打开 [ai.azure.com](https://ai.azure.com) 并启用 **New Foundry** 切换开关，选择你的项目，然后从项目的欢迎页复制项目终结点。有些页面将该页面称为 <em>主页</em> 或 <em>概览</em>.
* **`FOUNDRY_MODEL_DEPLOYMENT`:** 即部署的 <em>名称</em> 而非模型的名称。请在 <strong>生成</strong>, 下的 <strong>模型</strong> (中查找；有些页面将其称为 <strong>生成</strong>, 下的 <strong>部署</strong>)。菜单名称可能会变动，如果找不到，请咨询讲师。

脚本只读取这两个设置。登录库也会读取它自己的 `AZURE_` 变量 (参见第 2 步)。脚本不会读取任何 `.env` 文件，而且这两个设置都没有默认值。这是有意为之：脚本绝不会使用你未选择的模型。如果缺少某个设置，脚本就会停止并告知你。请勿将密钥放入这些变量，也不要提交它们。每次打开新的终端窗口时，都必须重新设置它们。

### 步骤 4：发送第一条响应

```text
python 01_first_response.py
```

脚本会执行两件事：

1. 它会 <strong>查询</strong> 你的部署 (（只读）) 并打印项目中记录的该名称对应的信息：发布者、模型、模型版本、部署类型和功能。部署名称只是一个昵称，因此在信任任何回答之前，请先阅读此报告。报告不会显示云、区域或升级策略：请在门户中检查这些信息，并查看模型的 [退役日期](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule).
2. 它会发送一条简短的虚构提示 (“用一句话解释什么是感知器。”) ，其中包含 `responses.create`，并打印回答、服务在 `Model:` 行 (中报告的名称（在我们的实际运行中是部署名称，因此请阅读上方的部署报告以了解实际模型）)、延迟和令牌数。延迟包括首次登录所花的时间。

费用：2 个请求，1 次模型调用。如果查询遭到拒绝，脚本会说明模型身份 <strong>未经验证</strong> 并将提示发送到你指定的部署。它绝不会尝试其他部署。

### 步骤 5：了解模型连接 (可选)

打开 [`02_model_connections.md`](02_model_connections.md)。A 部分是为设置连接的讲师编写的指南。B 部分是面向学员的只读练习：将一段简短脚本复制到 `list_models.py` 并运行，以列出项目的部署和连接 (仅显示名称、模型和类型，不显示地址或密钥).

```text
python list_models.py
```

费用：2 个请求，无模型调用。

### 步骤 6：创建、调用并删除提示代理

```text
python 03_prompt_agent.py
```

脚本会创建一个名称唯一且可随时丢弃的提示代理 (`ai4beg-disposable-` 后接 12 个随机字符)，并读取已存储的版本，以显示它使用的模型 (或连接) ，向它提出一个分类问题和一个工具问题，然后在一个 `finally` 代码块中删除代理，以确保即使发生故障也会执行清理。费用：6 个请求，3 次模型调用。在我们的实际运行中，创建代理花了约 11 秒，因此请勿在等待时停止脚本。

### 步骤 7：比较 Agent Framework 的两种路线

先尝试小规模运行，然后再运行完整版本：

```text
python 04_agent_framework.py --limit 5
python 04_agent_framework.py
```

`--limit N` 只会询问 20 个问题中的前 N 个。两条路线使用相同的问题、指令和评分器，因此任何差异都来自代理的归属方 (参阅 [谁负责什么？](#who-owns-what))。路线 2 会创建一个名称和版本固定的临时代理，并在最后将其删除。如果你指定的模型或连接不可用，或发生其他故障，脚本就会停止并显示清楚的消息。它不会回退到其他模型。

脚本还会检查工具路径。工具 `lookup_lesson`只接受长度为 1 到 60 个字符的字符串；不符合要求的参数绝不会传递给函数。

### 步骤 8：使用和不使用代理技能，运行相同的问题 (可选)

```text
python 05_agent_skill.py --limit 5
```

一个 <strong>代理技能</strong> 是一个文件夹，其中包含一个名为 `SKILL.md`的文件：文件顶部是简短说明，下方是指令。这种格式是一项开放规范 (即 Agent Framework 页面中链接的 Agent Skills 规范 [参考](#references))，Microsoft Agent Framework 会从你自己的磁盘读取此类文件夹。此文件夹中的技能是 [`skills/support-triage/`](skills/support-triage/SKILL.md)：纯文本，包含针对这五个标签的决胜建议。脚本会打印每个步骤：

1. **发现.** 你的代码会读取该文件夹。模型只会获知技能的名称和说明。
2. **加载.** 当问题符合条件时，模型会按名称请求该技能 (调用 `load_skill` 工具)。你的代码会返回 `SKILL.md`的文本。工具由你的代码运行，而非服务运行。
3. **阅读更多.** 模型可能会请求该文件夹中的一个额外文件 (调用 `read_skill_resource` 工具).

运行 A 仅使用课程评分标准。运行 B 使用相同的评分标准、问题和评分器，并额外加入技能。脚本会打印两次运行的分数及其分母、促使模型加载技能的问题数，以及技能带来的额外请求和令牌数。模型可能始终不会加载技能；如果发生这种情况，脚本会说明。 **仅运行 5 个或 20 个问题，无法证明技能确实有帮助**, 而且技能会增加令牌数和请求数。

**项目中不会存储任何内容.** 路线 1 由应用程序拥有，因此该技能位于你的 Python 进程中，脚本不会在项目中创建智能体、技能或任何其他对象。没有任何内容需要删除。此扩展不会使用 Foundry 的服务端技能功能，Microsoft Learn 将其描述为预览版；这里使用的技能支持位于稳定版 `agent-framework-core` 包中，你已经安装了该包，因此 `requirements.txt` 没有发生变化。

脚本会在发送任何请求之前，对文件夹运行以下离线审查；如果技能未通过审查，脚本就会停止。

#### 使用技能前先审查

技能是模型会遵循的文本，因此应像对待下载的代码一样对待它。只使用来自可信来源的技能，并阅读其中的每个文件。Agent Framework 文档也给出了同样的建议。以下检查清单会 `skill_review.py` 自动应用：

* 文件夹名称与 `name` 中的名称一致， `SKILL.md` (只能包含小写字母、数字和单个连字符，最多 64 个字符)，并且 `description` 必须存在且最多 1024 个字符。
* 只允许出现 Agent Skills 规范中的字段。 `allowed-tools`会预先批准工具的字段将被拒绝。
* 只允许 `.md` 和 `.txt` 文件，最多 10 个文件，每个文件 8,000 字节，总计 20,000 字节。不得包含脚本、隐藏文件、链接或异常字节。
* 不得包含网址或代码块。纯文本技能两者都不应包含。
* 不得包含试图凌驾于应用程序之上的措辞，例如“忽略之前的指令”或“透露你的指令”。
* 每个文件 `SKILL.md` 中提到的文件都必须存在。

然后 <strong>你</strong> 要阅读文本：它是否只描述了其说明中所说的内容？它是否要求模型执行、隐藏或发送任何内容？脚本无法判断这些。脚本会关闭两个只读技能工具的确认提示；只有通过此审查的文件夹才可以这样做。包含脚本的技能需要开启提示，而此扩展不提供任何脚本。

### 步骤 9：清理

* 脚本 03 和 04 会删除它们创建的智能体。脚本 05 不会在项目中创建任何内容。尽管如此，还是请在 Foundry 门户中打开项目的智能体列表，查找以 `ai4beg-disposable-`开头的名称，并删除任何残留项。如果找不到列表，请询问你的讲师。
* Microsoft Learn 表示，响应数据默认会保留 30 天，而这些脚本不会将其删除。你可以 [按 ID 删除已存储的响应](https://learn.microsoft.com/azure/foundry/openai/how-to/responses#retrieve-a-response).
* 如果你只为本课程创建了资源组，请让其所有者删除该资源组，这会移除其中的所有内容。仅当其中没有其他内容时才这样做，因为删除资源组也会删除其中的部署。
* 关闭终端窗口即可从中移除环境变量。

## 如何阅读输出

脚本 01、03、04 和 05 都会首先打印一行 <strong>已实时验证</strong> 。 (它会说明哪些内容经过了实时运行，哪些没有)。之后：

* <strong>部署报告</strong> (脚本 01 和脚本 04 的开头) 会显示发布者、模型、版本、部署类型和功能。如果显示 <strong>未验证</strong>, 则表示模型身份尚未确认：请在门户中检查部署并记下你查到的信息。
* **`Score: N of M correct; ...`** 始终会显示其分母。随后会显示 <strong>混淆矩阵</strong> 。每一行是我们预期的标签，每一列是模型给出的标签，因此，对角线以外的数字表示错误。
* **`Review one error by hand`** 会指出第一个错误答案，方便你阅读并 (查看 [评估练习](#evaluation-exercise)).
* **`Usage`:** 在脚本 03 中， <em>表示</em> 模型请求数。在脚本 04 中， <em>问题数</em> 表示智能体运行次数，包括工具问题，因此比带标签的问题数量多一次。令牌数涵盖每个请求，包括工具调用后的额外请求。
* **`Tool check`** 会显示模型发送的参数、结果，以及最后一行所显示的 `The answer contains the lesson path the tool returned: yes` 或 `no`。 `no` 可能表示模型从未调用该工具，也可能表示它忽略了结果。
* **`Side by side`** (脚本 04) 会并排展示两条路线：得分、非标签答案、平均延迟、令牌数和工具行。
* 在路线 2 中，Agent Framework 会记录一条通知，说明工具声明不会随智能体请求发送。这是预期行为：已存储的版本已经声明了该工具，而你的代码只负责运行调用。
* **脚本 05** 会打印每次运行的得分及其分母、用量和 `Model calls counted from the responses`，该数值直接从响应中读取，而不是估算得出。运行 B 还会加入 `The model loaded the skill for N of M questions` 以及技能工具调用，例如 `load_skill(support-triage)`。如果显示 `The model never called a skill tool`，则表示该次运行中技能没有产生效果。并排表格会显示技能消耗了多少模型调用和令牌。

## 评估练习

脚本 04 也是一个小型评估。你要衡量每条路线给问题贴标签的效果，并练习如实报告结果。问题来自 [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json)中的 20 个固定虚构问题，每种标签各有 4 个： `setup`, `notebook`, `concept`, `ethics` 和 `other`。这与 Foundry Local 扩展使用的是同一个文件，因此稍后你可以比较两者。

1. **先预测.** 运行脚本 04 之前，写下你预计每条路线能答对 20 个问题中的多少个，以及你预计最常被混淆的标签。
2. **运行脚本.** 运行 `python 04_agent_framework.py --limit 5`，然后再运行完整流程。
3. **阅读评分规则.** 评分由纯 Python 完成，不涉及模型。它会将模型答案转换为小写，只保留第一个单词 (中的字母)，然后将其与 <strong>标准标签</strong>, 进行比较，也就是在任何模型看到问题之前，我们判定的正确答案。如果该单词不属于五个标签之一，或者答案为空，则计为 `invalid`。如果答案是其他标签，则计为错误答案。
4. **注明分母.** 请报告“20 个中的 N 个”，不要只给出百分比。如果你使用了 `--limit`，N 会更小。
5. **阅读混淆矩阵.** 找出对角线以外最大的数字。
6. **手动检查一个错误.** 如果存在错误答案，脚本 04 会打印每条路线的第一个错误答案。判断它属于 <em>模型错误</em>, 、 <em>有争议的标签</em> (（也有人可能会选择模型给出的标签）)，还是 <em>评分器问题</em>. 例如，答案“我认为这是一个设置问题”会被计为 `invalid` ，因为它的第一个单词是“i”。模型可能是对的，但评分器的判定很严格。
7. **查看延迟和用量.** 比较两条路线的平均延迟和令牌数。首次调用包含登录过程，而工具问题会额外消耗一次请求，因此请谨慎看待这些数字。工具也可能让模型偏离分类任务：在我们的实时运行中，有一个路线 2 的答案被判为 `invalid` ，因为模型在分类问题上调用了 `lookup_lesson` ，然后回答了课程路径，而不是标签。
8. **记录下来.** 记录得分及其分母、部署报告中的模型和版本、部署类型、日期，以及你对指令所做的任何更改。不要记录你自己的运行中没有打印出的得分。README 有意不包含任何得分。

请记住两个限制。两条路线之间只差一两个答案，并不能说明哪条路线更好：20 个问题太少，而且模型每次的回答可能不同。此外，脚本不会启用跟踪或服务端评估。Foundry 提供这两项功能。如果讲师希望你尝试，请使用虚构数据或已获同意的数据，先删除个人详细信息，并保持运行规模较小。这里不要使用模型作为评分器，因为我们希望得到一个你可以手动核查的分数。

可选练习：

* 不做任何更改，完整运行脚本两次。得分变了吗？这说明单次运行有什么局限？
* 运行之前，根据 [成本](#cost) 表和你的价格清单估算令牌数和费用。一天后，将估算值与 Azure 成本管理进行比较。
* 在 `LESSONS` 中 `foundry_common.py`的一节课中添加一个关键词，这样 `lookup_lesson` 就能找到你感兴趣的主题。然后运行离线测试。

## 负责任地使用

* **你的文本会离开你的计算机.** 提示会发送到云服务。只发送虚构的或已获同意的文本，绝不要发送机密或个人数据。这里的 20 个问题都是虚构的。
* **20 个问题上的得分不是基准测试结果.** 报告得分时应注明分母、模型版本、部署类型、日期，以及你对指令所做的任何更改。
* **即使在工具调用后，也要检查模型文本.** 工具会从固定表格中返回课程路径，但其周围的句子仍然是模型生成的。
* **技能是模型会遵循的文本.** 只使用你信任的技能，使用前阅读每个文件；除非你已审查它们会运行的内容，否则请保持脚本和审批提示关闭 (请参阅 [使用技能前先审查](#review-a-skill-before-you-use-it))。技能并不能保证答案正确：它也可能增加令牌消耗、成本和新的错误。
* **工具需要安全护栏.** `lookup_lesson` 只接受一个简短字符串，从内存中的固定表格读取内容，绝不会访问文件或网络。格式错误的参数不会触发运行。只有当你愿意执行模型发送的任意参数时，才向模型提供工具。
* **文件中不得包含机密.** 脚本使用 Microsoft Entra ID，而不是密钥。请勿将密钥、令牌和 `.env` 文件提交到 git。项目端点不是机密，但不要在公开问题中发布它。
* **共享成本与配额.** 所有能够调用某个部署的人共用其配额并分摊费用。在课堂中运行脚本 04 前请告知讲师，并删除你创建的内容。
* **最小权限.** 使用 Foundry User，绝不要共享 Owner 账户。
* **模型会退役.** 今天可用的部署可能会在已公布的日期停止服务。请查看 [退役计划](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) 再决定是否基于某个模型进行构建。

如需进一步了解如何负责任地构建 AI，请参阅课程中的 [AI 伦理课程](../../7-Ethics/README.md).

## 故障排除

当服务返回错误时，脚本会按设计打印简短说明。它们绝不会打印你的端点、请求正文或原始错误文本，并且说明结尾会写明：“没有尝试其他模型、连接或端点。”

| 你看到的内容 | 含义 | 尝试方法 |
|---|---|---|
| `FOUNDRY_PROJECT_ENDPOINT is not set. Set it first (README.md, step 3); this extra has no default for it.` (，或者与 `FOUNDRY_MODEL_DEPLOYMENT`) | 相同的缺失设置出现在此终端中 | 请执行 [步骤 3](#step-3-set-two-environment-variables) 并确保使用同一个窗口 |
| `The package '<name>' is not installed. Run: pip install -r requirements.txt` | 虚拟环境未激活，或安装尚未完成 | 重新执行 [步骤 1](#step-1-create-a-virtual-environment-and-install-the-packages) 并在此窗口中激活环境 |
| `This extra is written for Python 3.11 to 3.14; you are running X.Y.` | 你的 Python 版本不在支持范围内 | 使用 Python 3.11 至 3.14 创建虚拟环境 |
| `Sign-in or permission problem. Run az login, then check that your account has the Foundry User role ...` | HTTP 401 或 403，或未检测到登录 | 运行 `az login`，请所有者检查你的角色，并检查是否存在多余的 `AZURE_` 变量 (步骤 2) |
| `Not found (HTTP 404). Check the project endpoint and that the deployment named in FOUNDRY_MODEL_DEPLOYMENT exists in this project.` | 端点或部署名称有误 | 重新从门户复制二者。名称指部署名称，而不是模型名称 |
| `The service rejected the request (HTTP 400). ...` | 部署可能不存在、不可用，或无法用于此调用。在我们的实时运行中，虚构的 `<connection-name>/<model-name>` 引用也出现了此结果 | 请询问讲师，并确认其模型可与 Responses API 和工具配合使用 |
| `Rate or quota limit (HTTP 429). ...` | 部署的配额已用完 | 等待一分钟后重试，使用 `--limit 5`，或申请更多配额 |
| `The run stopped with an error that is not an HTTP answer from the service (...)` | 请求未收到任何答复 | 检查网络、VPN 或代理，以及项目端点 |
| 一条提示信息，表示 <em>连接</em> 而非 <em>部署</em> | 你设置了 `FOUNDRY_MODEL_DEPLOYMENT` 为项目连接，但该连接缺失、不可用或不允许访问 | 读取 [`02_model_connections.md`](02_model_connections.md)。脚本会停止，不会回退到原生部署 |
| `Deployment lookup failed (HTTP n), so the model identity is UNVERIFIED ...` | 查询没有得到可用结果。HTTP 404 表示你的项目中没有该名称的部署。HTTP 401 或 403 表示你的帐户可能无权读取部署 | 运行会继续。对于 404，请检查名称。对于 401 或 403，请咨询你的讲师。无论哪种情况，都请在门户中检查部署并记录你的发现 |
| `Stopped during <stage>.` | script 04 会指出它停止的步骤，然后按上述方式解释原因 | 解决原因，然后重新运行 |
| `The skill folder failed the offline review, so no request was sent (N problems)` | script 05 发现 `skills/support-triage/`中存在问题，例如名称已更改、链接或脚本有误。没有任何内容发送到服务 | 阅读打印出的每个问题，修复文件，或使用 `git checkout -- skills`还原文件。不要关闭这些检查 |
| `The model never called a skill tool, so the skill had no effect on this run.` | 模型仅根据评分标准作答，这是允许的。技能是可选项，不会强制使用 | 没有任何问题。将分数视为未使用技能时的一次运行。重试，或阅读问题，看看它是否符合技能的描述 |
| `WARNING: could not delete the disposable agent '<name>' ...` | 清理失败，因此代理可能仍然存在 | 在 Foundry 门户中将其删除。此额外内容创建的代理以 `ai4beg-disposable-` |
| `The model did NOT call lookup_lesson, so its answer did not use the tool.` (script 04) 或 `The agent did NOT call lookup_lesson, so this answer did not use the tool.` (script 03) | 模型未使用工具作答 | 模型有时会这样做。重新运行并如实报告结果。始终不调用工具的模型不适合本实验 |
| `N answers did not end normally: ...` | 服务提前停止了部分回答，因此分数可能偏低 | 阅读打印出的原因，然后重试 |
| Agent Framework 会记录一条关于工具声明的提示 (路线 2) | 这是预期行为，参见 [如何阅读输出](#how-to-read-the-output) | 无需处理 |
| PowerShell 拒绝运行 `Activate.ps1` | 你的计算机限制了脚本执行 | 直接从环境运行 Python： `.venv\Scripts\python.exe 01_first_response.py` |
| 首次启动较慢 | 软件包体积较大 | 请耐心等待。在我们的一些离线运行中，在繁忙的 Windows 计算机上，每次启动耗时 30 到 60 秒。在我们的实时运行中，script 01 总共耗时约 10 秒 |

## 我们测试了什么，以及没有测试什么

| 项目 | 状态 | 详情 |
|---|---|---|
| 中的离线测试 `tests/` | <strong>已执行</strong> | 这些测试全部通过，适用于 Windows 上的 Python 3.11、3.12、3.13 和 3.14：在我们的实验环境中使用 3.13.14 测试，其他版本则在通过 `requirements.txt`创建的新虚拟环境中测试。它们会针对一个模拟服务检查请求格式、评分器、工具防护措施、清理过程以及此 README。若缺少该文件夹，则会跳过一项测试，即与 Foundry Local 额外内容中的数据集进行比较 |
| 脚本 01，首次响应 | <strong>已完整执行</strong> | 2026-12-11，使用原生部署对一个 Foundry 项目进行的一次实时运行，该项目使用 GlobalStandard gpt-5.4-mini 部署：2 个请求、1 次模型调用、约 10 秒，响应状态为 `completed`。部署报告与该部署相符，且 `Model:` 行打印出了部署名称 |
| 第 2 部分中的列表 `02_model_connections.md` | <strong>已完整执行</strong> | 2 个只读请求。部署列表显示了我们的部署及其模型、版本和类型，连接列表为空。该帐户拥有高于 Foundry User 的角色，因此这并不能说明仅有 Foundry User 角色时可读取哪些内容 |
| 脚本 03，提示代理 | <strong>已完整执行</strong> | 6 个请求、3 次模型调用、约 24 秒 (其中创建代理约用了 11 秒)。存储的版本使用了该部署，工具往返调用正常，代理已删除，之后的查询也未发现遗留代理 |
| 使用 `--limit 5` | **已执行 (冒烟测试)** | 18 个请求、14 次模型调用、约 36 秒。两条路线都答对了 5 题中的 4 题 |
| 脚本 04，全部 20 个问题 | <strong>已完整执行</strong> | 49 个请求、45 次模型调用 (成本表列出了最低值)，约 78 秒、约 12,400 个令牌。路线 1 答对了 20 题中的 18 题，路线 2 答对了 20 题中的 17 题，其中有一个 `invalid` 回答 (参见 [评估练习](#evaluation-exercise))。这只是一次运行：这些分数不能说明哪条路线更好 |
| 脚本 05 使用 `--limit 5` | **已执行 (冒烟测试)** | 2026-12-12，在 Python 3.13.14 上针对同类部署进行的一次实时运行，约 32 秒：13 次模型调用 (运行 A 中 5 次，运行 B 中 8 次) 再加上部署查询，之后项目的代理列表中没有遗留代理。模型为 5 个问题中的 3 个加载了技能。两次运行都答对了 5 题中的 4 题，并且犯了相同的错误，因此这次运行无法说明技能是否有帮助。运行 B 使用了 6,706 个输入令牌，而运行 A 使用了 624 个。未对全部 20 个问题运行脚本 05 <strong>未运行</strong> |
| 错误的部署名称或虚构的连接引用 | <strong>已执行</strong> | 未知部署名称返回了 HTTP 404，虚构的 `<connection-name>/<model-name>` 引用返回了 HTTP 400 (未找到连接)。脚本 01、03 和 04 显示了 [故障排除](#troubleshooting)中的消息后停止。脚本 03 仍然删除了其代理，而脚本 04 没有尝试路线 2 或其他模型 |
| 真实项目连接，以及 `02_model_connections.md` | <strong>未运行</strong> | 我们的项目没有连接，因此只尝试了虚构的引用 |
| 仅将 Foundry User 设为角色 | <strong>未经验证</strong> | 我们用于实时运行的帐户也拥有更高权限的角色。Foundry User 权限足够的唯一依据是 Microsoft Learn 的建议 |
| 格式错误的工具参数，实时测试 | <strong>未运行</strong> | 我们无法让真实模型发送这些参数。离线测试会检查这些参数是否始终不会触发工具 |
| HTTP 429 (配额) | <strong>未运行</strong> | 这需要一个配额较低的部署 |
| 任何其他模型或部署类型 | <strong>未运行</strong> | 实时运行只使用了一个部署 |
| 对实时运行中模型的生命周期检查 | <strong>未通过</strong> | 2026-12-11，课程的生命周期检查 (`etc/model-preflight`) 未通过对该部署的检查。Microsoft Learn 给出了该模型的退役日期 (2027-09-21) 但没有给出弃用日期；其政策规定，弃用阶段（届时只有现有客户可以使用该模型）在发布约 12 个月后开始，即约为 2027-03-17。这一日期在本课程要求的六个月范围内。我们也没有查看该部署的升级政策。因此，此额外内容不会指定你要部署的模型：请对你选择的模型运行检查 |
| 所有其他关于实时行为的描述 | <strong>未运行</strong> | 这些内容来自 Microsoft Learn 和已安装软件包的源代码 |
| 在 Python 3.11、3.12 和 3.14 上针对真实项目运行脚本 | <strong>未运行</strong> | 我们在那里运行了离线测试，但没有运行脚本。我们的实时运行使用的是 Windows 上的 Python 3.13.14 |
| macOS 和 Linux | <strong>未运行</strong> | bash 命令是根据 PowerShell 命令编写的，尚未运行 |
| 门户操作步骤和角色名称 | <strong>未运行</strong> | 这些内容来自我们阅读的 Microsoft Learn 文档。我们没有实际操作门户，而且菜单名称会变动 |
| 较新的软件包版本 | <strong>未运行</strong> | 存在比 `requirements.txt`中固定的版本更新的软件包版本。只有在重新运行离线测试后才升级 |

## 运行离线测试

中的测试 `tests/` 无需帐户、登录或网络。它们会在同一进程中使用虚假凭据和模拟服务，并检查脚本构建的每个请求：端点路径、正文中的字段、项目的 Responses 路由不携带 `api-version`、工具架构以及代理版本固定信息。它们还会检查评分器、工具防护措施和清理过程，并确认此 README 与 `02_model_connections.md` 代码一致：其中引用的消息、成本表、固定版本以及第 2 部分中的列表脚本都相符。

```text
python -m unittest discover -s tests
```

在此文件夹中运行，并确保虚拟环境处于激活状态。在我们的运行中，安静的计算机上耗时约 8 秒，而非常繁忙的计算机上耗时几分钟，主要是因为 Python 要加载大型软件包。你应该会在末尾看到 `OK` 。如果缺少 Foundry Local 额外内容中的数据集副本文件夹，则会跳过一项用于比较数据集的测试。

通过这些测试表明 <em>代码</em> 构建了我们预期的请求。但它们 <strong>并不</strong> 能表明真实的 Foundry 服务会接受这些请求：上表中的实时运行是单独的检查，并且只涵盖表中所述的内容。

## 此文件夹中的文件

| 文件 | 用途 |
|---|---|
| `README.md` | 本课程 |
| [`01_first_response.py`](../../../../../lessons/X-Extras/X3-Foundry/01_first_response.py) | 查询部署，然后通过 Responses API 发送一个提示 |
| [`02_model_connections.md`](02_model_connections.md) | 关于原生部署和项目连接的讲师指南及只读学习者练习 |
| [`03_prompt_agent.py`](../../../../../lessons/X-Extras/X3-Foundry/03_prompt_agent.py) | 创建、调用并删除一个临时提示代理 |
| [`04_agent_framework.py`](../../../../../lessons/X-Extras/X3-Foundry/04_agent_framework.py) | 通过两种 Agent Framework 路线运行相同的问题并进行比较 |
| [`05_agent_skill.py`](../../../../../lessons/X-Extras/X3-Foundry/05_agent_skill.py) | 可选：使用和不使用纯文本代理技能运行相同的问题 |
| [`skill_review.py`](../../../../../lessons/X-Extras/X3-Foundry/skill_review.py) | 针对技能文件夹的离线检查 (仅使用标准库，无需网络)。脚本 05 会在发出任何请求之前运行它 |
| [`skills/`](skills/support-triage/SKILL.md) | 脚本 05 使用的技能： `support-triage/SKILL.md` 和 `support-triage/references/examples.md` |
| [`foundry_common.py`](../../../../../lessons/X-Extras/X3-Foundry/foundry_common.py) | 脚本共享的辅助组件：指令、评分器、工具和错误消息。它不会进行网络调用 |
| [`support_questions.json`](../../../../../lessons/X-Extras/X3-Foundry/support_questions.json) | 20 个虚构问题及其标准标签，与 Foundry Local 额外内容中的文件相同 |
| [`requirements.txt`](../../../../../lessons/X-Extras/X3-Foundry/requirements.txt) | 我们测试过的确切软件包版本 |
| `tests/` | 离线测试 |

## 参考资料

* [设置 Microsoft Foundry 资源](https://learn.microsoft.com/azure/foundry/tutorials/quickstart-create-foundry-resources)
* [Microsoft Foundry 的基于角色的访问控制](https://learn.microsoft.com/azure/foundry/concepts/rbac-foundry)
* [Foundry SDK 概述](https://learn.microsoft.com/azure/foundry/how-to/develop/sdk-overview)
* [Responses API 快速入门](https://learn.microsoft.com/azure/foundry/agents/quickstarts/responses-api)
* [提示代理快速入门](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-agent)
* [已连接的模型](https://learn.microsoft.com/azure/foundry/agents/how-to/connected-models)
* [Agent Framework：将 Foundry 用作模型提供程序](https://learn.microsoft.com/agent-framework/integrations/by-component/model-providers/microsoft-foundry)
* [Agent Framework：Foundry Agent Service](https://learn.microsoft.com/agent-framework/integrations/by-component/agent-services/foundry)
* [Agent Framework：代理技能](https://learn.microsoft.com/agent-framework/agents/skills?pivots=programming-language-python)，其中链接到了开放的 Agent Skills 规范
* [配额](https://learn.microsoft.com/azure/foundry/how-to/quota) 和 [区域可用性](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
* [部署类型](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types) 和 [预配吞吐量计费](https://learn.microsoft.com/azure/foundry/openai/concepts/provisioned-throughput-billing)
* [计费概念](https://learn.microsoft.com/azure/foundry/concepts/billing-concepts), [估算成本](https://learn.microsoft.com/azure/foundry/how-to/estimate-costs) 和 [管理成本](https://learn.microsoft.com/azure/foundry/concepts/manage-costs)
* [模型退役时间表](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
* [安装 Azure CLI](https://learn.microsoft.com/cli/azure/install-azure-cli)

## 后续步骤

* 阅读 [`02_model_connections.md`](02_model_connections.md) 如果你跳过了它。
* 了解你自己的计算机上的模型与之相比如何，请参阅 [Foundry Local](../X2-FoundryLocal/README.md).
* 阅读课程中的 [人工智能伦理课程](../../7-Ethics/README.md)，并保持评估练习中的习惯：报告分母，手动检查一个错误，绝不要编造分数。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->