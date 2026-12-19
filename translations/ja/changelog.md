# 変更履歴

このファイルには、英語コースのコンテンツに加えられた重要な変更を新しい順に記録しています。翻訳は自動的に [Microsoft Co-op Translator](https://github.com/Azure/co-op-translator)によって完了するため、ここには記載していません。学習者が気づくような変更の場合は、最新の日付の下に行を追加してください。 [AGENTS.md](./AGENTS.md) 変更のルールを説明しています。

## 2026年12月12日

- **PyTorch Lightningの紹介.** 「 [フレームワーク」のレッスン](./lessons/3-NeuralNetworks/05-Frameworks/README.md) には、手動のPyTorchトレーニングループとLightningを比較する実践的なMNISTノートブックへのリンクが追加されました。検証曲線、テスト、チェックポイントの復元も含まれます。@pravin-pythonの貢献に基づいています。
- **Deep Q-Networks.** [レッスン22](./lessons/6-Other/22-DeepRL/README.md) には、@pravin-pythonの貢献に基づくPyTorchのCartPole DQNノートブックが追加されました。Gymnasium、リプレイメモリ、ターゲットネットワークを使用し、終了と時間制限を区別して、シードを固定した学習結果とホールドアウト評価の結果を報告します。

コンテンツを刷新しました。ノートブックを最新のライブラリとモデルに移行し、説明を修正してリンクを直し、ノートブックが実際に実行されたかどうかを確認するツールを追加しています。

### モデルとAIサービス

- **DALL·Eの提供終了.** [マルチモーダルネットワーク](./lessons/X-Extras/X1-MultiModal/README.md) では、DALL·Eを歴史上のものとして扱い、後継となった画像モデルを説明しています。Pixray VQGAN+CLIPライブラリには、歴史的な例であることを示すラベルを付けました。
- **新しい任意参加のラボ.** [MAI画像モデルで画像を生成・編集する](./lessons/4-ComputerVision/X1-MAIVision/README.md) は、利用に料金がかかるホスト型ラボです。2026-12-11に1つのモデルでライブテストを実施しました。 (生成・編集)を行います。また、そのクライアントはリダイレクトに追従しません。ライブ実行で、サービスがクライアントに待機するよう求める際に `retry-after-ms` ヘッダーを使うことが分かったため、クライアントはこれを読み取るようになりました。また、リクエストが制限された場合も (HTTP 429) によって画像生成枠が消費されなくなりました。ラボのステータスノートには、ライブで実行した内容と実行していない内容が記載されています。 [コンピュータービジョンの概要](./lessons/4-ComputerVision/README.md)、 [GANのレッスン](./lessons/4-ComputerVision/10-GANs/README.md) 、マルチモーダルのレッスンからリンクしています。
- **任意参加のFoundryラボを2つ追加.** [Foundry Local](./lessons/X-Extras/X2-FoundryLocal/README.md) では、アカウントやキーを使わずに、自分のコンピューター上で小規模言語モデルを実行できます。利用に同意するまでは何もダウンロードされません。ラベル付きの20問でモデルを採点し、読み取り専用の検索ツールを呼び出させます。 [クラウド上のMicrosoft Foundry](./lessons/X-Extras/X3-Foundry/README.md) にはAzureサブスクリプションが必要で、料金が発生する場合があります。キーの代わりにMicrosoft Entra IDでサインインし、ホストされたデプロイを呼び出して、使い捨てのプロンプトエージェントを作成します。クラウドラボは2026-12-11に1つのモデルで1回ライブテストを実施しました。READMEには実行した内容と実行していない内容が記載されています。また、このモデルはコースの6か月のライフサイクル確認に合格しなかったため、デプロイするモデルをラボ側で指定していないことも記録されています。
- **任意参加の埋め込みラボ.** [ローカルモデルで埋め込みを比較する](./lessons/X-Extras/X4-Embeddings/README.md) では、アカウントやキーを使わずに、自分のコンピューター上でFoundry Localを使って小規模な埋め込みモデルを実行できます。利用に同意するまでは何もダウンロードされません。作成したコース関連の質問20件と文ペア8組を使い、モデルを単純な単語袋モデルと比較します。Windows 11のノートPC1台で4回実行したところ、最近傍のラベルが正しかったのは、単語袋モデルでは質問20件中7件、埋め込みモデルでは15件でした。READMEでは、これがベンチマークではなく小規模な実験にすぎない理由を説明しています。 [レッスン14](./lessons/5-NLP/14-Embeddings/README.md) と [Foundry Localラボ](./lessons/X-Extras/X2-FoundryLocal/README.md) からリンクしています。実際のモデルを実行したのはWindows上のCPUのみで、macOS、Linux、GPU、NPUでは実行していません。
- **ホスト型Foundryラボのエージェントスキル.** 「 [Microsoft Foundryラボ](./lessons/X-Extras/X3-Foundry/README.md) には任意参加のパート5が追加されました。小規模なテキスト専用エージェントスキルを使った場合と使わない場合で同じ質問を行い、モデルがスキルを読み込むかどうかを示し、スキルによって増えるリクエスト数とトークン数を数えます。オフラインのレビューツール `skill_review.py`は、リクエストを送信する前にスキルフォルダーを確認します。Agent Frameworkは学習者自身のディスクからスキルを読み込むため、Foundryプロジェクトには何も保存されません。Foundry独自のサービス側スキルはプレビュー機能であるため、このラボでは使用していません。新しいパートは、次の条件で1回ライブ実行しました。 `--limit 5` (スキルの有無にかかわらず、5問中4問に正解し、5問中3問でモデルがスキルを読み込みました)。20問すべての実行は行っていません。クリーンアップ手順はステップ9になりました。
- **言語モデル.** [レッスン20](./lessons/5-NLP/20-LangModels/README.md) では、検証されていないGPTに関する主張を置き換え、「Write With Transformer」へのリンクに、旧式のGPT-2デモであることを示すラベルを付けました。 [NLPの概要](./lessons/5-NLP/README.md) では、GPT-3を例として取り上げなくなりました。
- **言語モデルのサンプル.** [GPTノートブック](./lessons/5-NLP/20-LangModels/GPT-PyTorch.ipynb) では、少数ショットプロンプトに従えない2018年のモデルGPT-1を、オープンモデルのSmolLM2-360Mに置き換えました。bfloat16チェックポイントはCPU上で極端に遅いため、モデルはfloat32で読み込みます。どの呼び出しがサンプリングで、どれが貪欲法なのかを明記し、保存された出力はノートブックに記載された短い生成長での全実行から得られています。
- **Transformersのレッスン.** [レッスン18](./lessons/5-NLP/18-Transformers/README.md) では、OpenGPT3という表現を削除し、BERTの正式な識別子を使用しています。
- **固有表現認識.** この [ラボ](./lessons/5-NLP/19-NER/lab/README.md) ではBiomedBERTというモデル名を使用し、サンプルコードも修正しました。
- **歴史的なモデルのラベル.** 「 [物体検出](./lessons/4-ComputerVision/11-ObjectDetection/README.md) 」にある古いYOLOとRetinaNetのKerasリポジトリに、歴史的なものであることを示すラベルを付けました。 [深層強化学習](./lessons/6-Other/22-DeepRL/README.md) ではAlphaZeroの説明を修正し、提供終了したProject Bonsaiへのリンクを削除しました。 [画像分類器の例](./examples/03-image-classifier.ipynb) では、MobileNetV2を最先端とは呼ばなくなりました。
- **モデルのライフサイクル確認.** [など/model-preflight](./etc/model-preflight/README.md) を追加しました。日付付きの根拠を記録し、ホスト型モデルまたはFoundry Localのエイリアスをレッスンで使用できるかどうかを確認します。

### 実行できなくなっていたコード

- **PyTorchのNERに関する貢献.** [レッスン19](./lessons/5-NLP/19-NER/README.md) には、TensorFlow LSTMの例に加えて、@pravin-pythonによるTransformerのファインチューニングノートブックが追加されました。レッスンの依存関係を固定し、モデルとデータセットのリビジョンを不変にし、エンティティ単位で評価します。ノートブックとレッスンでは、孤立した `I-` タグを一貫した方法でデコードし `seqeval`ます。重点テストでは、孤立タグとエンティティ型の変更を確認します。オープンウェイトモデルのライフサイクルの日付は、引き続き未検証であることを明記しています。
- **独自の埋め込みを学習する.** [レッスン15](./lessons/5-NLP/15-LanguageModeling/README.md#training-word2vec-and-fasttext-with-gensim) には、現在のコースヘルパーと整合させた、@pravin-pythonによるWord2VecおよびFastTextのGensimノートブックが追加されました。Python 3.11用の独立した/3.12環境を含み、空の記事や未知語だけの記事からは、無関係な単語ではなく空の埋め込みバッグが生成されることを確認します。
- **コンピュータービジョン.** 次のノートブック [転移学習](./lessons/4-ComputerVision/08-TransferLearning/README.md), [オートエンコーダー](./lessons/4-ComputerVision/09-Autoencoders/README.md), [スタイル変換](./lessons/4-ComputerVision/10-GANs/README.md) と [セグメンテーション](./lessons/4-ComputerVision/12-Segmentation/README.md) では、最新のTorchVisionおよびKeras APIを使用しています。
- **セグメンテーション.** 次のPyTorchノートブック [レッスン12](./lessons/4-ComputerVision/12-Segmentation/README.md) では、前景だけのマスクが生成されなくなりました。
- **自然言語処理.** 共通の `torchnlp.py` ヘルパー（レッスン14、16、17、18で使用）と、次のノートブック [埋め込み](./lessons/5-NLP/14-Embeddings/README.md), [RNN](./lessons/5-NLP/16-RNN/README.md), [Transformer](./lessons/5-NLP/18-Transformers/README.md) と [固有表現認識](./lessons/5-NLP/19-NER/README.md) では、BERTの入力、未知トークンの処理、NER評価を修正しました。
- **torchtextを使わないレッスン13.** [テキスト表現](./lessons/5-NLP/13-TextRep/README.md) では、AG Newsを読み込み、標準ライブラリのヘルパーを使って語彙を構築します。 `nlpdata.py`。torchtextはメンテナンスされていないためです。ダウンロードはハッシュで検証され、ダウンロードデータはGitの対象外となり、ヘルパーにはオフラインテストが追加されました。これはプロトタイプです。
- **Gymnasium.** CartPoleのノートブックと、次のMountainCarラボ [レッスン22](./lessons/6-Other/22-DeepRL/README.md) では、旧 `gym` パッケージからGymnasiumに移行しました。PyTorchのCartPoleノートブックではシードを設定し、結果を再現できるようにしています。Q学習ノートブックでは、最良のQテーブルの実際のコピーを保持します。 `Qbest = Q` は同じテーブルに別の名前を付けただけだったため、アニメーションでは最良のテーブルではなく最後のテーブルが再生されていました。
- **概念グラフ.** 「 [ConceptNetノートブック](./lessons/2-Symbolic/MSConceptGraph.ipynb) 」では、リクエストの失敗を隠さずに表示します。
- **NLP用のTensorFlowノートブック.** 次のTensorFlowノートブック [テキスト表現](./lessons/5-NLP/13-TextRep/README.md), [言語モデリング](./lessons/5-NLP/15-LanguageModeling/README.md), [RNN](./lessons/5-NLP/16-RNN/README.md) と [テキスト生成](./lessons/5-NLP/17-GenerativeNetworks/README.md) ではKeras 3を使用しています。 `TextVectorization`。埋め込みノートブックはGensim 4とKeras 3に移行し、固有表現認識ノートブックはデータセットを再読み込みします。また、Transformerノートブックからは、Keras 3で実行できないBERTのセルを削除しました。
- **スクラッチのノートブックを削除.** `lessons/6-Other/22-DeepRL/tmp.ipynb` しました。リンクされておらず、古い `gym` パッケージをインポートし、Kerasのオプティマイザー引数のうち (`lr`) Keras 3で拒否されるものを使っていました。

### 説明の修正

- [はじめに](./lessons/1-Intro/README.md)：音声アシスタントの例を更新しました。
- [記号的AI](./lessons/2-Symbolic/README.md), [独自のフレームワーク](./lessons/3-NeuralNetworks/04-OwnFramework/README.md), [PyTorchとKeras](./lessons/3-NeuralNetworks/05-Frameworks/README.md) および [AI倫理](./lessons/7-Ethics/README.md)：説明を修正しました。
- [遺伝的アルゴリズム](./lessons/6-Other/21-GeneticAlgorithms/README.md)：最適解が得られるという誤解を招く説明を削除しました。
- 倫理のレッスンにあるクイズ後の問題では、差別の原因を1つだけ挙げることはなくなりました。この修正と、以下のクイズの誤字修正2件は、英語版クイズのソース `etc/quiz-src/questions-en.txt`に含まれます。クイズアプリが読み込む英語版クイズデータは (、翻訳ではなく英語版ソースを収めたフォルダーにある、レッスン9、18、24の `etc/quiz-app/src/assets/translations/en`であり、) を使ってそのソースから再生成されます。25ファイルすべてについて、生成結果がリポジトリの内容と一致することを確認しました。クイズアプリのビルドや実行は行っていません。 `etc/quiz-src/qzmkjson.py`を使ってそのソースから再生成されます。
- [CNNアーキテクチャ](./lessons/4-ComputerVision/07-ConvNets/CNN_Architectures.md)：ResNetのバリアント名とブロック数を修正しました。
- [転移学習](./lessons/4-ComputerVision/08-TransferLearning/README.md)：各モデルの得意分野を正直に説明するようにし、ペットの犬種数を正しく直しました。また、TensorFlowノートブックの検証用データとテスト用データに関する表現も修正しました。
- [セグメンテーション](./lessons/4-ComputerVision/12-Segmentation/README.md)：PH2データセットを明記し、スコアを説明しました。
- 埋め込みノートブック：GloVeを正しく説明し、Word2VecとGloVeの取り違えを修正しました。また、訓練データのみで測定した精度には、その旨を明記しました。
- PyTorchのTransformerノートブックにおけるBERTの入力と学習の説明を復元し、NERノートブックでは初心者向けにホールドアウト評価を説明しています。
- [オートエンコーダー](./lessons/4-ComputerVision/09-Autoencoders/README.md)：PyTorchノートブックの敵対的オートエンコーダーでは、識別器が一度も学習されていませんでした。順伝播で最後の層がスキップされ、更新手順ではデコーダーのオプティマイザーが使われていたためです。現在は学習されるようになりました。変分オートエンコーダーは、損失関数が前提とする標準偏差を使ってサンプリングし `exp(0.5 * z_log)` ます。ノイズ除去器はバッチごとに新しいノイズを生成し、 `vae.png` 図には代替テキストが付いています。
- [独自のフレームワーク](./lessons/3-NeuralNetworks/04-OwnFramework/README.md)：ノートブックでは0-1損失を逆に説明しなくなりました。この損失は誤りの数を数えるもので、その式、コード、プロットが一致するようになりました。
- PyTorchの埋め込みノートブックでは、word2vecのベクトルを実際に埋め込み行列へコピーしています。 (ある行の `.data` に値を代入しても何も変わりませんでした)。また、CBoWノートブックでは訓練セットとテストセットを入れ替えなくなりました。
- [スタイル転送](./lessons/4-ComputerVision/10-GANs/README.md)：最初のノートブックでは、画像のダウンロードが Windows で動作し、リポジトリ内の画像を上書きしなくなりました。また、ノートブックでは画像を float32 に変換してから `preprocess_input`います。uint8 の値がオーバーフローしていたためです。TensorFlow 1 のグラフコードを使っていた2つ目のノートブックは、Keras 3 向けに書き直しました。
- 8つのノートブックで15か所、英語版クイズのソースで2か所の誤字を修正し、クイズアプリの README のクイズ数と、README の表およびクイズの注記にある小さな誤り6か所も修正しました。

### アクセシビリティ

- 図表には、 [NLP](./lessons/5-NLP/18-Transformers/README.md) と [セグメンテーション](./lessons/4-ComputerVision/12-Segmentation/README.md) のレッスンで、スクリーンリーダー利用者向けの説明を追加しました。
- 「 [記号AIのレッスン](./lessons/2-Symbolic/README.md) 」にあるノートブックへのリンクを、内容が分かるリンクテキストにしました。

### リンク

- 「 [マルチエージェントのレッスン](./lessons/6-Other/23-MultiagentSystems/README.md)」にあるPyTorch Lightning、Microsoft Concept Graph、arXiv論文へのリンク切れを修正しました。フレームワークのレッスンの Dropout アンカーを修正しました。PH2 論文には DOI 経由でリンクしました。倫理クイズのリンクに末尾のスラッシュを追加しました。
- ルートの README、マインドマップ、および複数のレッスンページにある、その他のリンク切れや移動したリンクも修正しました。

### セットアップと環境

- レッスン15専用の Gensim 環境を、Gensim 4.4.0、Matplotlib 3.11.2、scikit-learn 1.9.1 に更新しました。Python 3.11 および 3.12 で、レッスンの NumPy 1.26.4 をサポートする SciPy 1.17.1 を固定しました。
- TensorFlow と TensorBoard を 2.21 にそろえ、TensorFlow Text 2.21.1 および TensorFlow Datasets 4.9.10 と互換性を持たせました。imageio と scikit-image を同時に更新し、不足していた TensorFlow Datasets の前提条件を追加しました。NumPy 1.26 と SciPy 1.13 は維持しました。NumPy 1.26 では重みの保存時に失敗する Keras 3.16 を避けるため、Keras 3.15 に固定し、PyArrow は 25 に固定しました。現在の setuptools ではインポートに失敗する、未使用の TensorFlow Hub 依存関係を削除しました。データセットの準備、学習、モデルの保存と読み込み、TensorBoard イベント、画像のリサイズ、Parquet ファイルについて、オフラインのチェックを追加しました。
- コース、開発コンテナ、Binder の要件ファイルで、Gensim を 4.4.0 に、smart-open を 10.0.3 にそろえて更新しました。既存の NumPy、SciPy、TensorFlow のバージョンは維持しました。小さな Word2Vec モデルの学習と、圧縮された単語ベクトルの読み書きについて、オフラインのチェックを追加しました。事前学習済み埋め込みを使うノートブック全体については、別途検証が必要です。
- 使用されていない旧式の `.devcontainer/Dockerfile`を削除しました。これは成果物のハッシュを検証せずにパッケージをインストールするものでした。現在も使われている開発コンテナでは、 `.devcontainer/devcontainer.json`で選択したイメージと conda 環境を引き続き使っており、セットアップに変更はありません。MAI 画像ラボのオフライン用偽サーバーが、レスポンスヘッダー内の制御文字をエンコードするようになり、リダイレクトヘッダーの回帰テストも追加しました。
- 「 [セットアップ](./lessons/0-course-setup/setup.md) 」と [実行方法](./lessons/0-course-setup/how-to-run.md) のガイドを更新しました。サポート対象の Python バージョンも明記しました。Python 3.11 または 3.12 です。 [troubleshoot.md](./troubleshoot.md) で説明しています。
- `requirements.txt`, `.devcontainer/requirements.txt` と `binder/requirements.txt` に Gymnasium と PyTorch Lightning を追加し、Binder の Keras バージョン固定を修正しました。
- ルートと開発コンテナの要件ファイルで、 `transformers` を 5.26.0 に、 `tokenizers` を 0.23.3 に固定しました。また、3つのファイルのいずれにも、以前の `gym` パッケージは含まれていません。どのレッスンからもインポートされていないためです。 (レッスンでは Gymnasium を使っています)。以前のバージョンのルートファイルには `gym`が記載されたままでしたが、これを新しい Python 3.12 環境にインストールしました。 (TensorFlow 2.17.0、Keras 3.16.0): `pip check` で問題なく解決し、TensorFlow のノートブック2つを最後まで実行できました。また、さらに4つのノートブックでは最初の6セルを実行しました。現状の最終ファイルはインストールしていません。依存関係の解決結果によると、Python 3.12 で wheel がないのは、pip がソースからビルドする `promise`だけです。この構成では、他の TensorFlow ノートブックは実行していません。 `tfds.load` を呼び出す6つの NLP ノートブックには、代わりに `lessons/5-NLP/requirements-tf.txt` が必要です。固定された TensorFlow 2.17 では、pip は `protobuf` 4.25.9 と `tensorflow-metadata` 1.21.0 を選びますが、この2つを使うと `import tensorflow_datasets` が失敗します。 (TensorFlow をインストールせずにこの問題を再現しました。 [troubleshoot.md](./troubleshoot.md) にエラーメッセージを記載しています。).
- ほとんど空のプレースホルダーパッケージ `huggingface==0.0.1` は、ルート、開発コンテナ、Binder、TensorFlow NLP の要件ファイルで固定されなくなりました。このパッケージは依存関係を宣言しておらず、どのレッスンからもインポートされていません。レッスンでは `transformers` を使っています。 `tokenizers`.
- README で、ローカルモデルとホスト型モデルのどちらを使うか、および実行方法のガイドで任意の言語モデル用追加依存関係を確認する方法を説明しました。
- ルートの (`environment.yml` 、 `.devcontainer` と `binder`) 開発コンテナのイメージでは、torchtext と torchdata をインストールしなくなりました。どのレッスンからもインポートされていません。また、torchtext の最後のリリースは PyTorch 2.3.0 向けにビルドされたもので、これを残すと PyTorch の更新が妨げられていました。
- `environment.yml` (ルートの `.devcontainer`) では、バージョン指定をオープンのままにせず、Python 3.12 に固定しました。Python 3.13 以降では、pip の依存関係解決で、固定された TensorFlow、Gensim、pandas の wheel が見つかりません。Binder は repo2docker で最もよくサポートされる Python 3.11 を維持しています。また、 `tensorflow-text` は、2026年12月の依存関係解決チェックで 3.11 では解決されましたが、3.12 では解決されませんでした。 [実行方法](./lessons/0-course-setup/how-to-run.md) にもその旨を記載しました。これらのバージョン固定は pip の依存関係解決だけで確認しています。変更を行ったマシンには conda も Docker もインストールされていないため、conda 環境、開発コンテナ、Binder イメージはビルドしていません。
- 開発コンテナの名前は Python 3.12 の conda 環境にちなんだものにし、既定のインタープリターが `/opt/conda/envs/ai4beg/bin/python`を指すようにしました。conda は通常、この場所に `ai4beg` 環境を作成します。このパスは開発コンテナをビルドしていないため、未検証です。
- `binder/postBuild.sh` を削除しました。repo2docker は `postBuild`という名前のファイルを実行するため、Binder ではこのスクリプトが実行されていません。スクリプトにあった唯一の行 `conda update -n base -c conda-forge conda`にも、 `-y` ありませんでした。
- `lessons/5-NLP/requirements-pytorch.txt` では、過去のバージョン固定をノートブックがインポートするものに置き換え、 `lessons/5-NLP/requirements-tf.txt` は TensorFlow 2.21 と Keras 3 に更新しました。TensorFlow の要件ファイルから `transformers`を削除しました。Transformers v5 では TensorFlow バックエンドが削除されており、TensorFlow のノートブックでもインポートされていないためです。 `importlib_resources`を追加しました。これは `tensorflow-datasets` をインポートしますが、Python 3.9 未満の場合にしか依存関係として宣言しません。これがないと `tfds.load` は新規インストールで失敗します。

### テストと検証結果

- [etc/notebook-tests](./etc/notebook-tests/README.md) では、新しいカーネルでノートブックを実行し、実行済みのコピーと JSON レポートをチェックアウトの外部に保存するハーネスを追加しました。NLP ヘルパーと NER 評価の回帰テストも含まれています。
- [etc/compat-check](./etc/compat-check/README.md) は任意のチェッカーです。Python 3.11 から 3.15 の Windows と Linux で、各要件ファイルを wheel からインストールできるかを pip の依存関係解決で確認します。実際のインストールは行いません。オフラインでテストを実行できるよう、記録済みの結果を同梱しています。また、CI のドラフトワークフローもありますが、 `.github` の外部に置かれており、有効化されていません。
- MAI、Foundry Local、ホスト型 Foundry、埋め込みの各ラボには、オフラインテストがあります。ホスト型ラボの README では、実サービスに対して実行した部分と、実行していない部分を明記しています。
- 複数の Python バージョンで、Windows 上でオフラインテストを実行しました。compat-check のテストは (87) 、モデルの事前チェックのテストは (172) Python 3.10 から 3.15 で合格し、Foundry Local ラボのテストは (62) 3.11 から 3.15 で合格しました。Foundry Local SDK 2.4.1 は 3.14 でもインストールとインポートができました。ホスト型 Foundry ラボのテストは (275) 3.11、3.12、3.13、3.14 で合格しました。3.15 では、設計どおりスクリプトがバージョンに関するメッセージを表示して停止します。埋め込みラボのテストは (70) 3.11 から 3.15 で合格し、MAI ラボのテストは (22) 3.11 から 3.14 で合格しました。ノートブックハーネスのテストは (18) 、NLP ヘルパーのテストは (18件（1件はスキップ）で) 3.14 と 3.15 で合格しました。
- 新しい Python 3.13 環境に `lessons/5-NLP/requirements-pytorch.txt` と `lessons/5-NLP/requirements-tf.txt` をインストールし、 (`pip check` 問題なく解決することを確認しました。) そして、PyTorch のノートブック7つと TensorFlow Datasets のノートブック6つについて、最初の6つのコードセルを実行しました。これは全体実行ではなく、スモークテストです。このチェックで、TensorFlow のファイルに不足していた `importlib_resources` 行が見つかりました。

### ドキュメント

- [AGENTS.md](./AGENTS.md) を書き直しました。翻訳に関するルールを定めています。 (手作業で編集しない)こと、モデルについては (非推奨のものを使わず、できれば6か月以上利用可能なものを選び、置き換えや再検証を行う) こと、そして検証結果について定めています。
- [CONTRIBUTING.md](./CONTRIBUTING.md) も同じルールとプルリクエスト用チェックリストを含めて書き直しました。 [CODE_OF_CONDUCT.md](./CODE_OF_CONDUCT.md), [SUPPORT.md](./SUPPORT.md) とこの変更履歴をルートに新たに追加し、 [プルリクエストテンプレート](./.github/PULL_REQUEST_TEMPLATE.md).
- 翻訳に関するフィードバックは、 [Co-op Translator の issue](https://github.com/Azure/co-op-translator/issues/new/choose). [と/TRANSLATIONS.md](./etc/TRANSLATIONS.md) に送るよう変更しました。その理由も説明し、リポジトリ内の翻訳フォームを同プロジェクトへのリンクに置き換えました。
- [study_guide.md](./study_guide.md) を新たに追加しました。学習者が学習経路を選び、各レッスンにかける時間を計画し、次の段階に進む準備ができたかを判断するのに役立ちます。README からもリンクしています。
- [troubleshoot.md](./troubleshoot.md) では、Microsoft が提供を終了した Azure Notebooks に学習者を案内するのをやめ、代わりに Azure Machine Learning のノートブックを推奨しています。また、畳み込み処理で止まっているように見える TensorFlow ノートブックについて、試すべき設定と測定結果を記載した項目を新たに追加しました。

### 謝辞

- プルリクエストとして公開中だった2件の貢献を今回の更新に含め、コミットに作者名を記載しました。@SoulmatelynchVFX による [マインドマップ](./etc/Mindmap.md) ([#785](https://github.com/microsoft/AI-For-Beginners/pull/785)) の過学習の項目の修正と、@crispyaus による [オートエンコーダー](./lessons/4-ComputerVision/09-Autoencoders/README.md) および [言語モデル](./lessons/5-NLP/20-LangModels/README.md) のレッスンの誤字修正です。 ([#783](https://github.com/microsoft/AI-For-Beginners/pull/783))。@Lanqiao-Luca による [#788](https://github.com/microsoft/AI-For-Beginners/pull/788)コースと倫理クイズのリンクを復元する修正は、今回の更新にすでに含まれている修正と重複しています。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->