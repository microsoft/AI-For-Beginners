# クイズ

これらは、AIカリキュラムの講義前・講義後に行うクイズです。詳細は https://aka.ms/ai-beginners

## 翻訳版のクイズセットを追加する

一致するクイズ構造を `assets/translations` フォルダー内に作成して、クイズの翻訳を追加します。正規版のクイズは `assets/translations/en`にあります。クイズはレッスンごとに複数のグループに分かれています。番号が該当するクイズセクションと一致するようにしてください。このカリキュラムには48個のクイズがあり、24レッスンそれぞれに講義前クイズと講義後クイズがあります。

翻訳を編集したら、翻訳フォルダー内の index.js ファイルを編集し、次の規則に従ってすべてのファイルをインポートします。 `en`.

次の `index.js` ファイルを `assets/translations` 編集して、新しく翻訳したファイルをインポートします。

次に、 `App.vue` このアプリのドロップダウンを編集して、使用する言語を追加します。ローカライズされた略称は、その言語のフォルダー名と一致させてください。

最後に、翻訳済みレッスン内にクイズへのリンクがある場合は、すべてのリンクに次のローカライズをクエリパラメーターとして含めます。 `?loc=fr` たとえば、

## プロジェクトのセットアップ

Node.js 24 LTS を使用してください。このアプリは Vue 3 と Vite を使用しています。クイズのテキストは
既存の翻訳ファイルに保存されます。これらのファイルを選択するために Vue I18n は必要ありません。

```
npm ci
```

### 開発用にコンパイルし、ホットリロードします

```
npm run serve
```

### 本番用にコンパイルし、最小化します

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

ブラウザーテストでは、クイズのナビゲーション、採点、言語選択、および
未対応の言語パラメーターをテストします。実行すると `npm audit --audit-level=low` 確認できます
実行時依存関係と開発依存関係の両方に、既知の脆弱性がないかを。

### 設定のカスタマイズ

次を参照してください： [Vite の設定リファレンス](https://vite.dev/config/).

謝辞：このクイズアプリのオリジナル版を作成した方に感謝します： https://github.com/arpan45/simple-quiz-vue

## Azure へのデプロイ

始めるための手順を以下に示します。

1. GitHub リポジトリをフォークする
静的 Web アプリのコードが GitHub リポジトリにあることを確認してください。このリポジトリをフォークします。

2. Azure Static Web App を作成する
- 作成して [Azure アカウント](http://azure.microsoft.com)
- 次に移動します： [Azure ポータル](https://portal.azure.com) 
- 「リソースの作成」をクリックし、「Static Web App」を検索します。
- 「作成」をクリックします。

3. Static Web App を構成する
- 基本：サブスクリプション：Azure サブスクリプションを選択します。
- リソース グループ：新しいリソース グループを作成するか、既存のものを使用します。
- 名前：静的 Web アプリの名前を入力します。
- リージョン：ユーザーに最も近いリージョンを選択します。

- #### デプロイの詳細：
- ソース：「GitHub」を選択します。
- GitHub アカウント：Azure に GitHub アカウントへのアクセスを許可します。
- 組織：GitHub 組織を選択します。
- リポジトリ：静的 Web アプリを含むリポジトリを選択します。
- ブランチ：デプロイ元のブランチを選択します。

- #### ビルドの詳細：
- ビルド プリセット：アプリの構築に使用したフレームワークを選択します (例：React、Angular、Vue など。).
- アプリの場所：アプリのコードを含むフォルダーを指定します (例： / ルートにある場合).
- API の場所：API がある場合は、その場所を指定します (任意).
- 出力の場所：ビルド出力が生成されるフォルダーを指定します (例：build または dist).

4. 確認して作成
設定を確認して「作成」をクリックします。Azure によって必要なリソースがセットアップされ、リポジトリに GitHub Actions ワークフローが作成されます。

5. GitHub Actions ワークフロー
Azure によって、リポジトリに GitHub Actions ワークフロー ファイルが自動的に作成されます (.github/workflows/azure-static-web-apps-<name>.yml)。このワークフローでビルドとデプロイのプロセスが実行されます。

6. デプロイを監視する
GitHub リポジトリの「Actions」タブに移動します。
ワークフローが実行中になっているはずです。このワークフローで静的 Web アプリがビルドされ、Azure にデプロイされます。
ワークフローが完了すると、指定された Azure URL でアプリが公開されます。

### ワークフロー ファイルの例

GitHub Actions ワークフロー ファイルの例を以下に示します。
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
- [Azure Static Web Apps のドキュメント](https://learn.microsoft.com/azure/static-web-apps/getting-started)
- [GitHub Actions のドキュメント](https://docs.github.com/actions/use-cases-and-examples/deploying/deploying-to-azure-static-web-app)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->