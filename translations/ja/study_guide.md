# 学習ガイド

このガイドでは、AI for Beginnersコースの学習計画を立てる方法を紹介します。どこから始めるか、各レッスンで何をするか、どのくらい時間を見積もるか、次の段階に進む準備ができたかを判断する方法がわかります。レッスンの代わりとなるものではありません。各レッスンのページとノートブックが、常に正確な情報源です。

リンク確認：このガイドのリンクは2026年12月11日に確認しました。

関連ページ： [コースのREADME](./README.md)、 [トラブルシューティングガイド](./troubleshoot.md)、および [セットアップガイド](./lessons/0-course-setup/setup.md).

## 目次

- [自分に合った進め方を選ぶ](#choose-your-path)
- [始める前に](#before-you-begin)
- [学習の進め方](#learning-path)
- [学習のヒント](#study-tips)
- [学習を続ける](#keep-learning)
- [よくある問題](#common-problems)

## 自分に合った進め方を選ぶ

自分に最も当てはまる行を選んでください。進め方はいつでも変更できます。

| あなたの状況 | ここから始める | その後 |
| -- | -- | -- |
| AIを学ぶのは初めて | [レッスン1](./lessons/1-Intro/README.md)を行い、その後 [学習の進め方](#learning-path) に沿って順番に進めます | 一度に1つのレッスンに取り組みます。クイズを受け、各レッスンでノートブックを1つ実行してください。 |
| 時間があまりない | 以下の [短縮コース](#fast-track) を進めます | 後で、飛ばしたレッスンに戻ってください。 |
| 機械学習にはすでに慣れている | [MLをすでに知っていますか？](#already-know-ml) 以下を | 知っているレッスンはざっと確認しましょう。初めて見るノートブックがあれば、そこで立ち止まって取り組んでください。 |
| GPUもクラウドアカウントもない | [GPUもクラウドアカウントもない](#no-gpu-no-cloud-account) 以下を | ローカル環境から始めましょう。始めるのにアカウントは必要ありません。 |
| TensorFlowとPyTorchで迷っている | [TensorFlowとPyTorch、どちらにする？](#tensorflow-or-pytorch) 以下を | どちらか一方を選び、使い続けましょう。 |
| ホスト型言語モデルに興味がある | [ローカルモデルとホスト型モデル](#local-or-hosted-ai-models) 以下を | まずはコアレッスンを終えましょう。ホスト型モデルは任意です。 |

### AIを学ぶのは初めて

1. このガイドの [始める前に](#before-you-begin) のセクションを読んでください。
2. 任意の準備運動として、 [初心者向けのサンプル](./examples/README.md) があります。短い単独のプログラムです。必要なPythonのバージョンは、そのページで確認してください。コースのノートブックにはPython 3.11または3.12が必要です。
3. レッスン1から [学習の進め方](#learning-path) に沿って進めてください。コースは週に約2レッスン、全12週間の予定ですが、もっとゆっくり進めてもかまいません。

### 短縮コース

この順序では、ニューラルネットワークの基礎、画像認識、テキスト、言語モデル、倫理という一連の流れに沿って学びます。記号論理のレッスン、独自のフレームワークを作るレッスン、後半の画像認識レッスンは省略します。

| 順序 | レッスン | 短縮コースに含める理由 |
| -- | -- | -- |
| 1 | [レッスン1：AIの概要と歴史](./lessons/1-Intro/README.md) | 以降のすべてに必要な用語を学べます。 |
| 2 | [レッスン3：パーセプトロン](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | 初めての学習可能なモデルです。 |
| 3 | [レッスン5：フレームワークの概要と過学習](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | 選択したフレームワークと過学習について学びます。 |
| 4 | [レッスン7：畳み込みニューラルネットワーク](./lessons/4-ComputerVision/07-ConvNets/README.md) | 現代の画像モデルを支える中心的な考え方です。 |
| 5 | [レッスン8：事前学習済みネットワークと転移学習](./lessons/4-ComputerVision/08-TransferLearning/README.md) | 既存のモデルの再利用は、多くのプロジェクトの出発点です。 |
| 6 | [レッスン13：テキスト表現](./lessons/5-NLP/13-TextRep/README.md) | テキストを数値に変換する方法です。 |
| 7 | [レッスン14：埋め込み表現](./lessons/5-NLP/14-Embeddings/README.md) | 単語をベクトルとして表します。 |
| 8 | [レッスン16：リカレントニューラルネットワーク](./lessons/5-NLP/16-RNN/README.md) | 系列を扱うモデルです。 |
| 9 | [レッスン18：Transformer](./lessons/5-NLP/18-Transformers/README.md) | 現在の言語モデルを支えるアーキテクチャです。 |
| 10 | [レッスン20：事前学習済み大規模言語モデル](./lessons/5-NLP/20-LangModels/README.md) | 事前学習済み言語モデルを使います。 |
| 11 | [レッスン24：AI倫理と責任あるAI](./lessons/7-Ethics/README.md) | これは飛ばさないでください。 |

ラボを除く全体の所要時間の目安は約12～21時間です。見積もりの説明は、 [始める前に](#before-you-begin).

### MLをすでに知っていますか？

コースの途中から始めてもかまいません。レッスンはセクションIIIの考え方を前提としています (ニューラルネットワーク)そのため、まずレッスン3～5に目を通してください。レッスン5ではフレームワークのノートブックを紹介しているので、コースで使われるTensorFlowまたはPyTorchのスタイルをすぐに把握できます。

| 目標 | ここから始める | 補足 |
| -- | -- | -- |
| コンピュータビジョン | [レッスン7：畳み込みニューラルネットワーク](./lessons/4-ComputerVision/07-ConvNets/README.md) | レッスン6ではOpenCVによる画像処理を扱います。OpenCVを使ったことがなければ、取り組んでください。 |
| 自然言語処理 | [レッスン13：テキスト表現](./lessons/5-NLP/13-TextRep/README.md) | まず [NLPセクションのREADME](./lessons/5-NLP/README.md) を読んでください。ライブラリに関する注意点が記載されています。 |
| 言語モデル | [レッスン18：Transformer](./lessons/5-NLP/18-Transformers/README.md)を行い、その後 [レッスン20](./lessons/5-NLP/20-LangModels/README.md) | レッスン14とレッスン16は、理解を深めるのに役立ちます。 |
| 強化学習、遺伝的アルゴリズム、またはエージェント | [セクションVI](./lessons/6-Other/21-GeneticAlgorithms/README.md) | これらのレッスンは、他のレッスンとはほぼ独立しています。 |

### GPUもクラウドアカウントもない

コース全体を自分のコンピューターで学べます。 [コードの実行方法](./lessons/0-course-setup/how-to-run.md) のページによると、Azureアカウント、サブスクリプション、モデルAPIキーがなくても進められます。

- 初めのレッスンから始めましょう。小さなサンプルを使います。
- 後半の画像認識とNLPのレッスンでは、より大きなモデルを学習させます。レッスン本文では、一部のタスクは「CPUでは簡単に解決できない」と述べられています (レッスン8)また、NLPセクションのREADMEでは、大規模モデルにはGPUを推奨しています。学習に時間がかかる場合は、小さな設定を使うか (「 [学習のヒント](#study-tips)) 」を参照するか、ノートブックに保存された出力を読み、実行し直すのは避けましょう。
- ネイティブのWindows環境では、TensorFlow 2.11以降はCUDA GPUをサポートしていません。コード実行方法のページでは、WSL2、Linux、またはCPUでの実行を提案しています。
- Binderでは一部のウェブアクセスがブロックされるため、データセットやモデルをダウンロードするノートブックが失敗することがあります。
- Google Colabなど無料でGPUを利用できる選択肢もありますが、学習を始めるのに必要ではありません。

### TensorFlowとPyTorch、どちらにする？

ほとんどのレッスンには、両方のバージョンのノートブックがあります。レッスン5では、好みのフレームワークを選び、対応するノートブックだけに取り組めばよいと説明しています。ただし、ノートブックにも理論が含まれているため、少なくとも一方のバージョンは最後まで読んでください。

| レッスン | 用意されているもの |
| -- | -- |
| 2, 3, 4, 6, 21 | PyTorch版とTensorFlow版の区別はありません。これらのノートブックでは、どちらのフレームワークもインポートしません。 |
| 5 | PyTorch、Kerasを使用したTensorFlow (低レベル)、およびKerasの (高レベル). |
| 7, 9, 10, 12, 13, 14, 15, 16, 17, 18, 22 | PyTorchのノートブックとTensorFlowのノートブックが1つずつあります。 |
| 8 | PyTorchとTensorFlowによる転移学習。「Adversarial Cat」ノートブックはTensorFlowのみです。 |
| 11 | 内容の異なるノートブックが2つあります。TensorFlow版では、素朴なタイル方式とKerasでのバウンディングボックス回帰を扱います。PyTorch版ではIoU、非極大値抑制、Average Precisionを実装し、事前学習済み検出器を実行します。両方読みましょう。 |
| 19 | TensorFlowのみ。 |
| 20 | PyTorchのみ。 |
| 23, 24 | フレームワークは使いません。レッスン23ではNetLogoを使います。レッスン24は読解です。 |

何かをインストールする前に、レッスンのページを確認してください。たとえばNLPのレッスンには、PyTorch用とTensorFlow用のノートブックで別々のrequirementsファイルがあります。また、TensorFlowによる固有表現認識のノートブックでは、あらかじめKaggleからデータセットをダウンロードする必要があります。

### ローカルAIモデルとホスト型AIモデル

これは [コースのREADME](./README.md).

| | ローカルで利用 (ここから始める) | ホスト型で利用 (任意) |
| -- | -- | -- |
| モデルの実行場所 | 自分のコンピューター | 自分のMicrosoft Foundryプロジェクト |
| 必要なもの | Azureアカウント、サブスクリプション、APIキーは不要 | AzureサブスクリプションとMicrosoft Entra IDでのサインイン |
| 費用 | 自分のハードウェア | 利用料がかかる場合があります |
| モデルの管理者 | あなた | サービス提供元。公開されたスケジュールに従ってモデルを廃止します。 |

コアレッスンではホスト型の利用は必要ありません。レッスン20のサンプルノートブックではモデルをローカルで実行します。ホスト型モデルのレッスンは任意です： [MAI画像モデルのラボ](./lessons/4-ComputerVision/X1-MAIVision/README.md) ではAzureアカウントが必要で、画像ごとに料金がかかります。また、稼働中のサービスでの動作確認はされていません。ホスト型モデルを試す場合は、まず [廃止スケジュール](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule) を確認し、現在のモデルについてレッスンを参照してください。

## 始める前に

### 知っておくべきこと

- **Pythonの基礎.** 変数、ループ、関数、リストを含む短いスクリプトを読める必要があります。専門家である必要はありません。
- **学校で習う程度の数学.** 平均、簡単な確率、グラフの考え方があれば始められます。勾配降下法など、残りの内容はレッスンで順に説明します。
- **好奇心.** コードを変更して、何が起きるかを確かめます。

このコースでは高度な数学は教えません。READMEでは、そのための教科書を紹介しています。

### コンピューターをセットアップする

1. 「 [このカリキュラムを始める](./lessons/0-course-setup/setup.md).
2. に従って、 [コードの実行方法](./lessons/0-course-setup/how-to-run.md)を進めてください。ローカルで実行する場合はminicondaを使い、次の名前の環境を作成します： `ai4beg`.
3. Python 3.11または3.12を使ってください。 [トラブルシューティングガイド](./troubleshoot.md) によると、固定されたバージョンのKeras、TensorFlow、Gensimは、これより古いバージョンや新しいバージョンのPythonにはインストールできません。
4. コード実行方法のページで推奨されているように、互換性のないレッスンの依存関係は別々の環境に分けてください。

まだ何もインストールしたくない場合は、GitHubでレッスンを読み、ノートブックに保存された出力を確認できます。

### このガイドでのレベルの意味

各レッスンにレベル表示はありません。このガイドでは、学習計画の参考として3つのラベルを使います：

| ラベル | 意味 |
| -- | -- |
| 初級 | 主に読解と小さなコード変更です。ノートパソコンで素早く実行できます。 |
| 中級 | モデルを学習させるか、大きめのデータセットを扱います。待ち時間が発生することがあります。 |
| 上級 | 追加のライブラリや大容量のダウンロードが必要で、GPUがあると大いに役立ちます。 |

### 所要時間の目安について

このガイドの所要時間はすべて計画の目安であり、確約ではありません。レッスンの読解量とノートブックの数に基づく幅のある見積もりです。以下を前提としています：

- レッスンページを読み、クイズに取り組む：20～40分。
- ノートブックを1つ進める：45～90分。
- ラボ：1～3時間追加。

セットアップ、データセットやモデルのダウンロード、長時間の学習は含みません。所要時間は使用するハードウェアによって異なります。

### クイズ

各レッスンには講義前クイズと講義後クイズがあります。どちらも成績への影響は小さいものです。最初のクイズでトピックの予習をし、2つ目で内容の記憶を定着させます。すべてのクイズは [オンラインクイズアプリ](https://ff-quizzes.netlify.app/)にあり、各レッスンから対応するクイズに移動できます。また、 `etc/quiz-app` フォルダーから [コースのREADME](./README.md#quizzes) の説明に従って、クイズアプリをローカルで実行することもできます。

### 費用がかかるもの

- コアコースは自分のコンピューターで学べるため、有料サービスは必要ありません。
- ホスト型モデルを使う進め方は任意ですが、Azureサブスクリプションに料金が請求される場合があります。MAI画像ラボは画像ごとに料金がかかります。
- クラウドGPUマシン (たとえばAzure仮想マシン) も課金対象となる場合があります。料金を確認し、使い終わったらマシンを停止してください。

## 学習の進め方

この進め方はコースの各セクションに沿っています。各表の「取り組む内容」には、レッスンのフォルダーにあるアクティビティを記載しています。 <strong>任意</strong> または <strong>追加</strong> と記された項目は省略できます。

すべてのレッスンで、 [独学の手順](./lessons/0-course-setup/setup.md) に沿って進めるとよいでしょう：

1. 講義前のクイズに回答する。
2. レッスンのページを読む。
3. ノートブックを実行し、その中の課題に挑戦する。
4. 講義後のクイズに回答する。
5. ラボまたは課題があれば取り組む。

### ステージ1：基礎 (レッスン1と2)

**目標:** AIとは何か、どのように発展してきたか、そして記号AIが知識をどのように表現するかを理解する。

**事前準備:** レッスン1を読むための準備は不要です。レッスン2にはノートブックがあるため、先に [セットアップ](#set-up-your-computer) を済ませてください。

| 順序 | レッスン | 取り組む内容 | フレームワーク | 所要時間の目安 |
| -- | -- | -- | -- | -- |
| 1 | [AIの紹介と歴史](./lessons/1-Intro/README.md) | クイズ、読書、課題。課題 (は任意): [Game Jam](./lessons/1-Intro/assignment.md)、短いエッセイ。 | なし | 20～40分、エッセイにはさらに約1時間 |
| 2 | [知識表現とエキスパートシステム](./lessons/2-Symbolic/README.md) | クイズ、読書。ノートブック： [動物](./lessons/2-Symbolic/Animals.ipynb) (エキスパートシステム), [家族オントロジー](./lessons/2-Symbolic/FamilyOntology.ipynb), [概念グラフ](./lessons/2-Symbolic/MSConceptGraph.ipynb)。課題 (は任意): [オントロジーを構築する](./lessons/2-Symbolic/assignment.md). | なし | 3つのノートブックすべてで2～4時間 |

**チェックポイント.** 次に進む前に、次のことができるようになっていること：

- 弱いAIと強いAIの違いを説明し、チューリングテストについて述べる。
- AIにおけるトップダウンアプローチとボトムアップアプローチを区別する。
- エキスパートシステムにおける前向き推論と後ろ向き推論の違いを説明する。
- オントロジーとは何かを説明し、簡単な例を挙げる。

### ステージ2：ニューラルネットワーク (レッスン3～5)

**目標:** ニューラルネットワークを手作業で構築し、フレームワークを使うとどれほど簡単になるかを確認する。過学習を見分ける方法を学ぶ。

**事前準備:** コンピューターでPythonとJupyterが動作していること。TensorFlowかPyTorchを今選んでください。

| 順序 | レッスン | 取り組む内容 | フレームワーク | 所要時間の目安 |
| -- | -- | -- | -- | -- |
| 3 | [パーセプトロン](./lessons/3-NeuralNetworks/03-Perceptron/README.md) | クイズ、読書、 [Perceptron notebook](./lessons/3-NeuralNetworks/03-Perceptron/Perceptron.ipynb)。ラボ： [多クラス分類](./lessons/3-NeuralNetworks/03-Perceptron/lab/README.md). | ノートブック1つ | 1～2時間、ラボはさらに1～3時間 |
| 4 | [多層パーセプトロンと独自フレームワークの作成](./lessons/3-NeuralNetworks/04-OwnFramework/README.md) | クイズ、読書、 [OwnFramework notebook](./lessons/3-NeuralNetworks/04-OwnFramework/OwnFramework.ipynb)。ラボ： [独自フレームワークでMNISTを扱う](./lessons/3-NeuralNetworks/04-OwnFramework/lab/README.md). | ノートブック1つ | 1～2時間、ラボはさらに1～3時間 |
| 5 | [フレームワークの紹介と過学習](./lessons/3-NeuralNetworks/05-Frameworks/README.md) | クイズ、読書。次のいずれか： [PyTorch](./lessons/3-NeuralNetworks/05-Frameworks/IntroPyTorch.ipynb), [Kerasを使ったTensorFlow](./lessons/3-NeuralNetworks/05-Frameworks/IntroKerasTF.ipynb)または [Keras (高水準)](./lessons/3-NeuralNetworks/05-Frameworks/IntroKeras.ipynb)。ラボ： [PyTorchまたはTensorFlowで分類する](./lessons/3-NeuralNetworks/05-Frameworks/lab/README.md). | PyTorch、TensorFlow、Keras | 1.5～3時間、ラボはさらに1～3時間 |

この [セクション概要](./lessons/3-NeuralNetworks/README.md) ではニューロンのモデルを紹介します。早く進めたい場合、レッスン5では低水準のノートブックを省略し、高水準のノートブックに直接進んでもよいとされています。

**チェックポイント.** 次に進む前に、次のことができるようになっていること：

- 人工ニューロンを入力、重み、活性化関数として説明する。
- 勾配降下法と誤差逆伝播法が何をするのか、自分の言葉で説明する。
- MNISTの数字でモデルを訓練し、その精度を報告する。
- 過学習を検出する方法を説明し、それを軽減する方法を1つ挙げる。

### ステージ3：コンピュータービジョン (レッスン6～12と追加教材)

**目標:** 画像を扱う：画像を処理、分類、生成し、物体を検出し、ピクセルにラベルを付ける。

**事前準備:** ステージ2のチェックポイントの内容を無理なく理解していること。このステージのノートブックのいくつかでは、データセットや事前学習済みモデルをダウンロードします。

| 順序 | レッスン | 取り組む内容 | フレームワーク | 所要時間の目安 |
| -- | -- | -- | -- | -- |
| 6 | [コンピュータービジョン入門。OpenCV](./lessons/4-ComputerVision/06-IntroCV/README.md) | [OpenCV notebook](./lessons/4-ComputerVision/06-IntroCV/OpenCV.ipynb)。ラボ： [オプティカルフローで動きを検出する](./lessons/4-ComputerVision/06-IntroCV/lab/README.md). | OpenCV | 1～2時間、ラボはさらに1～3時間 |
| 7 | [畳み込みニューラルネットワーク](./lessons/4-ComputerVision/07-ConvNets/README.md) | ノートブック1つ： [PyTorch](./lessons/4-ComputerVision/07-ConvNets/ConvNetsPyTorch.ipynb) または [TensorFlow](./lessons/4-ComputerVision/07-ConvNets/ConvNetsTF.ipynb)。読書： [CNNアーキテクチャ](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md)。ラボ： [ペットの顔](./lessons/4-ComputerVision/07-ConvNets/lab/README.md). | PyTorch、TensorFlow | 1～2時間、ラボはさらに1～3時間 |
| 8 | [事前学習済みネットワークと転移学習](./lessons/4-ComputerVision/08-TransferLearning/README.md) | ノートブック1つ： [PyTorch](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningPyTorch.ipynb) または [TensorFlow](./lessons/4-ComputerVision/08-TransferLearning/TransferLearningTF.ipynb)。読書： [訓練のコツ](./lessons/4-ComputerVision/08-TransferLearning/TrainingTricks.md)。追加教材： [敵対的な猫](./lessons/4-ComputerVision/08-TransferLearning/AdversarialCat_TF.ipynb) (TensorFlow)。ラボ： [Oxford pets](./lessons/4-ComputerVision/08-TransferLearning/lab/README.md). | PyTorch、TensorFlow | 1.5～3時間、ラボはさらに1～3時間 |
| 9 | [オートエンコーダーとVAE](./lessons/4-ComputerVision/09-Autoencoders/README.md) | ノートブック1つ： [PyTorch](./lessons/4-ComputerVision/09-Autoencoders/AutoEncodersPyTorch.ipynb) または [TensorFlow](./lessons/4-ComputerVision/09-Autoencoders/AutoencodersTF.ipynb)。課題はTensorFlowノートブックの最後にあるタスクです。 | PyTorch、TensorFlow | 1～2時間 |
| 10 | [敵対的生成ネットワークとスタイル転送](./lessons/4-ComputerVision/10-GANs/README.md) | ノートブック1つ： [PyTorch](./lessons/4-ComputerVision/10-GANs/GANPyTorch.ipynb) または [TensorFlow](./lessons/4-ComputerVision/10-GANs/GANTF.ipynb)。任意： [スタイル転送](./lessons/4-ComputerVision/10-GANs/StyleTransfer.ipynb). | PyTorch、TensorFlow | 1.5～3時間 |
| 11 | [物体検出](./lessons/4-ComputerVision/11-ObjectDetection/README.md) | 2つのノートブックでは、それぞれ異なる内容を学びます： [PyTorch](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetectionPyTorch.ipynb) と [TensorFlow](./lessons/4-ComputerVision/11-ObjectDetection/ObjectDetection.ipynb)。ラボ： [頭部検出](./lessons/4-ComputerVision/11-ObjectDetection/lab/README.md). | PyTorch、TensorFlow | ノートブック1つにつき1～2時間、ラボはさらに1～3時間 |
| 12 | [セマンティックセグメンテーション。U-Net](./lessons/4-ComputerVision/12-Segmentation/README.md) | ノートブック1つ： [PyTorch](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationPytorch.ipynb) または [TensorFlow](./lessons/4-ComputerVision/12-Segmentation/SemanticSegmentationTF.ipynb)。ラボ： [身体のセグメンテーション](./lessons/4-ComputerVision/12-Segmentation/lab/README.md)。Kaggleから手動でデータセットをダウンロードする必要があります。 | PyTorch、TensorFlow | 1～2時間、ラボはさらに1～3時間 |
| 任意 | [MAI画像モデルで画像を生成・編集する](./lessons/4-ComputerVision/X1-MAIVision/README.md) | [MAI notebook](./lessons/4-ComputerVision/X1-MAIVision/MAIImageFoundry.ipynb)ホスト型。Azureアカウントが必要で、画像ごとに料金がかかり、ライブ検証はされていません。現在のモデルについてはレッスンを参照してください。 | ホスト型モデル | 1～2時間、Azureのセットアップ時間を除く |
| 追加 | [マルチモーダルネットワーク、CLIP、VQGAN](./lessons/X-Extras/X1-MultiModal/README.md) | [CLIP notebook](./lessons/X-Extras/X1-MultiModal/Clip.ipynb). | レッスンを参照 | 1～2時間 |

このステージの注記：

- レッスン15では、 [Gensimを使ったWord2VecとFastTextの訓練](./lessons/5-NLP/15-LanguageModeling/Embeddings-Gensim.ipynb)も扱います。独自のベクトルを訓練し、ニュース分類器で比較します。 [別個の要件ファイル](../../lessons/5-NLP/15-LanguageModeling/requirements-gensim.txt) をPython 3.11または3.12と併用してください。
- この [レッスン9のREADME](./lessons/4-ComputerVision/09-Autoencoders/README.md) には、TensorFlowノートブックのVAEセクションではKeras 3がサポートしていないレガシーAPIを使っていると書かれており、代わりにKerasの例が案内されています。
- この [レッスン11のREADME](./lessons/4-ComputerVision/11-ObjectDetection/README.md) では、YOLOの記事は歴史的な内容とされています。考え方を学ぶために読んでください。
- MAIラボでは画像を生成・編集します。分類や検出は行わないため、レッスン7～12の代わりにはなりません。

**チェックポイント.** 次に進む前に、次のことができるようになっていること：

- OpenCVで画像を読み込み、簡単なフィルターや処理を適用する。
- 畳み込みネットワークのフィルターが何をするか、またピラミッド型アーキテクチャとは何かを説明する。
- 転移学習について説明し、事前学習済みネットワークを特徴抽出器として使う。
- 生成器と識別器が互いに競い合いながら学習する仕組みを説明する。
- IoUと非極大値抑制を定義し、セグメンテーションによって検出に何が加わるかを説明する。

### ステージ4：自然言語処理 (レッスン13～20)

**目標:** テキストを数値に変換し、単語埋め込みを学んだ後、リカレントネットワークからトランスフォーマーや言語モデルへ進む。

**事前準備:** 何かをインストールする前に、 [NLPセクションのREADME](./lessons/5-NLP/README.md) を読んでください。ライブラリの注意点とGPUメモリのヒントが説明されています。また、各レッスンの要件ファイルは古いものであり、そのままインストールすべきではないと記載されています。

| 順序 | レッスン | 取り組む内容 | フレームワーク | 所要時間の目安 |
| -- | -- | -- | -- | -- |
| 13 | [テキスト表現。BoWとTF-IDF](./lessons/5-NLP/13-TextRep/README.md) | ノートブック1つ： [PyTorch](./lessons/5-NLP/13-TextRep/TextRepresentationPyTorch.ipynb) または [TensorFlow](./lessons/5-NLP/13-TextRep/TextRepresentationTF.ipynb)。課題： [ノートブック](./lessons/5-NLP/13-TextRep/assignment.md). | PyTorch、TensorFlow | 1～2時間 |
| 14 | [埋め込み。Word2VecとGloVe](./lessons/5-NLP/14-Embeddings/README.md) | ノートブック1つ： [PyTorch](./lessons/5-NLP/14-Embeddings/EmbeddingsPyTorch.ipynb) または [TensorFlow](./lessons/5-NLP/14-Embeddings/EmbeddingsTF.ipynb)。課題： [ノートブック](./lessons/5-NLP/14-Embeddings/assignment.md). | PyTorch、TensorFlow | 1～2時間 |
| 15 | [言語モデリング](./lessons/5-NLP/15-LanguageModeling/README.md) | CBoWノートブック1つ： [PyTorch](./lessons/5-NLP/15-LanguageModeling/CBoW-PyTorch.ipynb) または [TensorFlow](./lessons/5-NLP/15-LanguageModeling/CBoW-TF.ipynb)。ラボ： [skip-gramモデルを訓練する](./lessons/5-NLP/15-LanguageModeling/lab/README.md). | PyTorch、TensorFlow | 1～2時間、ラボはさらに1～3時間 |
| 16 | [リカレントニューラルネットワーク](./lessons/5-NLP/16-RNN/README.md) | ノートブック1つ： [PyTorch](./lessons/5-NLP/16-RNN/RNNPyTorch.ipynb) または [TensorFlow](./lessons/5-NLP/16-RNN/RNNTF.ipynb)。課題： [ノートブック](./lessons/5-NLP/16-RNN/assignment.md). | PyTorch、TensorFlow | 1～2時間 |
| 17 | [生成リカレントネットワーク](./lessons/5-NLP/17-GenerativeNetworks/README.md) | ノートブック1つ： [PyTorch](./lessons/5-NLP/17-GenerativeNetworks/GenerativePyTorch.ipynb) または [TensorFlow](./lessons/5-NLP/17-GenerativeNetworks/GenerativeTF.ipynb)。ラボ： [単語レベルのテキスト生成](./lessons/5-NLP/17-GenerativeNetworks/lab/README.md). | PyTorch、TensorFlow | 1～2時間、ラボはさらに1～3時間 |
| 18 | [トランスフォーマーとBERT](./lessons/5-NLP/18-Transformers/README.md) | ノートブック1つ： [PyTorch](./lessons/5-NLP/18-Transformers/TransformersPyTorch.ipynb) または [TensorFlow](./lessons/5-NLP/18-Transformers/TransformersTF.ipynb)。課題： [レッスンを参照](./lessons/5-NLP/18-Transformers/assignment.md). | PyTorch、TensorFlow | 1～2時間 |
| 19 | [固有表現認識](./lessons/5-NLP/19-NER/README.md) | [NER notebook](./lessons/5-NLP/19-NER/NER-TF.ipynb)。ラボ： [医療分野の固有表現](./lessons/5-NLP/19-NER/lab/README.md)。登録後にダウンロードするデータセットが必要です。 | TensorFlowのみ | 1～2時間、ラボはさらに1～3時間 |
| 20 | [事前学習済み大規模言語モデル](./lessons/5-NLP/20-LangModels/README.md) | [GPT notebook](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb)。モデルをローカルで実行します。レッスンにあるホスト型の方法は任意です。 | PyTorchのみ | 1～2時間 |

このステージの注記：

- レッスン20では、いくつかのモデルを歴史上のものとして紹介しています。これらのモデルは、この分野がどのように発展したかを示しています。現在利用できるホスト型モデルについては、レッスンと、そこからリンクされている提供終了スケジュールを参照してください。
- NLPセクションのREADMEでは、大規模モデルにはGPUを推奨しており、GPUメモリの問題への対処法も紹介しています。

**チェックポイント.** 次のことができるようになったら、次に進みましょう：

- 文をBoWまたはTF-IDFベクトルに変換し、TF-IDFが一般的な単語の重みを下げる理由を説明する。
- 単語埋め込みとは何かを説明し、事前学習済み埋め込みを使う。
- リカレントセルとLSTMが、前に出てきた単語をどのように記憶するかを説明する。
- セルフアテンションの概要を説明し、BERTがリカレントネットワークとどう異なるかを述べる。
- パープレキシティが何を測るのか、ローカルモデルとホスト型モデルの違いを説明する。

### ステージ5：その他の手法 (レッスン21～23)

**目標:** ニューラルネットワークの主流以外のアプローチとして、進化、報酬学習、エージェントの集団について学ぶ。

**前提知識:** レッスン21と23は、それ以前のステージで学ぶ内容をほとんど必要としません。レッスン22はニューラルネットワークのレッスンを基礎としています。

| 順序 | レッスン | 学習内容 | フレームワーク | 所要時間の目安 |
| -- | -- | -- | -- | -- |
| 21 | [遺伝的アルゴリズム](./lessons/6-Other/21-GeneticAlgorithms/README.md) | [遺伝的アルゴリズムのノートブック](./lessons/6-Other/21-GeneticAlgorithms/Genetic.ipynb)。課題： [ディオファントス方程式](./lessons/6-Other/21-GeneticAlgorithms/Diophantine.ipynb). | ノートブック1つ | 1～2時間 |
| 22 | [深層強化学習](./lessons/6-Other/22-DeepRL/README.md) | CartPoleのノートブック1つ： [PyTorch](./lessons/6-Other/22-DeepRL/CartPole-RL-PyTorch.ipynb) または [TensorFlow](./lessons/6-Other/22-DeepRL/CartPole-RL-TF.ipynb)。演習： [Mountain Carを学習させる](./lessons/6-Other/22-DeepRL/lab/README.md). | PyTorch、TensorFlow | 1.5～3時間、演習はさらに1～3時間 |
| 23 | [マルチエージェントシステム](./lessons/6-Other/23-MultiagentSystems/README.md) | NetLogoモデルの読み物と演習。課題： [NetLogo](./lessons/6-Other/23-MultiagentSystems/assignment.md). | なし | 1～2時間 |

レッスン22ではGymnasiumを使います。ポリシー勾配法またはアクター・クリティックのノートブックを試した後、次と比較してみましょう。 [PyTorchでのDeep Q-Network](./lessons/6-Other/22-DeepRL/CartPole-DQN-PyTorch.ipynb)。これは各行動の価値を学習します。400回の学習エピソード分の時間も確保してください。環境を画面に表示するには、追加のライブラリとディスプレイが必要です。シードを固定して1回実行した結果だけでは、複数回の実行にわたる信頼性は確認できません。

**チェックポイント.** 次のことができるようになったら、次に進みましょう：

- 遺伝的アルゴリズムの手順（集団、選択、交叉、突然変異）を説明する。
- 強化学習におけるポリシーと報酬とは何か、自分の言葉で説明する。
- Gymnasiumの環境を実行し、エージェントが何を観測し、何をするのかを説明する。
- NetLogoモデルが何をシミュレーションするのか、その限界は何かを説明する。

### ステージ6：倫理 (レッスン24)

**目標:** 責任あるAIの原則と、構築するものにとってそれらが重要である理由を学ぶ。

**前提知識:** レッスンの本文では、この時点でコースはほぼ終わりだと説明されているため、最後のレッスンとして学ぶのが最適です。希望すれば、もっと早い段階で読んでもかまいません。

| 順序 | レッスン | 学習内容 | フレームワーク | 所要時間の目安 |
| -- | -- | -- | -- | -- |
| 24 | [AI倫理と責任あるAI](./lessons/7-Ethics/README.md) | クイズ、読み物、そして自主学習用のリンク先のMicrosoft Learnラーニングパス。 | なし | 20～40分 |

**チェックポイント.** コースを終える前に、次のことができるようになっているか確認しましょう：

- レッスンにある責任あるAIの6つの原則を挙げ、それぞれの例を示す。
- データのバランスを取るだけでは公平性が保証されない理由を説明する。
- Responsible AI Toolboxのツールを2つ挙げる。

## 学習のヒント

1. **再起動してすべて実行する.** ノートブックを信頼する前に、カーネルを再起動し、先頭からすべてのセルを実行してください。実行方法のページでは、古い出力では現在のコードが動作するかどうかわからないため、この方法を推奨しています。
2. **一度に1つだけ変更する.** 多くのノートブックには、コードの調整を求める課題があります。設定を1つ変更して実行し、何が変わったかを書き留めましょう。
3. **学習記録をつける.** 各レッスンの後に、学んだこと、わからなかったこと、次に試したいことを、それぞれ1行ずつ書きましょう。
4. **クイズに取り組む.** 最初のクイズは、何に注目すべきかを教えてくれます。2つ目のクイズでは、何が身についたかを確認できます。
5. **フレームワークを1つ選ぶ.** レッスンでは、フレームワークを1つ選んで進められると説明されています。途中で切り替えると比較が難しくなります。
6. **学習に時間がかかる場合は、小さな選択肢を使う.** トラブルシューティングガイドではサンプルデータの使用を勧めており、NLPのREADMEではメモリが不足した場合にミニバッチサイズを小さくすることを勧めています。待てない場合は、ノートブックに保存されている出力を読んでください。
7. **実行前に読む.** 実行する前にコードを確認し、信頼できない出所のノートブックやモデルファイルを読み込まないでください。
8. **環境を分ける.** レッスンで異なるライブラリのバージョンが必要な場合は、新しい環境を作成してください。コース用の環境ですべてをアップグレードしないでください。

## 学習を続ける

### Microsoft Learn

コースのREADMEには、次のモジュールとコレクションへのリンクがあります：

- [このコースのMicrosoft Learnコレクション](https://learn.microsoft.com/en-us/collections/7w28iy2xrqzdj0)
- [TensorFlowによるコンピュータービジョン入門](https://learn.microsoft.com/training/modules/intro-computer-vision-tensorflow/)
- [TensorFlowによる自然言語処理入門](https://learn.microsoft.com/training/modules/intro-natural-language-processing-tensorflow/)
- [責任あるAIの原則と実践を取り入れる](https://learn.microsoft.com/training/modules/embrace-responsible-ai-principles-practices/)
- [AzureでAIアプリケーションとエージェントを始める](https://learn.microsoft.com/en-us/training/paths/get-started-ai-apps-agents/)
- [Microsoft Foundryで生成AIアプリを開発する](https://learn.microsoft.com/en-us/training/paths/develop-generative-ai-apps/)

### その他のカリキュラム

コースのREADMEには、同じチームが提供する関連コースが記載されています。次のステップとしておすすめです：

| 学びたいこと | おすすめ |
| -- | -- |
| 従来型の機械学習 | [初学者向けML](https://aka.ms/ml-beginners) |
| データを扱う | [初学者向けデータサイエンス](https://aka.ms/datascience-beginners) |
| 生成AIアプリケーション | [初学者向け生成AI](https://github.com/microsoft/generative-ai-for-beginners) |
| エージェント | [初学者向けAIエージェント](https://github.com/microsoft/ai-agents-for-beginners) |
| Model Context Protocol | [初学者向けMCP](https://github.com/microsoft/mcp-for-beginners) |

全リストについては、 [コースのREADME](./README.md) の「その他のカリキュラム」セクションを参照してください。

### コミュニティ

- 参加する [Microsoft Foundry Discordサーバー](https://discord.gg/nTYy5BXMWG) で、ほかの学習者と交流しましょう。
- 製品に関する質問は、 [Microsoft Foundry Developer Forum](https://aka.ms/foundry/forum).
- に参加するか、 [コースのディスカッション](https://github.com/microsoft/AI-For-Beginners/discussions) で質問してください。または、 [問題を報告](https://github.com/microsoft/AI-For-Beginners/issues) して、間違いを見つけたことを知らせてください。

## よくある問題

次の項目は、 [トラブルシューティングガイド](./troubleshoot.md)にあります。対処手順は、まずそちらを確認してください。

| 次のような場合 | 参照先 |
| -- | -- |
| `ModuleNotFoundError` またはインポートエラー、あるいはPythonのバージョンが異なる | Python環境の問題 (項目2) |
| `jupyter: command not found` | Jupyterがインストールされていない (項目3) |
| バージョンの競合、または互換性のないパッケージに関する警告 | 依存関係のバージョンの競合 (項目4) |
| 設定が見つからない、または設定用の `KeyError` が見つからない | 環境変数が設定されていない (項目5) |
| ノートブックが開かない | ノートブックが開かない、または実行できない (項目6) |
| カーネルが終了または再起動する、あるいはメモリが不足する | カーネルのクラッシュまたはフリーズ (項目7) |
| ノートブックの動作が遅い | ノートブックの動作が遅い (項目8) |
| クローンに失敗する | リポジトリを正しくクローンできない (項目1) |

それでも解決しない場合は、まず [既存の問題報告](https://github.com/microsoft/AI-For-Beginners/issues) を検索し、それからレッスン名とエラーメッセージ全文を添えて新しい問題を報告してください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->