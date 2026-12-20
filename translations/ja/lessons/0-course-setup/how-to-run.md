# コードの実行方法

このカリキュラムには、実行できるサンプルや演習が数多く含まれています。これらを実行するには、カリキュラムの一部として提供されているJupyter NotebookでPythonコードを実行できる環境が必要です。コードを実行する方法はいくつかあります。

## コンピューター上でローカルに実行する

コンピューター上でコードをローカルに実行するには、Pythonをインストールする必要があります。おすすめの方法のひとつは、 **[miniconda](https://conda.io/en/latest/miniconda.html)** をインストールすることです。これは比較的軽量なインストール方法で、 `conda` さまざまなPython向けのパッケージマネージャーと <strong>仮想環境</strong>.

をサポートしています。minicondaをインストールしたら、リポジトリをクローンし、このコースで使用する仮想環境を作成します。

```bash
git clone https://github.com/microsoft/ai-for-beginners
cd ai-for-beginners
conda env create --name ai4beg --file .devcontainer/environment.yml
conda activate ai4beg
```

このコースでは、NumPy 1.26、SciPy 1.13、pandas 2.2.2とともにTensorFlow 2.21を使用します。 `environment.yml` ファイルではPython 3.12が指定されていますが、Binder環境では3.11が使用されます。独自の環境を作成する場合は、指定されたパッケージ一式をまとめてインストールできるよう、Python 3.11または3.12を使用してください。

一部のレッスンは、異なるバージョンのTensorFlowまたはPyTorch向けに作成されており、その旨がREADMEまたはノートブックに記載されているものもあります。追加パッケージをインストールする前に、そのような注意書きを確認してください。レッスンで異なるバージョンが必要な場合は、 `ai4beg`.

> **Windowsに関する注意**: 環境の作成時に `gdk-pixbuf` をインストールしているとき、 `UnicodeDecodeError` という記載のある `gbk` codecが原因で失敗する場合は、ターミナルでPythonのUTF-8モードを有効にして、もう一度試してください。使用しているターミナルに合った構文を使います。
>
> **PowerShell:**
>
> ```powershell
> $env:PYTHONUTF8 = "1"
> conda env create --name ai4beg --file .devcontainer/environment.yml
> ```
>
> **コマンドプロンプト (`cmd.exe`) またはAnaconda Prompt:**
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
> 失敗した試行によって `ai4beg` 環境が残っている場合は、再試行する前にその環境を無効化して削除してください。環境が有効な場合は、まず `conda deactivate` を実行してください。
>
> ```text
> conda deactivate
> conda env remove --name ai4beg
> ```

### Python Extensionを使ったVisual Studio Codeの使用

カリキュラムを [Visual Studio Code](https://code.visualstudio.com/?WT.mc_id=academic-77998-cacaste) と [Python extension](https://marketplace.visualstudio.com/items?itemName=ms-python.python&WT.mc_id=academic-77998-cacaste) および [Jupyter extension](https://marketplace.visualstudio.com/items?itemName=ms-toolsai.jupyter).

で開き、ノートブックを開いて <strong>カーネルの選択</strong> を右上隅でクリックし、
使用する `ai4beg` 環境を選択します。カーネルとは、ノートブックの
セルを実行するPythonプロセスです。適切なカーネルを選択すると、インストール済みのパッケージを使えるようになります。
環境が表示されない場合は、 [VS Codeのノートブックガイド](https://code.visualstudio.com/docs/datascience/jupyter-notebooks) を参照してください。

> <strong>注意</strong>: VS Codeからリポジトリをコンテナー内で再度開くよう提案された場合は、ローカルのPythonインストールを使うため、提案を断ってください。 

### ブラウザーでJupyterを使う

自分のコンピューター上で、ブラウザーからJupyter NotebookまたはJupyterLabを使うこともできます。
どちらも、ノートブックのセルを編集して実行できる対話型の環境を提供します。

Jupyterをローカルで起動するには、環境を有効にして `conda activate ai4beg`から、コースのディレクトリに移動し、次のコマンドを実行します。

```bash
jupyter notebook
```
または
```bash
jupyter lab
```
その後、任意の `.ipynb` ファイルに移動して開き、作業を始めることができます。

サンプルを確認するときは、新しいカーネルで上から順にセルを実行してください。以前の出力を見ても、現在のコードが実行できるかどうかはわかりません。実行前にコードを確認し、信頼できないソースのノートブックやダウンロードしたモデルは開かないでください。

> <strong>コントリビューター向け</strong>: ノートブックをテストして結果を記録する方法については、 [ノートブック実行ガイド](../../etc/notebook-tests/README.md).

### コンテナーで実行する

Pythonをインストールする代わりに、コンテナー内でコードを実行する方法もあります。このリポジトリには、このリポジトリ用のコンテナーのビルド方法を指定する `.devcontainer` フォルダーが用意されているため、VS Codeではコードをコンテナー内で再度開くことができます。そのためにはDockerのインストールが必要で、手順もやや複雑になるため、より経験のあるユーザーにおすすめします。

## クラウドで実行する

Pythonをローカルにインストールしたくない場合や、クラウドリソースを利用できる場合は、クラウドでコードを実行するのもよい方法です。実行する方法はいくつかあります。

* 次を使用する **[GitHub Codespaces](https://github.com/features/codespaces)**, GitHub上に作成され、ブラウザー版のVS Codeからアクセスできる仮想環境です。Codespacesを利用できる場合は、リポジトリの **Code** ボタンをクリックしてcodespaceを起動するだけで、すぐに作業を始められます。
* 次を使用する **[Binder](https://mybinder.org/v2/gh/microsoft/ai-for-beginners/HEAD)**. [Binder](https://mybinder.org) は、GitHub上のコードを試したい人向けに、クラウドで無料のコンピューティングリソースを提供しています。トップページにリポジトリをBinderで開くボタンがあり、クリックするとBinderのサイトが開きます。そこで基盤となるコンテナーがビルドされ、JupyterのWebインターフェースが自動的に起動します。

> <strong>注意</strong>: Binderでは一部のWebリソースへのアクセスがブロックされるため、モデルやデータセットをダウンロードするノートブックは動作しない場合があります。制限を回避しようとせず、互換性のあるローカル環境か、利用可能なクラウドサービスを使ってください。また、Binderのコンピューティングリソースは限られているため、後半のレッスンでは学習に時間がかかることがあります。

## GPUを使ってクラウドで実行する

このカリキュラムの後半にあるレッスンの一部は、GPUを使うと大幅に効率が上がります。たとえば、モデルの学習はGPUがないと非常に時間がかかることがあります。特に、次のサービスや所属機関を通じてクラウドを利用できる場合は、いくつかの選択肢があります。 [Azure for Students](https://azure.microsoft.com/free/students/?WT.mc_id=academic-77998-cacaste)または所属機関を通じて利用できます。

* 次を作成する [Data Science Virtual Machine](https://azure.microsoft.com/products/virtual-machines/data-science-virtual-machines/?WT.mc_id=academic-77998-cacaste) を作成し、Jupyterから接続します。その後、リポジトリをマシンに直接クローンして、学習を始められます。NCシリーズのVMはGPUに対応しています。

> <strong>注意</strong>: Azure for Studentsを含む一部のサブスクリプションでは、初期状態でGPUを利用できません。テクニカルサポートに問い合わせて、GPUコアの追加を申請する必要がある場合があります。

* 次を作成する [Azure Machine Learning Workspace](https://azure.microsoft.com/services/machine-learning/?WT.mc_id=academic-77998-cacaste) を作成し、そこでNotebook機能を使用します。 [この動画](https://azure-for-academics.github.io/quickstart/azureml-papers/) では、リポジトリをAzure MLのノートブックにクローンして使い始める方法を紹介しています。

無料のGPUサポートが一部含まれるGoogle Colabを使い、Jupyter Notebookをアップロードして1つずつ実行することもできます。

**GPUを利用する前に**

* GPUの利用可否は、ハードウェア、サービスのクォータ、サブスクリプションによって異なります。料金を確認し、クラウドコンピューティングは使い終わったら停止してください。
* TensorFlow 2.11以降は、ネイティブのWindows上でCUDA GPUを使用できません。WSL2またはLinuxを使うか、CPUで実行してください。
* お使いのプラットフォームに応じて、 [TensorFlowのインストールガイド](https://www.tensorflow.org/install/pip) または [PyTorchのインストールセレクター](https://pytorch.org/get-started/locally/) を参照してください。CUDAパッケージのバージョンを混在させないでください。

## 任意：言語モデルの追加機能

Jupyterを実行する場所と、言語モデルを実行する場所は別々に選べます。Azureアカウント、サブスクリプション、モデルAPIキーがなくても、自分のコンピューターでコアコースに取り組めます。レッスンと並行して言語モデルを試したい場合は、次の2つの追加機能を任意で利用できます。 [Foundry Local](../X-Extras/X2-FoundryLocal/README.md) はコンピューター上でモデルを実行し、 [Microsoft Foundry](../X-Extras/X3-Foundry/README.md) は自身のAzureサブスクリプションにデプロイしたモデルを使用します。料金が発生する場合があります。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->