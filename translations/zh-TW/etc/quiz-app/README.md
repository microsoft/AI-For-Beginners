# 測驗

這些測驗是 AI 課程的課前和課後測驗，位於 https://aka.ms/ai-beginners

## 新增翻譯測驗組

若要新增測驗翻譯，請在以下資料夾中建立結構相符的測驗 `assets/translations` 資料夾。原始測驗位於 `assets/translations/en`。測驗依課程分成數個組別。請確保編號與正確的測驗區段相符。本課程共有 40 個測驗，編號從 0 開始。

編輯翻譯後，請編輯翻譯資料夾中的 index.js 檔案，依照以下慣例匯入所有檔案 `en`.

編輯 `index.js` 中的 `assets/translations` 檔案，以匯入新翻譯的檔案。

接著，編輯本應用程式中 `App.vue` 的下拉式選單，加入你的語言。請讓本地化縮寫與該語言的資料夾名稱一致。

最後，若翻譯後的課程中有測驗連結，請編輯所有連結，將此本地化設定加入為查詢參數： `?loc=fr` 例如。

## 專案設定

請使用 Node.js 24 LTS。本應用程式使用 Vue 3 和 Vite。測驗文字保存在
現有的翻譯檔案中；選取這些檔案不需要 Vue I18n。

```
npm ci
```

### 編譯並在開發環境中熱重載

```
npm run serve
```

### 編譯並壓縮以供正式環境使用

```
npm run build
```

### 檢查程式碼

```
npm run lint
```

若要套用可用的修正，請執行 `npm run lint -- --fix`.

### 測試正式環境應用程式

```
npx playwright install chromium
npm run build
npm test
```

瀏覽器測試涵蓋測驗導覽、計分、語言選擇，以及
不支援的語言參數。執行 `npm audit --audit-level=low` 以檢查
執行階段和開發相依套件是否存在已知漏洞。

### 自訂設定

請參閱 [Vite 設定參考](https://vite.dev/config/).

致謝：感謝這個測驗應用程式的原始版本： https://github.com/arpan45/simple-quiz-vue

## 部署至 Azure

以下是協助你開始使用的逐步指南：

1. 複製 GitHub 儲存庫
請確認靜態 Web App 程式碼位於你的 GitHub 儲存庫中。請複製此儲存庫。

2. 建立 Azure Static Web App
- 建立並 [Azure 帳戶](http://azure.microsoft.com)
- 前往 [Azure 入口網站](https://portal.azure.com) 
- 按一下「建立資源」，並搜尋「Static Web App」。
- 按一下「建立」。

3. 設定 Static Web App
- 基本資料：訂用帳戶：選取你的 Azure 訂用帳戶。
- 資源群組：建立新的資源群組，或使用現有的資源群組。
- 名稱：為你的靜態 Web App 命名。
- 區域：選擇最接近使用者的區域。

- #### 部署詳細資料：
- 來源：選取「GitHub」。
- GitHub 帳戶：授權 Azure 存取你的 GitHub 帳戶。
- 組織：選取你的 GitHub 組織。
- 儲存庫：選取包含靜態 Web App 的儲存庫。
- 分支：選取要用來部署的分支。

- #### 組建詳細資料：
- 組建預設值：選擇應用程式所使用的架構 (例如 React、Angular、Vue 等。).
- 應用程式位置：指定包含應用程式程式碼的資料夾 (例如 / 若位於根目錄).
- API 位置：如果你有 API，請指定其位置 (選填).
- 輸出位置：指定產生組建輸出的資料夾 (例如 build 或 dist).

4. 檢閱並建立
檢閱設定，然後按一下「建立」。Azure 會設定必要的資源，並在你的儲存庫中建立 GitHub Actions 工作流程。

5. GitHub Actions 工作流程
Azure 會自動在你的儲存庫中建立 GitHub Actions 工作流程檔案 (.github/workflows/azure-static-web-apps-<name>.yml)。此工作流程會處理組建和部署程序。

6. 監控部署
前往 GitHub 儲存庫中的「Actions」索引標籤。
你應該會看到工作流程正在執行。此工作流程會組建你的靜態 Web App，並將其部署至 Azure。
工作流程完成後，你的應用程式便會透過提供的 Azure URL 上線。

### 工作流程檔案範例

以下是 GitHub Actions 工作流程檔案的範例：
名稱：Azure Static Web Apps CI/CD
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
- [Azure Static Web Apps 說明文件](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions 說明文件](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責聲明**：
此文件已使用 AI 翻譯服務 [Co-op Translator](https://github.com/Azure/co-op-translator) 進行翻譯。雖然我們努力追求準確性，但請注意自動翻譯可能包含錯誤或不準確之處。原始文件的母語版本應視為權威來源。對於關鍵資訊，建議採用專業人工翻譯。我們不對因使用此翻譯所產生的任何誤解或誤譯承擔責任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->