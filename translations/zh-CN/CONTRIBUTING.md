# 为初学者 AI 课程做贡献

感谢您帮助新学习者。您可以改进课程、修复笔记本、修复链接或让说明更清晰。本指南将介绍如何提出更改，以及审阅者关注哪些方面。AI 编码代理也应遵循 [AGENTS.md](./AGENTS.md).

## 开始之前

**贡献者许可协议 (CLA).** 大多数贡献都需要签署 CLA，声明您有权授予我们使用您贡献的权利，并且确实授予我们这些权利。详情请访问 <https://cla.opensource.microsoft.com>。当您创建拉取请求时，机器人会检查您是否需要签署，并告知您该怎么做。对于所有使用 Microsoft CLA 的存储库，您只需签署一次。

**行为准则.** 本项目遵循 [Microsoft 开源行为准则](./CODE_OF_CONDUCT.md)。如有疑问或顾虑，请发送至 [opencode@microsoft.com](mailto:opencode@microsoft.com).

**问题与帮助.** 请参阅 [SUPPORT.md](./SUPPORT.md)。请按照 [SECURITY.md](./SECURITY.md) 中的说明，私下报告安全漏洞。请勿为此创建公开问题。

## 翻译由自动生成

> **请勿编辑已翻译的文件.** 所有翻译均由 [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator) 根据英文源文件自动完成。不接受对翻译内容的手动修改，翻译器会覆盖这些修改。

- 请勿在 `translations/`, `translated_images/` 或任何其他名为 `translations`.
- 的文件夹中添加、编辑、重命名或删除任何内容。要修复所有语言中都会出现的错误，请修改此存储库中的英文文件。翻译会自动更新。
- 要报告某种语言中的问题，例如措辞错误、格式损坏或文本未翻译，或申请新增语言，请在 [Azure/co-op-translator](https://github.com/Azure/co-op-translator/issues/new/choose).
- 中提交问题。修改已翻译文件的拉取请求将被关闭，并附上指向本节的说明。

更多详情请参阅 [etc/TRANSLATIONS.md](./etc/TRANSLATIONS.md).

## 可以贡献什么

欢迎进行以下贡献：

- 修正拼写和语法错误，以及失效或已变更的链接。
- 修复因库发生变化、模型停止使用或数据集迁移而无法运行的代码。
- 更清晰地解释概念，或添加替代文本、描述性链接文本和说明文字。
- 从 [etc/CONTRIBUTING.md](./etc/CONTRIBUTING.md).

中的“正在寻找贡献者”列表中选择一个主题。在开始编写新课程或项目、添加新依赖项或工具、修改网站、构建流程或 CI，或重写跨多个课程的内容之前，请先提交问题并等待维护者回复。

## 准则

### 保持改动精简并说明原因

每个拉取请求只进行一项逻辑上的更改。说明更改内容及原因 (（例如“链接返回 404”“笔记本在当前版本的 Keras 上运行失败”）)。审阅者会先阅读说明。请链接相关问题。

### 确保代码可以运行

在全新的环境中，从头到尾运行您修改的每个笔记本或脚本，并在拉取请求中说明运行了什么。使用 Python 3.11 或 3.12 (参见 [troubleshoot.md](./troubleshoot.md))。为每项检查标注 `EXECUTED-FULL`, `EXECUTED-SMOKE`, `STATIC-ONLY` 或 `NOT RUN`，注明命令和环境，不要把冒烟测试说成完整运行。 [AGENTS.md](./AGENTS.md) 定义了这些标注，且 [etc/notebook-tests](./etc/notebook-tests/README.md) 可以运行笔记本并保存证据。

### 使用当前受支持的模型

示例、练习或实验要求学习者使用的任何模型，都不得已弃用、退役、过时或处于预览阶段。理想情况下，其已公布的可用期限至少还剩六个月。

如果发现已弃用的模型，请将其替换。然后重新运行并修复所有使用该模型的代码示例和练习，并更新提及该模型的文本、输出、屏幕截图和测验问题。运行 [model preflight](./etc/model-preflight/README.md) 并将其记录粘贴到拉取请求中。对于历史内容中的提及，例如“GPT-3 于 2020 年问世”，保留原名称。完整规则见 [AGENTS.md](./AGENTS.md#models-must-be-current-and-supported).

### 固定并同步依赖项

将软件包版本固定为公共软件包注册表中的精确版本 (PyPI 和 npm)。确保 `requirements.txt` 和 `.devcontainer/requirements.txt` 保持一致。Binder 有自己的 `binder/requirements.txt`。在拉取请求中说明任何新增依赖项，切勿提交凭据或私有软件包源 URL。

### 测验

编辑英文测验源文件， `etc/quiz-src/questions-en.txt`。请勿编辑 `etc/quiz-app/src/assets/translations/`中的生成式 JSON。请在拉取请求中说明测验源文件已更改，以便维护者重新生成 JSON。修改测验应用之前，请运行 `npm run lint` 在 `etc/quiz-app`.

### 链接、图像和无障碍性

在存储库内使用相对链接和描述性链接文本。检查您添加或保留的每个链接是否仍然有效。为每张图像添加说明其内容的替代文本。

### 不得包含机密信息或个人数据

请勿提交密钥、令牌、终结点、个人数据或私有软件包源 URL，并检查笔记本输出中也不包含这些内容。

## 拉取请求检查清单

此 [拉取请求模板](./.github/PULL_REQUEST_TEMPLATE.md) 包含相同的清单。

- [ ] 只进行一项逻辑上的更改，并在说明中解释原因。
- [ ] 仅修改英文文件。不更改 `translations/`, `translated_images/` 或任何其他名为 `translations`.
- [ ] 我运行了所有修改过的笔记本或脚本，并说明了运行了什么以及未运行什么。
- [ ] 修改后的示例中使用的所有模型都是当前有效的。如有替换模型，我重新运行了所有使用它的内容，并附上了预检记录。
- [ ] 链接有效，图像均有替代文本。
- [ ] 依赖项已固定，两个 requirements 文件内容一致。
- [ ] 不包含机密信息、终结点或个人数据。
- [ ] 如果学习者会注意到这项更改，我已在 [changelog.md](./changelog.md) 中添加了一行记录。

## 编辑范围和第三方产品

本课程教授的是理念，而不是产品。只有在工具、库、模型或服务有助于学习者理解概念或完成练习时，课程才会提及它，并链接到官方文档。如果某个产品、服务、课程、新闻简报或个人项目并非课程所需，那么推广它的拉取请求不在范围之内，除非维护者事先在问题中同意。请勿添加联盟链接或跟踪链接。

## 审阅和自动化检查

维护者会审阅每个拉取请求。自动化检查包括 CodeQL、对笔记本进行安全扫描，以及对测验应用进行安全和浏览器测试。Dependabot 会提出依赖项更新。对 `.github/`以及对 `AGENTS.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md` 和 `CODE_OF_CONDUCT.md`的更改始终需要维护者审阅。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->