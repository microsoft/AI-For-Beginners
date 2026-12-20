# Foundry Localを使って自分のコンピューターで小規模言語モデルを実行する

ようこそ! この任意の追加レッスンでは、 <strong>言語モデル</strong> (テキストを読み取り、テキストを書き出すプログラム) すべて <strong>自分のコンピューター上で実行する方法を紹介します</strong>. 必須の学習パスでは、アカウントもキーも支払いも不要です。また、同意するまでモデルはダウンロードされません。

モデルに2つの小さなタスクをさせます。まず、架空のコースサポートに関する質問20件を5つのラベルに分類させ、その回答を <strong>採点</strong> するために、シンプルなPythonのルールを使います。次に、小さな読み取り専用の検索関数に質問することで、質問への回答を得ます。 (ある <strong>ツール</strong>) を使って、あるトピックを扱うレッスンを特定します。ごく小さなモデルは間違いをたくさんします。それこそがこのレッスンのポイントです。間違いを測定し、いくつかを手作業で確認して、モデルをどの程度信頼できるかを判断します。

ほかのレッスンはこのレッスンに依存していないので、今は飛ばして、好きなときに戻ってきてもかまいません。

## 学習内容

* Foundry Localとは何か、Python SDKでモデルを実行する方法
<em> モデルに関する情報（ (サイズ、ライセンス、デバイス）を) </em>モデルの* ダウンロードに同意する前に確認する方法
* チャットメッセージを1件送信し、回答、トークン数、処理時間を確認する方法
<em> ラベル付きの質問20件でモデルを採点する方法と、スコアにはその </em>分母* (（パーセンテージだけでなく「20問中6問」）が必要な理由)
* 誤答を1つ手作業で確認し、それがモデルの誤りなのか、議論の余地があるラベルなのか、採点器の問題なのかを判断する方法
* モデルが安全にツールを呼び出す方法：引数を確認し、読み取り専用の関数を実行して、結果をモデルに返す

## Foundry Localとは？

**Foundry Local** は、AIモデルを自分のデバイスで実行するためのMicrosoft製ランタイムです。Pythonの **SDK** (ソフトウェア開発キット。コードからランタイムを利用するためのパッケージ)、一般的なコンピューター向けに用意されたモデルのカタログ、そしてハードウェアの自動利用機能を備えています。CPUはフォールバックとして使われます。各モデルには複数の <em>バリアント</em>. バリアントとは、プロセッサーなど、特定の種類のハードウェア向けにビルドされたモデルです。 (CPU)、グラフィックスカード (GPU) 、またはニューラル処理ユニット (NPU)向けがあります。このレッスンでは常にCPUバリアントを指定するため、すべての学習者が同じ種類の実行を体験できます。

SDKを使うと、モデルは **自分のPythonプログラム内で**, 実行されるため、別のサーバーを起動する必要はありません。Foundry Localにはコマンドラインツールもありますが、 (現在はプレビュー段階) で、任意で使えるローカルWebサーバーもあります。このレッスンではどちらも使いません。

プライバシーは守られますか？Microsoftのドキュメントによると、プロンプトと回答はデバイス上で処理されます。また、Foundry Localはモデルやコンポーネントのダウンロード、および任意の診断のためにネットワークを使用する場合があります。Azureサブスクリプションは必要ありません。ローカルで実行すればテキストを自分のコンピューター上に保てますが、モデルが正確または無害になるわけではありません。実際の用途にモデルを使う前に、「責任ある使用」のセクションを読んでください。

このレッスンで使う用語をいくつか紹介します。

| 用語 | ここでの意味 |
|---|---|
| モデル | テキストを回答に変換する、大きな数値データのファイル |
| エイリアス | カタログ内のモデルの短い名前。たとえば `qwen2.5-0.5b` (の部分は、 `0.5b` 調整可能な数値がおよそ5億個あることを意味します。ホスト型チャットサービスの背後にあるモデルと比べると、ごく小規模です。) |
| トークン | テキストの小さな単位。短い単語や単語の一部に相当します。 |
| 正解ラベル | 正しいと判断した回答 <em>モデルが</em> 質問を見る前に |
| 分母 | スコアの基準となる合計数。「20問中6問」なら、分母は20です |
| ツール | モデルが実行を <em>依頼</em> できる通常の関数 |

## 開始前の準備

