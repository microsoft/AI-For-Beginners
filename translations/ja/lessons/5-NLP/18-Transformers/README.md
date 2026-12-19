# 注意機構とTransformer

## [講義前のクイズ](https://ff-quizzes.netlify.app/en/ai/quiz/35)

NLP分野で最も重要な問題の1つは <strong>機械翻訳</strong>, Google翻訳などのツールの基盤となる重要なタスクです。このセクションでは、機械翻訳、あるいはより一般的には、あらゆる <em>系列変換</em> タスク (とも呼ばれる <strong>文変換</strong>).

RNNでは、系列変換は2つの再帰型ネットワークによって実装されます。一方のネットワークである <strong>エンコーダー</strong>, は入力系列を隠れ状態に圧縮し、もう一方のネットワークである <strong>デコーダー</strong>, はこの隠れ状態を翻訳結果へと展開します。この方法にはいくつか問題があります。

* エンコーダーネットワークの最終状態は文の冒頭を記憶するのが難しく、そのため長い文ではモデルの品質が低下します
* 系列内のすべての単語が結果に同じ影響を与えます。しかし実際には、入力系列の特定の単語が、ほかの単語よりも系列出力に大きな影響を与えることがよくあります。

<strong>注意機構</strong> は、RNNの各出力予測に対する各入力ベクトルの文脈的影響に重み付けする手段を提供します。これは、入力RNNと出力RNNの中間状態間にショートカットを作ることで実装されます。このようにして、出力記号 y<sub>t</sub>を生成するとき、すべての入力隠れ状態 h<sub>i</sub>を異なる重み係数 &alpha;<sub>t,i</sub>.

![加法的注意層を備えたエンコーダー/デコーダーモデルを示す画像](../../../../../translated_images/ja/encoder-decoder-attention.7a726296894fb567.webp)

