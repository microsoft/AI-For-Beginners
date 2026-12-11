# クイズ

これらは、AIカリキュラムの講義前・講義後に実施するクイズです。詳しくは https://aka.ms/ai-beginners

## 翻訳済みクイズセットの追加

対応するクイズ構造を作成して、 `assets/translations` フォルダー内に作成します。正規版のクイズは `assets/translations/en`にあります。クイズはレッスンごとに複数のグループに分かれています。番号が適切なクイズセクションと一致するようにしてください。このカリキュラムには合計40問のクイズがあり、番号は0から始まります。

翻訳を編集したら、翻訳フォルダー内のindex.jsファイルを編集し、以下の規則に従ってすべてのファイルをインポートしてください `en`.

を編集し `index.js` 内の `assets/translations` 新しく翻訳したファイルをインポートしてください。

次に、 `App.vue` このアプリのドロップダウンを編集して、使用言語を追加します。ローカライズされた略称を、その言語のフォルダー名と一致させてください。

最後に、翻訳済みレッスン内のすべてのクイズリンク（存在する場合）を編集し、次のローカライズをクエリパラメーターとして含めてください `?loc=fr` 例：

## プロジェクトのセットアップ

Node.js 24 LTSを使用します。このアプリはVue 3とViteを使用しています。クイズのテキストは
既存の翻訳ファイルに保持されるため、これらのファイルを選択するためにVue I18nは必要ありません。

```
npm ci
```

### 開発用にコンパイルし、ホットリロードします

```
npm run serve
```

### 本番用にコンパイルおよび縮小します

```
npm run build
```

### コードをチェックします

```
npm run lint
```

利用可能な修正を適用するには、次を実行します `npm run lint -- --fix`.

### 本番アプリをテストします

```
npx playwright install chromium
npm run build
npm test
```

ブラウザーテストでは、クイズの操作、採点、言語選択、および
未対応の言語パラメーターを対象とします。次を実行して `npm audit --audit-level=low` 確認し、
実行時依存関係と開発依存関係の両方について、既知の脆弱性をチェックします。

### 設定のカスタマイズ

詳しくは、 [Vite設定リファレンスを参照してください](https://vite.dev/config/).

このクイズアプリのオリジナル版を提供してくださった方に感謝します。 https://github.com/arpan45/simple-quiz-vue

## Azureへのデプロイ

ここでは、開始に役立つ手順を順を追って説明します。

1. GitHubリポジトリをフォークする
静的WebアプリのコードがGitHubリポジトリにあることを確認します。このリポジトリをフォークしてください。

2. Azure Static Web Appを作成する
- 作成して、 [Azureアカウント](http://azure.microsoft.com)
- 次の [Azure portal](https://portal.azure.com) 
- 「リソースの作成」をクリックし、「Static Web App」を検索します。
- 「作成」をクリックします。

3. Static Web Appを構成する
- 基本：サブスクリプション：Azureサブスクリプションを選択します。
- リソースグループ：新しいリソースグループを作成するか、既存のものを使用します。
- 名前：静的Webアプリの名前を指定します。
- リージョン：ユーザーに最も近いリージョンを選択します。

- #### デプロイの詳細：
- ソース：「GitHub」を選択します。
- GitHubアカウント：AzureにGitHubアカウントへのアクセスを許可します。
- 組織：GitHub組織を選択します。
- リポジトリ：静的Webアプリを含むリポジトリを選択します。
- ブランチ：デプロイ元のブランチを選択します。

- #### ビルドの詳細：
- ビルドプリセット：アプリの構築に使用したフレームワークを選択します (例：React、Angular、Vueなど。).
- アプリの場所：アプリのコードを含むフォルダーを指定します (例： / ルートにある場合).
- APIの場所：APIがある場合は、その場所を指定します (任意).
- 出力場所：ビルド出力が生成されるフォルダーを指定します (例：buildまたはdist).

4. 確認して作成
設定を確認し、「作成」をクリックします。Azureが必要なリソースを設定し、リポジトリにGitHub Actionsワークフローを作成します。

5. GitHub Actionsワークフロー
Azureはリポジトリ内にGitHub Actionsワークフローファイルを自動的に作成します (.github/workflows/azure-static-web-apps-<name>.yml)。このワークフローがビルドとデプロイのプロセスを処理します。

6. デプロイを監視する
GitHubリポジトリの「Actions」タブに移動します。
ワークフローが実行中のはずです。このワークフローによって静的Webアプリがビルドされ、Azureにデプロイされます。
ワークフローが完了すると、指定されたAzure URLでアプリが公開されます。

### ワークフローファイルの例

GitHub Actionsワークフローファイルの例を以下に示します。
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

### その他のリソース
- [Azure Static Web Appsのドキュメント](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actionsのドキュメント](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->