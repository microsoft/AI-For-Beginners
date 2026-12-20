# 自然言語処理

![落書きで表したNLPタスクの概要](../../../../translated_images/ja/ai-nlp.b22dcb8ca4707cea.webp)

このセクションでは、 **自然言語処理 (NLP)**. に関連するタスクにニューラルネットワークを活用する方法に焦点を当てます。コンピューターに解決させたいNLPの課題は数多くあります。

* <strong>テキスト分類</strong> は、テキスト列を対象とする典型的な分類問題です。たとえば、メールを迷惑メールかそうでないかに分類したり、記事をスポーツ、ビジネス、政治などに分類したりします。また、チャットボットを開発するときは、ユーザーが何を言おうとしたのかを理解する必要がよくあります。この場合に扱うのは、 <strong>意図分類</strong>. です。意図分類では、多くのカテゴリーを扱う必要があることがよくあります。
<em> <strong>感情分析</strong> はテキストの感情を特定します。これは分類タスクの場合もあり、 (たとえば、肯定的か否定的か) 、または回帰タスクの場合もあります。つまり、 (連続値のスコアを予測します)。 <strong>アスペクトベース感情分析</strong> (ABSA)では、たとえば次のように、感情をさまざまなアスペクトに割り当てます。 </em>このレストランでは料理は気に入ったが、雰囲気は最悪だった*.
<em> <strong>固有表現抽出</strong> (NER) は、テキストから特定のエンティティを抽出する問題です。たとえば、次の文では、 </em>明日パリへ飛びたい<em> という表現の中で、 </em>明日<em> はDATEを指し、 </em>パリ* はLOCATIONを指すと理解する必要があるかもしれません。  
* <strong>キーワード抽出</strong> はNERに似ていますが、特定のエンティティ型について事前学習することなく、文の意味にとって重要な語を自動的に抽出します。
* <strong>テキストクラスタリング</strong> は、たとえばテクニカルサポートの会話における類似した問い合わせのように、似た文をまとめるときに役立ちます。
* <strong>質問応答</strong> は、モデルが特定の質問に答える能力を指します。モデルはテキストの一節と質問を入力として受け取り、質問の答えが含まれているテキスト内の箇所を示す必要があります (または、場合によっては、答えのテキストを生成します).
<em> <strong>テキスト生成</strong> は、モデルが新しいテキストを生成する能力です。次の文字を予測する分類タスクと見なすことができ、/あるいは、 </em>テキストプロンプト*. に基づいて次の単語を予測します。大規模言語モデルとして知られる高度なテキスト生成モデルは、 (その一例としてGPTファミリーがあります。詳しくは [レッスン20](./20-LangModels/README.md))を参照してください。分類など、ほかのNLPタスクも、 [プロンプトプログラミング](https://towardsdatascience.com/software-3-0-how-prompting-will-change-the-rules-of-the-game-a982fbfe1e0) または [プロンプトエンジニアリング](https://medium.com/swlh/openai-gpt-3-and-prompt-engineering-dcdc2c5fcd29)
* <strong>テキスト要約</strong> は、コンピューターに長いテキストを「読ませ」、数文に要約させる手法です。
* <strong>機械翻訳</strong> は、ある言語のテキスト理解と、別の言語でのテキスト生成を組み合わせたものと見なすことができます。

当初、NLPタスクの多くは文法などの従来の手法を用いて解決されていました。たとえば機械翻訳では、パーサーを使って元の文を構文木に変換し、次に、文の意味を表すためのより高次の意味構造を抽出していました。そして、その意味と翻訳先の言語の文法に基づいて、訳文を生成していました。現在では、多くのNLPタスクがニューラルネットワークによってより効果的に解決されています。

> 従来のNLP手法の多くは、 [自然言語処理ツールキット (NLTK)](https://www.nltk.org) というPythonライブラリで実装されています。オンラインで利用できる優れた [NLTKブック](https://www.nltk.org/book/) では、NLTKを使ってさまざまなNLPタスクを解決する方法が解説されています。

このコースでは、主にNLPへのニューラルネットワークの活用に焦点を当て、必要に応じてNLTKを使用します。

これまでに、表形式データや画像を扱うためにニューラルネットワークを使用する方法を学びました。これらの種類のデータとテキストの主な違いは、テキストは長さが一定でない系列である一方、画像の場合は入力サイズがあらかじめ決まっていることです。畳み込みネットワークは入力データからパターンを抽出できますが、テキストのパターンはより複雑です。たとえば、否定語と主語の間に任意の数の単語が入ることがあります。 (たとえば、 <em>私はオレンジが好きではない</em>, と *私は、あの大きくてカラフルでおいしいオレンジが好きではない*)のような場合でも、1つのパターンとして解釈される必要があります。そのため、言語を扱うには、 <em>再帰型ネットワーク</em> や *Transformer*.

## ライブラリのインストール

PyTorchの要件 (`requirements-pytorch.txt`) とTensorFlowの要件 (`requirements-tf.txt`) は、現在のノートブックに合わせて更新されました。特に、次の点が変更されています。

* PyTorchのノートブックでは、もはや `torchtext`は使用しません。その [開発は終了しています](https://docs.pytorch.org/text/stable/)。データの読み込みと語彙の構築には各レッスンフォルダー内の小さなヘルパーを使用し、埋め込みのノートブックで使うGloVeベクトルは `nlpdata.py` から取得します。 `gensim.downloader`.
* TensorFlowのノートブックでは、 [requirements-tf.txt](../../../../lessons/5-NLP/requirements-tf.txt) (に指定されたバージョンのKeras 3を使用します（TensorFlow 2.21、Keras 3.15、Gensim 4）。)このファイルにはHugging Face Transformersは記載されていません。 [Transformers v5ではTensorFlowバックエンドが削除されています](https://github.com/huggingface/transformers/blob/main/MIGRATION_GUIDE_V5.md#removal-of-tensorflow-and-jax)。そのため、TensorFlowのTransformerノートブックでは独自のTransformerブロックを構築し、Hugging FaceのBERTモデルのファインチューニングは行いません。ファインチューニングにはPyTorchのノートブックを使用してください。
* `tensorflow_text` にはWindows用のwheelがないため、LinuxとmacOSでのみインストールされます。TensorFlowのノートブックでは必要ありません。
* `tensorflow-datasets` をインポートしますが、 `importlib_resources` Python 3.9未満の場合にのみ依存関係として指定しているため、このファイルとコースのrequirementsの両方に記載されています。また、コースのNumPy 1.26環境との互換性を維持するため、PyArrow 25.0.0も固定しています。ルートのrequirementsも、現在は同じTensorFlow 2.21系を使用します。古いTensorFlow 2.17環境ではprotobufの競合が発生することがあります。 (詳しくは [troubleshoot.md](../../troubleshoot.md)).
* を参照してください。TensorFlowの固有表現認識ノートブックでは、 `ner_dataset.csv` のファイルが必要です。ファイルは [Kaggle](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)からダウンロードし、ノートブックのフォルダーに保存してください。

隔離された環境を使用し、選択したノートブックの依存関係を確認してください。2つのフレームワークでは、要件がそれぞれ異なります。

**実行確認済み（全件）:** 現在のTensorFlow要件を、コースおよびBinderの要件とともに、Python 3.11.18および3.12.16を使用するLinux Docker環境にインストールしました。NumPyは1.26.4、SciPyは1.13.1です。リポジトリのルートから、 `python -m unittest discover -s etc/dependency-tests -p "test_*.py" -v` オフラインで実行した8件すべてのチェックに合格しました。これには、データセットの準備、トークン化、学習、モデルの保存が含まれます。

**実行確認済み（簡易）:** これらの要件の以前のバージョンはPython 3.13にインストールされており、TensorFlow Datasetsのノートブック6件とPyTorchのノートブック7件について、最初の6つのコードセルまで実行しました。

**未実行:** 更新された環境では、NLPノートブックを最初から最後まで再実行していません。一部ではデータセットや事前学習済みモデルをダウンロードします。 (埋め込みのノートブックでは約1.7 GBをダウンロードします)。そのため、十分なディスク容量とネットワーク接続が必要になる場合があります。

> TensorFlowでNLPを試すには、 [Microsoft Learn](https://docs.microsoft.com/learn/modules/intro-natural-language-processing-tensorflow/?WT.mc_id=academic-77998-cacaste)

## を参照してください。

PyTorchヘルパーでは、データセットの語彙においてインデックス0をパディング用、インデックス1を未知語用として予約しています。 `<unk>`を使用せずに外部語彙を使う場合は、 `unk` インデックスを `encode` 指定し、モデルに対応する埋め込み行があることを確認してください。報告されるエポック損失は、スカラーのバッチ損失をサンプル数で重み付けした平均です。合計値を返す損失の場合は、サンプル数で割ります。

## GPUに関する注意

このセクションでは、かなり大規模なモデルを学習させる例をいくつか扱います。
* **GPU対応コンピューターを使用する**: 大規模なモデルを扱う際の待ち時間を短縮するため、GPU対応コンピューターでノートブックを実行することをお勧めします。
* **GPUメモリの制約**: GPUで実行すると、特に大規模なモデルの学習時にGPUメモリが不足することがあります。
* **GPUメモリの使用量**: 学習中に使用されるGPUメモリの量は、ミニバッチサイズなど、さまざまな要因によって変わります。
* <strong>ミニバッチサイズを小さくする</strong>: GPUメモリの問題が発生した場合、解決策としてコード内のミニバッチサイズを小さくすることを検討してください。
* **TensorFlowのGPUメモリ解放**: 古いバージョンのTensorFlowでは、1つのPythonカーネル内で複数のモデルを学習させると、GPUメモリが正しく解放されない場合があります。GPUメモリの使用を効果的に管理するには、必要に応じてのみGPUメモリを確保するようTensorFlowを設定できます。
* <strong>コードの追加</strong>: 必要な場合にのみTensorFlowがGPUメモリの割り当てを増やすようにするには、次のコードをノートブックに追加してください。

```python
physical_devices = tf.config.list_physical_devices('GPU') 
if len(physical_devices)>0:
    tf.config.experimental.set_memory_growth(physical_devices[0], True) 
```

従来の機械学習の観点からNLPを学びたい方は、 [こちらの一連のレッスン](https://github.com/microsoft/ML-For-Beginners/tree/main/6-NLP)

## このセクションの内容
このセクションでは、次の内容を学びます。

* [テキストをテンソルとして表現する](13-TextRep/README.md)
* [単語埋め込み](14-Embeddings/README.md)
* [言語モデリング](15-LanguageModeling/README.md)
* [再帰型ニューラルネットワーク](16-RNN/README.md)
* [生成ネットワーク](17-GenerativeNetworks/README.md)
* [Transformer](18-Transformers/README.md)
* [固有表現抽出](19-NER/README.md)
* [事前学習済み大規模言語モデル](20-LangModels/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->