| 必要なもの | 詳細 |
|---|---|
| Python | 3.11から3.14まで。固定したSDKが対応を宣言している範囲です。実際のモデルを使ったレッスンはPython 3.13.14で実行し、ユニットテストは範囲内のすべてのバージョンで実行しました。 (「テストした内容とテストしていない内容」を [参照](#what-we-tested-and-what-we-did-not)) |
| ディスク容量 | Pythonパッケージ用に約300 MB、さらに、同意してダウンロードした後にテスト対象のモデル用として822 MB |
| メモリ | 実行時にスクリプトが使用したメモリは、ピーク時で約1.6 GBでした |
| 所要時間 | 数分を見込んでください。実行時、SDKの起動には20～36秒かかり、レッスン全体では97秒かかりました。 (最速のスクリプト実行では) 213秒かかり、 (ノートブックの実行では) コンピューターに負荷がかかっている状態でした |
| アカウント、キー、支払い | いずれも不要 |
| テスト環境 | CPUでモデルを実行した、Windows 11 x64のノートPC (「プラットフォームによる違い」を参照) |

コース用のPython環境をまだ設定していない場合は、まず [コードの実行方法](../../0-course-setup/how-to-run.md).

## インストール

このフォルダーでターミナルを開き、 (`lessons/X-Extras/X2-FoundryLocal`) 次のコマンドで <strong>仮想環境</strong>. を作成します。これはパッケージを格納する専用フォルダーで、このレッスンがほかのPython環境に影響しないようにするものです。

Windowsの場合 (PowerShell):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python --version
pip install -r requirements.txt
```

macOSまたはLinuxの場合 (Windowsのコマンドのみをテストしました):

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
pip install -r requirements.txt
```

`python --version` 3.11から3.14までのバージョンが表示される必要があります。代わりにコースのconda環境を使う場合は、 `python --version` このSDKは古すぎるバージョンや新しすぎるバージョンにはインストールできないため、まずその環境で実行してください。 `pip install -r requirements.txt` 次にSDKとその依存関係をインストールします。インストール手順はこれだけです。Foundry Localのコマンドラインツールをインストールする必要はありません。

スクリプトに必要なものはこれでそろいました。 <strong>ノートブック</strong> を新しい仮想環境から実行するには、その環境にもノートブックカーネルが必要です。次を実行してください。 `pip install ipykernel` その環境で (ノートブックを実行しました `ipykernel` 7.4.0)。または、すでにカーネルが含まれているコースのconda環境を使ってください。

### なぜSDKのバージョンをこのように指定するのですか？

`requirements.txt` には1行だけ記述されています。 `foundry-local-sdk==2.4.1; python_version < "3.15"`.

* **`==2.4.1`** 意図的にバージョンを1つ固定しています。確認に合格した最新バージョンを選びましたが、存在する最新バージョンではありません。2026-12-11時点で、使用したパッケージインデックス上の最新バージョンは2.5.0でした。このフォルダーには含まれていない小規模なツールテストで、 (天気ツールを1回呼び出し、続けてツールの結果を送るリクエストを実行したところ)、2.4.1は結果を使って回答しましたが、2.5.0は同じツール呼び出しをした後、「申し訳ありませんが、そのリクエストには対応できません」と回答しました。このテストは2026-12-11に2.4.1と2.5.0で実行しました。以前に確認した2.2.1、2.3.0、2.3.1、2.4.0でも正しい回答が得られましたが、再テストはしていません。通常のチャットは2.5.0で動作しました。テストしたモデルは非常に小さいもの1つだけなので、より大きなモデルに影響するかどうかはわかりません。また、このレッスンのスクリプト自体は2.5.0で実行していません。そこで2.4.1に固定しています。後で新しいSDKを使う場合は、信頼して使う前にユニットテストとツールの手順をもう一度実行してください。
* **`; python_version < "3.15"`** は <em>マーカー</em>. です。SDK自身のメタデータがPython 3.11から3.14までの対応を示しているため、pipにPython 3.15未満の場合のみこの行を使うよう指示します。Python 3.15では、pipは `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` と表示して何もインストールせず、スクリプトはその後、明確なメッセージを出して停止します。 (「トラブルシューティング」を参照).
* パッケージ名は **`foundry-local-sdk`**. という名前のパッケージは、 `foundry-local` (を含まず、 `-sdk`) このSDKではないため、インストールしないでください。

### インストールの確認 (モデルはダウンロードされません)

```powershell
python foundry_local_labeller.py --list
```

これはFoundry Localを起動し、このレッスンで使用できるモデルを表示しますが、モデルはダウンロードしません。実行時の初回起動には20～36秒かかりました。リストは意図的に絞り込まれています。ライセンスが `apache-2.0` または `mit`で、CPUバリアントがあり、チャットまたはコーディング用のテキストモデルであることが条件です。

*2026-12-11の実行例。Windows 11 x64のノートPC、Python 3.13.14、SDK 2.4.1 (抜粋：実際の `--list` コマンド出力から3行を抜き出し、ほかの行は省略):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
28 chat models have a CPU variant with licence apache-2.0 or mit (smallest first):
  ...
  qwen2.5-0.5b                      822 MB  downloaded=no   tool calling=yes
  ...
```

各行には、エイリアス、ダウンロードサイズ、SDKが検索対象のフォルダー内にモデルを見つけたかどうか、カタログ上でそのモデルがツール呼び出しに対応しているかどうかが表示されます。最後の項目は公開元の主張であって証明ではありません。そのため、このレッスンでは「モデルにツールを呼び出させる」のセクションで、実際に一往復させて確認します。テストしたのは (`downloaded`)のみです。ほかの行は、自分のカタログでどのようなモデルが提供されているかを確認できるように表示しています。 `qwen2.5-0.5b`。

ここでは `downloaded=no` このコンピューターにはすでにモデルがあったにもかかわらず、この表示が出ました。スクリプトにモデルの保存場所を伝えていなかったためです。「ダウンロード前に確認」と「トラブルシューティング」で理由を説明します。

## ダウンロード前に確認

モデルは大きなファイルなので、レッスンが知らないうちにダウンロードしてはいけません。このレッスンでは決してダウンロードしません。モデルがない場合、スクリプトはまず情報を表示して停止し、を追加した場合に限ってダウンロードします。 `--consent-download` (ノートブック内で変更する場合は、 `I_CONSENT_TO_DOWNLOAD` を `True`).

| 状況 | 動作 |
|---|---|
| モデルがすでにコンピューターにある | ダウンロードは不要で、レッスンは続行します |
| モデルがなく、同意していない | スクリプトは情報を表示し、何もダウンロードされなかったことを伝えて、終了コード2で停止します |
| モデルがなく、を追加した `--consent-download` | スクリプトはダウンロードを行い、10パーセントごとに1行を表示してから続行します |

表示される情報は、エイリアス、正確なバリアント、デバイス、ダウンロードサイズ、ライセンス、ファイルが保存されるフォルダーです。SDKの既定のモデルフォルダーが空だったコンピューターでの実行結果を示します。

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b
```

*2026-12-11の実行例。Windows 11 x64のノートPC、Python 3.13.14、SDK 2.4.1、エイリアス qwen2.5-0.5b (実際の出力、終了コード2、ダウンロードなし):*

```text
Python 3.13.14, foundry-local-sdk 2.4.1
System prompt: built-in
== Model ==
  alias: qwen2.5-0.5b
  variant: qwen2.5-0.5b-instruct-generic-cpu:4
  task: chat-completion
  device: CPU
  execution_provider: CPUExecutionProvider
  size_mb: 822
  licence: apache-2.0
  publisher: Microsoft
  cached: False
  supports_tool_calling: True
This model is not downloaded yet.
  alias:    qwen2.5-0.5b
  variant:  qwen2.5-0.5b-instruct-generic-cpu:4
  device:   CPU
  download: 822 MB
  licence:  apache-2.0
  stored in: the SDK's default model cache folder
Nothing has been downloaded. To agree to the download, run again with --consent-download.
```

同意する前に、これらの情報を確認してください。ディスク容量が十分にあり、利用してもよいネットワーク接続であることを確認し、モデルのライセンスを読んでください。表示されたライセンスは公開元の主張なので、モデルを使って何かを作る前に、実際のライセンスを確認してください。同意するには：

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --consent-download
```

使用したコンピューターにはすでにモデルがあったため、ダウンロード自体は実行しておらず、実際のダウンロード出力はありません。判定ロジックは、模擬モデルを使ったユニットテストで確認しています。

すでにFoundry Localのコマンドラインツールでモデルをダウンロードしている場合、SDKがツールとは異なるフォルダーを参照することがあります。私たちのコンピューターでもそうでした。SDKは `cached: False` と表示しましたが、 `--cache-dir <folder with your downloaded models>`を追加すると変わりました。コマンドラインツールの `foundry cache location` には、そのフォルダーが表示されます。

## ✍️ 例： [Foundry Localで質問にラベルを付け、ツールを呼び出す](X2-FoundryLocal.ipynb)

を開き、 [X2-FoundryLocal.ipynb](X2-FoundryLocal.ipynb) ノートブックをセルごとに実行します。カーネルには、 (実行環境のPython) を実行した `pip install -r requirements.txt`を選択します。ノートブックでは各手順を説明しながら進み、実際の実行結果も保存されているため、結果を比較できます。を変更しない限り、モデルはダウンロードされません。 `I_CONSENT_TO_DOWNLOAD`.

ターミナルを使いたい場合は、このフォルダーから同じレッスンをスクリプトとして実行できます。

```powershell
python foundry_local_labeller.py --alias qwen2.5-0.5b --cache-dir <folder with your downloaded models>
```

| オプション | 動作 |
|---|---|
| `--alias` | 使用するモデルのエイリアス。必須で、既定値はありません。 `qwen2.5-0.5b` は、私たちが <em>テストした</em>, エイリアスであり、推奨ではありません |
| `--list` | このレッスンで使用できるモデルを一覧表示して終了します |
| `--cache-dir` | ダウンロード済みモデルを格納するフォルダー。省略するとSDKの既定のフォルダーを使います |
| `--consent-download` | モデルがない場合にダウンロードすることに同意します |
| `--system-prompt-file` | 組み込みのシステムプロンプトの代わりに、テキストファイルに記述した独自のシステムプロンプトを使います |
| `--limit N` | 先頭からN件の質問だけを使います。この場合、スコアの分母はNになります |
| `--skip-tool` | ツールとの往復をスキップします |
| `--results-json` | 生の回答、所要時間、スコアをJSONファイルに書き込みます |
| `--questions` | 別のラベル付き質問ファイルを使用します |

スクリプトは、正常に完了した場合は0、何か失敗した場合は1、実行をスキップした場合は2で終了します (たとえば、カタログにないエイリアスや、ダウンロードされておらず、同意も得られていないモデルなどです).

`qwen2.5-0.5b` は旧世代のごく小さなモデルです。新しい小型モデルのほうが良い結果を出すかもしれませんが、ほかのモデルはテストしていません。また、新しいモデルを使うには、それぞれダウンロードするかどうかの判断と検証が必要です。

以下の出力は、スクリプトとノートブックを実行して得られたものです。すべて実際の結果で、「抜粋」と記された箇所以外は編集していません。

> **2026-12-11の実行例、Windows 11 x64ノートPC (Intel Core Ultra 9 285H、メモリ63 GB。モデルはCPUで実行されました。他のプログラムと共有され、実行時は負荷が高い状態でした)、Python 3.13.14、 `foundry-local-sdk` 2.4.1、エイリアス `qwen2.5-0.5b`.** モデルはすでにこのコンピューターにあり、私たちはそれを指すように設定しました `--cache-dir` を指定しました。実行時間は異なります。

## 1回のチャット補完

1回の <strong>チャット補完</strong> とは、質問と回答が1組あることです。スクリプトはモデルをメモリに読み込み (ノートブックでの実行では9.2秒) パーセプトロンを1文で説明するように求めます。低速なコンピューターで長い文章を待たずに済むよう、回答は最大80トークンに制限しています。

*2026-12-11の実行例、SDK 2.4.1、エイリアス `qwen2.5-0.5b` (スクリプトの実行、抜粋):*

```text
== One chat completion ==
  prompt: Explain what a perceptron is in one sentence.
  answer: 'A perceptron is an algorithm used for binary classification tasks where the goal is to learn a linear decision boundary that can separate different classes of data points into two or more groups based on their features. The perceptron uses a set of weights and a bias term to adjust its position along the feature space until it reaches a solution that separates all positive examples from negative ones. This process iterates through multiple iterations'
  14.50 s, tokens: 40 prompt + 80 completion, finish: length
```

注目点：

* 回答は文の途中で終わっています。 `finish: length` は、モデルではなく80トークンの上限によって回答が終わったことを示しています。 `finish: stop` なら、モデルが自力で回答を終えたことになります。
* 私たちは *1つの* 文を求めましたが、いくつも返ってきました。小型モデルは長さの指示を無視することがよくあります。
* 流暢さは正確さと同じではありません。「二値分類」とは2つのクラスを意味しますが、回答は「2つ以上のグループ」と述べています。滑らかな文章に誤りが隠れていることがあるため、このレッスンの残りでは読みやすさを信頼するのではなく、回答を採点します。
<em> 温度は0です。つまり、モデルは次のトークンとして最も確率の高いものを常に選ぶため、同じ質問には同じ回答が返るはずです。そのため、結果は </em>再現可能*. になります。ただし、正しい結果になるとは限りません。

## 質問にラベルを付け、回答を採点する

`support_questions.json` には20個の <strong>架空の</strong> 質問が含まれています。このコースを受講する人が尋ねそうな質問ですが、実際の受講者データは使っていません。それぞれに正解ラベルがあります。ラベルは5種類 (`setup`, `notebook`, `concept`, `ethics` あり `other`) 、各ラベルにつき質問が4つあります。常に <em>同じ</em> ラベルを推測するプログラムでも20問中4問正解し、ランダムに推測した場合も平均では (5問に1問)正解します。モデルが役に立つ処理をしていることを示すには、この数値を上回る必要があります。

この <strong>システムプロンプト</strong> は、各質問の前にモデルが読む指示です。以下が組み込みのプロンプトです。

```text
You sort questions from learners of an AI course into exactly one label.
Labels:
setup - installing or configuring software, environments, kernels, hardware or cloud workspaces
notebook - a problem or question about running a specific lesson notebook
concept - a question about how an AI idea works
ethics - fairness, privacy, responsibility, or safe and honest use of AI
other - anything else about the course itself
Reply with the label only: one lowercase word and nothing else.
```

各質問は、モデルに `Question: <the question>` 続けて `Label:`送られます。毎回新しいチャットセッションを使うため、ある質問が別の質問を見ることはありません。各回答は最大16トークンです。

モデルの返答は常にきれいな単語1つとは限らないため、採点器は厳密で単純な方法を使います。 `normalise_answer` は先頭と末尾の空白を削除し、回答を小文字にして、最初に続く <strong>アルファベット列</strong>. を残します。つまり、 `Setup.` と `**Setup**` は `setup`になり、 `I think this is about ethics` は `i`になります。これはラベルではありません。回答が空、または5つのラベルのいずれでもない場合は、 <strong>無効</strong>. と数えます。これは不正解であり、20問の合計にも含まれます。このルールに異論があるかもしれません。これは <em>私たちが</em> 定めたルールであり、異なるルールならスコアも変わります。

`score_labels` は正規化した回答と正解ラベルを比較します。正解数、合計数 (つまり分母)、無効回答数、および <strong>混同行列</strong>: を返します。行は正解ラベル、列は回答ラベルに対応し、正解は対角線上に並びます。20問の割合は実際以上に精密に見えるため、パーセンテージは表示しません。

*2026-12-11の実行例、SDK 2.4.1、エイリアス `qwen2.5-0.5b` (組み込みプロンプトを使ったスクリプトの実行、抜粋):*

```text
== Labelling 20 questions ==
  q01 expected=setup    raw='setup'        3.56 s
  q02 expected=notebook raw='notebook'     2.53 s
  q03 expected=concept  raw='ethics'       3.32 s
  q04 expected=ethics   raw='ethics'       3.78 s
  q05 expected=other    raw='notebook'     3.65 s
  q06 expected=setup    raw='notebook'     3.81 s
  q07 expected=notebook raw='notebook'     3.11 s
  q08 expected=concept  raw='activation'   4.49 s
  q09 expected=ethics   raw='notebook'     3.85 s
  q10 expected=other    raw='notebook'     3.38 s
  q11 expected=setup    raw='notebook'     3.64 s
  q12 expected=notebook raw='ethics'       3.29 s
  q13 expected=concept  raw='convolutions' 3.44 s
  q14 expected=ethics   raw='ethics'       4.21 s
  q15 expected=other    raw='notebook'     2.81 s
  q16 expected=setup    raw='ethics'       2.63 s
  q17 expected=notebook raw='setup'        3.09 s
  q18 expected=concept  raw='ethics'       4.23 s
  q19 expected=ethics   raw='ethics'       4.21 s
  q20 expected=other    raw='language'     3.20 s

Score: 6 of 20 correct; 3 of 20 answers were empty or not one of the five labels
expected \ predicted     setup notebook  concept   ethics    other  invalid
setup                        1        2        0        1        0        0
notebook                     1        2        0        1        0        0
concept                      0        0        0        2        0        2
ethics                       0        1        0        3        0        0
other                        0        3        0        0        0        1
Timing: 20 calls, 70.21 s in total (median 3.5 s, slowest 4.49 s); 2636 prompt + 37 completion tokens
```

読み取り方：

* モデルは **20問中6問** 正解しました。常に1つのラベルを推測した場合は20問中4問です。2問多く正解したことは、 <strong>良い分類器の</strong> 証拠にはなりません。20問しかないため、回答が1つか2つ変わるだけで結果が変わります。
* モデルは <strong>一度も</strong> 「or」と答えず、 `concept` または `other`と答えませんでした。回答のうち `notebook` 8回は「or」、 `ethics` 7回は「and」で、この2語だけで15問に回答しました。
* 20問中3問の回答は <strong>無効</strong>: `activation`, `convolutions` で、 `language` 質問からそのまま拾った単語であり、ラベルではありません。
* 回答は短く (20問すべての回答を合わせて生成トークンは37個)でしたが、呼び出しのたびに指示と質問が再送信されます。そのため、プロンプトトークンは2636個になっています。
* 所要時間は、共有されていて負荷の高いコンピューターでのものです。このスクリプトの実行では同じ20問に70.21秒、ノートブックでは84.74秒かかりました。ノートブックでも同じ20個の生の回答が得られました。

### 1回のプロンプト変更についての正直な報告

最初の実行後、プロンプトに **1つ** 変更を加えて試しました。最後の行を `Reply with the label only: one lowercase word and nothing else.`から `Reply with exactly one of these five words and nothing else: setup, notebook, concept, ethics, other.` 変更しました。実施したすべての実行結果は次のとおりです。

| 実行 (スクリプトまたはノートブック) | プロンプト | 正解数 | 無効回答数 | 20回の呼び出しにかかった時間 |
|---|---|---|---|---|
| スクリプト | 組み込み | 20問中6問 | 20問中3問 | 70.21秒 |
| ノートブック | 組み込み | 20問中6問 | 20問中3問 | 84.74秒 |
| スクリプト | 最後の行を変更 | 20問中7問 | 20問中4問 | 47.83秒 |

* 変更した行によって、 **20個の回答のうち15個が変わりました** (正規化後に同じだったのはわずか5個だけでした)が、スコアは1問分 (20問中6問から7問へ) 上がり、無効回答数は3問から4問になりました。20問中1問分のスコア変化は進歩ではなく、ばらつきです。
* モデルの苦手な点も変わりました。組み込みプロンプトでは `concept` 「or」 `other`とは一度も答えませんでした。変更後の行では `setup` 「and」 `notebook`.
<em> このプロンプトを編集したのは、同じ20問に対するモデルの誤りを </em>読んだ* 後だったため、20問中7問という結果は、変更後のプロンプトが新しい質問にどう答えるかを示す <strong>公正な推定ではありません</strong> 。質問とプロンプトの作成者も同じです。これらの数値はすべて、ベンチマークではなく授業での演習結果として扱ってください。

## 誤りを1つ手作業で確認する

スコアだけでは、 <em>なぜ</em> 回答が間違っていたかはわかりません。そこでスクリプトは、正解と数えなかった質問をすべて、生の回答とともに一覧にしてラベリングを終えます。 (上記の実行では20問中14問)が該当します。いくつか自分で読んでみましょう。以下では、そのうち1つを手順を追って確認します。

*2026-12-11の実行例、SDK 2.4.1、エイリアス `qwen2.5-0.5b` (スクリプトの実行、抜粋：14件のうち2件):*

```text
Questions to review by hand (14 of 20):
  q03 expected=concept got=ethics raw='ethics'
      What is the difference between overfitting and underfitting?
  q17 expected=notebook got=setup raw='setup'
      The kernel keeps restarting when I run the cell that loads the images in the Transfer Learning notebook. What can I change in that cell?
```

**q17の検討例**

1. **質問を読む.** 特定のレッスンノートブックと、その中のセルを指定しています。プロンプトでは `notebook` を「特定のレッスンノートブックの実行に関する問題または質問」と定義しているため、正解ラベルはプロンプトに沿っています。
2. **プロンプトにあるほかの定義を読む.** `setup` は「ソフトウェア、環境、カーネル、ハードウェア、またはクラウドの作業環境のインストールや設定」です。ここには <em>カーネル</em>, が挙げられています。画像の読み込み中にカーネルが再起動を繰り返すのはメモリの問題かもしれず、ハードウェアに関する問題です。プロンプトはどちらの解釈も示しています。
3. **判定する.** これは <strong>議論の余地がある正解ラベル</strong> であり、ラベルの定義も重複しています。明らかなモデルの誤りではありません。別の人が合理的に `setup`.
4. **判断することもできます。.** 記載どおりの正解ラベルを維持してください。モデルの回答を見た後でラベルを変更すると、不適切な理由でスコアが上がってしまいます。ラベルや定義を変更するなら、 <em>実行する</em> 前に行い、その後20問すべてを採点し直してください。

**すべての誤りがこれと同じわけではありません。.** q03「過学習と未学習の違いは何ですか？」を読んでみましょう。この質問の回答は `ethics`でした。この質問をどう読んでも `ethics` が正解になるため、こちらは明白なモデルの誤りです。誤りを種類別に整理すると、スコアだけの場合より多くのことがわかります。さらに、q17の正解ラベルが `setup`なら、最初の実行のスコアは20問中6問ではなく7問になります。議論の余地があるラベル1つで1問分スコアが動くことから、20問だけではわかることがいかに少ないかがわかります。

## モデルにツールを呼び出させる

「 <strong>ツール</strong> (は「 <em>関数呼び出し</em>) とも呼ばれ、モデルがあなたのコードに実行を依頼できる通常のPython関数です。モデル自身が何かを実行することはありません。ツール名と引数を記述し、 <strong>実行するかどうかは</strong> あなたのコードが判断します。このレッスンのツールは `lookup_lesson(topic)`です。意図的に小さく、安全に作られています。 `foundry_local_labeller.py`内に記述された表だけを読み取り、ファイルを開いたり、ネットワークを使ったりせず、レッスンのタイトルとパス、または `error`.

処理の往復は4つの手順で行われます。

```text
1. Your code asks the model: "Which lesson in the course covers the perceptron? Use the tool to find it."
2. The model replies with a tool call: the name lookup_lesson and the arguments {"topic":"perceptron"}.
3. Your code checks the name and the arguments, runs lookup_lesson, and sends the result back.
4. The model writes its final answer from the result.
```

**モデルから渡される引数を決して信用しない.** 引数はテキストとして渡されます。テキストは空、長すぎる、型が違う、あるいはJSONですらない場合があります。 `run_tool_call` は、検索を実行する <em>前に</em> ツール名と引数を確認します。キーは正確に1つで、値は1～60文字の文字列でなければなりません。以下の呼び出しは私たちが作成したもので、 `topic`モデルの出力ではありません (。):

*2026-12-11の実行例、SDK 2.4.1 (ノートブックでの実行。このブロックではモデルを使用しません):*

```text
valid          -> {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
empty topic    -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
61 characters  -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
wrong type     -> {'error': 'bad arguments: topic must be a string of 1 to 60 characters'}
extra key      -> {'error': 'bad arguments: arguments must be an object with exactly one key, "topic"'}
not JSON       -> {'error': 'bad arguments: arguments are not valid JSON'}
unknown tool   -> {'error': "unknown tool: 'delete_everything'"}
```

次に、モデルを使った実際の往復処理を見てみましょう。最初の手順を <em>強制</em> するために `ToolChoice.REQUIRED`を指定し、デモで必ずツール呼び出しが表示されるようにします。

*2026-12-11の実行例、SDK 2.4.1、エイリアス `qwen2.5-0.5b` (スクリプトの実行):*

```text
== Tool round trip ==
  question:    Which lesson in the course covers the perceptron? Use the tool to find it.
  tool call:   {'name': 'lookup_lesson', 'arguments': '{"topic":"perceptron"}'}
  tool result: {'title': 'Perceptron', 'path': 'lessons/3-NeuralNetworks/03-Perceptron/README.md'}
  final text:  'The lesson that covers the perceptron is titled "Perceptron" and can be found in the course path "lessons/3-NeuralNetworks/03-Perceptron/". This lesson explains the basics of neural networks and how they can be used to solve problems like the perceptron problem.'
  tool_call: 10.15 s, tokens: 248 prompt + 35 completion
  final_answer: 10.16 s, tokens: 281 prompt + 63 completion
  answer mentions the lesson folder or path from the tool result: True
```

注目点：

* **往復処理は成功しました。.** モデルが `{"topic":"perceptron"}`を記述し、私たちのコードが検証して検索を実行し、その結果をモデルに返しました。最初の手順を強制したため、この実行からはモデルが自発的にツールを使おうとしたかどうかはわかりません。その点はテストしていません。
* **最終的な文章をツールの結果と照らし合わせる.** 最初の文はタイトルと一致し、 `Perceptron` フォルダーにも合っています `lessons/3-NeuralNetworks/03-Perceptron/` (モデルはファイル名を省略しました `README.md`)。2文目は <strong>ツール</strong> から得られたものではありません。ツールが返したのはタイトルとパスだけです。モデルが付け加えたもので、内容もあまりありません。ツールの結果が回答の一部を裏付けても、回答全体を裏付けるとは限りません。
* **`True` 最終行の内容は弱い確認にすぎません。.** 回答にレッスンのフォルダー名またはパスが含まれていることしか示しません。回答中のすべての主張が裏付けられているとは示していません。

## 演習

各演習ではノートブック、スクリプト、このフォルダーだけを使い、追加のダウンロードは必要ありません。

1. **誤りを1つ手作業で確認する.** 誤りの一覧から、次のもの以外の質問を1つ選びます。 <em>該当しない</em> q17を選びます。質問、正解ラベル、生の回答、そして次のどれに当たるかを書き留めてください。 <em>モデルの誤り</em>, <em>議論の余地がある正解ラベル</em>, <em>採点器が厳しすぎる</em> または <em>プロンプトが不明瞭</em>. 「議論の余地がある正解ラベル」を選んだ場合は、どのラベルを付けるか、その理由を述べてください。記入例：

   ```text
   Question:
   Gold label:
   Raw answer:
   Verdict (model error / arguable gold label / scorer too strict / prompt unclear):
   Why:
   What I would change before the next run:
   ```

2. **ベースラインを上回る?** モデルのスコアを「常に1つのラベルを推測する」場合の20問中4問と比較してください。20問だけで、この差に意味があると言えるでしょうか？判断するには何を調べる必要がありますか？
3. **プロンプトを変更し、公平に確認する.** システムプロンプトを自分のテキストファイルにコピーし、文言を変更して、スクリプトを実行し、 `--system-prompt-file`。試した文言をすべて記録してください。この20問を見ながら文言を調整すると、新しいスコアは公平な推定値ではなくなります。実行する前に正解ラベル付きの新しい質問を5～10問作成し、分母とともに両方のスコアを報告してください。 <strong>新しい</strong> 正解ラベル付きの質問を <em>前に</em> 実行し、分母とともに両方のスコアを報告してください。
4. **ツールに新しい単語を教える.** このツールはまだ「neuron」という単語を知らないため、 `lookup_lesson("neuron")` エラーを返します。 `foundry_local_labeller.py`に `"neuron"` の Perceptron エントリのキーワードに `LESSONS` を追加し、 `lookup_lesson("neuron")` Perceptron のレッスンが返されるようになったことを確認してください。次に、このフォルダーからユニットテストを実行します。 `python -m unittest discover -s tests`。SDKもモデルも必要ありません。最後に、キーワードを大文字で始まる形に変更して、もう一度テストを実行してください。どのテストが失敗しますか。また、なぜ検索も失敗するのでしょうか？ `"Neuron"` を大文字で始まる形に変更して、もう一度テストを実行してください。どのテストが失敗しますか。また、なぜ検索も失敗するのでしょうか？ (ヒント：検索では、比較する前にトピックを小文字に変換します。)

## 責任ある利用

* **5億のパラメーターを持つモデルは、優れた分類器ではありません.** 上記のスコアはその証拠です。また、これはプロンプトと同じ著者が作成した架空の質問20問に対するスコアでもあるため、ベンチマークではなく授業での演習として扱ってください。このようなモデルを、実在の人に関する判断（実際の学習者のメッセージを含む）に使わないでください。
* **ツールを呼び出した後も、モデルの出力を確認する.** 「モデルにツールを呼び出させる」の最終テキストには、ツールが返していない主張が含まれています。回答を繰り返す前に、ツールの結果と照らし合わせてください。
* **架空のデータ、または同意を得たデータを使う.** 適切な権利があり、テキストがどこに送られるか把握していない限り、実際の学習者のメッセージ、個人データ、機密情報をモデルに貼り付けないでください。ローカルで実行すれば、 <em>モデルは</em> コンピューター上で動作します。このレッスンでは、SDKに必須ではないテレメトリを送信しないよう指示していますが、ネットワークトラフィックを検査していないため、何もコンピューターの外に送信されないとは保証できません。モデルのダウンロードにはネットワークを使用します。
* **ツールに安全策を設ける.** モデルが送信する内容を検証し、必要なものだけを公開してください。人の承認がない限りツールは読み取り専用にし、実行内容を記録してください。 `lookup_lesson` 固定テーブルを参照するだけで、それ以外のことはしません。
* **ライセンスを確認する.** このレッスンでは、メタデータに `apache-2.0` または `mit`と記載されているモデルのみを受け入れます。メタデータは発行元の主張なので、モデルを利用する前にライセンスを確認してください。
* **測定内容を明示する.** スコアは必ず分母、モデル、SDKのバージョン、プロンプトとともに報告し、エラーを確認した後でプロンプトを変更したかどうかも明記してください。

## トラブルシューティング

以下は新しいことを試すときによくあることで、あなたの側に間違いがあるわけではありません。

| 表示される内容 | 発生する理由 | 対処方法 |
|---|---|---|
| `SKIPPED: Python 3.15 is not supported by the pinned SDK (it needs Python 3.11 to 3.14).` または pip に次のように表示される `Ignoring foundry-local-sdk: markers 'python_version < "3.15"' don't match your environment` | お使いのPythonがSDKの対応バージョン範囲より新しい | Python 3.11～3.14で新しい仮想環境を作成し、再度インストールしてください |
| `SKIPPED: foundry-local-sdk is not installed. Run: pip install -r requirements.txt` | コードを実行している環境にSDKがありません。ノートブックの場合、それはターミナルではなくカーネルの環境です | その環境に要件をインストールして、カーネルを再起動してください |
| `SKIPPED: alias 'no-such-model' is not in the live catalogue (try --list)` | エイリアスの入力ミス、またはカタログにそのエイリアスがない | を実行して `--list` エイリアスをコピーしてください。モデルはダウンロードされていません |
| `This model is not downloaded yet ... Nothing has been downloaded.` | これは同意を求める手順であり、エラーではありません | に同意するか、 `--consent-download`を選んで次の行を読んでください |
| `cached: False` または `downloaded=no`を選択したものの、モデルはすでにダウンロード済み | SDKがモデルの保存先とは別のフォルダーを検索しました | を追加し、 `--cache-dir <folder with your downloaded models>` (をノートブックで設定してください `CACHE_DIR`) |
| を変更した `CACHE_DIR` のに、ノートブックで何も変わらない | SDKはすでにこのカーネルで実行されており、最初の設定を保持しています | カーネルを再起動し、先頭からセルを実行し直してください |
| 初回起動が遅い、または実行全体に数分かかる | 私たちの実行ではSDKの起動に20～36秒かかり、コンピューターが混雑しているとさらに遅くなります | しばらく待ち、不要なプログラムを閉じてください。私たちの実行では、スクリプトはピーク時に約1.6 GBのメモリを使用しました |
| 回答が文の途中で止まり、 `finish: length` | と表示される | トークン上限に達しました `max_output_tokens`を増やすか、そのまま受け入れてください。ラベル付けの手順では意図的にそうしています |
| スコアがここにある例と異なる | 別のSDKバージョン、モデルファイル、ハードウェア、またはプロンプトを使うと、異なる回答になります | 数値を比較する際は、 *分母も確認し、*, 正確なスコアではなく、間違いの種類を比較してください |
| SDKを自分でアップグレードすると、ツールの手順で「申し訳ありませんが、そのリクエストには対応できません。」と返される | 小規模なツールテストでSDK 2.5.0を使った際に確認した現象です (「このSDKの特定バージョンを使う理由」を参照してください) | 固定バージョンに戻すか、新しいバージョンを信頼する前にツールの手順とユニットテストを再実行してください |
| ツールの手順が、 `multi-call assistant turn` (を含むエラーで停止する `FAILED: FoundryLocalException: ...`) | モデルは1つの回答で2つのツール呼び出しを要求しましたが、 `ask_with_tool` は最初の呼び出しに対する結果だけを返し、SDKはすべての呼び出しに結果を求めます。このレッスンの3回の実行では、この現象は確認されませんでした (スクリプトを2回、ノートブックを1回実行) | でその手順をスキップするか、 `--skip-tool`を変更して `ask_with_tool` すべての呼び出しに回答してください。呼び出しIDごとに1つの `ToolResultItem` を、同じフォローアップリクエストに含めてください |

## プラットフォームによる違い

Microsoftのドキュメントによると、Foundry LocalはWindows、macOS (Appleシリコン搭載機) およびLinuxをサポートしています。 **このレッスンは、CPUでモデルを実行するWindows 11 x64のノートPCで実施しました。.** このノートPCにはグラフィックスプロセッサ (GPU) とニューラル処理ユニット (NPU)も搭載されていますが、使用しませんでした。macOSやLinuxでは実行していないため、固定したSDKがそこでインストールできるか、同じエイリアスとCPUバリアントがカタログにあるかはわかりません。 `--list` を実行して、お使いのコンピューターで利用できるものを確認してください。エイリアスが見つからない場合、スクリプトは明確なメッセージを表示して停止し、何もダウンロードしません。

このレッスンでは、意図的にモデルの **CPUバリアント** を使用し、すべての学習者が同じ種類の実行を行えるようにしています。カタログにはGPUやNPUのバリアントもある場合があります。これらはテストしていないため、より高速だったり、異なる動作をしたりする可能性があります。仮想環境の作成や有効化に使うコマンドは、WindowsとmacOSまたはLinuxで異なります (インストールを参照してください)。ダウンロードしたモデルの既定の保存先フォルダーはシステムによって異なるため、 `--cache-dir` すでにダウンロード済みのモデルをスクリプトが見つけられない場合に追加してください。

## テストしたこと、テストしていないこと

| 項目 | 方法 | 状況 |
|---|---|---|
| スコア計算、検索ツール、引数チェック、回答の正規化、同意の判断 | 偽のモデルを使用したユニットテスト62件。SDKもモデルも不要： `python -W error -m unittest discover -s tests`、Python 3.13.14 | 実施 |
| 対応範囲内の他のバージョンで、同じ62件のユニットテストを実行 | SDKがない環境で、Windows 11 x64、Python 3.11.18、3.12.16、3.14.10、3.15.2を使い、同じコマンドを実行 (テストにSDKは不要) | 実施 |
| Python 3.14へのSDKのインストール | Python 3.14.10の新しい仮想環境で、 `pip install -r requirements.txt` をインストールし、 `foundry-local-sdk` 2.4.1と `onnxruntime` 1.31.0をインストールして、どちらもインポートできました。そこでの62件のテストも合格しました。モデルは読み込んでいません | 実施 (スモークテスト) |
| 実際のモデルを使ったチャット補完、20問のラベル付け、ツールの往復処理 | スクリプト、Windows 11 x64、CPU、Python 3.13.14、SDK 2.4.1、 `qwen2.5-0.5b` (プロンプトを変更した1回を含む2回の実行) | 実施 |
| ノートブック | モデルがコンピューターにある状態で、新しいカーネルから最初から最後まで1回実行 | 実施 |
| 同意を求める分岐 | SDKの既定フォルダーにモデルがないコンピューターでスクリプトを実行 | 実施 |
| スキップのメッセージ | 存在しないエイリアス (Python 3.13.14) およびPython 3.15.2 (SDKなしでのpipのドライランとスクリプトの実行) | 実施 |
| ダウンロードそのもの | | <strong>未実施</strong> (モデルはすでにコンピューターにありました) |
| Python 3.11、3.12、3.14で実際のモデルを使ったスクリプトの実行、および3.11と3.12へのSDKのインストール | | <strong>未実施</strong> |
| macOS、Linux、GPUおよびNPUのバリアント | | <strong>未実施</strong> |
| 以外のモデル、ならびにモデル自身にツールを選ばせること `qwen2.5-0.5b`; モデル自身にツールを選ばせること | | <strong>未実施</strong> |
| このフォルダーには含まれない、SDK 2.4.1と2.5.0での小規模なツールテスト | 天気ツールを1回呼び出した後、結果を返す2回目のリクエスト：Windows 11 x64、CPU、Python 3.13.14、 `qwen2.5-0.5b` | 実施 |
| このレッスン独自のスクリプトを使ったSDK 2.5.0 | | <strong>未実施</strong> (「このSDKの特定バージョンを使う理由」を参照してください) |

## 次に進むには

ホスト型モデルを試したい場合は、 [Microsoft Foundryの追加教材](../X3-Foundry/README.md)を参照してください。この方法にはAzureのサブスクリプションが必要で、費用がかかる場合があります。このレッスンはそれに依存しません。ローカルモデルが文をベクトルに変換する方法を知りたい場合は、 [埋め込みの追加教材](../X4-Embeddings/README.md).

## このフォルダー内のファイル

| ファイル | 内容 |
|---|---|
| `README.md` | このレッスン |
| `X2-FoundryLocal.ipynb` | 実際の実行結果を1回分保存したノートブック |
| `foundry_local_labeller.py` | 補助コードとコマンドラインスクリプト：スコア計算、検索ツール、Foundry Localアダプター |
| `support_questions.json` | 正解ラベル付きの架空の質問20問 |
| `requirements.txt` | 固定バージョンのSDK |
| `tests/test_scorer.py` | オフラインのユニットテスト |

## 参考資料

* [Foundry Localとは？](https://learn.microsoft.com/azure/foundry-local/what-is-foundry-local)
* [Foundry Localを使い始める](https://learn.microsoft.com/azure/foundry-local/get-started)
* [Foundry Local SDKリファレンス](https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-current)
* [Foundry Local CLIリファレンス](https://learn.microsoft.com/azure/foundry-local/reference/reference-cli) (コマンドラインツールはプレビュー版です)
* [GitHub上のFoundry Local](https://github.com/microsoft/foundry-local)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->