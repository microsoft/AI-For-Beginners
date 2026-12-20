# AI-For-Beginners トラブルシューティングガイド

このガイドでは、次のリポジトリの使用中または貢献時に発生する一般的な問題の解決方法を説明します。 [AI-For-Beginners](https://github.com/microsoft/AI-For-Beginners) 各問題について、背景、症状、原因の説明、段階的な解決策を紹介します。

---

## 目次

- [一般的な問題](#general-issues)
- [インストールの問題](#installation-issues)
- [設定の問題](#configuration-issues)
- [ノートブックの実行](#running-notebooks)
- [パフォーマンスの問題](#performance-problems)
- [教科書ウェブサイトの問題](#textbook-website-problems)
- [貢献に関する問題](#contributing-issues)
- [よくある質問](#faq)
- [ヘルプを得る](#getting-help)

---

## 一般的な問題

### 1. リポジトリを正しくクローンできない

**背景:** クローンすると、リポジトリを自分のマシンにコピーできます。

**症状:**
- エラー: `fatal: repository not found`
- エラー: `Permission denied (publickey)`

**考えられる原因:**
- リポジトリのURLが正しくない
- 権限が不足している
- SSHキーが設定されていない

**解決策:**
1. **リポジトリのURLを確認する.**  
   HTTPS URLを使用してください:  
   ```
   git clone https://github.com/microsoft/AI-For-Beginners.git
   ```
2. **SSHで失敗する場合はHTTPSに切り替える.**  
   次のように表示された場合: `Permission denied (publickey)`上記のHTTPSリンクを使用し、SSHは使用しないでください。
3. **SSHキーを設定する (任意).**  
   SSHを使用する場合は、次の手順に従ってください [GitHubのSSHガイド](https://docs.github.com/en/authentication/connecting-to-github-with-ssh).

---

## インストールの問題

### 2. Python環境の問題

**背景:** このリポジトリはPythonとさまざまなライブラリに依存しています。

**症状:**
- エラー: `ModuleNotFoundError: No module named '<package>'`
- スクリプトやノートブックの実行時にインポートエラーが発生する

**考えられる原因:**
- 依存関係がインストールされていない
- Pythonのバージョンが適切でない

**解決策:**
1. **仮想環境を設定する.**  
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```
2. **依存関係をインストールする.**  
   ```bash
   pip install -r requirements.txt
   ```
3. **Pythonのバージョンを確認する.**  
   Python 3.11または3.12を使用してください。Keras 3.15とTransformers 5.27にはPython 3.11以降が必要です。このコースで指定されているNumPy 1.26、SciPy 1.13、pandas 2.2.2は、より新しいTensorFlowリリースが対応している場合でも、Python 3.13以降向けの既成パッケージを提供していません。
   ```bash
   python --version
   ```

### 3. Jupyterがインストールされていない

**背景:** ノートブックは学習の中心となる教材です。

**症状:**
- エラー: `jupyter: command not found`
- ノートブックを起動できない

**考えられる原因:**
- Jupyterがインストールされていない

**解決策:**
1. **Jupyter Notebookをインストールする.**  
   ```bash
   pip install notebook
   ```
   または、Anacondaを使用している場合:
   ```bash
   conda install notebook
   ```
2. **Jupyter Notebookを起動する.**  
   ```bash
   jupyter notebook
   ```

### 4. 依存関係のバージョンが競合する

**背景:** パッケージのバージョンが一致していないと、プロジェクトが正常に動作しなくなることがあります。

**症状:**
- 互換性のないバージョンに関するエラーや警告が表示される

**考えられる原因:**
- 古いPythonパッケージ、または競合するPythonパッケージ

**解決策:**
1. **クリーンな環境にインストールする.**  
   古いvenvを削除し、/conda環境を削除して、新しい環境を作成します。
2. **指定されたバージョンを使用する.**  
   必ず次を実行してください:
   ```bash
   pip install -r requirements.txt
   ```
   これで解決しない場合は、READMEに記載されているとおり、不足しているパッケージを手動でインストールしてください。
3. **`No module named 'importlib_resources'` ノートブックで呼び出すと `tfds.load`.**
   `tensorflow-datasets` このパッケージをインポートしますが、Python 3.9未満の場合にのみ必要なものとして宣言されています。更新されたコース用とNLP用のTensorFlow要件には、どちらもこのパッケージが記載されています。それらの要件を再インストールするか、次を実行してください:
   ```bash
   pip install importlib_resources==7.1.0
   ```
4. **`cannot import name 'runtime_version' from 'google.protobuf'` インポートすると `tensorflow_datasets`.**
   以前のコース環境ではTensorFlow 2.17を使用していました。このバージョンではprotobufが5未満に固定されており、新しいTensorFlow Datasetsのメタデータと競合していました。protobufだけをアップグレードするのではなく、更新された `requirements.txt`を使って新しい環境を作成してください。TensorFlowは現在、Binderの `tensorflow-text==2.21.1`に合わせて2.21を維持しています。また、NLP用の個別の要件も `tf-keras` を2.21に維持しています。これらのうち1つだけを2.22に更新しないでください。
5. **`ValueError: NoneType copy mode not allowed` Kerasモデルを保存するとき.**
   Keras 3.16は `copy=None` をNumPyに渡して重みを保存しますが、コースで指定されているNumPy 1.26は、その引数の値に対応していません。要件ではKeras 3.15が指定されており、このバージョンならNumPy 1.26でモデルを保存して再読み込みできます。既存のコース環境でNumPyを変更するのではなく、更新された要件を再インストールしてください。

---

## 設定の問題

### 5. 環境変数が設定されていない

**背景:** モジュールによっては、キー、トークン、または設定値が必要な場合があります。

**症状:**
- エラー: `KeyError` または設定が不足しているという警告が表示される

**考えられる原因:**
- 必要な環境変数が設定されていない

**解決策:**
1. **次のようなファイルがあるか確認する `.env.example` または同様のファイル.**
2. **次のファイルを作成する `.env` ファイルを作成し、必要な値を入力する.**
3. **環境変数を設定した後、ターミナルまたはIDEを再読み込みする.**

---

## ノートブックの実行

### 6. ノートブックを開けない、または実行できない

**背景:** Jupyterノートブックを使うには、適切な設定が必要です。

**症状:**
- ノートブックを起動できない
- ブラウザーが自動的に開かない

**考えられる原因:**
- Jupyterがインストールされていない
- ブラウザーの設定に問題がある

**解決策:**
1. **Jupyterをインストールする (上記の「インストールの問題」を参照).**
2. **ノートブックを手動で開く.**
   - ターミナルに表示されたURLをコピーし、 (例: `http://localhost:8888/?token=...`) ブラウザーに貼り付けてください。

### 7. カーネルがクラッシュする、またはフリーズする

**背景:** リソース制限やコードエラーが原因で、ノートブックのカーネルがクラッシュすることがあります。

**症状:**
- カーネルが停止したり、何度も再起動したりする
- メモリ不足のエラーが発生する

**考えられる原因:**
- データセットが大きい
- コードまたはパッケージに互換性がない

**解決策:**
1. **カーネルを再起動する.**  
   Jupyterの「カーネルを再起動」ボタンを使用してください。
2. **メモリ使用量を確認する.**  
   使用していないアプリケーションを閉じてください。
3. **クラウドプラットフォームでノートブックを実行する.**  
   次を使用してください: [Google Colab](https://colab.research.google.com/) または [Azure Machine Learningのノートブック](https://learn.microsoft.com/azure/machine-learning/how-to-run-jupyter-notebooks).

---

## パフォーマンスの問題

### 8. ノートブックの実行が遅い

**背景:** AIタスクによっては、大量のメモリとCPUが必要です。

**症状:**
- 実行が遅い
- ノートパソコンのファンが大きな音を立てる

**考えられる原因:**
- データセットまたはモデルが大きい
- システムリソースが限られている

**解決策:**
1. **クラウドプラットフォームを使用する.**
   - ノートブックをColabにアップロードするか、Azure Machine Learningのノートブックで実行してください。
2. **データセットのサイズを小さくする.**
   - 練習にはサンプルデータを使用してください。
3. **不要なプログラムを閉じる.**
   - システムRAMの空き容量を増やしてください。

### 9. TensorFlowのノートブックが畳み込み処理で停止したように見える

**背景:** TensorFlowは、CPUでの一部の処理を高速化するために、IntelのoneDNNライブラリを使用できます。これは既定で有効になっており、TensorFlowの起動時に次の文字列で始まる行が出力されます: `oneDNN custom operations are on` 起動時に。

**症状:**
- CPU上で畳み込みニューラルネットワークを実行するセル、たとえば転移学習のレッスンにある `AdversarialCat_TF` ノートブックでVGG16の予測を初めて行うセルの実行に何分もかかり、1つか2つのCPUコアが使用中になる
- 同じセルが別のコンピューターでは数秒で終了する

**考えられる原因:**
- この問題を測定したWindowsコンピューター1台では、既定の設定でTensorFlow 2.22.0を使うとVGG16の初回予測に281秒かかりましたが、oneDNNを無効にすると0.5秒でした。どのプロセッサやTensorFlowのバージョンが影響を受けるかはわからないため、これは必ず適用すべきルールではなく、試してみる方法として考えてください。
- 初回のインポートが遅い、またはモデルのダウンロードがまだ完了していない。これは別の問題です。まずダウンロードが完了するまで待ってください。

**解決策:**
1. **ノートブックを停止し、カーネルを再起動する.**
2. **TensorFlowをインポートする前にoneDNNを無効にする.** 最初のセルに、最初の `import tensorflow`:
   ```python
   import os
   os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"
   ```
   TensorFlowをこのカーネルですでにインポートしている場合、設定は一度しか読み込まれないため、まずカーネルを再起動してください。
3. **ノートブックが通常の速度で動作しているなら、そのままにする.** この2つの設定では計算の順序が異なるため、表示される数値にわずかな違いが生じることがあります。

---

## 教科書ウェブサイトの問題

### 10. 章が読み込まれない

**背景:** オンライン教科書にはレッスンと章が表示されます。

**章が:**
- 例: (Transformers/BERT) 見つからない、または開けない

**既知の問題:**  
- [問題 #303](https://github.com/microsoft/AI-For-Beginners/issues/303):「18 Transformers. BERT. を教科書ウェブサイトで開けません。」ファイル名の誤りが原因です (`READMEtransformers.md` ではなく `README.md`).

**解決策:**
1. **ファイル名の変更ミスを確認する.**  
   貢献者の場合は、章のファイル名が次のようになっていることを確認してください: `README.md`.
2. **ファイルの欠落を報告する.**  
   章の名前とエラーの詳細を記載して、GitHubのissueを作成してください。

---

## 貢献に関する問題

### 11. PRが承認されない、またはビルドに失敗する

**背景:** 貢献内容はテストに合格し、ガイドラインに従う必要があります。

**症状:**
- プルリクエストが却下される
- CI/CDパイプラインでエラーが発生する

**考えられる原因:**
- テストに失敗している
- コーディング規約に従っていない

**解決策:**
1. **貢献ガイドラインを読む.**
   - リポジトリの [CONTRIBUTING.md](https://github.com/microsoft/AI-For-Beginners/blob/main/CONTRIBUTING.md).
2. **プッシュする前にローカルでテストを実行する.**
3. **リンティング規則やフォーマット要件を確認する.**

---

## よくある質問

### 特定のモジュールについて、どこでヘルプを得られますか？
- 各モジュールには通常、専用のREADMEがあります。セットアップや使用方法のヒントは、まずそちらを確認してください。

### バグの報告や機能のリクエストは、どのようにすればよいですか？
- [GitHub Issueを作成する](https://github.com/microsoft/AI-For-Beginners/issues/new) 明確な説明と再現手順を記載してください。

### 一覧にない問題についても、質問できますか？
- はい! まず既存のissueを検索してください。問題が見つからない場合は、新しいissueを作成してください。

---

## ヘルプを得る

- **Issueを確認する:** [GitHub Issues](https://github.com/microsoft/AI-For-Beginners/issues)
- **質問する:** GitHub Discussionsを利用するか、issueを作成してください。
- **コミュニティ:** チャットの利用方法については、リポジトリのリンクを確認してください/フォーラムの選択肢もあります。

---

_最終更新日: 2026-12-12_

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->