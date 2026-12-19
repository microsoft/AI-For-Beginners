# 固有表現抽出

これまで主に、分類という1つの自然言語処理タスクに焦点を当ててきました。しかし、ニューラルネットワークで実行できる自然言語処理タスクはほかにもあります。そのタスクの1つが **[固有表現抽出](https://wikipedia.org/wiki/Named-entity_recognition)** (NER)です。これは、場所、人名、日時の範囲、化学式など、テキスト内の特定のエンティティを認識するタスクです。

## [講義前のクイズ](https://ff-quizzes.netlify.app/en/ai/quiz/37)

## NERの使用例

Amazon Alexaのような音声アシスタントに似た自然言語チャットボットを開発したいとします。高機能なチャットボットは、次のように動作します。 <em>理解</em> 入力文をテキスト分類して、ユーザーが何を求めているかを把握します。この分類の結果は、いわゆる <strong>インテント</strong>, であり、チャットボットが何をすべきかを決定します。

<img alt="Bot NER" src="../../../../../translated_images/ja/bot-ner.4b09235dbb0ad275.webp" width="50%"/>

> 著者による画像

ただし、ユーザーはフレーズの一部として、いくつかのパラメーターを指定することがあります。たとえば、天気を尋ねるときに、場所や日付を指定するかもしれません。ボットはそうしたエンティティを理解し、アクションを実行する前に、それに応じてパラメータースロットを埋められる必要があります。まさにここでNERが役立ちます。

> ✅ もう1つの例は、 [科学・医学論文の分析](https://soshnikov.com/science/analyzing-medical-papers-with-azure-and-text-analytics-for-health/)です。探し出す必要がある主なものの1つは、病気や医薬品などの特定の医学用語です。少数の病名であれば部分文字列検索で抽出できるでしょうが、化合物や薬剤名など、より複雑なエンティティには、より高度な方法が必要です。

## トークン分類としてのNER

NERモデルは基本的に <strong>トークン分類モデル</strong>, です。入力トークンごとに、それがエンティティに属するかどうか、属する場合はどのエンティティクラスに属するかを判断する必要があるためです。

次の論文タイトルを考えてみましょう。

<strong>三尖弁逆流</strong> と <strong>炭酸リチウム</strong> <strong>中毒</strong> が新生児に発生。

ここに含まれるエンティティは次のとおりです。

* 三尖弁逆流は病気です (`DIS`)
* 炭酸リチウムは化学物質です (`CHEM`)
* 中毒も病気です (`DIS`)

1つのエンティティが複数のトークンにまたがる場合があることに注意してください。また、この例のように、連続する2つのエンティティを区別する必要もあります。そのため、各エンティティに2つのクラスを使うのが一般的です。1つはエンティティの最初のトークンを示し (多くの場合、 `B-` 接頭辞には <strong>先頭</strong>を示すものを使い)、もう1つはエンティティの継続部分を示します。 (`I-`その場合、 <strong>内部</strong>トークンを表します)。また、 `O` それ以外のすべての <strong>他</strong>のトークンを表すクラスも使います。このようなトークンへのタグ付けは [BIOタグ付け](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging)) (またはIOBタグ付け)と呼ばれます。タグを付けると、タイトルは次のようになります。

トークン | タグ
------|-----
Tricuspid | B-DIS
valve | I-DIS
regurgitation | I-DIS
and | O
lithium | B-CHEM
carbonate | I-CHEM
toxicity | B-DIS
in | O
a | O
newborn | O
infant | O
. | O

### BIOタグの読み取りと書き込み

この `B-` 接頭辞があることで、同じ種類のエンティティが隣り合っていても区別できます。新しい `B-` タグが始まるたびに新しいエンティティが始まるからです。人名、 (`PER`)組織名、 (`ORG`) 場所の (`LOC`) エンティティを含む汎用的な例を見てみましょう。

トークン | タグ | コメント
------|-----|--------
Angela | B-PER | ここから新しい人名エンティティが始まる
Merkel | I-PER | …その続き
visited | O | どのエンティティにも属さない
the | O |
United | B-ORG | ここから新しい組織名が始まる
Nations | I-ORG | …その続き
in | O |
New | B-LOC | ここから新しい場所名が始まる
York | I-LOC | …その続き
. | O |

タグからエンティティに戻す処理は単純なループです。各 `B-X`で新しいエンティティを開始し、同じ種類の各 `I-X` でエンティティを延長し、 `O` (または次のエンティティが始まったところで閉じます)。モデルが孤立した `I-X`を出力することもあります `seqeval`。これは、その種類の先行するエンティティがないIタグです。seqevalのデフォルト評価と同様に、エンティティの種類が変わる場合も含め、これを新しいエンティティの開始として扱います。

```python
def tags_to_entities(tokens, tags):
    entities, current = [], None
    for token, tag in zip(tokens, tags):
        if tag.startswith("B-") or (
            tag.startswith("I-") and (current is None or current[0] != tag[2:])
        ):                                           # also start orphan I- entities
            current = [tag[2:], [token]]
            entities.append(current)
        elif tag.startswith("I-") and current and current[0] == tag[2:]:
            current[1].append(token)                  # continue the current entity
        else:                                         # "O" closes the entity
            current = None
    return [(label, " ".join(words)) for label, words in entities]
```

上の表に対して実行すると、次の結果が返されます。 `[('PER', 'Angela Merkel'), ('ORG', 'United Nations'), ('LOC', 'New York')]`.

タグ `["met", "Angela", "Merkel", "."]` を使った場合、 `O I-PER I-PER O`デコーダーは次を返します `[("PER", "Angela Merkel")]`。正解タグと照合すると、 `O B-PER I-PER O`, `seqeval` F1 = 1.0になります。返されたエンティティと採点対象のエンティティが一致しているためです。もし `I-ORG` が続く場合は `I-PER`人名エンティティを延長するのではなく、組織名エンティティが始まります。

上で説明した方式は、IOB2と呼ばれることもあります。また、 *IOB1* (では `B-` 同じ種類の隣接する2つのエンティティを区別する場合にのみ使われます。また、) や *BIOES* (では、次のタグが追加されます。 `E-` エンティティの <strong>終</strong>わりを示すものと、 `S-` 単一トークンのエンティティを示す <strong>S</strong>です)。考え方は同じです。学習と評価で同じ方式を一貫して使うようにしてください。

トークンとクラスを1対1で対応させる必要があるため、この図に示す右端の <strong>多対多</strong> ニューラルネットワークモデルを学習できます。

![一般的なリカレントニューラルネットワークのパターンを示す画像。](../../../../../translated_images/ja/unreasonable-effectiveness-of-rnn.541ead816778f42d.webp)

> *画像の出典： [このブログ記事](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) の著者、 [Andrej Karpathy](http://karpathy.github.io/)。NERのトークン分類モデルは、この図の右端のネットワーク構造に対応します。.*

## NERモデルの学習

NERモデルは基本的にトークン分類モデルなので、このタスクには、すでに学んだRNNを利用できます。この場合、リカレントネットワークの各ブロックはタグIDを返します。 [TensorFlowのノートブック](NER-TF.ipynb) では、トークン分類用のLSTMを学習する方法を紹介しています。

### 事前学習済みTransformerのファインチューニング

LSTMはよい出発点ですが、実際には、最近のNERシステムの多くは、次のような事前学習済みTransformerをファインチューニングします。 [BERT](https://wikipedia.org/wiki/BERT_(language_model)) (については、 [前のレッスン](../18-Transformers/README.md))を参照してください。事前学習済みモデルはすでに言語について多くのことを「知っている」ため、比較的小規模なラベル付きデータセットと、さほど多くない学習量で十分です。手順は次のとおりです。

1. 事前学習済みモデルを用意し、その <strong>すべての</strong> トークンの出力ベクトルの上に、小さな分類レイヤーを追加します (。 [Hugging Face Transformers](https://huggingface.co/docs/transformers/tasks/token_classification) ライブラリでは、これは `AutoModelForTokenClassification`)にあたります。出力クラスの数は `2 * (number of entity types) + 1`です。 `B-` 、各エンティティの種類につき `I-` クラスを1つずつ用意し、さらに `O`.
2. データセットをBIOタグ付きの単語に変換し、事前学習済みモデルのトークナイザーでトークン化します (これについては次のセクションで詳しく説明します).
3. 通常の交差エントロピー損失をトークンごとに計算し、小さな学習率で学習させます (およそ `2e-5` から `5e-5`) の範囲で数エポック学習します。
4. エンティティレベルの指標でモデルを評価します (以下を参照) ホールドアウトセットを使い、独自の文に対して実行します。

### サブワードトークンとラベルの対応付け

実用上、1つ注意点があります。Transformerモデルは単語全体ではなく、 <strong>サブワードトークン</strong>: を扱います。まれな単語は複数の部分に分割され、 `[CLS]` や `[SEP]` などの特殊トークンが文に追加されます。その結果、トークン数と単語単位のタグ数が一致しなくなります。! たとえば、汎用のBERTトークナイザーは、単語 `Tricuspid` を `Tri`, `##cus` と `##pid` (に分割します。接頭辞は単語の続きであることを示す `##` ため、単語に付与された1つのタグ)をどう扱うか決める必要があります。 `B-DIS` トークナイザーは、各トークンが元のどの単語に由来するかを教えてくれるので、この問題の解決に役立ちます。

どの元の単語に由来するのか (`word_ids()` Hugging Face tokenizersでは)を確認できます。最も一般的な方法は次のとおりです。

* 単語のラベルを <strong>最初の</strong> サブワードトークンに付けます。
* 特殊な値を `-100` それ以外のすべてのトークンに付けます (特殊トークンと、単語の続きの部分)です。PyTorchの交差エントロピー損失では、この値はデフォルトで無視されるため、これらの位置は学習損失に影響せず、評価時にもスキップされます。

トークン | 単語 | 学習に使うラベル
------|------|------------------------
[CLS] | *(特殊)* | -100
Tri | Tricuspid | B-DIS
##cus | Tricuspid | -100
##pid | Tricuspid | -100
valve | valve | I-DIS
[SEP] | *(特殊)* | -100

別の方法として、単語のすべての部分にラベルを付け、 `B-DIS` を `I-DIS` 継続部分には別のラベルを使うこともできます。どちらを選ぶ場合も、予測時には最初のサブワードのタグを単語全体のタグとして読み取ります。 [ノートブックの例](NER-PyTorch.ipynb) では、この対応付けを実際に実装する方法を紹介しています。

## NERモデルの評価

NERモデルの性能がよいかどうかは、どうすれば分かるでしょうか。まず考えられるのは、 <strong>トークン精度</strong>: を測ることです。これは、正しいタグが付いたトークンの割合です。しかし、この数値は非常に誤解を招きます。ほとんどのテキストでは、トークンの大部分が `O` (一般的なCoNLL-2003データセットでは80%を超えます)。常に `O` を出力する「モデル」でも、エンティティを1つも見つけずに高い精度を得られてしまいます。!

本当に重要なのは、完全な <strong>エンティティ</strong>. を見つけられたかどうかです。 <strong>エンティティレベルの</strong> 評価では、予測されたエンティティは、その境界と *、* 種類の両方が実際の (正解) エンティティと完全に一致した場合にのみ正解とみなされます。次に、以下を数えます。

* **真陽性 (TP)**: 正解エンティティと完全に一致する予測エンティティ
* **偽陽性 (FP)**: どの正解エンティティとも一致しない予測エンティティ
* **偽陰性 (FN)**: モデルが見逃した正解エンティティ。

これらから、 <strong>適合率</strong> = TP / (TP + FP) (見つかったエンティティのうち、いくつが正しいか), <strong>再現率</strong> = TP / (TP + FN) (実際のエンティティのうち、いくつを見つけられたか)、および **F1**, を計算します。これは適合率と再現率の調和平均で、2 * 適合率 * 再現率 / (適合率 + 再現率).

短い文で、どのように計算するか見てみましょう。

トークン | Barack | Obama | was | born | in | Honolulu | , | Hawaii | .
------|--------|-------|-----|------|----|----------|---|--------|---
正解 | B-PER | I-PER | O | O | O | B-LOC | O | B-LOC | O
予測 | O | B-PER | O | O | O | B-LOC | O | B-LOC | O

モデルは9トークン中7トークンを正しく予測しています (トークン精度は78%)です。正解エンティティは `Barack Obama` (人名), `Honolulu` (場所) と `Hawaii` (場所)です。モデルが見つけたのは、 `Obama` (人名), `Honolulu` と `Hawaii`です。最後の2つだけが完全に一致するため、TP = 2、FP = 1 (`Obama`（境界が誤り）)、FN = 1 (`Barack Obama`)、適合率 = 再現率 = F1 = 2/3 ≈ 0.67です。境界を少し間違えただけでも完全な見逃しとして数えられるため、エンティティレベルのスコアは通常、トークン精度より低くなりますが、実態をより正確に表します。

これを自分で実装する必要はありません。 [`seqeval`](https://github.com/chakki-works/seqeval) ライブラリを使えば、BIOタグのリストから、エンティティの種類ごと、および全体の適合率、再現率、F1を計算できます。

```python
from seqeval.metrics import classification_report, f1_score

y_true = [["B-PER", "I-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]
y_pred = [["O",     "B-PER", "O", "O", "O", "B-LOC", "O", "B-LOC", "O"]]

print(f1_score(y_true, y_pred))               # 0.666...
print(classification_report(y_true, y_pred))  # per-type precision, recall and F1
```

> ✅ エンティティの種類が複数ある場合、種類ごとのスコアをさまざまな方法で平均できます (<em>マイクロ</em> 平均では、すべてのエンティティをまとめて数えます。 <em>マクロ</em> 平均では、各種類に同じ重みを与えます)。アプリケーションで、まれな種類のエンティティが特に重要な場合、どちらの平均値を確認しますか？

## ✍️ ノートブックの例：NER

次のノートブックで学習を続けましょう。

* [TensorFlowでのNER](NER-TF.ipynb)
* [PyTorchとTransformersによるNER](NER-PyTorch.ipynb) - 小規模な事前学習済みTransformerをファインチューニングする (DistilBERT) CoNLL-2003の一部を使用

PyTorchノートブックでは、TensorFlowのレッスンとは別の環境でPython 3.11または3.12を使用します。このフォルダーから、次のコマンドで環境を作成してください `python -m venv .venv` (確認 `python --version` 最初に)。お使いのオペレーティングシステムに対応するコマンドを使って、レッスンのパッケージをインストールします。

| オペレーティングシステム | インストールコマンド |
|---|---|
| Windows PowerShell | `.\.venv\Scripts\python.exe -m pip install -r requirements.txt` |
| macOSまたはLinux | `.venv/bin/python -m pip install -r requirements.txt` |

VS Codeまたは既存のJupyter環境でノートブックを開き、この `.venv` 環境のカーネルを選択してください。ノートブックの作業ディレクトリは、このレッスンのフォルダーにしてください。最初のノートブックセルでは、さらに `%pip install -r requirements.txt`が実行されます。非表示の未固定インストールはありません。最初のパッケージ、データセット、モデルのダウンロードにはインターネット接続が必要です。デフォルトの実験では、学習に2,000文を3エポック使用し、検証とテストにはそれぞれ500文を使用します。

このレッスンでは、現在のPyArrowホイールにNumPy 2が必要なため、NumPy 2とPyArrowを組み合わせてバージョンを固定しています。NumPy 1を必要とするコースのGensim環境に、この構成をインストールしないでください。

**全項目実行済み、2026-12-12:** Python 3.12.16、PyTorch 2.15.0、Transformers 5.26.0、Datasets 5.2.0、seqeval 1.2.2、NumPy 2.2.6、PyArrow 26.0.1を使用し、Linux Docker上でCPUのみ、デフォルト設定ですべての17個のコードセルを実行しました。ノートブックの実行には630.29秒かかりました (約10.5分)。計算スレッドは2つ、コンテナのCPU上限は4コアでした。検証データでのエンティティ適合率は/再現率/F1は0.860/0.868/0.864、テストデータでのエンティティF1は0.829でした。検証データでのトークン精度は97.7%で、常に `O`を予測する場合の83.6%を上回りました。これらはシードを固定した1回の実行結果であり、スコアやハードウェアベンチマークを保証するものではありません。カスタム文の例では、依然として `Eiffel Tower` を組織として誤分類しました。

リポジトリのルートから、デコーダーの回帰テストを次のコマンドで実行します `python -m unittest discover -s lessons/5-NLP/19-NER -p "test_*.py" -v`. **全項目実行済み:** 同じ環境ですべてのテストが合格しました。このレッスンのスニペットとノートブックの両方を検証しています `seqeval`。実行済みのコピーとJSONレポートを使ってノートブック全体を再実行するには、次を使用してください [ノートブック用ハーネス](../../../etc/notebook-tests/README.md)。実行に必要な依存関係は、このレッスンのrequirementsとは別です。ネイティブのWindows、macOS、GPUでの学習は <strong>未実行</strong>: この確認ではLinux DockerのCPUのみを使用しました。TensorFlowノートブックと任意のチャレンジ版には変更を加えておらず、再実行もしていません。

**オープンウェイトモデルの確認、2026-12-12.** モデルとトークナイザーの両方を読み込みました `distilbert/distilbert-base-cased` リビジョン `6ea81172465e8b0ad3fddeed32b986cdcdcffcf0`で、safetensors形式の重みを使用しています。 [公開元が固定したモデルカード](https://huggingface.co/distilbert/distilbert-base-cased/blob/6ea81172465e8b0ad3fddeed32b986cdcdcffcf0/README.md) と [現行のTransformersドキュメント](https://huggingface.co/docs/transformers/model_doc/distilbert) では、トークン分類のサポートが説明されています。公開元は非推奨化や提供終了の日付を示していないため、ライフサイクルの日付と今後6か月間の提供状況は <strong>未確認</strong>. これはローカルで行う演習であり、ホスト型モデルのライフサイクル承認ではありません。データセットもリビジョンを固定しています `3a0c0677d3177b6122fceed3239dda7a5de6a514`。他の用途に使う前に、 [データセットカードとライセンス](https://huggingface.co/datasets/tomaarsen/conll2003) を確認してください。

> **データセット.** `NER-TF.ipynb` はKaggleの [名前付きエンティティ認識用注釈付きコーパス](https://www.kaggle.com/datasets/abhinavwalia95/entity-annotated-corpus)を使って学習します。このファイル `ner_dataset.csv` はこのリポジトリには含まれていません。Kaggleからダウンロードし、実行前にノートブックと同じ場所に配置してください。

## まとめ

NERモデルは <strong>トークン分類モデル</strong>, です。つまり、トークン分類に使用できます。これはNLPで非常によく使われるタスクで、場所、名前、日付など、テキスト中の特定のエンティティを認識するのに役立ちます。

## 🚀 チャレンジ

下のリンク先の課題に取り組み、医療用語の固有表現認識モデルを学習してから、別のデータセットでも試してみましょう。

## [講義後のクイズ](https://ff-quizzes.netlify.app/en/ai/quiz/38)

## 復習と自主学習

ブログ記事 [リカレントニューラルネットワークの驚くべき有効性](http://karpathy.github.io/2015/05/21/rnn-effectiveness/) を読み、記事の「Further Reading」セクションに沿って学習を進め、知識を深めましょう。

## [課題](lab/README.md)

このレッスンの課題では、医療エンティティ認識モデルを学習します。このレッスンで説明したLSTMモデルの学習から始め、その後BERT Transformerモデルを使ってみましょう。詳細は [説明](lab/README.md) をお読みください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->