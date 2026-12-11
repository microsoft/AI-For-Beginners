# AGENTS.md

## プロジェクト概要

AI for Beginnersは、人工知能の基礎を扱う12週間・24レッスンの包括的なカリキュラムです。この教育用リポジトリには、Jupyter Notebookを使った実践的なレッスン、クイズ、実習が含まれています。カリキュラムの内容：

- 知識表現とエキスパートシステムを用いた記号AI
- TensorFlowとPyTorchによるニューラルネットワークとディープラーニング
- コンピュータービジョンの手法とアーキテクチャ
- 自然言語処理 (NLP) トランスフォーマーやBERTなど
- 専門トピック：遺伝的アルゴリズム、強化学習、マルチエージェントシステム
- AI倫理と責任あるAIの原則

**主要な技術:** Python 3、Jupyter Notebook、TensorFlow、PyTorch、Keras、OpenCV、Vue.js (クイズアプリ用)

**アーキテクチャ:** トピック別に整理されたJupyter Notebookを含む教育コンテンツリポジトリです。Vue.jsベースのクイズアプリと幅広い多言語サポートも備えています。

## セットアップコマンド

### 主な開発環境 (Python/Jupyter)

このカリキュラムはPythonとJupyter Notebookで実行できるように設計されています。推奨される方法はminicondaを使用することです：

```bash
# Clone the repository
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners

# Create and activate conda environment
conda env create --name ai4beg --file environment.yml
conda activate ai4beg

# Start Jupyter Notebook
jupyter notebook
# OR
jupyter lab
```

### 代替方法：devcontainerを使用

```bash
# Open in VS Code and select "Reopen in Container" when prompted
# The devcontainer will automatically set up the environment
```

### クイズアプリのセットアップ

クイズアプリは、別個のVue.jsアプリケーションで、次の場所にあります `etc/quiz-app/`:

```bash
cd etc/quiz-app
npm install
npm run serve  # Development server
npm run build  # Production build
npm run lint   # Lint and fix files
```

## 開発ワークフロー

### Jupyter Notebookの操作

1. **ローカル開発:**
   - conda環境を有効化： `conda activate ai4beg`
   - Jupyterを起動： `jupyter notebook` または `jupyter lab`
   - レッスンのフォルダーに移動し、 `.ipynb` ファイルを開く
   - セルを対話的に実行してレッスンを進める

2. **Python拡張機能を使ったVS Code:**
   - リポジトリをVS Codeで開く
   - Python拡張機能をインストール
   - VS Codeはconda環境を自動的に検出して使用します
   - ファイルを `.ipynb` VS Codeで直接開く

3. **クラウド開発:**
   - **GitHub Codespaces:** 「Code」→「Codespaces」→「Create codespace on main」をクリック
   - **Binder:** READMEのBinderバッジを使ってブラウザーで起動
   - 注：Binderのリソースは限られており、一部のウェブアクセスに制限があります

### 上級レッスン向けのGPUサポート

後半のレッスンでは、GPUアクセラレーションが大いに役立ちます：

- **Azure Data Science VM:** GPUサポートを備えたNCシリーズのVMを使用
- **Azure Machine Learning:** GPUコンピューティングを使ったノートブック機能を使用
- **Google Colab:** ノートブックを個別にアップロード (無料のGPUサポートを利用できます)

### クイズアプリの開発

```bash
cd etc/quiz-app
npm run serve  # Hot-reload development server at http://localhost:8080
```

## テスト手順

このリポジトリはソフトウェアのテストではなく、学習コンテンツに重点を置いた教育用リポジトリです。従来型のテストスイートはありません。

### 検証方法：

1. **Jupyter Notebook:** コード例が正しく動作することを確認するため、セルを順番に実行
2. **クイズアプリのテスト:** 開発サーバーを使った手動テスト
3. **翻訳の検証:** 翻訳済みコンテンツを次のフォルダーで確認 `translations/` フォルダー
4. **クイズアプリのLint:** `npm run lint` 次の中で `etc/quiz-app/`

### コード例の実行：

```bash
# Activate environment first
conda activate ai4beg

# Run Python scripts directly
python lessons/4-ComputerVision/07-ConvNets/pytorchcv.py

# Or execute notebooks
jupyter notebook lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb
```

## コードスタイル

### Pythonのコードスタイル

- 教育用コードでは標準的なPythonの慣例に従う
- 最適化よりも学びやすさを重視した、明確で読みやすいコード
- 重要な概念を説明するコメント
- Jupyter Notebookで使いやすくするため、可能な限りセルを自己完結させる
- レッスンのコンテンツに厳格なLint要件はありません

### JavaScript/Vue.js (クイズアプリ)

- ESLintの設定は次の場所にあります `etc/quiz-app/eslint.config.js`
- 実行 `npm run lint` 問題を確認するには `npm run lint -- --fix` 修正を適用するには
- ViteとNode.js 24 LTSを使ったVue 3 Options APIの慣例
- コンポーネントベースのアーキテクチャ

### ファイル構成

```
lessons/
  ├── 0-course-setup/          # Setup instructions
  ├── 1-Intro/                 # Introduction to AI
  ├── 2-Symbolic/              # Symbolic AI
  ├── 3-NeuralNetworks/        # Neural Networks basics
  ├── 4-ComputerVision/        # Computer Vision
  ├── 5-NLP/                   # Natural Language Processing
  ├── 6-Other/                 # Other AI techniques
  ├── 7-Ethics/                # AI Ethics
  └── X-Extras/                # Additional content

etc/
  ├── quiz-app/                # Vue.js quiz application
  └── quiz-src/                # Quiz source files

translations/                  # Multi-language translations
```

## ビルドとデプロイ

