# コードの実行方法

このカリキュラムには、実行可能なサンプルや演習が数多く含まれています。これらを実行するには、カリキュラムの一部として提供されているJupyter NotebookでPythonコードを実行できる必要があります。コードを実行する方法はいくつかあります。

## 自分のコンピューターでローカルに実行する

自分のコンピューターでコードをローカルに実行するには、Pythonをインストールする必要があります。おすすめの方法の1つは **[miniconda](https://conda.io/en/latest/miniconda.html)** をインストールすることです。比較的軽量なインストール方法で、さまざまなPython用の `conda` パッケージマネージャーと <strong>仮想環境</strong>.

minicondaをインストールしたら、リポジトリをクローンし、このコースで使用する仮想環境を作成します。

```bash
git clone http://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

> **Windowsに関する注意**: インストール中に環境の作成に失敗し、 `gdk-pixbuf` とともに `UnicodeDecodeError` codecに関するメッセージが表示された場合は、 `gbk` ターミナルでPythonのUTF-8モードを有効にして、もう一度試してください。使用しているターミナルに合った構文を使ってください。
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **コマンド プロンプト (`cmd.exe`) またはAnaconda Prompt:**
>
> ```cmd
> set PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **Git Bashを含むBash:**
>
> ```bash
> export PYTHONUTF8=1
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> 失敗した試行の後に `ai4beg` 環境が残っている場合は、再試行する前にその環境を無効化して削除してください。環境が有効な場合は、まず `conda deactivate` を実行してください。
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Python拡張機能を使ってVisual Studio Codeを利用する

このカリキュラムは、 [Visual Studio Code](http://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) と [Python拡張機能](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste).

> <strong>注意</strong>: リポジトリをクローンしてVS Codeでディレクトリを開くと、Python拡張機能のインストールが自動的に提案されます。また、上記の説明に従ってminicondaもインストールする必要があります。

> <strong>注意</strong>: VS Codeからリポジトリをコンテナーで再度開くよう提案された場合は、ローカルのPythonインストールを使用するため、これを断ってください。 

### ブラウザーでJupyterを使う

自分のコンピューターで、ブラウザーからJupyter環境を使うこともできます。従来型のJupyterとJupyterHubはどちらも、自動補完やコードのハイライト表示などを備えた便利な開発環境を提供します。

Jupyterをローカルで起動するには、コースのディレクトリに移動して、次を実行します。

```bash
jupyter notebook
```
または
```bash
jupyterhub
```
任意の `.ipynb` ファイルに移動して開き、作業を始められます。

### コンテナーで実行する

Pythonをインストールする代わりに、コンテナーでコードを実行する方法もあります。このリポジトリには、このリポジトリ用のコンテナーのビルド方法を示す専用の `.devcontainer` フォルダーが含まれているため、VS Codeではコードをコンテナーで再度開くことができます。そのためにはDockerのインストールが必要で、さらに設定も複雑になるため、より経験豊富なユーザーにおすすめします。

## クラウドで実行する

Pythonをローカルにインストールしたくない場合や、クラウドリソースを利用できる場合は、クラウドでコードを実行するのもよい方法です。いくつかの方法があります。

* を使用する **[GitHub Codespaces](https://github.com/features/codespaces)**, は、GitHub上に作成され、ブラウザー版VS Codeを通じてアクセスできる仮想環境です。Codespacesを利用できる場合は、リポジトリの **Code** ボタンをクリックしてcodespaceを起動すれば、すぐに使い始められます。
* を使用する **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) は、GitHub上のコードを試すための無料のクラウドコンピューティングリソースを提供しています。トップページにはリポジトリをBinderで開くボタンがあります。これをクリックするとBinderのサイトに移動し、基盤となるコンテナーがビルドされ、Jupyterのウェブインターフェースが自動的に起動します。

> <strong>注意</strong>: 不正利用を防ぐため、Binderでは一部のウェブリソースへのアクセスがブロックされています。そのため、モデルや/公開インターネット上のデータセットを取得するコードが動作しない場合があります。回避策を探す必要があるかもしれません。また、Binderが提供するコンピューティングリソースはかなり基本的なものなので、特に後半のより複雑なレッスンでは、学習に時間がかかります。

## GPUを使ってクラウドで実行する

このカリキュラムの後半のレッスンでは、GPUを利用できると大きな効果があります。たとえば、GPUがないとモデルのトレーニングに非常に時間がかかることがあります。特に、次のような方法でクラウドにアクセスできる場合は、いくつかの選択肢があります。 [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)または所属機関を通じて利用できます。

* 作成する [Data Science Virtual Machine](https://docs.microsoft.com/learn/modules/intro-to-azure-data-science-virtual-machine/?WT.mc_id=academic-77998-cacaste) を作成して、Jupyterから接続します。その後、リポジトリをマシンに直接クローンして、学習を始められます。NCシリーズのVMはGPUに対応しています。

> <strong>注意</strong>: Azure for Studentsを含む一部のサブスクリプションでは、初期状態でGPUを利用できません。テクニカルサポートへの問い合わせを通じて、GPUコアの追加を申請する必要がある場合があります。

* 作成する [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) を作成し、そこでNotebook機能を使います。 [この動画](https://azure-for-academics.github.io/quickstart/azureml-papers/) では、Azure MLのNotebookにリポジトリをクローンして使い始める方法を説明しています。

Google Colabも利用できます。無料でGPUをある程度利用でき、Jupyter Notebookをアップロードして1つずつ実行できます。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->