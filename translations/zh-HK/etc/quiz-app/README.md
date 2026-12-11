# 測驗

這些測驗是 AI 課程的課前及課後測驗，課程位於 https://aka.ms/ai-beginners

## 新增已翻譯的測驗集

在相應的 `assets/translations` 資料夾中建立結構相同的測驗，以新增測驗翻譯。標準測驗位於 `assets/translations/en`。測驗按課堂分成幾個組別。請確保編號與正確的測驗部分一致。本課程共有 40 個測驗，編號由 0 開始。

編輯翻譯後，請按照 `en`.

編輯 `index.js` 檔案（位於 `assets/translations` ）以匯入新增的翻譯檔案。

然後，編輯 `App.vue` 中的下拉式選單，以在此應用程式中新增你的語言。請確保本地化縮寫與你的語言資料夾名稱相符。

最後，如果已翻譯的課堂中有測驗連結，請編輯所有連結，將此本地化設定加入作為查詢參數： `?loc=fr` 例如。

## 專案設定

使用 Node.js 24 LTS。此應用程式使用 Vue 3 和 Vite。測驗文字保存在
現有的翻譯檔案中；選取這些檔案不需要 Vue I18n。

```
npm ci
```

### 編譯並在開發時熱重新載入

```
npm run serve
```

### 編譯並縮小程式碼以供正式環境使用

```
npm run build
```

### 檢查程式碼

```
npm run lint
```

如要套用可用的修正，請執行 `npm run lint -- --fix`.

### 測試正式環境應用程式

```
npx playwright install chromium
npm run build
npm test
```

瀏覽器測試涵蓋測驗導覽、評分、語言選擇，以及
如要檢查 `npm audit --audit-level=low` 以檢查
執行階段和開發相依項目是否有已知漏洞。

### 自訂設定

請參閱 [Vite 設定參考](https://vite.dev/config/).

鳴謝：感謝這個測驗應用程式的原始版本： https://github.com/arpan45/simple-quiz-vue

## 部署至 Azure

以下是逐步指南，助你開始使用：

1. Fork 一個 GitHub 儲存庫
確保你的靜態 Web 應用程式程式碼位於 GitHub 儲存庫中。請 Fork 此儲存庫。

2. 建立 Azure Static Web App
- 建立 [Azure 帳戶](http://azure.microsoft.com)
- 前往 [Azure 入口網站](https://portal.azure.com) 
- 按一下「建立資源」，然後搜尋「Static Web App」。
- 按一下「建立」。

3. 設定 Static Web App
- 基本資料：訂閱：選取你的 Azure 訂閱。
- 資源群組：建立新的資源群組，或使用現有的資源群組。
- 名稱：為你的靜態 Web 應用程式提供名稱。
- 區域：選擇最接近使用者的區域。

- #### 部署詳細資料：
- 來源：選取「GitHub」。
- GitHub 帳戶：授權 Azure 存取你的 GitHub 帳戶。
- 組織：選取你的 GitHub 組織。
- 儲存庫：選擇包含靜態 Web 應用程式的儲存庫。
- 分支：選取要用於部署的分支。

- #### 建置詳細資料：
- 建置預設：選擇應用程式所使用的框架 (例如 React、Angular、Vue 等。).
- 應用程式位置：指定包含應用程式程式碼的資料夾 (例如 / 若位於根目錄).
- API 位置：如有 API，請指定其位置 (可選).
- 輸出位置：指定產生建置輸出的資料夾 (例如 build 或 dist).

4. 檢閱並建立
檢閱設定，然後按一下「建立」。Azure 會設定所需資源，並在你的儲存庫中建立 GitHub Actions 工作流程。

5. GitHub Actions 工作流程
Azure 會自動在你的儲存庫中建立 GitHub Actions 工作流程檔案 (.github/workflows/azure-static-web-apps-<name>.yml)。此工作流程會處理建置和部署程序。

6. 監察部署
前往 GitHub 儲存庫中的「Actions」分頁。
你應該會看到工作流程正在執行。此工作流程會將你的靜態 Web 應用程式建置並部署至 Azure。
工作流程完成後，你的應用程式便會在提供的 Azure URL 上線。

### 工作流程檔案範例

以下是 GitHub Actions 工作流程檔案可能的範例：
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

### 更多資源
- [Azure Static Web Apps 文件](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions 文件](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件由 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻譯而成。雖然我們致力於確保準確性，但請注意，機器自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議進行專業人工翻譯。我們不對因使用本翻譯而產生的任何誤解或誤釋承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->