### Jupyterのコンテンツ

ビルドプロセスは不要です。Jupyter Notebookを直接実行します。

### クイズアプリケーション

```bash
cd etc/quiz-app

# Development
npm run serve

# Production build
npm run build  # Outputs to etc/quiz-app/dist/

# Deploy to Azure Static Web Apps
# Azure automatically creates GitHub Actions workflow
# See etc/quiz-app/README.md for detailed deployment instructions
```

### ドキュメントサイト

このリポジトリでは、ドキュメントにDocsifyを使用しています：
- `index.html` エントリーポイントとして機能
- ビルドは不要です。GitHub Pagesから直接配信されます
- アクセス先： https://microsoft.github.io/AI-For-Beginners/

## コントリビューションガイドライン

### プルリクエストの手順

1. **タイトルの形式:** 変更内容が分かる、明確で説明的なタイトル
2. **CLAの要件:** Microsoft CLAへの署名が必要 (自動チェック)
3. **コンテンツのガイドライン:**
   - 教育的な目的と初心者に分かりやすい方針を維持する
   - ノートブック内のすべてのコード例をテストする
   - ノートブックが最初から最後まで実行できることを確認する
   - 英語のコンテンツを変更した場合は翻訳を更新する
4. **クイズアプリの変更:** コミット前に `npm run lint` 実行する

### 翻訳への貢献

- 翻訳はco-op-translatorを使用し、GitHub Actionsで自動化されています
- 手動翻訳は次の場所に格納 `translations/<language-code>/`
- クイズの翻訳は次の場所に格納 `etc/quiz-app/src/assets/translations/`
- 対応言語：40以上 (全リストはREADMEを参照)

### 現在募集中の貢献分野

現在必要とされている内容は `etc/CONTRIBUTING.md` を参照：
- 深層強化学習のセクション
- 物体検出の改善
- 固有表現認識の例
- カスタム埋め込みのトレーニングサンプル

## 環境設定

### 必須の依存関係

```bash
# Core Python packages (from requirements.txt)
tensorflow==2.17.0
torch (via conda)
torchvision (via conda)
keras==3.5.0
opencv (via conda)
scikit-learn
numpy==1.26
pandas==2.2.2
matplotlib==3.9
jupyter
```

### 環境変数

基本的な使用に特別な環境変数は必要ありません。

Azureへのデプロイでは (クイズアプリ):
- `AZURE_STATIC_WEB_APPS_API_TOKEN` (Azureによって自動的に設定)

## デバッグとトラブルシューティング

### よくある問題

**問題:** Conda環境の作成に失敗する
- **解決方法:** まずcondaを更新： `conda update conda -y`
- 十分なディスク容量があることを確認 (50GBを推奨)

**問題:** Jupyterカーネルが見つからない
- **解決方法:** 
  ```bash
  conda activate ai4beg
  python -m ipykernel install --user --name ai4beg
  ```

**問題:** ノートブックでGPUが検出されない
- **解決方法:** 
  - CUDAのインストールを確認： `nvidia-smi`
  - PyTorchのGPUを確認： `python -c "import torch; print(torch.cuda.is_available())"`
  - TensorFlowのGPUを確認： `python -c "import tensorflow as tf; print(tf.config.list_physical_devices('GPU'))"`

**問題:** クイズアプリが起動しない
- **解決方法:**
  ```bash
  cd etc/quiz-app
  rm -rf node_modules package-lock.json
  npm install
  npm run serve
  ```

**問題:** Binderがタイムアウトする、またはダウンロードをブロックする
- **解決方法:** リソースにアクセスしやすくするには、GitHub Codespacesまたはローカル環境を使用

### メモリの問題

一部のレッスンでは大量のRAMが必要です (8GB以上を推奨):
- リソースを大量に消費するレッスンではクラウドVMを使用
- モデルのトレーニング中は他のアプリケーションを終了
- メモリが不足する場合は、ノートブックのバッチサイズを小さくする

## 補足事項

### コースの講師向け

- 指導のガイダンスは `lessons/0-course-setup/for-teachers.md` を参照
- 各レッスンは単独で利用でき、順番に教えることも、個別に選んで教えることもできます
- 所要時間の目安：週2レッスンで12週間

### クラウドリソース

- **Azure for Students:** 学生は無料クレジットを利用できます
- **Microsoft Learn:** 補足的な学習パスへのリンクを随所に掲載
- **Binder:** 無料ですが、リソースが限られており、一部のネットワーク制限があります

### コードの実行方法

1. **ローカル (推奨):** 完全な制御、最高のパフォーマンス、GPUサポート
2. **GitHub Codespaces:** クラウドベースのVS Code。すぐに使えて便利
3. **Binder:** ブラウザベースのJupyter。無料ですが、制限があります
4. **Azure ML Notebooks:** GPUサポートを備えたエンタープライズ向けの選択肢
5. **Google Colab:** ノートブックを個別にアップロード。無料のGPUプランを利用可能

### ノートブックの操作

- ノートブックは、学習のためにセルごとに実行するよう設計されています
- 多くのノートブックでは、初回実行時にデータセットをダウンロードします (時間がかかる場合があります)
- 妥当な時間でトレーニングするにはGPUが必要なモデルもあります
- 計算要件を抑えるため、可能な場合は事前トレーニング済みモデルを使用します

### パフォーマンスに関する考慮事項

- 後半のコンピュータービジョンのレッスン (CNN、GAN) ではGPUが有効です
- NLPのトランスフォーマーのレッスンでは、大量のRAMが必要になる場合があります
- ゼロからのトレーニングは学習に役立ちますが、時間がかかります
- 転移学習の例により、トレーニング時間を短縮できます

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->