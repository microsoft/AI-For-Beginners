# ニューラルネットワークの概要

![落書きで示したニューラルネットワーク入門の内容の要約](../../../../translated_images/ja/ai-neuralnetworks.1c687ae40bc86e83.webp)

導入で説明したように、知能を実現する方法の一つは、 <strong>コンピューターモデル</strong> または <strong>人工脳</strong>. を訓練することです。20世紀半ば以降、研究者たちはさまざまな数学的モデルを試し、近年になってこのアプローチが非常に有効であることが実証されました。脳を表すこのような数学的モデルは、 <strong>ニューラルネットワーク</strong>.

> ニューラルネットワークは、 <em>人工ニューラルネットワーク</em>, と呼ばれることもあります。これは、実際のニューロンのネットワークではなく、モデルについて話していることを示すためです。

## 機械学習

ニューラルネットワークは、 <strong>機械学習</strong>, と呼ばれる、より広範な分野の一部です。機械学習の目的は、データを使って、問題を解決できるコンピューターモデルを訓練することです。機械学習は人工知能の大きな部分を占めていますが、このカリキュラムでは従来の機械学習は扱いません。

> 詳しく学ぶには、別の **[初心者向け機械学習](http://github.com/microsoft/ml-for-beginners)** カリキュラムをご覧ください。

機械学習では、いくつかのサンプルからなるデータセット **X**, と、それに対応する出力値 **Y**. があると仮定します。サンプルは多くの場合、次元数がNのベクトルで、 <strong>特徴量</strong>, で構成されます。また、出力は <strong>ラベル</strong>.

と呼ばれます。ここでは、最も一般的な2種類の機械学習問題を取り上げます。

* <strong>分類</strong>, 入力オブジェクトを2つ以上のクラスに分類する必要がある問題です。
* <strong>回帰</strong>, 入力サンプルごとに数値を予測する必要がある問題です。

> 入力と出力をテンソルで表すと、入力データセットはM&times;×Nの行列になります。ここでMはサンプル数、Nは特徴量の数です。出力ラベルYはサイズMのベクトルです。

このカリキュラムでは、ニューラルネットワークモデルのみに焦点を当てます。

## ニューロンのモデル

生物学から、私たちの脳は神経細胞 (ニューロン)で構成され、それぞれが複数の「入力」を持つことがわかっています。 (樹状突起) と1つの「出力」、 (軸索)があります。樹状突起と軸索はどちらも電気信号を伝導できます。また、それらの間の接続はシナプスと呼ばれ、神経伝達物質によって調節される伝導性には幅があります。

![ニューロンのモデル](../../../../translated_images/ja/synapse-wikipedia.ed20a9e4726ea1c6.webp) | ![ニューロンのモデル](../../../../translated_images/ja/artneuron.1a5daa88d20ebe6f.webp)
----|----
実際のニューロン *([画像](https://en.wikipedia.org/wiki/Synapse#/media/File:SynapseSchematic_lines.svg) （Wikipediaより）)* | 人工ニューロン *(著者による画像)*

したがって、ニューロンの最も単純な数学的モデルには、複数の入力X<sub>1</sub>、...、X<sub>N</sub> と出力Y、そして一連の重みW<sub>1</sub>、...、W<sub>N</sub>が含まれます。出力は次のように計算されます。

<img src="../../../../translated_images/ja/netout.1eb15eb76fd76731.webp" alt="Y = f\left(\sum_{i=1}^N X_iW_i\right)" width="131" height="53" align="center"/>

ここで、fは何らかの非線形 <strong>活性化関数</strong>.

> ニューロンの初期のモデルは、古典的な論文 [神経活動に内在する観念の論理計算](https://www.cs.cmu.edu/~./epxing/Class/10715/reading/McCulloch.and.Pitts.pdf) で、1943年にWarren McCullockとWalter Pittsによって説明されました。Donald Hebbは著書『[行動の組織化：神経心理学的理論](https://books.google.com/books?id=VNetYrB8EBoC)』で、これらのネットワークを訓練する方法を提案しました。

## このセクションの内容

このセクションでは、以下について学びます。
* [パーセプトロン](03-Perceptron/README.md)2クラス分類を行う初期のニューラルネットワークモデルの一つ
* [多層ネットワーク](04-OwnFramework/README.md) 対応するノートブックとともに [独自のフレームワークを構築する方法](04-OwnFramework/OwnFramework.ipynb)
* [ニューラルネットワークのフレームワーク](05-Frameworks/README.md)以下のノートブックを使います。 [PyTorch](05-Frameworks/IntroPyTorch.ipynb) と [Keras/Tensorflow](05-Frameworks/IntroKerasTF.ipynb)
* [過学習](05-Frameworks/README.md#overfitting)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免責事項**：
本書類は AI 翻訳サービス [Co-op Translator](https://github.com/Azure/co-op-translator) を使用して翻訳されています。正確性を期していますが、自動翻訳には誤りや不正確な部分が含まれる可能性があることをご承知おきください。原文の原語版が正式な情報源とみなされるべきです。重要な情報については、専門の人間による翻訳を推奨します。本翻訳の利用により生じたいかなる誤解や解釈違いについても、当方は責任を負いかねます。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->