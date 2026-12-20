# 测验

这些测验是 https://aka.ms/ai-beginners

## 添加翻译后的测验集

在以下文件夹中创建结构相同的测验，以添加测验翻译： `assets/translations` 文件夹。规范测验位于 `assets/translations/en`中。这些测验按课程分成若干组。请确保编号与相应的测验部分一致。本课程共有 48 个测验：24 节课中的每一节课都分别有一个课前测验和一个课后测验。

编辑翻译后，请按照以下约定编辑翻译文件夹中的 index.js 文件，以导入所有文件： `en`.

编辑 `index.js` 文件 `assets/translations` 中的文件，以导入新翻译的文件。

然后，编辑此应用中 `App.vue` 的下拉菜单，以添加你的语言。请确保本地化缩写与该语言的文件夹名称一致。

最后，如果翻译后的课程中存在测验链接，请编辑所有这些链接，将此本地化设置作为查询参数添加进去： `?loc=fr` 例如。

## 项目设置

使用 Node.js 24 LTS。此应用使用 Vue 3 和 Vite。测验文本保留在
现有的翻译文件中；选择这些文件无需使用 Vue I18n。

```
npm ci
```

### 编译并热重载以进行开发

```
npm run serve
```

### 编译并压缩以用于生产环境

```
npm run build
```

### 检查代码

```
npm run lint
```

要应用可用的修复，请运行 `npm run lint -- --fix`.

### 测试生产环境应用

```
npx playwright install chromium
npm run build
npm test
```

浏览器测试涵盖测验导航、评分、语言选择以及
不受支持的语言参数。运行 `npm audit --audit-level=low` 以检查
运行时和开发依赖项是否存在已知漏洞。

### 自定义配置

请参阅 [Vite 配置参考](https://vite.dev/config/).

致谢：感谢此测验应用的原始版本： https://github.com/arpan45/simple-quiz-vue

## 部署到 Azure

以下是帮助你快速入门的分步指南：

1. Fork GitHub 仓库
确保你的静态 Web 应用代码位于 GitHub 仓库中。Fork 此仓库。

2. 创建 Azure 静态 Web 应用
- 创建并获取 [Azure 账户](http://azure.microsoft.com)
- 前往 [Azure 门户](https://portal.azure.com) 
- 点击“创建资源”，然后搜索“静态 Web 应用”。
- 点击“创建”。

3. 配置静态 Web 应用
- 基础信息：订阅：选择你的 Azure 订阅。
- 资源组：创建新的资源组或使用现有资源组。
- 名称：为你的静态 Web 应用指定名称。
- 区域：选择距离用户最近的区域。

- #### 部署详细信息：
- 源：选择“GitHub”。
- GitHub 账户：授权 Azure 访问你的 GitHub 账户。
- 组织：选择你的 GitHub 组织。
- 仓库：选择包含静态 Web 应用的仓库。
- 分支：选择要用于部署的分支。

- #### 生成详细信息：
- 生成预设：选择应用所使用的框架 (例如 React、Angular、Vue 等。).
- 应用位置：指定包含应用代码的文件夹 (例如， / 如果它位于根目录).
- API 位置：如果你有 API，请指定其位置 (可选).
- 输出位置：指定生成构建输出的文件夹 (例如 build 或 dist).

4. 检查并创建
检查你的设置，然后点击“创建”。Azure 将设置所需资源，并在你的仓库中创建 GitHub Actions 工作流。

5. GitHub Actions 工作流
Azure 会自动在你的仓库中创建 GitHub Actions 工作流文件 (.github/workflows/azure-static-web-apps-<name>.yml)。此工作流将处理构建和部署过程。

6. 监控部署
前往 GitHub 仓库中的“Actions”选项卡。
你应该会看到一个正在运行的工作流。此工作流将构建静态 Web 应用并将其部署到 Azure。
工作流完成后，你的应用就会在提供的 Azure URL 上线。

### 工作流文件示例

以下是 GitHub Actions 工作流文件的示例：
name: Azure Static Web Apps CI/CD
```
on:
  push:
    branches:
      - main
  pull_request:
    types: [opened, synchronize, reopened, closed]
    branches:
      - main

jobs:
  build_and_deploy_job:
    runs-on: ubuntu-latest
    name: Build and Deploy Job
    steps:
      - uses: actions/checkout@v2
      - name: Build And Deploy
        id: builddeploy
        uses: Azure/static-web-apps-deploy@v1
        with:
          azure_static_web_apps_api_token: ${{ secrets.AZURE_STATIC_WEB_APPS_API_TOKEN }}
          repo_token: ${{ secrets.GITHUB_TOKEN }}
          action: "upload"
          app_location: "etc/quiz-app # App source code path"
          api_location: ""API source code path optional
          output_location: "dist" #Built app content directory - optional
```

### 其他资源
- [Azure Static Web Apps 文档](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions 文档](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->