> 加法的注意機構を備えたエンコーダー・デコーダーモデル。出典： [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf)、引用元： [このブログ記事](https://lilianweng.github.io/lil-log/2018/06/24/attention-attention.html)

注意行列 {&alpha;<sub>i,j</sub>} は、出力系列の特定の単語の生成に、入力中の各単語がどの程度関与するかを表します。以下にその行列の例を示します。

![Bahdanau - arviz.orgから取得した、RNNsearch-50で見つかったアライメント例を示す画像](../../../../../translated_images/ja/bahdanau-fig3.09ba2d37f202a6af.webp)

> 図の出典： [Bahdanau et al., 2015](https://arxiv.org/pdf/1409.0473.pdf) (図3)

注意機構は、NLPにおける現在またはそれに近い最先端技術の多くを支えています。しかし、注意機構を追加するとモデルのパラメーター数が大幅に増加し、RNNのスケーリングに問題が生じました。RNNのスケーリングにおける主な制約は、モデルが再帰的な性質を持つため、学習をバッチ処理および並列化するのが難しいことです。RNNでは系列の各要素を順番に処理する必要があり、簡単には並列化できません。

![エンコーダーが中国語の文字を読み取り、デコーダーが英語のフレーズ「Knowledge is power」を生成する様子。](../../../../../lessons/5-NLP/18-Transformers/images/EncDecAttention.gif)

> 図の出典： [Googleのブログ](https://research.googleblog.com/2016/09/a-neural-network-for-machine.html)

注意機構の採用とこうした制約が組み合わさり、BERTから (2018) GPTファミリーの大規模言語モデルに至るまで、現在私たちが知り、利用しているTransformerモデルが生まれました。

## Transformerモデル

Transformerの主な考え方の1つは、RNNの逐次的な性質を避け、学習時に並列化できるモデルを作ることです。これは次の2つの考え方を実装することで実現します。

* 位置エンコーディング
* RNNの代わりに自己注意機構を使用してパターンを捉える (またはCNN) (そのため、Transformerを導入した論文のタイトルは *[Attention is all you need](https://arxiv.org/abs/1706.03762)*

### 位置エンコーディング/埋め込み

位置エンコーディングの考え方は次のとおりです。 
1. RNNを使用する場合、トークンの相対位置はステップ数で表されるため、明示的に表現する必要はありません。 
2. しかし、注意機構に切り替えると、系列内のトークンの相対位置を把握する必要があります。 
3. 位置エンコーディングを得るには、トークンの系列に、系列内でのトークンの位置を表す系列を追加します (つまり、0、1、2、...という数列です。下の図では1から数えていますが、同じように機能します).
4. 次に、トークンの位置をトークン埋め込みベクトルと組み合わせます。位置を (整数) からベクトルに変換するには、さまざまな方法を使えます。

* トークン埋め込みと同様の学習可能な埋め込みです。ここではこの方法を採用します。トークンとその位置の両方に埋め込み層を適用し、同じ次元の埋め込みベクトルを得て、それらを加算します。
* 元の論文で提案された、固定の位置エンコーディング関数です。

<img src="../../../../../translated_images/ja/pos-embedding.e41ce9b6cf6078af.webp" width="50%" alt="Token embeddings and positional embeddings are added to represent both words and their positions."/>

> 著者による画像

位置埋め込みによって得られる結果では、元のトークンと系列内でのその位置の両方が埋め込まれます。

### マルチヘッド自己注意

次に、系列内のパターンを捉える必要があります。そのためにTransformerでは、 <strong>自己注意</strong> 機構を使います。これは基本的に、入力と出力が同じ系列に適用される注意機構です。自己注意を適用することで、文中の <strong>文脈</strong> を考慮し、どの単語同士が関連しているかを確認できます。たとえば、 *it*, のような照応表現がどの単語を指しているかを特定でき、さらに文脈も考慮できます。

![「The animal didn't cross the street because it was too tired」では、「it」からの注意は「animal」に最も強く向けられます。「tired」を「wide」に変えると、「street」に最も強く向けられます。](../../../../../translated_images/ja/CoreferenceResolution.861924d6d384a7d6.webp)

> 画像の出典： [Googleブログ](https://research.googleblog.com/2017/08/transformer-novel-neural-network.html)

Transformerでは、ネットワークが複数の種類の依存関係（長期と短期の単語間の関係、照応関係とそれ以外の関係など）を捉えられるように、 <strong>マルチヘッド注意</strong> を使用します。

[TensorFlow Notebook](TransformersTF.ipynb) には、Transformer層の実装について詳しい説明があります。

### エンコーダー・デコーダー注意

Transformerでは、注意機構を次の2か所で使います。

* 自己注意を使って入力テキスト内のパターンを捉える
* 系列を翻訳する。エンコーダーとデコーダーの間に注意層を設けます。

エンコーダー・デコーダー注意は、このセクションの冒頭で説明したRNNの注意機構と非常によく似ています。このアニメーション図では、エンコーダー・デコーダー注意の役割を説明しています。

![Transformerモデルで評価がどのように行われるかを示すアニメーションGIF。](../../../../../lessons/5-NLP/18-Transformers/images/transformer-animated-explanation.gif)

各入力位置が各出力位置に個別に対応付けられるため、TransformerはRNNよりも並列化しやすく、はるかに大規模で表現力豊かな言語モデルを実現できます。各注意ヘッドは、単語間の異なる関係を学習するために使うことができ、それによって下流の自然言語処理タスクが改善されます。

## BERT

**BERT** (Transformerによる双方向エンコーダー表現) は非常に大規模な多層Transformerネットワークであり、層数は *BERT-base*, が12層、 *BERT-large*. が24層です。モデルはまず、大規模なテキストコーパスで事前学習されます (Wikipediaと書籍) 教師なし学習を用いて (文中のマスクされた単語を予測します)。事前学習中にモデルは高度な言語理解を獲得し、その後、ファインチューニングを通じてほかのデータセットに活用できます。このプロセスは <strong>転移学習</strong>.

![BERTはマスクされた単語を含む文を受け取り、マスク位置の出力からその単語を予測します。](../../../../../translated_images/ja/jalammarBERT-language-modeling-masked-lm.34f113ea5fec4362.webp)

> 画像 [の出典](http://jalammar.github.io/illustrated-bert/)

## ✍️ 演習：Transformer

以下のノートブックで学習を続けましょう。

* [PyTorchでのTransformer](TransformersPyTorch.ipynb)
* [TensorFlowでのTransformer](TransformersTF.ipynb)

## まとめ

このレッスンでは、NLPのツールボックスに欠かせないTransformerと注意機構について学びました。BERT、DistilBERT、BigBird、GPTなど、ファインチューニング可能なTransformerアーキテクチャには多くの種類があります。 [HuggingFaceパッケージ](https://github.com/huggingface/) は、これらのアーキテクチャの多くをPyTorchで学習するためのリポジトリを提供しています。Transformers v5はTensorFlowをサポートしなくなったため、 [TensorFlow Notebook](TransformersTF.ipynb) ではKerasを使ってTransformerブロックを実装しており、Hugging Faceのモデルは使用していません。

## 🚀 チャレンジ

## [講義後のクイズ](https://ff-quizzes.netlify.app/en/ai/quiz/36)

## 復習と自主学習

* [ブログ記事](https://mchromiak.github.io/articles/2017/Sep/12/Transformer-Attention-is-all-you-need/)古典的な [Attention is all you need](https://arxiv.org/abs/1706.03762) Transformerに関する論文を解説しています。
* [一連のブログ記事](https://towardsdatascience.com/transformers-explained-visually-part-1-overview-of-functionality-95a6dd460452) Transformerのアーキテクチャを詳しく解説しています。

## [課題](assignment.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->