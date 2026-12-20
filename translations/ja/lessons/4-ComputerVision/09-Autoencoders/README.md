# オートエンコーダー

CNNの学習では、大量のラベル付きデータが必要になることが課題の一つです。画像分類の場合、画像を異なるクラスに分ける必要があり、これは手作業で行わなければなりません。

## [講義前の小テスト](https://ff-quizzes.netlify.app/en/ai/quiz/17)

しかし、CNNの特徴抽出器の学習には、生の (ラベルなし) データを使いたい場合があります。これは <strong>自己教師あり学習</strong>. と呼ばれます。ラベルの代わりに、学習画像をネットワークの入力と出力の両方として使用します。 <strong>オートエンコーダー</strong> の主な考え方は、 <strong>エンコーダーネットワーク</strong> が入力画像を何らかの <strong>潜在空間</strong> (（通常はより小さなサイズのベクトル）に変換し、)その後、 <strong>デコーダーネットワーク</strong>, が元の画像を再構成することです。

> ✅ [オートエンコーダー](https://wikipedia.org/wiki/Autoencoder) は「ラベルなしデータの効率的な符号化を学習するために使用される人工ニューラルネットワークの一種」です。

正確に再構成できるよう、元の画像からできるだけ多くの情報を捉えるようオートエンコーダーを学習させるため、ネットワークは最適な <strong>埋め込み表現</strong> を見つけ、入力画像の意味を捉えようとします。л。

![オートエンコーダーの図](../../../../../translated_images/ja/autoencoder_schema.5e6fc9ad98a5eb61.webp)

> 画像の出典： [Kerasブログ](https://blog.keras.io/building-autoencoders-in-keras.html)

## オートエンコーダーの利用シナリオ

元の画像を再構成すること自体は有用でないように思えますが、オートエンコーダーが特に役立つシナリオがいくつかあります。

* <strong>可視化のための画像の次元削減</strong> または <strong>画像の埋め込み表現の学習</strong>. 通常、オートエンコーダーはPCAよりも良い結果をもたらします。画像の空間的な性質や階層的な特徴が考慮されるためです。
* <strong>ノイズ除去</strong>, つまり、画像からノイズを取り除くことです。ノイズには役に立たない情報が多く含まれるため、オートエンコーダーはそれらすべてを比較的小さな潜在空間に収められず、画像の重要な部分だけを捉えます。ノイズ除去モデルの学習では、元の画像を用意し、人為的にノイズを加えた画像をオートエンコーダーの入力として使用します。
* <strong>超解像</strong>, 画像の解像度を高めることです。高解像度の画像を用意し、解像度を下げた画像をオートエンコーダーの入力として使用します。
* <strong>生成モデル</strong>. オートエンコーダーを学習した後は、デコーダー部分を使って、ランダムな潜在ベクトルから新しいオブジェクトを作成できます。

## 変分オートエンコーダー (VAE)

従来のオートエンコーダーは、入力データの次元を何らかの方法で削減し、入力画像の重要な特徴を見つけます。しかし、潜在ベクトルは多くの場合、あまり意味を持ちません。たとえばMNISTデータセットでは、異なる潜在ベクトルがどの数字に対応するかを特定するのは簡単ではありません。近い潜在ベクトルが必ずしも同じ数字に対応するとは限らないためです。

一方、 <em>生成</em> モデルを学習するには、潜在空間についてある程度把握できることが望ましいです。この考え方から、 <strong>変分オートエンコーダー</strong> (（VAE）が生まれました。).

VAEは、潜在パラメーターの <em>確率分布</em> 、いわゆる <strong>潜在分布</strong>. を予測するように学習するオートエンコーダーです。たとえば、潜在ベクトルが平均 z<sub>mean</sub> 、標準偏差 z<sub>sigma</sub> (（平均と標準偏差はどちらも次元数dのベクトル）を持つ正規分布に従うようにできます。)VAEのエンコーダーはこれらのパラメーターを予測するように学習し、その後デコーダーはこの分布からランダムなベクトルを取り出して、オブジェクトを再構成します。

まとめると、

 * 入力ベクトルから、次の値を予測します。 `z_mean` また、 `z_log_sigma` (標準偏差そのものではなく、その対数を予測します。)
 * 分布Nからベクトルを `sample` サンプリングします。(z<sub>mean</sub>、exp(z<sub>log\_sigma</sub>))
 * デコーダーは、元の画像を復元するために、 `sample` を入力ベクトルとして使用します。

 <img src="../../../../../translated_images/ja/vae.464c465a5b6a9e25.webp" alt="Variational autoencoder: an encoder maps a digit image to a probability cloud in a 2-D latent space, and a decoder turns a sample from that cloud back into an image of the digit." width="50%">

> 画像の出典： [このブログ記事](https://ijdykeman.github.io/ml/2016/12/21/cvae.html) （Isaak Dykeman著）

変分オートエンコーダーでは、次の2つの部分から成る複雑な損失関数を使用します。

* <strong>再構成損失</strong> は、再構成された画像が目標画像にどれだけ近いかを示す損失関数 (です（平均二乗誤差、MSEなど）。)通常のオートエンコーダーと同じ損失関数です。
* **KL損失**, は、潜在変数の分布が正規分布に近い状態を保つようにします。これは [カルバック・ライブラー・ダイバージェンス](https://www.countbayesie.com/blog/2017/5/9/kullback-leibler-divergence-explained) （2つの確率分布がどれだけ似ているかを推定する指標）に基づいています。

VAEの重要な利点の一つは、潜在ベクトルをサンプリングする分布が分かっているため、新しい画像を比較的簡単に生成できることです。たとえば、MNISTで2次元潜在ベクトルを使ってVAEを学習させると、潜在ベクトルの成分を変化させて異なる数字を生成できます。

<img alt="vaemnist" src="../../../../../translated_images/ja/vaemnist.cab9e602dc08dc50.webp" width="50%"/>

> 画像の作成者： [Dmitry Soshnikov](http://soshnikov.com)

潜在パラメーター空間の異なる領域から潜在ベクトルを取り出すにつれて、画像が互いに混ざり合う様子が分かります。この空間を2次元で可視化することもできます。

<img alt="vaemnist cluster" src="../../../../../translated_images/ja/vaemnist-diag.694315f775d5d666.webp" width="50%"/> 

> 画像の作成者： [Dmitry Soshnikov](http://soshnikov.com)

## ✍️ 演習：オートエンコーダー

以下の対応するノートブックで、オートエンコーダーについてさらに学びましょう。

* [TensorFlowでのオートエンコーダー](AutoencodersTF.ipynb)
* [PyTorchでのオートエンコーダー](AutoEncodersPyTorch.ipynb)

TensorFlowノートブックのVAEセクションでは、古いグラフモードAPIが使われており、Keras 3とは互換性がありません。現在の実装については、 [KerasのVAEサンプル](https://keras.io/examples/generative/vae/).

## オートエンコーダーの特性

* <strong>データに依存する</strong> — 学習時に使った種類の画像でのみ、うまく機能します。たとえば、花の画像で超解像ネットワークを学習させても、人物のポートレートではうまく機能しません。これは、ネットワークが学習データセットから学んだ特徴の細部を利用して、画像の解像度を高めるためです。
<em> <strong>情報損失がある</strong> — 再構成された画像は元の画像と同じではありません。損失の性質は、学習時に使用する </em>損失関数* によって決まります。
* 対応するデータ： <strong>ラベルなしデータ</strong>

## [講義後の小テスト](https://ff-quizzes.netlify.app/en/ai/quiz/18)

## まとめ

このレッスンでは、AI研究者が利用できるさまざまな種類のオートエンコーダーについて学びました。オートエンコーダーの構築方法や、画像の再構成への利用方法も学びました。また、VAEと、それを使って新しい画像を生成する方法についても学びました。

## 🚀 チャレンジ

このレッスンでは、画像へのオートエンコーダーの利用について学びました。オートエンコーダーは音楽にも利用できます。! Magentaプロジェクトの [MusicVAE](https://magenta.tensorflow.org/music-vae) プロジェクトを確認してみましょう。オートエンコーダーを使って音楽の再構成を学習します。いくつか [実験](https://colab.research.google.com/github/magenta/magenta-demos/blob/master/colab-notebooks/Multitrack_MusicVAE.ipynb) を行い、このライブラリで何を作れるか確かめてみましょう。

## [講義後の小テスト](https://ff-quizzes.netlify.app/en/ai/quiz/16)

## 復習と自主学習

参考として、次の資料でオートエンコーダーについてさらに読んでみましょう。

* [Kerasでオートエンコーダーを構築する](https://blog.keras.io/building-autoencoders-in-keras.html)
* [NeuroHiveのブログ記事](https://neurohive.io/ru/osnovy-data-science/variacionnyj-avtojenkoder-vae/)
* [変分オートエンコーダーの解説](https://kvfrans.com/variational-autoencoders-explained/)
* [条件付き変分オートエンコーダー](https://ijdykeman.github.io/ml/2016/12/21/cvae.html)

## 課題

最後にある [TensorFlowを使ったこのノートブック](AutoencodersTF.ipynb)に「task」があります。これを課題として取り組んでください。

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->