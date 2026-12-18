# 測驗

這些測驗是 AI 課程的課前及課後測驗，位於 https://aka.ms/ai-beginners

## 新增已翻譯的測驗集

如要新增測驗翻譯，請在 `assets/translations` 資料夾中建立相應的測驗結構。標準測驗位於 `assets/translations/en`。測驗按課堂分成多個組別。請確保編號與相應的測驗部分一致。本課程共有 48 個測驗：24 堂課每堂各有一個課前測驗及一個課後測驗。

完成翻譯編輯後，請編輯翻譯資料夾中的 index.js 檔案，按照 `en`.

編輯 `index.js` 中的 `assets/translations` 檔案，以匯入新增的已翻譯檔案。

然後，編輯此應用程式中 `App.vue` 的下拉式選單，加入你的語言。請確保本地化縮寫與該語言的資料夾名稱一致。

最後，請編輯已翻譯課堂中的所有測驗連結（如有），將此本地化設定作為查詢參數加入： `?loc=fr` 例如。

## 專案設定

請使用 Node.js 24 LTS。此應用程式使用 Vue 3 和 Vite。測驗文字保存在
現有的翻譯檔案中；選取這些檔案不需要使用 Vue I18n。

```
npm ci
```

### 編譯並為開發環境提供熱重載

```
npm run serve
```

### 編譯並為正式環境進行最小化處理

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
不支援的語言參數。請執行 `npm audit --audit-level=low` 以檢查
正式環境和開發環境依賴項是否存在已知漏洞。

### 自訂設定

請參閱 [Vite 設定參考](https://vite.dev/config/).

鳴謝：感謝這個測驗應用程式的原始版本： https://github.com/arpan45/simple-quiz-vue

## 部署至 Azure

以下是協助你開始使用的逐步指南：

1. Fork GitHub 儲存庫
確保靜態 Web 應用程式的程式碼位於你的 GitHub 儲存庫中。請 Fork 此儲存庫。

2. 建立 Azure Static Web App
- 建立並開立 [Azure 帳戶](http://azure.microsoft.com)
- 前往 [Azure 入口網站](https://portal.azure.com) 
- 按一下「建立資源」，然後搜尋「Static Web App」。
- 按一下「建立」。

3. 設定 Static Web App
- 基本資料：訂閱：選擇你的 Azure 訂閱。
- 資源群組：建立新的資源群組，或使用現有的群組。
- 名稱：為你的靜態 Web 應用程式命名。
- 區域：選擇最接近使用者的區域。

- #### 部署詳細資料：
- 來源：選擇「GitHub」。
- GitHub 帳戶：授權 Azure 存取你的 GitHub 帳戶。
- 組織：選擇你的 GitHub 組織。
- 儲存庫：選擇包含靜態 Web 應用程式的儲存庫。
- 分支：選擇要用於部署的分支。

- #### 組建詳細資料：
- 組建預設設定：選擇應用程式所使用的架構 (例如 React、Angular、Vue 等。).
- 應用程式位置：指定包含應用程式程式碼的資料夾 (例如， / 如果位於根目錄).
- API 位置：如有 API，請指定其位置 (選填).
- 輸出位置：指定產生組建輸出的資料夾 (例如 build 或 dist).

4. 檢閱並建立
檢閱設定，然後按一下「建立」。Azure 會設定所需資源，並在你的儲存庫中建立 GitHub Actions 工作流程。

5. GitHub Actions 工作流程
Azure 會自動在你的儲存庫中建立 GitHub Actions 工作流程檔案 (.github/workflows/azure-static-web-apps-<name>.yml)。此工作流程會負責組建及部署程序。

6. 監察部署
前往 GitHub 儲存庫中的「Actions」分頁。
你應該會看到一個正在執行的工作流程。此工作流程會將你的靜態 Web 應用程式組建並部署至 Azure。
工作流程完成後，你的應用程式便會在提供的 Azure URL 上線。

### 工作流程檔案範例

以下是 GitHub Actions 工作流程檔案的範例：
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

### 其他資源
- [Azure Static Web Apps 文件](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions 文件](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
本文件使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們力求準確，但請注意，自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應被視為權威來源。對於重要資訊，建議尋求專業人工翻譯。我們不對因使用本翻譯而引起的任何誤解或曲解承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->